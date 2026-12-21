"""Word timings for an external narration: the same text is spoken by Kokoro phrase by phrase (known times) and matched with DTW."""
import sys, json, re, subprocess, numpy as np
from kokoro_onnx import Kokoro
src, txt, out = sys.argv[1:4]
SR=16000; HOP=320
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
def feat(x):
    n=400; fr=np.lib.stride_tricks.sliding_window_view(np.pad(x,(200,200)),n)[::HOP]*np.hanning(n)
    S=np.abs(np.fft.rfft(fr,512))**2
    m=lambda f:2595*np.log10(1+f/700); e=700*(10**(np.linspace(m(80),m(7600),34)/2595)-1)/SR*512
    F=np.array([np.interp(np.arange(257),[e[i],e[i+1],e[i+2]],[0,1,0]) for i in range(32)]); L=np.log(S@F.T+1e-6)
    en=L.mean(1,keepdims=True); L=np.maximum(L,np.percentile(en,3)); C=L@np.cos(np.pi/32*(np.arange(32)[:,None]+.5)*np.arange(1,14))
    C=(C-C.mean(0))/C.std(0); en=(en-en.mean())/en.std(); return np.hstack([C,en*2])
words=open(txt,encoding='utf-8').read().split(); ch=[];c=[]
for w in words:
    c.append(w)
    if len(c)>=3 or re.search(r'[.,!?]$',w): ch.append(c); c=[]
if c: ch.append(c)
k=Kokoro('E:/tmp/ss/models/kokoro.onnx','E:/tmp/ss/models/voices.bin')
ref=[]; b=[0]
for c in ch:
    y,r=k.create(' '.join(c),voice='am_puck',speed=1.0,lang='en-us'); y=np.interp(np.arange(0,len(y),r/SR),np.arange(len(y)),y)
    nz=np.where(np.abs(y)>.01*np.abs(y).max())[0]; y=y[nz[0]:nz[-1]]
    if re.search(r'[.!?]$',c[-1]): y=np.r_[y,np.zeros(3200)]
    ref.append(y); b.append(b[-1]+len(y))
x=load(src); X=feat(x); R=feat(np.concatenate(ref)); print(len(x)/SR,b[-1]/SR,flush=True)
D=np.sqrt(((R**2).sum(1)[:,None]+(X**2).sum(1)[None]-2*R@X.T).clip(0)); n,m=D.shape
A=np.full((n+1,m+1),1e18); A[0,0]=0; T=np.zeros((n+1,m+1),np.int8)
for i in range(1,n+1):
    p0=A[i-1,:-1]; p1=A[i-1,1:]+.6; row=A[i]; d=D[i-1]
    best=np.minimum(p0,p1); w=(p1<p0).astype(np.int8)
    for j in range(1,m+1):
        l=row[j-1]+.6
        if l<best[j-1]: row[j]=l+d[j-1]; T[i,j]=2
        else: row[j]=best[j-1]+d[j-1]; T[i,j]=w[j-1]
i,j=n,m; mp=np.zeros(n+1)
while i>0 and j>0:
    mp[i]=j; t=T[i,j]; i,j=(i-1,j-1) if t==0 else (i-1,j) if t==1 else (i,j-1)
res=[]
for c,a,z in zip(ch,b,b[1:]):
    t0,t1=mp[min(n,a//HOP+1)]*HOP/SR,mp[min(n,z//HOP)]*HOP/SR
    if re.search(r'[.!?]$',c[-1]): t1=max(t0+.15,t1-.12)
    wt=np.array([len(re.sub(r'\W','',w))+2 for w in c],float); q=t0+(t1-t0)*np.r_[0,np.cumsum(wt)/wt.sum()]
    res.append([[round(q[i],3),round(q[i+1],3),w] for i,w in enumerate(c)]); print(f"{t0:6.2f} {t1:6.2f} {' '.join(c)}")
json.dump(res,open(out,'w'))
