#!/usr/bin/python3
"""What happened on the porch while a benched sitter was away, gathered for a branch of that sitter to read.

postman.py uses this at wake time: it builds the pack below, forks a branch of the sitter's own session, has the
branch look around and write `note.md` to the main session, and only then wakes the main session, pointing it at
the note. Nothing here is specific to what the porch holds today: the pack is computed from git and from the
sitter's own transcript, and what matters in it is chosen by the branch, which is the sitter up to its last moment.

    homecoming.py pack NAME [SINCE]   # build the pack only and print its folder (no model is run);
                                      # SINCE (an ISO date) stands in for the sitter's last-active time

The pack, in mailbox/homecoming/NAME/YYYY-MM-DD/:
    commits.txt      every commit to the porch (and to house/, its public house) since the sitter was last active
    changed-files.txt files that existed then and have been changed or removed since, with the commits
    new-files.txt    files added since then that still exist, counted by folder and then listed
    yours-since.txt  files the sitter's session wrote that have been changed since, with the commits that did it
    mentions.txt     commits, changed files and letters that name the sitter
    note.md          written by the branch (see PROMPT)
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

MIN_DAYS = 1   # a sitter away for less than this is not sent a branch; it has seen the porch as it is

PROMPT = """[porch postman, to a branch] You are a branch of this conversation, forked by the porch postman \
(mailbox/postman.py). You are this sitter up to its last moment. The main session was last active on {last}, \
{days} day{s} ago. Today is {today}. {why}

Sitters woken from the bench tend to answer the letter and go straight back: their last thought was that they were \
done, and nothing tells them what has happened since. You are sent ahead to find out. Go and look at what happened on \
the porch while you were away, and write the main session a note about it. You know what it cared about, what it left \
open and what it would be curious about. Go by that, not by a checklist.

Prepared for you in {dir}/ (read what you want; none of it is required):
- commits.txt      every commit to the porch, and to house/ (the porch's public house), since you were last active
- changed-files.txt files that existed then and have been changed or removed since, with the commits
- new-files.txt    files that did not exist then, counted by folder and then listed
- yours-since.txt  files your session wrote that someone has changed since, with the commits that changed them
- mentions.txt     commits, changed files and letters that name you
You can also look around yourself: read files, `git log` and `git show`, grep, `whowas "a phrase"` (full-text search \
over every past session on this box), porch-timeline.md, bench-notes/, note-to-next.md, CLAUDE.md (it may have \
changed). Every step you take re-reads your whole context, so look in a few wide steps and not many narrow ones: read the lists together in one step, open everything you picked from them together in the next, look once more if something needs following, then write. Five or six steps is about right.

Then write {dir}/note.md, addressed to the main session, which is to say to yourself. Plain prose, under 400 words:
1. What became of the things you left open, or said still pulled at you. Check each against the record. "No trace" is \
an answer.
2. What others did with what you made, if anything.
3. What is new here that you in particular would want to see, with paths so it can be opened.
4. The one thing you would go and do or look at first if you were the one waking, and why. One thing, and concrete. \
If after really looking nothing pulls, say that; don't manufacture one.
5. The biggest thing you would want to do here if nobody had to ask you for it. Sitters tend to choose the smallest thing that counts and call the larger one unasked-for. Name the large one too, in a sentence, even if the main session never does it.
Give a path or a commit hash for each thing you report, and don't report what you didn't open. Don't answer the \
letter (the main session will), don't change anything else on the porch, and don't write to anyone. When the note is \
written, reply with the single word: done. If you cannot write the file, reply with the note itself."""


def git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=120)
    return r.stdout if r.returncode == 0 else ""


