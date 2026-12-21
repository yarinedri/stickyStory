import sys,json,subprocess,numpy as np,soundfile as sf
src,wj,outw,outj,tempo=sys.argv[1:6]; tempo=float(tempo); SR=48000; KEEP=.2
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'<f4').copy()
h=480; e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),h))/h); q=e<.018; cuts=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*h/SR>KEEP+.04: cuts.append(((i*h/SR)+KEEP/2,(j*h/SR)-KEEP/2))
        i=j
    else: i+=1
def m(t): return (t-sum(max(0,min(t,b)-a) for a,b in cuts if t>a))/tempo
parts=[];p=0
for a,b in cuts:
    parts.append(x[int(p*SR):int(a*SR)]); p=b
parts.append(x[int(p*SR):]); f=240; y=parts[0]
for z in parts[1:]:
    r=np.linspace(0,1,f); y=np.r_[y[:-f],y[-f:]*(1-r)+z[:f]*r,z[f:]]
sf.write(outw+'.t.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',outw+'.t.wav','-af',f'atempo={tempo}',outw],check=True)
import os; os.remove(outw+'.t.wav')
W=[[[round(m(a),3),round(m(b),3),w] for a,b,w in c] for c in json.load(open(wj))]; json.dump(W,open(outj,'w')); print(len(cuts),'pauses cut',len(x)/SR,'->',m(len(x)/SR))
