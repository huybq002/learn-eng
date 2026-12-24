import glob,os,numpy as np,soundfile as sf,json,subprocess,kokoro_onnx,onnxruntime as o
from concurrent.futures import ThreadPoolExecutor
k=kokoro_onnx.Kokoro('models/kokoro-timestamped.onnx','models/voices-v1.0.bin');S=o.InferenceSession('models/kokoro-timestamped.onnx');V=k.get_voice_style('af_heart');SR=24000
# id, text, speed, pause after
L=[("hook1","Ten minutes into my first day at work,",.86,.12),("hook2","I poured coffee on a customer's laptop.",.84,.5),
("name","My name is Linh.",.84,.3),("work","I work at a small café.",.84,.55),("tom","Tom gives me a large coffee.",.84,.5),
("cup","I look at the cup,",.82,.2),("floor","not at the floor.",.8,.45),("bag","And on the floor, there is a bag.",.8,.65),
("fly","The coffee flies!",.86,.6),("quiet","The whole café goes quiet.",.78,.8),("say","What would you say?",.82,1.0)]
PH={"Linh.":"lˈɪn."}
def ph(w):return k.tokenizer.phonemize(w,'en-us').strip()
aud=[np.zeros(int(.25*SR))];n=len(aud[0]);out=[]
for id,t,sp,gap in L:
    ws=t.split();p=ph(t.replace("Linh","Lin"))
    if len(p.split())!=len(ws):print("ghep tu:",id,p);p=" ".join(ph(w) for w in ws)
    tok=k.tokenizer.tokenize(p);x=[0,*tok,0]
    w,d=S.run(None,{"input_ids":np.array([x]),"style":V[len(tok)].reshape(1,256).astype(np.float32),"speed":np.array([sp*.8],np.float32)})
    w,d=w[0],d[0].astype(float);u=len(w)/d.sum();c=np.concatenate([[0],np.cumsum(d)])*u
    vis=[q for q in p if k.tokenizer.tokenize(q)];assert len(vis)==len(tok)
    st=[];new=True
    for i,q in enumerate(vis):
        if q==' ':new=True
        elif new:st.append(c[i+1]);new=False
    assert len(st)==len(ws),(id,p,len(st))
    e=np.where(np.abs(w)>.01)[0];a,b=max(0,e[0]-600),min(len(w),e[-1]+1800);w=w[a:b].astype(float);w[-600:]*=np.linspace(1,0,600)
    out.append(dict(id=id,text=t,start=n/SR,end=(n+len(w))/SR,words=[dict(w=q,t=round((n+max(0,s-a))/SR,3)) for q,s in zip(ws,st)]))
    g=np.zeros(int(gap*SR));aud+=[w,g];n+=len(w)+len(g)
a=np.concatenate(aud);a*=.8/np.abs(a).max();sf.write('public/voice.wav',a,SR,subtype='PCM_16');open('models/loi-doc.txt','w').write(' '.join(x[1] for x in L))
cu=json.loads(subprocess.check_output([next(f for f in glob.glob('models/Rhubarb*/rhubarb*') if os.path.basename(f) in ('rhubarb','rhubarb.exe')),'-q','-f','json','-d','models/loi-doc.txt','--extendedShapes','GHX','public/voice.wav']))['mouthCues']
json.dump(dict(dur=len(a)/SR,lines=out,cues=cu),open('src/tap01-thu.json','w'));print('dur',len(a)/SR,'wpm',sum(len(x[1].split()) for x in L)/sum(x['end']-x['start'] for x in out)*60)
for x in out:print(x['id'],round(x['start'],2),round(x['end'],2),[q['t'] for q in x['words']])
