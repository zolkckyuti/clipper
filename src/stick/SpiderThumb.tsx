// Thumbnail of video 002, 1280x720: Een with all his eyes on the wall, the street far below. Frame 0 with "DAY 4", frame 1 without text.
// YouTube puts the length over the bottom right corner: keep that corner free.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {Een} from './een';
import {T} from './HalfOpen';
export const SpiderThumb: React.FC = () => {
  const n = useCurrentFrame();
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <Img src={staticFile('stick/plates/down.jpg')} style={{position: 'absolute', width: 1400, left: -60, top: -40, filter: 'blur(1.5px) contrast(1.1) saturate(1.25) brightness(1.08)'}} />
    <AbsoluteFill style={{background: 'radial-gradient(circle at 35% 45%, transparent 45%, rgba(10,5,30,.5))'}} />
    <svg viewBox="0 0 1280 720" width={1280} height={720} style={{position: 'absolute', filter: 'drop-shadow(16px 20px 6px rgba(20,8,20,.5))'}}>
      <Een id="th" x={430} y={1050} s={2.25} t={0.4} head={-6} eyes={6} part={1} look6={[7, 7]} hair={1} wind={0.3} aL={[-150, -300]} aR={[150, -330]} face={{mouth: 'worry', eye: 1.2, lift: 8, brow: 1, look: [6, 8]}} />
    </svg>
    {n === 0 && <svg viewBox="0 0 1280 720" width={1280} height={720} style={{position: 'absolute'}}><T x={985} y={220} size={210} r={-4} c="#ffd23a">DAY 4</T></svg>}
  </AbsoluteFill>;
};
