#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile --with praat-parselmouth python
"""steady.py: VocalSet's long-tone recordings hold several notes each. Finds every stretch in which the person really stands on one note (Praat's pitch, vibrato evened out). -> steady.json [[recording, from, to, pitch, wobble in cents, level dB, how long that whole breath was]]"""
import json, collections, numpy as np, parselmouth; from pathlib import Path
V = Path("/var/tmp/dj-choir/v"); out = []
for f in sorted(V.glob("*_long_*.wav")):
    n = f.stem; kind = n.split("_")[2]
    if kind not in ("pp", "straight", "messa", "forte") or n[-1] not in "ao": continue
    s = parselmouth.Sound(str(f)); s = s.convert_to_mono() if s.n_channels > 1 else s; p = s.to_pitch_ac(time_step=.01, pitch_floor=70, pitch_ceiling=1100, octave_jump_cost=.9); h = p.selected_array["frequency"]; t = p.xs(); x = s.values[0]; sr = s.sampling_frequency
    on = np.where(h > 0)[0]; cuts = np.where(np.diff(on) > 15)[0]; runs = list(zip([on[0]] + [on[c + 1] for c in cuts], [on[c] for c in cuts] + [on[-1]])) if len(on) else []          # unbroken singing: one breath
    m = np.where(h > 0, 69 + 12 * np.log2(np.maximum(h, 1) / 440), np.nan); k = 11; sm = np.array([np.nanmean(m[max(0, i - k):i + k + 1]) if np.isfinite(m[max(0, i - k):i + k + 1]).sum() > k else np.nan for i in range(len(m))]); i = 0
    while i < len(sm):                                               # grow a stretch as long as the evened-out pitch stays within 45 cents of the stretch's own middle
        if not np.isfinite(sm[i]): i += 1; continue
        j = i + 1; c = sm[i]
        while j < len(sm) and np.isfinite(sm[j]) and abs(sm[j] - c) < .45: c += (sm[j] - c) / (j - i + 1) if j - i < 150 else 0; j += 1
        if (j - i) * .01 > 1.9:
            a, b = t[i] + .1, t[j - 1] - .1; y = x[int(a * sr):int(b * sr)]; out.append([n, round(float(a), 2), round(float(b), 2), round(float(np.nanmedian(sm[i:j])), 3), round(float(np.nanstd(m[i:j]) * 100)), round(float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 1), round(max([(q - r) * .01 for r, q in runs if r <= i + 20 and q >= j - 20] or [b - a]), 1)])
        i = j
json.dump(out, open("steady.json", "w")); d = [b - a for _, a, b, *_ in out]; B = {q[0]: q[6] for q in out}; print("breaths: middle", round(float(np.median(list(B.values()))), 1), "s, longest", max(B.values())); print(len(out), "held notes in", len({q[0] for q in out}), "recordings by", len({q[0].split('_')[0] for q in out}), "people; middle length", round(float(np.median(d)), 1), "s, longest", round(max(d), 1))
for sex in "fm": print(sex, sorted(collections.Counter(round(q[3]) for q in out if q[0][0] == sex).items()))
