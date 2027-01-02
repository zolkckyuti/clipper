"""Dragon Egg Escape (BloxClips, Roblox) clips, full 9:16: two characters talk, in the style of the user's reference short (youtube CgNFvwPchD4).
The dialogue is cut from separate recordings into <name>.vo.mp3; segments below sit on those line times. Usage: python3 kreek/de_build.py [name ...]"""
import sys; sys.path.insert(0,'kreek')
import aero_build as ab
from aero_build import fs,FULL
ab.A='footage/de/'; ab.FOOT='Search DRAGON EGG ESCAPE on Roblox'
def v(x,a,t0,t1,s=1.0,zm=1.08,zy=0,px=.5): return dict(fs(x,a,round(a+(t1-t0)*s,3),t1-t0,[(0,px)]),zm=zm,zy=zy)   # source from a, shown t0..t1 at speed s; the default zoom drops the key hints at the bottom
def face(x,a,t0,t1,s=1.0,zm=1.6,zy=.8): return v(x,a,t0,t1,s,zm,zy)   # the player talking, menu buttons cropped off
def egg(a,t0,t1,s=1.0,zm=1.0,px=.515,zy=.4): return v('410a',a,t0,t1,s,zm,zy,px)   # the egg with eyes
W={'DRAGON':'money_lime','EGG':'yellow_shine','ESCAPE':'money_lime','GUARDIAN':'aura_crimson_bevel','ROBLOX':'money_lime','GIANT':'yellow_shine','BILLION':'yellow_shine','BACK':'aura_crimson_bevel','HATCH':'cyan_italic','STEAL':'aura_crimson_bevel'}
BAR=dict(dz_y=1290,foot_y=1560,hook_y=530)   # captions under the faces; the hook sits between the odds line and the game's own messages
CL={}
CL['de_egg']=dict(FULL,m=('amor-na-praia',13.45),vo='kreek/clips/de_egg.vo',
 seg=[face('0e52',3.82,0,1.43,.7,1.15,.9),egg(4.95,1.43,2.25),v('ddblur',0,2.25,3.61),egg(5.15,3.61,4.56,.75),v('6635',.6,4.56,5.78,1.1),v('0b64',5.5,5.78,6.78),v('69b2',1.0,6.78,7.5),v('fd3a',.9,7.5,8.1),
  v('2b81',1.9,8.1,8.9,1.1),v('2f25',2.9,8.9,9.69,1.5),egg(5.0,9.69,10.75,.8),v('96f5',9.3,10.75,11.6),v('9194',.9,11.6,12.4),egg(4.85,12.4,13.25,.5),egg(5.7,13.25,14.6,.58),v('410a',6.5,14.6,15.71,1.0,1.0,.4,.52),
  face('29e8',2.9,15.71,17.26),face('0e52',3.95,17.26,18.39,.7,1.15,.9)],
 kills=[(15,6.75)],flash_cuts=[0,4,6,8,12,14],
 bar=dict(BAR,pops=[[2.27,3.58,'de/art4.png',540,800,930]]),dz_words=W,
 hook=["you DON'T know this",'Roblox game yet?'],emoji='1f633',stake='a game you have not seen, explained to an egg')
CL['de_guard']=dict(FULL,m=('funk-sigilo',5.29),vo='kreek/clips/de_guard.vo',
 seg=[v('guard',0,0,.95,1,1.0,.5,.3),v('guard',2.0,.95,1.59,1,1.5,.4,.3),face('0e52',3.9,1.59,2.31,1,1.15,.9),v('guard',3.0,2.31,2.95,1,1.2,.5,.3),v('thief',.5,2.95,3.51,1,1.0,.5,.83),face('dd90',2.2,3.51,4.75),face('dd90',4.3,4.75,5.74,1,2.3,.68),
  v('9194',.3,5.74,7.02,.4),v('0b64',5.3,7.02,7.65),v('69b2',.3,7.65,8.2),v('69b2',.95,8.2,9.25),v('fd3a',.8,9.25,10.27),face('29e8',3.2,10.27,11.19,1,1.9,.72),v('e842',1.2,11.19,12.27,1.0,1.0),v('e842',3.0,12.27,13.74),v('e842',8.1,13.74,14.62,.9,1.0),
  v('guard',0,14.62,16.35,1,1.7,.4,.3),face('b654',3.6,16.35,17.39,1,1.6,.75),v('6635',1.0,17.39,18.51,1.1),v('thief',2.5,18.51,19.43,1,1.0,.5,.83)],
 kills=[(9,.4),(15,8.15)],flash_cuts=[0,3,6,9,10,13,15],
 bar=BAR,dz_words=W,hook=['what happens if you STEAL',"a guardian's egg?"],emoji='1f62d',stake='the guardian wakes up and the egg hatches')
TAG='#dragoneggescape #roblox #robloxgames #robloxfyp'
LINK='https://www.roblox.com/games/86451634890003/Dragon-Egg-Escape'
POST={'de_egg':("you don't know this Roblox game yet? 😳 wait for what the egg says 🥚","u don't know this game yet?? 😳 wait till the egg finds out 🥚","You DON'T Know This Roblox Game Yet?! 🥚 Dragon Egg Escape",'Ride a dragon, steal an egg, outrun the guardian and hatch it. Just do not tell the egg.'),
'de_guard':('I stole the GIANT egg and the guardian woke up 😭','who took his egg 😭 not me','I STOLE A Guardian\'s GIANT EGG 😭 Dragon Egg Escape Roblox','Fly in, grab the egg, race home while the guardian chases you, then hatch it.')}
def postf(p):
    return dict(ig=f'{p[0]}\n\nGame name: Dragon Egg Escape\nOut now, play it on Roblox 🐉\n\n{TAG}',tt=f'{p[1]} Game name: Dragon Egg Escape, out now, play it on Roblox 🐉 {TAG}',yt_title=p[2],yt_desc=f'{p[3]}\n\nGame name: Dragon Egg Escape\nOut now, play it on Roblox: {LINK}\n\n{TAG} #shorts')
ab.POST=POST; ab.postf=postf; ab.CL=CL
if __name__=='__main__':
    for n in sys.argv[1:] or CL: ab.build(n)
