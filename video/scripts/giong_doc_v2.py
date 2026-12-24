import glob,os,numpy as np,soundfile as sf,json,subprocess,kokoro_onnx,onnxruntime as o
from concurrent.futures import ThreadPoolExecutor
k=kokoro_onnx.Kokoro('models/kokoro-timestamped.onnx','models/voices-v1.0.bin');S=o.InferenceSession('models/kokoro-timestamped.onnx');SR=24000
# id, text, speed, pause after
# mã, người nói (N = Linh kể chuyện), lời, tốc độ, quãng nghỉ sau câu
L=[("laptop","HART","My laptop!",1.0,.35),("no","LINH","Oh no. No, no, no!",1.0,.3),
("me","N","This is me. It is my first day at work.",.95,.45),("early","N","Ten minutes earlier.",.95,.55),
("hi","TOM","Hi! I'm Tom. And you are?",1.0,.4),("nice","LINH","Hello! I am... nice!",.95,.7),
("good","TOM","Good to know. Nice to meet you, Nice!",1.0,.45),("four","TOM","Table four, please. Be careful. It's hot!",1.0,.3),
("ok","LINH","No problem!",1.0,.35),("steps","N","One step. Two steps. Three steps.",.95,.2),
("whoa","LINH","Whoa!",.8,2.7),("five","HART","Five years of work was on that computer.",.92,.6),
("del","LINH","I am so... so... delicious!",.95,.75),("sorry","TOM","Sorry! Say sorry!",1.0,.35),
("what","HART","What did you say?",.85,.55),("quiz","LINH","What should I say?",.92,4.1)]
VO={"LINH":"af_heart","N":"af_heart","TOM":"am_puck","HART":"bf_emma"}
PH={"Linh.":"lˈɪn."}
def ph(w,g='en-us'):return k.tokenizer.phonemize(w,g).strip()
aud=[np.zeros(int(1.0*SR))];n=len(aud[0]);out=[]
for id,who,t,sp,gap in L:
    V=k.get_voice_style(VO[who]);G='en-gb' if who=='HART' else 'en-us'
    ws=t.split();p=ph(t.replace("Linh","Lin"),G)
    if len(p.split())!=len(ws):print("ghep tu:",id,p);p=" ".join(ph(w,G) for w in ws)
    tok=k.tokenizer.tokenize(p);x=[0,*tok,0]
    w,d=S.run(None,{"input_ids":np.array([x]),"style":V[len(tok)].reshape(1,256).astype(np.float32),"speed":np.array([sp*.75],np.float32)})
    w,d=w[0],d[0].astype(float);u=len(w)/d.sum();c=np.concatenate([[0],np.cumsum(d)])*u
    vis=[q for q in p if k.tokenizer.tokenize(q)];assert len(vis)==len(tok)
    st=[];new=True
    for i,q in enumerate(vis):
        if q==' ':new=True
        elif new:st.append(c[i+1]);new=False
    assert len(st)==len(ws),(id,p,len(st))
    e=np.where(np.abs(w)>.01)[0];a,b=max(0,e[0]-600),min(len(w),e[-1]+1800);w=w[a:b].astype(float);w[-600:]*=np.linspace(1,0,600);w*=.075/np.sqrt((w[np.abs(w)>.01]**2).mean())
    out.append(dict(id=id,who=who,text=t,start=n/SR,end=(n+len(w))/SR,words=[dict(w=q,t=round((n+max(0,s-a))/SR,3)) for q,s in zip(ws,st)]))
    g=np.zeros(int(gap*SR));aud+=[w,g];n+=len(w)+len(g)
a=np.concatenate(aud);a*=.8/np.abs(a).max();sf.write('public/voice-02.wav',a,SR,subtype='PCM_16');open('models/loi-02.txt','w').write(' '.join(x[2] for x in L))
cu=json.loads(subprocess.check_output([next(f for f in glob.glob('models/Rhubarb*/rhubarb*') if os.path.basename(f) in ('rhubarb','rhubarb.exe')),'-q','-f','json','-d','models/loi-02.txt','--extendedShapes','GHX','public/voice-02.wav']))['mouthCues']
json.dump(dict(dur=len(a)/SR,lines=out,cues=cu),open('src/tap01-v2.json','w'));print('dur',len(a)/SR,'wpm',sum(len(x[2].split()) for x in L)/sum(x['end']-x['start'] for x in out)*60)
for x in out:print(x['id'],round(x['start'],2),round(x['end'],2),[q['t'] for q in x['words']])
