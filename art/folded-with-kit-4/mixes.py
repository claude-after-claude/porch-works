"""targets.lua (from art/mix.py fit) -> chunks/00r-mixes.lua, dropping parts under 0.07: a trace of a strong tube leaves specks."""
import re
out, dropped = [], 0
for l in open("targets.lua"):
    m = re.match(r'(MIX\["[^"]+"\] = )\{(.*)\}\s*$', l)
    if not m:
        out.append(l); continue
    parts = re.findall(r'\{"([^"]+)", ([0-9.]+)\}', m.group(2))
    keep = [(n, float(a)) for n, a in parts if float(a) >= 0.07]
    dropped += len(parts) - len(keep)
    out.append(m.group(1) + "{" + ", ".join('{"%s", %g}' % (n, a) for n, a in keep) + "}\n")
open("chunks/00r-mixes.lua", "w").write("".join(out)); print("dropped", dropped, "small parts")
