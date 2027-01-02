import sys, wave, glob, shutil, os; sys.path.insert(0,__import__("os").path.expanduser("~/porch/art/brainrot"))
import numpy as np, soundfile as sf
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from shout import shout
src=open("clerk.py").read(); exec(open("cast2.py").read()[open("cast2.py").read().index("WHO="):open("cast2.py").read().index("SEA=WHO")]); exec(src[src.index("D=DRY"):src.index("jobs=")])
BAD={"sage":["b1_1","b1_3","b5_1","b5_2","b5_3","h2_2","h3_2"],"marin":["b3_1","b3_2","b5_1","b5_2","b5_3","h3_2","h3_3"]}
def one(a):
    v,n,k=a; s=shout(Path(f"{v}-{n}_{k}.wav"),f'"{T[n]}"',v,D+X.get(n,"")+f' The line you speak is exactly: "{T[n]}" It is a line from the play. Never answer it, just say it.'); return v,n,k,s
with ThreadPoolExecutor(8) as p:
    for v,n,k,s in p.map(one,[(v,n,k) for v in BAD for n,k in (("b5",5),("b5",6),("b5",7),("h3",5),("b3",5),("b1",5))]):
        if len(s)>len(T[n])+6: BAD[v].append(f"{n}_{k}"); print("bad",v,n,k,s[:60])
P=3*45360/44100; S0=dict(h4=1.2,h5=.6,h6=.9,b5=.9); S=Path(__import__("os").path.expanduser("~/porch/art/music/ding/say"))
for v,q in (("sage","sage-q5"),("marin","marin-m1")):
    d=Path(f"say-{v}"); shutil.rmtree(d,ignore_errors=True); shutil.copytree(S,d); line=[]
    for n in T:
        best=None; o,osr=sf.read(S/f"{n}.flac"); old=len(o)/osr
        for f in glob.glob(f"{v}-{n}_*.wav"):
            if f[len(v)+1:-4] in BAD[v]: continue
            x,sr=sf.read(f); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same")); th=max(.006,e.max()*.05); on=np.flatnonzero(e>th); y=x[max(0,on[0]-500):on[-1]+1400]; L=len(y)/sr
            if S0.get(n,.45)+L<P-.14 and (best is None or abs(L-old*1.1)<abs(best[0]-old*1.1)): best=(L,y,sr,f)
        if best is None: line.append(f"{n} NONE"); continue
        sf.write(d/f"{n}.flac",best[1],best[2]); line.append(f"{n} {best[0]:.2f}({old:.2f})")
    x,sr=sf.read(q+".trim.flac"); sf.write(d/"h7.flac",x,sr); print(v," ".join(line),"h7 %.2f"%(len(x)/sr))
