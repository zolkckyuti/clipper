"""Revlords set 2 (user 2027-01-01: "2 more, make them unique"): rv_nana (a grandma driver wins by one point) and rv_medusa (the site's own
urban legend, told as a horror story). Scene functions come from rv_build.py. No music (brief: only music cleared in the app).
Usage: python3 kreek/rv2_build.py voice|sheet|render|mix <name>"""
import json,math,subprocess,sys
import numpy as np, cv2
sys.path.insert(0,'kreek')
import rv_build as B
from rv_build import P,FPS,W,SITE,ZIP,MP,NE,img,still,card,road,car,embers,rain,glow,zblur,ez,io,lerp,cv2
QC=SITE+'ev-quarry-clash.webp'; NA=SITE+'drivers/nitro-nana.webp'; J=ZIP+'Jukebox Josie.jpg'; M=ZIP+'Neon Medusa.jpg'; VG=ZIP+'Velmora Glide.jpg'
B.CAR['josie']=dict(wheel=(893,620,108,172),lights=[(219,410),(674,348)],lc=(1.,.9,.35),foot=.93)
B.CAR['medusa']=dict(wheel=(954,669,46,122),lights=[(149,525),(700,558)],lc=(1.,.9,.45),foot=.88)
C=SITE+'c/'; T10=SITE+'ten/'
# ---------- Nana
def nana(t,d,z0,z1,fx,fy,purple=0.,sh=0.):
    o=still(NA,t,d,z0,z1,fx,fy); 
    if purple: glow(o,540,880,330,(1.,.25,.65),purple*(.35+.12*math.sin(t*19)))
    if sh: o=cv2.warpAffine(o,np.float32([[1,0,sh*math.sin(t*83)],[0,1,sh*math.sin(t*67)]]),(P,P),borderMode=cv2.BORDER_REFLECT)
    return o
def n_drive(t,d): o=road(QC,t,1.1,blur=.3); car(o,'josie',t,lerp(700,560,ez(t/.5)),600,lerp(.72,.82,t/d),shake=1.,wheel=16); return o
def n_lose(t,d): o=road(QC,t+1,1.4,blur=.4); k=io(t/d); car(o,'josie',t,lerp(560,760,k),lerp(480,420,k),lerp(.55,.36,k),shake=1,wheel=16); car(o,'medusa',t,lerp(200,480,k),lerp(700,660,k),lerp(.55,.80,k),shake=.6); return o
def n_duel(t,d): o=road(QC,t+2,.9,blur=.25); u=1-ez(t/.3); car(o,'medusa',t,760+700*u,400,.56,shake=.5); car(o,'josie',t,350-700*u,700,.60,shake=1.,wheel=16); return o
def n_tie(t,d): o=road(QC,t+2,1.6,blur=.5); w=40*math.sin(t*5); car(o,'medusa',t,790+w,470,.58,shake=.9); car(o,'josie',t,320-w,640,.62,shake=1.5,wheel=22); return o
def pemb(o,t,n): q=np.zeros_like(o); embers(q,t,n); o+=q[...,[2,1,2]]*np.float32([1.,.35,.75])
def n_blast(t,d): o=road(QC,t,2.6,blur=.9); pemb(o,t*2.2,130); k=ez(t/d); glow(o,540,760,300,(1.,.25,.65),.5*(1-k)); car(o,'josie',t,540,600,lerp(.62,.98,k),rev=1.5,shake=3.,wheel=34); return zblur(o,540,560,.10*(1-k)+.02,6)
def n_close(t,d): o=road(QC,t,2.0,blur=.6); pemb(o,t*2,90); k=ez(t/d); car(o,'josie',t,lerp(560,720,k),lerp(600,640,k),lerp(.95,1.3,k),rev=1.3,shake=2.2,wheel=34); return o
def n_pass(t,d): o=road(QC,t,2.0,blur=.5); k=io(t/d); car(o,'medusa',t,lerp(560,800,k),lerp(470,400,k),lerp(.62,.36,k),shake=.5); car(o,'josie',t,lerp(200,500,k),lerp(700,650,k),lerp(.55,.88,k),rev=1.2,shake=2,wheel=28); pemb(o,t*2,50); return o
NANA=[(0,lambda t,d:nana(t,d,1.0,1.18,.48,.42,.5)),(1.0,lambda t,d:nana(t,d,1.75,2.0,.47,.27,0,2.)),(1.74,lambda t,d:card(C+'036.webp',NA,t,d,.50,1.45)),
 (3.74,lambda t,d:nana(t,d,2.0,2.2,.22,.62)),(4.54,lambda t,d:nana(t,d,1.5,1.7,.46,.3)),(5.34,lambda t,d:nana(t,d,1.9,2.2,.62,.62,1.,4.)),
 (7.02,n_drive),(8.44,n_lose),(9.42,n_duel),(11.02,lambda t,d:nana(t,d,1.35,1.6,.6,.5,.8,2.)),(11.82,lambda t,d:card(C+'047.webp',C+'047.webp',t,d)),(12.74,lambda t,d:card(C+'047.webp',C+'047.webp',t+.3,d+.3,.568,1.6)),
 (13.74,n_tie),(15.68,lambda t,d:nana(t,d,1.7,2.5,.47,.27,.9,3.)),(16.6,lambda t,d:card(C+'036.webp',NA,t,d,.74,1.5)),(18.54,n_blast),(19.66,n_close),(20.7,n_pass),(21.82,lambda t,d:still(J,t,d,1.0,1.15,.45,.5)),
 (22.54,lambda t,d:nana(t,d,1.05,1.3,.48,.4,.6)),(23.74,B.s_end)]
