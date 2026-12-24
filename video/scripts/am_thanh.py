import numpy as np,soundfile as sf,json,subprocess
v,sr=sf.read('public/voice.wav');d=json.load(open('src/tap01-thu.json'));L={x['id']:x for x in d['lines']};N=len(v);T=np.arange(N)/sr;r=np.random.default_rng(1)
def lp(x,n):return np.convolve(x,np.ones(n)/n,'same')
m=np.zeros(N);b=60/76
for bar in range(20):
    c=[(196,246.9,293.7,370),(164.8,196,246.9,293.7),(130.8,164.8,196,246.9),(146.8,185,220,261.6)][bar%4]
    for i in range(8):
        a=int((bar*4+i*.5)*b*sr)
        if a>=N:break
        f=c[[0,2,1,3,2,1,3,2][i]]*2;t=np.arange(min(int(1.1*sr),N-a))/sr;m[a:a+len(t)]+=.07*np.exp(-t*4)*np.minimum(1,t/.008)*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-t*5))
        if i in(0,4):t=np.arange(min(int(1.8*sr),N-a))/sr;m[a:a+len(t)]+=.1*np.exp(-t*1.8)*np.minimum(1,t/.02)*np.sin(np.pi*c[0]*t*1)
amb=lp(r.standard_normal(N),40);amb*=.012/amb.std()*(1+.4*np.sin(2*np.pi*.7*T))
q0,q1=L['fly']['end']+.25,L['say']['start']-.1
gate=np.clip(1-(T-q0)/.12,0,1)+np.clip((T-q1)/.6,0,1)*.8
env=lp((np.abs(v)>.02).astype(float),4800);bed=(m*(1-.5*np.clip(env*1.5,0,1))+amb)*gate
def add(t0,x):
    a=int(t0*sr);n=min(len(x),N-a);bed[a:a+n]+=x[:n]
def ns(D,n,dec):t=np.arange(int(D*sr))/sr;x=lp(r.standard_normal(len(t)),n);return x/x.std()*np.exp(-t*dec)*np.minimum(1,t/.004)
def thud():t=np.arange(int(.35*sr))/sr;return .4*np.sin(2*np.pi*(95*t-70*t*t))*np.exp(-t*13)
h2=L['hook2']['start']-.12;add(h2+.72,.07*ns(1.1,5,3))
add(L['fly']['start']-.12-.42,thud());add(L['fly']['start']-.1,.06*ns(.7,9,3))
sp=L['quiet']['start']-.12-.4;add(sp,.13*ns(.8,4,6));add(sp,.6*thud())
for i in range(3):
    t=np.arange(int(.12*sr))/sr;add(L['quiet']['end']+.12+i*.42-.0,.09*np.sin(2*np.pi*(700*t+3200*t*t))*np.exp(-t*35)) if L['quiet']['end']+.12+i*.42<q1 else None
sf.write('models/pre.wav',v+bed,sr);subprocess.run('ffmpeg -y -v error -i models/pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 public/mix.wav',shell=True,check=True)
