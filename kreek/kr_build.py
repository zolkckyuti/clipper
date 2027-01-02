"""Knife Rivals (BloxClips) clips, on the montage builder of aero_build.py. Usage: python3 kreek/kr_build.py [name ...], then prep_ae.py, bar_build.py, rend.sh.
Every number on screen was read off the game: 999 = headshot, the horizontal knife icon = thrown, 1.64 % = Pearl Current in the Advanced Crate, 39 kills at 0:03."""
import sys; sys.path.insert(0,'kreek')
import copy
import aero_build as ab
from aero_build import sh,bt,fs,FULL
ab.A='footage/kr/'; ab.FOOT='Search KNIFE RIVALS on Roblox'
ab.C.update(z='1344:756:480:342',u='1350:760:476:356',k='1280:720:0:0',g='800:450:1047:942')   # z: zoom on the crosshair, u: crate reel, k: top left with the kill count, g: the Pearl Current card
W='gamma=1.22:contrast=1.04:saturation=1.12'   # the western town is dark
D='gamma=1.25'
def w(x,a,d,s=1.0,cx=960,k='l',g=0): return sh(x,a,round(a+d*s,3),s,cx,k,g,W)
def c(x,a,d,s=1.0,cx=960,k='l',g=0): return sh(x,a,round(a+d*s,3),s,cx,k,g)
def cr(x,a,d,s=1.0,cx=960,k='u',g=3): return sh(x,a,round(a+d*s,3),s,cx,k,g,D)
CL={}
CL['kr_boys']=dict(m=('amor-na-praia',13.45),mv=.2,gv=.4,drop=None,vo='kreek/clips/kr_boys.vo',kills=[],say=[],emo=[],
 seg=[c('c1a4',4.1,1.15),c('8488',4.85,1.13),c('13e1',10.5,1.15),w('5683',6.7,1.2),c('22e9',2.3,1.2),c('bdc6',.05,1.1),c('d799',4.9,1.5),c('d799',12.3,1.15),c('01fb',3.7,1.2),c('01fb',5.7,1.4),
  w('5e23',.75,1.0),c('9ed5',5.0,1.3),w('764e',9.45,1.1),w('3265',7.0,.95),c('c88d',1.2,1.0),c('cde4',11.6,.9)],
 flash_cuts=[2,6,10],hook=['Roblox games to play','with the BOYS'],emoji='1f525',stake='1v1 to 4v4 knife fights')
CL['kr_good']=dict(m=('versatile',2.0),mv=.24,gv=.4,drop=None,vo='kreek/clips/kr_good.vo',kills=[],say=[],emo=[],
 seg=[w('18be',.4,.95),w('6678',13.35,.95),c('cde4',5.25,1.4),c('492d',2.0,1.5),c('fa73',8.55,1.25),w('68f9',9.75,1.0),c('4c18',7.6,1.1,1,960,'z'),c('52d5',4.85,1.1,1,960,'z'),c('14f2',.75,1.1),w('5683',9.0,1.05),
  cr('87f6',6.75,2.05),w('764e',10.75,1.25,1,560),w('eb30',10.6,1.1),w('1ebe',1.75,1.15),c('7d68',7.55,1.1)],
 flash_cuts=[1,6,9],hook=['this game is','SO GOOD'],emoji='1f525',stake='throwing knives across the map')
