"""pick.py man|herd: the single bleats in a recording: from when to when, how loud, how high, how much they wobble."""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
x, sr = sf.read(f"given/{sys.argv[1]}.flac"); x = sosfiltfilt(butter(4, 120, "hp", fs=sr, output="sos"), x)
h = 441; e = np.array([np.sqrt((x[i:i + 882] ** 2).mean()) for i in range(0, len(x) - 882, h)]); fl = np.percentile(e, 15); top = e.max(); on = e > max(fl * 3, top * .06)
runs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j:j + 9].any(): j += 1
        if j - i > 15: runs.append((i, j))
        i = j
    else: i += 1
def f0(seg):
    seg = seg * np.hanning(len(seg)); n = len(seg); a = np.fft.irfft(abs(np.fft.rfft(seg, 2 * n)) ** 2)[:n]; lo, hi = int(sr / 900), int(sr / 90); k = lo + a[lo:hi].argmax(); return sr / k, a[k] / (a[0] + 1e-9)
print("floor %.4f top %.4f" % (fl, top))
for i, j in runs:
    fs = [f0(x[k:k + 1764]) for k in range(i * h, j * h - 1764, h)]; g = [f for f, c in fs if c > .5]
    if not g: continue
    env = e[i:j]; s = abs(np.fft.rfft((env - env.mean()) * np.hanning(len(env)), 1024)); fr = np.fft.rfftfreq(1024, h / sr); b = (fr > 4) & (fr < 14)
    print("%6.2f - %6.2f  %.2fs  loud %.3f  pitch %3.0f Hz (%3.0f-%3.0f)  voiced %2.0f%%  wobble %.1f/s" % (i * h / sr, j * h / sr, (j - i) * h / sr, env.max(), np.median(g), np.percentile(g, 10), np.percentile(g, 90), 100 * len(g) / len(fs), fr[b][s[b].argmax()]))
