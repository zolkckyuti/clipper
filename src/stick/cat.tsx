// The cat of script 002: orange tabby, never impressed. Same line style as Een. Origin = floor between the front paws, about 300 units tall, sitting.
import React from 'react';
import {INK, cl, lerp} from './rig';
const FUR = '#f39a3c', DARK = '#d2701f', LIGHT = '#fff1dc', EYE = '#9fd65a';
/** lid 0..1 closes the eyes; look = pupils; paw 0..1 pushes the front paw out to the right; tail = tail swing in degrees */
export const Cat: React.FC<{t: number; lid?: number; look?: [number, number]; paw?: number; tail?: number; head?: number; wide?: number; flip?: boolean; /** tail on the other side */ tailL?: boolean}> = ({t, lid = 0.35, look = [0, 0], paw = 0, tail, head = 0, wide = 1, flip, tailL}) => {
  const b = Math.sin(t * 2.2) * 1.6, tw = tail ?? Math.sin(t * 2.6) * 12, s = {stroke: INK, strokeWidth: 7, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const}, px = lerp(26, 118, paw), py = lerp(-4, -34, Math.sin(cl(paw) * Math.PI));
  const Eye = (x: number, id: string) => { const h = 21 * wide, top = lerp(-h, h - 5, cl(lid)); return <g transform={`translate(${x},-6)`}><clipPath id={id}><rect x={-30} y={top} width={60} height={60} /></clipPath><g clipPath={`url(#${id})`}><ellipse rx={20} ry={h} fill={EYE} stroke={INK} strokeWidth={6} /><ellipse cx={look[0]} cy={look[1]} rx={wide > 1.1 ? 12 : 6.5} ry={h * 0.72} fill={INK} /><circle cx={look[0] + 3} cy={look[1] - 8} r={4} fill="#fff" /></g>{lid > 0.05 && <path d={`M-23,${top} L23,${top}`} {...s} />}</g>; };
  return <g transform={flip ? 'scale(-1,1)' : undefined}>
    <g transform={`${tailL ? 'scale(-1,1) ' : ''}rotate(${tw},70,-20)`} fill="none" strokeLinecap="round"><path d="M66,-18 Q150,-14 142,-86 Q136,-128 164,-140" stroke={INK} strokeWidth={36} /><path d="M66,-18 Q150,-14 142,-86 Q136,-128 164,-140" stroke={FUR} strokeWidth={23} /><path d="M143,-92 Q138,-126 162,-139" stroke={DARK} strokeWidth={23} /></g>
    <path d={`M-52,${-168 + b} Q-92,-60 -78,-10 Q-74,0 -56,0 L64,0 Q88,0 90,-22 Q92,-90 50,${-168 + b}Z`} fill={FUR} {...s} /><path d="M72,-92 l20,-4 M76,-66 l18,-2 M-74,-86 l22,4 M-80,-58 l22,4" stroke={DARK} strokeWidth={9} strokeLinecap="round" />
    <path d={`M-26,${-160 + b} Q-38,-84 -24,-40 L24,-40 Q34,-90 24,${-160 + b}Z`} fill={LIGHT} /><path d="M-50,0 Q-56,-24 -28,-26 Q-4,-24 -8,0Z" fill={LIGHT} {...s} />
    {paw > 0.02 ? <><path d={`M22,-74 Q${lerp(30, 70, paw)},-66 ${px},${py - 12}`} fill="none" stroke={INK} strokeWidth={42} strokeLinecap="round" /><path d={`M22,-74 Q${lerp(30, 70, paw)},-66 ${px},${py - 12}`} fill="none" stroke={FUR} strokeWidth={28} strokeLinecap="round" /><circle cx={px + 4} cy={py - 12} r={15} fill={LIGHT} /></> : <path d="M8,0 Q4,-24 28,-26 Q54,-24 50,0Z" fill={LIGHT} {...s} />}
    <g transform={`translate(0,${-206 + b}) rotate(${head})`}>
      <path d="M-88,-24 L-92,-104 Q-90,-112 -82,-108 L-30,-72Z M88,-24 L92,-104 Q90,-112 82,-108 L30,-72Z" fill={FUR} {...s} /><path d="M-76,-50 L-78,-86 L-52,-68Z M76,-50 L78,-86 L52,-68Z" fill="#ffb3a0" />
      <path d="M0,-80 Q92,-80 100,-8 Q102,58 0,60 Q-102,58 -100,-8 Q-92,-80 0,-80Z" fill={FUR} {...s} /><path d="M0,-72 l0,26 M-24,-70 l5,22 M24,-70 l-5,22 M-92,6 l24,2 M-86,28 l20,-3 M92,6 l-24,2 M86,28 l-20,-3" stroke={DARK} strokeWidth={9} strokeLinecap="round" />
      <path d="M0,8 Q46,8 44,34 Q38,56 0,56 Q-38,56 -44,34 Q-46,8 0,8Z" fill={LIGHT} />{Eye(-44, 'cl')}{Eye(44, 'cr')}
      <path d="M-9,14 L9,14 L0,24Z" fill="#e8705e" stroke={INK} strokeWidth={5} strokeLinejoin="round" /><path d="M0,24 L0,32 M-16,42 Q-8,32 0,33 Q8,32 16,42" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
      <path d="M-58,30 L-118,22 M-58,40 L-116,46 M58,30 L118,22 M58,40 L116,46" stroke={INK} strokeWidth={4} strokeLinecap="round" /></g></g>;
};
