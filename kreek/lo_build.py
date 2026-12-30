"""LOADOUT (BloxClips) clips, on the montage builder of aero_build.py. Usage: python3 kreek/lo_build.py [name ...], then prep_ae.py, bar_build.py, rend_split.sh.
Everything said or shown was read off the game: FIRST TO 40 (free for all), the play menu's 1v1 to 4v4 duels, and the killstreak names 3 ON A ROLL, 5 UNSTOPPABLE, 10 GOD-LIKE, 15 CHEATING, 20 STILL A GOD."""
import sys; sys.path.insert(0,'kreek')
import aero_build as ab
from aero_build import sh
ab.A='footage/lo/'; ab.FOOT='LOADOUT is out now! Join the Discord:\ndiscord.gg/xEZvqu5sxR'   # the invite code is case-sensitive: the foot font keeps the case
ab.C.update(t='2304:1296:0:0',q='2304:1296:0:0')   # t: keeps the score row and FIRST TO 40; q: same for the play menu, without the big punch-in
def c(x,a,d,s=1.0,cx=960,k='l'): return sh(x,a,round(a+d*s,3),s,cx,k)
KW={'LOADOUT':'money_lime','DISCORD':'cyan_italic'}
BAR=dict(dz_y=1390,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],foot_y=1545,build_up=False)   # captions under the game's own kill and streak pop-ups
VO=dict(mv=.2,gv=.4,drop=None,say=[],emo=[],bar=BAR)
CL={}
CL['lo_good']=dict(VO,m=('montagem-pegadora',17.1),vo='kreek/clips/lo_good.vo',
 seg=[c('467d',.5,1.45),c('8a5d',.4,1.4),c('5dd2',1.2,.95),c('2dd2',.3,.65),c('78a3',.2,1.3,1,960,'t'),c('e2fe',3.1,.85,1,760),c('917a',6.85,.92),c('419d',6.0,.55),c('94e6',1.6,1.72),
  c('974c',4.2,.7),c('a88e',4.3,1.95,.6,960,'q'),c('322e',12.7,1.2,.6,720),c('fd45',8.0,.9),c('7dc7',6.0,1.0),c('ec0b',6.0,1.0,1,760)],
 kills=[(0,1.0),(1,1.1),(4,.8),(6,7.42),(8,3.0),(12,8.5)],flash_cuts=[0,3,5,7,11],
 dz_words=dict(KW,GOOD='yellow_shine',FORTY='aura_crimson_bevel',KILLS='aura_crimson_bevel',SNIPE='cyan_italic',SPRAY='yellow_shine',KNIFE='aura_crimson_bevel'),
 hook=['this Roblox FPS game','is SO GOOD'],emoji='1f525',stake='why it is good: guns, knives, first to 40, duels')
# every killstreak name in order; the voice line lands on the pop-up
CL['lo_streak']=dict(VO,m=('midnight-club',2.5),vo='kreek/clips/lo_streak.vo',
 seg=[c('fd45',7.95,1.25),c('17b1',3.35,1.2),c('fbdb',5.5,1.45),c('9bcb',.55,2.65),c('5eed',9.6,1.9),c('0ce4',0,1.55),c('b3ab',3.0,2.35),c('78a3',0,2.08),c('9bcb',3.45,.92,.5,840),c('bb07',7.75,1.0),c('a3b9',3.6,2.0,.8,760)],
 kills=[(0,8.5),(2,5.75),(3,1.7),(4,10.2),(5,.5),(6,3.75),(7,.8)],flash_cuts=[1,2,3,4,5,6],
 dz_words=dict(KW,CHEATER='aura_crimson_bevel',CHEATING='aura_crimson_bevel',ROLL='yellow_shine',UNSTOPPABLE='yellow_shine',GOD='aura_crimson_bevel',FIVE='money_lime',TEN='money_lime',FIFTEEN='money_lime',TWENTY='money_lime',THREE='money_lime'),
 hook=['this FPS game is so good','it calls you a CHEATER'],emoji='1f480',stake='what the game calls you at 3, 5, 10, 15 and 20 kills')
# one weapon per line
CL['lo_guns']=dict(VO,m=('tak-tak',10.0),vo='kreek/clips/lo_guns.vo',
 seg=[c('411a',3.4,1.35),c('7dc7',6.0,1.35),c('467d',.4,1.85),c('3bb3',3.45,1.85),c('8a5d',.35,1.3),c('2d33',6.2,.9),c('cc57',8.0,1.0),c('419d',5.75,1.0),c('5e3c',.25,.95),c('fde5',1.2,1.15),c('5e3c',4.9,1.45),c('94e6',8.75,.9),
  c('441f',8.8,.9,.7,1380),c('0ce4',.2,1.0),c('78a3',.3,1.0),c('e2fe',3.2,1.0,1,760)],
 kills=[(2,1.0),(3,4.95),(4,1.1),(5,6.95),(11,9.4)],flash_cuts=[1,2,3,5,7,10],
 dz_words=dict(KW,UNDERRATED='yellow_shine',AK='aura_crimson_bevel',SCOUT='cyan_italic',HEADSHOTS='aura_crimson_bevel',SHOTGUN='yellow_shine',UZI='cyan_italic',GOLD='yellow_shine',PISTOL='yellow_shine',KNIFE='aura_crimson_bevel'),
 hook=['this Roblox FPS game','is so UNDERRATED'],emoji='1f633',stake='every weapon in one video')
TAG='#loadout #roblox #robloxfps #fps'; URL='https://www.roblox.com/games/133631737605854/LOADOUT'; DC='discord.gg/xEZvqu5sxR'
POST={
'lo_good':('this Roblox FPS game is so good 🔥','nah this roblox fps game is so good 🔥','This Roblox FPS Game Is SO GOOD 🔥 LOADOUT','Pick your guns, race to 40 kills, or duel from 1v1 up to 4v4.'),
'lo_streak':('this Roblox FPS game called him a CHEATER at 15 kills 💀','this roblox fps game calls you a CHEATER at 15 kills 💀 wait for 20','This Roblox FPS Game Calls You a CHEATER 💀 LOADOUT','On a roll, unstoppable, god-like, cheating… and at 20 kills, still a god.'),
'lo_guns':('this Roblox FPS game is so underrated 😳 which gun are you picking?','this roblox fps game is so underrated 😳 which gun are you picking?','This Roblox FPS Game Is So UNDERRATED 😳 LOADOUT','AK47, Scout, shotgun, UZI, Colt 45 and a knife, all in one video.'),
}
def postf(p):
    return dict(ig=f'{p[0]}\n\nLOADOUT is out now on Roblox 🎮 Join the Discord: {DC}\n\n{TAG}',tt=f'{p[1]} LOADOUT is out now on Roblox, join the Discord: {DC} {TAG}',yt_title=p[2],
        yt_desc=f'{p[3]}\n\nLOADOUT is out now on Roblox. Join the Discord: https://{DC}\nPlay: {URL}\n\n{TAG}')
ab.CL,ab.POST,ab.TAG,ab.postf=CL,POST,TAG,postf
if __name__=='__main__':
    for n in sys.argv[1:] or CL: ab.build(n)
