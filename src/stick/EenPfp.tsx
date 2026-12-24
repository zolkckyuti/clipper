// Channel profile picture: Een, head and shoulders, made to be cut to a circle. One look per frame: 0 orange, 1 teal, 2 skyscraper wall.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {Een} from './een';
export const PFP_LOOKS = 3;
export const EenPfp: React.FC = () => {
  const n = useCurrentFrame(), bg = ['#ff9d2e', '#2fb5a5', '#000'][n];
  return <AbsoluteFill style={{background: bg, overflow: 'hidden'}}>
    {n === 2 && <Img src={staticFile('stick/plates/cling.jpg')} style={{position: 'absolute', height: 1400, left: -900, top: -180, filter: 'blur(5px) saturate(1.15) brightness(1.05)'}} />}
    <svg viewBox="0 0 1024 1024" width={1024} height={1024} style={{position: 'absolute', filter: 'drop-shadow(0 14px 0 rgba(27,18,48,.28))'}}>
      <Een id="pfp" x={532} y={1512} s={3} t={0.4} head={-3} aL={[-70, -120]} aR={[70, -120]} face={{mouth: 'smirk', eye: 1.08, look: [2, 1]}} />
    </svg>
  </AbsoluteFill>;
};
