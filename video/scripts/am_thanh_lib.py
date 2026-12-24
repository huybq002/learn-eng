"""Bộ tiếng động và nhạc tự tổng hợp, dùng chung cho mọi tập. Âm(ep) nạp giọng và mốc giờ, xuat() trộn ra public/<file>."""
import numpy as np,soundfile as sf,json,subprocess
r=np.random.default_rng(1);pi2=2*np.pi;sr=24000
def nap(ep):
    global v,d,L,N,T,bed,mus,quiet
    v,_=sf.read(f'public/voice-{ep}.wav');d=json.load(open(f'src/{ep}.json'));L={x['id']:x for x in d['lines']};N=len(v);T=np.arange(N)/sr;bed=np.zeros(N);mus=np.zeros(N);quiet=np.ones(N)
s=lambda i:L[i]['start'];e=lambda i:L[i]['end'];w=lambda i,k:L[i]['words'][k]['t']
def add(t0,x,b=None):
    b=bed if b is None else b;a=max(0,int(t0*sr));n=min(len(x),N-a)
    if n>0:b[a:a+n]+=x[:n]
tt=lambda D:np.arange(int(D*sr))/sr
lp=lambda x,n:np.convolve(x,np.ones(n)/n,'same')
def noise(D,n,dec,att=.004):t=tt(D);x=lp(r.standard_normal(len(t)),n);return x/x.std()*np.exp(-t*dec)*np.minimum(1,t/att)
def whoosh(D=.35,g=.05):t=tt(D);x=lp(r.standard_normal(len(t)),7);return g*x/x.std()*np.sin(np.pi*t/D)**2
def boom(g=.4,f=80):t=tt(.6);return g*np.sin(pi2*(f*t-30*t*t))*np.exp(-t*8)
def tone(f,D,dec,g):t=tt(D);return g*np.exp(-t*dec)*np.minimum(1,t/.005)*(np.sin(pi2*f*t)+.35*np.sin(pi2*2*f*t)*np.exp(-t*dec))
def pluck(f,g):return tone(f,.35,11,g)
def boing(g=.14):t=tt(.5);return g*np.sin(pi2*(260*t+60*np.sin(pi2*9*t)*np.exp(-t*5)/9))*np.exp(-t*6)
def slide(a,b,D,g):t=tt(D);return g*np.sin(pi2*(a*t+(b-a)*t*t/(2*D)))*np.sin(np.pi*np.minimum(1,t/D))**.5
def splash(g=.16):return np.r_[g*noise(.9,4,5)]
C=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]
def bounce(t0,t1,bpm=112):
    b=60/bpm;i=0
    while t0+i*b/2<t1-.05:
        c=C[(i//8)%4];x=t0+i*b/2
        if i%4==0:add(x,tone(c[0]/2,.4,8,.10),mus)
        if i%2:[add(x,pluck(f,.03),mus) for f in c]
        if i%8 in(0,3,6):add(x,pluck(c[(i//3)%3]*2,.055),mus)
        add(x,.012*noise(.05,1,70),mus);i+=1
def drone(t0,t1,g=.05):
    t=tt(t1-t0);x=g*(np.sin(pi2*55*t)+.7*np.sin(pi2*58.3*t)+.35*np.sin(pi2*110*t))*np.minimum(1,t/.5)*np.minimum(1,(t[-1]-t)/.15);add(t0,x,mus)
    q=t0
    while q<t1-.2:add(q,boom(.16,60));add(q+.22,boom(.10,60));q+=.95
def nhac(t0,t1,bpm=112):bounce(t0,t1,bpm)
def lang(a,b):quiet[int(a*sr):int(b*sr)]=.12
def chim(t0):
    for k in range(3):add(t0+k*.13,slide(2600+300*k,3300+200*k,.09,.03))
def xuat(ra):
    env=lp((np.abs(v)>.02).astype(float),4800);amb=lp(r.standard_normal(N),40);amb*=.007/amb.std()
    sf.write('models/pre.wav',v+mus*(1-.45*np.clip(env*1.5,0,1))+bed*(1-.3*np.clip(env*1.5,0,1))+amb*quiet,sr)
    subprocess.run(f'ffmpeg -y -v error -i models/pre.wav -af acompressor=threshold=-16dB:ratio=3:attack=5:release=120,loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 public/{ra}',shell=True,check=True)
