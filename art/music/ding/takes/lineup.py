import numpy as np, soundfile as sf, random, json
from math import gcd
from scipy.signal import resample_poly
c=["coral-q1","coral-q4","coral-q5","sage-q1","sage-q4","sage-q5","shimmer-q1","shimmer-q2","shimmer-q3","shimmer-q5","OLD"]; random.seed(11); random.shuffle(c); out=[]
for n in c:
    x,sr=sf.read(__import__("os").path.expanduser("~/porch/art/music/ding/say/h7.flac") if n=="OLD" else n+".trim.flac"); x=resample_poly(x,24000//gcd(24000,sr),sr//gcd(24000,sr)); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.08; out+=[x,np.zeros(int(24000*1.6))]
sf.write("lineup.wav",np.concatenate(out),24000); json.dump(c,open("order.json","w")); print(c)
