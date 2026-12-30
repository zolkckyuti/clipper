"""Aero FPS (BloxClips) montages: speed-ramped gameplay segments, music drop on a kill, bass hit per kill; writes footage/aero/<name>_mix.mkv
and kreek/clips/<name>.ae.json. Usage: python3 kreek/aero_build.py [name ...], then prep_ae.py, bar_build.py, rend.sh."""
import json,subprocess,sys
A='footage/aero/'; C={'l':'2304:1296:0:120','h':'1920:1080:0:0','m':'1726:970:0:80','j':'1528:860:196:110','p':'1570:884:175:98'}
def sh(x,a,b,s=1.0,cx=960,k='l',g=0,eq=None,px=None): return dict(x=x,a=a,b=b,s=s,cx=cx,k=k,g=g,eq=eq,px=px)
CC='QUALITY_CC'
def tall(s):
    # full 9:16 clips ("full": no black bars, user 2026-12-27): a full-height crop of the native frame; px = [(source second, crop centre 0..1 of the width)] pans it
    P=s['px'] or [(0,.5)]; e=str(P[-1][1])
    for (t0,x0),(t1,x1) in reversed(list(zip(P,P[1:]))): e=f"if(lt(t,{t1-s['a']:.3f}),{x0}+({x1-x0:.4f})*clip((t-{t0-s['a']:.3f})/{t1-t0:.3f},0,1),{e})"
    if s.get('zm'): return f"crop=floor(ih*9/32/{s['zm']})*2:floor(ih/{s['zm']}/2)*2:x='clip(iw*({e})-ow/2,0,iw-ow)':y='(ih-oh)*{s.get('zy',.5)}',"   # zoomed on the crosshair
    return f"crop=floor(ih*9/32)*2:ih:x='clip(iw*({e})-ow/2,0,iw-ow)':y=0,"
