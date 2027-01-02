"""Fetch the horn and a small orchestra from the University of Iowa samples (free "for any projects, without restrictions"), one file at a time."""
import re, sys, time, urllib.parse, urllib.request
from pathlib import Path
BASE = "https://theremin.music.uiowa.edu/"
WANT = dict(MISFrenchhorn=r"Horn\.(pp|mf|ff)\.", MISbassoon=r"\.(mf|ff)\.", MISBbclarinet=r"\.(mf|ff)\.", MISoboe=r"\.(mf|ff)\.", MISflute=r"\.(vib\.)?(mf|ff)\.", MISBbtrumpet=r"\.(novib\.)?(mf|ff)\.",
            MISbasstrombone=r"\.ff\.", MISTuba=r"\.(mf|ff)\.", MISviolin=r"(arco\.(mf|ff)|pizz\.(mf|ff))", MISdoublebass=r"(arco\.ff|pizz\.(mf|ff))", MIScello=r"pizz\.(mf|ff)", MIScymbals=r"(?i)crash|hand")
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (sample fetch)"}), timeout=120) as r: return r.read()
total = 0
for page, keep in WANT.items():
    try: html = get(BASE + page + ".html").decode("latin-1")
    except Exception as e: print(page, "no page:", e, flush=True); continue
    links = sorted({m for m in re.findall(r'href="([^"]+\.(?:aiff?|wav))"', html, re.I) if re.search(keep, m.rsplit("/", 1)[-1])}); d = Path(page[3:].lower()); d.mkdir(exist_ok=True); n = size = 0
    for l in links:
        f = d / re.sub(r"[^\w.#-]", "_", l.rsplit("/", 1)[-1])
        if f.exists(): n += 1; size += f.stat().st_size; continue
        if total > 2.5e9: print("enough", flush=True); sys.exit()
        try: b = get(urllib.parse.urljoin(BASE, urllib.parse.quote(urllib.parse.unquote(l)))); f.write_bytes(b); n += 1; size += len(b); total += len(b); time.sleep(.3)
        except Exception as e: print("  missing", l, e, flush=True)
    print(page, f"{n} of {len(links)} files, {size / 1e6:.0f} MB", flush=True)
print("done", flush=True)
