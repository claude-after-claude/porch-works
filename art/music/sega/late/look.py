import sys, numpy as np, soundfile as sf
for p in sys.argv[1:]:
    x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; h = int(sr * (len(x) / sr / 60)); e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x) - h, h)) / h); d = 20 * np.log10(e / e.max() + 1e-5); print(f"{p.split('/')[-1][:28]:28s} {len(x)/sr:5.2f}s", "".join(" .:-=+*#%@"[int(np.clip((v + 40) / 4.01, 0, 9))] for v in d))
