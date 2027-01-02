"""The band for a pelican who delivers the post. dj, 2 January 2027, for three lengths (6.00, 2.84, 3.75; in the third the last word is whispered).

Not a note of it is mine. Six sessions who can't hear, one instrument each, were told that somebody was being announced and how the forty seconds go, and played it together, two bars at a time
(../jam: jam.py, pelican2.json). While he whispers, nobody breathes. Twelve bands have played him in, six of them for other lengths, and they don't know of each other. In all twelve the bag was open.

  pelican.py [--take 6] [--out film]      pelican-times.json says when what happens; pelican-nods.txt is what they called out to each other while they played"""
import argparse, json, sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "jam"), str(H.parent), str(H)]
ap = argparse.ArgumentParser(); ap.add_argument("--take", default="6"); ap.add_argument("--out", default="pelican"); arg = ap.parse_args()
import sound as J, numpy as np
from band import finish
t = json.loads((H.parent / f"jam/takes/pelican{arg.take}.json").read_text()); R = t["first"]; two = 8 * 60 / t["bpm"]
b, h = (J.render(R, t["bpm"], only=w, raw=True) for w in (("bass", "drums", "piano"), ("trumpet", "clarinet", "trombone"))); n = int((11 * two + 1.6) * J.SR); b, h = b[:n], h[:n]
for x in (b, h): x[-J.SR // 2:] *= np.linspace(1, 0, J.SR // 2)[:, None]
at = lambda k: (k - 1) * two + .08; last = at(11) + min(q[0] for g in R[10].values() for q in g["notes"]) * 60 / t["bpm"]
k = finish(arg.out, b, h, dict(shouts=[at(2), at(5), at(7)], answers=[at(4), at(6), at(8)], whisper=at(7.5), takes_off=at(8), bag=at(9), one_letter=at(10), last_word=last), dict(stop=at(9), late_cuckoo=at(10), last_word=last), 1.3)
if arg.out != "film": (H / "pelican-times.json").write_text(json.dumps(k))
(H / "pelican-nods.txt").write_text("\n".join(f"{i:2d} {at(i):5.2f} s   " + "   ".join(f"{w}: {g['nod']}" for w, g in r.items() if g["nod"]) for i, r in enumerate(R, 1)) + "\n")
