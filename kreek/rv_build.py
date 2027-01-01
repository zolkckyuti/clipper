"""Revlords (car card game) clip: 2.5D scenes made from the campaign's own stills (creator zip + revlords.com art), voice E, no music.
Cars are cut out (rembg, .work/rv/cut), driven over the game's own event locations (receding road, spinning front wheel, engine shake,
headlight flicker) and cut to the voice's word times. Brief: vault/04 Projects/Revlords campaign.md. The engine sound is the rev at the start of the
campaign's own trailer. The voice is trimmed first by kreek/rv_voice_edit.py. Usage: python3 kreek/rv_build.py render|mix|sheet"""
import json,math,os,subprocess,sys
import numpy as np, cv2
cv2.setNumThreads(1)
N='rv_duke'; R=1.22; FPS=30; P=1080; W='.work/rv/'; SITE='footage/revlords/site/img/'; ZIP='footage/revlords/zip/Revlords creator pictures/'
_c={}
def img(p):
    if p not in _c: _c[p]=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255
    return _c[p]
CAR={'duke':dict(wheel=(905,537,50,112),lights=[(115,433),(620,440)],lc=(.25,.6,1.0),foot=.80),
     'onyx':dict(wheel=(930,638,52,142),lights=[(75,480),(720,505)],lc=(1.0,.8,.6),foot=.86)}
def spin(c,w,ang):
    # rotate the rim inside its ellipse, averaged over a few angles (motion blur)
    x,y,a,b=w; h,wd=c.shape[:2]; acc=0; n=7
    for k in range(n):
        t=ang+k*.07; M=np.array([[math.cos(t),-math.sin(t)*a/b],[math.sin(t)*b/a,math.cos(t)]]); M=np.hstack([M,np.array([[x],[y]])-M@np.array([[x],[y]])])
        acc=acc+cv2.warpAffine(c[y-b-4:y+b+4,x-a-4:x+a+4],shift(M,x-a-4,y-b-4),(2*a+8,2*b+8),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    yy,xx=np.mgrid[-b-4:b+4,-a-4:a+4]; m=np.clip((1-np.sqrt((xx/a)**2+(yy/b)**2))*8,0,1)[...,None].astype(np.float32)
    o=c.copy(); o[y-b-4:y+b+4,x-a-4:x+a+4]=o[y-b-4:y+b+4,x-a-4:x+a+4]*(1-m)+acc/n*m; return o
def shift(M,ox,oy): M=M.copy(); M[:,2]=M@np.array([ox,oy,1])-np.array([ox,oy]); return M
def place(src,cx,cy,s,sx=1,rot=0,size=P):
    h,w=src.shape[:2]; c,sn=math.cos(rot),math.sin(rot); A=np.array([[s*sx*c,-s*sn],[s*sx*sn,s*c]]); M=np.hstack([A,np.array([[cx],[cy]])-A@np.array([[w/2],[h/2]])])
    return cv2.warpAffine(src,M,(size,size),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def zblur(im,vx,vy,amt,n=8):
    acc=0
    for k in range(n):
        s=1+amt*k/n; acc=acc+cv2.warpAffine(im,np.float32([[s,0,vx*(1-s)],[0,s,vy*(1-s)]]),(im.shape[1],im.shape[0]),borderMode=cv2.BORDER_REFLECT)
    return acc/n
def road(bg,t,speed,vy=.5,blur=.25):
    # the car drives at the camera: the road keeps shrinking into the vanishing point (two looped layers cross-faded)
    b=img(bg)[...,:3]; h,w=b.shape[:2]; o=0
    for k in (0,.5):
        ph=(t*speed+k)%1; s=(P/h)*(2.0-.85*ph); wt=math.sin(math.pi*ph)**2
        L=cv2.warpAffine(b,np.float32([[s,0,P/2-w/2*s],[0,s,P*vy-h*vy*s]]),(P,P),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); o=o+L*wt
    return zblur(o,P/2,P*vy,blur) if blur else o
def glow(o,x,y,r,c,a):
    yy,xx=np.ogrid[:P,:P]; g=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r)).astype(np.float32); st=np.exp(-((xx-x)**2)/(2*(r*3.2)**2)-((yy-y)**2)/(2*(r*.10)**2)).astype(np.float32)
    o+=(g*.7+st*.8)[...,None]*np.float32(c)*a
