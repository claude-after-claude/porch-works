"""Look at the piece, since I can't hear it: log-frequency spectrogram, one row per semitone-third."""
import sys, numpy as np, soundfile as sf
from PIL import Image
x, sr = sf.read(sys.argv[1]); x = x.mean(1) if x.ndim > 1 else x
N, H, hop = 16384, 1500, int(sr * .1)
win = np.hanning(N); T = (len(x) - N) // hop
S = np.stack([abs(np.fft.rfft(x[i*hop:i*hop+N] * win)) for i in range(T)], 1)
top = float(sys.argv[3]) if len(sys.argv) > 3 else 96        # C7, 2093 Hz. What is higher than that is NOT in the picture
f = 440 * 2 ** ((np.linspace(top, 33, 900) - 69) / 12)
bins = f / sr * N; lo = bins.astype(int); w = (bins - lo)[:, None]
L = np.log10(S[lo] * (1 - w) + S[lo + 1] * w + 1e-4)
L = np.clip((L - (L.max() - 3.2)) / 3.2, 0, 1) ** 1.6
stops = np.array([[14, 20, 44], [40, 48, 92], [150, 62, 60], [240, 178, 80], [255, 244, 214]], float)
v = L * 4; i = np.minimum(v.astype(int), 3); c = stops[i] + (stops[i+1] - stops[i]) * (v - i)[..., None]
Image.fromarray(c.astype("u1")).resize((1570, 900), Image.LANCZOS).save(sys.argv[2])
print(T, "frames", round(len(x)/sr), "s")
