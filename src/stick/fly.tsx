// A small worried house fly, same line style as Een. Origin = middle of the body, about 110 units wide with wings.
import React from 'react';
import {INK} from './rig';
export const Fly: React.FC<{t: number; scared?: boolean; flip?: boolean}> = ({t, scared, flip}) => { const w = Math.sin(t * 190) * 16;
  return <g transform={flip ? 'scale(-1,1)' : undefined} strokeLinejoin="round" strokeLinecap="round">
    {[-1, 1].map((s) => <g key={s} transform={`translate(${s * 8},-22) rotate(${s * (34 + w)})`}><ellipse cy={-34} rx={17} ry={36} fill="#dcefff" opacity={0.75} stroke={INK} strokeWidth={5} /></g>)}
    <path d="M-18,24 l-8,16 M0,28 l0,17 M18,24 l8,16" stroke={INK} strokeWidth={6} /><ellipse cy={6} rx={32} ry={26} fill="#4d5a52" stroke={INK} strokeWidth={6} /><path d="M-24,16 Q0,30 24,16" stroke="#7fae8a" strokeWidth={6} fill="none" />
    {[-1, 1].map((s) => <g key={s}><circle cx={s * 17} cy={-10} r={17} fill="#e2574c" stroke={INK} strokeWidth={6} /><circle cx={s * 17 + 2} cy={-10} r={scared ? 4 : 6.5} fill={INK} /><circle cx={s * 17 - 5} cy={-16} r={4} fill="#fff" /></g>)}
    {scared ? <ellipse cy={15} rx={5} ry={6} fill={INK} /> : <path d="M-6,13 Q0,18 6,13" stroke={INK} strokeWidth={5} fill="none" />}</g>; };
