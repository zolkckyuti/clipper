"""Neon Arena (Roblox) showcase clips, full 9:16 with a voiceover, on the montage builder of aero_build.py.
Source: the user's DuelStory_clips.zip (finished clips in footage/show/). KO moments were read off the game's HUD. Usage: python3 kreek/na_build.py [name ...]"""
import glob,os,sys; sys.path.insert(0,'kreek')
import aero_build as ab
from aero_build import fs,FULL
ab.A='footage/show/'; ab.FOOT='Search NEON ARENA on Roblox'
for f in glob.glob('footage/show/[0-9]*_*.mp4'):   # short names: 21.mp4 -> 21_COLOSSUS_smash_run.mp4
    l=f'footage/show/{os.path.basename(f).split("_")[0]}.mp4'
    if not os.path.exists(l): os.symlink(os.path.basename(f),l)
CL={}
# voice line times in na_giant.vo.words.json; transform = 22 at 1.38, first KO = 20 at 5.4, double KO = 21 at 10.35, triple KO = 21 at 13.7, 360 headshot = 01 at 2.55, katana triple = 12b at 6.1
CL['na_giant']=dict(FULL,m=('acido-iii',64.1),vo='kreek/clips/na_giant.vo',
 seg=[fs('22',12.3,13.8,1.45),fs('22',5.5,7.2,1.8),fs('22',0,1.0,1.14),fs('22',.9,1.38,.95),fs('22',1.38,2.3,.9),fs('21',0,1.75,1.82),fs('20',4.1,4.95,.89),fs('20',4.95,5.4,.55),fs('20',5.4,6.2,.85),
  fs('21',10.2,11.05,.85),fs('21',13.2,14.3,1.15),fs('51',2.1,2.9,.75),fs('01',1.8,2.55,1.05),fs('01',2.55,3.2,.68),fs('12b',5.15,6.1,.92),fs('12b',6.1,6.85,.65),fs('22',6.0,6.6,.55),fs('64',5.35,5.79,.92,[(5.35,.15),(5.55,.175),(5.79,.24)]),fs('15',7.3,8.8,1.5)],
 kills=[(4,1.4),(8,5.42),(9,10.35),(10,13.7),(13,2.57),(15,6.12)],drop=(4,1.38),flash_cuts=[3,7,8,9,12,14],
 dz_words={'GIANT':'aura_crimson_bevel','TINY':'money_lime','SLAM':'aura_crimson_bevel','DOUBLE':'yellow_shine','TRIPLE':'aura_crimson_bevel','HEADSHOT':'aura_crimson_bevel','KATANA':'cyan_italic','NEON':'money_lime','ARENA':'money_lime'},
 hook=['What happens if you become','a GIANT in this Roblox game?'],emoji='1f631',stake='turning into a giant')
