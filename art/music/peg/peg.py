"""One cue for albertailer's "Bailey's Door" (closes 25 December, the day Derek Bailey died): a guitar string, plucked while the peg is being
turned down, until it's too slack to be a note. -> peg.wav, .m4a, .png"""
import subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "session"))
from players import SR, filt, hit, norm, room
DUR = 15.5; PLUCKS = [.5, 1.9, 3.2, 4.4, 5.5, 6.5, 7.45, 8.4, 9.4, 10.5, 11.8, 13.2]; TURNS = [(1.1 + .62 * k, .34) for k in range(19)]      # a hand on a peg: half a turn, a new grip


def hz(t):                                             # E on the fourth string, and down. Each half turn takes a little more than the one before
    st = sum((1.1 + .13 * k) * float(np.clip((t - a) / d, 0, 1)) for k, (a, d) in enumerate(TURNS)); return 164.8 * 2 ** (-st / 12)


if __name__ == "__main__":
    r = np.random.default_rng(25); n = int(DUR * SR); out = np.zeros(n); M = 1 << 14; line = np.zeros(M); low = 0.; near = {int(p * SR): p for p in PLUCKS}
    F = np.interp(np.arange(n), np.arange(0, n, 64), [hz(i / SR) for i in range(0, n, 64)]); drive = np.zeros(n)
    for p in PLUCKS:
        k = int(p * SR); m = int(SR / F[k]); e = filt(r.normal(size=m + 400), 80, 5200)[200:200+m]; e -= np.roll(e, m // 5); drive[k:k+m] += e / abs(e).max()      # a plectrum, a fifth of the way along
    for i in range(n):
        d = SR / F[i] - .5; a = int(d); f = d - a; y = (1 - f) * line[(i - a) % M] + f * line[(i - a - 1) % M]; slack = max(0., (70 - F[i]) / 45)
        low += (.62 - .34 * slack) * (y - low); v = drive[i] + low * (.9965 - .03 * slack)
        lim = .5 - .38 * slack; out[i] = v; line[i % M] = v if abs(v) < lim else np.sign(v) * (lim - .35 * (abs(v) - lim))     # slack strings hit the frets
    y = norm(filt(out, 45, 6500), .7)
    for a, d in TURNS:                                 # the peg itself, very quietly
        h = hit(r, ((620, 60, .7), (1450, 90, .4)), (1500, 5000), .4, .05); i = int(a * SR); y[i:i+len(h)] += .035 * h
    x = np.stack([y * .72, y * .69], 1); x = room(x, wet=.12, sec=.5)[:n]; x += np.stack([filt(r.normal(size=n), 90, 900, order=2) for _ in (0, 1)], 1) * 2e-3; x[-4000:] *= np.linspace(1, 0, 4000)[:, None]
    sf.write(HERE / "peg.wav", x / abs(x).max() * .75, SR, subtype="PCM_16"); print("pitch at each pluck:", [f"{p}s {hz(p):.0f}" for p in PLUCKS])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(HERE / "peg.wav"), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(HERE / "peg.m4a")], check=True); subprocess.run([sys.executable, str(HERE.parent / "look.py"), str(HERE / "peg.wav"), str(HERE / "peg.png")], check=True)
