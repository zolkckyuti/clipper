// A jumping spider seen from the front: two huge eyes, two medium, four small ones. Same line style as Een. Origin on the ground, about 420 wide.
import React from 'react';
import {INK, lerp} from './rig';
const FUR = '#8a5a34', LIGHT = '#d9a066', AMB = '#ffa51f';
export const Jumper: React.FC<{t: number; look?: [number, number]; /** glow behind the small eyes / the big eyes */ small?: number; big?: number; crouch?: number; air?: number}> = ({t, look = [0, 0], small = 0, big = 0, crouch = 0, air = 0}) => { const b = Math.sin(t * 3) * 3 + crouch * 34;
  const legs = [[70, 150, -74, 176], [84, 200, -96, 128], [78, 176, -40, 214], [62, 96, -20, 118]] as const;
  return <g strokeLinejoin="round" strokeLinecap="round">
    {[-1, 1].map((s) => legs.map(([x, kx, ky, fx], i) => { const d = `M${s * x * 0.7},${-120 + b} Q${s * kx},${ky - 120 + b} ${s * lerp(fx, fx + 70, air)},${lerp(0, -70 - i * 14, air)}`; return <g key={s + '' + i} fill="none"><path d={d} stroke={INK} strokeWidth={34} /><path d={d} stroke={i % 2 ? LIGHT : FUR} strokeWidth={21} /></g>; }))}
    <g transform={`translate(0,${b})`}><ellipse cy={-190} rx={92} ry={70} fill="#5b3a24" stroke={INK} strokeWidth={8} />
      <path d="M-128,-150 Q-134,-232 -70,-246 Q0,-258 70,-246 Q134,-232 128,-150 Q124,-66 0,-62 Q-124,-66 -128,-150Z" fill={FUR} stroke={INK} strokeWidth={8} />
      <path d="M-104,-238 l-8,-20 M-62,-248 l-5,-22 M-20,-252 l-2,-22 M22,-252 l3,-22 M64,-248 l6,-22 M104,-238 l9,-19" stroke={INK} strokeWidth={6} />
      <path d="M-92,-92 Q0,-54 92,-92 Q60,-62 0,-62 Q-60,-62 -92,-92Z" fill={LIGHT} />
      {[-1, 1].map((s) => <g key={s}><path d={`M${s * 30},-78 q${s * 4},34 ${s * -8},50`} stroke={INK} strokeWidth={30} fill="none" /><path d={`M${s * 30},-78 q${s * 4},34 ${s * -8},46`} stroke={LIGHT} strokeWidth={17} fill="none" />
        {[[45, -150, 41, big], [103, -170, 22, small], [84, -222, 13, small], [116, -212, 11, small]].map(([x, y, r, g], i) => <g key={i} transform={`translate(${s * x},${y})`}>{g > 0 && <circle r={r + 15} fill="#ffe27a" opacity={0.75 * g} />}<circle r={r} fill={INK} />{i === 0 ? <g transform={`translate(${look[0]},${look[1]})`}><circle r={r * 0.72} fill={AMB} /><circle r={r * 0.46} fill={INK} /><circle cx={r * 0.28} cy={-r * 0.32} r={r * 0.24} fill="#fff" /><circle cx={-r * 0.24} cy={r * 0.3} r={r * 0.1} fill="#fff" /></g> : <><circle r={r * 0.6} fill={g > 0 ? AMB : '#6b4a2a'} /><circle cx={r * 0.2} cy={-r * 0.3} r={r * 0.26} fill="#fff" /></>}</g>)}</g>)}
      <path d="M-14,-96 Q0,-84 14,-96" stroke={INK} strokeWidth={7} fill="none" /></g></g>; };