def rain(o,t,a=.35,seed=3):
    rs=np.random.RandomState(seed); L=np.zeros((P,P),np.float32)
    for x,y,v,l in zip(rs.rand(130)*P*1.2,rs.rand(130)*P,rs.rand(130)*900+1900,rs.rand(130)*50+40):
        yy=(y+v*t)%(P+120)-60; cv2.line(L,(int(x-yy*.12),int(yy)),(int(x-yy*.12-l*.12),int(yy+l)),float(.4+.6*(v/2800)),1,cv2.LINE_AA)
    o+=cv2.GaussianBlur(L,(3,3),0)[...,None]*a
def embers(o,t,n=60,a=1.,seed=1):
    rs=np.random.RandomState(seed)
    for i in range(n):
        x0,y0,vx,vy,ph=rs.rand(5); k=(t*.9+ph)%1; x=540+(x0-.5)*700*(1+1.6*k)+(vx-.5)*500*k; y=800-k*(500+vy*600); L=int(4+18*k); c=(.1,.45,1.)
        cv2.line(o,(int(x),int(y)),(int(x+(x-540)*.02),int(y+L)),tuple(float(v*a*(1-k)+o[min(P-1,max(0,int(y))),min(P-1,max(0,int(x)))][j]*k) for j,v in enumerate(c)),2,cv2.LINE_AA)
def car(o,n,t,cx,cy,s,flip=1,shake=1.,rev=.5,wheel=26,dim=1.):
    C=CAR[n]; c=img(f'.work/rv/cut/{n}.png'); c=spin(c,C['wheel'],t*wheel) if wheel else c
    dx=shake*(2.2*math.sin(t*71)+1.6*math.sin(t*113)); dy=shake*(3.5*math.sin(t*23)+2.4*math.sin(t*97)); rot=shake*.0022*math.sin(t*17)
    cx+=dx; cy+=dy; L=place(c,cx,cy,s,flip,rot); a=L[...,3:]
    h,w=c.shape[:2]; fy=cy+(C['foot']-.5)*h*s     # contact line: reflection and shadow sit under it
    M=np.float32([[1,0,0],[0,-.55,fy*1.55]]); ref=cv2.warpAffine(L,M,(P,P)); ref=cv2.GaussianBlur(ref,(0,0),9); yy=np.arange(P,dtype=np.float32)[:,None,None]
    fade=np.clip(1-(yy-fy+40)/230,0,1)*.42*(yy>fy-60); o[:]=o*(1-ref[...,3:]*fade)+ref[...,:3]*ref[...,3:]*fade
    sh=np.zeros((P,P),np.float32); cv2.ellipse(sh,(int(cx),int(fy-10)),(int(w*s*.44),int(46*s/.7)),0,0,360,1.,-1); sh=cv2.GaussianBlur(sh,(0,0),22)[...,None]; o*=1-.8*sh
    o[:]=o*(1-a)+L[...,:3]*a*dim
    fl=.55+.45*rev+.12*math.sin(t*61)+.08*math.sin(t*37)
    for lx,ly in C['lights']: glow(o,cx+flip*(lx-w/2)*s,cy+(ly-h/2)*s,52*s/.7,C['lc'],.55*fl)