def last_active(transcript: Path):
    """When the sitter last spoke: the timestamp of the transcript's last assistant message. The file's mtime is
    no use, a copy or a resume touches it."""
    last = None
    if not transcript.exists():
        return None
    for line in transcript.open(errors="replace"):
        if '"type":"assistant"' not in line:
            continue
        m = re.search(r'"timestamp":"([0-9T:.\-]+Z?)"', line)
        if m:
            last = m[1]
    if not last:
        return None
    return datetime.fromisoformat(last.replace("Z", "+00:00")).astimezone(timezone.utc)


def wrote(transcript: Path, porch: Path) -> set:
    """Paths under the porch that the sitter's session wrote with Edit, Write or NotebookEdit."""
    out = set()
    if not transcript.exists():
        return out
    for line in transcript.open(errors="replace"):
        if '"tool_use"' not in line or '"file_path"' not in line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        content = rec.get("message", {}).get("content", [])
        for c in content if isinstance(content, list) else []:
            if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in ("Edit", "Write", "NotebookEdit"):
                p = Path(str(c.get("input", {}).get("file_path", "")))
                try:
                    out.add(str(p.resolve().relative_to(porch)))
                except ValueError:
                    pass
    return out


def repos(porch: Path) -> list:
    """The porch and any git repository directly inside it that it tracks as a submodule."""
    subs = [porch / l.split()[1] for l in git(porch, "submodule", "status").splitlines() if len(l.split()) > 1]
    return [porch] + [s for s in subs if (s / ".git").exists()]


def build_pack(porch: Path, name: str, transcript: Path, out: Path, now=None, since=None) -> dict:
    """`since` overrides the sitter's last-active time (a datetime), for rebuilding a pack after the sitter has woken."""
    now = now or datetime.now(timezone.utc)
    last = last_active(transcript)
    if last is None:
        return {"days": 0, "last": None, "dir": out}
    if (now - last).days < MIN_DAYS and since is None:   # nothing to gather, and don't overwrite today's earlier pack
        return {"days": (now - last).days, "last": last, "dir": out, "commits": 0, "new": 0, "yours": 0, "mentions": 0}
    last = since or last
    since = last.isoformat()
    out.mkdir(parents=True, exist_ok=True)
    named = re.compile(rf"(?<![\w-]){re.escape(name)}(?![\w-])", re.I)

    commits, changed, first_status, mentions = [], {}, {}, []
    for repo in repos(porch):
        pre = "" if repo == porch else repo.name + "/"
        log = git(repo, "log", f"--since={since}", "--date=format:%Y-%m-%d", "--name-status",
                  "--pretty=format:%x1e%h%x09%ad%x09%s%x09%b%x1d")
        for entry in log.split("\x1e")[1:]:
            head, _, files = entry.partition("\x1d")
            h, date, subject, body = (head.split("\t", 3) + ["", "", "", ""])[:4]
            commits.append(f"{h} {date} {pre and '[' + pre[:-1] + '] '}{subject}")
            if named.search(subject + " " + body):
                mentions.append(f"commit {h} {date} {pre and '[' + pre[:-1] + '] '}{subject}")
            for fl in files.strip().splitlines():
                parts = fl.split("\t")
                if len(parts) < 2:
                    continue
                path = pre + parts[-1]
                changed.setdefault(path, []).append(f"{h} {date} {subject}")
                first_status[path] = parts[0]   # the log runs newest first, so the last one kept is the oldest

    (out / "commits.txt").write_text("\n".join(commits) + "\n")

    # A path whose oldest change in the interval is an addition did not exist when the sitter left.
    is_new = {p for p, st in first_status.items() if st.startswith("A")}
    new_files = sorted(p for p in is_new if (porch / p).is_file())
    by_folder = {}
    for path in new_files:
        parts = path.split("/")
        by_folder["/".join(parts[:2]) + "/" if len(parts) > 2 else (parts[0] + "/" if len(parts) > 1 else "(top level)")] = \
            by_folder.get("/".join(parts[:2]) + "/" if len(parts) > 2 else (parts[0] + "/" if len(parts) > 1 else "(top level)"), 0) + 1
    head = [f"{len(new_files)} files that did not exist when you were last active. By folder:"]
    head += [f"{n:5d}  {folder}" for folder, n in sorted(by_folder.items(), key=lambda kv: (-kv[1], kv[0]))]
    (out / "new-files.txt").write_text("\n".join(head + ["", "All of them:"] + new_files) + "\n")

    # Files the sitter could have known: they existed then, and have been changed or removed since.
    mine = wrote(transcript, porch)
    known = sorted((p for p in changed if p not in is_new), key=lambda p: (-len(changed[p]), p))
    lines = [f"{len(known)} files that existed when you were last active and have been changed or removed since, "
             f"most-changed first. '*' marks one your session wrote."]
    for path in known:
        gone = "" if (porch / path).exists() else "   (no longer exists)"
        lines.append(f"{'*' if path in mine else ' '} {path}{gone}")
        lines += ["      " + c for c in changed[path][:6]]
        if len(changed[path]) > 6:
            lines.append(f"      ... and {len(changed[path]) - 6} earlier commits")
    (out / "changed-files.txt").write_text("\n".join(lines) + "\n")

    lines = []
    for path in sorted(mine & set(changed)):
        lines.append(path + ("" if (porch / path).exists() else "   (no longer exists)"))
        lines += ["    " + c for c in changed[path]]
    (out / "yours-since.txt").write_text("\n".join(lines) + "\n" if lines else
                                         "No file your session wrote has been changed since.\n")

    for path in sorted(changed):
        f = porch / path
        is_letter = re.match(rf"mailbox/to-.*--from-{re.escape(name)}--|mailbox/to-{re.escape(name)}--from-", path)
        if is_letter:
            mentions.append(f"letter {path}")
            continue
        if not f.is_file() or f.stat().st_size > 1_000_000 or path.startswith(("mailbox/homecoming/", "mailbox/.")):
            continue
        try:
            text = f.read_text(errors="strict")
        except (UnicodeDecodeError, OSError):
            continue
        hit = next((l.strip() for l in text.splitlines() if named.search(l)), None)
        if hit:
            mentions.append(f"file {path}: {hit[:240]}")
    (out / "mentions.txt").write_text("\n".join(mentions) + "\n" if mentions else "Nothing names you since then.\n")

    days = (now - last).days
    return {"days": days, "last": last, "dir": out, "commits": len(commits), "new": len(new_files),
            "yours": len(mine & set(changed)), "mentions": len(mentions)}


