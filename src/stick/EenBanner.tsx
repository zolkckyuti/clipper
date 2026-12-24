// YouTube channel banner, 2560x1440. Phones and computers show only the middle strip (1546x423, x 507-2053, y 508-931); TVs show all of it.
// Everything that matters stays inside that strip. Frame 0 says SUBSCRIBE, frame 1 has no text.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {Cat} from './cat';
import {Een} from './een';
import {T} from './HalfOpen';
export const EenBanner: React.FC = () => {
  const n = useCurrentFrame();
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <Img src={staticFile('stick/plates/roof.jpg')} style={{position: 'absolute', width: 2900, left: -170, top: 0, filter: 'blur(1.2px) contrast(1.08) saturate(1.25)'}} />
    <svg viewBox="0 0 2560 1440" width={2560} height={1440} style={{position: 'absolute', filter: 'drop-shadow(14px 16px 8px rgba(20,8,20,.45))'}}>
      <Een id="bn" x={752} y={1400} s={1.85} t={0.4} head={4} aL={[-80, -120]} aR={[172, -300]} face={{mouth: 'smile', eye: 1.08, look: [6, 1]}} />
      <g transform="translate(1840 920) scale(1.0)"><Cat t={0.4} lid={0.42} look={[-5, 0]} /></g>
    </svg>
    {n === 0 && <svg viewBox="0 0 2560 1440" width={2560} height={1440} style={{position: 'absolute'}}><T x={1352} y={720} size={150} r={-3} c="#ffd23a">SUBSCRIBE</T></svg>}
  </AbsoluteFill>;
};