# thrown-knife kills only: the throw at full speed, then the flight and the hit in slow motion, zoomed on the crosshair
B=.6615   # one beat of funk-sigilo (90.7 BPM)
def th(x,k,f): return [f(x,round(k-.28-B,3),B),f(x,round(k-.28,3),2*B,.5,960,'z')]
S=[]
for x,k,f in (('52d5',5.40,c),('8de5',10.80,w),('14f2',1.40,c),('5e23',7.20,w),('4c18',8.0,c)): S+=th(x,k,f)
S+=[w('68f9',.5,B),w('68f9',7.7,B),w('68f9',9.98,B),w('3025',6.2,B*2,.7,960,'z'),c('13e1',10.6,2*B,.8,880)]   # closes on the KNIFE RIVALS wall: the brief wants the video to END on a call to play
CL['kr_throw']=dict(m=('funk-sigilo',5.29),mv=.55,drop=None,seg=S,kills=[(1,5.4),(3,10.8),(5,1.4),(7,7.2),(9,8.0),(10,.93),(11,8.07),(12,10.33),(13,6.6)],
 say=[(1,5.42,.7,'*HEADSHOT*','money_lime'),(5,1.14,1.24,'*ACROSS THE WAREHOUSE*','cyan_italic'),(9,7.74,1.24,'*ACROSS THE CANYON*','yellow_shine'),(13,6.62,.7,'*ONLY THROWS*','yellow_shine'),(14,10.72,99,'*PLAY KNIFE RIVALS*','ending_gold_sweep')],say_y=530,end_y=530,emo=[],
 hook=['you can THROW your knife','across the MAP in this game'],emoji='1f633',stake='thrown-knife headshots across whole maps')
# four crates, one 1.64 % knife, and the match played with it
CL['kr_crate']=dict(m=('du-bist-full',42.5),mv=.5,drop=(6,8.0),kills=[],
 seg=[cr('87f6',1.0,1.0,1,960,'g'),cr('a38d',3.9,1.5),cr('c592',11.1,1.5),cr('e306',10.85,1.6),cr('87f6',2.35,.75,1,960,'l'),cr('87f6',5.0,1.6),cr('87f6',6.6,2.3),
  w('7d7e',3.95,.95),w('5e23',.75,1.1),w('eb30',10.65,1.0),w('764e',6.4,.9),w('764e',9.4,1.1),w('764e',10.45,1.15,.7,760,'k'),w('764e',11.2,1.35,.55,680)],
 say=[(1,3.95,1.3,'*CRATE 1*','cyan_italic'),(2,11.15,1.3,'*CRATE 2*','cyan_italic'),(3,10.9,1.4,'*CRATE 3*','cyan_italic'),(4,2.4,1.6,'*LAST CRATE*','yellow_shine'),(6,8.02,1.0,'*NO WAY*','ending_gold_sweep'),(12,10.5,1.0,'*39 KILLS LATER*','yellow_shine'),(13,11.23,99,'*PLAY KNIFE RIVALS*','ending_gold_sweep')],say_y=560,ys={5:1000},end_y=600,emo=[],
 flash_cuts=[0,6],hook=['4 crates, one 1.64% KNIFE','does it actually DROP?'],emoji='1f633',stake='a 1.64 % legendary')
# full-screen gameplay stories with a voiceover (user 2026-12-27), names, clock and kill counts read off the game
def kf(x,a,b,d,px=None,eq=None): s=fs(x,a,b,d,px); s['eq']=eq; return s
# one Deathmatch on the canyon map: killed by tylerk_2009 at 4:53, kills them back at 2:47, 2:08 and 1:56, killed by them again at 0:27, still finishes #1 (31 kills)
CL['kr_revenge']=dict(FULL,m=('lose-you-adturnup',20.0),vo='kreek/clips/kr_revenge.vo',
 seg=[kf('081d',4.5,5.87,2.2,[(4.5,.5),(4.7,.58),(5.0,.62),(5.2,.45),(5.4,.84),(5.55,.7),(5.8,.85)],'gamma=.6:contrast=1.1'),kf('081d',5.95,6.6,.8,None,'gamma=.6:contrast=1.1'),kf('081d',10.5,12.2,1.7),kf('6096',5.25,6.55,1.34),kf('6096',6.55,6.95,.4),kf('4c18',7.55,7.95,.4),kf('4c18',7.95,8.4,.4),
  kf('52d5',8.8,9.38,.58),kf('52d5',9.38,10.0,.6),kf('4c18',7.5,8.2,1.35),kf('5d8c',5.8,7.0,1.23),kf('5d8c',7.0,8.3,1.33,[(7.4,.5),(7.6,.62),(7.8,.36),(8.0,.75),(8.1,.8),(8.22,.52)]),kf('5d8c',8.3,9.7,1.42),kf('6d19',11.2,13.1,1.9),kf('088a',6.3,8.6,2.1),kf('088a',10.0,11.6,1.95)],
 bar=dict(text_off=[[14.1,15.66]]),kills=[(0,5.86),(3,6.55),(5,7.95),(7,9.38),(11,8.3)],flash_cuts=[0,3,5,7,11],
 dz_words={'YOU':'yellow_shine','ONE':'aura_crimson_bevel','TWO':'aura_crimson_bevel','THREE':'aura_crimson_bevel','FIRST':'money_lime','REVENGE':'aura_crimson_bevel','KNIFE':'money_lime','RIVALS':'money_lime','FREE':'money_lime'},
 hook=['he got KILLED first…','can he get his REVENGE?'],emoji='1f62d',stake='killed in the first 7 seconds')