# ---------- Medusa
TE=np.float32([1.15,1.0,.72])   # cold tint
def noise(o,t,a): r=np.random.RandomState(int(t*997)); n=cv2.resize(r.rand(270,270).astype(np.float32),(P,P),interpolation=cv2.INTER_NEAREST); o+=(n[...,None]-.5)*a; return o
def vig(o,a=.75): yy,xx=np.ogrid[:P,:P]; return o*(1-a*np.clip((((xx-540)**2+(yy-540)**2)/(620.**2)),0,1))[...,None].astype(np.float32)
def m_dark(t,d):   # the lights come on in the dark
    f=min(1,.55+t/.9); on=(.35 if int(t*22)%3==1 and t<.45 else 1)*f; o=still(M,t,d,1.0,1.12,.42,.5)*TE; L=o.max(2,keepdims=True); o=o*(.22+.33*f)+o*np.clip((L-.45)*2.2,0,1)*on; return vig(o)
def m_jelly(z0,z1,fx,fy,spin=0.):
    def f(t,d):
        o=still(M,t,d,z0,z1,fx,fy); a=.02*math.sin(t*2.2)+spin*t/d; c=cv2.getRotationMatrix2D((540,540),math.degrees(a),1.06); o=cv2.warpAffine(o,c,(P,P),borderMode=cv2.BORDER_REFLECT)
        yy,xx=np.mgrid[:P,:P].astype(np.float32); o=cv2.remap(o,xx+7*np.sin(yy/70+t*4),yy+6*np.sin(xx/80+t*3.3),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        L=o.max(2,keepdims=True); return vig(o*(1.0+.28*math.sin(t*6)*np.clip((L-.4)*2,0,1))*TE,.6)
    return f
def m_bridge(z0,z1,fx,fy): return lambda t,d: vig(noise(still(NE,t,d,z0,z1,fx,fy)*TE*.72,t,.05),.8)
def m_water(t,d):   # the glow under the water: the jellyfish upside down through ripples
    k=io(t/d); s=np.flipud(still(M,t,d,1.25,1.5,.42,.36)).copy(); s=cv2.GaussianBlur(s,(0,0),lerp(20,7,k)); yy,xx=np.mgrid[:P,:P].astype(np.float32)
    w=14+yy/40; s=cv2.remap(s,xx+w*np.sin(yy/18+t*5)+w*.6*np.sin(yy/41-t*3),yy+9*np.sin(xx/60+t*4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); return vig(s*np.float32([1.25,1.05,.45])*lerp(.6,1.3,k))
def m_radio(t,d):   # the jukebox car's "now spinning / live" sign loses its signal
    o=still(J,t,d,2.3,2.6,.53,.18); q=t/d; on=1 if q<.3 else (0.12 if int(t*17)%2 else .9) if q<.62 else .05
    o=o*on; n=.5*(q>.2)*(q<.66); o=noise(o,t,n) if n else o
    if n:
        for k in range(6): y=int((math.sin(t*50+k*9)*.5+.5)*1000); o[y:y+40]=np.roll(o[y:y+40],int(90*math.sin(t*90+k)),1)
    return vig(o)
def m_roll(t,d):
    o=road(NE,t,.35,blur=.1)*TE*.45; k=t/d; car(o,'medusa',t,540,lerp(520,590,k),lerp(.34,.66,k),shake=.12,wheel=6,dim=lerp(.12,.5,k),rev=.9); return vig(noise(o,t,.05),.7)
def m_reveal(t,d):
    o=road(NE,t+1,.35,blur=.1)*TE*.4; car(o,'medusa',t,540,600,lerp(.78,.92,t/d),shake=.1,wheel=6,dim=lerp(.35,1.05,ez(t/.5)),rev=.9); return vig(o,.5)
def grey(o,k): g=o.mean(2,keepdims=True); return o*(1-k)+g*np.float32([1.02,1.,.98])*k*.8
m_away=lambda t,d: still(VG,t,d,1.15,1.0,.45,.5)
m_stone=lambda t,d: vig(grey(still(VG,t,d,1.2,1.45,.35,.5),io(t/.7)),.7*io(t/.7))
def m_forget(t,d): o=card(C+'026.webp',VG,t+.3,d+.3,.62,1.55); k=io((t-.25)/.7); return grey(cv2.GaussianBlur(o,(0,0),.1+16*k),k)
def m_off(t,d): o=card(T10+'onyx-solitaire-card.webp',ZIP+'Onyx Solitaire.jpg',t+.35,d+.35,.74,1.5); k=io((t-.55)/.25); f=.4 if .5<t<.8 and int(t*25)%2 else 1; return grey(o,k)*(1-.55*k)*f
MED=[(0,m_dark),(1.02,m_jelly(1.5,1.9,.42,.36)),(2.78,m_bridge(1.0,1.15,.5,.5)),(4.1,m_bridge(1.7,1.9,.2,.62)),(5.42,m_water),(6.94,m_radio),(8.86,m_roll),(10.72,m_reveal),(12.26,m_away),(14.46,m_jelly(1.6,2.6,.42,.33,.25)),(15.82,m_stone),(16.94,m_forget),
 (18.42,lambda t,d:still(M,t,d,1.0,1.15,.42,.5)*TE),(19.66,lambda t,d:card(T10+'neon-medusa-card.webp',M,t,d)),(20.68,lambda t,d:card(T10+'neon-medusa-card.webp',M,t+.3,d+.3,.74,1.5)),(22.06,m_off),(24.14,m_jelly(1.3,2.4,.42,.36)),(25.98,B.s_end)]
S='public/sfx/'; TR=W+'trailer.wav'; boom=lambda t,g=.45:(S+'808-boom.mp3',0,1.2,t,g,.4)
CL={
'rv_nana':dict(gen='4s6OYFYrUf72TytA7Jrk',R=1.16,sh=NANA,end=25.3,
  hook=['Why should you be SCARED','of this GRANDMA?'],emoji='1f475',stake='how the grandma wins',
  snd=[boom(1.04),boom(5.4,.35),(TR,1.6,2.6,7.02,.26,.6),(TR,2.6,2.,9.42,.2,.6),boom(9.44,.35),(S+'meme-jet.mp3',0,1.4,12.0,.3,.5),(TR,1.2,2.4,13.74,.22,.5),(S+'cinematic-suspense-riser.mp3',0,1.6,16.9,.25,.1),boom(15.7,.4),boom(18.56,.6),(S+'meme-jet.mp3',0,1.8,18.5,.35,.5),(TR,2.9,2.5,18.5,.45,.5),boom(19.68,.55),(TR,2.9,2.2,20.7,.32,.8),(S+'crowd-cheer.mp3',0,2.,21.6,.2,.9),(S+'ding.mp3',0,.9,12.98,.3,.3),boom(23.74,.4)],
  call=[(9.5,11.0,'*12 VS 16*','cyan_italic'),(13.8,15.6,'*16 VS 16*','yellow_shine'),(19.7,21.75,'*17 BEATS 16*','aura_crimson_bevel')],
  emo=[(3.96,4.5,'1f9f6'),(4.8,5.32,'1f36a')],flash=[(1.0,'#ffffff'),(5.34,'#ff2a2a'),(7.02,'#ffffff'),(15.68,'#ff2a2a'),(18.54,'#ffffff'),(19.66,'#ffd400'),(23.74,'#ff2a2a')],
  punch=[(1.06,1.06),(5.5,1.06),(9.46,1.06),(12.98,1.08),(15.74,1.06),(18.9,1.08),(19.72,1.1),(21.86,1.07),(24.34,1.05)],glitch=18.54,
  dz={'GRANDMA':'yellow_shine','NANA':'yellow_shine','NITRO':'yellow_shine','FIVE':'aura_crimson_bevel','SEVENTEEN':'aura_crimson_bevel','PINK':'split_green_red','LOSING':'cyan_italic'},
  post=('#ad Would you race this grandma? 👵💨','#ad nobody is beating this grandma 😭👵','Never Race This GRANDMA 👵 Revlords','Nitro Nana makes every nitrous card stronger in the Revlords card game.')),
'rv_medusa':dict(gen='SxXYeXErsyOzKOBvEIFx',R=1.2,sh=MED,end=27.7,
  hook=['Why can’t you LOOK at','this car for too long?'],emoji='1f440',stake='what happens when you stare',
  snd=[('drone',0,10.6,0,.5,.3),('drone',0,15.,12.28,.4,1.),(S+'heartbeat-loud.mp3',0,2.6,0,.35,.4),boom(1.04,.5),(S+'mg-shimmer.mp3',0,1.,5.9,.3,.3),('static',0,1.2,7.3,.16,.05),(S+'cinematic-suspense-riser.mp3',0,1.6,9.2,.3,.05),boom(12.28,.3),(S+'heartbeat-loud.mp3',0,2.,14.5,.4,.4),boom(15.84,.55),(S+'mg-shimmer.mp3',0,1.,18.5,.3,.3),boom(19.68,.45),('static',0,.35,22.6,.14,.05),boom(22.7,.5),(S+'cinematic-suspense-riser.mp3',0,1.6,24.3,.25,.1),boom(25.98,.45)],
  call=[(19.28,20.6,'*NEON MEDUSA*','cyan_italic')],emo=[],flash=[(1.02,'#ffffff'),(12.26,'#ffffff'),(15.82,'#ffffff'),(18.42,'#ffffff'),(22.06,'#ff2a2a'),(25.98,'#ff2a2a')],
  punch=[(1.1,1.06),(4.6,1.05),(11.26,1.07),(15.9,1.08),(18.8,1.06),(22.7,1.08),(25.26,1.1),(26.7,1.05)],glitch=6.94,
  dz={'GLOWS':'cyan_italic','QUIET':'cyan_italic','STARED':'aura_crimson_bevel','FORGOT':'aura_crimson_bevel','MEDUSA':'cyan_italic','NEON':'cyan_italic','LOOK':'aura_crimson_bevel','OFF':'aura_crimson_bevel'},
  post=('#ad Don’t look at this car for too long 👀 Would you look?','#ad do NOT stare at this car 😳 would u look?','Don’t LOOK at This Car for Too Long 👀 Revlords','The story of Neon Medusa, from the Revlords card game.'))}
def voice(n):
    c=CL[n]; import urllib.request
    TX='/root/.claude/projects/-home-user-clipper/56d05acb-2dcf-5f81-9d60-ef1952e3551e.jsonl'; m=None
    def walk(o):
        if isinstance(o,dict):
            if 'words' in o and 'master_url' in o: yield o
            for v in o.values(): yield from walk(v)
        elif isinstance(o,list):
            for v in o: yield from walk(v)
        elif isinstance(o,str) and 'master_url' in o and '"words"' in o:
            try: yield from walk(json.loads(o))
            except Exception: pass
    for l in open(TX):
        if c['gen'] in l and 'master_url' in l:
            for x in walk(json.loads(l)):
                if x.get('generation_id')==c['gen']: m=x
    open(f'{W}{n}.mp3','wb').write(urllib.request.urlopen(m['master_url'],timeout=60).read())
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{W}{n}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); hop=480
    e=np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0,len(a)-hop,hop)]); q=e<.005*max(1,e.max()/.3); keep=np.ones(len(e),bool); i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>11: keep[i+4:j-7]=False
        i=max(j,i+1)
    cs=np.concatenate([[0],np.cumsum(keep)])/100; out=[]; ks=np.flatnonzero(np.diff(np.concatenate([[0],keep.astype(int),[0]])))
    for s,t in zip(ks[::2],ks[1::2]):
        x=a[s*hop:t*hop].copy(); f=min(144,len(x)//2); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); out.append(x)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-',f'{W}{n}.wav'],input=np.concatenate(out).tobytes(),check=True)
    f=lambda t:float(cs[min(len(cs)-1,max(0,round(t*100)))]); json.dump(cs.tolist(),open(f'{W}{n}.map.json','w'))
    json.dump([[f(w['start']),f(w['end']),w['text']] for w in m['words'] if w['text'][0]!='['],open(f'{W}{n}.words.json','w')); print(n,'edited',cs[-1],'out',cs[-1]/c['R']+.28)
def setup(n):
    c=CL[n]; m=json.load(open(f'{W}{n}.map.json')); q=lambda t:m[min(len(m)-1,round(t*100))]/c['R']; T=[round(q(a)*FPS) for a,_ in c['sh']]; T.append(round((m[-1]/c['R']+.28)*FPS)); B.SH=c['sh']; B.T=T; return c,q,T
def mix(n):
    c,q,T=setup(n); D=T[-1]/FPS; R=c['R']; vo=f'kreek/clips/{n}.vo'; src=json.load(open(f'{W}{n}.words.json')); w=[[round(a/R,3),round(b/R,3),x] for a,b,x in src[:-2]]+[[round(src[-2][0]/R,3),round(src[-1][1]/R,3),'@playrevlords']]; json.dump(w,open(vo+'.words.json','w'))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}{n}.wav','-af',f'atempo={R}','-b:a','192k',vo+'.mp3'],check=True)
    inp,fc,tg=[],'',''
    for i,(f,a,l,t,g,fo) in enumerate(c['snd']):
        o=q(t); l=min(l,D-o) if f!='drone' else max(1,(q(10.72)-o) if t==0 else D-o)
        gen={'drone':f"aevalsrc='.5*sin(2*PI*46*t)*(.7+.3*sin(2*PI*.23*t))+.3*sin(2*PI*69.3*t)*(.6+.4*sin(2*PI*.17*t))+.16*(random(0)-.5)*(.5+.5*sin(2*PI*.11*t))':s=48000:d={l:.2f},lowpass=f=420",'static':f'anoisesrc=r=48000:d={l:.2f}:c=white:a=.6,highpass=f=900'}.get(f)
        inp+=['-f','lavfi','-i',gen] if gen else ['-ss',f'{a}','-t',f'{l:.2f}','-i',f]; fc+=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},afade=t=in:d=0.02,afade=t=out:st={max(0,l-fo):.2f}:d={fo},adelay={int(o*1000)}:all=1[s{i}];'; tg+=f'[s{i}]'
    k=len(c['snd']); inp+=['-i',vo+'.mp3','-i',f'{W}{n}_v.mkv']; fc+=f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,loudnorm=I=-15:TP=-1.5,aresample=48000[vo];{tg}[vo]amix=inputs={k+1}:duration=longest:normalize=0,alimiter=limit=0.9:level=disabled,apad,atrim=duration={D:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map',f'{k+1}:v','-map','[a]','-c:v','copy','-c:a','pcm_s16le','-t',f'{D:.3f}',f'footage/revlords/{n}_mix.mkv'],check=True)
    cuts=[round(t/FPS,3) for t in T[1:-1]]; at=lambda s:round(T[min(range(len(c['sh'])),key=lambda i:abs(c['sh'][i][0]-s))]/FPS,3); tags='#revlords #cardgame #carculture #tcg #cars'; p=c['post']
    bar=dict(text='dz',dz_y=1330,cut_sfx=.05,build_up=False,cam=[[x,960,540,1.0,'cut'] for x in [0]+cuts],punch=[[round(q(t),2),z] for t,z in c['punch']],cuts=cuts,flash=[[at(t),x] for t,x in c['flash']],glitch=[at(c['glitch'])],
      callouts=[[round(q(a),2),round(q(b),2),x,y,560] for a,b,x,y in c['call']],pops=[[round(q(a),2),round(q(b),2),f'emoji-ios/{e}.png',800,620,230] for a,b,e in c['emo']],hook=c['hook'],emoji=c['emoji'],foot='Follow @playrevlords | revlords.com',hook_stake=c['stake'],dz_words=dict(c['dz'],REVLORDS='aura_crimson_bevel'))
    post=dict(ig=f'{p[0]}\n\nFollow @playrevlords\nReserve free at revlords.com\n\n{tags}',tt=f'{p[1]} Follow @playrevlords | revlords.com {tags}',yt_title=p[2],yt_desc=f'#ad {p[3]}\n\nFollow @playrevlords\nReserve free at revlords.com\n\n{tags} #shorts')
    json.dump(dict(name=n,src=f'footage/revlords/{n}_mix.mkv',pieces=[['clip',0,round(D,3)]],fix={},merge=[],sharpen=True,ae_cc=['QUALITY_CC',.4],cc_fallback='poori_cc1',fps=30,words=[vo+'.words.json'],bar=bar,post=post),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False); print(n,D)
if __name__=='__main__':
    from multiprocessing import Pool
    a,n=sys.argv[1:3]
    if a=='voice': voice(n)
    if a=='mix': mix(n)
    if a=='sheet':
        c,q,T=setup(n); fs=[T[i]+int((T[i+1]-T[i])*x) for i in range(len(c['sh'])) for x in (.25,.85)]; print(T[-1]/FPS,[round((y-x)/FPS,2) for x,y in zip(T,T[1:])])
        with Pool(4) as p: im=p.map(B.frame,fs)
        im=[cv2.resize(x,(240,240),interpolation=cv2.INTER_AREA) for x in im]; cv2.imwrite(f'{W}s_{n}.png',np.vstack([np.hstack((im+[im[0]*0]*8)[r:r+8]) for r in range(0,len(im),8)]))
    if a=='render':
        c,q,T=setup(n); Z=T[-1]; b=[round(Z*i/16) for i in range(17)]; w0=B.W; B.W=f'{w0}{n}_'
        with Pool(4) as p: p.map(B.part,[(i,b[i],b[i+1]) for i in range(16)],chunksize=1)
        open(f'{w0}{n}_l.txt','w').write(''.join(f"file '{n}_p{i}.mkv'\n" for i in range(16))); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',f'{w0}{n}_l.txt','-c','copy',f'{w0}{n}_v.mkv'],check=True); print('frames',Z)
