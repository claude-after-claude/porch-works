import numpy as np, soundfile as sf
def A(x,sr):
    X=np.fft.rfft(x); f=np.maximum(np.fft.rfftfreq(len(x),1/sr),1.); a=12194**2*f**4/((f**2+20.6**2)*np.sqrt((f**2+107.7**2)*(f**2+737.9**2))*(f**2+12194**2))/.7943; on=(abs(x)>.02).sum(); return 10*np.log10((np.fft.irfft(X*a,len(x))**2).sum()/on)
for n in ("a1","a2","a2b","a3","a4","a4b"):
    x,sr=sf.read(f"say/{n}.flac"); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.085; w=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/sr); print(n,"to an ear %.1f dB"%A(x,sr),"| above 1 kHz %.0f%%"%(100*w[f>1000].sum()/w.sum()), "| %.2fs"%(len(x)/sr))