# one Deathmatch on the western map from the first kills to #1: 10th kill at 3:52, 20 at 2:34, 32 at 1:14, 39 at 0:04
CL['kr_39']=dict(FULL,m=('tipo-insta-buzeira',20.0),vo='kreek/clips/kr_39.vo',
 seg=[kf('6eff',5.1,6.4,1.28,None,W),kf('7f8e',0,1.04,1.04,None,W),kf('6678',11.97,13.65,1.68,None,W),kf('6678',13.65,14.2,.55,None,W),kf('5e23',.95,2.0,1.05,None,W),kf('5b8b',2.75,4.0,1.28,None,W),kf('5b8b',4.0,4.64,.64,None,W),
  kf('764e',6.2,7.4,1.2,None,W),kf('764e',8.4,9.8,1.4,None,W),kf('764e',9.8,11.0,1.2,None,W),kf('0441',4.2,5.4,1.2,None,W),kf('749c',4.8,6.4,1.6,None,W),kf('15c1',4.6,6.2,1.6,None,W),kf('6afb',.9,2.5,1.6,None,W)],
 bar=dict(text_off=[[11.33,12.53]]),kills=[(2,13.65),(4,1.4),(5,4.0),(8,9.8)],flash_cuts=[2,4,5,8],
 dz_words={'TEN':'yellow_shine','TWENTY':'yellow_shine','THIRTY':'aura_crimson_bevel','NINE':'aura_crimson_bevel','FIRST':'money_lime','PLACE':'money_lime','KNIFE':'money_lime','RIVALS':'money_lime','FREE':'money_lime'},
 hook=['5 minutes, 1 KNIFE…','how many KILLS?'],emoji='1f480',stake='a whole 5 minute match')
# "this new Roblox game is tuff" set (user 2026-12-30: "similar to this hook"): three reasons, one per clip
KW={'KNIFE':'money_lime','RIVALS':'money_lime','FREE':'money_lime'}
def kz(x,a,b,d,px=None,eq=W,zm=1.7,zy=.5): return dict(kf(x,a,b,d,px,eq),zm=zm,zy=zy)
# the kill effects: gravestone, DELETED, black hole, and the purple screen when he gets hit
CL['kr_tuff']=dict(FULL,m=('funk-abnormal',18.42),vo='kreek/clips/kr_tuff.vo',
 seg=[kf('c1a4',4.2,5.2,1.25),kf('6d8d',0,1.1,1.33,[(0,.6),(.6,.55)]),kf('18be',.3,1.15,1.32,None,W),kf('6678',13.45,14.25,.8,None,W),kf('6d8d',5.2,5.9,.75,[(5.2,.49),(5.33,.37),(5.45,.28),(5.7,.33),(5.85,.36)]),
  kf('581f',5.2,6.2,1.8,[(5.3,.5),(5.42,.5),(5.53,.44),(5.65,.47),(5.78,.55),(5.9,.57),(6.03,.66),(6.15,.8)],W),kf('8488',4.35,5.0,1.27,[(4.4,.5),(4.65,.52),(4.78,.4),(4.9,.35),(5.0,.39)]),
  kf('8726',4.92,5.25,.73,[(4.9,.6),(5.05,.6),(5.18,.68)],W),kf('d951',9.9,10.85,1.33,[(9.9,.55),(10.0,.56),(10.13,.5),(10.25,.62),(10.38,.74),(10.5,.65),(10.63,.62),(10.75,.72)]),
  kf('c88d',6.9,7.62,1.42,[(6.9,.7),(7.0,.76),(7.2,.45),(7.4,.24),(7.6,.5)]),kf('c88d',7.62,9.1,2.08),kf('6678',1.95,2.6,1.0,None,W),kf('22e9',3.85,4.7,1.0),kf('492d',5.7,6.45,1.0),kf('13e1',10.72,11.15,1.2,[(10.72,.57),(10.94,.6),(11.15,.64)])],
 kills=[(0,4.75),(10,7.95)],flash_cuts=[4,5,6,8],
 dz_words=dict(KW,TUFF='yellow_shine',GRAVESTONE='aura_crimson_bevel',DELETED='cyan_italic',BLACK='aura_crimson_bevel',HOLE='aura_crimson_bevel',PURPLE='aura_crimson_bevel'),
 hook=['this new Roblox game','is TUFF'],emoji='1f525',stake='what a kill looks like in this game')
