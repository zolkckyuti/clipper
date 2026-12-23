// Stickman rig, drawn in code (SVG). "Pip": cream ball head, two hair sprigs, yellow raincoat, red boots.
// Origin = between the feet, y up is negative, about 410 units tall at s=1. Limbs are two-bone IK: give hand and foot targets.
import React from 'react';
export const INK = '#1b1230';
export const cl = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const ease = (k: number) => { k = cl(k); return k * k * (3 - 2 * k); };
export const seg = (t: number, a: number, b: number) => ease((t - a) / (b - a));
export const pop = (t: number, a: number, d = 0.35) => { const k = cl((t - a) / d); return k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.2 * Math.pow(k - 1, 3) + 1.2 * Math.pow(k - 1, 2); };
type P = [number, number];
export const ik = (a: P, b: P, l1: number, l2: number, bend: number): P => {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = cl(Math.hypot(dx, dy), 1, l1 + l2 - 0.5);
  const q = Math.atan2(dy, dx) + bend * Math.acos(cl((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  return [a[0] + Math.cos(q) * l1, a[1] + Math.sin(q) * l1];
};
const Limb: React.FC<{a: P; b: P; l: number; w: number; bend: number; c: string; hi: string}> = ({a, b, l, w, bend, c, hi}) => {
  const m = ik(a, b, l, l, bend), d = `M${a}Q${lerp((a[0] + b[0]) / 2, m[0], 1.75)},${lerp((a[1] + b[1]) / 2, m[1], 1.75)} ${b}`;
  return <g fill="none" strokeLinecap="round"><path d={d} stroke={INK} strokeWidth={w + 9} /><path d={d} stroke={c} strokeWidth={w} />
    <path d={d} stroke={hi} strokeWidth={w * 0.32} transform={`translate(${w * 0.22},-${w * 0.12})`} /></g>;
};
export type Face = {mouth?: 'smile' | 'flat' | 'o' | 'smirk' | 'yawn' | 'worry' | 'chew' | 'yell'; brow?: number; lift?: number; lid?: number; eye?: number; look?: P};
export type PipP = {id: string; x: number; y: number; s?: number; flip?: boolean; turn?: number; lean?: number; bob?: number; head?: number;
  aL?: P; aR?: P; fL?: P; fR?: P; face?: Face; pizza?: boolean; back?: boolean; t: number; squash?: number; who?: 'pip' | 'nora'; prop?: React.ReactNode; /** paper cut-out: no drawn ground shadow */ cut?: boolean};
const LOOK = {pip: {c1: '#e39a12', c2: '#ffc825', c3: '#ffdb55', back: '#e0a018', backHi: '#f2bb34', arm: '#f5b81f', armHi: '#ffe27a', shade: '#b8690f', col: '#f0ae1b', hair: '#6b3a4a', hairHi: '#a7626b', boot: '#d93a35', bootHi: '#f4685a', pocket: '#edae1c'}, nora: {c1: '#b9cfd8', c2: '#eef7f5', c3: '#ffffff', back: '#c4d8dd', backHi: '#dcebec', arm: '#eaf5f3', armHi: '#ffffff', shade: '#6f8fa8', col: '#d93a35', hair: '#d9642c', hairHi: '#ffa25e', boot: '#2f6f5c', bootHi: '#57aa86', pocket: '#d5e6e6'}};
export const Pizza: React.FC<{x: number; y: number; s?: number; r?: number}> = ({x, y, s = 1, r = 0}) => <g transform={`translate(${x},${y}) rotate(${r}) scale(${s})`} stroke={INK} strokeWidth={5} strokeLinejoin="round">
  <path d="M-42,-46 Q0,-70 42,-46 L4,48 Q0,54 -4,48Z" fill="#ffc648" /><path d="M-48,-42 Q0,-78 48,-42 Q50,-58 38,-66 Q0,-88 -38,-66 Q-50,-58 -48,-42Z" fill="#c9772f" />
  <circle cx={-10} cy={-30} r={11} fill="#d8402f" /><circle cx={14} cy={-14} r={10} fill="#d8402f" /><circle cx={-3} cy={12} r={8} fill="#d8402f" /></g>;
export const Pip: React.FC<PipP> = ({id, x, y, s = 1, flip, turn = 0, lean = 0, bob = 0, head = 0, aL = [-66, -120], aR = [66, -120], fL = [-24, 0], fR = [24, 0], face = {}, pizza, back, t, squash = 0, who = 'pip', prop, cut}) => {
  const K = LOOK[who];
  const {mouth = 'smile', brow = 0, lift = 0, lid = 0, eye = 1, look = [0, 0]} = face;
  const bendOf = (p: P, side: number) => (p[1] < -185 ? side : -side);
  const br = Math.sin(t * 2.6) * 2 + bob, hy = -332 + br * 1.4, ph = (t + id.length * 0.7) % 3.4, blink = ph < 0.13 ? 1 : 0;
  const ex = turn * 26, op = Math.max(0.06, (1 - lid) * (1 - blink));
  const Eye = (sx: number) => { const w = 12.5 * eye * (1 - Math.abs(turn) * (sx * turn > 0 ? 0.3 : 0.05)), h = 18 * eye; return <g transform={`translate(${ex + sx * 27},${hy + 4})`}>
    <clipPath id={`${id}e${sx}`}><rect x={-30} y={h - 2 * h * op} width={60} height={2 * h * op + 2} /></clipPath>
    <g clipPath={`url(#${id}e${sx})`}><ellipse rx={w} ry={h} fill={INK} /><g transform={`translate(${look[0]},${look[1]})`}><ellipse cx={0} cy={h * 0.45} rx={w * 0.62} ry={h * 0.32} fill="#5a3a7c" /><circle cx={3.5} cy={-h * 0.36} r={4.6 * eye} fill="#fff" /><circle cx={-4} cy={h * 0.4} r={2} fill="#ffb25e" /></g></g>
    {op < 0.9 && <path d={`M${-w - 3},${h - 2 * h * op} Q0,${h - 2 * h * op - 4} ${w + 3},${h - 2 * h * op}`} stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />}
    <path d={`M-15,${-h - 12 - lift + sx * brow * 7} Q0,${-h - 21 - lift} 15,${-h - 12 - lift - sx * brow * 7}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" /></g>; };
  const mx = ex * 1.05, my = hy + 40;
  const M = {smile: <path d="M-13,0 Q0,13 14,-1" />, flat: <path d="M-10,3 L11,3" />, smirk: <path d="M-12,5 Q4,10 16,-5" />, worry: <path d="M-12,8 Q0,-5 13,7" />,
    o: <ellipse cx={0} cy={5} rx={7} ry={9} fill="#7a2340" />, yawn: <ellipse cx={0} cy={6} rx={15} ry={19} fill="#7a2340" />,
    yell: <path d="M-22,-6 Q0,-16 22,-6 Q24,30 0,32 Q-24,30 -22,-6Z" fill="#7a2340" />,
    chew: <path d={`M-12,${3 + Math.sin(t * 16) * 2} Q0,${7 + Math.sin(t * 16) * 5} 13,${2 - Math.sin(t * 16) * 2}`} />}[mouth];
  return <g transform={`translate(${x},${y}) scale(${(flip ? -s : s) * (1 + squash * 0.35)},${s * (1 - squash * 0.35)})`}>
    <defs><radialGradient id={`${id}h`} cx="0.62" cy="0.32" r="0.8"><stop offset="0" stopColor="#fffaf0" /><stop offset="1" stopColor="#f3dfd2" /></radialGradient>
      <linearGradient id={`${id}j`} x1="0" y1="0" x2="1" y2="0.35"><stop offset="0" stopColor={K.c1} /><stop offset="0.45" stopColor={K.c2} /><stop offset="1" stopColor={K.c3} /></linearGradient>
      <clipPath id={`${id}hc`}><circle cx={0} cy={hy} r={78} /></clipPath><clipPath id={`${id}bc`}><path d={BODY} /></clipPath></defs>
    {!cut && <ellipse cx={0} cy={4} rx={82} ry={13} fill="#0b0618" opacity={0.42} />}
    <Limb a={[-19, -112]} b={[fL[0], fL[1] - 26]} l={48} w={27} bend={-1} c="#2f3a68" hi="#4a5a94" /><Limb a={[19, -112]} b={[fR[0], fR[1] - 26]} l={48} w={27} bend={-1} c="#2f3a68" hi="#4a5a94" />
    {[fL, fR].map((f, i) => <g key={i} transform={`translate(${f[0]},${f[1]})`} stroke={INK} strokeWidth={5} strokeLinejoin="round"><path d="M-17,-42 L17,-42 L18,-22 Q36,-20 37,-2 L-18,-2Z" fill={K.boot} /><path d="M-17,-42 L17,-42 L17,-33 L-17,-33Z" fill={K.bootHi} /><path d="M-19,-3 L38,-3" stroke="#7d1c2e" strokeWidth={7} /></g>)}
    <g transform={`rotate(${lean},0,-110)`}>
      {!back && <Limb a={[-44, -226 + br]} b={aL} l={62} w={33} bend={bendOf(aL, -1)} c={K.back} hi={K.backHi} />}
      {!back && <Hand p={aL} />}
      <path d={BODY} transform={`translate(0,${br})`} fill={`url(#${id}j)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <g clipPath={`url(#${id}bc)`} transform={`translate(0,${br})`}><path d="M-90,-270 L-28,-270 Q-44,-170 -20,-80 L-90,-80Z" fill={K.shade} opacity={0.42} /><path d="M50,-255 Q70,-170 62,-90" stroke="#fff3b0" strokeWidth={7} fill="none" opacity={0.8} />
        {!back && <g stroke="#a9650e" strokeWidth={4} fill="none"><path d="M6,-240 Q10,-170 8,-92" /><path d="M-48,-142 l30,0 l0,24 l-30,0Z" fill={K.pocket} /><path d="M24,-142 l28,0 l0,24 l-28,0Z" fill={K.pocket} /></g>}
        {!back && [-206, -172, -138].map((q) => <g key={q}><path d={`M-6,${q} L20,${q}`} stroke="#8d4a1a" strokeWidth={5} /><circle cx={7} cy={q} r={5} fill={INK} /></g>)}</g>
      <path d={`M-52,${-238 + br} Q-60,${-268 + br} 0,${-270 + br} Q60,${-268 + br} 52,${-238 + br} Q0,${-214 + br} -52,${-238 + br}Z`} fill={K.col} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <g transform={`rotate(${head},0,-262)`}>
        <path d={`M-44,${hy - 58} Q-52,${hy - 104} -22,${hy - 92} Q-30,${hy - 128} 4,${hy - 104} Q16,${hy - 142 + Math.sin(t * 3) * 3} 34,${hy - 112} Q40,${hy - 96} 34,${hy - 62}Z`} fill={K.hair} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
        <circle cx={0} cy={hy} r={78} fill={`url(#${id}h)`} stroke={INK} strokeWidth={6} />
        <g clipPath={`url(#${id}hc)`}><path d={`M-90,${hy - 60} Q-52,${hy - 50} -44,${hy - 6} Q-26,${hy + 52} 40,${hy + 66} L30,${hy + 90} L-90,${hy + 90}Z`} fill="#b99ac4" opacity={0.6} /><path d={`M30,${hy - 64} Q72,${hy - 36} 68,${hy + 18}`} stroke="#fff" strokeWidth={8} fill="none" opacity={0.75} strokeLinecap="round" />
          {!back && <g fill="#ff9a86" opacity={0.38}><ellipse cx={ex - 47} cy={hy + 30} rx={12} ry={7} /><ellipse cx={ex + 47} cy={hy + 30} rx={12} ry={7} /></g>}</g>
        <path d={back ? `M-74,${hy + 22} Q-84,${hy - 80} 0,${hy - 79} Q84,${hy - 80} 74,${hy + 22} Q40,${hy + 44} 0,${hy + 34} Q-40,${hy + 44} -74,${hy + 22}Z` : `M-66,${hy - 40} Q-46,${hy - 84} 4,${hy - 78} Q50,${hy - 78} 64,${hy - 42} Q44,${hy - 60} 30,${hy - 46} Q22,${hy - 66} 2,${hy - 50} Q-10,${hy - 68} -28,${hy - 46} Q-46,${hy - 58} -66,${hy - 40}Z`} fill={K.hair} stroke={INK} strokeWidth={5} strokeLinejoin="round" /><path d={`M-20,${hy - 88} Q0,${hy - 112} 20,${hy - 104}`} stroke={K.hairHi} strokeWidth={6} fill="none" strokeLinecap="round" />
        {who === 'nora' && !back && <g stroke={INK} strokeWidth={5}><path d={`M-78,${hy - 34} Q0,${hy - 66} 78,${hy - 34}`} fill="none" strokeWidth={13} /><circle cx={ex - 26} cy={hy - 46} r={22} fill="#8ff0df" /><circle cx={ex + 26} cy={hy - 46} r={22} fill="#8ff0df" /><path d={`M${ex - 36},${hy - 52}l10,-8M${ex + 16},${hy - 52}l10,-8`} stroke="#fff" strokeLinecap="round" /></g>}
        {!back && <>{Eye(-1)}{Eye(1)}<g transform={`translate(${mx},${my})`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round">{M}</g></>}
      </g>
      {back && <Limb a={[-44, -226 + br]} b={aL} l={62} w={33} bend={bendOf(aL, -1)} c={K.back} hi={K.backHi} />}
      <Limb a={[44, -226 + br]} b={aR} l={62} w={33} bend={bendOf(aR, 1)} c={K.arm} hi={K.armHi} />
      {pizza && <Pizza x={aR[0] + 10} y={aR[1] - 40} s={0.95} r={12} />}{prop && <g transform={`translate(${aR[0]},${aR[1]})`}>{prop}</g>}<Hand p={aR} />{back && <Hand p={aL} />}
    </g></g>;
};
const BODY = 'M-46,-250 Q-60,-244 -64,-214 L-72,-104 Q-72,-88 -56,-88 L56,-88 Q72,-88 72,-104 L64,-214 Q60,-244 46,-250 Q0,-262 -46,-250Z';
const Hand: React.FC<{p: P}> = ({p}) => <g transform={`translate(${p[0]},${p[1]})`} stroke={INK} strokeWidth={5}><circle r={18} fill="#f8e8dc" /><path d="M8,-13 Q22,-20 20,-6" fill="#f8e8dc" strokeLinecap="round" /></g>;
/** walk cycle feet and hands; ph in steps */
export const walk = (ph: number, amp = 34) => { const a = Math.sin(ph * Math.PI), b = Math.cos(ph * Math.PI); return {
  fL: [-6 + a * amp, -Math.max(0, b) * 20] as P, fR: [6 - a * amp, -Math.max(0, -b) * 20] as P, aL: [-40 - a * 44, -132] as P, aR: [44 + a * 44, -132] as P, bob: -Math.abs(b) * 5}; };
