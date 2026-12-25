"""Every stretch of every steady tone in a sound, by channel: a list of beads. For a sound where tones come and go.
    uv run -q --no-project --with numpy --with scipy python events.py x.mp3 [depth_dB=26]"""
import sys, subprocess, numpy as np
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import spectrogram, find_peaks
src = Path(sys.argv[1]); depth = float(sys.argv[2]) if len(sys.argv) > 2 else 26; wav = src.with_suffix('.ev.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-ar', '22050', str(wav)], check=True)
sr, xx = wavfile.read(wav); xx = xx.astype(np.float32)/32768
if xx.ndim == 1: xx = np.stack([xx, xx], 1)
N, H = 4096, 256
f, t, SL = spectrogram(xx[:, 0], sr, nperseg=N, noverlap=N-H); SR = spectrogram(xx[:, 1], sr, nperseg=N, noverlap=N-H)[2]
S = SL + SR; A = 10*np.log10(S+1e-14); top = A.max()
mx = A.max(1); pk, _ = find_peaks(mx, height=top-depth, distance=3, prominence=8)
ev = []
for i in pk:
    tr = A[max(0, i-1):i+2].max(0); on = tr > max(tr.max()-14, top-depth-6)
    d = np.diff(np.concatenate([[0], on.astype(int), [0]])); st, en = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    for a, b in zip(st, en):
        if t[min(b, len(t)-1)] - t[a] < 0.12: continue
        l_, r_ = SL[max(0, i-1):i+2, a:b].sum(), SR[max(0, i-1):i+2, a:b].sum()
        ev.append((t[a], t[min(b, len(t)-1)], f[i], tr[a:b].max()-top, (r_-l_)/(r_+l_+1e-20)))
# drop octave copies: same times, twice the pitch, much weaker
keep = []
for e in ev:
    if any(abs(e[2]/o[2]-2) < 0.02 and abs(e[0]-o[0]) < 0.1 and abs(e[1]-o[1]) < 0.1 and e[3] < o[3]-10 for o in ev): continue
    keep.append(e)
keep.sort()
print(f"{src.name}: {len(keep)} beads (tones within {depth:.0f} dB of the strongest, octave copies left out)")
for a, b, fr, lv, pan in keep:
    print(f"  {a:5.2f} - {b:5.2f}  ({b-a:4.2f} s)  {fr:6.0f} Hz  {lv:5.1f} dB  {'left ' if pan < -0.33 else 'right' if pan > 0.33 else 'mid  '} {pan:+.2f}")
ts = np.arange(0, t[-1], 0.25); cnt = [sum(1 for e in keep if e[0] <= u < e[1]) for u in ts]
print("how many sound at once, every quarter second:"); print("".join(str(min(c, 9)) for c in cnt))