# one Deathmatch, one roof: 3:22, 3:19, 3:16 (xXDarkWolfXx), 3:15, 3:11, then xXDarkWolfXx climbs up at 2:27 and loses the duel at 2:23
CL['kr_cold']=dict(FULL,m=('montagem-uranium',9.06),vo='kreek/clips/kr_cold.vo',
 seg=[kz('1b6e',2.6,3.55,1.25),kz('68f9',7.65,8.6,1.27),kf('982f',1.0,3.3,.95,None,W),kz('8de5',2.35,3.2,.92),kz('8de5',7.55,8.3,1.35),
  kz('8de5',10.4,11.1,.75),kz('3025',.5,1.25,.77),kz('3025',2.4,3.2,.75),kz('3025',6.2,7.0,.75),
  kf('1bd5',7.4,8.05,.95,None,W),kf('1bd5',8.05,8.62,.95,[(8.1,.62),(8.25,.6),(8.5,.5)],W),kf('1bd5',8.65,9.8,1.0,[(8.65,.52),(8.75,.56),(9.0,.5),(9.25,.63),(9.5,.45),(9.75,.48)],W),kf('1bd5',10.3,11.1,.95,[(10.3,.6),(10.5,.67),(10.75,.36),(11.0,.38)],W),kf('1bd5',11.1,12.2,1.45,[(11.1,.45),(11.25,.63),(11.5,.68),(11.65,.7),(11.8,.55)],W),kf('982f',8.9,9.9,1.0,None,W),kf('bdea',7.0,7.9,1.0,None,W),kf('caad',8.55,9.1,1.7,[(8.55,.46),(8.75,.53)],W)],
 kills=[(0,3.2),(1,8.07),(4,7.8),(5,10.77),(6,.87),(13,11.7)],flash_cuts=[0,4,5,6,13],
 dz_words=dict(KW,COLD='cyan_italic',ONE='yellow_shine',TWO='yellow_shine',THREE='yellow_shine',CLIMBS='aura_crimson_bevel',WIN='money_lime'),
 hook=['this new Roblox game','is actually COLD'],emoji='1f480',stake='sniping from a roof until someone climbs up')
