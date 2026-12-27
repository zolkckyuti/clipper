"""Anime Genesis (BloxClips) clips, bar layout, on the montage builder of aero_build.py. Usage: python3 kreek/ag_build.py [name ...], then prep_ae.py, bar_build.py, rend.sh.
Few voice lines (user: "minimal voice overs"): the take is cut into lines and each line is placed on its picture. The sneak-peek files end on
COMING SOON cards with old dates: never use those seconds, the game is out."""
import sys,json,subprocess; sys.path.insert(0,'kreek')
import aero_build as ab
from aero_build import sh
ab.A='footage/ag/'; ab.FOOT='Play ANIME GENESIS free on Roblox'
ab.C.update(ck='1440:810:300:220',fl='1440:810:390:200',cy='1440:810:480:130',md='1280:720:500:330',bm='1280:720:300:210',card='960:540:130:400',msg='1280:720:320:200',sg='1280:720:320:240')
def g(x,a,b,d,cx=960,k='h',vol=0): return sh(x,a,b,round((b-a)/d,4),cx,k,vol)
MUTE=-60   # the sneak peeks carry their own trailer music
CL={}
# every ultimate is the game's own sneak-peek or gameplay footage, names as the game shows them
CL['ag_ult']=dict(m=('funk-do-balkan',12.0),mv=.42,gv=.4,vo='kreek/clips/ag_ult.vo',tempo=1.1,
 lines=[(0,4.98,0),(5.15,6.3,11.6),(6.5,11.9,14.75)],
 seg=[g('e1d93',25.1,26.3,1.2,960,'h',MUTE),g('35fcd',4.1,5.15,1.1,800,'md',MUTE),g('42ef1',4.5,5.8,1.1,960,'bm',MUTE),g('c168e',4.85,6.1,1.1,960,'h',MUTE),
  g('a969f',3.9,6.6,1.7,800,'ck',MUTE),g('3e6aa',4.2,6.15,1.4,960,'fl',MUTE),g('8275b',9.3,11.2,1.3,960,'cy',MUTE),g('549dc',3.9,5.8,1.3),g('549dc',5.8,8.3,1.4),
  g('e1d93',21.9,23.8,1.6,960,'h',MUTE),g('e1d93',24.3,27.0,1.6,960,'h',MUTE),g('enda1',0,2.0,2.0,540),g('e9298',2.6,4.2,1.3),g('enda1',1.0,2.4,1.4,540)],
 kills=[(9,22.9),(10,25.3)],drop=(9,22.0),
 say=[(4,4.1,1.5,'*COOK FIGHTER*','yellow_shine'),(5,4.35,1.25,'*FLAME SWORDSMAN*','cyan_italic'),(6,9.45,1.15,'*CYBORG SHIPWRIGHT*','money_lime'),(7,4.0,2.5,'*SUN GOD*','yellow_shine'),(10,24.5,1.3,'*THIS ONE IS INSANE*','ending_gold_sweep')],
 say_y=560,ys={0:1250,1:1330,2:1330},end_y=560,emo=[(10,25.4,'1f631')],flash_cuts=[3,6,8,10],
 dz_words={'ULTIMATE':'aura_crimson_bevel','CRAZIEST':'yellow_shine','RED':'aura_crimson_bevel','HAIR':'aura_crimson_bevel','KING':'aura_crimson_bevel','ANIME':'money_lime','GENESIS':'money_lime','FREE':'money_lime'},
 bar=dict(silence_ok=[[4.3,11.7],[12.2,14.9]]),
 hook=['Every fighter has an ULTIMATE…','which one is the CRAZIEST?'],emoji='1f631',stake='the craziest ultimate')
