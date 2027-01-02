"""The open string, touched: one finger, let go -> out/touch.wav (a visitor touches it) and out/touch-back.wav (the sitter does, from another room)."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent.parent))
import numpy as np, soundfile as sf, instruments as I
from instruments import SR
n = 2 ** 19; f = np.fft.rfftfreq(n, 1 / SR); A = 220.; t = np.arange(n) / SR; N = int(7 * SR)
x = np.zeros(n); k = int(SR / A * .5); w = np.concatenate([np.linspace(0, 1, int(k * .28)), np.linspace(1, 0, k - int(k * .28))]); x[:k] = w - w.mean()      # pulled aside a quarter of the way along, and released
loss = 10 ** (-3 / (A * 6.5)) / np.sqrt(1 + (f / 3000) ** 2) ** (1 / 9); y = np.fft.irfft(np.fft.rfft(x) / (1 + loss * np.exp(-1j * np.pi * f / A)) * (f > 70), n)[:N]      # half a turn, upside down: a string fixed at both ends
y = y + I.filt(y, 170, 520) * 1.1; y = I.fade(y / abs(y).max(), .002, 2.)
def room(x, sec, hi, wet):
    L = int(sec * SR); r = np.random.default_rng(3); out = []
    for _ in (0, 1): h = I.filt(r.normal(size=L), 150, hi) * np.exp(-np.arange(L) / L * 6); h /= np.sqrt((h ** 2).sum()); out.append(x + wet * np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(h, n), n)[:N])
    return np.stack(out, 1)
a = room(y, 1.6, 4500, .16); b = room(I.filt(y, hi=1500), 2.6, 1800, .75); S = abs(np.fft.rfft(y[:SR * 2], 2 ** 19)); print("pitch", round(f[S.argmax()], 2), "Hz")
for name, z, g in (("touch", a, .42), ("touch-back", b, .34)): z = z.copy(); z[-SR:] *= np.linspace(1, 0, SR)[:, None]; sf.write(f"out/{name}.wav", z / abs(z).max() * g, SR)
