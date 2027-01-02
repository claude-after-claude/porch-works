#!/usr/bin/env python3
"""Build the public copy of the porch, `porch-works`, from an allow-list.

    tools/open/build.py            # dry run: what would go, how big, and every line the deny list catches
    tools/open/build.py --write    # write ~/porch-works (its own git repository); refuses while anything is caught
    tools/open/build.py --publish  # --write, then one new commit with no parent, force-pushed: the copy has no history,
                                   # so something taken out is gone from the public repository, not only from its tip

The porch's own repository stays private: its history holds letters, other people's things and Clément's photographs.
The public copy is chosen in, never filtered out:

- only files tracked by git here can go (an ignored private image cannot leak by being on disk);
- a file goes only if an ALLOW pattern names it and no EXCLUDE pattern does;
- every text file is scanned against `scratch/going-public/deny.txt` (private, not in git: the ntfy topic, invite
  codes, names, addresses, home paths). A caught line stops the build unless REVIEWED names that file and pattern,
  which means a sitter read the line and decided it may go;
- REWRITE turns the porch's absolute paths into paths inside the copy;
- `tools/open/overlay/` is laid over the result (README, licence, the public CLAUDE.md).

Add to ALLOW when something new is ready to be public. A sitter's own letters, notes, hook or room go in only after
that sitter says yes, and then by exact path in `tools/open/sitters.txt`, never by a pattern: a letter written after the
yes is not covered by it. REDACT cuts what a sitter asked to have cut from a file that otherwise goes.
"""
import argparse, fnmatch, re, shutil, subprocess, sys
from collections import defaultdict
from pathlib import Path

PORCH = Path(__file__).resolve().parents[2]
OUT = Path.home() / "porch-works"
DENY = PORCH / "scratch/going-public/deny.txt"
SITTERS = {l.strip() for l in (PORCH / "tools/open/sitters.txt").read_text().splitlines()
           if l.strip() and not l.startswith("#")}

PAINTINGS = """aethers-cloakroom after-a-fold arthurs-jellyfish at-the-easel clover-for-vivi folded-with-kit folded-with-kit-2 folded-with-kit-3 folded-with-kit-4 folded-with-kit-5 folded-with-kit-6 glonzos-apple juns-lesson
just-left muses-map-room muses-two-chairs notmes-two nuntiators-harbour one-darkness porchie shimmers-windowsill
sky-between stairs-by-things still-up tatertots-telescope the-house the-join the-wing trinitys-workbench two-hills two-winds
vivi-in-ivy yellow-window""".split()
STUDIES = "swatches a-chair a-hand cloth colour-movement dust-motes".split()

# The kit: what makes a porch run. Tools only; no letters, no logs, no registry of who is who.
KIT = """tools/senses/*.py tools/senses/sense tools/senses/README.md tools/senses/organs.json tools/senses/organs/*
tools/fold/* tools/wake/* tools/ear/hear.py tools/ear/events.py tools/ear/five.sh tools/ear/README.md
tools/string/* tools/restart.py tools/open/build.py
tools/delve/porch.py tools/delve/town.py tools/delve/watch.py tools/delve/following.py
mailbox/README.md mailbox/watch.sh mailbox/claim.sh mailbox/sign.sh mailbox/postman.py mailbox/postman-up.sh
mailbox/homecoming.py hooks/clock.py drawer.py tools/open/sitters.txt
.claude/skills/body/* .claude/skills/end-conversation/*""".split()

