# edit the voice: drop two lines, squeeze silences; writes vo2.mp3, words2.json and the time map (original second -> edited second)
import json,subprocess,re,numpy as np
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','.work/rv/vo.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
drop=[(4.14,6.20),(26.76,29.86)]; sr=48000; hop=480
e=np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0,len(a)-hop,hop)]); q=e<.005*max(1,e.max()/.3); keep=np.ones(len(e),bool)
for x,y in drop: keep[int(x*100):int(y*100)]=False
i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]: j+=1
    if j-i>11: keep[i+4:j-7]=False
    i=max(j,i+1)
keep[:int(.05*100)]&=~q[:5]
cs=np.concatenate([[0],np.cumsum(keep)])/100; m=np.repeat(keep,hop); o=a[:len(m)].copy()
out=[];st=0;ks=np.flatnonzero(np.diff(np.concatenate([[0],keep.astype(int),[0]])))
for s,t in zip(ks[::2],ks[1::2]):
    c=o[s*hop:t*hop].copy(); f=min(144,len(c)//2); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f); out.append(c)
o=np.concatenate(out); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','.work/rv/vo2.wav'],input=o.tobytes(),check=True)
f=lambda t:float(cs[min(len(cs)-1,max(0,round(t*100)))])
W=[[round(f(x),3),round(f(y),3),w] for x,y,w in json.load(open('.work/rv/words.json')) if not any(p<=x<r for p,r in drop)]
json.dump(W,open('.work/rv/words2.json','w')); json.dump(cs.tolist(),open('.work/rv/map.json','w')); print(len(o)/sr,' '.join(f'{w[2]}@{w[0]}' for w in W))
# 0.5 s of air before "Follow" for the two pick cars
g=next(w[0] for w in W if w[2]=='Follow')-.09; k=int(g*sr); o=np.concatenate([o[:k],np.zeros(sr//2,np.float32),o[k:]])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','.work/rv/vo2.wav'],input=o.tobytes(),check=True)
W=[[x+(.5 if x>g else 0),y+(.5 if x>g else 0),w] for x,y,w in W]; cs=np.where(cs>g,cs+.5,cs)
json.dump(W,open('.work/rv/words2.json','w')); json.dump(cs.tolist(),open('.work/rv/map.json','w')); print(W[-4:],len(o)/sr)
