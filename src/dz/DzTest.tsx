// Proof sheet for the deagzzz text styles: the user's reference rows (left) next to DzText (right), same words.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {useFonts} from '../xs/XSCaptions';
import {DzText, DzStyleId} from './DzText';

// reference sheet rows (1440x1840, 11 rows of 167 px): style and left-hand words
export const ROWS: [DzStyleId, string, number[]?][] = [
  ['yellow_shine', 'WHO ARE YOU?'], ['pink_italic', 'YOU HAVE LAST NAME'], ['split_green_red', 'RONALDO'],
  ['flag_tricolor', 'SO YOU MUST BE ITALIAN RIGHT?'], ['cyan_italic', 'WHAT ARE THEY FILMING'], ['white_yellow_accent', 'WHY THEY FILMING?', [2]],
  ['red_stroke_lime', 'WAIT IS HE SELLING GREEN APPLES?'], ['aura_crimson_bevel', '*GRANDPA GOT AURA*'], ['money_lime', '*GIVES MONEY*'],
  ['checking_orange_type', '*CHECKING*'], ['ending_gold_sweep', '*SCAMMED HIMSELF*'],
];
export const DzTest: React.FC = () => {
  const ok = useFonts(); const s = useCurrentFrame() / 60;
  const RH = 1840 / 11;
  return <AbsoluteFill style={{background: '#000'}}>
    {ROWS.map(([st, txt, acc], i) => <div key={i} style={{position: 'absolute', left: 0, top: i * RH, width: 2160, height: RH, overflow: 'hidden'}}>
      <Img src={staticFile('dz_ref.png')} style={{position: 'absolute', left: 0, top: -i * RH, width: 1440}} />
      <div style={{position: 'absolute', left: 1440, top: 0, width: 720, height: RH, overflow: 'hidden'}}>
        <Img src={staticFile('dz_ref.png')} style={{position: 'absolute', left: 0, top: -i * RH, width: 1440, filter: 'blur(28px) brightness(0.9)'}} />
        {ok && <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: `scale(${720 / 1080}) translate(0px, ${-960 + RH / 2 / (720 / 1080)}px)`}}>
          <DzText id={`t${i}`} text={txt} style={st} accent={acc} t={s} dur={9} y={960} /></div>}
      </div>
    </div>)}
  </AbsoluteFill>;
};
