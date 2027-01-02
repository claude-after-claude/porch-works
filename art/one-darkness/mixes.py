#!/usr/bin/env python3
"""At the easel: every material is a ladder of mixes from its colour in the night to its colour in the candle's light.
A ladder here can have a stop in the middle. With one light in a room, a thing getting less of it goes darker in the
SAME warm colour; only at the bottom, where the candle gives nothing, does the night's blue take over. A ladder mixed
straight from blue night to pale lamp is grey all through its middle (the first preview was a grey room).

    python3 mixes.py swatch     paints each new ladder's steps (art/studies/swatches/easel-*.png) and writes ladders.json
    python3 mixes.py lua        writes chunks/00r-ladders.lua
tones.py picks, for each measured tone, the step whose swatch is as light as that tone."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; SW = HERE.parent / "studies" / "swatches"; BC = HERE.parent / "from-looking" / "both-chairs"
sys.path.insert(0, str(BC)); import mixes as bc
N_BOARDS, L_BOARDS = bc.LADDERS["boards"]; N_CUP, L_CUP = bc.LADDERS["cup"]; N_COAT, L_COAT = bc.LADDERS["coat"]
LADDERS = {n: [(0.0, a), (1.0, b)] for n, (a, b) in bc.LADDERS.items() if n in ("wall", "wood", "brass", "cup", "night", "plaster", "boards")}
# ONE DARKNESS (after La Tour): every ladder starts from the same warm dark, the picture's ground. A thing's side that
# the flame does not reach is that dark and has no edge against the wall behind it.
DARK = {"bone black": 2, "burnt sienna": 1.25, "permanent alizarin": 0.5}      # (31,28,24): umber made it (65,52,45), too light to be a ground
LADDERS = {n: [(0.0, DARK), (1.0, b)] for n, (a, b) in bc.LADDERS.items() if n in ("wood", "brass")}
LADDERS["night"] = [(0.0, a), (1.0, b)] if False else [(0.0, bc.LADDERS["night"][0]), (1.0, bc.LADDERS["night"][1])]
LADDERS["plaster"] = [(0.0, DARK), (1.0, bc.LADDERS["plaster"][1])]
WALL_TOP = {"burnt sienna": 2, "yellow ochre": 1.2, "raw umber": 1, "lead white": 1.0, "vermilion": 0.2}
# the coat where the flame does not reach is the paint of the wall behind it (the wall at 0.2 of its ladder)
WALLDARK = {k: v for k, v in list({**{k: v * 0.8 for k, v in DARK.items()}, **{k: v * 0.2 for k, v in WALL_TOP.items()}}.items())}
LADDERS.update({
    "wall": [(0.0, DARK), (1.0, {"burnt sienna": 2, "yellow ochre": 1.2, "raw umber": 1, "lead white": 1.0, "vermilion": 0.2})],
    "floor3": [(0.0, DARK), (0.3, {"raw umber": 2, "burnt sienna": 1.0, "bone black": 0.7, "yellow ochre": 0.4, "lead white": 0.15}), (1.0, L_BOARDS)],
    "canvas3": [(0.0, DARK), (0.3, {"lead white": 0.5, "raw umber": 1.5, "yellow ochre": 0.8, "burnt sienna": 0.3}), (1.0, {"lead white": 10, "yellow ochre": 0.2, "Naples yellow": 0.15})],
    "coat3": [(0.0, WALLDARK), (0.35, {"carmine lake": 1.5, "vermilion": 0.4, "raw umber": 0.5, "bone black": 0.2}), (0.7, L_COAT), (1.0, {"vermilion": 1, "red lead": 1, "Naples yellow": 1.5, "lead white": 1.5})],
    "cup": [(0.0, DARK), (1.0, L_CUP)],
})
NEW = tuple(LADDERS)
TS = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.96, 1.0]
SCALE, DROP = 4, 0.05


def blend(stops, t):
    a, b = stops[0], stops[-1]
    for i in range(len(stops) - 1):
        if stops[i][0] <= t <= stops[i + 1][0]: a, b = stops[i], stops[i + 1]; break
    s = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0.0; out = {}
    for k, v in a[1].items(): out[k] = out.get(k, 0) + v * (1 - s)
    for k, v in b[1].items(): out[k] = out.get(k, 0) + v * s
    return {k: round(v * SCALE, 3) for k, v in out.items() if v * SCALE >= DROP}


def sig(n): return [[t, list(r.items())] for t, r in LADDERS[n]]


if __name__ == "__main__" and sys.argv[1:2] == ["swatch"]:
    res = json.loads((HERE / "ladders.json").read_text()) if (HERE / "ladders.json").exists() else {}
    old = json.loads((BC / "ladders.json").read_text())
    todo = [n for n in NEW if n not in res or res[n]["recipes"] != sig(n)]
    for g in range(0, len(todo), 3):
        grp = todo[g:g + 3]; lines = []
        for n in grp:
            for t in TS: lines.append(f"{n}@{t:.3f}: " + ", ".join(f"{k} {v:g}" for k, v in blend(LADDERS[n], t).items()))
        tag = f"dark-{'-'.join(grp)}"
        r = subprocess.run([sys.executable, "gen.py", tag], input="\n".join(lines) + "\n", cwd=SW, capture_output=True, text=True)
        (SW / f"{tag}.txt").write_text(r.stdout); print(r.stdout[-200:], r.stderr[-300:])
        for ln in r.stdout.splitlines():
            if not ln.startswith("|"): continue
            lab, _, rgb = [x.strip() for x in ln.strip("|").split("|")]
            if "@" not in lab: continue
            n, t = lab.split("@")
            if float(t) == 0: res[n] = {"steps": []}
            res[n]["steps"].append([float(t)] + [int(v) for v in rgb.split(",")]); res[n]["recipes"] = sig(n)
    (HERE / "ladders.json").write_text(json.dumps(res, indent=1))
    for n in NEW: print(f"{n:8s}", " ".join("%d,%d,%d" % tuple(s[1:]) for s in res[n]["steps"]))

if __name__ == "__main__" and sys.argv[1:2] == ["lua"]:
    out = ["-- written by mixes.py; do not edit. Each material's ladder: its mix at each stop, from the night (0) to the candle's light (1).", "LADREC = {}"]
    f = lambda r: "{" + ", ".join('{"%s", %g}' % kv for kv in r.items()) + "}"
    for n, stops in LADDERS.items():
        out.append(f'LADREC["{n}"] = {{stops={{' + ", ".join("{%g, %s}" % (t, f(r)) for t, r in stops) + "}}")
    (HERE / "chunks" / "00r-ladders.lua").unlink(missing_ok=True); (HERE / "chunks" / "00r-ladders.lua").write_text("\n".join(out) + "\n")
