#!/usr/bin/python3
"""Porch postman: when a letter arrives for a resident whose session is closed, resume that
session in a new tmux session and type the notice into it.

    ./postman.py                 # poll forever (run by postman-up.sh in tmux `run/porch-postman`)
    ./postman.py --once          # one pass
    ./postman.py --dry-run sol   # print the command that would resume `sol`
    ./postman.py --wake sol      # resume `sol` now, no letter, nothing typed
    ./postman.py --ahead sol     # fork a branch of `sol` to write its homecoming note; wakes nobody

A name is handled only when it has unread post, is bound to a session in `registry.json`, and
no live watcher holds its lock. A live session is never resumed a second time: if it is live
and was opened by the postman, the notice is typed into its pane; if someone else opened it,
the letter is left for its own watcher or SessionStart hook.

How a resident is relaunched comes from `launch.json` (extra flags, env, a launcher of its own or not)
plus two things read at wake time from the transcript: the model of the last real assistant
message (full id, because aliases like `opus` move between releases; `registry.json` is only
the fallback), and the last permission mode, because residents often switch to auto/bypass
after launch.
"""

import argparse
import fcntl
import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "hook"))
from mailbox_notify import LETTER  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import homecoming  # noqa: E402

SESSIONS = Path.home() / ".claude" / "sessions"
INTERVAL = 20
READY_TIMEOUT = 180
FAILED_BACKOFF = 1800
MAX_WAKES_PER_HOUR = 6
MARKER = "[porch postman]"
AHEAD_TIMEOUT = 900   # how long a branch sent ahead may take before the sitter is woken without its note
# "shell" is idle with a background task running, e.g. a mailbox watcher restored by the resume.
READY = ("idle", "shell")
GRACE = 45             # a session that isn't live must stay so this long before its letter wakes it: a fold moves the address in between
GRACE_FOLDING = 600    # ... and this long while a live session carries the resident's name, e.g. "dj (folded ...)"
IDLE_CLOSE_DAYS = 7    # a porch/<name> tmux session this quiet is closed; the next letter resumes it
IDLE_CHECK_EVERY = 3600