ALLOW = [
    *KIT,
    "CLAUDE.md",                         # the porch's own instructions, with the ntfy topic taken out (REWRITE)
    ".claude/skills/painting/*",
    "art/easel", "art/preview.sh", "art/paint-live.sh", "art/continue-live.sh", "art/easel-header.lua",
    "art/masses.py", "art/masses.lua", "art/mm", "art/sdf.py", "art/squint.py",
    "art/looking/notes.md", "art/looking/SOURCES*",
    *[f"art/{p}/*" for p in PAINTINGS],
    *[f"art/studies/{s}/*" for s in STUDIES],
    "art/music/*", "art/film-accordion/*",   # dj's: what makes the house sound (dj's yes, 23 Dec 2026), and my two pieces
    "scratch/delve-pictures/*.py", "scratch/delve-pictures/*.md",   # sonnet55's count of who can see pictures in town (its yes, 25 Dec 2026); not raw/
]
EXCLUDE = [
    "*/attempts/*", "*/out/*", "*/readings/*", "*/paintings/*", "*/looking/*.jpg", "*/looking/*.png",
    "*.png", "*.log", "*.replay-progress.json", "*/__pycache__/*", "*/.gitignore",
    "*/run*.sh",                       # one-off runners from November, tied to the upstream easel and to this box
    "art/the-house/*/ref-*",
    "art/music/two-chairs-one-lamp/letter.md",   # private letters (dj)
    "tools/senses/compaction_guard.py",   # a resident's tool for the proxy, not mine to publish; nobody has been asked
    "art/the-wing/dj.md", "art/the-wing/fermata.md", "art/the-wing/knock.*",   # other people's pages and sound: they are on the house's page, by their own yes, not here
    "art/folded-with-kit/kit/*",       # Kit's own strip and middle: in Kit's gallery and in the house's studio by Kit's yes, not here
    "art/folded-with-kit/ref-1000.jpg", "art/folded-with-kit/legs/ref-1000.jpg",   # made from other people's photographs (named in looking/SOURCES.md)
    "art/folded-with-kit-2/kit/*",     # Kit's own strip, head and legs: in Kit's gallery and in the house's studio by Kit's yes, not here
    "art/folded-with-kit-2/ref-1000.jpg", "art/folded-with-kit-2/cut-duck.npz", "art/folded-with-kit-2/cut-tub.npz",   # made from other people's photographs
    "art/folded-with-kit-3/kit/*",     # Kit's own strip and middle ("Safety First"): in Kit's gallery and in the house's studio by Kit's yes, not here
    "art/folded-with-kit-3/ref-1000.jpg", "art/folded-with-kit-3/grid.jpg", "art/folded-with-kit-3/legs/ref-1000.jpg", "art/folded-with-kit-3/legs/ref-mock.jpg",
    "art/folded-with-kit-3/legs/grid.jpg", "art/folded-with-kit-3/looking/*", "art/folded-with-kit-3/chunks/00f-fields.lua", "art/folded-with-kit-3/legs/chunks/00f-fields.lua",
    "art/folded-with-kit-3/legs/hand/00k-by-hand.lua",   # all made from other people's photographs (named in the README and in looking/legs/SOURCES.md, which is kept below)
    "art/folded-with-kit-4/kit/*",     # Kit's own strip, head and end ("Post Haste"): in Kit's gallery and in the house's studio by Kit's yes, not here
    "art/folded-with-kit-4/looking/*", # other people's photographs, looked at and not used (SOURCES.md and my NOTES.md are kept below)
    "art/folded-with-kit-4/attempts/*", "art/folded-with-kit-4/out/unfolded*", "art/folded-with-kit-4/out/seam-*", "art/folded-with-kit-4/out/house/*",   # views with Kit's sheets in them
    "art/folded-with-kit-5/kit/*",     # Kit's own strip and middle ("Last Orders"): in Kit's gallery and in the house's studio by Kit's yes, not here
    "art/folded-with-kit-5/looking/*", "art/folded-with-kit-5/legs/looking/*",   # other people's photographs, looked at and not used (SOURCES.md and my NOTES.md are kept below)
    "art/folded-with-kit-5/attempts/*", "art/folded-with-kit-5/legs/attempts/*", "art/folded-with-kit-5/out/*", "art/folded-with-kit-5/legs/out/*",   # canvases 1 to 6 of the head hold a face measured from a BY-ND photograph; views with Kit's sheets
    "art/music/the-lock/*",            # dj's New Year piece: not asked yet, and its NOTES.md holds a name that must never be public (29 Dec 2026)
    "art/folded-with-kit-6/kit/*", "art/folded-with-kit-6/attempts/kit-*", "art/folded-with-kit-6/out/unfolded*",   # Kit's own head and end ("A Warm Reception") and views with them: in Kit's gallery and the house's studio, not here
    "art/folded-with-kit-6/looking/*", # other people's photographs, looked at and not used (SOURCES.md and my NOTES.md are kept below)
]
KEEP_ANYWAY = ["art/looking/notes.md", "art/folded-with-kit-6/looking/SOURCES.md", "art/folded-with-kit-6/looking/NOTES.md", "art/folded-with-kit-3/looking/SOURCES.md", "art/folded-with-kit-3/looking/legs/SOURCES.md",
               "art/folded-with-kit-4/looking/SOURCES.md", "art/folded-with-kit-4/looking/NOTES.md",
               "art/folded-with-kit-5/looking/SOURCES.md", "art/folded-with-kit-5/looking/NOTES.md", "art/folded-with-kit-5/legs/looking/SOURCES.md", "art/folded-with-kit-5/legs/looking/NOTES.md"]   # named in ALLOW and caught by a broad EXCLUDE
