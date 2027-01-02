import soundfile as sf, numpy as np, sys
a,s=sf.read(sys.argv[1]); b,_=sf.read(sys.argv[2]); d=abs(a-b).max(1); on=np.flatnonzero(d>2e-4); e=d.reshape(-1,1)[:len(d)//s*s].reshape(-1,s).max(1); print("same length" if len(a)==len(b) else "LENGTH", "| seconds that differ:", [i for i in np.flatnonzero(e>2e-4)])
