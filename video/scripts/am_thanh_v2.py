"""Nhạc và tiếng động tự tổng hợp cho tap01-v2, canh theo mốc giờ trong src/tap01-v2.json."""
import numpy as np,soundfile as sf,json,subprocess
v,sr=sf.read('public/voice-tap01-v2.wav');d=json.load(open('src/tap01-v2.json'));L={x['id']:x for x in d['lines']};N=len(v);T=np.arange(N)/sr;r=np.random.default_rng(1);bed=np.zeros(N);mus=np.zeros(N)
s=lambda i:L[i]['start'];e=lambda i:L[i]['end'];w=lambda i,k:L[i]['words'][k]['t'];pi2=2*np.pi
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
# mở đầu
add(0,slide(900,250,.32,.07));add(.3,splash(.2));add(.3,boom(.5));add(s('laptop')-.15,whoosh());add(s('laptop'),tone(110,1.2,2.5,.10));add(s('laptop'),tone(116.5,1.2,2.5,.10))
for k in(2,3,4):add(w('no',k),boom(.22,120))
t=tt(.35);add(s('me')-.24,.10*np.sin(pi2*(900*t+1500*np.sin(pi2*5*t)/31))*(1-t/.35));bounce(s('me')+.15,s('early')-.3,96)
add(s('me')+.12,boing(.09));add(w('me',5),boing(.09))
a=s('early')-.25;add(a,.03*noise(1.7,2,.4));add(a,slide(300,1500,1.5,.035))
for k in range(12):add(a+.15+k*.11,tone(1800,.04,60,.05))
bounce(s('hi')-.35,w('nice',1),116);t=tt(.3);add(w('nice',1),slide(500,180,.35,.08))
add(w('nice',3),boing(.2));bounce(s('good')-.4,s('steps')-.1,116);add(w('good',7),tone(1318,.5,7,.08));add(w('four',6),.05*noise(.7,1,4));add(e('ok')-.15,tone(1568,.6,6,.07));add(e('ok')-.07,tone(2093,.6,6,.06))
for k,g in((0,.25),(2,.33),(4,.42)):add(w('steps',k)-.02,boom(g,100));add(w('steps',k),tone(196*(1+k*.06),.5,5,.07))
drone(s('steps'),s('whoa')-.3,.03);add(s('whoa')-.1,boom(.6,95));add(s('whoa')-.1,.06*noise(.25,6,12));add(s('whoa')+.05,slide(280,950,1.5,.05))
q=e('whoa')+.85;add(q-.02,splash(.2));add(q,boom(.55));add(q+.75,tone(1200,.12,30,.05));add(q+1.15,tone(1050,.12,30,.045))
drone(s('five')-.4,s('del')-.25);add(w('five',0),boom(.3))
add(w('del',4),boing(.24));add(w('del',4)+.55,slide(420,110,.8,.07))
add(s('sorry')-.4,whoosh(.3,.07));drone(s('what')-.15,s('quiz')-.25,.06)
for k in range(3):add(s('quiz')+k*.16,pluck(523*(1+k*.25),.07))
z=e('quiz')+.1
for k in range(5):add(z+k*.5,tone(1000 if k%2 else 1300,.08,40,.10))
for k,f in enumerate((523,659,784,1046)):add(z+2.5+k*.09,tone(f,1.0,4,.09))
for x in('hi','nice','good','four','ok','del','what','quiz'):add(s(x)-.2,whoosh(.22,.022))
env=lp((np.abs(v)>.02).astype(float),4800);amb=lp(r.standard_normal(N),40);amb*=.007/amb.std()
quiet=1-((T>q+.35)&(T<s('five')-.4))*.85
sf.write('models/pre2.wav',v*1.0+mus*(1-.45*np.clip(env*1.5,0,1))+bed*(1-.3*np.clip(env*1.5,0,1))+amb*quiet,sr)
subprocess.run('ffmpeg -y -v error -i models/pre2.wav -af acompressor=threshold=-16dB:ratio=3:attack=5:release=120,loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 public/mix-02.wav',shell=True,check=True)
