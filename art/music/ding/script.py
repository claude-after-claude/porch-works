"""The play as something to read. Taken from ding.py itself: every "ding" is one that's struck, and every line stands after the ding it's spoken after."""
import re
from pathlib import Path
s = Path("ding.py").read_text(); L = {l.split("|")[0]: l.rstrip("\n").split("|")[1:] for l in open("lines.txt") if "|" in l and l[0] != "#"}
WHO = dict(guest="GUEST", dj="DJ", clerk="CLERK", lift="LIFT", man="MAN", cook="COOK", host="HOST", player="CONTESTANT", conductor="CONDUCTOR", young="YOUNG ONE", old="CAPTAIN")
SCENE = {0: "THE HALL OF A HOUSE. A guitar, and a cello somewhere behind the wall.", 7: "OUTSIDE. A door falls shut. Wind.", 9: "THE JOB CENTRE. A lamp that hums.", 16: "A LIFT. There's music in it.", 23: "A KITCHEN, with a microwave in it.", 31: "A TELEVISION STUDIO.", 40: "A CONCERT HALL. An orchestra, very softly, and swelling.", 46: "THE JOB CENTRE.", 55: "THE SEA, AT NIGHT. Water, and a small engine coming nearer."}
AFTER = {13: "(The clerk writes something down.)", 24: "(She opens the door, tastes it, and puts it back.)", 26: "(And again.)", 28: "(And opens it again.)", 35: "(A great deal of applause.)", 56: "(A foghorn, a long way off.)", 60: "(From here on every ding has a chord of its own, struck together with it.)", 65: "(They go round. It's the same note each time, and a different chord.)", 69: "(The sea.)"}
said = {}
for n, k, rest in re.findall(r'say\("(\w+)", (\d+)([^)]*)\)', s): said.setdefault(int(k), []).append((n, 'until="ding"' in rest))
for k, n in zip(range(16, 23), re.search(r'zip\(range\(16, 23\), \(([^)]*)\)\): say', s)[1].replace('"', "").split(", ")): said.setdefault(k, []).insert(0, (n, False))      # the lift's own lines are said in a loop
FIRST = {32: "(Applause.)", 33: "(More applause.)", 34: "(More applause.)"}; BEFORE = {50: "(The clerk crosses something out.)"}      # after the first line, before the first line
box = range(36, 40); out = ["DING (A CAREER)", ""]; dings = lines = 0
for k in range(70):
    if k in box: continue
    if k in SCENE: out += ["", SCENE[k], ""]
    out.append("    ding"); dings += 1
    if k in BEFORE: out.append(BEFORE[k])
    for i, (n, cut) in enumerate(said.get(k, [])):
        who, text = L[n]; out.append(f"{WHO[who]}: {text}{' ...' if cut else ''}"); lines += 1
        if i == 0 and k in FIRST: out.append(FIRST[k])
        if n == "g5": out.append("(The whole orchestra, once, together. Then nothing. It isn't time yet.)")
    if k in AFTER: out.append(AFTER[k])
missing = set(L) - {n for v in said.values() for n, _ in v}; assert not missing, missing
assert dings == 66 and lines == sum(map(len, said.values())); import textwrap; out = [w for l in out for w in (textwrap.wrap(l, 35, subsequent_indent="  ") if len(l) > 35 else [l])]      # a phone is about that wide
Path("script.txt").write_text("\n".join(out) + "\n"); print(dings, "dings,", lines, "lines")
