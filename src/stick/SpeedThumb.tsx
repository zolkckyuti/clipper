// Thumbnail of video 003, 1280x720: Een reaches for her, the bus right behind her, the street frozen. Frame 0 with text, frame 1 without.
// Bus picture: /root/bl/bin/python tools/bl/prop.py --view busn --square --w 2200 --spp 32 --out public/stick/plates/bus_thumb.png
// YouTube puts the length over the bottom right corner: keep that corner free.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {Crush} from './crew';
import {Een} from './een';
import {T} from './HalfOpen';
const V = '0 0 1280 720', FILL = {position: 'absolute' as const};
export const SpeedThumb: React.FC = () => {
  const n = useCurrentFrame();
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <Img src={staticFile('stick/plates/lane.jpg')} style={{...FILL, width: 1640, left: -60, top: -150, filter: 'blur(2.5px) saturate(0.25) contrast(1.1) brightness(1.6)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(rgba(60,100,190,.25), rgba(20,30,80,.25))'}} />
    <Img src={staticFile('stick/plates/bus_thumb.png')} style={{...FILL, width: 2450, left: -215, top: -770, filter: 'contrast(1.1) brightness(1.15) drop-shadow(0 18px 14px rgba(0,0,0,.6))'}} />
    <svg viewBox={V} width={1280} height={720} style={FILL}><defs><radialGradient id="gl"><stop offset="0" stopColor="#fffbe0" /><stop offset="0.25" stopColor="#ffe9a0" stopOpacity={0.75} /><stop offset="1" stopColor="#ffd860" stopOpacity={0} /></radialGradient></defs>
      {[[721, 630], [1076, 630]].map(([x, y]) => <circle key={x} cx={x} cy={y} r={150} fill="url(#gl)" />)}</svg>
    <svg viewBox={V} width={1280} height={720} style={{...FILL, filter: 'drop-shadow(12px 14px 6px rgba(10,5,25,.55))'}}>
      <Crush id="tc" x={900} y={800} s={1.38} t={1} still hw={1} lean={-5} aL={[-120, -214]} aR={[96, -300]} face={{mouth: 'laugh', look: [5, 0]}} />
      <Een id="te" x={290} y={1010} s={2.15} t={0.4} lean={5} head={-3} aL={[-120, -190]} aR={[158, -240]} face={{mouth: 'worry', eye: 1.5, lift: 10, look: [9, 0]}} />
    </svg>
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 50%, transparent 60%, rgba(5,5,25,.45))'}} />
    {n === 0 && <svg viewBox={V} width={1280} height={720} style={FILL}><T x={905} y={138} size={150} r={-3} c="#ffd23a">1 SECOND</T></svg>}
  </AbsoluteFill>;
};