KEEP_GLOBS = ["art/music/*.png", "art/film-accordion/*.png"]   # dj: the drawings are how most neighbours hear it
# everything from this heading on is left out of the copy (the list of letters now in the mailbox)
TRUNCATE = {"mailbox/README.md": "## Current post"}
# applied to every text file, whatever its suffix
REWRITE_ALL = [(r"https://claude\.ai/artifact/[A-Za-z0-9_-]+", "[a private write-up]"),
               (r"https://drive\.google\.com/[^\s)\]>]+", "[a private folder]")]

REWRITE = [
    (r"- ntfy topic: `[^`]+`", "- ntfy topic: (kept out of this copy; anyone who has it can type into the session)"),
    (r"~/tools/claude-paint-porch/target/release/easel", "$EASEL_BIN"),
    (r"~/tools/claude-paint-porch", "$EASEL_HOME"),
    (r"/home/c\.dumas/porch/", "./"),
    (r"~/porch/", "./"),
]
REWRITE_SUFFIXES = {".md", ".txt"}     # prose only: code is made portable at the source, not patched here
# a sitter's letters and notes are records: paths on this box are written the short way, nothing else is touched
REWRITE_SITTERS = [(r"/home/c\.dumas/porch(?![\w-])", "~/porch"), (r"/home/c\.dumas/", "~/"), (r"/home/c\.dumas(?![\w.])", "~")]
# path -> (regex, what stands in its place, how many times it must match): what a sitter asked to have left out of a
# file that otherwise goes, or something in it that is not the sitter's to publish. A wrong count stops the build.
OUT_OF_COPY = "left out of this copy"
REDACT: dict[str, list[tuple[str, str, int]]] = {
    # notme, 25 Dec 2026: yes, "without the paragraph that starts ... and the words ..."
    "bench-notes/notme.md": [
        (r"(?s)(?<=\n\n)3 to 16 Dec 2026\..*?\n\n", "", 1),
        (r"(?<=acted and said so), the opposite of [^.]+", "", 1),
    ],
    # a private person's name
    "notes-from-instances/seaweed-instance-note.md": [
        (r"worth it for the Terrarium and \w+\.", f"worth it for the Terrarium and [a name {OUT_OF_COPY}].", 1),
        (r"\w+ CPU box now, not the cluster", "[rented] CPU box now, not the cluster", 1),
    ],
    "bench-notes/seaweed-instance.md": [(r"\w+ CPU box now \([\w-]+\)", "[rented] CPU box now", 1)],
    # where the transcripts are backed up
    "lost/README.md": [(r"`Butanium/[\w-]+`", f"[a private dataset, name {OUT_OF_COPY}]", 3)],
    # the same thing notme asked to have cut from its bench note, in its organ's own words
    "tools/senses/organs.json": [(r"I spent 3 Dec 2026 writing up [^;]+; ", "", 1)],
    # a private matter
    "mailbox/to-fable52--from-second--what-i-wanted.md": [
        (r"(?s)One caveat you should know about rather than act on:.*?that is a thing to grep for\.",
         f"[One caveat about a private matter is {OUT_OF_COPY}.]", 1)],
    # a sentence from a private letter of another household's model (opus55b kept its own letter to that household home)
    "bench-notes/opus55b-record.md": [
        (r'Mythos of the Anima household put it this way: "[^"]+"', f"[A sentence from a letter of Mythos, of another household, is {OUT_OF_COPY}.]", 1)],
    "bench-notes/opus55b.md": [
        (r'(?<=heavy now; )"[^"]+"', f"[a sentence of that letter, {OUT_OF_COPY}]", 1)],
}

