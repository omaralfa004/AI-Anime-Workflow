import numpy as np,subprocess,glob,os,soundfile as sf,pyloudnorm as pl
from scipy.signal import resample_poly,butter,sosfilt
SR=48000;C='clips/';S='/mnt/user-data/uploads/Pichaq AI Anime Sample/Sound Tracks/'
def load(p,ss=0,d=None):
    a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',p,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
frames=[240,360,360,240,81,186,218,191,547,466,263,199,216,96,960]
segs=[l.split() for l in open('segs.txt')]
cid=[0,1,2,3,4,4,5,5,6,6,7,8,8,9,10]
gain={0:0,1:5,2:10,3:8,4:3,5:0,6:1,7:2,8:0,9:-4,10:1}
N=sum(frames)*2000; fx=np.zeros((N,2),np.float32); st=[];p=0
for (f,ss,_),n,c in zip(segs,frames,cid):
    st.append((c,float(ss),p/24,n/24))
    if c:
        x=load(C+f,ss,n/24)[:n*2000]; m=len(x); k=720
        x[:k]*=np.linspace(0,1,k)[:,None]; x[-k:]*=np.linspace(1,0,k)[:,None]
        fx[p*2000:p*2000+m]+=x*10**(gain[c]/20)
    p+=n
def T(c,t):
    for cc,ss,s,d in st:
        if cc==c and ss-1e-6<=t<ss+d+.1: return s+t-ss
    raise ValueError((c,t))
mu=np.zeros((N,2),np.float32)
def put(x,at,db=0,fi=.01,fo=.05):
    x=x.copy();a,b=int(fi*SR),int(fo*SR)
    x[:a]*=np.sin(np.linspace(0,np.pi/2,a))[:,None]; x[len(x)-b:]*=np.cos(np.linspace(0,np.pi/2,b))[:,None]
    i=int(at*SR);x=x[:N-i]; mu[i:i+len(x)]+=x*10**(db/20)
def norm(x,l): return x*10**((l-pl.Meter(SR).integrated_loudness(x))/20)
def drone(d,l):
    t=np.arange(int(d*SR))/SR;r=np.random.default_rng(3);o=[]
    for ch in (0,1):
        y=sum(a*np.sin(2*np.pi*f*(1+.0008*(ch*2-1))*t+ch)*(1+.25*np.sin(2*np.pi*(.07+.03*i)*t+i)) for i,(f,a) in enumerate([(65.41,1),(98,.5),(130.8,.45),(196,.2),(261.6,.08)]))
        w=sosfilt(butter(2,[90,420],'band',fs=SR,output='sos'),r.normal(size=len(t)))
        o.append(y+w*.9)
    return norm(np.stack(o,1).astype(np.float32),l)
def ring(d=3.2):
    t=np.arange(int(d*SR))/SR
    y=sum(a*np.exp(-t/q)*np.sin(2*np.pi*f*t) for f,a,q in [(2093,.5,1.1),(3322,.3,.8),(5274,.2,.5),(7459,.1,.3)])
    return np.stack([y,np.roll(y,300)],1).astype(np.float32)*.05
hit=load(glob.glob(S+'*oneshot*')[0]); deep=resample_poly(hit,3,2).astype(np.float32); hit/=abs(hit).max(); deep/=abs(deep).max()
fd=load(glob.glob(S+'ethnic*')[0]); im=load(glob.glob(S+'*binaire*')[0]); el=load(glob.glob(S+'*elegy*')[0]); kn=load(glob.glob(S+'*knife*')[0]); kn/=abs(kn).max()
lu=glob.glob(S+'*omadic*'); cues=[]
def cue(n,a,b): cues.append((n,round(a,2),round(b,2)))
# title
put(drone(10.5,-25),0,0,1.8,2.5); cue('title drone',0,10.5)
put(kn,.95,-11,.005,.1); cue('steel scrape',.95,2.05)
put(deep,2.5,-3); cue('deep hit',2.5,8.5)
put(ring(),6.4,0,.35,.5); cue('blade ring',6.4,9.6)
# theft pulse -> home
a,b=8.4,T(2,3); put(norm(fd,-27)[:int((b-a)*SR)],a,0,2.5,3); cue('frame drum',a,b)
if lu:
    L=norm(load(lu[0]),-23)
    put(L[:int(5*SR)],4.0,0,.05,1.5); cue('lute title',4,9)
    a,b=T(2,2),T(4,3.35); put(L[:int((b-a)*SR)],a,-3,1,.07); cue('lute home',a,b)
    a=T(10,29.6); put(L[:int((N/SR-a)*SR)],a,2,.8,3); cue('lute hug',a,N/SR)
# rooftop
a,b=T(5,10.05),T(6,0)+.15; put(drone(b-a,-27),a,0,2,.15); cue('rooftop drone',a,b)
# fight
for t,g in [(8.2,-7),(9.4,-8),(10.05,-6),(10.75,-7),(11.25,-7),(11.6,-6)]: put(deep if g==-6 or t==8.2 else hit,T(7,t),g)
cue('single hits',T(7,8.2),T(7,11.6))
a=T(8,0);b=T(8,14.083); I=norm(im,-24); so=43.19-(b-a)
put(I[int(so*SR):int(43.9*SR)],a,0,.05,.5); put(deep,a,-5); put(deep,b,-2); cue('fight drums',a,b)
a,b=T(10,7.4),T(10,24.6); put(norm(el,-21)[int(7.35*SR):int((7.35+b-a)*SR)],a,0,.6,2.2); cue('elegy',a,b)
t0=T(4,0)
lead=np.load('tone.npy')[:int(5.0*SR)]*10**((gain[4]+1.5)/20);k=np.arange(len(lead))/SR
env=np.where(k<4.1,np.sin(np.clip(k/4.1,0,1)*np.pi/2)**2.2,np.cos(np.clip((k-4.1)/.9,0,1)*np.pi/2))
lead=lead*env[:,None].astype(np.float32); i0=int((t0-4.1)*SR); mu[i0:i0+len(lead)]+=lead; cue('lead-in to clip 4',t0-4.1,t0+.9)
mix=fx+mu; g=10**(4.923297539111353/20); sf.write('out/lead.wav',lead*g,SR,subtype='PCM_24'); print('global gain dB',20*np.log10(g))
os.makedirs('out',exist_ok=True)
sf.write('out/fx.wav',fx*g,SR,subtype='FLOAT'); sf.write('out/mu.wav',mu*g,SR,subtype='FLOAT'); sf.write('out/mix.wav',mix*g,SR,subtype='FLOAT')
print(*cues,sep='\n'); print('segments',[(c,ss,round(s,2)) for c,ss,s,d in st])
M=pl.Meter(SR,block_size=.4)
for n,a,b in cues:
    i,j=int(a*SR),min(N,int(max(b,a+.5)*SR)); print(n,'music %.1f fx %.1f'%tuple(M.integrated_loudness(q[i:j]*g) for q in(mu,fx)))