CL={
'ae_five':dict(m=('funk-do-balkan',12.0),mv=.55,
 seg=[sh('3328',.35,2.0,1,k='h',g=11),sh('3328',2.0,4.3,2,1380,'h',11),sh('3328',4.3,5.9,1,960,'h',11),sh('3328',5.9,7.3,1.6,1100,'h',11),sh('3328',7.3,8.5,1,960,'h',11),sh('3328',8.5,9.7,1.6,960,'h',11),sh('3328',9.7,11.5,1,960,'h',11),sh('3328',11.5,12.1,.6,960,'h',11),sh('3328',12.1,12.9,1,960,'h',11),sh('3328',12.9,13.55,.7,1380,'h',11)],
 kills=[(0,1.17),(2,5.17),(4,7.87),(6,10.27),(7,11.87)],drop=0,
 say=[(0,1.17,1.0,'*4 LEFT*','money_lime'),(2,5.17,1.0,'*3 LEFT*','money_lime'),(4,7.87,1.0,'*2 LEFT*','yellow_shine'),(6,10.27,1.0,'*1 LEFT*','aura_crimson_bevel'),(7,11.9,99,'*5 BULLETS. 5 KILLS.*','ending_gold_sweep')],
 emo=[(7,11.9,'1f480')],
 hook=['He only had 5 BULLETS…','so how many did he KILL?'],emoji='1f633'),
'ae_clutch':dict(m=('spooky-phonk-fennecxx',0.1),mv=.5,
 seg=[sh('b716',11.55,13.3,1,550),sh('b716',13.3,14.1,1.2,760),sh('8281',8.0,9.5,1.4,960),sh('8281',9.5,11.1,1,550),sh('8281',11.1,11.7,1,550),sh('cfbb',10.62,11.5,1,960),sh('cfbb',11.5,12.3,1,550),sh('cfbb',12.3,12.9,.6,550),sh('cfbb',12.9,14.4,1,550)],
 kills=[(0,13.2),(3,10.95),(6,12.28)],drop=None,
 say=[(0,12.3,1.4,'*20 HP LEFT*','money_lime'),(3,10.3,1.3,'*8 HP LEFT*','yellow_shine'),(7,12.55,1.3,'*5 HP LEFT*','aura_crimson_bevel'),(8,13.25,99,'*HOW IS HE ALIVE*','ending_gold_sweep')],
 emo=[(3,10.4,'1f633'),(8,13.25,'1f62d')],eq='gamma=1.25:contrast=1.05',
 hook=['20 HP… then 8 HP… then 5 HP','how does he keep WINNING?'],emoji='1f62d'),
'ae_parkour':dict(m=('montagem-alquimia',3.92),mv=.5,
 seg=[sh('69a2',1.2,2.3,1,900),sh('0812',2.2,3.6,1.7,960),sh('1e39',3.35,5.4,1,863,'m',5),sh('1e39',5.4,6.3,.75,863,'m',5),sh('fb34',.75,3.1,1,960,'h',9),sh('32fd',5.6,6.9,1.2,960),sh('32fd',6.9,9.4,1,960)],
 kills=[(3,5.45),(4,1.3),(4,2.05),(4,2.72),(6,7.75)],drop=0,
 say=[(0,1.3,1.5,'*NORMAL PARKOUR*','cyan_italic'),(3,5.45,1.2,'*EXCUSE ME??*','aura_crimson_bevel'),(4,1.95,1.2,'*HE IS NOT STOPPING*','money_lime'),(6,8.0,99,'*TOUCH THE GROUND BRO*','ending_gold_sweep')],
 emo=[(3,5.5,'1f631'),(6,8.1,'1f62d')],
 hook=['This Roblox FPS is just PARKOUR…','until someone does THIS'],emoji='1f631',stake='a mid-air snipe'),
'ae_br':dict(m=('acido-iii',21.4),mv=.6,
 seg=[sh('f6a1',1.2,2.2,1,960,'h'),sh('d4ba',0,.5,1,540),sh('d4ba',.5,1.0,1,1380),sh('ae94',6.2,7.9,1.2,960),sh('cb1d',.3,2.1,1,880,'p',4),sh('429d',0,1.15,1,960,'j'),sh('429d',1.15,2.58,.75,960,'j'),sh('f6a1',0,1.6,1,960,'h'),sh('f6a1',1.6,3.28,1,960,'h')],
 kills=[],drop=(6,1.15),
 say=[(1,.05,2.0,'*NORMAL 1v1s*','cyan_italic'),(4,.4,1.4,'*THEN THIS SHOWED UP*','yellow_shine'),(6,1.25,1.6,'*YOU JUMP OUT OF A JET*','aura_crimson_bevel'),(8,1.7,99,'*THEY REALLY DID IT*','ending_gold_sweep')],
 emo=[(6,1.3,'1f631'),(8,1.8,'1f525')],
 hook=['What happens when a Roblox FPS','adds a BATTLE ROYALE?'],emoji='1f633',stake='a jet drop into battle royale'),
}
import copy
V=copy.deepcopy(CL['ae_br']); V['seg'][-1]['s']=.9; V['mv']=.2; V['gv']=.4; V['say']=[]; V['vo']='kreek/clips/ae_br_vo.vo'   # voiceover version
V['emo']=[(6,1.6,'1f631'),(8,2.9,'1f525')]; V['dz_words']={'ROBLOX':'yellow_shine','NEVER':'aura_crimson_bevel','BATTLE':'aura_crimson_bevel','ROYALE':'aura_crimson_bevel','JET':'money_lime','FREE':'money_lime'}
CL['ae_br_vo']=V
# showcase style (user 2026-12-26): a casual reaction caption, cuts on every second beat, almost no text in the video, the game's name on screen from the first frame (brief: no withheld reveals)
def bt(x,a,beat,s=1.0,cx=960,k='l',g=0): return sh(x,a,a+beat*s,s,cx,k,g)
C['7']='1280:720:0:0'; C['w']='1316:720:0:0'
U,P2=1.1605,1.3699   # two beats of montagem-uranium (103.4 BPM) and montagem-pegadora (87.6 BPM)
CL['ae_new']=dict(m=('montagem-uranium',9.06),mv=.5,drop=None,kills=[],
 seg=[bt('429d',1.3,U,1,960,'j'),bt('0e9a',4.4,U,1,960,'h'),bt('70df',.45,U,1,960,'w',4),bt('ca41',2.35,U,1.15,960,'7',4),bt('8e51',3.55,U,1.1),bt('7a3f',7.0,U),bt('5168',0,U,1,960,'h',11),bt('089a',8.0,U,1.1),bt('f5b8',4.3,U,1,960,'7',4),sh('1e39',4.62,6.47,.75,863,'m',5)],
 say=[(9,5.5,99,'*IT IS CALLED AERO*','ending_gold_sweep')],emo=[],flash_cuts=[1,4,8],end_y=850,
 hook=['what is this new game'],emoji='1f62d',stake='what the game is: shown all the way through')
