// "Een", the channel's stickman (replaces Pip), in a simple Japanese Y2K style: big flat shapes, few details, thin arms, baggy trousers,
// chunky shoes. Spiky black hair over one eye, amber eye, white tee, black tie, one white earbud cable, one white flower.
// Based on the user's own Roblox avatar. Same skeleton, origin (between the feet) and props as Pip in rig.tsx, so poses carry over.
import React from 'react';
import {INK, cl, ik, lerp, type PipP} from './rig';
type P = [number, number];
const HAIR = '#24222e', SHINE = '#74748c', CLOTH = '#2c2b38', WHITE = '#fdfbf8', SHADE = '#cfcbdd', AMBER = '#ffa51f';
export type EenP = Omit<PipP, 'who' | 'pizza'> & {/** with back: the face still looks at the camera, over the shoulder */ peek?: boolean; /** thin spider hairs on the arms: 0 none, 1 grown (from part 3 of script 002 on) */ hair?: number; /** how hard the air moves them */ wind?: number; /** the six extra eyes (script 002, part 4 on): how many are open, 0..6 */ eyes?: number; /** fringe pushed up, 0..1: shows both big eyes and the extra ones */ part?: number; /** where the extra eyes look, each its own way when not given */ look6?: [number, number]; /** a hoodie over the tee (script 003, part 8) */ hoodie?: boolean; /** wet hair and drops */ wet?: boolean};
export const Flower: React.FC<{x: number; y: number; r: number; a?: number; line?: number}> = ({x, y, r, a = 0, line = 0}) => <g transform={`translate(${x},${y}) rotate(${a})`}>
  {line > 0 && [0, 72, 144, 216, 288].map((q) => <circle key={q} cy={-r * 0.55} r={r * 0.42 + line} transform={`rotate(${q})`} fill={INK} />)}
  {[0, 72, 144, 216, 288].map((q) => <circle key={q} cy={-r * 0.55} r={r * 0.42} transform={`rotate(${q})`} fill={WHITE} />)}<circle r={r * 0.27} fill={AMBER} /></g>;
export const bent = (a: P, b: P, l: number, bend: number): P => { const m = ik(a, b, l, l, bend); return [lerp((a[0] + b[0]) / 2, m[0], 1.75), lerp((a[1] + b[1]) / 2, m[1], 1.75)]; };
/** the six new eyes on the forehead and temples: x, y, radius, order of opening */
const SIX: [number, number, number, number][] = [[2, -37, 10, 0], [34, -37, 10, 3], [-24, -33, 9, 1], [58, -30, 9, 4], [-55, -6, 9.5, 2], [70, -6, 7.5, 5]];
const Six: React.FC<{n: number; t: number; look?: [number, number]}> = ({n, t, look}) => <>{SIX.map(([x, y, r, o]) => { const k = cl(n - o), b = (t * 0.9 + o * 0.53) % 2.6 < 0.12 ? 0.1 : 1, v = Math.floor(t * 2.2 + o * 0.7), l = look ?? [Math.sin(v * 5.1 + o * 2) * r * 0.35, Math.cos(v * 3.7 + o) * r * 0.3]; if (k < 0.03) return null; const h = Math.max(0.12, k * b);
  return <g key={o} transform={`translate(${x},${y})`}><ellipse rx={r + 3} ry={(r + 3) * h} fill={INK} />{h > 0.3 && <g transform={`translate(${l[0]},${l[1]}) scale(1,${h})`}><circle r={r * 0.62} fill={AMBER} /><circle r={r * 0.28} fill={INK} /><circle cx={r * 0.3} cy={-r * 0.35} r={r * 0.24} fill="#fff" /></g>}</g>; })}</>;