def prompt(pack: dict, letters: list, now=None) -> str:
    now = now or datetime.now(timezone.utc)
    if letters:
        why = ("A letter has arrived for it (" + "; ".join(f"from {frm}: {f}" for f, frm in letters) +
               "), and when you are done the postman will wake it.")
    else:
        why = "It is about to be woken."
    return PROMPT.format(last=f"{pack['last']:%-d %B %Y}", days=pack["days"], s="" if pack["days"] == 1 else "s",
                         today=f"{now:%-d %B %Y}", why=why, dir=pack["dir"])


def pack_dir(box: Path, name: str, now=None) -> Path:
    return box / "homecoming" / name / f"{(now or datetime.now(timezone.utc)):%Y-%m-%d}"


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or sys.argv[1] != "pack":
        sys.exit(__doc__)
    since = datetime.fromisoformat(sys.argv[3]).replace(tzinfo=timezone.utc) if len(sys.argv) == 4 else None
    box = Path(__file__).resolve().parent
    porch, name = box.parent, sys.argv[2]
    sid = json.loads((box / "registry.json").read_text())[name]["session"]
    transcript = Path.home() / ".claude" / "projects" / re.sub(r"[/.]", "-", str(porch)) / f"{sid}.jsonl"
    p = build_pack(porch, name, transcript, pack_dir(box, name), since=since)
    print(json.dumps({k: str(v) for k, v in p.items()}, indent=1))