CL['ae_peak']=dict(m=('montagem-pegadora',17.1),mv=.5,drop=None,kills=[],
 seg=[bt('8f21',.95,P2),bt('69a2',1.2,P2,1,900),bt('759e',4.4,P2,1.7,1300),bt('4ea1',5.9,P2,1,960,'h'),bt('9168',3.0,P2),bt('ba86',4.95,P2,1.1),bt('98dc',.45,P2,1,960,'h',9),bt('fc5f',5.75,P2),sh('a298',4.85,7.6,1.1)],
 say=[(8,6.4,99,'*AND IT IS FREE*','ending_gold_sweep')],emo=[],flash_cuts=[0,3,7],
 hook=['this game is so peak'],emoji='1f525',stake='why it is peak: guns, knives, movement')
E2,M2=1.0493,1.3135   # two beats of eclipser (114.4 BPM) and vem-pere-reka (91.4 BPM)
CL['ae_how']=dict(m=('eclipser',21.04),mv=.5,drop=None,kills=[],
 seg=[bt('f6a1',2.2,E2,1,960,'h'),bt('cb1d',2.74,E2,1,960,'p',4),bt('ea9f',.55,E2,1.2),bt('ca41',.1,E2,1,1050,'7',4),bt('5cbb',1.6,E2,1.4),bt('1553',4.1,E2,1,960,'h',-5),bt('7ed3',7.0,E2,1.6),bt('e4a2',7.7,E2,1,960,'h'),bt('693d',3.9,E2,1.2),bt('8e51',7.5,E2),sh('1553',6.5,7.75,.58,960,'h',-5)],
 say=[(10,7.02,99,'*YES THIS IS ROBLOX*','ending_gold_sweep')],emo=[],flash_cuts=[0,4,9],
 hook=['how is this a ROBLOX game'],emoji='1f633',stake='how good it looks: maps, lobby, guns')
CL['ae_move']=dict(m=('vem-pere-reka',21.3),mv=.5,drop=None,kills=[],
 seg=[bt('16fd',4.5,M2,1,960,'l',3),bt('91bb',7.95,M2,1.2,960,'l',3),bt('44d7',2.95,M2,1,863,'m'),bt('e4a1',10.4,M2,1.1,960,'l',3),bt('f3d2',1.6,M2,1.1,960,'l',3),bt('e4a1',7.8,M2,1,960,'l',3),bt('6f46',3.25,M2,1,863,'m'),bt('0812',4.2,M2,1.3,960,'l',6),sh('a3ad',3.4,5.5,.9,863,'m',5)],
 say=[(8,4.35,99,'*MOVEMENT IS THE WEAPON*','ending_gold_sweep')],emo=[],flash_cuts=[1,4,7],end_y=850,
 hook=['the movement in this game','is actually crazy'],emoji='1f92f',stake='rails, launch pads and mid-air kills')
# unique formats (user 2026-12-26: "make the 2 videos unique"): a class tour from the in-game menu, and a speedrun of real 1v1 wins
C['q']='1404:790:494:238'; C['v']='700:394:1590:300'   # the class card and its demo video in the menu (907e, aacc)
F=.6849   # one beat of funk-abnormal (87.6 BPM)
def card(x,a,s=.7,n=1): return sh(x,a,a+F*n*s,s,960,'q')
def demo(x,a,cx=960,s=1.0): return sh(x,a,a+F*s,s,cx,'v')
_ab=[('*RIDE A LASER*','yellow_shine',[demo('907e',1.65,986),card('907e',2.6)]),('*LAUNCH YOURSELF*','aura_crimson_bevel',[card('907e',4.88),bt('6f46',2.62,F,1,863,'m')]),
 ('*TURN INTO A BALL*','money_lime',[card('907e',5.95,.6),demo('907e',6.7,690,.6)]),('*REWIND 6 SECONDS*','cyan_italic',[card('907e',7.95,.5),demo('907e',8.53,760,.5)]),
 ('*MAKE PORTALS*','cyan_italic',[card('907e',10.35),demo('907e',11.2,900,.95)]),('*SEND THEM FLYING*','aura_crimson_bevel',[card('907e',12.6,.6,2)]),
 ('*SWING AROUND*','money_lime',[card('aacc',6.9),demo('aacc',8.1,1160)]),('*BLOCK BULLETS*','cyan_italic',[card('aacc',3.45),demo('aacc',4.85,960,1.6)]),
 ('*RUN 50% FASTER*','yellow_shine',[card('aacc',.7),demo('aacc',1.6,900)]),('*TELEPORT*','cyan_italic',[card('aacc',9.7,.5,2)])]
