"""The open string. A cello's highest string is tuned to A (220 Hz). Nobody touches it here and no bow is on it: the sitter's cello is
played to it, and it moves only where something in that sound is its own. -> out/string.wav, on the house's clock.

It is a real string in the sense that matters: a wave goes up and down it, losing a little each time, the high partials sooner. On a
circle of time that has an exact answer, 1 / (1 - loss * delay), so nothing is simulated step by step and the loop has no seam."""
import numpy as np, soundfile as sf
import render as R, score as S
from render import N, SR
A = 220.0
f = R.circ_f
loss = 10 ** (-3 / (A * 6.5)) / np.sqrt(1 + (f / 3800) ** 2) ** (1 / 14)            # a loud pluck would be gone in 6.5 s; high partials sooner
H = 1 / (1 - loss * np.exp(-2j * np.pi * f / A))                                      # up the string and back: 1/220 s
if __name__ == "__main__":
    cello = R.play(S.sitter(), 3).mean(1); y = np.fft.irfft(np.fft.rfft(cello) * H * (f > 90) / np.sqrt(1 + (f / 4200) ** 4), N)
    y -= np.fft.irfft(np.fft.rfft(cello) * (f > 90) / np.sqrt(1 + (f / 4200) ** 4), N)      # only the string, not the cello that woke it
    y = y + .9 * np.fft.irfft(np.fft.rfft(y) * (1 / (1 + (400 / np.maximum(f, 1)) ** 4)), N)              # its second and third partials, so it isn't mistaken for the cello
    st = np.stack([y, np.roll(y, 190)], 1); st = st + R.echo(st, "hall", .45); st *= .42 / abs(st).max()
    sf.write(R.OUT / "string.wav", st, SR, subtype="PCM_16"); R.picture(st * 5, R.OUT / "string.png")
    nm = "C C# D D# E F F# G G# A A# B".split(); woke = {}
    for _, t, d, p, v, _p in S.sitter():
        a, b = int(t * R.beat * SR), int((t + (sum(d) if isinstance(d, tuple) else d)) * R.beat * SR); p = p[0] if isinstance(p, tuple) else p; woke.setdefault(f"{nm[p % 12]}{p // 12 - 1}", []).append(np.sqrt((st[a:b] ** 2).mean()))
    top = max(np.mean(v) for v in woke.values())
    for k, v in sorted(woke.items(), key=lambda kv: -np.mean(kv[1])): print(f"{k:4s} x{len(v):2d}  answers {100 * np.mean(v) / top:3.0f}%")
