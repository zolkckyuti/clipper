import {Composition} from 'remotion';
import {LieShort, LIE_MS} from './blocky/LieShort';
import {GravityShort, GRAVITY_MS} from './blocky/GravityShort';
import {RainShort, RAIN_MS} from './blocky/RainShort';
import {KreekV2, KREEK_V2} from './kreek/KreekV2';
import {KitschStory, KITSCH_STORY_S} from './kitsch/KitschStory';
import {KitschStory3, K3S} from './kitsch/KitschStory3';
import {KitschMeme, MEME, memeDur} from './kitsch/KitschMeme';
import {BybClip, BYB} from './byb/BybClip';
import {TrevClip, TREV} from './byb/TrevClip';
import {AEClip, AECLIPS} from './byb/AEClip';
import {PodClip, PODS} from './byb/PodClip';
import {CapTest} from './xs/CapTest';
import {BarClip} from './bar/BarClip';
import {DzTest} from './dz/DzTest';
import {SplitClip} from './split/SplitClip';
import {SPLITS} from './split/registry';
import {BARS} from './bar/registry';
import {BoFit, BOFIT} from './kreek/BoFit';
import {WowClip, WOW, wowDur} from './wow/WowClip';
import {CARD_OUT_MS, CardPull} from './CardPull';
import {SRC as POD_SRC} from './activePod';
import {FPS, OUT_MS, ShortEdit} from './ShortEdit';
import {MG_FPS, MG_OUT_MS, MotionPod} from './MotionPod';
import {E2_FPS, E2_OUT_MS, Edit2} from './Edit2';
import {CV_FPS, CV_OUT_MS, E2Coverage} from './E2Coverage';
import {E3_FPS, E3_OUT_MS, E3Ant} from './E3Ant';
import {E3_CLIPS} from './e3/clips';
import {RigTest} from './zack/RigTest';
import {GoatExplainer, GOATX_MS} from './zack/GoatExplainer';
import {NewsGoat, NEWSGOAT_MS} from './news/NewsGoat';
import {Redeem29, RED29_MS} from './clipper/Redeem29';
import {GumShort, GUM_MS} from './inside/GumShort';
import {FlyShort, FLY_MS} from './inside/FlyShort';
import {WingTest} from './inside/WingTest';
import {DogTest} from './dogs/DogTest';
import {JawTest} from './dogs/JawTest';
import {PoseTest} from './dogs/PoseTest';
import {DogsShort, DogsStills, DOGS_MS} from './dogs/DogsShort';
import {SpitShort, SpitStills, SPIT_MS} from './inside/SpitShort';
import {HalfOpen, HALF_OPEN_S} from './stick/HalfOpen';
import {Paper3, PAPER3_S} from './stick3/Paper3';
import {SpiderThumb} from './stick/SpiderThumb';
import {SpeedThumb} from './stick/SpeedThumb';
import {EenBanner} from './stick/EenBanner';
import {EenPfp, PFP_LOOKS} from './stick/EenPfp';
import {SpiderTest, SPIDER_TEST_S} from './stick4/SpiderTest';
import {Spider02, SPIDER02_S} from './stick4/Spider02';
import {Spider03, SPIDER03_S} from './stick4/Spider03';
import {Spider04, SPIDER04_S} from './stick4/Spider04';
import {Spider07, SPIDER07_S} from './stick4/Spider07';
import {Spider08, SPIDER08_S} from './stick4/Spider08';
import {Spider11, SPIDER11_S} from './stick4/Spider11';
import {Spider10, SPIDER10_S} from './stick4/Spider10';
import {Spider06, SPIDER06_S} from './stick4/Spider06';
import {Spider05, SPIDER05_S} from './stick4/Spider05';
import {Speed01, SPEED01_S} from './stick4/Speed01';
import {Speed02, SPEED02_S} from './stick4/Speed02';
import {Speed03, SPEED03_S} from './stick4/Speed03';
import {Speed04, SPEED04_S} from './stick4/Speed04';
import {Speed05, SPEED05_S} from './stick4/Speed05';
import {Speed06, SPEED06_S} from './stick4/Speed06';
import {Speed07, SPEED07_S} from './stick4/Speed07';
import {Speed08, SPEED08_S} from './stick4/Speed08';
import {Speed09, SPEED09_S} from './stick4/Speed09';
import {Speed10, SPEED10_S} from './stick4/Speed10';
import {Speed11, SPEED11_S} from './stick4/Speed11';
import {Speed12, SPEED12_S} from './stick4/Speed12';
import {Spider12, SPIDER12_S} from './stick4/Spider12';
import {Spider09, SPIDER09_S} from './stick4/Spider09';
import {HalfFast, HALF_FAST_S} from './stick/HalfFast';
import {Max2Test} from './inside/Max2Test';
import {RoadsterShort, RoadsterStills, ROADSTER_MS} from './inside/RoadsterShort';
import {GLASS_MEMORY_MS, GlassMemory} from './glass/memory';