_sg=[];_sy=[]
for t,st_,ss in _ab:   # the line goes on the demo only: over a card it would sit on the card's own text (cards without a demo explain themselves)
    for k_,x_ in enumerate(ss):
        if x_['k']!='q': _sy.append((len(_sg)+k_,x_['a'],.66,t,st_))
    _sg+=ss
_sy.append((len(_sg),3.24,99,'*PICK YOUR POWER*','ending_gold_sweep')); _sg.append(sh('98dc',2.75,4.2,.85,960,'h',9))
CL['ae_power']=dict(m=('funk-abnormal',18.42),mv=.6,drop=None,kills=[],seg=_sg,say=_sy,say_y=1215,emo=[],flash_cuts=[1,9,17],
 hook=['this Roblox FPS lets you','pick from 10 ABILITIES'],emoji='1f633',stake='what the 10 abilities are')
CL['ae_speed']=dict(m=('midnight-club',2.5),mv=.45,drop=None,   # only rounds the game confirms as 1v1 (ROUND WON on the first kill, two names on the board); FIGHT frame to kill frame at 30 fps
 seg=[sh('32fd',4.93,6.6,1,960,'l',3),sh('32fd',6.6,8.75,1,960,'l',3),sh('44d7',1.32,2.9,1,863,'m'),sh('44d7',2.9,4.92,1,863,'m'),sh('0e9a',1.4,2.6,1,960,'h'),sh('0e9a',2.6,4.0,1,960,'h'),sh('0e9a',2.68,3.48,.5,960,'h')],
 kills=[(1,7.767),(3,3.917),(5,3.117),(6,3.117)],
 say=[(1,7.77,.95,'*2.7 SECONDS*','money_lime'),(3,3.92,.95,'*2.5 SECONDS*','cyan_italic'),(5,3.13,.83,'*1.6 SECONDS*','yellow_shine'),(6,2.8,99,'*ONE MORE TIME*','ending_gold_sweep')],say_y=860,end_y=860,
 emo=[],flash_cuts=[1,3,5],
 hook=['how FAST can you win','a 1v1 in this Roblox FPS?'],emoji='1f480',stake='real 1v1 times, FIGHT to kill, slowest to fastest')
# full-screen gameplay stories with a voiceover (user 2026-12-27: "take off the blackbars and add voice overs"); segments are cut to the word times in <name>.vo.words.json
VP={'ONE':'aura_crimson_bevel','TWO':'aura_crimson_bevel','THREE':'aura_crimson_bevel','AERO':'money_lime','FREE':'money_lime'}
FULL=dict(full=True,mv=.2,gv=.4,drop=None,say=[],emo=[])
def fs(x,a,b,d,px=None,g=0): return sh(x,a,b,round((b-a)/d,4),g=g,px=px)   # source a..b stretched to d seconds
# one whole 1v1 (first to 5): every round read off the scoreboard, 0-0 to 5-0 with the sniper
CL['ae_sweep']=dict(FULL,m=('acido',20.0),vo='kreek/clips/ae_sweep.vo',
 seg=[fs('932a',11.15,11.8,.93,[(11.15,.36),(11.5,.4),(11.8,.5)]),fs('1404',4.75,6.25,1.5),fs('bd76',8.65,9.7,1.27),fs('665d',6.8,8.1,1.51),
  fs('932a',12.4,13.7,1.0),fs('932a',13.7,14.7,1.0),fs('ae94',9.1,10.24,1.0),fs('ae94',10.24,11.39,1.15),fs('1404',8.3,9.42,1.0),fs('1404',9.42,10.49,1.07),
  fs('621c',11.5,12.41,1.07),fs('621c',12.41,13.48,1.07),fs('665d',12.3,13.76,1.53,[(13.2,.42),(13.6,.45),(13.75,.5)]),fs('665d',13.76,15.1,1.4),fs('1404',8.95,9.75,1.5),fs('5168',0,1.4,1.5,g=11)],
 kills=[(4,13.7),(6,10.24),(8,9.42),(10,12.41),(12,13.76)],flash_cuts=[4,6,8,10,12],
 dz_words=dict(VP,ONE='yellow_shine',TWO='yellow_shine',THREE='yellow_shine',FOUR='yellow_shine',HEADSHOT='aura_crimson_bevel',SCOPE='aura_crimson_bevel',POINT='aura_crimson_bevel',ZERO='money_lime'),
 hook=['can you win a 1v1','without losing A ROUND?'],emoji='1f633',stake='a 5-0 with one sniper')
