// "Een", the channel's stickman (replaces Pip): spiky black hair over one eye, amber eye, white shirt with black vines, tie, earbuds,
// black floral trousers; `gear` adds the katana and the parasol. Based on the user's own Roblox avatar.
// Same skeleton, origin (between the feet) and props as Pip in rig.tsx, so poses carry over.
import React from 'react';
import {INK, cl, ik, lerp, type PipP} from './rig';
type P = [number, number];
const HAIR = '#22212c', HAIR2 = '#33323f', SHINE = '#6a6a80', CLOTH = '#2b2a36', WHITE = '#fbf8f4', SHADE = '#a9a3bd';
export type EenP = Omit<PipP, 'who' | 'pizza'> & {gear?: boolean};
const Bloom: React.FC<{x: number; y: number; r: number; a?: number; line?: number}> = ({x, y, r, a = 0, line = 0}) => <g transform={`translate(${x},${y}) rotate(${a})`}>
  {[0, 72, 144, 216, 288].map((q) => <ellipse key={q} cx={0} cy={-r * 0.62} rx={r * 0.4} ry={r * 0.58} transform={`rotate(${q})`} fill={WHITE} stroke={INK} strokeWidth={line} />)}<circle r={r * 0.24} fill="#8d889c" /></g>;
const Leaf: React.FC<{x: number; y: number; a: number; s?: number; c?: string}> = ({x, y, a, s = 1, c = INK}) => <path transform={`translate(${x},${y}) rotate(${a}) scale(${s})`} d="M0,0 Q-7,-9 0,-21 Q7,-9 0,0Z" fill={c} />;
/** two-bone limb; deco draws at points along the curve */
const Limb: React.FC<{a: P; b: P; l: number; w: number; bend: number; c: string; hi: string; deco: (p: P, ang: number, k: number) => React.ReactNode; at: number[]}> = ({a, b, l, w, bend, c, hi, deco, at}) => {
  const m = ik(a, b, l, l, bend), q: P = [lerp((a[0] + b[0]) / 2, m[0], 1.75), lerp((a[1] + b[1]) / 2, m[1], 1.75)], d = `M${a}Q${q} ${b}`;
  const pt = (k: number): P => [0, 1].map((i) => (1 - k) * (1 - k) * a[i] + 2 * k * (1 - k) * q[i] + k * k * b[i]) as P;
  return <g fill="none" strokeLinecap="round"><path d={d} stroke={INK} strokeWidth={w + 9} /><path d={d} stroke={c} strokeWidth={w} /><path d={d} stroke={hi} strokeWidth={w * 0.3} transform={`translate(${-w * 0.28},${w * 0.1})`} opacity={0.75} />
    {at.map((k, i) => { const p = pt(k), n = pt(k + 0.04); return <g key={i}>{deco(p, (Math.atan2(n[1] - p[1], n[0] - p[0]) * 180) / Math.PI, i)}</g>; })}</g>;
};
const Hand: React.FC<{p: P}> = ({p}) => <g transform={`translate(${p[0]},${p[1]})`} stroke={INK} strokeWidth={5}><circle r={17} fill={WHITE} /><path d="M8,-12 Q21,-19 19,-6" fill={WHITE} strokeLinecap="round" /></g>;
const BODY = 'M-42,-250 Q-56,-244 -58,-214 L-61,-120 Q-61,-104 -46,-104 L46,-104 Q61,-104 61,-120 L58,-214 Q56,-244 42,-250 Q0,-262 -42,-250Z';
/** shaggy hair behind the head: short spikes on top, long locks falling past the jaw */
const BACK = 'M4,-100 L20,-142 L32,-102 L64,-130 L62,-90 L104,-88 L86,-56 L124,-22 L94,-10 L120,38 L92,30 L108,80 L82,58 L88,112 L62,62 L-62,64 L-96,112 L-86,54 L-114,70 L-92,22 L-124,24 L-92,-20 L-122,-38 L-82,-64 L-96,-100 L-54,-94 L-50,-136 L-24,-104 L-10,-140Z';
const ZIG = 'M-90,30 L-74,76 L-64,20 L-52,60 L-40,12 L-28,68 L-17,4 L-7,48 L2,-22 L9,2 L20,-46 L33,-30 L45,-44 L55,-10 L63,-26 L78,70 L88,24';
const FRINGE = ZIG + ' L90,-20 Q84,-92 0,-98 Q-84,-92 -92,-20Z';
const Parasol = () => <g transform="translate(66,-398) rotate(24)" stroke={INK} strokeWidth={6} strokeLinejoin="round" strokeLinecap="round">
  <path d="M0,-60 L0,250" stroke={INK} strokeWidth={15} /><path d="M0,-60 L0,250" stroke="#55535f" strokeWidth={6} />
  <path d="M-190,34 Q-150,-92 0,-104 Q150,-92 190,34 Q158,16 127,36 Q95,16 64,38 Q32,18 0,38 Q-32,18 -64,38 Q-95,16 -127,36 Q-158,16 -190,34Z" fill={CLOTH} />
  <g fill="none" stroke="#5c5a6b" strokeWidth={4}><path d="M0,-100 Q-100,-60 -127,30M0,-100 Q-50,-50 -64,32M0,-100 L0,32M0,-100 Q50,-50 64,32M0,-100 Q100,-60 127,30" /></g>
  {[[-138, -14, 16], [-92, -38, 13], [-32, -22, 17], [30, -58, 12], [44, 0, 14], [94, -24, 17], [146, -4, 12]].map(([x, y, r], i) => <g key={i} stroke="none"><Bloom x={x} y={y} r={r} a={i * 31} /></g>)}
  <path d="M0,-104 L0,-124" strokeWidth={13} />
