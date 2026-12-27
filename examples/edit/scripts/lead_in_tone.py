import numpy as np,soundfile as sf
SR=48000;y,_=sf.read('s4.wav');rng=np.random.default_rng(11);n=16384;w=np.hanning(n)
st=[int(t*SR) for t in np.r_[np.arange(.0,.62,.04),np.arange(1.6,2.3,.04)]]
mag=np.median([np.abs(np.fft.rfft(y[s:s+n]*w[:,None],axis=0)) for s in st],0)
f=np.fft.rfftfreq(n,1/SR);mag*=(1/(1+(f/1500)**4))[:,None]
D=6.0;L=int(D*SR);h=n//4;out=np.zeros((L+2*n,2))
for i in range(0,L+n,h):
    ph=np.exp(2j*np.pi*rng.random(len(f)))[:,None]*np.exp(1j*rng.normal(0,.5,(len(f),2)))
    out[i:i+n]+=np.fft.irfft(mag*ph,axis=0)*w[:,None]
out=out[n:n+L]
# level match on the drone band against the quietest steady part of clip 4
def band(x):
    X=np.fft.rfft(x[:,:2]*np.hanning(len(x))[:,None],axis=0);q=np.fft.rfftfreq(len(x),1/SR);k=(q>45)&(q<1000);return np.sqrt((np.abs(X[k])**2).sum()/len(x)**2)
ref=np.median([band(y[int(a*SR):int((a+.4)*SR)]) for a in(.02,.1,1.65,1.8,2.0,2.2)]);cur=np.median([band(out[int(a*SR):int((a+.4)*SR)]) for a in np.arange(0,5,.4)])
out*=ref/cur;print('tone rms',20*np.log10(np.sqrt((out**2).mean())))
np.save('tone.npy',out.astype(np.float32))
