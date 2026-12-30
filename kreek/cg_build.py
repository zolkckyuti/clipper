"""Cloud Girl x Eclipse clips (vault "Cloud Girl campaign"). Original audio only: the brief refuses music, sound effects and voiceover.

Shots are (source, start, end, layout). Layouts cut from the 1920x1080 control-room videos: "room" = director and booth, "face" = Faith,
"split" = her character on the studio screen (left) beside Faith (right), same moment, so voice and character stay in sync.
Usage: python3 kreek/cg_build.py [name ...]"""
import json,subprocess,sys
F='footage/cg/'
CR={'room':'crop=1080:1080:840:0','face':'crop=620:620:1290:400,scale=1080:1080:flags=lanczos',
    'pface':'crop=460:656:1400:400,scale=916:1306:flags=lanczos',# director at the desk, then an eased pan to Faith (2.5-3.6 s into the shot)
    'ppan':"crop=560:798:'660+630*pow(clip((t-2.5)/1.1,0,1),2)*(3-2*clip((t-2.5)/1.1,0,1))':282,scale=916:1306:flags=lanczos",'both':'crop=900:1080:830:0,scale=916:1100:flags=lanczos','nface':'crop=500:600:1390:420,scale=916:1100:flags=lanczos',   # director and Faith together, then Faith alone (916x1100 page panel)
    'pscreen':'crop=450:642:0:92,scale=916:1306:flags=lanczos'}   # portrait, for the page layout
