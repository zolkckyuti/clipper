"""LOADOUT (BloxClips) clips, on the montage builder of aero_build.py. Usage: python3 kreek/lo_build.py [name ...], then prep_ae.py, bar_build.py, rend_split.sh.
Everything said or shown was read off the game: FIRST TO 40 (free for all), the play menu's 1v1 to 4v4 duels, and the killstreak names 3 ON A ROLL, 5 UNSTOPPABLE, 10 GOD-LIKE, 15 CHEATING, 20 STILL A GOD."""
import sys; sys.path.insert(0,'kreek')
import aero_build as ab
from aero_build import sh
ab.A='footage/lo/'; ab.FOOT='LOADOUT is out now on Roblox\nJoin: discord.gg/xEZvqu5sxR'   # the invite code is case-sensitive: the foot font keeps the case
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
# New Year set (user 2026-12-31). lo_race: one free for all to 40, every number read off its scoreboard (4, 11, 16, 24 with the next best on 3, 39, GAME OVER). lo_scout: kills the game itself labels HEADSHOT
ab.C.update(b='1760:990:272:0')   # the score row, close up
CL['lo_race']=dict(dict(VO,bar=dict(BAR,cap_off=[[17.45,99]])),m=('vem-pere-reka',21.3),vo='kreek/clips/lo_race.vo',
 seg=[c('2496',5.5,1.2),c('2e6c',2.7,1.2),c('9b67',6.5,1.4,1,960,'t'),c('ba46',10.6,1.05,1,960,'t'),c('f522',0,1.85,1,960,'t'),c('419d',10.95,.87,1,960,'t'),c('f2c5',10.4,.95,1,960,'t'),c('f2c5',11.35,1.5,1,960,'b'),c('2496',2.95,1.4),
  c('f7bb',.35,.85,1,960,'t'),c('f873',6.85,.73,1,960,'t'),c('f873',7.6,.9,1,960,'t'),c('9b67',9.3,.85),c('2496',7.8,.95),c('f522',11.5,.9),c('419d',5.8,.9),c('ec0b',6.0,1.1,1,760)],
 kills=[(0,5.95),(4,.05),(6,10.65),(9,.5),(10,7.45)],flash_cuts=[1,3,5,6,8,10],
 say=[(16,6.02,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=600,
 dz_words=dict(KW,PEAK='yellow_shine',FORTY='aura_crimson_bevel',FOUR='money_lime',ELEVEN='money_lime',UNSTOPPABLE='aura_crimson_bevel',SIXTEEN='money_lime',TWENTYFOUR='money_lime',THREE='aura_crimson_bevel',KNIFE='aura_crimson_bevel',GAME='yellow_shine',OVER='yellow_shine'),
 hook=['first to 40 KILLS wins…','can you do it?'],emoji='1f480',stake='a whole match, from 4 kills to 40')
CL['lo_scout']=dict(dict(VO,bar=dict(BAR,cap_off=[[15.7,99]])),m=('blue-yung-kai',60.0),vo='kreek/clips/lo_scout.vo',
 seg=[c('2ea7',2.45,1.3),c('c9df',5.35,1.35),c('50d4',2.2,1.2),c('322e',10.2,1.85),c('6dc4',13.75,1.4),c('fb65',7.05,2.1),c('3bb3',4.6,.75),c('917a',7.2,1.65),c('a353',8.2,1.0),c('2ea7',6.8,1.0),c('4bd8',9.2,1.05),c('322e',3.2,1.05),c('a3b9',3.6,1.4,.8,760)],
 kills=[(1,6.4),(3,11.32),(4,14.45),(5,8.42),(6,4.95),(7,7.6)],flash_cuts=[1,2,3,4,5,6],
 say=[(12,3.62,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=600,
 dz_words=dict(KW,SNIPER='cyan_italic',SATISFYING='yellow_shine',HEADSHOT='aura_crimson_bevel',FIVE='money_lime',UNSTOPPABLE='yellow_shine'),
 hook=['the SNIPER in this FPS game','is so SATISFYING'],emoji='1f92f',stake='headshots at every range')
# "do you like..." openers (user 2027-01-01). lo_lobby: calm lobby against the match; lo_shotgun: three shotgun kills, each read off the kill feed
ab.C.update(u='1880:1058:212:70')   # the lobby without its button bar: captions sit there
CL['lo_lobby']=dict(dict(VO,bar=dict(BAR,cap_off=[[16.5,99]])),m=('montagem-uranium',9.06),vo='kreek/clips/lo_lobby.vo',
 seg=[c('e9c6',1.15,1.05),c('32d5',5.5,1.05),c('8132',7.6,1.1),c('a00c',.95,.95),c('8132',2.6,.95),c('a893',1.3,1.35,1,960,'u'),c('44c5',2.2,.87,1,960,'u'),c('b3ef',1.5,.5,1,960,'u'),c('4768',6.9,.53,1,960,'u'),c('0d55',1.5,1.15,1,960,'u'),c('a893',2.4,1.38,1,960,'u'),
  c('8132',8.1,.8),c('e9c6',3.0,.82),c('6fcf',5.6,.95),c('5d03',12.9,1.05),c('8132',10.1,1.0),c('e9c6',8.2,1.0),c('4768',9.0,1.4,1,960,'u')],
 kills=[(3,1.1),(4,3.1),(14,13.15)],flash_cuts=[0,2,4,10,11,13],
 say=[(17,9.05,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=1330,
 dz_words=dict(KW,FPS='yellow_shine',ROBLOX='cyan_italic',LOBBY='cyan_italic',WEAPONS='yellow_shine',CRATES='cyan_italic',PLAY='money_lime',THIS='aura_crimson_bevel'),
 hook=['do you like FPS SHOOTER','games and ROBLOX?'],emoji='1f440',stake='the calm lobby, then the match')
CL['lo_shotgun']=dict(dict(VO,bar=dict(BAR,cap_off=[[16.05,99]])),m=('funk-abnormal',18.42),vo='kreek/clips/lo_shotgun.vo',
 seg=[c('7670',8.0,.9),c('706c',9.95,.85),c('7670',9.5,.85),c('706c',6.6,1.1),c('706c',8.8,1.05),c('1bd2',1.6,1.55),c('b0ff',9.48,1.75),c('7670',10.1,1.95),c('b0ff',11.23,1.85),c('706c',12.6,1.05),c('7670',7.0,1.05),
  c('b0ff',7.6,1.1),c('1bd2',.3,1.05),c('b3ef',3.9,1.5,1,960,'u')],
 kills=[(5,2.55),(6,10.5),(7,11.25)],flash_cuts=[0,2,4,5,6,8],
 say=[(13,3.95,99,'*HAPPY NEW YEAR*','ending_gold_sweep')],end_y=1330,
 dz_words=dict(KW,SHOTGUNS='yellow_shine',GONE='aura_crimson_bevel',RELOAD='yellow_shine'),
 hook=['do you like SHOTGUNS','in FPS games?'],emoji='1f525',stake='three shotgun kills in a row')
# knife against guns (2027-01-02): real knife kills, and the CHEATING pop-up (15 killstreak) the game gives on the last one (9690 10.5)
V=1.1   # voice tempo; times below are in the recording
def vt(x,a,t0,t1,s=1.0,cx=960,k='l'): return sh(x,a,round(a+(t1-t0)/V*s,3),s,cx,k)
CL['lo_knife']=dict(VO,m=('eclipser',21.04),vo='kreek/clips/lo_knife.vo',
 seg=[vt('9690',.95,0,1.48),vt('7fad',12.4,1.48,2.28),vt('2496',1.9,2.28,3.4),vt('7fad',9.5,3.4,4.34),vt('7fad',10.5,4.34,5.48),vt('94e6',5.0,5.48,6.92),vt('94e6',2.95,6.92,7.84),vt('94e6',9.35,7.84,8.44),vt('9690',5.9,8.44,10.6),
  vt('2496',5.95,10.6,11.32),vt('9690',9.07,11.32,12.85),vt('9690',10.46,12.85,14.3,.4),vt('2496',8.3,14.3,15.72),vt('9690',3.3,15.72,16.9),vt('94e6',8.5,16.9,17.9),vt('a99d',6.9,17.9,20.12),vt('da3e',13.4,20.12,21.35)],
 kills=[(6,3.2),(7,9.7),(9,6.2),(11,10.5)],flash_cuts=[1,3,5,6,8,10],
 dz_words=dict(KW,GUN='yellow_shine',KNIFE='aura_crimson_bevel',ONE='yellow_shine',TWO='yellow_shine',THREE='yellow_shine',CHEATING='aura_crimson_bevel',FIFTEEN='money_lime',GUNFIGHT='yellow_shine'),
 hook=['what happens if you bring','a KNIFE to a GUNFIGHT?'],emoji='1f480',stake='one knife against a lobby full of guns')
TAG='#loadout #roblox #robloxfps #fps'; URL='https://www.roblox.com/games/133631737605854/LOADOUT'; DC='discord.gg/xEZvqu5sxR'
POST={'lo_knife':('he brought a KNIFE to a gunfight 💀 and the game called it CHEATING','bro brought a knife to a gunfight 💀 wait for what the game calls him','He Brought a KNIFE to a GUNFIGHT 💀 LOADOUT Roblox','Everyone has a gun. He has a knife, and a 15 kill streak.'),
'lo_lobby':('do you like FPS shooter games and Roblox? 👀 Happy New Year! 🎆','do u like fps shooter games and roblox? 👀 then u need to see this. happy new year 🎆','Do You Like FPS Games And ROBLOX? 👀 LOADOUT','The lobby looks chill. Then you hit play. Happy New Year!'),
'lo_shotgun':('do you like shotguns in FPS games? 💥 Happy New Year! 🎆','do u like shotguns in fps games? 💥 then this roblox game is for u. happy new year 🎆','Do You Like SHOTGUNS In FPS Games? 💥 LOADOUT Roblox','Up close, on the stairs, running at you: gone. Just don’t forget to reload. Happy New Year!'),
'lo_race':('first to 40 kills wins… and nobody else had more than 5 💀 Happy New Year! 🎆','first to 40 kills wins… can you do it? 💀 happy new year 🎆','First to 40 KILLS Wins… Can You Do It? 💀 LOADOUT','One full free for all, from 4 kills to the winning 40th. Happy New Year!'),
'lo_scout':('the sniper in this Roblox FPS game is so satisfying 🤯 Happy New Year! 🎆','the sniper in this roblox fps game is SO satisfying 🤯 happy new year 🎆','The SNIPER in This Roblox FPS Is So SATISFYING 🤯 LOADOUT','Far away, running, or staring right at you: headshot. Happy New Year!'),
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
