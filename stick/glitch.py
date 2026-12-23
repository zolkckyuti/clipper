# frames nearly black or white (centre of the picture, caption cut off), and short sequences that differ hard from both sides
import subprocess, sys, numpy as np
for f in sys.argv[1:]:
    r = subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','crop=iw:ih*0.8:0:0,scale=48:22,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(r,np.uint8).reshape(-1,22*48).astype(float); n=len(a); m=a.mean(1); sd=a.std(1); out=[]
    for i in range(n):
        if m[i]<6 or m[i]>205 or sd[i]<6: out.append((i,'flat',round(m[i])))
        elif 0<i<n-3:
            for k in (1,2):
                if abs(a[i]-a[i-1]).mean()>25 and abs(a[i+k]-a[i-1]).mean()<8: out.append((i,'odd',k))
    print(f.split('_')[-1],n,out[:40])
