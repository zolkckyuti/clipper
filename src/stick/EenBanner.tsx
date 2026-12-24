// YouTube channel banner, 2560x1440. Phones and computers show only the middle strip (1546x423, x 507-2053, y 508-931); TVs show all of it.
// Whole figures and the text stay inside that strip with a margin (user, 2026-12-24: "so that it will actually fit"). Frame 0 says SUBSCRIBE, frame 1 has no text.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {Cat} from './cat';
import {Een} from './een';
import {T} from './HalfOpen';
import {Jumper} from './jumper';
import {Spider} from './spider';
import {Gecko} from '../stick4/cast';
export const EenBanner: React.FC = () => {
  const n = useCurrentFrame();
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <Img src={staticFile('stick/banner_roof.jpg')} style={{position: 'absolute', width: 2900, left: -170, top: -150, filter: 'contrast(1.05) saturate(1.2)'}} />
    <svg viewBox="0 0 2560 1440" width={2560} height={1440} style={{position: 'absolute', filter: 'drop-shadow(14px 16px 8px rgba(20,8,20,.45))'}}>
      <Een id="bn" x={672} y={896} s={0.75} t={0.4} head={4} aL={[-80, -120]} aR={[172, -300]} face={{mouth: 'smile', eye: 1.08, look: [6, 1]}} />
      <ellipse cx={1815} cy={893} rx={105} ry={13} fill="#1b1230" opacity={0.35} /><g transform="translate(1810 895) scale(0.8)"><Cat t={0.4} lid={0.42} look={[-5, 0]} /></g>
      {/* only TVs show these: old friends from video 002 */}
      <g transform="translate(1010 1310) scale(0.62)"><Jumper t={0.4} look={[4, -6]} /></g>
      <path d="M2235,262 L2235,392" stroke="#fff" strokeWidth={3} opacity={0.85} /><Spider x={2235} y={470} s={0.5} t={0.4} />
      <g transform="translate(250 330) rotate(24) scale(0.42)"><Gecko t={0.4} step={1} /></g>
    </svg>
    {n === 0 && <svg viewBox="0 0 2560 1440" width={2560} height={1440} style={{position: 'absolute'}}><T x={1238} y={792} size={186} r={-2} c="#ffd23a">SUBSCRIBE</T></svg>}
  </AbsoluteFill>;
};