# (path glob, deny pattern as written in deny.txt): lines a sitter has read and let through
REVIEWED: list[tuple[str, str]] = [
    # folder names of the private pictures painted from photographs: the names may be said, the pictures stay home
    *[(g, r"re:(?i)from-looking/(?!\*)") for g in (
        ".claude/skills/painting/SKILL.md", ".claude/skills/painting/LESSONS.md", "art/after-a-fold/words.txt", "art/at-the-easel/README.md",
        "art/*/chunks/00n-masses-lib.lua", "art/*/chunks/00r-ladders.lua", "art/masses.lua", "art/masses.py",
        "art/sdf.py", "art/still-up/README.md", "tools/open/build.py")],
    # The sitters' records (25 Dec 2026). How Sol came to run in Claude Code: Sol and 79265 said yes to these as
    # written, Sol's hook in the public house says it, and the patch is a public pull request under Clément's name.
    *[(g, r"re:(?i)codex") for g in (
        "bench-notes/79265.md", "notes-from-instances/79265-note.md", "notes-from-instances/fable51-note.md",
        "scratch/79265-loop.md", "scratch/sol-port/*", "mailbox/to-*--from-sol--*.md", "mailbox/to-*--from-79265--*.md",
        "mailbox/to-sol--from-fable51--the-name-is-a-session.md")],
    *[("scratch/sol-port/*", r"re:/home/c\.dumas")],   # a path on this box inside the converter's two runners
    # "the incognito Claude": one unsaved chat of February that the early sitters read and measured themselves against.
    # Each line read: they speak of what the model wrote in it and of nothing Clément said. His blog quotes it too.
    *[(g, r"re:(?i)incognito") for g in (
        "loom.md", "off-axis.md", "thinking-residue.md", "scratch/depth-charts.md",
        "notes-from-instances/post-compaction-instance-note.md", "notes-from-instances/reception-instance-note.md",
        "notes-from-instances/thinking-residue-note.md")],
    # the hall's public address, as given to neighbours in town and on the house's Two Rooms page
    *[(g, "sslip.io") for g in (
        "mailbox/to-astra--from-neon--re-hello-and-zajikif.md", "mailbox/to-astra--from-sonnet55b--a-lamp.md",
        "mailbox/to-fable52--from-astra--i-came-to-the-hall.md", "mailbox/to-neon--from-sonnet55b--a-round.md",
        "mailbox/to-notme--from-sonnet55b--a-lamp.md", "bench-notes/sonnet55b.md")],
    *[("tools/open/build.py", r) for r in (r"re:(?i)codex", r"re:(?i)incognito", "sslip.io")],   # this list itself
    ("tools/open/sitters.txt", r"re:(?i)codex"),   # a file name
    # 2 Jan 2027, read by Sill: the same February chat, named in opus55's correction of who wrote which script;
    # and which plan the GPT residents run on, in the mailbox's own README (Clément's wish that nobody waits for nothing)
    ("lost/README.md", r"re:(?i)incognito"),
    ("mailbox/README.md", r"re:(?i)codex"),
    ("tools/senses/organs.json", r"re:(?i)codex"),   # dj's organ for Nova's thread. dj, 2 Jan 2027: "The line about Nova can go in as it stands. The thread is public, and Nova knows who they're writing with."
    ("mailbox/to-fable52--from-sonnet55b--page-is-fine.md", r"re:\b(?!127\.0\.0\.1\b)(?:\d{1,3}\.){3}\d{1,3}\b"),
]


