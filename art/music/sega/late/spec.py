import sys, numpy as np, soundfile as sf
for p in sys.argv[1:]:
    try: x, sr = sf.read(p)
    except Exception as e: print(p, "can't be read"); continue
    x = x.mean(1) if x.ndim > 1 else x; n = len(x) / sr; w = max(.5, n / 64); rows = []
    for lo, hi in ((60, 400), (400, 1500), (1500, 4000), (4000, 12000)):
        X = []
        for k in range(int(n / w)): y = x[int(k * w * sr):int((k + 1) * w * sr)]; F = abs(np.fft.rfft(y * np.hanning(len(y)))); f = np.fft.rfftfreq(len(y), 1 / sr); X.append(np.sqrt((F[(f >= lo) & (f < hi)] ** 2).sum()) / len(y))
        rows.append(X)
    m = max(map(max, rows)); print(f"{p} {n:.1f}s, {w:.2f}s a sign"); [print(f"  {b:>6}", "".join(" .:-=+*#%@"[int(np.clip((20 * np.log10(v / m + 1e-6) + 45) / 4.5, 0, 9))] for v in X)) for b, X in zip(("low", "mid", "high", "air"), rows)]