ez=lambda x:1-(1-min(1,max(0,x)))**3
io=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def lerp(a,b,x): return a+(b-a)*x
NE=SITE+'ev-neon-causeway.webp'; MP=SITE+'ev-midnight-patrol.webp'
def still(p,t,d,z0=1.0,z1=1.12,fx=.5,fy=.5,fx1=None,fy1=None):
    # push on one still; fx, fy = the point of the picture kept in the middle
    b=img(p)[...,:3]; h,w=b.shape[:2]; k=io(t/d); s=P/h*lerp(z0,z1,k); x=lerp(fx,fx if fx1 is None else fx1,k)*w; y=lerp(fy,fy if fy1 is None else fy1,k)*h
    x=min(w-P/2/s,max(P/2/s,x)); y=min(h-P/2/s,max(P/2/s,y)); return cv2.warpAffine(b,np.float32([[s,0,P/2-x*s],[0,s,P/2-y*s]]),(P,P),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def card(p,back,t,d,row=None,z=2.1,flip=None,fx=.5):
    # a card over its blurred art: whole card first, then a push to one stat row; flip = second it turns over from the card back
    bg=cv2.GaussianBlur(still(back,t,d,1.15,1.25),(0,0),26)*.42; c=img(p); c=c if c.shape[2]==4 else np.dstack([c,np.ones(c.shape[:2],np.float32)])
    h,w=c.shape[:2]; s0=980/h; k=io((t-.12)/.38) if row else 0; s=s0*lerp(1,z,k)*(1+.03*t/d); cx=P/2+(.5-fx)*w*s*k; cy=lerp(P/2,430,k)+(((.5-row)*h*s)*k if row else 0); sx=1
    if flip is not None:
        u=(t-flip)/.3; sx=math.cos(math.pi*min(1,max(0,u))); 
        if sx>0 : c=img(SITE+'card-back-md.webp'); c=c if c.shape[2]==4 else np.dstack([c,np.ones(c.shape[:2],np.float32)]); s=s*h/c.shape[0]
        sx=max(.02,abs(sx))
    L=place(c,cx,cy,s,sx,.012*math.sin(t*3)*(1-k)); sh=cv2.GaussianBlur(L[...,3],(0,0),30)[...,None]; bg=bg*(1-.6*sh); a=L[...,3:]; return bg*(1-a)+L[...,:3]*a
# ---- shots: (word start in the voice recording, drawing function(t, d))
def s_duke0(t,d):
    o=road(NE,t,.9); k=ez(t/d); embers(o,t); car(o,'duke',t,lerp(900,600,k),lerp(560,600,k),lerp(1.35,.95,k),rev=1,shake=1.6); return o
def s_duke1(t,d):
    o=road(NE,t+1,1.3,blur=.4); car(o,'duke',t+1,560,lerp(610,640,t/d),lerp(.74,.84,t/d),rev=1,shake=1.3); embers(o,t+1,30); return o
def s_onyx0(t,d):
    o=road(NE,t+2,1.1); car(o,'onyx',t,lerp(700,540,ez(t/d)),610,lerp(.70,.80,t/d),shake=.5); return o
def s_onyx1(t,d):
    o=road(NE,t+2,.8,blur=.3); k=ez(t/d); s=lerp(1.5,1.9,k); car(o,'onyx',t,540-(275-700)*s,500-(600-466)*s,s,shake=.4,wheel=0); glow(o,540+100*s*.9,520,70,(1,.9,.8),.5+.5*math.sin(t*9)); return o
def duel(t,d,bg,who=0):
    o=road(bg,t+3,.8,blur=.2); u=ez(t/.3); x=lerp(700,0,u); f=.5+.5*math.sin(t*6)
    car(o,'onyx',t,760+x,400,.56,shake=.5); car(o,'duke',t,370-x,690,.62,shake=1.2,rev=f); return o
s_face=lambda t,d:duel(t,d,NE)
s_short=lambda t,d:(lambda o:(rain(o,t),o)[1])(duel(t,d,MP))
s_onyx2=lambda t,d:still(ZIP+'Onyx Solitaire.jpg',t,d,1.05,1.25,.40,.5,.32,.55)
s_cardO=lambda t,d:card(SITE+'ten/onyx-solitaire-card.webp',ZIP+'Onyx Solitaire.jpg',t,d,.655,1.55)
s_cardD=lambda t,d:card(SITE+'c/016.webp',ZIP+'Junkyard Duke.jpg',t,d,.655,1.55)
def s_logo(t,d):
    g=img(ZIP+'Revlords R logo.png')[...,:3]; s=lerp(1.6,1.02,ez(t/.35))*(1+.05*t/d); o=cv2.warpAffine(g,np.float32([[s,0,540-540*s],[0,s,540-540*s]]),(P,P),borderMode=cv2.BORDER_REFLECT); embers(o,t,40); return o
EV=['quarry-clash','grand-arrival','sunday-cruise','neon-causeway','midnight-patrol']
def s_events(t,d): i=min(4,int(t/d*5)); u=t-i*d/5; return still(f'{SITE}ev-{EV[i]}.webp',u,d/5,1.12,1.0)
s_patrol=lambda t,d:card(SITE+'c/044.webp',MP,t,d,flip=.02)
s_pow=lambda t,d:card(SITE+'c/044.webp',MP,t+.3,d+.3,.568,1.55)
def s_hand(t,d):
    return card(SITE+'c/044.webp',MP,t+.6,d+.6,.632,1.7)
def s_on11(t,d): o=road(MP,t,1.0); car(o,'onyx',t,lerp(820,540,ez(t/.45)),600,lerp(.74,.84,t/d),shake=.5); rain(o,t); return o
def s_du10(t,d): o=road(MP,t+2,1.0); car(o,'duke',t,lerp(240,550,ez(t/.45)),620,lerp(.74,.84,t/d),shake=1.2,rev=.4); rain(o,t); return o
s_nit=lambda t,d:card(SITE+'c/046.webp',SITE+'c/046.webp',t,d)
def s_blast(t,d):
    o=road(MP,t,2.6,blur=.9); embers(o,t*2.2,130); k=ez(t/d); car(o,'duke',t,540,600,lerp(.66,1.05,k),rev=1.6,shake=3.2,wheel=44); return zblur(o,540,560,.10*(1-k)+.02,6)
s_plus=lambda t,d:card(SITE+'c/046.webp',SITE+'c/046.webp',t+.35,d+.35,.568,1.6)
def s_tw(t,d): o=road(MP,t,2.0,blur=.6); embers(o,t*2,90); k=ez(t/d); car(o,'duke',t,lerp(540,780,k),lerp(600,640,k),lerp(1.0,1.45,k),rev=1.4,shake=2.4,wheel=44); return o
def s_pass(t,d):
    o=road(MP,t,2.0,blur=.5); k=io(t/d); car(o,'onyx',t,lerp(560,800,k),lerp(470,400,k),lerp(.62,.36,k),shake=.5); embers(o,t*2,60); car(o,'duke',t,lerp(200,520,k),lerp(700,650,k),lerp(.55,.92,k),rev=1.3,shake=2); rain(o,t); return o
s_win=lambda t,d:still(ZIP+'Junkyard Duke.jpg',t,d,1.0,1.22,.45,.5,.36,.5)
PK=['Neon Medusa','Repo Baron','Jukebox Josie','Velmora Glide']
def s_pick(t,d): i=min(3,int(t/d*4)); return still(f'{ZIP}{PK[i]}.jpg',t-i*d/4,d/4,1.0,1.1,.45)
s_heli=lambda t,d:still(ZIP+'Helidrag.jpg',t,d,1.0,1.12,.62,.5,.42,.5)
def s_heli2(t,d): return still(ZIP+'Helidrag.jpg',t,d,1.45,1.6,.6,.2,.62,.25)
s_carn=lambda t,d:still(ZIP+'Midnight Carnation - coming later.jpg',t,d,1.0,1.15,.55,.5,.38,.55)
s_carn2=lambda t,d:still(ZIP+'Midnight Carnation - coming later.jpg',t,d,1.7,1.45,.35,.6,.3,.55)
def s_end(t,d):
    b=cv2.GaussianBlur(img(ZIP+'Revlords R logo.png')[:200,:200,:3],(0,0),20); b=cv2.resize(b,(P,P)); yy,xx=np.ogrid[:P,:P]; o=b+np.exp(-((xx-540)**2+(yy-470)**2)/(2*330**2)).astype(np.float32)[...,None]*np.float32([.02,.01,.20]); embers(o,t,50)
    L=_c.setdefault('logo',cv2.resize(img(ZIP+'Revlords full logo.png'),(1500,405),interpolation=cv2.INTER_AREA)); s=.66*lerp(1.5,1,ez(t/.3))*(1+.03*t/d); l=place(L,540,430,s); a=l[...,3:]; return o*(1-a)+l[...,:3]*a
SH=[(0,s_duke0),(1.30,s_duke1),(2.12,s_onyx0),(3.2,s_onyx1),(6.3,s_cardO),(7.2,s_cardD),(8.4,s_logo),(9.5,s_events),(11.66,s_patrol),(12.86,s_pow),(13.68,s_hand),(14.74,s_on11),(16.62,s_du10),(18.62,s_short),(20.0,s_nit),(20.6,s_blast),(21.52,s_plus),(22.38,s_tw),(23.18,s_pass),(24.5,s_win),(25.62,s_heli),(26.3,s_carn),(30.02,s_end)]
_m=json.load(open(W+'map.json'))   # the voice was tightened (two lines dropped, silences squeezed): recording second -> edited second
def q(t): return _m[min(len(_m)-1,round(t*100))]/R
T=[round(q(a)*FPS) for a,_ in SH]; T.append(round((_m[-1]/R+.28)*FPS)); _i=[x[1] for x in SH].index(s_carn); T[_i]=T[_i-1]+round((T[_i+1]-T[_i-1])*.42)
def frame(f):
    i=max(k for k in range(len(SH)) if T[k]<=f); d=(T[i+1]-T[i])/FPS; o=SH[i][1]((f-T[i])/FPS,d); return (np.clip(o,0,1)*255).astype(np.uint8)
def part(a):
    k,f0,f1=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','12','-preset','fast',f'{W}p{k}.mkv'],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(cv2.copyMakeBorder(frame(f),0,0,420,420,cv2.BORDER_REFLECT).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        from multiprocessing import Pool
        fs=[T[i]+int((T[i+1]-T[i])*q) for i in range(len(SH)) for q in (.2,.8)]
        with Pool(4) as p: im=p.map(frame,fs)
        im=[cv2.resize(x,(260,260),interpolation=cv2.INTER_AREA) for x in im]; cv2.imwrite(W+'sheet.png',np.vstack([np.hstack((im+[im[0]*0]*8)[r:r+8]) for r in range(0,len(im),8)]))
    if sys.argv[1]=='render':
        from multiprocessing import Pool
        Z=T[-1]; B=[round(Z*i/16) for i in range(17)]
        with Pool(4) as p: p.map(part,[(i,B[i],B[i+1]) for i in range(16)],chunksize=1)
        open(W+'l.txt','w').write(''.join(f"file 'p{i}.mkv'\n" for i in range(16))); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',W+'l.txt','-c','copy',W+'v.mkv'],check=True); print('frames',Z,Z/FPS)
    if sys.argv[1]=='mix':
        vo=f'kreek/clips/{N}.vo'; D=T[-1]/FPS
        src=json.load(open(W+'words2.json')); w=[[round(a/R,3),round(b/R,3),x] for a,b,x in src if x not in ('Play','Revlords!')]; fin=[x for x in src if x[2] in ('Play','Revlords!')]
        w.append([round(fin[0][0]/R,3),round(fin[1][1]/R,3),'@playrevlords']); json.dump(w,open(vo+'.words.json','w'))
        subprocess.run(['ffmpeg','-v','error','-y','-i',W+'vo2.wav','-af',f'atempo={R}','-b:a','192k',vo+'.mp3'],check=True)
        S='public/sfx/'; TR=W+'trailer.wav'
        # (file, start inside the file, length, output second, gain, fade out)
        A=[(TR,1.6,3.6,0,.34,.5),(TR,.65,2.3,q(14.74),.15,.6),(TR,.65,2.3,q(16.62),.20,.6),(TR,2.9,2.5,q(20.55),.50,.5),(TR,2.9,2.5,q(23.1),.34,.9),(TR,.65,1.6,q(30.02),.22,.8)]
        A+=[(S+'808-boom.mp3',0,1.2,q(t),g,.4) for t,g in [(0.02,.4),(3.2,.4),(8.4,.4),(11.68,.45),(15.6,.3),(17.96,.3),(20.6,.55),(22.4,.6),(24.72,.5),(30.02,.45)]]
        A+=[(S+'cinematic-suspense-riser.mp3',0,1.6,q(18.64),.28,.1),(S+'meme-jet.mp3',0,1.8,q(20.5),.35,.5),(S+'crowd-cheer.mp3',0,2.2,q(24.5),.20,.9),(S+'mg-shimmer.mp3',0,1.0,q(3.24),.35,.3),(S+'ding.mp3',0,.9,q(21.76),.3,.3)]
        inp,fc,tg=[],'',''
        for i,(f,a,l,t,g,fo) in enumerate(A):
            inp+=['-ss',f'{a}','-t',f'{l}','-i',f]; fc+=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},afade=t=in:d=0.02,afade=t=out:st={l-fo:.2f}:d={fo},adelay={int(t*1000)}:all=1[s{i}];'; tg+=f'[s{i}]'
        k=len(A); inp+=['-i',vo+'.mp3','-i',W+'v.mkv']; fc+=f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,loudnorm=I=-15:TP=-1.5,aresample=48000[vo];{tg}[vo]amix=inputs={k+1}:duration=longest:normalize=0,alimiter=limit=0.9:level=disabled,apad,atrim=duration={D:.3f}[a]'
        subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'{k+1}:v','-map','[a]','-c:v','copy','-c:a','pcm_s16le','-t',f'{D:.3f}',f'footage/revlords/{N}_mix.mkv'],check=True)
        cuts=[round(t/FPS,3) for t in T[1:-1]]; c=lambda s:round(T[[x[1] for x in SH].index(s)]/FPS,3)
        call=[[round(c(s_on11)+.3,2),round(c(s_du10)-.05,2),'*5+5+1 = 11*','cyan_italic',560],[round(c(s_du10)+.3,2),round(c(s_short)-.05,2),'*7+3 = 10*','yellow_shine',560],[round(c(s_tw)+.02,2),round(c(s_win)-.1,2),'*12 BEATS 11*','aura_crimson_bevel',560],[round(c(s_carn)+.02,2),round(c(s_end)-.05,2),'*COMING LATER*','white_yellow_accent',560]]
        fl=[[c(s),x] for s,x in [(s_onyx0,'#ffffff'),(s_logo,'#ff2a2a'),(s_patrol,'#ff2a2a'),(s_blast,'#ffffff'),(s_tw,'#ffd400'),(s_win,'#ffffff'),(s_end,'#ff2a2a')]]
        bar=dict(text='dz',dz_y=1330,cut_sfx=.05,cam=[[0 if i==0 else ([0]+cuts)[i],960,540,1.0,'cut'] for i in range(len(SH))],punch=[[round(q(t),2),z] for t,z in [(3.3,1.06),(8.72,1.06),(15.62,1.08),(17.98,1.08),(19.12,1.06),(20.66,1.08),(22.42,1.10),(24.74,1.08),(30.64,1.05)]],cuts=cuts,flash=fl,glitch=[c(s_blast)],callouts=call,
            hook=['Can a JUNKYARD car beat','a car made of DIAMONDS?'],emoji='1f48e',foot='Follow @playrevlords | revlords.com',hook_stake='which car wins',build_up=False,cap_off=[[round(q(x)-.05,2),round(q(y),2)] for x,y in []],
            dz_words={'JUNKYARD':'yellow_shine','RUSTY':'yellow_shine','DUKE':'yellow_shine','DIAMONDS':'cyan_italic','NITROUS':'aura_crimson_bevel','TROPHY':'yellow_shine','REVLORDS':'aura_crimson_bevel','@PLAYREVLORDS':'aura_crimson_bevel','HELICOPTER':'money_lime'})
        tags='#revlords #cardgame #carculture #tcg #cars'
        post=dict(ig=f'#ad Can a junkyard car beat a car made of diamonds? 💎 Who would you pick?\n\nFollow @playrevlords\nReserve free at revlords.com\n\n{tags}',
            tt=f'#ad the junkyard car really did that 😭💎 who are you picking? Follow @playrevlords | revlords.com {tags}',
            yt_title='Can a JUNKYARD Car Beat a Car Made of DIAMONDS? 💎 Revlords',
            yt_desc=f'#ad Junkyard Duke vs Onyx Solitaire at Midnight Patrol, in the Revlords card game.\n\nFollow @playrevlords\nReserve free at revlords.com\n\n{tags} #shorts')
        json.dump(dict(name=N,src=f'footage/revlords/{N}_mix.mkv',pieces=[['clip',0,round(D,3)]],fix={},merge=[],sharpen=True,ae_cc=['QUALITY_CC',.4],cc_fallback='poori_cc1',fps=30,words=[vo+'.words.json'],bar=bar,post=post),open(f'kreek/clips/{N}.ae.json','w'),indent=1,ensure_ascii=False); print(D,cuts)
