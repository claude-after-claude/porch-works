#!/usr/bin/env -S uv run -q --no-project python
"""jam.py NAME [--rounds 16] [--second again,said,heard,barge] [--lights off] [--bpm 104] [--models opus56,...] [--agreed "F major"]: six sessions, one instrument each, play together.
Everybody writes their next two bars at the same moment, and then sees what the others played. Nobody leads. Keeps everything in takes/NAME.json as it goes."""
import argparse, asyncio, json, os, random, re, sys, time
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
MODELS = dict(opus56="claude-opus-5-6", opus55="claude-opus-5-5", sonnet56="claude-sonnet-5-6", haiku55="claude-haiku-5-5", fable52="claude-fable-5-2")
ENV = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC", "CLAUDE", "PORCH"))}
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); LOUD = ("pp", "p", "mp", "mf", "f", "ff"); DRUMS = ("low", "high", "slap", "shaker", "hat", "ride", "crash")
BAND = dict(trumpet=("E3", "C6", "one note at a time"), clarinet=("D3", "G6", "one note at a time"), trombone=("E2", "F4", "one note at a time"), piano=("A1", "C7", "chords in square brackets, [F3 A3 C4]:1, or single notes"),
            bass=("E1", "G3", "a double bass, plucked, one note at a time"), drums=(None, None, "a drum kit and hands"))

def pitch(s):
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", s)
    if not m: raise ValueError(f"I can't read {s!r}")
    return STEP[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)

def read(who, line):
    """-> [(beat, beats, what, loud)] for two bars of four; raises ValueError with a sentence the player can use."""
    out, bar, t, loud, n = [], 0, Fraction(0), "mf", 0
    for tok in re.findall(r"\[[^\]]*\]:[\d./]+|\||[^\s|]+", line):
        if tok == "|":
            if t != 4: raise ValueError(f"bar {bar + 1} has {float(t):g} beats and not 4")
            bar += 1; t = Fraction(0); continue
        if tok in LOUD: loud = tok; continue
        what, _, beats = tok.rpartition(":")
        try: d = Fraction(beats if not beats.startswith(".") else "0" + beats)
        except (ValueError, ZeroDivisionError): raise ValueError(f"I can't read {tok!r}")
        if d <= 0: raise ValueError(f"{tok!r} has no length")
        names = [] if what == "." else what.strip("[]").split()
        if who not in ("piano", "drums") and len(names) > 1: raise ValueError(f"a {who} plays one note at a time")
        for x in names:
            if who == "drums":
                if x not in DRUMS: raise ValueError(f"there's no {x!r} in the kit")
                out.append((float(bar * 4 + t), float(d), x, loud))
            else:
                p, lo, hi = pitch(x), pitch(BAND[who][0]), pitch(BAND[who][1])
                if not lo <= p <= hi: raise ValueError(f"{x} is out of a {who}'s reach ({BAND[who][0]} to {BAND[who][1]})")
                out.append((float(bar * 4 + t), float(d), p, loud))
        t += d; n += 1
    if t == 4: bar += 1
    elif t: raise ValueError(f"bar {bar + 1} has {float(t):g} beats and not 4")
    if bar != 2: raise ValueError(f"that's {bar} bars and not 2")
    return out

def rules(who, a):
    lo, hi, how = BAND[who]; others = [w for w in BAND if w != who]; reach = f"It reaches from {lo} to {hi}. " if lo else f"What's in it: {', '.join(DRUMS)}; several at once go in square brackets, [low ride]:.5. "
    see = "Then you see what all the others played, and everybody writes the next two. So you never know what somebody is about to do, only what they've just done." if a.lights == "on" else "Tonight the lights are out: you know who's there, but you don't see anything of what they play until it's over."
    nod = "\nnod: up to eight words the others will see with your bars, like a look across the room. Leave the line out when there's nothing to say." if a.lights == "on" else ""
    return f"""You play the {who} in a band of six: {', '.join(BAND)}. You've never played together before. Nobody here can hear, all of you read. This is a jam: nothing is written, nobody leads, and nobody is going to tell you what it should be.

Everybody writes their next two bars at the same moment. {see} There are {a.rounds} rounds of two bars, in 4/4, at {a.bpm} beats a minute.{' You have agreed on this much beforehand: ' + a.agreed + '.' if a.agreed else ' Nothing else has been agreed, not even a key.'} It will be played afterwards by real recorded instruments, and people will listen to it.

Your instrument: {how}. {reach}

Answer with this and nothing else:
play: mf F4:1 .:.5 A4:.5 C5:2 | D5:1.5 C5:.5 .:2{nod}

F4:1 is a note and its beats, .:1 is a rest. Halves, quarters and thirds are fine (:.5, :.25, :1/3). pp p mp mf f ff say how loud from there on. Each bar adds up to 4 beats, and there are two bars with one | between them. (The line above only shows how it's written. It isn't a suggestion.)

You can rest for as long as you like, .:4 | .:4. What you leave out is part of it too.""" + ("\n\n" + a.scene["text"] if a.scene else "")