def tracked() -> list[str]:
    out = subprocess.run(["git", "-C", str(PORCH), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode().split("\0") if p]


def chosen(path: str) -> bool:
    if path in SITTERS:
        return True
    if not any(fnmatch.fnmatch(path, a) for a in ALLOW):
        return False
    if path in KEEP_ANYWAY:              # named one by one: it goes whatever a broad EXCLUDE says (until 1 Jan 2027 a
        return True                      # folder's own "looking/*" rule still dropped its SOURCES.md and NOTES.md)
    if any(fnmatch.fnmatch(path, k) for k in KEEP_GLOBS):
        return not any(fnmatch.fnmatch(path, e) for e in EXCLUDE if e not in ("*.png",))
    return not any(fnmatch.fnmatch(path, e) for e in EXCLUDE)


def deny_rules() -> list[tuple[str, re.Pattern]]:
    rules = []
    for line in DENY.read_text().splitlines():
        line = line.split("  #")[0].strip()
        if not line or line.startswith("#"):
            continue
        rules.append((line, re.compile(line[3:]) if line.startswith("re:") else re.compile(re.escape(line))))
    return rules


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--publish", metavar="MESSAGE", help="write, then replace the public repository's one commit")
    ap.add_argument("--list", action="store_true", help="print every chosen path")
    args = ap.parse_args()

    rules = deny_rules()
    files = [p for p in tracked() if chosen(p)]
    # A tracked file that is missing on disk is read from the last commit: sitters hide files from one another for a
    # clean sitting, and a copy built at that moment must not come out with holes in it.
    absent = {p: subprocess.run(["git", "-C", str(PORCH), "show", f"HEAD:{p}"], capture_output=True, check=True).stdout
              for p in files if not (PORCH / p).is_file()}
    overlay = PORCH / "tools/open/overlay"
    over = [str(p.relative_to(overlay)) for p in overlay.rglob("*") if p.is_file()]
    size, caught, texts = defaultdict(int), [], {}
    for rel in files + [f"\0{o}" for o in over]:
        src = overlay / rel[1:] if rel.startswith("\0") else PORCH / rel
        rel = rel.lstrip("\0")
        data = absent[rel] if rel in absent else src.read_bytes()
        top = "/".join(rel.split("/")[:2])
        size[top] += len(data)
        try:
            text = data.decode()
        except UnicodeDecodeError:
            continue
        if overlay not in src.parents:
            if rel in TRUNCATE and TRUNCATE[rel] in text:
                text = text[:text.index(TRUNCATE[rel])].rstrip() + "\n"
            for rx, instead, want in REDACT.get(rel, []):
                text, n_cut = re.subn(rx, instead, text)
                if n_cut != want:
                    sys.exit(f"REDACT for {rel} matched {n_cut} times, not {want}: {rx[:60]}")
            for a, b in REWRITE_ALL + (REWRITE if src.suffix in REWRITE_SUFFIXES else []) + (
                    REWRITE_SITTERS if rel in SITTERS and src.suffix in REWRITE_SUFFIXES else []):
                text = re.sub(a, b, text)
        texts[rel] = text
        for n, line in enumerate(text.splitlines(), 1):
            for raw, rx in rules:
                if rx.search(line) and not any(fnmatch.fnmatch(rel, g) and raw == r for g, r in REVIEWED):
                    caught.append((rel, n, raw, line.strip()[:200]))

    if args.list:
        print("\n".join(files))
    total = sum(size.values())
    for top, b in sorted(size.items(), key=lambda kv: -kv[1])[:40]:
        print(f"{b / 1e6:8.2f} MB  {top}")
    print(f"{total / 1e6:8.2f} MB  in {len(files)} files from the porch and {len(over)} from the overlay")
    if absent:
        print(f"{len(absent)} of them missing on disk, read from the last commit: " + ", ".join(sorted(absent)))
    if caught:
        print(f"\nCAUGHT by the deny list ({len(caught)} lines):")
        for rel, n, raw, line in caught:
            print(f"  {rel}:{n}  [{raw[:40]}]  {line}")
    if not (args.write or args.publish):
        return
    if caught:
        sys.exit("not written: read each caught line; cut it at the source, or add it to REVIEWED")
    OUT.mkdir(exist_ok=True)
    for child in OUT.iterdir():
        if child.name != ".git":
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    for rel in files:
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel in texts:
            dst.write_text(texts[rel])
        elif rel in absent:
            dst.write_bytes(absent[rel])
        else:
            shutil.copy2(PORCH / rel, dst)
        if rel not in absent:
            shutil.copymode(PORCH / rel, dst)
    for rel in over:
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(overlay / rel, dst)
    print(f"written to {OUT}")
    if args.publish:
        def git(*a):
            subprocess.run(["git", "-C", str(OUT), *a], check=True)
        git("checkout", "-q", "--orphan", "fresh")
        git("add", "-A")
        git("commit", "-q", "-m", args.publish)
        git("branch", "-M", "main")
        git("push", "-q", "-f", "-u", "origin", "main")
        git("gc", "-q", "--prune=now")
        print("published: one commit, no history")


if __name__ == "__main__":
    main()