# three knife kills from one free-for-all, the rifle put away on camera (ab35 1.7); 443c is the same match 7 s later
CL['ae_knife']=dict(FULL,m=('tak-tak',10.0),vo='kreek/clips/ae_knife.vo',
 seg=[fs('443c',2.62,3.0,.9),fs('ab35',8.7,9.3,1.1,[(8.7,.55),(8.95,.6)]),fs('ab35',1.0,2.0,1.0),fs('ab35',2.9,4.7,1.77),fs('ab35',4.7,6.4,1.7),fs('ab35',6.4,7.05,1.45,[(6.4,.4),(6.75,.42),(7.0,.5)]),fs('ab35',7.05,7.85,.78),
  fs('ab35',9.4,10.4,1.0),fs('ab35',10.4,11.0,.99),fs('ab35',11.0,11.75,.69),fs('443c',.9,3.05,2.16),fs('443c',3.05,3.9,.84),fs('443c',2.65,3.2,1.38),fs('ca41',0,1.1,1.1,g=4),fs('0e9a',1.45,2.5,1.05),fs('6f46',2.4,3.35,1.1)],
 kills=[(5,7.05),(8,11.0),(10,3.05)],flash_cuts=[5,8,10],
 dz_words=dict(VP,KNIFE='aura_crimson_bevel',GUN='yellow_shine',ZERO='money_lime',BULLETS='money_lime'),
 hook=['can you win a GUNFIGHT','with only a KNIFE?'],emoji='1f480',stake='a knife against guns')
