"""Cloud Girl x Eclipse clips (vault "Cloud Girl campaign"). Original audio only: the brief refuses music, sound effects and voiceover.

Shots are (source, start, end, layout). Layouts cut from the 1920x1080 control-room videos: "room" = director and booth, "face" = Faith,
"split" = her character on the studio screen (left) beside Faith (right), same moment, so voice and character stay in sync.
Usage: python3 kreek/cg_build.py [name ...]"""
import json,subprocess,sys
F='footage/cg/'
CR={'room':'crop=1080:1080:840:0','face':'crop=620:620:1290:400,scale=1080:1080:flags=lanczos',
    'pface':'crop=460:656:1400:400,scale=916:1306:flags=lanczos',# director at the desk, then an eased pan to Faith (2.5-3.6 s into the shot)
    'ppan':"crop=560:798:'660+630*pow(clip((t-2.5)/1.1,0,1),2)*(3-2*clip((t-2.5)/1.1,0,1))':282,scale=916:1306:flags=lanczos",'both':'crop=900:1080:830:0,scale=916:1100:flags=lanczos','nface':'crop=500:600:1390:420,scale=916:1100:flags=lanczos',   # director and Faith together, then Faith alone (916x1100 page panel)
    # vertical b1 (1080x1920): Faith, the directors behind the glass (crop follows the camera pan), and the two-shot / close-up in b2
    'v':'crop=1080:1540:0:180,scale=916:1306:flags=lanczos','vd1':"crop=640:912:'clip(620-690*t,0,440)':450,scale=916:1306:flags=lanczos",'vd2':"crop=640:912:'clip(35+430*t,0,440)':450,scale=916:1306:flags=lanczos",
    'dtwo':'crop=600:856:1000:200,scale=916:1306:flags=lanczos','dface':'crop=460:656:1260:400,scale=916:1306:flags=lanczos',
    'pscreen':'crop=450:642:0:92,scale=916:1306:flags=lanczos'}   # portrait, for the page layout
SPLIT='split=2[l{k}][r{k}];[l{k}]crop=320:640:0:110,scale=540:1080:flags=lanczos[L{k}];[r{k}]crop=320:640:1500:420,scale=540:1080:flags=lanczos[R{k}];[L{k}][R{k}]hstack'
B4=[(5.34,5.80,'Oh,'),(5.85,6.22,'no,'),(6.27,6.78,'no!'),(6.83,7.2,'Please,'),(7.25,7.6,'not'),(7.85,8.42,'that!')]
B1=[(88.9,89.75,"I'm"),(89.82,90.44,'flying!'),(91.04,91.33,"I'm"),(91.34,91.98,'flying!'),(96.4,97.6,'Woohoo!')]
B2=[(44.92,44.97,'It'),(44.98,45.21,'sounds'),(45.22,45.39,'like'),(45.40,45.67,'someone'),(45.68,45.97,'reading'),(45.98,46.23,'from'),(46.24,46.35,'a'),(46.36,46.75,'play.'),(47.1,47.36,'Oh,'),(47.37,47.84,'no,'),(48.1,48.42,'no.'),(48.78,49.09,'Like'),(49.10,49.35,'that.'),
    (56.75,57.08,'Oh,'),(57.10,57.52,'no,'),(57.82,58.1,'no,'),(58.20,58.59,'please'),(58.60,59.02,'not'),(59.04,59.74,'that!'),(62.4,62.95,'Fantastic.'),(63.04,63.31,'Really'),(63.32,63.65,'fun.')]
