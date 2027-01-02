"""Everybody's lines, by a small speech model (Kokoro, on this machine). P is the time from one ding to the next. A line has to fit between two of them, or be cut off by one."""
import sys, json; import numpy as np, soundfile as sf; from kokoro_onnx import Kokoro; from pathlib import Path
H = Path(__file__).resolve().parent; K = Path("/var/tmp/dj-horn/kokoro"); k = Kokoro(str(K / "kokoro-v1.0.int8.onnx"), str(K / "voices-v1.0.bin")); P = 3 * 45360 / 44100
WHO = dict(guest=("am_michael", 1.), dj=("af_nicole", 1.05), clerk=("bf_emma", 1.02), lift=("bf_isabella", 1.), man=("bm_lewis", 1.05), cook=("af_bella", 1.05), host=("am_puck", 1.08), player=("af_sky", 1.0), ring=("am_fenrir", 1.05), boxer=("am_onyx", 1.1), conductor=("bm_fable", 1.05), triangle=("bf_lily", 1.0), old=("bm_george", .92), young=("af_heart", .95))
LINES = [l.rstrip("\n").split("|") for l in open(H / "lines.txt") if l.strip() and l[0] != "#"]
for n, who, text in LINES:
    f = H / "say" / f"{n}.flac"; mark = H / "say" / f"{n}.txt"
    if f.exists() and mark.exists() and mark.read_text() == who + text: x, sr = sf.read(f)
    else:
        v, sp = WHO[who]; x, sr = k.create(text, voice=v, speed=sp, lang="en-gb" if v[0] == "b" else "en-us"); on = np.flatnonzero(abs(x) > .01); x = x[max(0, on[0] - 300):on[-1] + 1500]; sf.write(f, x, sr); mark.write_text(who + text)
    print(f"{n:6s}{len(x)/sr:5.2f} {'TOO LONG' if len(x)/sr > P - .55 else ''} {who}: {text}", flush=True)
