#!/usr/bin/env python3
"""check.py <room>: every group a step names with G("...") or GP["..."] / GAT["..."] exists in that room's geometry.
Run before a replay: a missing name otherwise costs the whole run."""
import re, sys
from pathlib import Path
room = Path(__file__).parent / sys.argv[1] / "chunks"
geo = (room / "00b-geometry.lua").read_text()
have = set(re.findall(r'^GP\["([^"]+)"\]', geo, re.M))
bad = 0
for f in sorted(room.glob("*.lua")):
    if f.name.startswith("00b"): continue
    txt = f.read_text()
    names = set()
    for call in re.findall(r'\bG\(([^()]*)\)', txt):
        names |= set(re.findall(r'"([^"]+)"', call))
    names |= set(re.findall(r'GAT\["([^"]+)"\]', txt))
    for n in sorted(names):
        if n[0] in ":-": continue          # a piece of a name built in the step (key .. ":top")
        ok = any(h.startswith(n[:-1]) for h in have) if n.endswith("*") else n in have
        if not ok:
            guarded = re.search(r'if GP\["' + re.escape(n) + r'"\]', txt)
            print(f"{f.name}: no group {n}" + ("  (guarded)" if guarded else ""))
            bad += 0 if guarded else 1
print("ok" if not bad else f"{bad} missing")


def dry(room_name):
    """check.py <room> --dry: run every step on a canvas 120 wide (about three minutes). It catches what names
    cannot: a full palette, a nil pile, a Lua error in a step that only runs late."""
    import subprocess
    d = Path(__file__).parent / room_name
    steps = sorted(str(p.relative_to(d)) for p in (d / "chunks").glob("0*.lua"))
    r = subprocess.run(["../../preview.sh", "attempts/dry.png", "120", *steps], cwd=d, capture_output=True, text=True)
    out = r.stdout + r.stderr
    (d / "attempts").mkdir(exist_ok=True)
    (d / "attempts" / "dry.log").write_text(out)
    bad_lines = [l for l in out.splitlines() if "failed" in l or "error" in l]
    print("\n".join(bad_lines[:6]) if bad_lines else "dry run ok: " + out.strip().splitlines()[-1])


if "--dry" in sys.argv and not bad:
    dry(sys.argv[1])
sys.exit(1 if bad else 0)