/** the fringe, zigzag points; pushed up by k */
const ZP: P[] = [[-92, 30], [-74, 74], [-60, 18], [-42, 66], [-24, 8], [-8, 50], [8, -44], [58, -40], [78, 66], [92, 20]], UP: P[] = [[-92, 6], [-84, 30], [-66, -34], [-50, -36], [-34, -58], [-14, -54], [8, -64], [50, -60], [80, -20], [92, 4]];
const mix = (a: P, b: P, k: number): P => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
/** thin arm with a wide tee sleeve over its first part */
export const Arm: React.FC<{a: P; b: P; bend: number; c: string; hair?: number; sway?: number}> = ({a, b, bend, c, hair = 0, sway = 0}) => {
  const q = bent(a, b, 62, bend), d = `M${a}Q${q} ${b}`, k = 0.36, m = mix(a, q, k), e = mix(m, mix(q, b, k), k), sl = `M${a}Q${m} ${e}`;
  const H = hair > 0.02 ? [0.5, 0.58, 0.66, 0.74, 0.82, 0.9].map((v, i) => { const p = mix(mix(a, q, v), mix(q, b, v), v), n = mix(q, b, v), o = mix(a, q, v), L = Math.hypot(n[0] - o[0], n[1] - o[1]) || 1, nx = -(n[1] - o[1]) / L, ny = (n[0] - o[0]) / L, w = sway * Math.sin(i * 1.9 + sway * 3), l = 27 * hair; return `M${p}L${p[0] + nx * l + w * 7},${p[1] + ny * l + w * 3}M${p}L${p[0] - nx * l + w * 7},${p[1] - ny * l + w * 3}`; }).join('') : '';
  return <g fill="none">{H && <path d={H} stroke={INK} strokeWidth={4.5} strokeLinecap="round" />}<path d={d} stroke={INK} strokeWidth={24} strokeLinecap="round" /><path d={d} stroke={c} strokeWidth={13} strokeLinecap="round" />
    <path d={sl} stroke={INK} strokeWidth={46} /><path d={sl} stroke={c} strokeWidth={34} /><path d={`M${mix(a, m, 0.05)}L${a}`} stroke={c} strokeWidth={34} strokeLinecap="round" />
    <path d={`M${e}L${mix(e, m, -0.12)}`} stroke={INK} strokeWidth={46} /></g>;
};
export const Hand: React.FC<{p: P}> = ({p}) => <circle cx={p[0]} cy={p[1]} r={15} fill={WHITE} stroke={INK} strokeWidth={6} />;
const BODY = 'M-40,-250 Q-56,-246 -58,-222 L-66,-112 Q-66,-104 -58,-104 L58,-104 Q66,-104 66,-112 L58,-222 Q56,-246 40,-250Z';
/** big hair chunks: four spikes on top, two on each side, one long lock past the jaw on each side */
const BACK = 'M4,-104 Q12,-128 30,-140 Q32,-116 46,-100 Q64,-114 88,-114 Q76,-92 82,-70 Q102,-66 118,-46 Q98,-36 96,-10 Q112,8 116,36 Q100,34 90,40 Q96,76 88,112 Q74,76 54,60 L-54,60 Q-74,78 -88,114 Q-96,76 -90,40 Q-102,36 -118,38 Q-112,8 -96,-10 Q-100,-36 -120,-50 Q-102,-68 -82,-72 Q-80,-96 -88,-118 Q-62,-114 -42,-102 Q-34,-124 -20,-144 Q-6,-124 4,-104Z';
const ZIG = 'M-92,30 L-74,74 L-60,18 L-42,66 L-24,8 L-8,50 L8,-44 L58,-40 L78,66 L92,20';