TAG='#aero #roblox #robloxfps #fps'
POST={
'ae_five':('5 bullets, 5 kills, zero misses 💀','bro did not waste a single bullet 💀','He Had 5 BULLETS… So He Got 5 KILLS 💀 Aero Roblox','One sniper, five bullets, five kills, no reload.'),
'ae_clutch':('20 HP, then 8 HP, then 5 HP… and he won all of them 😭','5 HP and he STILL won 😭','He Won With 5 HP LEFT… How?! 😭 Aero Roblox','Three rounds won on 20, 8 and 5 HP.'),
'ae_parkour':('it was just parkour until he did THAT 😱','someone tell him to touch the ground 😭','This Roblox FPS Is Just PARKOUR… Until THIS 😱 Aero','Launch pads, rail grinding and mid-air snipes. In Aero, movement is the weapon.'),
'ae_br':('this Roblox FPS just added a battle royale and you jump out of a JET 😳','they put a whole battle royale in it 😳','This Roblox FPS Added a BATTLE ROYALE 😳 Aero','Aero now has a battle royale: jump from the dropship, land and fight.'),
}
POST['ae_br_vo']=POST['ae_br']
POST['ae_new']=('what is this new game 😭','what is this new game bro 😭','What IS This New Roblox Game?? 😭 Aero','A fast movement FPS: slides, rail grinding, launch pads, knives and a battle royale.')
POST['ae_peak']=('this game is so peak 🔥','nah this game is so peak 🔥','This Roblox Game Is SO PEAK 🔥 Aero','Snipers, knives, launch pads, skins and ranked. This is Aero.')
POST['ae_how']=('how is this a ROBLOX game 😳','bro how is this a ROBLOX game 😳','How Is This a ROBLOX Game?? 😳 Aero','Space maps, a sci-fi lobby, a battle royale jet and clean gunfights. This is Aero.')
POST['ae_move']=('the movement in this game is actually crazy 🤯','bro the movement in this game is actually crazy 🤯','The MOVEMENT in This Roblox Game Is Crazy 🤯 Aero','Rail grinding, launch pads, slides and mid-air snipes. In Aero, movement is the weapon.')
POST['ae_power']=('this Roblox FPS has portals, lasers AND teleport 😳','portals, lasers, teleport… this FPS has 10 abilities 😳','This Roblox FPS Has 10 ABILITIES 😳 Aero','Rails, Launch, Core, Echo, Portal, Concussion, Tether, Bulwark, Amp Field and Rift. You start with Rails and unlock the rest as you level up.')
POST['ae_speed']=('this 1v1 was over in 1.6 SECONDS 💀','1.6 seconds and it was over 💀','This 1v1 Lasted 1.6 SECONDS 💀 Aero Roblox','Three real 1v1 rounds, timed from FIGHT to the kill: 2.7, 2.5 and 1.6 seconds.')
POST['ae_sweep']=('5-0 with one sniper… he never lost a single round 😳','5-0 and not a single round lost 😳','He Won This 1v1 5-0 With ONE SNIPER 😳 Aero Roblox','A full first to 5 in Aero: five rounds, one sniper, zero rounds lost.')
POST['ae_knife']=('everyone had a gun… he only used a knife 💀','bro brought a KNIFE to a gunfight 💀','He Brought a KNIFE To a GUNFIGHT 💀 Aero Roblox','One free-for-all, three knife kills, zero bullets.')
FOOT='Play AERO free on Roblox'
def postf(p):
    G='Game name: Aero'
    return dict(ig=f'{p[0]}\n\n{G}\nPlay it free on Roblox 🎮\n\n{TAG}',tt=f'{p[1]} {G}, play it free on Roblox 🎮 {TAG}',yt_title=p[2],yt_desc=f'{p[3]}\n\n{G}\nPlay it free on Roblox: https://www.roblox.com/games/75205943460003/Aero\n\n{TAG}')
