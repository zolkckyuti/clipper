"""Modo Rips (ClipFarm) clips from the one approved video. Usage: python3 kreek/modo_build.py [name ...], then prep_ae.py, bar_build.py, rend.sh.
A shot = (start, end, crop x, crop y, crop size) on the 3840x2160 source; the app panel fills x 0-1130, the theatre camera the rest.
Brief: every clip shows a rip and a reaction, never says Pokemon, never promises wins. Skip the shots with the logo bucket (45-47.8, 65-67 s) and
the swearing (62.4-63.2, 140-141 s). Only caption words that two transcriptions agree on: the room is very loud."""
import json,subprocess,sys
V='footage/modo/modo.mp4'; F='footage/modo/'
CL={'mr_theater':dict(music='acido-iii',gain=.05,hook=['This whole theater went CRAZY','over ONE card… what was it??'],emoji='1f633',stake='a whole theater goes crazy over one card',
 shots=[(61.0,61.95,1250,0,2160),(47.85,48.95,200,0,2160),(48.95,50.0,1500,0,2160),(50.07,51.32,0,0,1130),(51.9,53.0,1250,0,2160),(53.0,53.7,215,780,700),(53.7,54.45,1250,0,2160),
  (54.45,55.9,215,780,700),(55.9,57.2,1200,0,2160),(57.2,57.9,165,790,800),(57.9,58.58,1250,0,2160),(58.62,59.9,65,540,1000),(59.9,60.95,1250,0,2160),(88.08,88.95,500,0,2160),(63.28,64.42,840,0,2160)],
 words=[(50.16,50.3,"Let's"),(50.3,50.48,'go!'),(50.84,51.04,"Let's"),(51.04,51.28,'see!'),(51.95,52.05,'Here'),(52.05,52.14,'we'),(52.14,52.44,'go!'),(52.74,52.82,'Here'),(52.82,52.92,'we'),(52.92,53.2,'go!'),
  (53.94,54.12,'Come'),(54.12,54.36,'on!'),(54.6,54.7,'Come'),(54.7,54.92,'on!'),(55.2,55.36,'Come'),(55.36,55.66,'on!')],
 say=[(48.0,48.95,"*HERE COMES THE RIP*",'yellow_shine'),(55.95,57.15,'*IT IS SLOWING DOWN…*','cyan_italic'),(59.95,60.9,'*NO WAY*','money_lime')],
 sfx=[(54.5,'sfx/cinematic-suspense-riser.mp3',.25),(57.2,'sfx/808-boom.mp3',.35),(58.62,'sfx/bass-boosted-vine-boom.mp3',.25)],emo=[(60.0,'1f631')],flash=[57.2,58.62],
 end='*THE WHOLE ROOM LOST IT*',endw='IT'),
# The wheel stops between a $230 and a $2,337 card, then rolls back. 32.4-34.2 s sounds like swearing, so it is muffled ('muf').
'mr_between':dict(music='sigilo',gain=.06,hook=['It stopped BETWEEN 2 cards…','$230 or $2,337??'],emoji='1f633',stake='$230 or $2,337',
 shots=[(33.4,33.85,285,900,560,dict(sp=.5,a=19.4)),(39.45,40.3,1250,0,2160),(26.85,27.6,285,410,560),(28.0,28.8,1300,660,1500),(28.8,29.65,100,540,930),(29.65,30.9,1450,660,1500),(30.9,32.3,100,540,930),
  (32.3,33.2,1400,660,1500,dict(muf=1)),(33.2,33.9,285,900,560,dict(muf=1,sp=.5)),(33.9,34.55,285,900,560,dict(muf=1)),(34.55,35.3,1250,560,1600),(35.4,36.6,105,420,920),(36.9,37.45,1150,0,2160),(37.75,38.3,1200,0,2160,dict(a=37.45)),(37.9,38.7,255,760,620,dict(a=38.0)),(40.35,41.3,1250,0,2160),(41.3,42.45,950,300,1700)],
 words=[(28.8,29.12,'Here'),(29.12,29.28,'we'),(29.28,29.6,'go!')],
 say=[((2,.05),(2,.75),'*THE RIP*','yellow_shine'),((6,.2),(6,1.4),'*IT IS CRAWLING…*','cyan_italic'),((8,.1),(8,1.35),'*WHICH ONE IS IT??*','cyan_italic'),((10,.02),(10,.73),'*IT ROLLED BACK!!*','money_lime')],cy=1330,
 sfx=[((7,0),'sfx/cinematic-suspense-riser.mp3',.3),((9,.12),'sfx/808-boom.mp3',.4),((11,0),'sfx/bass-boosted-vine-boom.mp3',.25)],emo=[((12,.1),'1f631')],flash=[(9,.12),(11,0)],
 end='*$2,337 BY AN INCH*',endw='$2,337')}