</g>;
const Tassel: React.FC<{x: number; y: number; l: number; w: number}> = ({x, y, l, w}) => <g transform={`translate(${x},${y}) rotate(${w})`} stroke={INK} strokeWidth={4}><path d={`M0,0 L0,${l}`} strokeWidth={5} />{[0.25, 0.5, 0.75].map((k) => <circle key={k} cy={l * k} r={6.5} fill={WHITE} />)}<path d={`M-5,${l} L5,${l} L10,${l + 38} L-10,${l + 38}Z`} fill={CLOTH} strokeLinejoin="round" /></g>;

export const Een: React.FC<EenP> = ({id, x, y, s = 1, flip, turn = 0, lean = 0, bob = 0, head = 0, aL = [-66, -120], aR = [66, -120], fL = [-24, 0], fR = [24, 0], face = {}, back, t, squash = 0, prop, cut, gear}) => {
  const {mouth = 'smile', brow = 0, lift = 0, lid = 0, eye = 1, look = [0, 0]} = face;
  const bendOf = (p: P, side: number) => (p[1] < -185 ? side : -side);
  const br = Math.sin(t * 2.6) * 2 + bob, hy = -332 + br * 1.4, sway = Math.sin(t * 2.1) * 1.5, ph = (t + id.length * 0.7) % 3.4, blink = ph < 0.13 ? 1 : 0;
  const ex = 6 + turn * 8, op = Math.max(0.06, (1 - lid) * (1 - blink)), w = 14 * eye, h = 20 * eye;
  const vine = (p: P, a: number, i: number) => <g><Leaf x={p[0]} y={p[1]} a={a + (i % 2 ? 40 : 145)} s={0.85} /><Leaf x={p[0]} y={p[1]} a={a + (i % 2 ? 95 : 90)} s={0.7} /></g>;
  const petal = (p: P, a: number, i: number) => <Bloom x={p[0] + (i % 2 ? 3 : -3)} y={p[1]} r={i % 2 ? 9 : 11} a={a + i * 25} />;
  const M = {smile: <path d="M-13,0 Q0,13 14,-1" />, flat: <path d="M-10,3 L11,3" />, smirk: <path d="M-12,5 Q4,10 16,-5" />, worry: <path d="M-12,8 Q0,-5 13,7" />,
    o: <ellipse cx={0} cy={3} rx={7} ry={9} fill="#7a2340" />, yawn: <ellipse cx={0} cy={2} rx={14} ry={16} fill="#7a2340" />, yell: <path d="M-20,-10 Q0,-19 20,-10 Q22,18 0,20 Q-22,18 -20,-10Z" fill="#7a2340" />,
    chew: <path d={`M-12,${3 + Math.sin(t * 16) * 2} Q0,${7 + Math.sin(t * 16) * 5} 13,${2 - Math.sin(t * 16) * 2}`} />}[mouth];
  const armL = <Limb a={[-42, -226 + br]} b={aL} l={62} w={28} bend={bendOf(aL, -1)} c="#dcd7e2" hi={WHITE} deco={vine} at={[0.25, 0.5, 0.74]} />;
  return <g transform={`translate(${x},${y}) scale(${(flip ? -s : s) * (1 + squash * 0.35)},${s * (1 - squash * 0.35)})`}>
    <defs><radialGradient id={`${id}h`} cx="0.62" cy="0.32" r="0.8"><stop offset="0" stopColor="#fffdfa" /><stop offset="1" stopColor="#ece6ea" /></radialGradient>
      <clipPath id={`${id}hc`}><circle cx={0} cy={hy} r={78} /></clipPath><clipPath id={`${id}bc`}><path d={BODY} /></clipPath><clipPath id={`${id}e`}><rect x={-30} y={h - 2 * h * op} width={60} height={2 * h * op + 2} /></clipPath></defs>
    {!cut && <ellipse cx={0} cy={4} rx={82} ry={13} fill="#0b0618" opacity={0.42} />}
    {gear && <g transform={`rotate(${lean + sway * 0.4},0,-110)`}><Parasol /><Tassel x={-88} y={-436} l={84} w={6 + sway} /><Tassel x={196} y={-318} l={96} w={-3 + sway} /><Tassel x={232} y={-296} l={62} w={-6 + sway} />
      <g transform="translate(40,-108) rotate(20)" stroke={INK} strokeWidth={5}><rect x={0} y={-9} width={148} height={18} rx={9} fill={CLOTH} /><path d="M18,-3 L128,-3" stroke={SHINE} strokeWidth={3} /><Bloom x={104} y={-10} r={20} a={10} line={3.5} /><Bloom x={138} y={10} r={24} a={40} line={3.5} /><Bloom x={150} y={-20} r={15} a={0} line={3.5} /></g></g>}
    {([[-18, fL], [18, fR]] as [number, P][]).map(([hx, f], i) => <Limb key={i} a={[hx, -112]} b={[f[0], f[1] - 24]} l={48} w={27} bend={-1} c={CLOTH} hi="#4d4b5d" deco={petal} at={i ? [0.2, 0.48, 0.76] : [0.4, 0.72]} />)}
    {[fL, fR].map((f, i) => <g key={i} transform={`translate(${f[0]},${f[1]})`} stroke={INK} strokeWidth={5} strokeLinejoin="round"><path d="M-17,-30 L16,-30 Q20,-20 32,-17 Q38,-12 37,-2 L-18,-2Z" fill={HAIR2} /><path d="M-18,-4 L37,-4" stroke={INK} strokeWidth={12} /><path d="M-17,-4 L36,-4" stroke={WHITE} strokeWidth={5} /></g>)}
    <g transform={`rotate(${lean},0,-110)`}>
      {!back && <>{armL}<Hand p={aL} /></>}
      <path d={BODY} transform={`translate(0,${br})`} fill={WHITE} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <g clipPath={`url(#${id}bc)`} transform={`translate(0,${br})`}><path d="M-90,-270 L-28,-270 Q-44,-170 -22,-96 L-90,-96Z" fill={SHADE} opacity={0.5} />
        <g fill="none" stroke={INK} strokeWidth={4.5} strokeLinecap="round"><path d="M62,-112 Q26,-128 40,-158 Q56,-184 36,-204" /><path d="M40,-158 Q26,-160 25,-149 Q29,-141 34,-148" /><path d="M-62,-214 Q-36,-212 -36,-190 Q-36,-176 -48,-178" /></g>
        {[[36, -204, 10], [42, -182, 70], [36, -172, -70], [38, -138, 75], [30, -130, -50], [54, -116, 20], [-40, -206, 140], [-36, -190, 100], [-52, -212, 10]].map(([lx, ly, a], i) => <Leaf key={i} x={lx} y={ly} a={a} s={0.95} />)}
        {!back && <g stroke={INK} strokeWidth={4} strokeLinejoin="round"><path d="M-3,-232 L13,-232 L22,-136 L6,-118 L-8,-136Z" fill={CLOTH} /><path d="M-3,-206 L15,-190 M-5,-180 L17,-162 M-7,-154 L19,-136" stroke="#77758a" strokeWidth={4} /></g>}</g>
      {!back && <g transform={`translate(0,${br})`} stroke={INK} strokeWidth={5} strokeLinejoin="round"><path d="M5,-236 L-34,-256 L-28,-222Z M5,-236 L40,-256 L36,-222Z" fill={WHITE} /><path d="M-7,-246 L17,-246 L13,-226 L-3,-226Z" fill={CLOTH} /></g>}
      {!back && <g fill="none" strokeLinecap="round">{[[INK, 8.5], ['#fff', 4]].map(([c, sw]) => <path key={c} stroke={c as string} strokeWidth={sw} d={`M-58,${hy + 50} Q-56,${-214 + br} -22,${-184 + br} M66,${hy + 48} Q58,${-196 + br} -22,${-184 + br} Q-40,${-160 + br} -28,${-112 + br}`} />)}</g>}
      {gear && <g transform={`translate(-34,${-128 + br}) rotate(20)`} stroke={INK} strokeWidth={5} strokeLinejoin="round"><rect x={-44} y={-10} width={84} height={20} rx={7} fill="#5b596a" /><path d="M-32,-9 L-20,9 M-20,-9 L-32,9 M-8,-9 L4,9 M4,-9 L-8,9 M16,-9 L28,9 M28,-9 L16,9" strokeWidth={3.5} /><rect x={38} y={-17} width={11} height={34} rx={5} fill="#c9c6d2" /></g>}
      <g transform={`rotate(${head},0,-262)`}><g transform={`translate(0,${hy})`} strokeLinejoin="round">
        <path d={BACK} fill={HAIR} stroke={INK} strokeWidth={6} />
        {!back && <><circle r={78} fill={`url(#${id}h)`} stroke={INK} strokeWidth={6} />
          <g clipPath={`url(#${id}hc)`} transform={`translate(0,${-hy})`}><path d={`M-90,${hy - 60} Q-52,${hy - 50} -44,${hy - 6} Q-26,${hy + 52} 40,${hy + 66} L30,${hy + 90} L-90,${hy + 90}Z`} fill={SHADE} opacity={0.55} /></g>
          <ellipse cx={ex + 46} cy={33} rx={11} ry={6} fill="#ff9a86" opacity={0.4} />
          <g transform={`translate(${ex + 28},6)`}><g clipPath={`url(#${id}e)`}><ellipse rx={w} ry={h} fill={INK} /><g transform={`translate(${look[0]},${look[1]})`}><ellipse cy={h * 0.3} rx={w * 0.7} ry={h * 0.52} fill="#c06a1e" /><ellipse cy={h * 0.52} rx={w * 0.46} ry={h * 0.24} fill="#ffb648" /><circle cy={h * 0.08} r={5 * eye} fill={INK} /><circle cx={4} cy={-h * 0.4} r={5 * eye} fill="#fff" /></g></g>
            {op < 0.9 && <path d={`M${-w - 3},${h - 2 * h * op} Q0,${h - 2 * h * op - 4} ${w + 3},${h - 2 * h * op}`} stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />}</g>
          <g transform={`translate(${ex + 6},43)`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round">{M}</g></>}
        {back ? <><circle r={84} fill={HAIR} /><path d="M-84,10 L-72,88 L-58,50 L-46,104 L-28,60 L-8,110 L8,62 L28,106 L44,54 L60,98 L70,52 L84,84 L84,10" fill={HAIR} stroke={INK} strokeWidth={5} /></> : <><path d={FRINGE} fill={HAIR} /><path d={ZIG} fill="none" stroke={INK} strokeWidth={5.5} /></>}
        <g fill={SHINE}><path d="M-4,-94 Q-50,-70 -58,0 Q-34,-52 -4,-94Z" /><path d="M4,-94 Q-22,-54 -24,14 Q-4,-42 4,-94Z" opacity={0.75} /><path d="M12,-94 Q54,-74 66,-30 Q42,-60 12,-94Z" /><path d="M20,-126 Q10,-108 14,-98 L24,-98Z M-48,-124 Q-46,-106 -38,-98 L-32,-104Z M60,-116 Q44,-104 40,-94 L50,-90Z M98,-82 Q74,-80 66,-74 L74,-66Z M-90,-92 Q-76,-78 -64,-76 L-70,-66Z M116,-26 Q98,-42 86,-44 L86,-30Z M-114,-40 Q-96,-46 -84,-46 L-86,-32Z M112,30 Q100,10 92,8 L90,20Z M-116,20 Q-100,4 -92,2 L-90,14Z M-88,92 Q-90,70 -84,60 L-78,64Z M82,94 Q86,74 80,62 L74,66Z" opacity={0.65} /></g>
        {!back && <path d={`M${ex + 12},${-26 - lift - brow * 7} Q${ex + 28},${-36 - lift} ${ex + 44},${-26 - lift + brow * 7}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />}
      </g></g>
      {back && armL}
      <Limb a={[42, -226 + br]} b={aR} l={62} w={28} bend={bendOf(aR, 1)} c={WHITE} hi="#ffffff" deco={vine} at={[0.2, 0.45, 0.7]} />
      {prop && <g transform={`translate(${aR[0]},${aR[1]})`}>{prop}</g>}<Hand p={aR} />{back && <Hand p={aL} />}
    </g></g>;
};