CL={
# booth close-up b1, the "I'm flying!" moment the user picked: her, the directors behind the glass, the screen, the directors again over her second line, back to her
'cg_fly':dict(gain=2,page=True,caps=True,hook=['How do you record a scene','where you are FLYING?'],emoji='1f633',stake='recording a flying scene',W={'b1':B1},
  shots=[('b1',85.45,87.65,'v'),('b1',87.65,88.85,'vd1'),('b1',88.85,90.9,'v'),('b1',94.0,95.15,'vd2',90.9),('b1',96.35,100.9,'v')],
  say=[(2.25,3.35,'*THE DIRECTORS*',1480),(5.5,6.55,'*STILL WATCHING*',1480),(8.4,10.95,'*NO WIRES. JUST A MIC*',1480)],
  post=('no wires, no green screen, just a kid and a mic 😭 Faith Delaney voices Providence in Cloud Girl, in theaters January 8! @vivakidsfilms #CloudGirl',
        'she really went “I’M FLYING” in the booth 😭 Cloud Girl, in theaters January 8! #CloudGirl',
        'How Do You Record a FLYING Scene? 😳 Cloud Girl #shorts',
        'Faith Delaney records the flying scene as Providence, with the directors behind the glass. Cloud Girl, in theaters January 8, 2027.\n\n#CloudGirl #shorts')),
# b2: the director's real voice giving the note, her next take, his real reaction. Per-shot gain: his talkback is about 20 dB quieter than her mic
'cg_voice':dict(gain=4,page=True,caps=True,hook=['Director: "It sounds like someone','reading from a play." Her next take:'],emoji='1f62d',stake='the note, then her next take',W={'b2':B2},
  shots=[('b2',44.85,49.5,'dtwo',None,19),('b2',56.65,59.85,'dface'),('b2',59.85,63.8,'dtwo',None,10)],
  say=[(0.1,4.5,"*THE DIRECTOR'S NOTE*",460),(4.75,7.75,'*HER NEXT TAKE*',460),(7.95,11.7,'*THE REACTION*',460)],
  post=('he gave her ONE note and her next take was fantastic 😭 Faith Delaney voices Providence in Cloud Girl, in theaters January 8! @vivakidsfilms #CloudGirl',
        'the way she fixed it on the very next take 😭 Cloud Girl, in theaters January 8! #CloudGirl',
        '"It Sounds Like Someone Reading From a Play"… Her NEXT Take 😭 Cloud Girl #shorts',
        'A real note from the control room, and what Faith Delaney did with it. Cloud Girl, in theaters January 8, 2027.\n\n#CloudGirl #shorts')),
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
    for k,(s,a,b,lay,*o) in enumerate(c['shots']):
        A=o[0] if o and o[0] is not None else a; gn=o[1] if len(o)>1 else 0   # optional: other audio start (picture of the directors over her line), extra gain in dB
        d=round(round((b-a)*30)/30,4); inp+=['-ss',f'{a}','-t',f'{d+.2:.3f}','-i',f'{F}{s}.mp4']
        g=SPLIT.format(k=k) if lay=='split' else CR[lay]
        fc.append(f'[{k}:v]fps=30,setpts=PTS-STARTPTS,trim=end_frame={round(d*30)},{g},setsar=1[v{k}]')
        fc.append(f"amovie={F}{s}.mp4:seek_point={max(0,A-2)},atrim={A}:{A+d},asetpts=PTS-STARTPTS,volume={gn}dB,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-.03:.3f}:d=0.03[a{k}]")
        if k: cuts.append(round(T,3))
        cam.append([round(T,3),*((458,(1306 if c['page'] is True else c['page'])//2) if c.get('page') else (540,540)),1.0,'cut'])
        words+=[[round(T+x-A,3),round(T+min(y,A+d)-A,3),w] for x,y,w in c['W'][s] if A-.02<=x<A+d-.1]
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
    if c.get('page'): bar.update(panel=[82,350,916,1306 if c['page'] is True else c['page']],cuts=[],punch=[]); bar['no_caps']=not c.get('caps')
    p=c['post']
    json.dump(dict(fix={},merge=[],sharpen=True,cc_fallback='poori_cc1',fps=30,name=n,src=out,words=[f'{F}{n}_mix.words.json'],ae_cc=['QUALITY_CC',.35],pieces=[['clip',0,T]],cut_ok=[0,T],bar=bar,
        post=dict(ig=p[0],tt=p[1],yt_title=p[2],yt_desc=p[3])),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,T,'cuts',cuts,words)
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
