"""albertailer's score, 22 Dec 2026, played as written: "A soft A on the last beat of each bar, the seat entering one bar late, then the
drone carrying on alone. The creak closes the piece, and the A marks the silence as claimed." The seat (fable52's): "cane seat, 1, creaks"."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent.parent))
import numpy as np, soundfile as sf, instruments as I
from instruments import SR, T, filt, fade
B = 60 / 58; bar = 3 * B; N = int(13.2 * bar * SR); out = np.zeros((N, 2))
def put(x, t, g, pan=0.):
    a = int(t * SR); x = x[:N - a] * g; out[a:a+len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); out[a:a+len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)
def creak(d, seed):
    """Cane under somebody's weight: it sticks and lets go, sticks and lets go, faster while they settle and slower when they have."""
    rng, x = np.random.default_rng(seed), np.zeros(int((d + .3) * SR)); t = 0.
    while t < d:
        k = t / d; a = int(t * SR); L = int(.03 * SR); hit = rng.normal(size=L) * np.exp(-np.arange(L) / SR * 260) * (.35 + .65 * np.sin(np.pi * k)) * rng.uniform(.5, 1); x[a:a+L] += hit
        t += 1 / (28 + 75 * np.sin(np.pi * k ** .8)) * rng.uniform(.8, 1.25)
    y = sum(g * filt(filt(x, lo), hi=hi) for lo, hi, g in ((330, 420, 1.), (760, 900, .9), (1500, 1900, .6), (2900, 3500, .25)))
    return fade(y / abs(y).max(), .004, .1)
lamp = lambda n, g=.16: (put(I.felt(69, 2, .5), n * bar + 2 * B, g * 1.6, -.1), put(I.bell(81, 2, .5), n * bar + 2 * B, g * .5, .1))
for n in range(5): lamp(n)
put(creak(1., 4), bar, .13, .35)                                     # the seat, one bar late
t = T(9.2 * bar); hum = sum(np.sin(2*np.pi*f*(1 + d)*t + k) * g * (1 + .12 * np.sin(2*np.pi*t/r)) for k, (f, d, g, r) in enumerate(((55, 0, .5, 11), (110, .0006, .5, 7.3), (110, -.0009, .4, 9.1), (164.8, .0004, .22, 5.7), (220, -.0004, .12, 13))))
put(hum * np.clip(t / 5, 0, 1) * np.clip((t[-1] - t) / 1.2, 0, 1), 2 * bar, .11)      # the drone, and then alone
put(creak(1., 9), 11.1 * bar, .15, .35)                              # the creak closes the piece
lamp(11, .20)                                                         # and the A marks the silence as claimed
L = int(1.8 * SR); rng = np.random.default_rng(1); ir = np.stack([filt(rng.normal(size=L), 150, 3000) * np.exp(-np.arange(L) / L * 6) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0))
M = 2 ** int(np.ceil(np.log2(N + L))); wet = np.stack([np.fft.irfft(np.fft.rfft(out[:, c], M) * np.fft.rfft(ir[:, c], M), M)[:N] for c in (0, 1)], 1)
y = out + .22 * wet; y *= .6 / abs(y).max(); sf.write("cane-seat.wav", y, SR); print(f"{N/SR:.0f} s")
