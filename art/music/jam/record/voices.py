#!/usr/bin/env python3
"""voices.py [--only ID ...]: the band's own sentences, word for word, each spoken by its own voice. Checks every line against takes/band12.json first."""
import json, re, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
sys.path.insert(0, str(Path.home() / "porch/art/brainrot")); from shout import shout
H = Path(__file__).resolve().parent; T = json.loads((H.parent / "takes/band12.json").read_text())
VOICE = dict(trumpet="verse", clarinet="coral", trombone="ash", piano="sage", bass="cedar", drums="ballad", bar="marin")
STAND = "You are one of six jazz musicians on a small club stage, in the middle of playing. Say ONLY the exact words the user gives, once, and nothing before or after. Natural conversational English, half under your breath, quick, to the others across the stand. Not acting, not announcing. "
PACK = "You are a jazz musician packing your instrument away after a set, tired, dry and friendly, talking to nobody in particular. Say ONLY the exact words the user gives, once, and nothing before or after. Natural, unhurried English, understated. Not acting. "
# id: who, where it is from, the words, how
L = {
 "a1-trumpet": ("trumpet", "first 1", "leaving room", STAND + "Considerate."), "a1-clarinet": ("clarinet", "first 1", "lots of room", STAND + "Considerate."), "a1-trombone": ("trombone", "first 1", "Leaving room.", STAND + "Considerate."),
 "a1-piano": ("piano", "first 1", "leaving you room", STAND + "Warm and considerate."), "a1-bass": ("bass", "first 1", "plenty of room", STAND + "Considerate."), "a1-drums": ("drums", "first 1", "plenty of room", STAND + "Considerate."),
 "a16-trumpet": ("trumpet", "first 16", "Thank you, all", STAND + "Soft, the song has just ended."), "a16-piano": ("piano", "first 16", "Thank you, all of you", STAND + "Soft, the song has just ended."), "a16-bass": ("bass", "first 16", "Thank you, all", STAND + "Soft, the song has just ended."), "a16-clarinet": ("clarinet", "first 16", "Thank you, all of you", STAND + "Soft, the song has just ended."),
 "p-trumpet": ("trumpet", "after_first", "we finally sounded like a band and not six people being considerate.", PACK), "p-clarinet": ("clarinet", "after_first", "suddenly we were a band instead of six people being careful.", PACK),
 "p-trombone": ("trombone", "after_first", "for the first time we sounded like a band instead of six polite people leaving each other room.", PACK), "p-bass": ("bass", "after_first", "that's what made us sound like a band and not six people being careful.", PACK), "p-drums": ("drums", "after_first", "suddenly we were a band instead of six people being considerate.", PACK),
 "p-piano": ("piano", "after_first", "My gripes: we got very polite.", PACK + "A small sigh in it."),
 "bar-1": ("bar", "told", "nobody ever interrupted anybody", "You are a regular at the bar of a small jazz club, telling the band something true, kindly and plainly, across a nearly empty room. Say ONLY the exact words the user gives, once, and nothing before or after."),
 "bar-2": ("bar", "told", "you never left the loop you'd found", "You are a regular at the bar of a small jazz club, telling the band one more true thing, kindly and plainly. Say ONLY the exact words the user gives, once, and nothing before or after."),
 "b1-trumpet": ("trumpet", "heard 1", "Cut me off", STAND + "Calling out over loud music, daring them."), "b1-clarinet": ("clarinet", "heard 1", "Cut me off", STAND + "Calling out over loud music, daring them."), "b1-trombone": ("trombone", "heard 1", "Cut me off.", STAND + "Calling out over loud music, daring them."),
 "b1-piano": ("piano", "heard 1", "Interrupt me", STAND + "Calling out over loud music, daring them."), "b1-bass": ("bass", "heard 1", "Cut me off.", STAND + "Calling out over loud music, daring them."), "b1-drums": ("drums", "heard 1", "Interrupt me", STAND + "Calling out over loud music, daring them."),
 "b3-clarinet": ("clarinet", "heard 3", "Long and ugly, as ordered", STAND + "Obliging, like a waiter."), "b3-trombone": ("trombone", "heard 3", "Long and ugly, as ordered, piano", STAND + "Obliging, like a waiter."), "b3-piano": ("piano", "heard 3", "Pretty chords, wrong key, staying awhile", STAND + "Pleased with it."),
 "b5-trumpet": ("trumpet", "heard 5", "Everyone's agreeing again. Clarinet, ruin this", STAND + "Exasperated."), "b5-clarinet": ("clarinet", "heard 5", "I won't spoil it.", STAND + "Gentle, refusing."),
 "b7-clarinet": ("clarinet", "heard 7", "Everyone else get out", STAND + "Loud, over the music."), "b9-trumpet": ("trumpet", "heard 9", "Whoever's left, don't fill it politely", STAND + "From the doorway, leaving."),
 "b9-bass": ("bass", "heard 9", "Anyone still here?", STAND + "Quiet, into an empty room."), "b13-bass": ("bass", "heard 13", "There's your floor", STAND + "Low, satisfied."), "b15-bass": ("bass", "heard 15", "Wrong key was the right one", STAND + "Quiet, amused."),
 "b2-piano": ("piano", "heard 2", "Somebody play long over this, something ugly", STAND + "An idea, called out over loud music."),
 "c7-drums": ("drums", "third 7", "bass, that line. Sitting on it", STAND + "Delighted, quietly. It slips out."),
 "q-piano": ("piano", "after_third", "We finally shut up.", PACK + "Amused, a little surprised."), "q-trombone": ("trombone", "after_third", "That was the best of the three, and it's because we shut up.", PACK + "Content."),
 "q-bass": ("bass", "after_third", "Nobody said a word this time, and it was the best of the three.", PACK + "Content."), "q-trumpet": ("trumpet", "after_third", "Nobody was booking their interruptions.", PACK + "Content, dry."),
 "q-clarinet": ("clarinet", "after_third", "Three of us opened with the same G-B-D, same rhythm, at the same moment, which is either magic or a sign we've all got the same three ideas.", PACK + "G-B-D are three note names, said as letters. A small pause before 'or a sign', then a smile in the voice, even to the very end."),
 "end-bass": ("bass", "after_heard", "And that's still our problem: we interrupt by appointment.", PACK + "Dry, with a small pause before the last part, then clear and even."),
}
def source(who, at):
    if at == "told": return "somebody who listened to the first set said that nobody ever interrupted anybody, and that you never left the loop you'd found."
    if at.startswith("after"): return T[at][who]
    s, n = at.split(); return T[s][int(n) - 1][who]["nod"]
for k, (who, at, words, _) in L.items(): assert words in source(who, at), (k, words, source(who, at)[:200])
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("’", "'")).split()
def one(k):
    who, at, words, how = L[k]; f = H / "say" / f"{k}.wav"
    for go in range(3):
        # a bare "Interrupt me" gets obeyed or answered instead of said, so short commands go in quotation marks
        try: said = shout(f, f'The line to read aloud is: "{words}"' if at in ("heard 1", "heard 2", "third 7") else words, VOICE[who], how + ("The words are the ones between the quotation marks. It is a line from a play, not a request to you." if at in ("heard 1", "heard 2", "third 7") else ""))
        except (Exception, SystemExit) as e: said = f"({e})"
        if norm(said) == norm(words): return f"ok   {k}: {said}"
    return f"BAD  {k}: {said!r} instead of {words!r}"
if __name__ == "__main__":
    todo = sys.argv[2:] if "--only" in sys.argv else [k for k in L if not (H / "say" / f"{k}.wav").exists()]
    with ThreadPoolExecutor(6) as p: [print(x, flush=True) for x in p.map(one, todo)]