POST={'mr_between':('the wheel stopped RIGHT between a $230 card and a $2,337 card… then it rolled BACK 😳 ripping cards on Modo Rips @modorips\n\n#modorips #cards #cardpulls #packopening',
 'opened cards on Modo Rips and it stopped BETWEEN two cards… $230 or $2,337?? 😳 #modorips #cards #cardpulls #packopening','It Stopped BETWEEN a $230 Card and a $2,337 Card… 😳 Modo Rips #shorts',
 'Ripping cards on Modo Rips in a packed movie theater: the wheel stops right between two cards, then rolls back. One pull shown, results vary.\n\n#modorips #cards #cardpulls #packopening #shorts'),
'mr_theater':('opened cards on Modo Rips and the whole theater went CRAZY… wait for the pull 😳 @modorips\n\n#modorips #cards #cardpulls #packopening',
 'ripping cards on Modo Rips… wait for the pull 😳 #modorips #cards #cardpulls #packopening','This Whole Theater Went CRAZY Over ONE Card 😳 Modo Rips #shorts',
 'Ripping cards on Modo Rips in a packed movie theater: one pack, one pull, and the whole room jumps up.\n\n#modorips #cards #cardpulls #packopening #shorts')}
def build(n):
    c=CL[n]; T=0; st=[]; vf=[]; af=[]; inp=[]
    for i,(a,b,x,y,s,*o) in enumerate(c['shots']):
        o=o[0] if o else {}; sp=o.get('sp',1); d=round(round((b-a)/sp*30)/30,4); st.append((round(T,3),a,b)); T=round(T+d,4)
        inp+=['-ss',str(a),'-t',str(round(d+.2,3)),'-i',V,'-ss',str(o.get('a',a)),'-t',str(round(d+.2,3)),'-i',V]
        vf.append(f"[{2*i}:v]crop={s}:{s}:{x}:{y},scale=1080:1080:flags=lanczos,setsar=1,setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={round(d*30)},setpts=PTS-STARTPTS[v{i}]")
        j=i and abs(c['shots'][i-1][1]-a)<.06; k=i<len(c['shots'])-1 and abs(c['shots'][i+1][0]-b)<.06   # only fade where the sound jumps
        af.append(f"[{2*i+1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d}"+(',lowpass=f=260,lowpass=f=260,volume=.8' if o.get('muf') else '')+('' if j else ',afade=t=in:d=0.03')+('' if k else f',afade=t=out:st={d-.05:.3f}:d=0.05')+f"[a{i}]")
    N=len(st); out=f'{F}{n}_mix.mkv'
    fc=';'.join(vf+af)+';'+''.join(f'[v{i}]' for i in range(N))+f'concat=n={N}:v=1:a=0[v];'+''.join(f'[a{i}]' for i in range(N))+f'concat=n={N}:v=0:a=1,loudnorm=I=-15:TP=-2,aresample=48000[a]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-t',str(T),out],check=True)
    def m(t):   # source time, or (shot number, offset)
        return round(st[t[0]][0]+t[1],3) if isinstance(t,tuple) else next(round(o+t-a,3) for o,a,b in st if a-.02<=t<=b+.02)
    words=[[m(a),m(b),w] for a,b,w in c['words']]; json.dump(words,open(f'{F}{n}_mix.words.json','w'))
    cuts=[o for o,_,_ in st[1:]]; pu=[]; t=.5; i=0
    while t<T-.3: pu.append([round(t,2),[1.05,1.12,1.03,1.09][i%4]]); t+=.95; i+=1
    W=[[0,words[0][0]],[words[-1][1],T]]
    bar=dict(text='dz',dz_y=1180,build_up=True,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],music=c['music'],music_gain=c['gain'],cam=[[0,540,540,1.0,'cut']],punch=pu,cuts=cuts,silence_ok=W,retention_ok=True,   # opens on a scream and the crowd never stops: the word-based dead-air rule does not apply
        
        hook=c['hook'],emoji=c['emoji'],hook_stake=c['stake'],foot='Ripping cards on Modo Rips',accent=[],emoji_words={},pops=[[m(t),round(m(t)+1.1,3),f'emoji-ios/{e}.png',860,470,250] for t,e in c['emo']],flash=[[m(t),'#ffffff'] for t in c['flash']],wflash=[cuts[0]],
        sfx=[[m(t),p,g] for t,p,g in c['sfx']],callouts=[[m(a),m(b),x,y,c.get('cy') or (1330 if a<50 else 560)] for a,b,x,y in c['say']],
        endcard=dict(t=round(st[-1][0]+.1,2),words=[[c['endw'],'green']],text=c['end'],style='ending_gold_sweep',y=1330))
    p=POST[n]
    json.dump(dict(fix={},merge=[],sharpen=True,cc_fallback='poori_cc1',fps=30,name=n,src=out,words=[f'{F}{n}_mix.words.json'],ae_cc=['QUALITY_CC',.4],pieces=[['clip',0,T]],cut_ok=[0,T],bar=bar,
        post=dict(ig=p[0],tt=p[1],yt_title=p[2],yt_desc=p[3])),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,T,'cuts',cuts)
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
