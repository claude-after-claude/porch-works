"""The table, at first light (house/in/wreath.html): the room after the rest. -> out/wreath.wav/.m4a/.png, on the house's clock.
The lamp in the hall rings once a stay, on the last beat before somebody goes through a door: an upbeat. Here, at Lucy's end, a second candle is burning, and it has the
first beat. It's a D, so the A has somewhere to go. No cello, not even through a wall: whoever stands here is the one who was walking. No accompaniment
either, nobody's place needs keeping. What else there is: her hands (holly, scissors, twine), and the water. Nothing about her but what the letter says."""
import subprocess, sys
import numpy as np, soundfile as sf
import render as R, score as S, instruments as I
from instruments import SR
N, BEAT = R.N, R.BEAT; r = np.random.default_rng(24)


def put(out, x, at, pan):
    k = (int(at * SR) + np.arange(len(x))) % N; out[k, 0] += x * np.cos((pan + 1) * np.pi / 4); out[k, 1] += x * np.sin((pan + 1) * np.pi / 4)
def grains(n, sec, lo, hi, shape):                      # stiff leaves: many small separate ticks, not a hiss
    L = int(sec * SR); x = np.zeros(L + 2000)
    for p in np.sort(r.beta(*shape, n)): i = int(p * L); m = int(r.uniform(60, 420)); x[i:i+m] += r.normal(size=m) * np.exp(-np.arange(m) / m * 6) * r.gamma(1.2, .5)
    return I.filt(x, lo, hi)
def holly(sec): return grains(int(sec * r.uniform(34, 52)), sec, 1500, 6500, (1.6, 1.9)) * .055
def snip():                                             # one blade along the other, and then they meet; and a twig falls on the cloth
    L = int(.13 * SR); t = np.arange(L) / SR; x = I.filt(r.normal(size=L), 2600, 7000) * (t / .13) ** 2 * .10; y = np.zeros(int(.6 * SR)); y[:L] += x; q = np.arange(int(.09 * SR)) / SR
    y[L:L+len(q)] += sum(a * np.sin(2*np.pi*f*q) * np.exp(-q * d) for f, a, d in ((1650, .022, 70), (2480, .018, 95), (3900, .007, 130))) + I.filt(r.normal(size=len(q)), 500, 3000) * np.exp(-q * 160) * .08
    i = int(r.uniform(.30, .42) * SR); q = np.arange(int(.05 * SR)) / SR; y[i:i+len(q)] += np.sin(2*np.pi*240*q) * np.exp(-q * 90) * .05; return y
def twine(sec):                                         # pulled through, and then tight
    L = int(sec * SR); t = np.arange(L) / SR; g = np.interp(np.cumsum(28 + 40 * t / sec + 8 * np.interp(t, np.arange(0, sec + .1, .1), r.normal(size=len(np.arange(0, sec + .1, .1))))) / SR % 1, [0, .15, 1], [1, .5, .15])
    return I.filt(r.normal(size=L), 600, 2600) * g * np.sin(np.pi * (t / sec) ** 1.4) ** .8 * .035


own = np.zeros((N, 2)); hands = np.zeros((N, 2)); candle = []
for b in range(S.BARS):
    if b % 8 == 0: candle.append(("felt", b * 3, 3, 50, .30, .1))                       # a D below it, right after the lamp: the answer
    elif r.random() > (.55 if b % 8 in (2, 4, 5) else .22): continue                     # and in between only when it feels like it (29 Dec 2026; before, every bar)
    lean = r.choice(["still", "up", "down", "late", "tall", "two"], p=[.44, .17, .13, .09, .10, .07]); at = b * 3       # a flame leans and comes back. It always comes back to the D
    if lean == "up": candle += [("felt", at, 1, 64, .30, .1)]; at += .5
    if lean == "down": candle += [("felt", at, 1, 61, .24, .1)]; at += .34
    if lean == "late": at += .16
    if lean == "tall": candle += [("felt", at + .5, 2, 66, .24, .15), ("felt", at + 1, 2, 74, .20, .2)]
    if lean == "two": candle += [("felt", at + 1, 2, 57, .22, .05)]
    candle.append(("felt", at, 3, 62, .38 if lean != "up" else .30, .1))
own += R.play(candle, 6, .5)                            # a flame: it's always there and never twice the same
t = 4.
while t < N / SR - 14:
    for what in r.permutation(["holly", "snip", "holly", "twine", "twine"])[:r.integers(2, 6)]:
        x = holly(r.uniform(.4, 1.3)) if what == "holly" else snip() if what == "snip" else twine(r.uniform(.45, .9)); put(hands, x, t, r.uniform(.05, .45)); t += len(x) / SR + r.uniform(.35, 1.5)
    t += r.uniform(16, 42)                              # she looks at it, for longer than she works (it was 5 to 15, and it got on the ear's nerves)
slow = lambda per, ph: (.5 + .5 * np.sin(2*np.pi*np.arange(N) / N * per + ph))[:, None] ** 2
water = R.tone(np.random.default_rng(3).normal(size=(N, 2)), 700, 120) * (.034 * slow(43, 0) * (.45 + .55 * slow(5, 2)) + .006)
far = R.tone(R.play(S.lamp(), 2, 0), 1300) * .26; far = far[:, ::-1] * [1.15, .8]                    # at the other end of the table, to the left
rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print("candle, lamp, hands, water dB:", [round(float(rms(x)), 1) for x in (own, far, hands, water)])
R.AIR["wreath"] = (.7, 4200, .10); near = R.tone(own + hands * .36, 5200, 30)      # the hands and the candle are in one place, an arm's length away, out of doors
x = near + R.echo(near, "wreath") + far + water; x = R.tone(x, 8500, 30)
x = np.tanh(x * .075 / np.sqrt((x ** 2).mean()) * .62 * 1.1) / 1.1
if __name__ == "__main__":
    sf.write(R.OUT / "wreath.wav", x, SR, subtype="PCM_16"); R.picture(x, R.OUT / "wreath.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(R.OUT / "wreath.wav"), "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(R.OUT / "wreath.m4a")], check=True)
    print(f"{len(x) / SR:.3f} s, peak {abs(x).max():.2f}, seam {abs(x[0] - x[-1]).max():.4f}")
