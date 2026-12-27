"""Knife Rivals (BloxClips) clips, on the montage builder of aero_build.py. Usage: python3 kreek/kr_build.py [name ...], then prep_ae.py, bar_build.py, rend.sh.
Every number on screen was read off the game: 999 = headshot, the horizontal knife icon = thrown, 1.64 % = Pearl Current in the Advanced Crate, 39 kills at 0:03."""
import sys; sys.path.insert(0,'kreek')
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
CAP=dict(dz_y=1065,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'])   # above the game's kill tag; pink is unreadable in the dark lobby
CL['kr_boys']['bar']=CL['kr_good']['bar']=CAP
TAG='#kniferivals #roblox #robloxpvp #knife'; URL='https://www.roblox.com/games/87547000027165/Knife-Rivals'
POST={
'kr_boys':('Roblox games to play with the boys 🔥','Roblox games to play with the boys 🔥','Roblox Games To Play With THE BOYS 🔥 Knife Rivals','1v1 your best friend, team up all the way to 4v4, or fight everyone in Deathmatch.'),
'kr_good':('this game is so good 🔥','nah this game is so good 🔥','This New Roblox Game Is SO GOOD 🔥 Knife Rivals','It plays like an FPS with only knives: slash up close, throw from range, and a headshot is an instant kill.'),
'kr_throw':('you can throw your knife across the whole map 😳','bro got them from across the MAP 😳','You Can THROW Your Knife Across The Map 😳 Knife Rivals','Every kill in this video is a thrown knife.'),
'kr_revenge':('they killed him in 7 seconds… so he came back for them 😡','7 seconds in and it was already PERSONAL 😡','He Got KILLED In 7 Seconds… Then This 😡 Knife Rivals','One Deathmatch, one rival, three kills back, and first place.'),
'kr_39':('5 minutes, 1 knife, and he got HOW many?? 💀','5 minutes and 1 knife… he got HOW many 💀','5 Minutes, 1 Knife… How Many KILLS? 💀 Knife Rivals','One full Deathmatch from the first kill to first place: 39 kills with a knife.'),
'kr_crate':('a 1.64% drop… and it actually dropped 😳','1.64% chance and it DROPPED 😳','This 1.64% Knife ACTUALLY Dropped 😳 Knife Rivals','Four crates, one Pearl Current (a 1.64% drop in the Advanced Crate), and the match played with it: 39 kills.'),
}
def postf(p):
    return dict(ig=f'{p[0]}\n\nKnife Rivals is out now 🔪 Search "Knife Rivals" on Roblox and play it free\n\n{TAG}',tt=f'{p[1]} Knife Rivals is out now, search it on Roblox and play it free 🔪 {TAG}',yt_title=p[2],
        yt_desc=f'{p[3]}\n\nKnife Rivals is out now. Search "Knife Rivals" on Roblox and play it free:\n{URL}\n\n{TAG}')
ab.CL,ab.POST,ab.TAG,ab.postf=CL,POST,TAG,postf
if __name__=='__main__':
    for n in sys.argv[1:] or CL: ab.build(n)
