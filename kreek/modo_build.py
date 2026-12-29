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
 end='*THE WHOLE ROOM LOST IT*')}
POST={'mr_theater':('opened cards on Modo Rips and the whole theater went CRAZY… wait for the pull 😳 @modorips\n\n#modorips #cards #cardpulls #packopening',
 'ripping cards on Modo Rips… wait for the pull 😳 #modorips #cards #cardpulls #packopening','This Whole Theater Went CRAZY Over ONE Card 😳 Modo Rips #shorts',
 'Ripping cards on Modo Rips in a packed movie theater: one pack, one pull, and the whole room jumps up.\n\n#modorips #cards #cardpulls #packopening #shorts')}
def build(n):
    c=CL[n]; T=0; st=[]; vf=[]; af=[]; inp=[]
    for i,(a,b,x,y,s) in enumerate(c['shots']):
        d=round(round((b-a)*30)/30,4); st.append((round(T,3),a,b)); T=round(T+d,4)
        inp+=['-ss',str(a),'-t',str(round(d+.2,3)),'-i',V]
        vf.append(f"[{i}:v]crop={s}:{s}:{x}:{y},scale=1080:1080:flags=lanczos,setsar=1,fps=30,trim=end_frame={round(d*30)},setpts=PTS-STARTPTS[v{i}]")
        j=i and abs(c['shots'][i-1][1]-a)<.06; k=i<len(c['shots'])-1 and abs(c['shots'][i+1][0]-b)<.06   # only fade where the sound jumps
        af.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d}"+('' if j else ',afade=t=in:d=0.03')+('' if k else f',afade=t=out:st={d-.05:.3f}:d=0.05')+f"[a{i}]")
    N=len(st); out=f'{F}{n}_mix.mkv'
    fc=';'.join(vf+af)+';'+''.join(f'[v{i}]' for i in range(N))+f'concat=n={N}:v=1:a=0[v];'+''.join(f'[a{i}]' for i in range(N))+f'concat=n={N}:v=0:a=1,loudnorm=I=-15:TP=-2,aresample=48000[a]'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-t',str(T),out],check=True)
    def m(t): return next(round(o+t-a,3) for o,a,b in st if a-.02<=t<=b+.02)
    words=[[m(a),m(b),w] for a,b,w in c['words']]; json.dump(words,open(f'{F}{n}_mix.words.json','w'))
    cuts=[o for o,_,_ in st[1:]]; pu=[]; t=.5; i=0
    while t<T-.3: pu.append([round(t,2),[1.05,1.12,1.03,1.09][i%4]]); t+=.95; i+=1
    W=[[0,words[0][0]],[words[-1][1],T]]
    bar=dict(text='dz',dz_y=1180,build_up=True,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],music=c['music'],music_gain=c['gain'],cam=[[0,540,540,1.0,'cut']],punch=pu,cuts=cuts,silence_ok=W,retention_ok=True,   # opens on a scream and the crowd never stops: the word-based dead-air rule does not apply
        
        hook=c['hook'],emoji=c['emoji'],hook_stake=c['stake'],foot='Ripping cards on Modo Rips',accent=[],emoji_words={},pops=[[m(t),round(m(t)+1.1,3),f'emoji-ios/{e}.png',860,470,250] for t,e in c['emo']],flash=[[m(t),'#ffffff'] for t in c['flash']],wflash=[cuts[0]],
        sfx=[[m(t),p,g] for t,p,g in c['sfx']],callouts=[[m(a),m(b),x,y,1330 if a<50 else 560] for a,b,x,y in c['say']],
        endcard=dict(t=round(st[-1][0]+.1,2),words=[['IT','green']],text=c['end'],style='ending_gold_sweep',y=1330))
    p=POST[n]
    json.dump(dict(fix={},merge=[],sharpen=True,cc_fallback='poori_cc1',fps=30,name=n,src=out,words=[f'{F}{n}_mix.words.json'],ae_cc=['QUALITY_CC',.4],pieces=[['clip',0,T]],cut_ok=[0,T],bar=bar,
        post=dict(ig=p[0],tt=p[1],yt_title=p[2],yt_desc=p[3])),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,T,'reveal at',m(58.62),'cuts',cuts)
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