def build(n):
    c=CL[n]; S=c['seg']; st=[0]; ex=0   # ex: exact running time, so frame rounding never drifts off the beat
    for s in S: ex+=(s['b']-s['a'])/s['s']; s['d']=round(round(ex*30)/30-st[-1],4); st.append(round(st[-1]+s['d'],4))
    dur=st[-1]; T=lambda i,t: st[i]+(t-S[i]['a'])/S[i]['s']
    kt=[T(i,t) for i,t in c['kills']]
    inp,fc=[],''
    for i,s in enumerate(S):
        inp+=['-ss',f"{s['a']}",'-t',f"{s['b']-s['a']+.15:.3f}",'-i',f"{A}{s['x']}.mp4"]; eq=f"eq={s['eq'] or c['eq']}," if s['eq'] or c.get('eq') else ''
        fc+=f"[{i}:v:0]{tall(s) if c.get('full') else ''}setpts=(PTS-STARTPTS)/{s['s']},fps=30,{'scale=1080:1920' if c.get('full') else 'crop='+C[s['k']]+',scale=1920:1080'}:flags=lanczos,setsar=1,{eq}format=yuv420p,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={round(s['d']*30)},setpts=PTS-STARTPTS[v{i}];"
        snd=subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f"{A}{s['x']}.mp4"],capture_output=True,text=True).stdout.strip()
        fc+=(f"[{i}:a:0]" if snd else "anullsrc=r=48000:cl=stereo,atrim=duration=3,")+f"aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS,atempo={max(.5,s['s'])},volume={s['g']}dB,apad,atrim=duration={s['d']:.4f},afade=t=in:d=0.015,afade=t=out:st={s['d']-.03:.3f}:d=0.03[a{i}];"
    N=len(S); fc+=''.join(f'[v{i}][a{i}]' for i in range(N))+f'concat=n={N}:v=1:a=1[v][g];'
    dt=0 if c['drop'] is None else kt[c['drop']] if isinstance(c['drop'],int) else T(*c['drop'])
    ms=c['m'][1]-dt; pre=max(0,-ms); ms=max(0,ms); print(n,'music from',round(ms,2),'delay',round(pre,2),'drop at',round(dt,2))
    inp+=['-stream_loop','3','-i',f"public/music/{c['m'][0]}.mp3"]
    fc+=f"[{N}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={ms:.3f}:duration={dur:.3f},asetpts=PTS-STARTPTS,loudnorm=I=-14:TP=-1.5,aresample=48000,volume={c['mv']},adelay={int(pre*1000)}:all=1,afade=t=out:st={dur-.35:.2f}:d=0.35[m];"
    j=N+1; tags=''
    for k in kt+([dt] if not kt and dt else []):
        inp+=['-i','public/sfx/808-boom.mp3']; fc+=f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration=1.2,volume=0.35,adelay={int(max(0,k-.02)*1000)}:all=1[k{j}];"; tags+=f'[k{j}]'; j+=1
    if c.get('vo'): inp+=['-i',c['vo']+'.mp3']; fc+=f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,loudnorm=I=-15:TP=-1.5,aresample=48000[k{j}];"; tags+=f'[k{j}]'; j+=1
    q=j-N-1; fc+=f"[g]volume={c.get('gv',1.0)}[gg];[gg][m]{tags}amix=inputs={2+q}:duration=first:normalize=0,alimiter=limit=0.9:level=disabled[a]"
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{dur:.3f}','-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',f'{A}{n}_mix.mkv'],check=True)
    cuts=[round(x,3) for x in st[1:-1]]
    cam=[[round(st[i],3),540,960,1.0,'cut'] if c.get('full') else [round(st[i],3),s['cx'],540,1.0,'cut'] for i,s in enumerate(S)]
    pu=[]
    for i,(a,b) in enumerate(zip(st,st[1:])):
        ks=[k for k in kt if a<=k<b]
        if S[i]['k']=='q': pu.append([round(a+.12,2),1.02]); continue   # menu card: a bigger punch-in cuts off its text
        if S[i]['cx']==550: continue   # HP number at the left edge must stay in frame, no punch-in
        if ks: pu+=[[round(k,2),1.16] for k in ks]
        elif b-a>.7: pu.append([round(a+.12,2),[1.08,1.12,1.06][i%3]])
    call=[]; say=[(round(T(i,t),2),d,x,y) for i,t,d,x,y in c['say']]
    for i,(t,d,x,y) in enumerate(say):
        call.append([t,round(min(dur,t+d,say[i+1][0]-.05 if i+1<len(say) else dur),2),x,y,c.get('ys',{}).get(i,c.get('say_y',880)) if i+1<len(say) else c.get('end_y',700)])
    cols=['#ffffff','#ff2a2a','#ffd400','#ffffff','#ff2a2a']; fl=[[round(k,2),cols[i%5]] for i,k in enumerate(kt)] or [[round(dt,2),'#ffffff']]
    bar=dict(text='dz',dz_y=1180,cut_sfx=0.05,cam=cam,punch=pu,cuts=cuts,flash=fl,glitch=[cuts[len(cuts)//2]],callouts=call,hook=c['hook'],emoji=c['emoji'],foot=FOOT,
      pops=[[round(T(i,t),2),round(min(dur,T(i,t)+1.1),2),f'emoji-ios/{e}.png',860,470,250] for i,t,e in c['emo']])
    if c.get('full'): bar.update(dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],full=True,hook_y=400,foot_y=1545,dz_y=1050,build_up=False)
    if c.get('stake'): bar['hook_stake']=c['stake']
    bar.update(c.get('bar',{}))
    if c.get('flash_cuts'): bar['flash']=[[cuts[i],['#ffffff','#ff2a2a','#ffd400'][j%3]] for j,i in enumerate(c['flash_cuts'])]
    if c.get('foot_last'): bar['foot_t']=say[-1][0]
    if c.get('dz_words'): bar['dz_words']=c['dz_words']
    post=postf(POST[n])
    json.dump(dict(name=n,src=f'{A}{n}_mix.mkv',pieces=[['clip',0,round(dur,3)]],fix={},merge=[],sharpen=True,ae_cc=[CC,0.4],cc_fallback='poori_cc1',fps=30,words=[c['vo']+'.words.json'] if c.get('vo') else [],bar=bar,post=post),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,round(dur,2),'cuts',cuts,'kills',[round(k,2) for k in kt])
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