# seven kills, every one on exactly 50 HP (read off the health bar); a slash takes 50, so one more hit ends it
CL['kr_intense']=dict(FULL,m=('eclipser',21.04),vo='kreek/clips/kr_intense.vo',
 seg=[kf('a640',.55,1.55,1.25),kf('8488',2.1,3.1,1.35),kf('caad',4.15,5.0,1.6,None,W),kf('5683',8.4,9.05,.9,[(8.4,.44),(8.7,.46),(9.0,.5)],W),kf('caad',10.68,10.98,.9,[(10.68,.52),(10.75,.55),(10.88,.62)],W),kf('6d8d',10.7,11.9,1.65,[(10.7,.72),(11.0,.62),(11.5,.6),(11.75,.72),(11.9,.68)]),
  kf('caad',5.0,5.6,.95,[(5.0,.62),(5.2,.55),(5.35,.5)],W),kf('caad',7.8,8.45,.8,None,W),kf('5683',7.05,7.75,.7,[(7.05,.38),(7.3,.5)],W),kf('5683',9.4,10.0,.8,None,W),kf('6d8d',2.75,3.3,.6),
  kf('c88d',.35,1.55,1.65,[(.35,.58),(.8,.52),(1.0,.68),(1.2,.66),(1.4,.48),(1.55,.55)]),kf('c88d',1.55,2.25,.7,[(1.55,.55),(1.8,.49),(2.2,.42)]),kf('c88d',2.75,3.4,.8,[(2.75,.62),(3.0,.4),(3.2,.55)]),kf('492d',2.0,2.9,1.1),kf('6eff',7.55,8.5,1.1,None,W),kf('13e1',10.72,11.15,1.35,[(10.72,.57),(10.94,.6),(11.15,.64)])],
 kills=[(6,5.3),(7,8.05),(8,7.4),(9,9.67),(10,3.0),(12,1.78),(13,2.98)],flash_cuts=[5,6,7,8,9,11,12],
 say=[(2,4.65,1.5,'*50 HP LEFT*','aura_crimson_bevel')],say_y=700,end_y=700,
 dz_words=dict(KW,INTENSE='yellow_shine',OUT='aura_crimson_bevel',ONE='yellow_shine',TWO='yellow_shine',THREE='yellow_shine',FOUR='yellow_shine',FIVE='yellow_shine',SIX='aura_crimson_bevel',SEVEN='aura_crimson_bevel'),
 hook=['this new Roblox game','is way too INTENSE'],emoji='1f633',stake='one more hit and he is out')
