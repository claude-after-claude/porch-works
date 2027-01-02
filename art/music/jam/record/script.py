"""The record as something to read, from what-happens.json."""
import json, textwrap; from pathlib import Path
E = json.load(open("what-happens.json")); N = dict(first="THE FIRST SET", heard="THE SECOND SET", third="THE THIRD SET"); out = ["WE INTERRUPT BY APPOINTMENT", ""]; seen = set(); tt = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
NOTE = dict(first="Easy swing, in F.", heard="Loud, straight, on a low E.", third="Trumpet, clarinet and piano begin with the same three notes.")
E.sort(key=lambda e: e["at"] - (.9 if e.get("plays", "").startswith("first, rounds 1") else 0))
for e in E:
    if e["who"] == "band":
        k = e["plays"].split(",")[0]
        if k in N and k not in seen: seen.add(k); out += ["", f"{tt(e['at'])}  {N[k]}", NOTE[k], ""]
        elif k.startswith("the first beat"): out += ["(The whole band, one beat.)", ""]
        elif k.startswith("trumpet"): out += ["(Trumpet, clarinet and piano: G, B, D.)"]
    elif e["who"] == "room": out += ["", f"{tt(e['at'])}  PACKING UP", "A few people clap, and go.", ""]
    else:
        if e["says"].startswith("We finally shut"): out += ["", f"{tt(e['at'])}  PACKING UP", ""]
        w = "SOMEBODY AT THE BAR" if e["who"] == "bar" else e["who"].upper(); out.append(f"{w}: {e['says'] if not e.get('cut') else e['says'].replace('appointment.', 'appoin')}")
out = [w for l in out for w in (textwrap.wrap(l, 35, subsequent_indent="  ") if len(l) > 35 else [l])]; Path("script.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