SPLIT='split=2[l{k}][r{k}];[l{k}]crop=320:640:0:110,scale=540:1080:flags=lanczos[L{k}];[r{k}]crop=320:640:1500:420,scale=540:1080:flags=lanczos[R{k}];[L{k}][R{k}]hstack'
B4=[(5.34,5.80,'Oh,'),(5.85,6.22,'no,'),(6.27,6.78,'no!'),(6.83,7.2,'Please,'),(7.25,7.6,'not'),(7.85,8.42,'that!')]
CL={
'cg_hands':dict(gain=5,hook=['Watch what her HANDS do','when she voices this character'],emoji='1f92f',stake='her hands copy the character',W={'b4':B4},
  shots=[('b4',5.26,8.7,'split'),('b4',3.6,5.26,'room'),('b4',5.26,6.8,'face'),('b4',6.8,9.4,'split'),('b4',9.4,10.97,'face')],
  say=[(3.5,5.0,'*WATCH AGAIN*',620),(8.3,9.2,'*SAME MOVE*',1180),(9.5,10.75,'*NAILED IT*',1300)],
  post=('her hands do exactly what the character does 😭 Faith Delaney is Providence in Cloud Girl, in theaters January 8! @vivakidsfilms #CloudGirl',
        'she’s not just doing the voice, she’s doing the MOVES 😭 Cloud Girl, in theaters January 8! #CloudGirl',
        'Watch Her HANDS When She Voices This Character 🤯 Cloud Girl #shorts',
        'Faith Delaney records Providence in the booth and acts out every move. Cloud Girl, in theaters January 8, 2027.\n\n#CloudGirl #shorts')),
# page layout after the user's second reference (POV hook, portrait video, no captions, her, then the director listening, then a pan back to her)
'cg_pov':dict(gain=5,page=True,hook=['POV: A kid steps up to the mic','and becomes the whole character.'],emoji='1f62d',stake='a kid becomes the character',W={'b4':B4},
  shots=[('b4',5.26,8.7,'pface'),('b4',3.4,10.95,'ppan')],
  # the director's own words about this line (heard in the user's first sample edit; the source booth video is still blocked), text only
  say=[(3.6,6.0,"*DIRECTOR'S NOTE*",560),(3.95,6.0,'"IT SOUNDS LIKE',680,'white_yellow_accent'),(4.25,6.0,'SOMEONE READING',770,'white_yellow_accent'),(4.6,6.0,'FROM A PLAY"',860,'white_yellow_accent'),(9.6,10.85,'*NAILED IT*',1480)],
  post=('one line and she IS the character 😭 Faith Delaney voices Providence in Cloud Girl, in theaters January 8! @vivakidsfilms #CloudGirl',
        'wait for her smile at the end 😭 Cloud Girl, in theaters January 8! #CloudGirl',
        'POV: A Kid Steps Up to the Mic and BECOMES the Character 😭 Cloud Girl #shorts',
        'Faith Delaney voices Providence in the studio. Cloud Girl, in theaters January 8, 2027.\n\n#CloudGirl #shorts')),
# user's hook. Director and Faith in one frame while his note is on screen, then her whole take without a cut in the line. Only one take exists (b4).
'cg_note':dict(gain=5,page=1100,hook=['The directors gave her one instruction','and she NAILED it.'],emoji='1f62d',stake='one instruction, nailed',W={'b4':B4},
  shots=[('b4',7.2,8.6,'nface'),('b4',2.2,5.26,'both'),('b4',5.26,8.75,'nface'),('b4',8.75,9.5,'both'),('b4',9.5,10.97,'nface')],
  say=[(1.5,4.4,'*THE INSTRUCTION*',470),(1.9,4.4,'"IT SOUNDS LIKE',580,'white_yellow_accent'),(2.2,4.4,'SOMEONE READING',670,'white_yellow_accent'),(2.6,4.4,'FROM A PLAY"',760,'white_yellow_accent'),(8.85,10.05,'*NAILED IT*',1290)],
  post=('one instruction from the directors… and then she does THIS 😭 Faith Delaney voices Providence in Cloud Girl, in theaters January 8! @vivakidsfilms #CloudGirl',
        'the directors said ONE thing and she nailed it 😭 Cloud Girl, in theaters January 8! #CloudGirl',
        'The Directors Gave Her ONE Instruction… and She NAILED It 😭 Cloud Girl #shorts',
        'Faith Delaney in the recording booth as Providence, with the directors watching behind the glass. Cloud Girl, in theaters January 8, 2027.\n\n#CloudGirl #shorts')),
}
def build(n):
    c=CL[n]; T=0; inp=[]; fc=[]; words=[]; cuts=[]; cam=[]
    for k,(s,a,b,lay) in enumerate(c['shots']):
        d=round(round((b-a)*30)/30,4); inp+=['-ss',f'{a}','-t',f'{d+.2:.3f}','-i',f'{F}{s}.mp4']
        g=SPLIT.format(k=k) if lay=='split' else CR[lay]
        fc.append(f'[{k}:v]fps=30,setpts=PTS-STARTPTS,trim=end_frame={round(d*30)},{g},setsar=1[v{k}]')
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-.03:.3f}:d=0.03[a{k}]")
        if k: cuts.append(round(T,3))
        cam.append([round(T,3),*((458,(1306 if c['page'] is True else c['page'])//2) if c.get('page') else (540,540)),1.0,'cut'])
        words+=[[round(T+x-a,3),round(T+min(y,b)-a,3),w] for x,y,w in c['W'][s] if a-.02<=x<b-.1]
        T=round(T+d,4)
    N=len(c['shots']); fc.append(''.join(f'[v{i}][a{i}]' for i in range(N))+f'concat=n={N}:v=1:a=1[v][x]')
    fc.append(f"[x]volume={c['gain']}dB,alimiter=limit=0.8:level=0[a]")
    out=f'{F}{n}_mix.mkv'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le',out],check=True)
    json.dump(words,open(f'{F}{n}_mix.words.json','w'))
    pu=[]; t=.8; i=0
    while t<T-.4:
        if min(abs(t-x) for x in cuts)>.3: pu.append([round(t,2),[1.04,1.09][i%2]]); i+=1
        t+=1.1
    # no music, no sfx, silent cuts (cut_sfx 0), no overlay: the brief only allows what is in the Drive
    bar=dict(white=True,text='dz',dz_y=1180,build_up=False,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],cut_sfx=0,sfx=[],cam=cam,punch=pu,cuts=cuts,
        hook=c['hook'],emoji=c['emoji'],hook_stake=c['stake'],foot='Cloud Girl, in theaters January 8',retention_ok=True,
        callouts=[[a,b,x,(st or ['money_lime'])[0],y] for a,b,x,y,*st in c['say']])
    if c.get('page'): bar.update(panel=[82,350,916,1306 if c['page'] is True else c['page']],cuts=[],punch=[]); bar['no_caps']=True
    p=c['post']
    json.dump(dict(fix={},merge=[],sharpen=True,cc_fallback='poori_cc1',fps=30,name=n,src=out,words=[f'{F}{n}_mix.words.json'],ae_cc=['QUALITY_CC',.35],pieces=[['clip',0,T]],cut_ok=[0,T],bar=bar,
        post=dict(ig=p[0],tt=p[1],yt_title=p[2],yt_desc=p[3])),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,T,'cuts',cuts,words)
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
