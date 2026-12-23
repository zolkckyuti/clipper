// The spider of script 002: small, round, big front eyes, eight legs, amber mark. Origin = floor under the body, about 190 units tall.
import React from 'react';
import {INK} from './rig';
export const Spider: React.FC<{x: number; y: number; s?: number; flip?: boolean; t: number; step?: number}> = ({x, y, s = 1, flip, t, step = 0}) => {
  const b = Math.sin(t * 3) * 2, L: [number, number, number, number, number, number][] = [[-30, -96, -96, -196, -176, -4], [-34, -88, -84, -150, -122, -2], [-26, -78, -58, -120, -74, 0], [30, -96, 92, -200, 178, -4], [36, -88, 84, -152, 126, -2], [28, -78, 60, -120, 80, 0]];
  const leg = (p: number[], i: number, far = false) => { const k = Math.sin(step * Math.PI + i * 2) * (step ? 9 : 0), d = `M${p[0]},${p[1] + b} L${p[2]},${p[3] + b} L${p[4] + k},${p[5]}`; return <g key={i} fill="none" strokeLinecap="round" strokeLinejoin="round"><path d={d} stroke={INK} strokeWidth={far ? 15 : 21} /><path d={d} stroke={far ? '#3a3848' : '#514f63'} strokeWidth={far ? 6 : 10} /></g>; };
  return <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    {leg([-20, -100, -50, -212, -112, -10], 7, true)}{leg([22, -100, 54, -214, 116, -10], 8, true)}
    <g stroke={INK} strokeWidth={8}><ellipse cx={20} cy={-142 + b} rx={64} ry={56} fill="#33313f" /><path d={`M8,${-182 + b} L36,${-182 + b} L22,${-160 + b}Z M22,${-160 + b} L38,${-136 + b} L6,${-136 + b}Z`} fill="#ffa51f" strokeWidth={5} strokeLinejoin="round" /></g>
    {L.map((p, i) => leg(p, i))}
    <g stroke={INK} strokeWidth={8}><ellipse cx={-4} cy={-84 + b} rx={58} ry={48} fill="#44425a" /></g>
    <g stroke={INK} strokeWidth={6}><circle cx={-24} cy={-90 + b} r={18} fill={INK} /><circle cx={16} cy={-90 + b} r={18} fill={INK} /><path d={`M-18,${-50 + b} L-13,${-28 + b} L-6,${-50 + b}Z M4,${-50 + b} L10,${-28 + b} L16,${-50 + b}Z`} fill="#fdfbf8" strokeLinejoin="round" strokeWidth={5} /></g>
    <g fill="#fff"><circle cx={-19} cy={-97 + b} r={6} /><circle cx={21} cy={-97 + b} r={6} /><circle cx={-29} cy={-83 + b} r={3} fill="#ffa51f" /><circle cx={11} cy={-83 + b} r={3} fill="#ffa51f" /></g><g fill={INK}><circle cx={-48} cy={-104 + b} r={6} /><circle cx={40} cy={-104 + b} r={6} /></g>
  </g>;
};