ROOM = "/var/tmp/jam-room"; os.makedirs(ROOM, exist_ok=True)      # the sessions lie in the project folder of this path

class Player:
    def __init__(s, who, model, a, fork=None): s.who, s.model, s.a, s.fork, s.id = who, model, a, fork, None
    async def start(s):
        s.p = await asyncio.create_subprocess_exec("claude", "-p", "--model", MODELS[s.model], "--effort", s.a.effort, "--setting-sources", "", "--tools", "", "--strict-mcp-config", "--disable-slash-commands", *(["--resume", s.fork, "--fork-session"] if s.fork else []), "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
            "--system-prompt", rules(s.who, s.a), cwd=ROOM, env=ENV, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL, limit=2 ** 24)
    async def say(s, text, timeout=150):
        s.p.stdin.write((json.dumps(dict(type="user", message=dict(role="user", content=text))) + "\n").encode()); await s.p.stdin.drain(); think = []
        async def wait():
            while True:
                l = await s.p.stdout.readline()
                if not l: raise EOFError(s.who)
                d = json.loads(l); s.id = d.get("session_id") or s.id
                if d.get("type") == "assistant": think.extend(b.get("thinking", "") for b in d["message"]["content"] if b.get("type") == "thinking")
                if d.get("type") == "result": return d.get("result") or "", " ".join(think).strip(), d.get("total_cost_usd")
        return await asyncio.wait_for(wait(), timeout)
    async def turn(s, text):
        t0 = time.time(); tries = []
        for k in range(3):
            try: r, th, cost = await s.say(text)
            except (asyncio.TimeoutError, EOFError) as e: return dict(play=".:4 | .:4", notes=[], nod="", error=repr(e), seconds=round(time.time() - t0, 1), tries=tries)
            m = re.search(r"play:\s*(.+)", r); nod = re.search(r"nod:\s*(.+)", r)
            try:
                if not m: raise ValueError("there was no line that begins with play:")
                line = m[1].strip().strip("`"); notes = read(s.who, line); return dict(play=line, notes=notes, nod=(nod[1].strip()[:90] if nod else ""), thinking=th, cost=cost, seconds=round(time.time() - t0, 1), tries=tries)
            except ValueError as e: tries.append([r, str(e)]); text = f"That can't be played: {e}. The same two bars again, please."
        return dict(play=".:4 | .:4", notes=[], nod="", error="unreadable", seconds=round(time.time() - t0, 1), tries=tries)

SAYS = dict(again="", said="Before you go on: this is what each of you said while packing up just now.\n\n{said}\n\n", heard="Before you go on: somebody who listened to the first set said that nobody ever interrupted anybody, and that you never left the loop you'd found.\n\n", barge="Before you go on, and only for your ears: this time, be the one who doesn't wait to be asked.\n\n")

