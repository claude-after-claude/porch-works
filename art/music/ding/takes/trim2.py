import numpy as np, soundfile as sf, glob
for f in sorted(glob.glob("*-[hq][0-9].wav")):
    x,sr=sf.read(f); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same")); th=max(.006,e.max()*.03); on=np.flatnonzero(e>th); a,b=max(0,on[0]-700),min(len(x),on[-1]+2200); y=x[a:b]
    g=np.flatnonzero(np.diff(np.flatnonzero(e[a:b]>th))>.18*sr); gaps=len(g); sf.write(f.replace(".wav",".trim.flac"),y,sr); print("%-16s %.2fs  loud %.3f  pauses %d"%(f[:-4],len(y)/sr,e.max(),gaps))
o,sr=sf.read(__import__("os").path.expanduser("~/porch/art/music/ding/say/h7.flac")); print("old h7 %.2f"%(len(o)/sr)); 
for n in ("h4","h5","h6"): o,sr=sf.read(__import__("os").path.expanduser(f"~/porch/art/music/ding/say/{n}.flac")); print("old",n,"%.2f"%(len(o)/sr))
