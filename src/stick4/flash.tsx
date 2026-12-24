// Shared by all parts of script 003 (stick/003-speed): the cast on its marks in each set, the frozen world, heart, watch, steam, bus, on-screen maths.
// Frozen world: background and everybody but Een lose most of their colour (sat) and do not move; he keeps his colour.
import React from 'react';
import {Crush, type CrushP, Doc, Dog, Parrot, Pigeon} from '../stick/crew';
import {T as Txt} from '../stick/HalfOpen';
import {cl, ease, INK, lerp, pop} from '../stick/rig';
import {CT, flat, KT, thing} from './cast';
import {BOX, een as een0, prop} from './film';
import type {CardP, ThreadP, V} from './world';
const S = Math.sin;
export type EP = Parameters<typeof een0>[0]; export type CP = Partial<CrushP> & {t: number}; export type DP = Partial<Parameters<typeof Doc>[0]> & {t: number};
export const ICE = 0.22, CUT = -0.08;
export const REST: V = [1, 0.9, 0.78], SUN: V = [1, 0.95, 0.86], CLIN: V = [0.96, 0.98, 0.95];
const shadow = (z = 0): CardP['sh'] => ({o: [0, 0.02, 0.012 - z], a: 0.42 * cl(1 - z / 2), b: 9 + z * 6, flat: true});
export const me = (p: EP, at: V, tint: V = SUN, more: Partial<CardP> = {}): CardP => een0(p, {p: at, tint, sh: shadow(), ...more});
export const CBOX: CardP['box'] = [-290, -490, 560, 510];
/** Your Crush; ice = the frozen world */
export const her = (p: CP, at: V, tint: V = SUN, ice = false, more: Partial<CardP> = {}): CardP => ({key: 'crush', box: CBOX, px: 3, h: 1.64, p: at, tint, sh: shadow(), sat: ice ? ICE + 0.2 : 1, el: <Crush id="c" x={0} y={0} {...p} still={ice || p.still} />, ...more});
export const doc = (p: DP, at: V, tint: V = CLIN, more: Partial<CardP> = {}): CardP => ({key: 'doc', box: CBOX, px: 3, h: 1.76, p: at, tint, sh: shadow(), el: <Doc id="d" x={0} y={0} {...p} />, ...more});
export const dog = (p: Parameters<typeof Dog>[0], at: V, h = 0.95, tint = CT, more: Partial<CardP> = {}): CardP => ({key: 'dog', box: [-200, -330, 380, 340], px: 3, h, p: at, tint, sh: flat(0.42), el: <Dog {...p} />, ...more});
export const pigeon = (flap: number, at: V, h = 0.8, more: Partial<CardP> = {}): CardP => ({key: 'pig', box: [-120, -190, 250, 240], px: 3, h, p: at, tint: CT, el: <Pigeon flap={flap} />, ...more});
export const parrot = (t: number, look: number, at: V, h = 0.9, more: Partial<CardP> = {}): CardP => ({key: 'par', box: [-120, -260, 240, 340], px: 3, h, p: at, tint: CLIN, el: <Parrot t={t} look={look} />, ...more});
export const pr = (name: string, p: V, size: number, roll = 0, more: Partial<CardP> = {}): CardP => prop(name, p, size, roll, {tint: CT, ...more});
/** the heart that starts it all: beats n times a second */
export const Heart: React.FC<{k: number; c?: string}> = ({k, c = '#ff3d4a'}) => <g transform={`scale(${k})`} stroke={INK} strokeWidth={8} strokeLinejoin="round"><path d="M0,60 Q-90,0 -72,-46 Q-46,-84 0,-40 Q46,-84 72,-46 Q90,0 0,60Z" fill={c} /><path d="M-48,-40 Q-34,-54 -20,-46" stroke="#fff" strokeWidth={9} fill="none" strokeLinecap="round" /></g>;
export const heart = (t: number, hz: number, p: V, h: number, more: Partial<CardP> = {}): CardP => { const k = (t * hz) % 1; return thing('heart', <Heart k={1 + 0.28 * Math.exp(-k * 5) * (k < 0.02 ? 0 : 1)} />, [-120, -110, 240, 220], p, h, {px: 3, ...more}); };
/** steam / smoke rising from a point: n puffs, dark 0..1 */
export const smoke = (t: number, p: V, h = 0.9, n = 6, dark = 0, key = 'smk'): CardP => ({key, box: [-120, -400, 240, 420], px: 2, h, p, tint: CT, el: <g>{Array.from({length: n}, (_, i) => { const k = (t * 0.55 + i / n) % 1, x = S(i * 2.4 + k * 5) * (18 + 34 * k); return <circle key={i} cx={x} cy={-k * 330} r={14 + 34 * k} fill={dark > 0.5 ? '#6b6470' : '#f4f1f4'} opacity={0.75 * S(Math.PI * cl(k * 1.05))} />; })}</g>});
/** watch in close-up with drawn hands: hh, mm; size in metres */
export const watch = (hh: number, mm: number, p: V, size: number, roll = 0, ss = 0): CardP[] => { const u = 410 / 3.86, hand = (a: number, l: number, w: number, c: string) => <g transform={`rotate(${a})`}><path d={`M0,14 L0,${-l * u}`} stroke={c} strokeWidth={w} strokeLinecap="round" /></g>; return [pr('watch', p, size, roll), {key: 'hands', box: [-205, -205, 410, 410], px: 3, h: size, roll, p: [p[0], p[1] - 0.01, p[2]], tint: CT, el: <g>{hand((hh + mm / 60) * 30, 0.4, 11, '#221a30')}{hand(mm * 6, 0.6, 8, '#221a30')}{hand(ss * 6, 0.62, 3, '#e23b3b')}<circle r={7} fill="#e23b3b" /></g>}]; };
export const speech = (key: string, s: string, p: V, h = 1): CardP => thing(key, <g><rect x={-200} y={-70} width={400} height={140} rx={40} fill="#fff" stroke={INK} strokeWidth={8} /><text y={24} textAnchor="middle" fontSize={64} fontWeight={800} fontFamily="Montserrat, Arial" fill={INK}>{s}</text></g>, [-210, -80, 420, 160], p, h);
/** big label drawn over the picture (not part of the scene): numbers and "our maths" */
export const Big: React.FC<{t: number; a: number; b: number; s: string; sub?: string; x?: number; y?: number; size?: number}> = ({t, a, b, s, sub, x = 960, y = 200, size = 130}) => t < a || t > b ? null : <><Txt x={x} y={y} size={size} k={lerp(0.7, 1, pop(t, a, 0.18))}>{s}</Txt>{sub && <Txt x={x} y={y + size * 0.62} size={size * 0.36} k={lerp(0.7, 1, pop(t, a + 0.1, 0.18))}>{sub}</Txt>}</>;
/** the clock that shows felt time against real time while the world stands still */
export const Felt: React.FC<{t: number; a: number; b: number; from: number; to: number}> = ({t, a, b, from, to}) => { if (t < a || t > b) return null; const v = lerp(from, to, (t - a) / (b - a)); return <g opacity={cl((t - a) / 0.2)}><rect x={1390} y={60} width={470} height={150} rx={24} fill="#120e22" opacity={0.72} /><text x={1625} y={120} textAnchor="middle" fontSize={38} fontWeight={800} fontFamily="Montserrat, Arial" fill="#fff">REAL TIME {(v / 100).toFixed(2)} s</text><text x={1625} y={182} textAnchor="middle" fontSize={48} fontWeight={800} fontFamily="Montserrat, Arial" fill="#ffd84a">YOU {Math.floor(v / 60)}:{String(Math.floor(v % 60)).padStart(2, '0')}</text></g>; };
export const End: React.FC<{t: number; dur: number}> = ({t, dur}) => t > dur - 0.1 ? <rect width={1920} height={1080} fill="#000" /> : null;
/** white flash plus ring when the world stops or starts */
export const Stop: React.FC<{t: number; at: number; back?: boolean}> = ({t, at, back}) => { const u = t - at; if (u < 0 || u > 0.5) return null; const k = ease(u / 0.5); return <><rect width={1920} height={1080} fill={back ? '#fff3d6' : '#dff0ff'} opacity={0.7 * (1 - cl(u / 0.22))} /><circle cx={960} cy={540} r={(back ? 1 - k : k) * 1200} fill="none" stroke="#fff" strokeWidth={26 * (1 - k)} opacity={0.8} /></>; };
// ---- restaurant: table in the middle, he left, she right (tools/bl/rest.py)
export const seatE = (p: EP, more: Partial<CardP> = {}): CardP => me({fL: [-32, -4], fR: [26, 0], turn: 0.6, ...p}, [-0.72, 0.12, 0], REST, more);
export const seatC = (p: CP, ice = false, more: Partial<CardP> = {}): CardP => her({fL: [-16, 0], fR: [22, -4], turn: -0.5, ...p}, [0.74, 0.12, 0], REST, ice, more);
/** candle flame on the table */
export const flame = (t: number, p: V = [0, 0.015, 0.955], h = 0.16, still = false): CardP => { const f = still ? 0 : S(t * 17) * 3 + S(t * 7.3) * 4; return thing('flame', <g><ellipse cy={-26} rx={40} ry={52} fill="#ffb84a" opacity={0.25} /><path d={`M0,0 Q-17,-16 ${-6 + f * 0.4},-40 Q${f},-62 ${f * 1.3},-70 Q${10 + f},-46 12,-34 Q18,-12 0,0Z`} fill="#ffc94a" /><path d={`M0,-4 Q-7,-14 ${f * 0.5},-36 Q9,-16 0,-4Z`} fill="#fff6d8" /></g>, [-50, -90, 100, 100], p, h); };
// ---- the bus street (street:{curb,lane,kerbx}); kerb at x = 25, the bus lane is x = 22.7, traffic comes from the north (+y)
export const HZ = 0.0015;
/** bus with its front at y: view f = seen from the pavement ahead of it, n = straight on, r = from the road side */
export const bus = (y: number, v: 'busf' | 'busn' | 'busr' = 'busf', ice = true): CardP => ({...pr(v, [22.6, y + (v === 'busn' ? 0.6 : v === 'busr' ? 5.9 : 2.6), 1.72], v === 'busn' ? 12.73 : 12.73), key: 'bus', px: 2.7, sat: ice ? ICE + 0.25 : 1, sh: undefined});
export const mote = (n: number, c: V, s: V, t: number, a = 0.5): ThreadP[] => Array.from({length: n}, (_, i) => { const q: V = [c[0] + S(i * 12.9) * s[0], c[1] + S(i * 78.2) * s[1], c[2] + S(i * 37.7 + t * 0.05) * s[2]]; return {pts: [q, [q[0] + 0.006, q[1], q[2] + 0.006]] as V[], w: 2.6, a: a * (0.5 + 0.5 * S(i * 5.1)), col: [1, 0.86, 0.6]}; });
/** a sound wave between a and b: n waves, height amp, moving at v */
export const wave = (t: number, a: V, b: V, n: number, amp: number, v = 1, w = 5, col: V = [1, 0.85, 0.3]): ThreadP => ({pts: Array.from({length: 120}, (_, i) => { const k = i / 119; return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k) + amp * S((k * n - t * v) * Math.PI * 2) * S(k * Math.PI)] as V; }), w, a: 1, col});
export {BOX, CT, KT};