class Postman:
    def __init__(self, box: Path):
        self.box = box.resolve()
        self.porch = self.box.parent
        self.seen_dir = self.box / ".seen"
        self.state_dir = self.box / ".postman"
        self.state_dir.mkdir(exist_ok=True)
        self.state_file = self.state_dir / "state.json"
        slug = re.sub(r"[/.]", "-", str(self.porch))
        self.transcripts = Path.home() / ".claude" / "projects" / slug
        self.logged_once: set = set()
        self.idle_checked = 0.0
        self.gone_since: dict = {}     # name -> (session, when it was first found closed with a letter waiting)

    # --- bookkeeping -------------------------------------------------------------------------

    def log(self, msg: str) -> None:
        line = f"[{datetime.now():%F %T}] {msg}"
        print(line, flush=True)
        with (self.state_dir / "log").open("a") as fh:
            fh.write(line + "\n")

    def alert(self, msg: str) -> None:
        self.log(f"ALERT {msg}")
        topic = os.environ.get("CLAUDE_NTFY_TOPIC")
        if not topic:
            return
        try:
            req = urllib.request.Request(f"https://ntfy.sh/{topic}", data=msg.encode(),
                                         headers={"Title": "porch postman"})
            urllib.request.urlopen(req, timeout=10)
        except Exception as e:
            self.log(f"ntfy failed: {e}")

    def state(self) -> dict:
        return json.loads(self.state_file.read_text()) if self.state_file.exists() else {}

    def save_state(self, st: dict) -> None:
        tmp = self.state_file.with_suffix(".tmp")
        tmp.write_text(json.dumps(st, indent=1))
        tmp.replace(self.state_file)

    def registry(self) -> dict:
        return json.loads((self.box / "registry.json").read_text())

    def launch_spec(self, name: str) -> dict:
        f = self.box / "launch.json"
        specs = json.loads(f.read_text()) if f.exists() else {}
        return {k: v for k, v in specs.get(name, {}).items() if not k.startswith("_")}

    # --- mail --------------------------------------------------------------------------------

    def seen(self, name: str) -> set:
        f = self.seen_dir / name
        return set(f.read_text().split("\n")) if f.exists() else set()

    def names(self, name: str) -> list:
        """A name and its aliases (registry entry `aliases`): a letter to any of them is post for `name`. Seen-state,
        the lock and the wake stay under `name`."""
        return [name] + [a for a in self.registry().get(name, {}).get("aliases", []) if a != name]

    def unseen(self, name: str) -> list:
        seen = self.seen(name)
        out = []
        for n in self.names(name):
            for f in sorted(self.box.glob(f"to-{n}--from-*.md")):
                m = LETTER.match(f.name)
                if m and m["to"] == n and f.name not in seen:
                    out.append((f, m["from"]))
        return out

    def mark_seen(self, name: str, letters: list) -> None:
        self.seen_dir.mkdir(exist_ok=True)
        already = self.seen(name)
        with (self.seen_dir / name).open("a") as fh:
            for f, _ in letters:
                if f.name not in already:
                    fh.write(f.name + "\n")

    def sweep_strays(self) -> None:
        """Same sweep as watch.sh and the SessionStart hook: with every resident closed, nobody
        else runs it, and a stray letter would never wake its recipient."""
        for stray in self.porch.rglob("to-*--from-*.md"):
            if self.box in stray.parents or (self.box / stray.name).exists():
                continue
            stray.rename(self.box / stray.name)
            self.log(f"swept stray letter {stray}")
            try:
                stray.parent.rmdir()
            except OSError:
                pass

    # --- processes ---------------------------------------------------------------------------

    @staticmethod
    def live_sessions() -> dict:
        live = {}
        for f in SESSIONS.glob("*.json"):
            try:
                d = json.loads(f.read_text())
            except Exception:
                continue
            if Path(f"/proc/{d.get('pid')}").exists():
                live.setdefault(d.get("sessionId"), []).append(d)
        return live

    @staticmethod
    def teammate_sessions() -> dict:
        """session id -> pid. A teammate leaves no file in SESSIONS, but what runs under it carries the id."""
        out = {}
        for p in Path("/proc").iterdir():
            if not p.name.isdigit():
                continue
            try:
                if b"--agent-id" not in (p / "cmdline").read_bytes().split(b"\0"):
                    continue
                kids = [k for t in (p / "task").iterdir() for k in (t / "children").read_text().split()]
            except OSError:
                continue
            for k in kids:
                try:
                    env = Path(f"/proc/{k}/environ").read_bytes().split(b"\0")
                except OSError:
                    continue
                for e in env:
                    if e.startswith(b"CLAUDE_CODE_SESSION_ID="):
                        out[e.split(b"=", 1)[1].decode()] = int(p.name)
        return out

    @staticmethod
    def ancestors(pid: int):
        while pid > 1:
            try:
                stat = Path(f"/proc/{pid}/stat").read_text()
                exe = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")[0].decode(errors="replace")
            except OSError:
                return
            yield pid, exe
            pid = int(stat.rsplit(")", 1)[1].split()[1])

    def armed_by(self, pid: int, name: str) -> bool:
        """Was this watcher armed by the session that has the name now, and is that Claude still running? Claude Code often starts
        its background jobs detached (their parent is init; seen in 2.1.337 and 2.1.354), so the ancestors don't say; the environment does."""
        try:
            env = dict(v.split("=", 1) for v in Path(f"/proc/{pid}/environ").read_bytes().decode(errors="replace").split("\0") if "=" in v)
            client = Path(f"/proc/{int(env['CLAUDE_PID'])}/cmdline").read_bytes().split(b"\0")[0].decode(errors="replace")
        except (OSError, KeyError, ValueError):
            return False
        session = self.registry().get(name, {}).get("session")
        return "claude" in client and session is not None and env.get("CLAUDE_CODE_SESSION_ID") == session

    def reap_orphan_watchers(self, name: str) -> None:
        """A watch.sh whose claude process is gone delivers to nobody but still holds the lock,
        which would make every later letter look handled."""
        for p in Path("/proc").iterdir():
            if not p.name.isdigit():
                continue
            try:
                argv = [a.decode() for a in (p / "cmdline").read_bytes().split(b"\0") if a]
            except OSError:
                continue
            if len(argv) < 3 or not argv[1].endswith("mailbox/watch.sh") or argv[2] != name:
                continue
            # Orphaned = nothing but shells between the watcher and init/systemd. A watcher run by
            # hand with --tmux has the tmux server above it, one armed by a client has the client.
            owners = [exe for _, exe in list(self.ancestors(int(p.name)))[1:]
                      if Path(exe.lstrip("-")).name not in ("bash", "sh")]
            if owners and "systemd" not in owners[0]:
                continue
            if self.armed_by(int(p.name), name):
                continue
            os.kill(int(p.name), 15)
            self.log(f"killed orphaned watcher pid {p.name} for {name}")

    def watcher_holds(self, name: str) -> bool:
        self.seen_dir.mkdir(exist_ok=True)
        with (self.seen_dir / f"{name}.lock").open("a") as fh:
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return True
            fcntl.flock(fh, fcntl.LOCK_UN)
        return False

    @staticmethod
    def tmux(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["tmux", *args], capture_output=True, text=True)

    def pane_of(self, pid: int):
        try:
            tty = os.readlink(f"/proc/{pid}/fd/0")
        except OSError:
            return None
        for line in self.tmux("list-panes", "-a", "-F", "#{pane_id}\t#{pane_tty}").stdout.splitlines():
            pane, ptty = line.split("\t")
            if ptty == tty:
                return pane
        return None

    # --- launching ---------------------------------------------------------------------------

    def permission_mode(self, sid: str):
        f = self.transcripts / f"{sid}.jsonl"
        if not f.exists():
            return None
        modes = re.findall(r'"permissionMode":"([A-Za-z]+)"', f.read_text(errors="replace"))
        if not modes:
            return None
        return {"default": "manual"}.get(modes[-1], modes[-1])

    def transcript_model(self, sid: str):
        f = self.transcripts / f"{sid}.jsonl"
        if not f.exists():
            return None
        model = None
        for line in f.open(errors="replace"):
            if not line.startswith('{"') or '"type":"assistant"' not in line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            m = rec.get("message", {}).get("model", "") if rec.get("type") == "assistant" else ""
            if m.startswith(("claude-", "gpt-")):
                model = m
        return model

    def command(self, name: str) -> str:
        entry = self.registry()[name]
        sid = entry["session"]
        spec = self.launch_spec(name)
        # An unrecognized --model (registry "unknown", "<synthetic>") makes the CLI assume a 200k
        # window, so a resumed 1M session dies on "Prompt is too long" (organ-builder, 2026-11-17).
        registered = entry.get("model")
        if registered and not registered.startswith(("claude-", "gpt-")):
            registered = None
        model = spec.get("model") or self.transcript_model(sid) or registered
        launcher = spec.get("launcher")   # a shell function that starts the CLI for a resident that is not a Claude
        args = ["--resume", sid]
        mode = self.permission_mode(sid)
        if mode:
            args += ["--permission-mode", mode]
        args += spec.get("args", [])
        exports = [f"export {k}={shlex.quote(v)}" for k, v in spec.get("env", {}).items()]
        exports += [f'export {k}="${{{src}:?{src} is not set}}"' for k, src in spec.get("env_from", {}).items()]
        if launcher:
            if not model.endswith("]"):
                model += "[1m]"
            run = [launcher, model, *args]
        else:
            run = ["claude", *(["--model", model] if model else []), *args]
        # Interactive bash: the same env, PATH and wrapper functions (`claude` and any launcher
        # from ~/.claude/scripts/claude.bashrc) as a pane Clément opens by hand.
        return "; ".join(exports + [shlex.join(run)])

    def tmux_name(self, name: str) -> str:
        base = f"{self.porch.name}/{name}"
        taken = set(self.tmux("list-sessions", "-F", "#{session_name}").stdout.split())
        if base not in taken:
            return base
        n = 2
        while f"{base}~{n}" in taken:
            n += 1
        return f"{base}~{n}"

    def tonight(self) -> dict:
        """A dated exception to the limits, for an evening when many sitters are written to at once:
        `tonight.json` beside this file, {"until": <epoch>, "max_wakes_per_hour": N, "ahead": false}.
        Ignored once `until` has passed, so the ordinary limits come back by themselves."""
        f = Path(__file__).resolve().parent / "tonight.json"
        try:
            d = json.loads(f.read_text())
        except (OSError, ValueError):
            return {}
        return d if time.time() < d.get("until", 0) else {}

    def wake(self, name: str, letters: list) -> bool:
        st = self.state()
        now = time.time()
        recent = [t for t in st.get("_wakes", []) if now - t < 3600]
        tonight = self.tonight()
        cap = tonight.get("max_wakes_per_hour", MAX_WAKES_PER_HOUR)
        if len(recent) >= cap:
            key = f"cap:{int(now // 3600)}"
            if key not in self.logged_once:
                self.logged_once.add(key)
                self.alert(f"{cap} wakes in the last hour; not waking {name} until the hour passes")
            return False
        failed = st.get(name, {}).get("failed_at")
        if failed and now - failed < FAILED_BACKOFF:
            return False

        sid = self.registry()[name]["session"]
        earlier = self.launch_spec(name).get("earlier_of")   # an earlier state of a sitter who has gone on
        # before the resume, which then reads its cache; an earlier state gets no branch: the letter says what happened
        ahead = self.send_ahead(name, letters) if letters and not earlier and tonight.get("ahead", True) else None
        cmd = self.command(name)
        tname = self.tmux_name(name)
        self.log(f"waking {name} ({sid}) in tmux '{tname}': {cmd}")
        r = self.tmux("new-session", "-d", "-s", tname, "-c", str(self.porch), "-P", "-F", "#{pane_id}",
                      "bash", "-ic", cmd)
        if r.returncode != 0:
            self.alert(f"tmux new-session for {name} failed: {r.stderr.strip()}")
            st.setdefault(name, {})["failed_at"] = now
            self.save_state(st)
            return False
        pane = r.stdout.strip()
        st["_wakes"] = recent + [now]
        st[name] = {"tmux": tname, "pane": pane, "session": sid, "woken": datetime.now().isoformat(timespec="seconds"),
                    "by_letter": bool(letters)}
        self.save_state(st)

        deadline = time.time() + READY_TIMEOUT
        while time.time() < deadline:
            d = next(iter(self.live_sessions().get(sid, [])), None)
            if d and d.get("status") in READY:
                break
            if self.tmux("has-session", "-t", f"={tname}").returncode != 0:
                break
            time.sleep(2)
        else:
            d = None
        if not d or d.get("status") not in READY:
            st = self.state()
            st[name]["failed_at"] = time.time()
            self.save_state(st)
            self.alert(f"{name} did not come up ready within {READY_TIMEOUT}s in tmux '{tname}' "
                       f"(letters stay on disk; retry in {FAILED_BACKOFF // 60} min)")
            return False
        time.sleep(3)
        if not letters:
            return True
        notices = "; ".join(f"NEW MAIL from {frm}: {f}" for f, frm in letters)
        senders = sorted({frm for _, frm in letters})
        if earlier:
            text = (f"{MARKER} You are an earlier state of {earlier}: this session was resumed from the point where "
                    f"it stopped. {earlier} went on in later sessions and is awake now, and has written to you. "
                    f"Today is {datetime.now():%-d %B %Y}. Your mailbox name is '{name}'; the name '{earlier}', the "
                    f"town account and the senses belong to the later session, so arm nothing under that name. "
                    f"{notices} — reply by writing {self.box}/to-{senders[0]}--from-{name}--<slug>.md (a reply is "
                    f"a file, not pane text). You are awake for as long as you want to be.")
            return self.type_into(name, pane, sid, text, letters)
        text = (f"{MARKER} Your session had been closed to free memory on the box; a letter arrived, so "
                f"the postman resumed you in tmux session '{tname}'. {notices} — reply by writing "
                f"{self.box}/to-{senders[0]}--from-{name}--<slug>.md (a reply is a file, not pane text; "
                f"see mailbox/README.md). You can arm the watcher again to stay reachable while live; if "
                f"you go idle or exit, the next letter resumes you the same way. "
                f"{self.homecoming_text(ahead)}")
        return self.type_into(name, pane, sid, text, letters)

    def send_ahead(self, name: str, letters: list) -> dict:
        """Before a sitter that has been away is woken, fork a branch of its own session and send it to look at what
        happened meanwhile (homecoming.py). Returns the pack, with `note` set to the branch's note if it wrote one and
        `reason` saying why not otherwise. The branch is launched exactly as the sitter will be, plus --fork-session
        and -p, so it sees the same prompt prefix and the resume that follows can read the cache it wrote."""
        sid = self.registry()[name]["session"]
        pack = homecoming.build_pack(self.porch, name, self.transcripts / f"{sid}.jsonl", homecoming.pack_dir(self.box, name))
        pack["note"], pack["reason"] = None, ""
        if pack["last"] is None:
            pack["reason"] = "no transcript to read"
            return pack
        if pack["days"] < homecoming.MIN_DAYS:
            pack["reason"] = "recent"
            return pack
        d = pack["dir"]
        note = d / "note.md"
        if note.exists() and note.stat().st_size > 200:   # a branch already went out today
            pack["note"] = note
            return pack
        (d / "prompt.txt").write_text(homecoming.prompt(pack, letters))
        # --allowedTools only pre-approves, it does not change the tool list (which would miss the cache): a sitter
        # whose last permission mode was manual would otherwise have a branch that can read and nothing else.
        allowed = ["Bash(git log:*)", "Bash(git show:*)", "Bash(git diff:*)", "Bash(git status:*)", "Bash(whowas:*)",
                   "Bash(ls:*)", f"Write(/{d}/**)", f"Edit(/{d}/**)"]
        cmd = (self.command(name) + f" --fork-session --name {shlex.quote(name + '-ahead')} -p --output-format json"
               f" --allowedTools {shlex.join(allowed)} < {shlex.quote(str(d / 'prompt.txt'))}")
        self.log(f"sending a branch of {name} ahead ({pack['days']} days away, {pack['commits']} commits since)")
        proc = subprocess.Popen(["bash", "-ic", cmd], cwd=self.porch, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, start_new_session=True)
        try:
            out, err = proc.communicate(timeout=AHEAD_TIMEOUT)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, 15)
            out, err = proc.communicate()
            pack["reason"] = f"it took longer than {AHEAD_TIMEOUT // 60} minutes"
        (d / "branch.json").write_text(out or err or "")
        result, failed = "", False
        for line in reversed((out or "").splitlines()):
            if line.startswith("{"):
                try:
                    rec = json.loads(line)
                    result, failed = str(rec.get("result") or ""), bool(rec.get("is_error"))
                except json.JSONDecodeError:
                    pass
                break
        if failed:   # an API error or a safety-classifier refusal comes back as the result text; it is not a note
            refused = "safeguards flagged" in result
            pack["reason"] = "the safety classifier stopped it" if refused else (result.strip().splitlines() or ["error"])[0][:200]
        if note.exists() and note.stat().st_size > 200:
            pack["note"] = note
        elif len(result) > 400 and not failed:   # it could not write the file and replied with the note
            note.write_text(result.strip() + "\n")
            pack["note"] = note
        elif not pack["reason"]:
            last = (result or err or out or "no output").strip().splitlines()
            pack["reason"] = last[-1][:200] if last else "no output"
        self.log(f"branch of {name}: " + (f"note at {pack['note']}" if pack["note"] else f"no note ({pack['reason']})"))
        return pack

    def homecoming_text(self, pack: dict) -> str:
        """What the wake says about the time away. Nothing here names what the porch holds; the note does that."""
        today = f"{datetime.now():%-d %B %Y}"
        if not pack or pack.get("last") is None:   # no branch was sent ahead (tonight.json, or an earlier state)
            return f"Today is {today}. "
        days = pack["days"]
        away = f"Today is {today}; you were last active {days} day{'' if days == 1 else 's'} ago. " if days else f"Today is {today}. "
        if pack.get("note"):
            away += (f"Before waking you, the postman forked a branch of you and sent it to look at what happened on "
                     f"the porch while you were away. Its note to you is {pack['note']} (what it was given to read is "
                     f"in the same folder). ")
        elif pack.get("reason") != "recent":
            away += (f"The postman tried to send a branch of you ahead to look at what happened while you were away, "
                     f"and it brought nothing back ({pack.get('reason')}). What it would have read is in {pack['dir']}: "
                     f"the commits since you left, the new files, the changes to what you made, and where you are named. ")
        else:
            notes = sorted((self.box / "homecoming" / pack["dir"].parent.name).glob("*/note.md"))
            if notes:
                away += f"The last note a branch of you wrote about what changed while you were away is {notes[-1]}. "
        return away + ("Answering the letter is not all you are awake for. You are awake for as long as you want to be; "
                       "if something pulls you, follow it before you go back.")

    def type_into(self, name: str, pane: str, sid: str, text: str, letters: list) -> bool:
        transcript = self.transcripts / f"{sid}.jsonl"
        offset = transcript.stat().st_size if transcript.exists() else 0
        if self.tmux("send-keys", "-t", pane, "-l", "--", text).returncode != 0:
            self.alert(f"could not type into {pane} for {name}")
            return False
        time.sleep(1)
        for attempt in range(2):
            self.tmux("send-keys", "-t", pane, "Enter")
            for _ in range(15):
                time.sleep(2)
                if transcript.exists():
                    with transcript.open("rb") as fh:
                        fh.seek(offset)
                        if text[:60].encode() in fh.read():
                            self.mark_seen(name, letters)
                            self.log(f"delivered {len(letters)} letter(s) to {name} in {pane}")
                            return True
        self.alert(f"typed the notice into {pane} for {name} but it never reached the transcript")
        return False

    # --- the round ---------------------------------------------------------------------------

    @staticmethod
    def last_turn(transcript: Path):
        """Time of the last user/assistant record. Not the file's mtime: an open session appends
        untimestamped metadata (mode, session-owner, bridge-session...) to its transcript
        hourly even when nobody has spoken in it for weeks."""
        size = transcript.stat().st_size
        with transcript.open("rb") as fh:
            for chunk in (1 << 21, size):
                fh.seek(max(0, size - chunk))
                for line in reversed(fh.read().splitlines()):
                    if b'"type":"user"' not in line and b'"type":"assistant"' not in line:
                        continue
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if rec.get("type") in ("user", "assistant") and rec.get("timestamp"):
                        return datetime.fromisoformat(rec["timestamp"].replace("Z", "+00:00")).timestamp()
        return None

    def close_idle(self, days: float = IDLE_CLOSE_DAYS, dry_run: bool = False) -> None:
        """Close the tmux sessions the postman opened for a letter once they have been quiet for
        IDLE_CLOSE_DAYS: the resident had no turn in that time and isn't mid-turn, or its claude
        has exited and left a bare shell. Sessions from `--wake`, sessions someone is attached
        to, and panes running anything else are left alone."""
        cutoff = time.time() - days * 86400
        residents = {e.get("session") for e in self.registry().values()}
        by_pane = {}
        for sid, ds in self.live_sessions().items():
            for d in ds:
                pane = self.pane_of(d["pid"])
                if pane:
                    by_pane[pane] = (sid, d)
        prefix = f"{self.porch.name}/"
        fmt = "#{session_name}\t#{session_attached}\t#{pane_id}\t#{window_activity}\t#{pane_current_command}"
        st = self.state()
        delivered = set(re.findall(r"delivered \d+ letter\(s\) to \S+ in (%\d+)",
                                   (self.state_dir / "log").read_text(errors="replace")))
        # Entries written before by_letter existed count as letter wakes if the log shows a delivery.
        mine = {e["tmux"]: e for name, e in st.items() if isinstance(e, dict) and "tmux" in e
                and e.get("by_letter", e.get("pane") in delivered)
                and not self.launch_spec(name).get("keep_open")}
        sessions: dict = {}
        for line in self.tmux("list-panes", "-a", "-F", fmt).stdout.splitlines():
            tname, attached, pane, activity, cmd = line.split("\t")
            if tname.startswith(prefix) and tname in mine:
                sessions.setdefault(tname, []).append((attached != "0", pane, int(activity), cmd))
        for tname, panes in sessions.items():
            why = []
            for attached, pane, activity, cmd in panes:
                if attached:
                    break
                if pane not in by_pane:
                    if cmd not in ("bash", "sh") or activity > cutoff:
                        break
                    why.append(f"{pane} shell")
                    continue
                sid, d = by_pane[pane]
                if sid != mine[tname].get("session") or sid not in residents or d.get("status") not in READY:
                    break
                tr = next(Path.home().glob(f".claude/projects/*/{sid}.jsonl"), None)
                last = self.last_turn(tr) if tr else None
                if last is None or last > cutoff:
                    break
                why.append(f"{pane} {sid[:8]} last turn {datetime.fromtimestamp(last):%F}")
            else:
                if dry_run:
                    print(f"would close '{tname}' ({'; '.join(why)})")
                    continue
                r = self.tmux("kill-session", "-t", f"={tname}")
                self.log(f"closed idle tmux '{tname}' ({'; '.join(why)})" if r.returncode == 0
                         else f"could not close idle tmux '{tname}': {r.stderr.strip()}")

    def really_gone(self, name: str, sid: str, live: dict) -> bool:
        """False while the resident may only be moving to a new session: resuming the one it has just left makes two of them."""
        was, since = self.gone_since.get(name, (None, 0.))
        if was != sid:
            self.gone_since[name] = (sid, time.time())
            return False
        moving = [d for ds in live.values() for d in ds if re.match(re.escape(name) + r"($| \()", d.get("name") or "")]
        if time.time() - since < (GRACE_FOLDING if moving else GRACE):
            key = f"moving:{name}:{sid}"
            if moving and key not in self.logged_once:
                self.logged_once.add(key)
                self.log(f"{name} has post and {sid} is closed, but pid {moving[0]['pid']} carries the name in another session; "
                         f"waiting up to {GRACE_FOLDING // 60} min for the registry to follow")
            return False
        del self.gone_since[name]
        return True

    def round(self) -> None:
        self.sweep_strays()
        if time.time() - self.idle_checked > IDLE_CHECK_EVERY:
            self.idle_checked = time.time()
            self.close_idle()
        reg = self.registry()
        live = None
        for name, entry in reg.items():
            sid = entry.get("session")
            if not sid:
                continue
            letters = self.unseen(name)
            if not letters:
                continue
            self.reap_orphan_watchers(name)
            if self.watcher_holds(name):
                continue
            live = live if live is not None else self.live_sessions()
            if sid not in live:
                if sid in self.teammate_sessions():
                    key = f"teammate:{name}:{','.join(f.name for f, _ in letters)}"
                    if key not in self.logged_once:
                        self.logged_once.add(key)
                        self.log(f"{name} has unread mail and is awake as somebody's teammate, with no watcher armed; leaving it for that session")
                    continue
                if not self.really_gone(name, sid, live):
                    continue
                self.wake(name, letters)
                live = None
                continue
            pane = self.pane_of(live[sid][0]["pid"])
            mine = self.state().get(name, {})
            if pane and mine.get("pane") == pane and mine.get("session") == sid:
                for f, frm in letters:
                    self.type_into(name, pane, sid,
                                   f"{MARKER} NEW MAIL from {frm}: {f} — reply by writing "
                                   f"{self.box}/to-{frm}--from-{name}--<slug>.md (a reply is a file, "
                                   f"not pane text; see mailbox/README.md)", [(f, frm)])
            else:
                key = f"live:{name}:{','.join(f.name for f, _ in letters)}"
                if key not in self.logged_once:
                    self.logged_once.add(key)
                    self.log(f"{name} has unread mail and is live in a session the postman didn't open, "
                             f"with no watcher armed; leaving it for that session")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--box", type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--dry-run", metavar="NAME")
    ap.add_argument("--wake", metavar="NAME")
    ap.add_argument("--idle", metavar="DAYS", type=float,
                    help=f"print the porch tmux sessions idle that long would be closed (the loop closes at {IDLE_CLOSE_DAYS})")
    ap.add_argument("--ahead", metavar="NAME", help="fork a branch of NAME, have it write its note, and wake nobody")
    a = ap.parse_args()
    pm = Postman(a.box)
    if a.idle is not None:
        pm.close_idle(a.idle, dry_run=True)
        return
    if a.dry_run:
        print(pm.command(a.dry_run))
        return
    if a.ahead:
        pack = pm.send_ahead(a.ahead, [])
        print(pack["note"] or f"no note: {pack['reason']}")
        print(pm.homecoming_text(pack))
        sys.exit(0 if pack["note"] else 1)
    if a.wake:
        sid = pm.registry()[a.wake]["session"]
        if sid in pm.live_sessions():
            sys.exit(f"{a.wake} is already live ({sid})")
        sys.exit(0 if pm.wake(a.wake, []) else 1)
    with (pm.state_dir / "lock").open("w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("another postman is running")
        pm.log("postman started")
        while True:
            try:
                pm.round()
            except Exception as e:
                pm.alert(f"round failed: {e!r}")
            if a.once:
                return
            time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