CAP=dict(dz_y=1065,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'])   # above the game's kill tag; pink is unreadable in the dark lobby
CL['kr_boys']['bar']=CL['kr_good']['bar']=CAP
# black-bar versions (user 2026-12-30: "for the cold and intense one can u add back the black bars"): same cut, framed for the 1080x1080 panel
def bars(n,cx={}):
    c=copy.deepcopy(CL[n]); c.pop('full')
    for i,s in enumerate(c['seg']):
        P=[x for _,x in (s['px'] or [(0,.5)])]; f=cx.get(i,(min(P)+max(P))/2)
        s.update(px=None,k='z' if s.get('zm') else 'l',cx=960 if s.get('zm') else round(min(1380,max(540,f*1920)))); s.pop('zm',None)
    c.update(say_y=560,end_y=560,bar=dict(CAP,build_up=False)); return c
CL['kr_cold_bars']=bars('kr_cold'); CL['kr_intense_bars']=bars('kr_intense')
# New Year set (user 2026-12-31): "one more" story in the black bars; the death is c674, the respawn card 15b0
CL['kr_again']=dict(m=('montagem-pegadora',17.1),mv=.2,gv=.4,drop=None,vo='kreek/clips/kr_again.vo',emo=[],
 seg=[c('f0fb',1.2,.92),c('95cc',7.2,.95),c('22e9',.95,.98),c('15c5',.45,.95),c('15c5',3.0,1.1),w('c674',.05,1.25),w('15b0',3.0,1.05),w('7bcd',4.2,.9),w('ab0c',2.3,.8),w('2e52',11.1,1.0),c('dc52',3.1,1.65,.75),c('492d',2.1,1.0),
  c('13e1',10.6,1.15),c('14f2',5.7,1.05),c('22e9',2.4,1.25),c('b655',5.0,1.4)],
 kills=[(1,7.75),(3,1.07),(4,3.73),(7,4.87),(8,2.8),(9,11.9),(10,4.13),(11,2.87)],flash_cuts=[2,4,6,7,8,9,11],
 say=[(15,5.02,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=620,
 dz_words=dict(KW,ADDICTING='yellow_shine',DIE='aura_crimson_bevel',MORE='yellow_shine',LAST='aura_crimson_bevel'),
 hook=['this new Roblox game','is way too ADDICTING'],emoji='1f62d',stake='why nobody can stop at one round',bar=dict(CAP,cap_off=[[15.95,99]]))
# "do you like..." opener (user 2027-01-01): footage no earlier clip used; 332c is a 1728x1080 recording (crop s)
ab.C['s']='1728:972:0:90'
CL['kr_reload']=dict(m=('spooky-phonk-fennecxx',.1),mv=.2,gv=.4,drop=None,vo='kreek/clips/kr_reload.vo',emo=[],
 seg=[c('332c',.2,1.0,1,960,'s'),c('5834',6.2,1.05),w('e710',6.9,1.05),c('b348',8.3,.95),w('c49d',3.3,.85),w('054d',.2,.9),w('470d',11.7,1.05),w('e09f',4.02,1.9),c('7e5a',1.15,1.5),w('054d',1.2,1.8),w('bc4d',7.7,1.2),w('55bc',6.6,1.15),w('5673',8.2,1.45),c('9ed5',7.6,1.5)],
 kills=[(0,.75),(3,9.0),(4,4.0),(7,5.1),(8,2.0),(9,2.45),(10,8.4),(11,7.4)],flash_cuts=[1,3,5,7,8,10],
 say=[(13,7.65,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=690,
 dz_words=dict(KW,RELOADING='aura_crimson_bevel',GUNS='yellow_shine',KNIVES='aura_crimson_bevel',SLASH='aura_crimson_bevel',THROW='cyan_italic',HEAD='yellow_shine',GONE='aura_crimson_bevel'),
 hook=['do you like FPS games','but HATE reloading?'],emoji='1f62d',stake='an FPS with no guns',bar=dict(CAP,cap_off=[[15.84,99]]))
# three tips (2027-01-02): opens on his own deaths; 50 and 999 are the damage numbers on screen, 904d is one hit of 50 and then a slash of 50
V=1.12   # voice tempo; times below are in the recording
def vt(x,a,t0,t1,s=1.0,cx=960,k='l',q=W): return sh(x,a,round(a+(t1-t0)/V*s,3),s,cx,k,0,q)
CL['kr_tips']=dict(m=('acido',20.0),mv=.2,gv=.4,drop=None,vo='kreek/clips/kr_tips.vo',emo=[],say=[],
 seg=[vt('4aae',1.45,0,1.4,q=None),vt('3e7e',7.35,1.4,2.44),vt('fc13',5.3,2.44,3.6),vt('904d',2.6,3.6,4.62,q=None),vt('f7a3',11.0,4.62,6.42,q=None),vt('904d',4.25,6.42,8.2,q=None),vt('6761',7.83,8.2,10.6),vt('3e7e',1.6,10.6,11.56),
  vt('b535',10.75,11.56,12.44),vt('a35c',8.2,12.44,13.34),vt('65d5',8.62,13.34,15.48,.6,960,'z'),vt('c256',0,15.48,16.3),vt('fe0e',.49,16.3,18.5),vt('fd31',6.9,18.5,19.7,q=None),vt('1c0c',7.0,19.7,20.85,q=None),vt('1ce9',7.3,20.85,22.05,q=None)],
 kills=[(0,2.2),(5,4.4),(5,5.68),(6,9.35),(7,1.83),(8,11.2),(9,8.6),(10,9.38),(12,1.65)],flash_cuts=[2,5,6,8,10,12],
 dz_words=dict(KW,DYING='aura_crimson_bevel',ONE='yellow_shine',TWO='yellow_shine',THREE='yellow_shine',FIFTY='aura_crimson_bevel',TWICE='aura_crimson_bevel',HEAD='aura_crimson_bevel',ROOF='cyan_italic'),
 hook=['why do you keep DYING','in this Roblox game?'],emoji='1f480',stake='three tips that stop the dying',bar=dict(CAP,build_up=False,cap_end=18.58))
TAG='#kniferivals #roblox #robloxpvp #knife'; URL='https://www.roblox.com/games/87547000027165/Knife-Rivals'
POST={'kr_tips':('3 tips so you stop dying in Knife Rivals 💀 which one did you not know?','why do u keep dying in this roblox game? 💀 3 tips, save this','Why You Keep DYING In This Roblox Game 💀 Knife Rivals','A slash takes 50, a thrown headshot is an instant kill, and the roof is your best friend.'),
'kr_reload':('do you like FPS games but hate reloading? 😭 Happy New Year! 🎆','do u like fps games but hate reloading? 😭 then try this roblox game. happy new year 🎆','Do You Like FPS Games But HATE Reloading? 😭 Knife Rivals','No guns. Just knives. Slash up close, throw from far. Happy New Year!'),
'kr_again':('this new Roblox game is way too addicting 😭 Happy New Year! 🎆','this new roblox game is way too addicting 😭 okay last one… happy new year 🎆','This New Roblox Game Is Way Too ADDICTING 😭 Knife Rivals','“Okay, last one.” It was not the last one. Happy New Year!'),
'kr_boys':('Roblox games to play with the boys 🔥','Roblox games to play with the boys 🔥','Roblox Games To Play With THE BOYS 🔥 Knife Rivals','1v1 your best friend, team up all the way to 4v4, or fight everyone in Deathmatch.'),
'kr_good':('this game is so good 🔥','nah this game is so good 🔥','This New Roblox Game Is SO GOOD 🔥 Knife Rivals','It plays like an FPS with only knives: slash up close, throw from range, and a headshot is an instant kill.'),
'kr_throw':('you can throw your knife across the whole map 😳','bro got them from across the MAP 😳','You Can THROW Your Knife Across The Map 😳 Knife Rivals','Every kill in this video is a thrown knife.'),
'kr_revenge':('they killed him in 7 seconds… so he came back for them 😡','7 seconds in and it was already PERSONAL 😡','He Got KILLED In 7 Seconds… Then This 😡 Knife Rivals','One Deathmatch, one rival, three kills back, and first place.'),
'kr_39':('5 minutes, 1 knife, and he got HOW many?? 💀','5 minutes and 1 knife… he got HOW many 💀','5 Minutes, 1 Knife… How Many KILLS? 💀 Knife Rivals','One full Deathmatch from the first kill to first place: 39 kills with a knife.'),
'kr_tuff':('this new Roblox game is tuff 🔥 wait for the purple screen','this new roblox game is tuff 🔥','This New Roblox Game Is TUFF 🔥 Knife Rivals','Gravestones, DELETED, black holes and a purple screen: these are the kill effects in Knife Rivals.'),
'kr_cold':('this new Roblox game is cold 💀 one of them climbed the roof for revenge','this new roblox game is actually cold 💀 wait till one of them climbs up 👀','This New Roblox Game Is COLD 💀 Knife Rivals','Throwing knives from the roof… until one of them climbs up for a duel.'),
'kr_intense':('this new Roblox game is way too intense 😳 7 kills on half health','this new roblox game is way too intense 😳 one more hit and it’s over 💀','This New Roblox Game Is Way Too INTENSE 😳 Knife Rivals','Seven kills on 50 HP, when one more hit would end it.'),
'kr_crate':('a 1.64% drop… and it actually dropped 😳','1.64% chance and it DROPPED 😳','This 1.64% Knife ACTUALLY Dropped 😳 Knife Rivals','Four crates, one Pearl Current (a 1.64% drop in the Advanced Crate), and the match played with it: 39 kills.'),
}
POST['kr_cold_bars']=POST['kr_cold']; POST['kr_intense_bars']=POST['kr_intense']
def postf(p):
    return dict(ig=f'{p[0]}\n\nKnife Rivals is out now 🔪 Search "Knife Rivals" on Roblox and play it free\n\n{TAG}',tt=f'{p[1]} Knife Rivals is out now, search it on Roblox and play it free 🔪 {TAG}',yt_title=p[2],
        yt_desc=f'{p[3]}\n\nKnife Rivals is out now. Search "Knife Rivals" on Roblox and play it free:\n{URL}\n\n{TAG}')
ab.CL,ab.POST,ab.TAG,ab.postf=CL,POST,TAG,postf
if __name__=='__main__':
    for n in sys.argv[1:] or CL: ab.build(n)