# New Year set (user 2026-12-31): weapons, night rift and meteor, each named in the HUD; ends on the greeting
CL['na_crazy']=dict(FULL,m=('funk-do-balkan',12.0),vo='kreek/clips/na_crazy.vo',
 seg=[fs('15',1.95,2.9,.95),fs('02',1.0,1.95,.95),fs('30',8.3,9.2,.95),fs('10',2.1,3.1,.75),fs('10',9.1,9.8,.65),fs('16',1.95,2.75,.6),fs('16',6.0,6.75,.6),fs('15',4.5,5.4,.8),fs('15',7.75,8.6,.85),fs('30',.2,1.8,1.5),
  fs('32',.2,1.25,1.5),fs('32',1.25,2.6,1.05),fs('31',4.1,4.9,.85),fs('11',.9,1.75,.75),fs('14',6.95,7.75,.7),fs('30',3.25,4.9,1.65)],
 bar=dict(cap_off=[[13.2,99]]),kills=[(1,1.75),(3,2.7),(4,9.45),(5,2.5),(6,6.45),(8,8.2),(11,2.2)],flash_cuts=[2,4,6,8,10],
 say=[(15,3.28,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],
 dz_words={'CRAZIER':'yellow_shine','SHOTGUN':'yellow_shine','MINIGUN':'yellow_shine','MEGA':'aura_crimson_bevel','CANNON':'aura_crimson_bevel','NIGHT':'cyan_italic','METEOR':'aura_crimson_bevel','NEON':'money_lime','ARENA':'money_lime'},
 hook=['this Roblox game just keeps','getting CRAZIER'],emoji='1f633',stake='what the next weapon is')
# "do you like..." opener (user 2027-01-01): the weapon skins (names from the clip files) and a real crate pull, Galaxy Brain, MYTHIC on screen
CL['na_skins']=dict(FULL,m=('montagem-alquimia',3.92),vo='kreek/clips/na_skins.vo',
 seg=[fs('51',.6,1.6,1.0),fs('53',3.0,3.95,.95),fs('56',3.0,4.0,1.0),fs('54',.3,1.0,.7),fs('58',.5,1.2,.7),fs('51',3.1,4.15,1.05),fs('52',.5,1.65,1.15),fs('53',.4,1.5,1.1),fs('57',.5,1.55,1.05),fs('59',0,.95,.95),fs('59',3.2,4.05,.85),
  fs('60',1.5,4.5,1.33),fs('60',4.52,5.3,.8),fs('13',1.0,1.8,.8),fs('05',1.0,1.8,.8),fs('61',4.9,5.55,.65),fs('52',3.0,3.65,.65),fs('42',.6,2.2,1.6)],
 bar=dict(cap_off=[[15.5,99]],hook_y=330,dz_y=1330,foot_y=1517),kills=[(1,3.3),(10,3.4),(12,4.56)],flash_cuts=[0,2,4,6,8,11],
 say=[(17,.65,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],
 dz_words={'CRAZY':'yellow_shine','SKINS':'yellow_shine','VOID':'cyan_italic','DRAGON':'cyan_italic','TOXIC':'money_lime','DRIP':'money_lime','INFERNO':'yellow_shine','STORMCALLER':'cyan_italic','SERAPH':'yellow_shine','MYTHIC':'yellow_shine','NEON':'money_lime','ARENA':'money_lime'},
 hook=['do you like SHOOTER games','with CRAZY gun skins?'],emoji='1f92f',stake='which skin is the craziest')
# the flow meter (2027-01-02): every number is read off one run (65), x1 to x45 in 30 seconds; the question near the end is over another run (40)
def vt(x,a,t0,t1,s=1.0,**k): return dict(fs(x,a,round(a+(t1-t0)/1.12*s,3),(t1-t0)/1.12,[(0,.535)]),**k)   # .535: keeps the flow number in the frame
CL['na_flow']=dict(FULL,m=('tipo-insta-buzeira',20.0),vo='kreek/clips/na_flow.vo',
 seg=[vt('65',17.5,0,1.3,1.1),vt('40',4.0,1.3,2.6,1.1),vt('65',1.9,2.6,3.8,zm=2.0,zy=.9,px=[(0,.575)]),vt('65',2.95,3.8,5.0),vt('65',.8,5.0,5.7),vt('65',2.85,5.7,6.5),vt('65',7.95,6.5,7.36),vt('65',3.6,7.36,9.1),vt('65',5.3,9.1,10.06),vt('65',13.4,10.06,11.1),vt('65',14.8,11.1,12.5),
  vt('65',17.6,12.5,13.54),vt('65',21.0,13.54,15.48),vt('65',24.8,15.48,16.12),vt('65',29.6,16.12,17.5),vt('40',24.0,17.5,19.08),vt('41',7.0,19.08,20.3),vt('64',4.2,20.3,21.6)],
 bar=dict(dz_y=1190,foot_y=1345),kills=[(8,5.95),(9,13.7),(11,18.0),(14,30.0)],flash_cuts=[1,4,5,6,8,9,11,13],
 dz_words={'FAST':'yellow_shine','FLOW':'cyan_italic','DASH':'cyan_italic','SLIDE':'cyan_italic','TEN':'money_lime','TWENTY':'yellow_shine','THIRTY':'yellow_shine','FORTY':'aura_crimson_bevel','FIVE':'aura_crimson_bevel','NEON':'money_lime','ARENA':'money_lime'},
 hook=['how FAST can you go','in this Roblox game?'],emoji='1f633',stake='how high the flow number gets')
TAG='#roblox #robloxfps #neonarena #robloxgames'
POST={'na_flow':('how fast can you go in this Roblox game? 😳 x45 flow without stopping','how fast can u go in this roblox game? 😳 he hit x45 and never stopped moving','How FAST Can You Go In This Roblox Game? 😳 Neon Arena','Dash, wall run, slide, repeat. One run from x1 to x45 flow.'),
'na_skins':('do you like shooter games with crazy gun skins? 🤯 Happy New Year! 🎆','do u like shooter games with CRAZY gun skins? 🤯 which one are u picking? happy new year 🎆','Do You Like Shooters With CRAZY Gun Skins? 🤯 Neon Arena','Void Dragon, Toxic Drip, Inferno, Stormcaller, Seraph and a Mythic from a crate. Happy New Year!'),
'na_crazy':('this Roblox game just keeps getting crazier 😳 Happy New Year! 🎆','nah this roblox game keeps getting crazier 😳 happy new year 🎆','This Roblox Game Keeps Getting CRAZIER 😳 Neon Arena','Shotgun, minigun, mega cannon, night rifts and meteors. Happy New Year!'),
'na_giant':('you can turn into a GIANT in this Roblox game 😱','bro just turned into a GIANT 😱','You Can Turn Into a GIANT in This Roblox Game 😱 Neon Arena','Turn into the Colossus and smash everyone, hit 360 headshots, or slice through the arena with a katana.')}
def postf(p):
    return dict(ig=f'{p[0]}\n\nGame name: Neon Arena\nSearch it on Roblox 🎮\n\n{TAG}',tt=f'{p[1]} Game name: Neon Arena, search it on Roblox 🎮 {TAG}',yt_title=p[2],yt_desc=f'{p[3]}\n\nGame name: Neon Arena\nSearch it on Roblox.\n\n{TAG} #shorts')
ab.POST=POST; ab.postf=postf; ab.CL=CL
if __name__=='__main__':
    for n in sys.argv[1:] or CL: ab.build(n)