# one account, read off its own HUD: level 4 pulls a COMMON (1 in 3), then a RARE (1 in 13), beats the Dragon Emperor at 12, gets Sun God (Secret), beats the Steam Titan at 18
CL['ag_titan']=dict(m=('spooky-phonk-fennecxx-spooky',0),mv=.42,gv=.45,vo='kreek/clips/ag_titan.vo',tempo=1.1,
 lines=[(0,3.42,0),(3.44,5.05,4.5),(5.1,6.76,8.1),(6.78,11.95,15.0)],
 seg=[g('549dc',10.4,11.8,1.35),g('8ec2e',4.0,5.95,1.75),g('4a587',3.8,5.7,1.4),g('cd615',1.2,2.7,1.3),g('8ff18',3.0,4.4,1.1),g('8ff18',4.4,5.8,1.2,1000,'msg'),
  g('fcfea',2.9,4.3,1.4,960,'card'),g('549dc',4.0,5.6,1.4),g('549dc',5.8,7.6,1.2),g('e9298',2.6,4.3,1.0),g('e9298',5.5,6.8,.9),g('e9298',8.0,9.4,1.2,880,'msg'),
  g('endic',0,2.0,2.0),g('c168e',4.85,6.05,1.2,960,'h',MUTE),g('enda4',0,1.4,1.4,540)],
 kills=[(4,3.6),(9,3.3),(10,6.2)],drop=None,
 say=[(2,4.5,1.0,'*A LITTLE BETTER*','cyan_italic'),(5,4.5,1.2,'*BOSS DOWN*','yellow_shine'),(11,8.2,1.1,'*TITAN DOWN*','ending_gold_sweep')],
 say_y=560,end_y=560,emo=[(8,6.2,'1f631')],flash_cuts=[0,3,6,9],
 dz_words={'TITAN':'aura_crimson_bevel','COMMON':'white_yellow_accent','SECRET':'aura_crimson_bevel','ANIME':'money_lime','GENESIS':'money_lime','FREE':'money_lime'},
 bar=dict(silence_ok=[[2.9,4.7],[5.7,8.3],[9.4,15.2]]),
 hook=['He pulled a COMMON fighter…','so how did he beat a TITAN?'],emoji='1f480',stake='a level 4 account against a titan')
for c in CL.values(): c['bar'].update(dz_y=1060,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'])
TAG='#animegenesis #roblox #anime #robloxanime'; URL='https://www.roblox.com/games/103850268574618/Anime-Genesis'
POST={
'ag_ult':('every fighter has their own ultimate… Red Hair King is INSANE 😱','Red Hair King ultimate is actually INSANE 😱','Every Fighter Has An ULTIMATE… Which Is Craziest? 😱 Anime Genesis','Cook Fighter, Flame Swordsman, Cyborg Shipwright, Sun God and Red Hair King: five fighters, five ultimates.'),
'ag_titan':('from a COMMON fighter to beating a TITAN 💀','he pulled a COMMON and still beat a TITAN 💀','He Pulled A COMMON… Then Beat A TITAN 💀 Anime Genesis','Level 4 with a Common fighter, then the Dragon Emperor, a Secret fighter and the Steam Titan.')}
def postf(p):   # the brief: the game link has to be in the caption (or bio) and in a pinned comment
    return dict(ig=f'{p[0]}\n\nAnime Genesis is out now on Roblox and free to play 🎮\nPlay it here: {URL}\n\n{TAG}',tt=f'{p[1]} Anime Genesis is out now on Roblox, free to play 🎮 {URL} {TAG}',
     yt_title=p[2],yt_desc=f'{p[3]}\n\nAnime Genesis is out now on Roblox and free to play:\n{URL}\n\n{TAG}')
def voice(n):
    c=CL[n]; W=json.load(open(f'.work/ag/vo/{n}.json')); t=c['tempo']; f='';out=[]
    for i,(a,b,o) in enumerate(c['lines']):
        f+=f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={t},afade=t=in:d=0.01,adelay={int(o*1000)}:all=1[l{i}];"
        out+=[[round(o+(x-a)/t,3),round(o+(y-a)/t,3),w] for x,y,w in W if a<=x<b]
    f+=''.join(f'[l{i}]' for i in range(len(c['lines'])))+f"amix=inputs={len(c['lines'])}:duration=longest:normalize=0[a]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'.work/ag/vo/{n}.mp3','-filter_complex',f,'-map','[a]','-b:a','192k',c['vo']+'.mp3'],check=True)
    json.dump(out,open(c['vo']+'.words.json','w')); print(n,'voice ends',out[-1][1])
ab.CL=CL; ab.POST=POST; ab.postf=postf
if __name__=='__main__':
    for n in sys.argv[1:] or CL: voice(n); ab.build(n)