export const Een: React.FC<EenP> = ({id, x, y, s = 1, flip, turn = 0, lean = 0, bob = 0, head = 0, aL = [-66, -120], aR = [66, -120], fL = [-24, 0], fR = [24, 0], face = {}, back, t, squash = 0, prop, cut, peek, hair = 0, wind = 0, eyes = 0, part = 0, look6, hoodie, wet}) => {
  const TOP = hoodie ? '#ef8b3a' : WHITE, TOP2 = hoodie ? '#c96a22' : SHADE;
  const zig = part > 0 ? 'M' + ZP.map((q, i) => mix(q, UP[i], part)).join(' L') : ZIG;
  const {mouth = 'smile', brow = 0, lift = 0, lid = 0, eye = 1, look = [0, 0]} = face;
  const bendOf = (p: P, side: number) => (p[1] < -185 ? side : -side);
  const br = Math.sin(t * 2.6) * 2 + bob, hy = -332 + br * 1.4, ph = (t + id.length * 0.7) % 3.4, blink = ph < 0.13 ? 1 : 0;
  const ex = 6 + turn * 8, op = (1 - lid) * (1 - blink), ek = part > 0.4 ? Math.min(eye, 1.12) : eye, w = 13 * ek, h = 23 * ek;
  const M = {smile: <path d="M-12,0 Q0,12 12,0" />, flat: <path d="M-9,3 L9,3" />, smirk: <path d="M-11,4 Q4,9 13,-5" />, worry: <path d="M-12,7 Q-6,-2 0,4 Q6,10 12,1" />,
    o: <ellipse cy={4} rx={6} ry={8} fill={INK} />, yawn: <ellipse cy={3} rx={12} ry={15} fill="#e2574c" />, yell: <path d="M-18,-8 L18,-8 Q18,18 0,18 Q-18,18 -18,-8Z" fill="#e2574c" strokeLinejoin="round" />,
    chew: <path d={`M-10,${3 + Math.sin(t * 16) * 2} Q0,${7 + Math.sin(t * 16) * 5} 10,${3 - Math.sin(t * 16) * 2}`} />}[mouth];
  const armL = <><Arm a={[-42, -224 + br]} b={aL} bend={bendOf(aL, -1)} c={back ? TOP : TOP2} hair={hair} sway={Math.sin(t * 9) * (0.25 + wind)} /><Hand p={aL} /></>;
  return <g transform={`translate(${x},${y}) scale(${(flip ? -s : s) * (1 + squash * 0.35)},${s * (1 - squash * 0.35)})`}>
    <defs><clipPath id={`${id}hc`}><circle r={78} /></clipPath><clipPath id={`${id}bc`}><path d={BODY} /></clipPath></defs>
    {!cut && <ellipse cx={0} cy={4} rx={82} ry={11} fill="#0b0618" opacity={0.3} />}
    {([[-24, fL, -1], [24, fR, 1]] as [number, P, number][]).map(([hx, f, sd], i) => { const a: P = [hx, -112], b: P = [f[0] + sd * 3, f[1] - 30], d = `M${a}Q${bent(a, b, 46, -1)} ${b}`;
      return <g key={i}><path d={d} fill="none" stroke={INK} strokeWidth={48} strokeLinecap="square" /><path d={d} fill="none" stroke={CLOTH} strokeWidth={36} strokeLinecap="square" />
        <g transform={`translate(${f[0] + sd * 3},${f[1]})`} stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d="M-24,-26 L22,-26 Q40,-24 40,-6 L40,0 L-24,0Z" fill={WHITE} /><path d="M-24,-8 L40,-8" strokeWidth={5} /></g></g>; })}
    <g transform={`rotate(${lean},0,-110)`}>
      {!back && armL}
      <g transform={`translate(0,${br})`}><path d={BODY} fill={TOP} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        <g clipPath={`url(#${id}bc)`}><path d="M-90,-270 L-34,-270 L-40,-90 L-90,-90Z" fill={TOP2} />{hoodie && <path d="M-34,-150 L34,-150 L44,-108 L-44,-108Z" fill={TOP2} stroke={INK} strokeWidth={5} />}</g><path d={BODY} fill="none" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        {!back && hoodie && <><path d="M-46,-240 Q0,-196 46,-240 Q50,-262 0,-262 Q-50,-262 -46,-240Z" fill={TOP2} stroke={INK} strokeWidth={6} /><path d="M-12,-216 L-14,-176 M12,-216 L14,-180" stroke="#fff" strokeWidth={6} strokeLinecap="round" /></>}{!back && !hoodie && <><path d="M-6,-246 L14,-246 L12,-226 L20,-150 L4,-132 L-12,-150 L-4,-226Z" fill={CLOTH} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <Flower x={41} y={-130} r={15} a={12} line={4.5} /></>}</g>
      {!back && [[INK, 9], ['#fff', 4]].map(([c, sw]) => <path key={c} fill="none" strokeLinecap="round" stroke={c as string} strokeWidth={sw} d={`M-58,${hy + 52} Q-52,${-196 + br} -30,${-178 + br} T-34,${-108 + br}`} />)}
      <g transform={`rotate(${head},0,-262)`}><g transform={`translate(0,${hy})`} strokeLinejoin="round">
        {back && <path d="M-60,10 L60,10 L44,104 L-44,104Z" fill={HAIR} stroke={INK} strokeWidth={7} />}
        <path d={BACK} fill={HAIR} stroke={INK} strokeWidth={7} />
        {back && !peek ? <path d="M-62,-30 Q0,-64 62,-30" stroke={SHINE} strokeWidth={9} fill="none" strokeLinecap="round" /> : <>
          <circle r={78} fill={WHITE} stroke={INK} strokeWidth={7} /><g clipPath={`url(#${id}hc)`}><path d="M-90,-20 Q-40,58 50,62 L40,90 L-90,90Z" fill={SHADE} /></g>
          <ellipse cx={ex + 48} cy={34} rx={11} ry={6} fill="#ff9d8a" opacity={0.75} />
          {(part > 0.05 ? [28, -24] : [28]).map((dx) => <g key={dx} transform={`translate(${ex + dx},4)`}>{op > 0.25 ? <><g transform={`scale(1,${op})`}><rect x={-w} y={-h} width={2 * w} height={2 * h} rx={w} fill={INK} /><g transform={`translate(${look[0]},${look[1]})`}><rect x={-w * 0.58} y={h * 0.02} width={w * 1.16} height={h * 0.74} rx={w * 0.58} fill={AMBER} /><circle cx={2.5} cy={-h * 0.45} r={5.5 * eye} fill="#fff" /></g></g>{op < 0.9 && <path d={`M${-w - 5},${-h * op} L${w + 5},${-h * op}`} stroke={INK} strokeWidth={7} strokeLinecap="round" />}</> : <path d={`M${-w},4 Q0,12 ${w},4`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />}</g>)}
          {eyes > 0 && part > 0.03 && <Six n={eyes} t={t} look={look6} />}
          <g transform={`translate(${ex + 4},42)`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round">{M}</g>
          <path d={`${zig} L92,-20 Q84,-96 0,-100 Q-84,-96 -94,-20Z`} fill={HAIR} /><path d={zig} fill="none" stroke={INK} strokeWidth={6} />
          <path d="M-62,-26 Q-46,-62 -14,-72" stroke={SHINE} strokeWidth={9} fill="none" strokeLinecap="round" /><path d="M2,-74 L10,-74" stroke={SHINE} strokeWidth={9} strokeLinecap="round" />
          {(brow !== 0 || lift > 2) && !(eyes > 0 && part > 0.4) && <path d={`M${ex + 14},${-30 - lift * 0.4 - brow * 6} L${ex + 42},${-30 - lift * 0.4 + brow * 6}`} stroke={INK} strokeWidth={7} strokeLinecap="round" />}</>}
      </g></g>
      {wet && [[-70, -300, 0], [64, -270, 0.4], [-50, -120, 0.7], [58, -140, 0.2], [20, -262, 0.55], [-86, -350, 0.85]].map(([dx, dy, o], i) => { const k = (t * 0.9 + o) % 1; return <path key={i} transform={`translate(${dx},${dy + k * k * 110}) scale(${k < 0.15 ? k / 0.15 : 1})`} d="M0,-14 Q9,0 0,7 Q-9,0 0,-14Z" fill="#8fd4ff" stroke={INK} strokeWidth={4} />; })}
      {back && armL}
      <Arm a={[42, -224 + br]} b={aR} bend={bendOf(aR, 1)} c={TOP} hair={hair} sway={Math.sin(t * 9 + 1) * (0.25 + wind)} />
      {prop && <g transform={`translate(${aR[0]},${aR[1]})`}>{prop}</g>}<Hand p={aR} />
    </g></g>;
};
