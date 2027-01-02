import numpy as np, soundfile as sf, random, json
from math import gcd
from scipy.signal import resample_poly
c=["marin-m1","marin-m2","marin-m3","nova-m2","nova-m3","nova-m4","sage-m1","sage-m2","sage-m3","sage-q5"]; random.seed(5); random.shuffle(c); out=[]
for n in c:
    x,sr=sf.read(__import__("os").path.expanduser("~/porch/art/music/ding/say/h7.flac") if n=="OLD" else n+".trim.flac"); x=resample_poly(x,24000//gcd(24000,sr),sr//gcd(24000,sr)); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.08; out+=[x,np.zeros(int(24000*1.6))]
sf.write("lineup2.wav",np.concatenate(out),24000); json.dump(c,open("order2.json","w")); print(c)
