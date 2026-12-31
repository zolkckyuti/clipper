"""BOXABL (ClipFarm) clips from the approved videos: real speech lines, own picture or b-roll on top. Usage: python3 kreek/bx_build.py [name ...],
then prep_ae.py, bar_build.py, rend.sh. A line = (video, start of first word, start of last word, [shots]); a shot = (seconds or None for the rest,
video or None for the line's own picture, start, speed, x centre)."""
import json,re,subprocess,sys,glob
F='footage/boxabl/'
WD={}
for p in glob.glob('.work/bx/w_*.json')+glob.glob(F+'w_*.json'):
    WD.setdefault(p.split('/')[-1].split('_')[1],[]).extend(json.load(open(p)))
FIX={'boxable':'BOXABL','Boxable':'BOXABL','I':'I','120':'20','Boxabl':'BOXABL'}
O=lambda d=None,cx=960:(d,None,0,1,cx)
CL={
'bx_night':dict(music='blue-yung-kai',gain=.05,hook=['He slept in the same tiny house','ELON MUSK owns… is it that small??'],emoji='1f633',stake='Elon Musk tiny house',lines=[
  ('hotel',0.0,1.96,[(.8,None,0,1,960),O()]),
  ('hotel',58.54,58.8,[O()]),
  ('hotel',60.02,63.68,[(2.0,'hotel',59.65,1,960),O()]),
  ('hotel',72.04,72.38,[O()]),
  ('hotel',73.44,73.8,[O()]),
  ('hotel',85.68,86.28,[O()]),
  ('hotel',97.06,100.24,[(1.4,None,0,1,960),(None,'hotel',54.2,1,960)]),
  ('hotel',567.12,569.7,[(1.3,'hotel',5.0,.8,960),(None,'hotel',5.9,.75,960)]),
  ('hotel',572.54,574.0,[(None,'hotel',572.62,1,960)])],
 say=[(7,0.05,1.2,'*THE WHOLE HOUSE*','yellow_shine')],emo={'FIREPLACE.':'1f525','SPACIOUS.':'1f92f'},acc=['ELON','MUSK','SPACIOUS.'],end='*IT ONLY LOOKS SMALL*'),
'bx_beams':dict(music='versatile',gain=.07,hook=['Why does a TINY home need','6 giant STEEL BEAMS??'],emoji='1f633',stake='6 steel beams',lines=[
  ('inside',307.9,310.1,[(1.2,'inside',291.8,1,960),O(None,1100)]),
  ('inside',297.74,304.28,[(2.0,None,0,1,900),(1.9,'inside',335.6,.9,960),(1.7,'inside',776.25,1,1200),(None,'inside',790.56,1,1200)]),
  ('inside',330.84,333.36,[(1.0,None,0,1,960),(None,'top/07',0.05,.9,540)]),
  ('inside',335.7,336.58,[(None,'inside',633.25,1.4,960)]),
  ('inside',371.12,373.12,[(1.1,'top/07',1.7,.9,540),(None,'top/07',2.95,.9,540)]),
  ('inside',377.3,378.12,[(None,'inside',605.75,1,1000)])],
 say=[(3,0.05,1.0,'*THEY ARE HINGES*','money_lime')],emo={'OVERKILL.':'1f92f','HUNDREDS':'1f631'},acc=['SIX','STEEL','FOLDING','HUNDREDS'],end='*YOUR HOUSE MOVES WITH YOU*'),
'bx_kitchen':dict(music='amor-na-praia',gain=.06,hook=['There is a FULL kitchen','inside this BOX… how??'],emoji='1f633',stake='a full house in one box',lines=[
  ('inside',605.78,609.8,[(1.7,'inside',634.7,1,960),O(None,1000)]),
  ('inside',630.74,631.04,[O()]),
  ('inside',645.3,647.04,[(1.3,'top/07',.05,.85,540),(None,'top/07',1.7,1.3,540)]),
  ('inside',811.66,814.14,[(1.0,None,0,1,960),(None,'inside',811.6,1,960)]),
  ('inside',823.8,826.48,[(1.4,'inside',824.2,1,960),(None,'inside',831.6,1,900)]),
  ('inside',898.06,898.74,[(None,'inside',896.5,1,960)]),
  ('inside',764.3,766.78,[(1.1,None,0,1,800),(None,'inside',763.2,1,960)])],
 say=[(1,0.05,1.0,'*UNBOXING A HOUSE*','money_lime')],emo={'KITCHEN':'1f92f'},acc=['KITCHEN','BATHROOM.','UNFOLDS.','SMALL'],end='*ALL FROM ONE BOX*'),
'bx_three':dict(music='joyful-chess',gain=.07,hook=['What happens if you stick','3 TINY homes together??'],emoji='1f633',stake='3 tiny homes together',foot='BOXABL foldable homes',lines=[
  ('ep6',405.26,409.66,[(1.03,'ep6',73.5,.8,900),(.7,'ep6',9.0,1,1150),(.7,'ep6',10.0,1,1000),(.7,'ep6',11.0,.7,1000),(None,'ep6',71.2,.9,960)]),
  ('ep6',413.02,414.42,[(.95,'tour24',188.4,1,1280),(None,'tour24',116.75,.8,1050)]),
  ('ep6',419.48,424.18,[(1.7,None,0,1,1000),(1.7,'ep6',75.0,1,1000),(.7,'ep6',81.6,1,1250),(None,'ep6',83.25,.6,800)]),
  ('ep6',427.76,430.2,[(1.2,None,0,1,1330),(None,'ep6',68.4,1,1380)]),
  ('ep6',441.44,442.96,[(1.4,None,0,1,1080),(None,'ep6',445.95,.8,960)]),
  ('ep6',444.08,445.02,[(None,'ep6',447.9,1.35,960)])],
 say=[(2,3.5,1.5,'*ONE BOX, TWO ROOMS*','money_lime')],emo={'MODULES':'1f633','MANSION,':'1f92f'},acc=['THREE','TOGETHER.','KITCHEN','BEDROOMS.','MANSION,','MANSION.'],end='*NOT SO TINY ANYMORE*'),
'bx_edc':dict(music='midnight-club',gain=.06,hook=['How did they get REAL HOUSES','into a music festival??'],emoji='1f633',stake='real houses inside a music festival',lines=[
  ('tour24',7.24,8.14,[(.8,'top/edc',1.2,1,540),(None,'top/edc',3.2,.8,540)]),
  ('tour24',10.72,12.44,[(1.0,'top/edc',5.7,1,540),(None,'top/edc',3.98,.5,540)]),
  ('tour24',77.82,80.92,[(1.2,'top/edc',16.2,1,540),(1.2,'top/edc',17.46,.75,540),(None,'top/edc',15.25,.6,540)]),
  ('tour24',144.92,146.46,[O()]),
  ('tour24',105.1,106.24,[(None,'top/edc',18.42,.5,540)]),
  ('tour24',226.36,226.78,[(None,'top/edc',11.7,.7,540)]),
  ('ep6',257.86,259.72,[O(None,1050)]),
  ('ep6',265.0,266.08,[(None,'top/edc',9.45,1.3,540)]),
  ('tour24',52.06,52.72,[(None,'top/edc',20.5,1,540)])],
 say=[(7,0.1,1.3,'*IT UNFOLDS*','money_lime')],emo={'SHOWER,':'1f92f','THIS.':'1f631'},acc=['BED.','SHOWER,','FRIDGE.','PACKS'],end='*CAMPING IN A HOUSE*'),
'bx_minute':dict(music='eclipser',gain=.06,hook=['A CAR gets built every MINUTE…','so why not a HOUSE??'],emoji='1f633',stake='a house built as fast as a car',foot='Inside the BOXABL factory',lines=[
  ('ep6',30.14,33.02,[(1.1,'ep6',35.7,.9,760),(1.0,None,0,1,960),(None,'inside',470.0,1,1150)]),
  ('ep6',33.88,35.26,[(.9,None,0,1,1060),(None,'ep6',37.0,.9,1100)]),
  ('inside',457.98,460.08,[(1.2,None,0,1,1250),(None,'inside',175.5,1,1000)]),
  ('inside',469.92,470.86,[(None,'inside',465.6,1,960)]),
  ('inside',471.84,474.4,[(.8,'inside',170.2,1,800),(1.5,'top/07',.05,1.1,540),(None,'ep6',47.2,1,1050)]),
  ('inside',477.62,480.24,[(1.1,'ep6',24.0,1,520),(1.1,'inside',159.4,1,900),(None,'ep6',10.0,1,1000)]),
  ('inside',481.04,482.7,[(1.3,None,0,1,1200),(None,'ep6',57.8,.6,1000)])],
 say=[(2,1.6,1.0,'*THE FIRST HOUSE*','money_lime')],emo={'HOUSING?':'1f633','WEEKS':'1f62d','90':'1f92f'},acc=['CAR','MINUTE','HOUSING?','WEEKS','90','15'],end='*THE GOAL: 15 MINUTES*'),
'bx_press':dict(music='montagem-alquimia',gain=.06,hook=['They CRUSH these walls with','250,000 POUNDS… but why??'],emoji='1f633',stake='250,000 pounds on a wall',foot='BOXABL foldable homes',lines=[
  ('inside',221.3,224.78,[(1.1,None,0,1,1000),(1.1,'inside',223.2,1,760),(None,'inside',213.12,1,1180)]),
  ('inside',218.1,220.6,[(1.2,'inside',252.0,1,1100),(None,'inside',215.86,1,1100)]),
  ('inside',406.42,409.06,[(1.3,None,0,1,560),(None,'inside',396.6,1,900)]),
  ('inside',226.86,230.04,[(1.2,'top/07',2.95,.9,540),(None,'inside',780.4,1,1250)]),
  ('inside',230.4,233.14,[(1.3,'inside',885.7,1,800),(None,'inside',790.45,.6,1150)])],
 say=[(1,0.05,1.0,'*INSIDE THE WALL*','money_lime')],emo={'HOT':'1f525','NASTY,':'1f922','POUNDS':'1f92f','THERMOS':'1f62e'},acc=['250','POUNDS','NASTY,','THERMOS','IGLOO'],end='*YOU LIVE IN A THERMOS*'),
 'bx_elon':dict(music='lose-you-adturnup',gain=.06,hook=['Elon Musk owns this FOLDING house','so who actually SLEEPS in it??'],emoji='1f633',stake='Elon Musk folding house',foot='BOXABL foldable homes',lines=[
  ('elon-clip',9.1,12.84,[(1.35,'elon-clip',9.32,.8,1240),(1.2,'elon-deliver',2.2,1,1000),(None,'elon-deliver',12.3,1.5,960)]),
  ('elon-clip',60.74,61.56,[(None,'elon-deliver',14.6,1.5,960)]),
  ('elon-clip',63.14,63.72,[(None,'elon-clip',63.33,.81,1240)]),
  ('elon-clip',68.66,69.68,[(None,'elon-deliver',19.0,.7,960)]),
  ('elon-guest',0.0,2.44,[(1.95,None,0,1,540),(None,'elon-guest',2.0,1,540)]),
  ('elon-hot',1.76,6.2,[(1.5,None,0,1,540),(1.2,'elon-deliver',32.0,1,960),(1.0,'elon-deliver',35.0,1,960),(None,'elon-deliver',20.6,.6,960)])],
 say=[(3,0.05,1.2,'*WAIT… WHAT??*','money_lime')],emo={'PROTOTYPE':'1f680','STAY':'1f92f'},acc=['PROTOTYPE','GUEST','HOUSE.','FRIEND'],end='*ELON\'S GUEST HOUSE*'),
 'bx_secret':dict(music='sigilo',gain=.06,hook=['FaZe Rug asked who owns this','TOP SECRET folding house… who is it??'],emoji='1f440',stake='top secret house owner',foot='BOXABL foldable homes',lines=[
  ('rug13',8.6,10.6,[(1.25,None,0,1,900),(None,'ep6',37.0,.8,1150)]),
  ('rug13',11.7,14.44,[(1.6,None,0,1,740),(None,None,0,1,840)]),
  ('sh23',8.98,10.14,[(None,'top/07',.05,1.3,540)]),
  ('sh23',11.62,16.3,[(1.5,None,0,1,0),(1.2,'elon-deliver',0.2,1,700),(1.3,'inside',127.1,1,960),(None,'ep6',24.2,1,520)]),
  ('rug13',15.62,16.76,[(.72,'rug13',15.95,.7,1000),(None,'elon-hot',3.0,1,540)]),
  ('rug13',17.22,18.58,[(.75,'elon-deliver',14.6,1.6,960),(None,'elon-deliver',20.6,.6,960)])],
 say=[(3,1.9,1.4,'*HE IS JOKING… RIGHT??*','money_lime')],emo={'TOP-SECRET':'1f440','BEAM':'1f480','MUSK.':'1f680'},acc=['TOP','TOP-SECRET','NDA.','LASER','ELON','MUSK.'],end='*SECRET OWNER: ELON*'),
'bx_malone':dict(music='taktak',gain=.06,hook=['Post Malone says this house is SO COOL','but it arrives in a BOX??'],emoji='1f633',stake='Post Malone house in a box',foot='BOXABL foldable homes',lines=[
  ('malone',0.0,1.76,[(1.1,None,0,1,540),(None,'inside',790.45,.8,1150)]),
  ('malone',2.38,4.74,[(1.6,'malone',2.8,.71,540),(None,'ep6',37.0,.6,1150)]),
  ('sh43',2.0,6.96,[(1.35,'ep6',54.0,1,620),(1.3,'top/07',.05,1.25,540),(1.3,'top/07',1.7,.95,540),(None,'top/07',2.95,.9,540)]),
  ('tour24',78.88,80.92,[(1.1,'inside',896.3,1,960),(None,'inside',812.5,.55,960)]),
  ('malone',5.42,6.68,[(.85,'malone',5.62,1,540),(None,'inside',790.45,.6,1150)])],
 say=[(2,1.45,1.2,'*UNBOXING A HOME*','money_lime')],emo={'COOL.':'1f525','AMAZON.':'1f602','HOUR.':'1f92f'},acc=['COOL.','AMAZON.','DELIVERED,','HOUR.'],end='*SO COOL*'),
 # voiceover (voice E, kreek/clips/bx_box.vo.mp3; footage/boxabl/vobox.mp4 is that audio on black) over the brand's film of the delivery to SpaceX
 'bx_box':dict(music='uranium',gain=.06,hook=['Elon Musk got this GIANT BOX','at SpaceX… what is inside??'],emoji='1f633',stake='giant box delivered to SpaceX',foot='BOXABL foldable homes',lines=[
  ('vobox',0.172,3.6,[(.7,'elon-guest',0.0,1,540),(1.5,'elon-deliver',2.95,.9,980),(None,'elon-deliver',0.0,.9,760)]),
  ('vobox',4.267,4.833,[(None,'elon-deliver',10.6,1.2,900)]),
  ('vobox',5.627,8.133,[(1.3,'elon-deliver',13.0,.75,900),(None,'elon-deliver',14.0,.6,760)]),
  ('vobox',10.381,11.4,[(.95,'elon-deliver',16.35,1.7,800),(None,'elon-deliver',20.6,.8,960)]),
  ('vobox',12.333,14.3,[(.47,'elon-deliver',32.0,1,700),(1.05,'elon-deliver',34.2,.7,900),(None,'elon-deliver',35.0,1,560)]),
  ('elon-clip',9.1,10.2,[(None,'elon-clip',9.32,.82,1240)]),
  ('rug13',20.06,22.88,[(1.5,None,0,1,1030),(None,'elon-deliver',21.7,.6,960)])],
 say=[(3,0.05,1.2,'*IT WAS A HOUSE*','money_lime')],emo={'INSIDE?':'1f440','FLOOR.':'1f92f','BED.':'1f631'},acc=['ROCKET!','FLOOR.','HOUSE!','BED.','BACKYARD'],end='*IN ELON\'S BACKYARD*'),
}
POST={
'bx_night':('he slept in the same tiny house model Elon Musk owns 😳 the BOXABL Casita looks small from outside… then you see the inside @boxabl #Boxabl #TinyHome #FoldableHome',
  'is the tiny house Elon Musk owns really that small?? 😳 BOXABL Casita @boxabl #Boxabl #TinyHome #FoldableHome','He Slept in the Same Tiny House ELON MUSK Owns… 😳 #shorts',
  'Airrack stayed the night in a BOXABL Casita, the same foldable tiny home model Elon Musk confirmed he owns: queen-size bed, full-size kitchen and a surprisingly spacious bathroom. @boxabl'),
'bx_beams':('why would a tiny home need 6 giant steel beams?? 😳 because the BOXABL Casita FOLDS @boxabl #Boxabl #FoldableHome #TinyHome',
  'a tiny home with 6 giant steel beams… here’s why 😳 BOXABL Casita @boxabl #Boxabl #FoldableHome #TinyHome','Why Does This Tiny Home Need 6 STEEL BEAMS?? 😳 #shorts',
  'Every BOXABL Casita hides six steel beams that work as hinges, so the whole house can fold up, ship and unfold again. From Enes Yilmazer’s BOXABL factory tour. @boxabl'),
'bx_kitchen':('there’s a full kitchen AND bathroom packed inside this box 😳 watch the BOXABL Casita unfold into a whole home @boxabl #Boxabl #FoldableHome #TinyHome',
  'this box has a whole kitchen inside 😳 BOXABL Casita @boxabl #Boxabl #FoldableHome #TinyHome','There’s a FULL Kitchen Inside This Box… How?? 😳 #shorts',
  'The BOXABL Casita ships folded up, then unfolds into a home with a full-size kitchen, bathroom and queen bed. From Enes Yilmazer’s BOXABL tour. @boxabl'),
'bx_three':('they stuck 3 tiny homes together… and it stopped being tiny 😳 the BOXABL Casita clicks together like building blocks @boxabl #Boxabl #FoldableHome #TinyHome',
  'what happens if you stick 3 tiny homes together?? 😳 BOXABL foldable homes @boxabl #Boxabl #FoldableHome #TinyHome','They Stuck 3 TINY Homes Together… 😳 #shorts',
  'BOXABL took three of its 20 by 20 foldable room modules and joined them into one bigger home: living room, kitchen, two extra bedrooms and a patio. From BOXABL’s own factory update. @boxabl'),
'bx_edc':('how did they get REAL HOUSES into a music festival?? 😳 the BOXABL Casita shows up folded, then opens into a whole home @boxabl #Boxabl #FoldableHome #TinyHome',
  'real houses at a music festival?? 😳 BOXABL Casitas show up folded in a box @boxabl #Boxabl #FoldableHome #TinyHome','How Did They Get REAL HOUSES Into a Music Festival?? 😳 #shorts',
  'BOXABL Casitas at Camp EDC: queen-size bed, eight foot tall shower, washer dryer and a full-size fridge, in a home that arrives folded and opens up on site. @boxabl'),
'bx_minute':('a car gets built every minute… so why not a house?? 😳 BOXABL builds the foldable Casita in a factory, and the goal is one home every 15 minutes @boxabl #Boxabl #FoldableHome #TinyHome',
  'the first house took 3 weeks… the goal is 15 MINUTES 😳 BOXABL foldable homes @boxabl #Boxabl #FoldableHome #TinyHome','A Car Gets Built Every MINUTE… So Why Not a HOUSE?? 😳 #shorts',
  'Inside the BOXABL factory: the first Casita took about three weeks to make. At full production the plan is a foldable home every 90 minutes, and one day every 15. From BOXABL’s factory update and Enes Yilmazer’s factory tour (the numbers are the ones spoken in the tour). @boxabl'),
'bx_press':('they crush these walls with 250,000 POUNDS of pressure 😳 so living in a BOXABL home is basically living in a thermos @boxabl #Boxabl #FoldableHome #TinyHome',
  'why do they crush the walls with 250,000 pounds?? 😳 BOXABL foldable homes @boxabl #Boxabl #FoldableHome #TinyHome','They Crush These Walls With 250,000 POUNDS… Why?? 😳 #shorts',
  'Inside the BOXABL factory: steel, concrete and insulation get pressed together with about 250,000 pounds of pressure, then become the walls of a foldable home. The tour guide compares it to living in a thermos. From Enes Yilmazer’s BOXABL factory tour. @boxabl'),
'bx_elon':('Elon Musk owns a BOXABL home but he doesn’t even stay in it 😳 it’s his GUEST house @boxabl #Boxabl #ElonMusk #FoldableHome',
  'who actually sleeps in Elon Musk’s folding house?? 😳 BOXABL Casita @boxabl #Boxabl #ElonMusk #FoldableHome','Elon Musk Owns This FOLDING House… So Who Sleeps in It?? 😳 #shorts',
  'Elon Musk says he has a prototype BOXABL in South Texas, but he doesn’t stay in it: he uses it as his guest house. With BOXABL’s own footage of the delivery and the unfold. Interview: Full Send Podcast. @boxabl'),
'bx_secret':('FaZe Rug asked about the TOP SECRET owner of this folding house… and it was Elon Musk 😳 BOXABL had to keep it quiet @boxabl #Boxabl #FaZeRug #FoldableHome',
  'this folding house had a TOP SECRET owner 😳 FaZe Rug got the answer @boxabl #Boxabl #FaZeRug #FoldableHome','FaZe Rug Asked Who Owns This TOP SECRET House… 😳 #shorts',
  'For a while BOXABL could not say who bought one of its early foldable homes. On FaZe Rug’s factory tour they finally tell the story: the top-secret owner was Elon Musk. (The laser beam part is a joke.) @boxabl'),
'bx_malone':('Post Malone: “those BOXABL houses are so cool” 😳 it shows up folded, then opens into a whole home @boxabl #Boxabl #PostMalone #FoldableHome',
  'Post Malone thinks this house is so cool… and it comes in a BOX 😳 @boxabl #Boxabl #PostMalone #FoldableHome','Post Malone Says This House Is SO COOL… and It Comes in a BOX 😳 #shorts',
  'Post Malone and friends talk about BOXABL’s foldable homes: delivered, unpacked and unfolded on site, with a full kitchen and a queen-size bed inside the Casita. @boxabl'),
'bx_box':('this GIANT BOX showed up at SpaceX for Elon Musk… then it unfolded into a whole house 😳 BOXABL foldable homes @boxabl #Boxabl #ElonMusk #FoldableHome',
  'what was inside the giant box Elon Musk got at SpaceX?? 😳 wait for the wall… BOXABL @boxabl #Boxabl #ElonMusk #FoldableHome','Elon Musk Got This GIANT BOX at SpaceX… What’s Inside?? 😳 #shorts',
  'A BOXABL home arrives at SpaceX in South Texas folded inside a box, then unfolds into a whole house with a kitchen, full-size fridge and bed. Elon Musk says he owns a BOXABL, and the founder tells FaZe Rug where it stands now. With BOXABL’s own delivery footage. Interview: Full Send Podcast. @boxabl'),
}
def build(n):
    c=CL[n]; T=0; vf=[]; inp=[]; words=[]; cuts=[]; af=[]; st=[]; k=0
    for s,a,z,shots in c['lines']:
        W=sorted({(x[0],x[1],x[2]) for x in WD[s] if a-.015<=x[0]<=z+.015}); assert W,(s,a)
        W=[x for i,x in enumerate(W) if i==0 or not (x[2]==W[i-1][2] and x[0]-W[i-1][0]<.3)]   # overlapping transcripts
        w2=[]
        for x in W:   # whisper splits I-beams and full-size at the hyphen
            if x[2].startswith('-') and w2: w2[-1]=(w2[-1][0],x[1],w2[-1][2]+x[2])
            else: w2.append(x)
        W=w2; last=(s,a,z,shots)==c['lines'][-1]
        if last: W[-1]=(*W[-1][:2],W[-1][2].rstrip(',.')+'.')
        a0=round(max(a-.06,0),3); nx=min([x[0] for x in WD[s] if x[0]>z+.2],default=1e9); e=round(W[-1][1]+min(.14,max(.02,nx-W[-1][1])),3); sp0=round(e-a0,3); d=round(round((sp0+(.4 if last else 0))*30)/30,4); st.append(T)
        if W[-1][2][-1].isalnum() and W[-1][2]!='article': W[-1]=(*W[-1][:2],W[-1][2]+'.')   # a line end closes its caption
        W=[x for i,x in enumerate(W) if not (x[2]=='a' and i+1<len(W) and W[i+1][2]=='250')]   # misheard 'about a 250'
        for x in W: words.append([round(T+x[0]-a0,3),round(T+x[1]-a0,3),re.sub('(?i)boxab(le|l)','BOXABL',FIX.get(x[2],x[2]))])
        inp+=['-ss',str(a0),'-t',str(sp0),'-i',F+s+'.mp4']; af.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={sp0-.06:.3f}:d=0.06,apad,atrim=0:{d}[a{len(st)}]"); k+=1
        p=0.
        for i,(sd,v,t,sp,cx) in enumerate(shots):
            q=round(d-p,4) if sd is None or i==len(shots)-1 else round(round(min(sd,d-p)*30)/30,4)
            v,t,sp=(v,t,sp) if v else (s,a0+p,1)
            inp+=['-ss',f'{t:.3f}','-t',f'{q*sp+.3:.3f}','-i',F+v+'.mp4']
            crop=f'crop=810:810:{min(918,max(0,cx-405))}:52,scale=1080:1080:flags=lanczos' if v.startswith('rug') else 'crop=250:250:235:322,scale=1080:1080:flags=lanczos' if v=='sh23' else 'crop=1080:1080:0:0' if v=='malone' else 'crop=1080:1080:0:450' if v.startswith('top/') else 'crop=1080:1080:0:300' if v in ('elon-guest','elon-hot') else f'scale=1920:1080,crop=1080:1080:{min(840,max(0,cx-540))}:0'
            vf.append(f"[{k}:v]{crop},setsar=1,setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={round(q*30)},setpts=PTS-STARTPTS[v{len(vf)+1}]"); k+=1
            if T+p>0: cuts.append(round(T+p,3))
            p=round(p+q,4)
        T=round(T+d,4)
    fc=';'.join(vf+af)+';'+''.join(f'[v{i+1}]' for i in range(len(vf)))+f'concat=n={len(vf)}:v=1:a=0[v];'+''.join(f'[a{i+1}]' for i in range(len(af)))+f'concat=n={len(af)}:v=0:a=1[a]'
    out=f'{F}{n}_mix.mkv'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le',out],check=True)
    json.dump(words,open(f'{F}{n}_mix.words.json','w'))
    pu=[]; m=[1.05,1.13,1.04,1.1]; t=.5; i=0
    while t<T-.3: pu.append([round(t,2),m[i%4]]); t+=.95; i+=1
    L=c['lines']; ec=words[-1][0]
    bar=dict(text='dz',dz_y=1180,build_up=True,dz_cycle=['yellow_shine','cyan_italic','white_yellow_accent'],music=c['music'],music_gain=c['gain'],cam=[[0,540,540,1.0,'cut']],punch=pu,cuts=cuts,
        hook=c['hook'],emoji=c['emoji'],hook_stake=c['stake'],foot=c.get('foot','The BOXABL Casita'),accent=c['acc'],emoji_words=c['emo'],pop_words=c.get('pops',{}),flash=[[round(x,2),'#ffffff'] for x in st[2:-1:3]],wflash=[round(st[-1],2)],
        sfx=[[round(st[c['say'][0][0]]+c['say'][0][1],2),'sfx/bass-boosted-vine-boom.mp3',.2]],
        callouts=[[round(st[i]+o,2),round(st[i]+o+d,2),x,y,560] for i,o,d,x,y in c['say']],
        endcard=dict(t=round(ec,2),words=[[c['end'].strip('*').split()[-1],'green']],text=c['end'],style='ending_gold_sweep',y=640))
    p=POST[n]; tag='\n\n#Boxabl #FoldableHome #TinyHome #shorts'
    json.dump(dict(fix={},merge=[],sharpen=True,cc_fallback='poori_cc1',fps=30,name=n,src=out,words=[f'{F}{n}_mix.words.json'],ae_cc=['PERFECT_CC',.45],pieces=[['clip',0,T]],cut_ok=[0,T],bar=bar,
        post=dict(ig=p[0],tt=p[1],yt_title=p[2],yt_desc=p[3]+tag)),open(f'kreek/clips/{n}.ae.json','w'),indent=1,ensure_ascii=False)
    print(n,T,'cuts',cuts,' '.join(w[2] for w in words))
if __name__=='__main__':
    for n in sys.argv[1:] or CL: build(n)