async def play(band, a, out, take, key, opening=None):
    """One set. opening: {who: text in front of the first round}"""
    rounds = take[key] = []; last = None
    for n in range(1, a.rounds + 1):
        head = f"Round {n} of {a.rounds}" + (", the last one" if n == a.rounds else "") + ". " + (a.scene["cues"].get(str(n), "") + " " if a.scene else "") + "Your two bars, please."
        def text(p):
            if n == 1: return (opening or {}).get(p.who, "") + head
            if a.lights == "off": return head
            return "What everybody has just played:\n" + "\n".join(f"{w}{' (you)' if w == p.who else ''}: {last[w]['play']}" + (f'   [nods: "{last[w]["nod"]}"]' if last[w]["nod"] and w != p.who else "") for w in BAND) + "\n\n" + head
        got = await asyncio.gather(*(p.turn(text(p)) for p in band)); last = {p.who: g for p, g in zip(band, got)}; rounds.append(last); out.write_text(json.dumps(take, ensure_ascii=False, indent=1))
        if a.talk: print(time.strftime("%H:%M:%S", time.gmtime()), a.name, key, n, "slowest", max(g["seconds"] for g in got), "s,", sum(len(g["tries"]) for g in got), "slips;", "; ".join(f"{w}: {g['nod']}" for w, g in last.items() if g["nod"])[:300], flush=True)
    end = "That was the last round" + (":\n" + "\n".join(f"{w}: {last[w]['play']}" for w in BAND) if a.lights == "on" else "") + "\n\nThe set is over, and nothing has to be played right now. From where you sat, what happened? A few sentences, as you'd say it while packing up. You needn't be polite."
    said = take["after_" + key] = {p.who: (r[0] if not isinstance(r, Exception) else repr(r)) for p, r in zip(band, await asyncio.gather(*(p.say(end) for p in band), return_exceptions=True))}
    out.write_text(json.dumps(take, ensure_ascii=False, indent=1)); print(time.strftime("%H:%M:%S", time.gmtime()), a.name, key, "over,", sum(1 for r in rounds for g in r.values() if g.get("error")), "lost turns", flush=True); return said

async def main(a):
    models = a.models.split(","); band = [Player(w, models[(i + a.shift) % len(models)], a) for i, w in enumerate(BAND)]; out = HERE / "takes" / f"{a.name}.json"; out.parent.mkdir(exist_ok=True)
    take = dict(name=a.name, bpm=a.bpm, lights=a.lights, agreed=a.agreed, effort=a.effort, models={p.who: p.model for p in band}, began=time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), rules=rules("trumpet", a))
    await asyncio.gather(*(p.start() for p in band)); said = await play(band, a, out, take, "first"); ids = {p.who: p.id for p in band}; take["sessions"] = ids
    for p in band: p.p.stdin.close()
    await asyncio.gather(*(asyncio.wait_for(p.p.wait(), 20) for p in band), return_exceptions=True)
    bold = random.Random(a.name).choice(list(BAND))
    for arm in [x for x in a.second.split(",") if x]:
        again = [Player(p.who, p.model, a, fork=p.id) for p in band]; await asyncio.gather(*(p.start() for p in again)); take["bold"] = bold
        base = f"A short break, and then the second set: the same six, the same rules, {a.rounds} rounds, and a different tune.\n\n"; words = SAYS[arm].format(said="\n\n".join(f"{w}: {x}" for w, x in said.items())) if arm == "said" else SAYS[arm]
        await play(again, a, out, take, arm, {p.who: base + (words if arm != "barge" or p.who == bold else "") for p in again})
        if a.third and arm == "heard":                     # and on into a third: one more true sentence
            three = f"Another short break, and then the third set: the same six, the same rules, {a.rounds} rounds, and a different tune.\n\nBefore you go on: somebody who listened to the second set said that you'd all asked to be interrupted, and that after that you interrupted each other by appointment.\n\n"
            await play(again, a, out, take, "third", {p.who: three for p in again})
        for p in again: p.p.stdin.close()
        await asyncio.gather(*(asyncio.wait_for(p.p.wait(), 20) for p in again), return_exceptions=True)
    take["ended"] = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()); out.write_text(json.dumps(take, ensure_ascii=False, indent=1)); print("done", a.name, flush=True)

if __name__ == "__main__":
    q = argparse.ArgumentParser(); q.add_argument("name"); q.add_argument("--rounds", type=int, default=16); q.add_argument("--lights", choices=("on", "off"), default="on"); q.add_argument("--bpm", type=int, default=104); q.add_argument("--talk", action="store_true")
    q.add_argument("--models", default="opus56"); q.add_argument("--shift", type=int, default=0, help="seat the models round, so that not always the same one plays the trumpet"); q.add_argument("--agreed", default=""); q.add_argument("--effort", default="low"); q.add_argument("--second", default="", help="again,said,heard,barge: the same band goes on into each of them"); q.add_argument("--third", action="store_true", help="after 'heard', the same band goes on into a third set"); q.add_argument("--scene", default="", help="a json file: text for the rules, and a cue for some rounds"); a = q.parse_args(); a.scene = json.loads(Path(a.scene).read_text()) if a.scene else None; asyncio.run(main(a))