export const RemotionRoot = () => (
  <>
  <Composition id="KitschStory" component={KitschStory} defaultProps={{music: true}} durationInFrames={Math.round(KITSCH_STORY_S * 30)} fps={30} width={1080} height={1920} />
  <Composition id="KitschStoryNoMusic" component={KitschStory} defaultProps={{music: false}} durationInFrames={Math.round(KITSCH_STORY_S * 30)} fps={30} width={1080} height={1920} />
  {Object.keys(BYB).flatMap((k) => [true, false].map((m) => <Composition key={'b' + k + m} id={`Byb-${k.replace('byb_', '')}${m ? '' : '-nomusic'}`} component={BybClip} defaultProps={{clip: k, music: m}}
    durationInFrames={Math.round(BYB[k].dur * 60)} fps={60} width={1080} height={1920} />))}
  {Object.keys(WOW).map((k) => <Composition key={'wow' + k} id={`Wow-${k}`} component={WowClip} defaultProps={{clip: k}} durationInFrames={Math.round(wowDur(k) * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(BOFIT).map((k) => <Composition key={'bf' + k} id={`BoFit-${k.replace(/_/g, '-')}`} component={BoFit} defaultProps={{clip: k}} durationInFrames={Math.round(BOFIT[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(BARS).map((k) => <Composition key={'bar' + k} id={`Bar-${k.replace(/_/g, '-')}`} component={BarClip} defaultProps={{clip: k}} durationInFrames={Math.round(BARS[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(SPLITS).map((k) => <Composition key={'split' + k} id={`Split-${k.replace(/_/g, '-')}`} component={SplitClip} defaultProps={{clip: k}} durationInFrames={Math.round(SPLITS[k].dur * 60)} fps={60} width={1080} height={SPLITS[k].layout === 'split34' ? 1440 : 1920} />)}
  <Composition id="DZ-Test" component={DzTest} durationInFrames={300} fps={60} width={2160} height={1840} />
  <Composition id="XS-CapTest" component={CapTest} durationInFrames={540} fps={60} width={1080} height={1920} />
  {Object.keys(PODS).map((k) => <Composition key={'pod' + k} id={`Pod-${k.replace(/_/g, '-')}`} component={PodClip} defaultProps={{clip: k}} durationInFrames={Math.round(PODS[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(AECLIPS).map((k) => <Composition key={'ae' + k} id={`AE-${k.replace(/_/g, '-')}`} component={AEClip} defaultProps={{clip: k}} durationInFrames={Math.round(AECLIPS[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(TREV).map((k) => <Composition key={'t' + k} id={`Trev-${k.replace('tl_', '').replace(/_/g, '-')}`} component={TrevClip} defaultProps={{clip: k}}
    durationInFrames={Math.round(TREV[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  {Object.keys(MEME).flatMap((k) => [true, false].map((m) => <Composition key={'m' + k + m} id={`KitschMeme-${k}${m ? '' : '-nomusic'}`} component={KitschMeme} defaultProps={{clip: k, music: m}}
    durationInFrames={Math.round(memeDur(MEME[k]) * 30)} fps={30} width={1080} height={1920} />))}
  {Object.keys(K3S).flatMap((k) => [true, false].map((m) => <Composition key={k + m} id={`Kitsch3-${k}${m ? '' : '-nomusic'}`} component={KitschStory3} defaultProps={{clip: k, music: m}}
    durationInFrames={Math.round(K3S[k].dur * 30)} fps={30} width={1080} height={1920} />))}
  {Object.keys(KREEK_V2).map((k) => <Composition key={k} id={`KreekV2-${k.replace(/_/g, '-')}`} component={KreekV2} defaultProps={{clip: k}} durationInFrames={Math.round(KREEK_V2[k].dur * 60)} fps={60} width={1080} height={1920} />)}
  <Composition id="BlockyRain" component={RainShort} durationInFrames={Math.ceil(RAIN_MS / 1000 * 30)} fps={30} width={1080} height={1920} />
  <Composition id="BlockyGravity" component={GravityShort} durationInFrames={Math.ceil(GRAVITY_MS / 1000 * 30)} fps={30} width={1080} height={1920} />
  <Composition id="BlockyLie" component={LieShort} durationInFrames={Math.ceil(LIE_MS / 1000 * 30)} fps={30} width={1080} height={1920} />
  <Composition
    id="ShortEdit"
    component={ShortEdit}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((OUT_MS / 1000) * FPS)}
    defaultProps={{src: POD_SRC}}
  />
  <Composition
    id="CardPull"
    component={CardPull}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((CARD_OUT_MS / 1000) * FPS)}
  />
  <Composition
    id="MotionPod"
    component={MotionPod}
    fps={MG_FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((MG_OUT_MS / 1000) * MG_FPS)}
  />
  <Composition
    id="Edit2"
    component={Edit2}
    fps={E2_FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((E2_OUT_MS / 1000) * E2_FPS)}
  />
  <Composition
    id="E2Coverage"
    component={E2Coverage}
    fps={CV_FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((CV_OUT_MS / 1000) * CV_FPS)}
  />
  <Composition
    id="E3Ant"
    component={E3Ant}
    fps={E3_FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round((E3_OUT_MS / 1000) * E3_FPS)}
  />
  <Composition id="GlassMemory" component={GlassMemory} fps={30} width={1080} height={1920} durationInFrames={Math.round((GLASS_MEMORY_MS / 1000) * 30)} />
  <Composition id="RigTest" component={RigTest} fps={30} width={1080} height={1920} durationInFrames={30} />
  <Composition id="DogTest" component={DogTest} fps={30} width={1920} height={1080} durationInFrames={300} />
  <Composition id="JawTest" component={JawTest} fps={30} width={1920} height={1080} durationInFrames={2} />
  <Composition id="PoseTest" component={PoseTest} fps={30} width={1080} height={1080} durationInFrames={8} />
  <Composition id="DogsShort" component={DogsShort} fps={30} width={1080} height={1920} durationInFrames={Math.ceil((DOGS_MS / 1000) * 30)} />
  <Composition id="DogsStills" component={DogsStills} fps={30} width={1080} height={1920} durationInFrames={21} />
  <Composition id="SpitShort" component={SpitShort} fps={30} width={1080} height={1920} durationInFrames={Math.ceil((SPIT_MS / 1000) * 30)} />
  <Composition id="SpitStills" component={SpitStills} fps={30} width={1080} height={1920} durationInFrames={14} />
  <Composition id="HalfOpen" component={HalfOpen} fps={30} width={1920} height={1080} durationInFrames={Math.round(HALF_OPEN_S * 30)} />
  <Composition id="Paper3" component={Paper3} fps={30} width={1920} height={1080} durationInFrames={Math.round(PAPER3_S * 30)} />
  <Composition id="SpiderThumb" component={SpiderThumb} fps={30} width={1280} height={720} durationInFrames={2} />
  <Composition id="SpeedThumb" component={SpeedThumb} fps={30} width={1280} height={720} durationInFrames={2} />
  <Composition id="EenBanner" component={EenBanner} fps={30} width={2560} height={1440} durationInFrames={2} />
  <Composition id="EenPfp" component={EenPfp} fps={30} width={1024} height={1024} durationInFrames={PFP_LOOKS} />
  <Composition id="SpiderTest" component={SpiderTest} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER_TEST_S * 30)} />
  <Composition id="Spider02" component={Spider02} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER02_S * 30)} />
  <Composition id="Spider03" component={Spider03} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER03_S * 30)} />
  <Composition id="Spider04" component={Spider04} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER04_S * 30)} />
  <Composition id="Spider07" component={Spider07} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER07_S * 30)} />
  <Composition id="Spider08" component={Spider08} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER08_S * 30)} />
  <Composition id="Spider11" component={Spider11} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER11_S * 30)} />
  <Composition id="Spider10" component={Spider10} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER10_S * 30)} />
  <Composition id="Spider06" component={Spider06} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER06_S * 30)} />
  <Composition id="Spider05" component={Spider05} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER05_S * 30)} />
  <Composition id="Spider12" component={Spider12} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER12_S * 30)} />
  <Composition id="Spider09" component={Spider09} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPIDER09_S * 30)} />
  <Composition id="Speed01" component={Speed01} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED01_S * 30)} />
  <Composition id="Speed02" component={Speed02} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED02_S * 30)} />
  <Composition id="Speed03" component={Speed03} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED03_S * 30)} />
  <Composition id="Speed04" component={Speed04} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED04_S * 30)} />
  <Composition id="Speed05" component={Speed05} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED05_S * 30)} />
  <Composition id="Speed06" component={Speed06} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED06_S * 30)} />
  <Composition id="Speed07" component={Speed07} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED07_S * 30)} />
  <Composition id="Speed08" component={Speed08} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED08_S * 30)} />
  <Composition id="Speed09" component={Speed09} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED09_S * 30)} />
  <Composition id="Speed10" component={Speed10} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED10_S * 30)} />
  <Composition id="Speed11" component={Speed11} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED11_S * 30)} />
  <Composition id="Speed12" component={Speed12} fps={30} width={1920} height={1080} durationInFrames={Math.round(SPEED12_S * 30)} />
  <Composition id="HalfFast" component={HalfFast} fps={30} width={1920} height={1080} durationInFrames={Math.round(HALF_FAST_S * 30)} />
  <Composition id="Max2Test" component={Max2Test} fps={30} width={1920} height={1080} durationInFrames={30} />
  <Composition id="RoadsterShort" component={RoadsterShort} fps={30} width={1080} height={1920} durationInFrames={Math.ceil((ROADSTER_MS / 1000) * 30)} />
  <Composition id="RoadsterStills" component={RoadsterStills} fps={30} width={1080} height={1920} durationInFrames={18} />
  <Composition id="WingTest" component={WingTest} fps={30} width={1080} height={1920} durationInFrames={10} />
  <Composition id="FlyShort" component={FlyShort} fps={30} width={1080} height={1920} durationInFrames={Math.round((FLY_MS / 1000) * 30)} />
  <Composition id="GumShort" component={GumShort} fps={30} width={1080} height={1920} durationInFrames={Math.round((GUM_MS / 1000) * 30)} />
  <Composition id="Redeem29" component={Redeem29} fps={30} width={1080} height={1920} durationInFrames={Math.round((RED29_MS / 1000) * 30)} />
  <Composition id="NewsGoat" component={NewsGoat} fps={30} width={1080} height={1920} durationInFrames={Math.round((NEWSGOAT_MS / 1000) * 30)} />
  <Composition id="GoatExplainer" component={GoatExplainer} fps={30} width={1080} height={1920} durationInFrames={Math.round((GOATX_MS / 1000) * 30)} />
  {E3_CLIPS.map(([id, C, ms]) => <Composition key={id} id={id} component={C} fps={30} width={1080} height={1920} durationInFrames={Math.round((ms / 1000) * 30)} />)}
  </>
);
