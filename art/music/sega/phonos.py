#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""phonos.py: fetch PhonosUPF's accordion session (freesound.org, CC0: one player, one instrument) and find every stretch where a single key sounds alone. -> /var/tmp/sega/phonos/*.mp3, notes.json"""
import html, json, re, subprocess, time, urllib.parse; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
import numpy as np, soundfile as sf
D = Path("/var/tmp/sega/phonos"); SR = 44100
def listing():
    out = {}
    for page in range(1, 20):
        u = "https://freesound.org/search/?" + urllib.parse.urlencode(dict(q="accordion", f='username:"PhonosUPF" license:"Creative Commons 0"', page=page)); h = subprocess.run(["curl", "-sS", "-m", "30", "-A", "Mozilla/5.0 (X11; Linux x86_64)", u], capture_output=True, text=True).stdout; new = 0
        for m in re.finditer(r'<div[^>]*class="bw-player"(.*?)>', h, re.S):
            a = dict(re.findall(r'data-([a-z0-9-]+)="([^"]*)"', m[1]))
            if a.get("sound-id") and a["sound-id"] not in out: out[a["sound-id"]] = (html.unescape(a.get("title", "")), float(a.get("duration", 0)), a.get("mp3", "").replace("-lq.", "-hq.")); new += 1
        if not new: break
        time.sleep(1)
    return out
def notes(p):
    x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x) if sr != SR else x
    n, h = 4096, 441; w = np.hanning(n); W = np.fft.irfft(abs(np.fft.rfft(w, 4 * n)) ** 2)[:1400]; W /= W[0]; rows = []
    for i in range(0, len(x) - n, h):
        z = x[i:i + n]; e = np.sqrt((z ** 2).mean()); z = (z - z.mean()) * w; ac = np.fft.irfft(abs(np.fft.rfft(z, 4 * n)) ** 2)[:1400]; ac = ac / (ac[0] + 1e-12) / np.maximum(W, .2); s = ac[28:1000]; top = s.max(); k = next((j for j in range(28, 1000) if ac[j] > .93 * top and ac[j] >= ac[j-1] and ac[j] >= ac[j+1]), 28); k = k + .5 * (ac[k-1] - ac[k+1]) / (ac[k-1] - 2 * ac[k] + ac[k+1] - 1e-9); rows.append((69 + 12 * np.log2(SR / k / 440), top, e))
    r = np.array(rows) if rows else np.zeros((0, 3)); out = []; i = 0; loud = r[:, 2].max() if len(r) else 0
    while i < len(r):                                                                              # one key alone: the sound fits on top of itself, the pitch stays put
        j = i
        while j < len(r) and r[j, 1] > .90 and r[j, 2] > .06 * loud and abs(r[j, 0] - np.median(r[i:j + 1, 0])) < .35: j += 1
        if j - i >= 9: out.append((round(float(np.median(r[i:j, 0])), 2), round(i * h / SR, 3), round((j * h + n / 2) / SR, 3), round(float(r[i:j, 1].mean()), 3), round(float(r[i:j, 2].mean()), 4)))
        i = max(j, i + 1)
    return p.stem, out
if __name__ == "__main__":
    L = json.loads((D / "list.json").read_text()) if (D / "list.json").exists() else listing(); (D / "list.json").write_text(json.dumps(L, indent=0)); print(len(L), "sounds,", round(sum(v[1] for v in L.values())), "s")
    for i, (t, d, u) in L.items():
        f = D / f"{i}-{re.sub(r'[^a-z0-9]+', '-', t.lower())}.mp3"
        if not f.exists() or f.stat().st_size < 2000: subprocess.run(["curl", "-sS", "-m", "60", "--retry", "2", "-A", "Mozilla/5.0 (X11; Linux x86_64)", "-o", str(f), u]); time.sleep(.3)
    with ProcessPoolExecutor(4) as ex: N = dict(ex.map(notes, sorted(D.glob("*.mp3"))))
    (D / "notes.json").write_text(json.dumps(N)); allof = [(m, b - a, k) for k, v in N.items() for m, a, b, c, e in v]; H = {}
    for m, d, k in allof: H.setdefault(round(m), []).append(d)
    print(len(allof), "single notes:", "  ".join(f"{m}:{len(v)}/{max(v):.1f}s" for m, v in sorted(H.items()) if 36 <= m <= 96)); print("how far from in tune:", np.round(np.percentile([m - round(m) for m, _, _ in allof], (10, 50, 90)), 2)); c = sorted(((len(v), k) for k, v in N.items()), reverse=True)[:12]; print(c)
