#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""balance.py: how loud is each part to an ear (250 to 5000 Hz), while it plays?"""
from band import *; from scipy.signal import sosfiltfilt
def ear(B):
    f = butter(2, (250, 5000), "band", fs=SR, output="sos"); out = {}
    for k, v in B.bus.items(): y = sosfiltfilt(f, v.mean(1)) * MIX.get(k, 1); n = len(y) // 4410; e = np.sqrt((y[:n * 4410].reshape(n, 4410) ** 2).mean(1)); out[k] = round(float(20 * np.log10(np.sqrt((e[e > .15 * e.max()] ** 2).mean()))), 1)
    return out
