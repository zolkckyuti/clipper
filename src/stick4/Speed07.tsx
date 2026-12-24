// Script 003, part 7: the silent phone call. Voice: stick/003-speed/p07.txt. Places: bedroom:bed park:{bench,benchw} kitchen:{wide,counter,ceiling} bath:bath
import React from 'react';
import vo from '../stick/speed_p07.json';
import {cl, ease, INK, lerp, pop, walk} from '../stick/rig';
import {cat, over, thing} from './cast';
import {Film, type Shot} from './film';
import {Big, End, heart, her, ICE, me, note, pr, Stop, SUN, wave, word, tame} from './flash';
import type {CardP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED07_S = vo.dur;
const ST = {sat: ICE + 0.1}, STOP = W(2, 2) + 0.3, GO = L[13].a - 0.14;
type EE = Parameters<typeof me>[0];
/** him with the phone at his ear */
const ear = (T: number, at: V, p: object = {}, still = false): CardP[] => [me({t: still ? 1 : T, aL: [-72, -130], aR: [82, -300], turn: -0.1, ...p} as EE, at, SUN), pr('phone', [at[0] + 0.45, at[1] - 0.012, at[2] + 1.34], 0.34, 0.2)];
const call = (T: number, p: object = {}): CardP[] => [her({t: T, aL: [-58, -128], aR: [80, -300], turn: -0.2, face: {mouth: 'talk', look: [0, 0]}, ...p}, [0.25, -0.75, 0]), pr('phone', [0.25 + 0.36, -0.95, 1.26], 0.32, 0.2)];
/** a beard that grows: k 0..1, drawn over his chin (head centre at -332) */
const beard = (at: V, k: number) => over('beard', <g transform="translate(6,-332)"><path d={`M-34,40 Q-40,${70 + 90 * k} -8,${76 + 150 * k} Q30,${70 + 100 * k} 52,38 Q30,62 8,62 Q-16,62 -34,40Z`} fill="#b9bccb" stroke={INK} strokeWidth={6} strokeLinejoin="round" /></g>, at);
const Ear = <g stroke={INK} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round"><path d="M-40,120 Q-90,40 -70,-60 Q-40,-150 40,-130 Q110,-100 90,-10 Q80,40 40,60 Q20,80 24,110 Q10,150 -40,120Z" fill="#fdfbf8" /><path d="M-34,-20 Q-30,-92 30,-84 Q66,-66 50,-14 Q36,20 0,20 Q-20,40 4,64" fill="none" /></g>;
const D0: V = [0.15, -1.45, 0];
export const SHOTS: Shot[] = [
  [0, ({u, T}) => ({bg: 'bed', mv: {o: [-0.05, 0, 0.3 + 0.3 * u], r: 0.004 * S(T * 60)}, cards: [me({t: T, turn: 0.4, aL: [-70, -128], aR: [98, -230], face: {mouth: 'smile', eye: 1.25, lift: 6, look: [8, 2]}}, D0, SUN), pr('phone', [0.62, -1.47, 1.1], 0.5, 0.08 * S(T * 50)), note('id', <>{word('YOUR CRUSH', 0, 40)}{word('calling...', 44, 34, '#1fa58f')}</>, 330, 130, [1.15, -1.4, 1.62], 0.95 * pop(u, 0.1, 0.25) + 0.001)]}), 'c', 'phone-buzz', 0.5],
  [W(0, 3) - 0.05, ({u, T}) => ({bg: 'bench', mv: {o: [0.05, 0.02, 0.4 + 0.2 * u], z: 1.15}, cards: call(T, {face: {mouth: 'flat', look: [0, 0]}})}), 'l', 'jorho-swish'],
  [L[1].a - 0.12, ({u, T}) => ({bg: 'bench', mv: {o: [0.1, 0.12, 1.0 + 0.3 * u], z: 1.45}, cards: call(T, {head: 4, face: {mouth: 'talk', brow: 0, look: [-3, 2]}})}), 'p', 'meme-dundun', 0.2],
  [W(1, 5) - 0.1, ({u, T}) => ({bg: 'bed', mv: {o: [0.1, 0.05, 0.7 + 0.2 * u], z: 1.4}, cards: ear(T, D0, {face: {mouth: 'worry', eye: 1.35, lift: 8, look: [4, 0]}})}), 'l', 'bass-boosted-vine-boom', 0.3],
  [L[2].a - 0.12, ({u, T}) => ({bg: 'bed', lit: 0.85, mv: {o: [0.05, -0.05, 1.0 + 0.4 * u], z: 1.55}, cards: [...ear(T, D0, {aL: [-50, -200], face: {mouth: 'worry', eye: 1.4, brow: 1, look: [0, 6]}}), heart(T, 2.6, [0.2, -1.65, 1.12], 0.6)]}), 'p', 'heartbeat-loud', 0.75],
  [STOP, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0, 0, 0.15 + 0.12 * u], z: 1.05}, cards: ear(T, D0, {face: {mouth: 'o', eye: 1.35, look: [lerp(-8, 8, ease(u / 0.9)), 0]}})}), 'c', 'mg-whoosh', 0.35],
  // what sound is
  [L[3].a - 0.12, ({u, T}) => ({bg: 'bench', mv: {o: [0.5, 0.02, 0.5 + 0.15 * u], z: 1.1}, cards: call(T), threads: [wave(T, [0.8, -0.8, 1.1], [2.6, -0.8, 1.1], 5, 0.16, 2.4)]}), 'c', 'jorho-swish'],
  [W(3, 3) - 0.05, ({u, T}) => ({bg: 'fount', mv: {o: [0.0, -0.1, 0.9 + 0.2 * u], z: 1.2}, cards: [splash0(T)], threads: [wave(T, [-1.9, -0.6, 1.5], [1.9, -0.6, 1.5], 4, 0.2, 1.2, 7)]}), 'l', 'mg-shimmer', 0.25],
  [L[4].a - 0.12, ({u, T}) => ({bg: 'bench', mv: {o: [0.35, 0.14, 1.3 + 0.15 * u], z: 1.5}, cards: call(T), threads: [wave(T, [0.72, -0.8, 1.22], [1.9, -0.8, 1.22], 14, 0.1, 9, 4)]}), 'p', 'jorho-swish'],
  [W(4, 5) - 0.05, ({u, T}) => ({bg: 'path', mv: {o: [0, 0, 0.1 + 0.1 * u]}, cards: [], threads: [wave(T, [-2.2, 0, 1.45], [2.5, 0, 1.45], 26, 0.3, 14, 5)]}), 'c', 'scan-beep', 0.25],
  [L[5].a - 0.12, ({u, T}) => ({bg: 'path', sat: lerp(1, ICE, ease(u / 1.2)), mv: {o: [0, 0, 0.1 + 0.1 * u]}, cards: [], threads: [wave(T * lerp(1, 0.05, ease(u / 1.4)), [-2.2, 0, 1.45], [2.5, 0, 1.45], lerp(26, 2, ease(u / 1.5)), 0.3, lerp(14, 1, ease(u / 1.4)), 5)]}), 'c', 'rev-whoosh', 0.4],
  [W(5, 6) - 0.05, ({u, T}) => ({bg: 'path', ...ST, mv: {o: [0.2, 0, 0.3 + 0.1 * u], z: 1.1}, cards: [], threads: [wave(T * 0.03, [-2.2, 0, 1.45], [2.5, 0, 1.45], 0.7, 0.16, 1, 5)]}), 'p', 'meme-trombone', 0.18],
  [L[6].a - 0.12, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.05, 0.05, 0.7 + 0.15 * u], z: 1.3}, cards: [thing('ear', Ear, [-110, -170, 220, 330], [0.75, -1.6, 1.25], 1.25), me({t: T, turn: 0.4, aL: [-72, -130], aR: [70, -190], face: {mouth: 'flat', eye: 1.15, look: [8, 0]}}, [-0.45, -1.5, 0], SUN)], threads: [wave(T * 0.03, [-0.1, -1.7, 1.25], [0.55, -1.7, 1.25], 0.5, 0.05, 1, 5)]}), 'c', 'error', 0.18],
  [L[7].a - 0.12, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.05, 0.08, 0.85 + 0.15 * u], z: 1.45}, cards: [thing('ear', <>{Ear}<g transform={`scale(${pop(u, 0.25, 0.25)})`}><path d="M-120,-120 L120,120 M120,-120 L-120,120" stroke="#e23b3b" strokeWidth={34} strokeLinecap="round" /></g></>, [-150, -170, 300, 330], [0.35, -1.6, 1.25], 1.35)]}), 'p', 'chalk-scratch', 0.3],
  [L[8].a - 0.12, ({u, T}) => ({bg: 'bench', ...ST, mv: {o: [0.05, 0.1, 0.9 + 0.15 * u], z: 1.4}, cards: [{...call(1, {still: true, face: {mouth: 'o', look: [0, 0]}})[0], sat: 0.45}, call(1)[1]]}), 'l', 'jorho-swish'],
  [L[9].a - 0.12, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.0, 0.1, 1.2 + 0.2 * u], z: 1.7}, cards: ear(T, D0, {face: {mouth: 'flat', eye: 1.3, look: [0, 0]}})}), 'p'],
  [L[10].a - 0.12, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.05, -0.05, 0.6 + 0.2 * u], z: 1.3}, cards: [...ear(T, D0, {aL: [-50, -200], face: {mouth: 'worry', eye: 1.3, brow: 1, look: [5, 0]}}), heart(T, 1.6 + u, [0.2, -1.65, 1.08], lerp(0.45, 0.95, cl(u / 1.6)))]}), 'c', 'heartbeat-loud', 0.5],
  [W(10, 8) - 0.05, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.15, 0.08, 1.0 + 0.2 * u], z: 1.5}, cards: ear(T, D0, {lean: 6, aL: [-40, -290], face: {mouth: 'yell', eye: 1.2, brow: 1, look: [7, 0]}}), threads: [wave(T * 0.03, [0.6, -1.6, 1.36], [1.5, -1.6, 1.36], 0.5, 0.03, 1, 5)]}), 'p', 'crickets', 0.25],
  // an hour in seven pictures
  [L[11].a + 0.02, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [-0.1, 0, 0.1 + 0.05 * u]}, cards: ear(T * 1.3, [lerp(-0.7, 0.8, 0.5 - 0.5 * Math.cos(u * 3.4)), -1.45, 0], {...walk(T * 5, 40), aL: [-72, -130], aR: [82, -300], face: {mouth: 'flat', brow: 1, look: [6, 4]}})}), 'c', 'clock-tick', 0.5],
  [W(11, 4) - 0.05, ({u, T}) => ({bg: 'fridge', ...ST, mv: {o: [0.1, 0.05, 0.05 + 0.1 * u]}, cards: ear(T, [-0.75, -1.05, 0], {turn: -0.5, lean: -12, head: -8, face: {mouth: 'flat', lid: 0.45, look: [0, 5]}})}), 'l', 'clock-tick', 0.55],
  [W(11, 6) + 0.1, ({u, T}) => ({bg: 'counter', ...ST, mv: {o: [0.0, 0, 0.06 * u]}, cards: [cat({t: 1, lid: 0.3, look: [6, 0]}, [0.94, -0.5, 0.912], 0.57, undefined, {sat: 0.4}), ...ear(T, [0.05, -0.95, 0], {turn: 0.3, face: {mouth: 'yawn', lid: 0.7}}).slice(0, 1)]}), 'c', 'clock-tick', 0.6],
  [W(11, 9) - 0.02, ({u, T}) => { const p: V = [-0.1, -1.5, 0]; return {bg: 'bed', ...ST, mv: {o: [-0.05, 0.05, 0.9 + 0.1 * u], z: 1.4}, cards: [...ear(T, p, {face: {mouth: 'flat', lid: 0.3, look: [0, 0]}}), beard(p, ease(u / 0.9))]}; }, 'c', 'clock-tick', 0.65],
  [W(11, 13) - 0.05, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [-0.1, -0.1, 0.2 + 0.1 * u], z: 1.1}, cards: [me({t: T, aL: [-90, -128], aR: [90, -300], fL: [-20, 0], fR: [20, 0], face: {mouth: 'worry', eye: 1.1, look: [0, 4]}}, [0.85, -1.75, 0.8], SUN, {roll: Math.PI / 2, sh: undefined}), pr('phone', [-0.55, -1.9, 1.16], 0.32, 1.3)]}), 'c', 'clock-tick', 0.7],
  [W(11, 16) + 0.1, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.0, 0.05, 0.6 + 0.1 * u], z: 1.25}, cards: [me({t: T, turn: 0.4, aL: [-90, -200], aR: [110, -270 + 8 * S(T * 12)], face: {mouth: 'worry', brow: 1, look: [7, 0]}}, [-0.5, -1.45, 0], SUN), note('why', <>{word('SHE HATES ME', -66, 40)}{word('yes', -10, 40, '#e2574c')}{word('YES', 38, 52, '#e2574c')}{word('maybe', 84, 36)}</>, 360, 230, [0.65, -1.4, 1.25], 1.25, 0.03)]}), 'l', 'pen-scribble', 0.4],
  [W(11, 19) + 0.12, ({u, T}) => ({bg: 'bed', ...ST, mv: {o: [0.05, 0.12, 1.3 + 0.2 * u], z: 1.8}, cards: ear(T, D0, {face: {mouth: 'worry', eye: 1.35, brow: 1, look: [0, 0]}})}), 'p', 'meme-violin', 0.2],
  [L[12].a - 0.12, ({u, T}) => ({bg: 'bed', sat: lerp(ICE + 0.1, 0.6, cl(u / 1.8)), mv: {o: [0.05, -0.05, 0.7 + 0.2 * u], z: 1.35}, cards: [...ear(T, D0, {aL: [-50, -190], face: {mouth: 'o', lid: 0.5, look: [0, 5]}}), heart(T, lerp(2, 0.8, cl(u / 1.6)), [0.2, -1.65, 1.08], 0.55)]}), 'c', 'heartbeat-loud', 0.4],
  [GO, ({u, T}) => ({bg: 'bench', mv: {o: [0.05, 0.08, 0.7 + 0.25 * u], z: 1.3}, cards: call(T, {head: 4 * S(T * 3), aL: [-104, -200 + 12 * S(T * 7)], face: {mouth: 'talk', look: [3, -2]}}), threads: [wave(T, [0.75, -0.8, 1.2], [2.0, -0.8, 1.2], 7, 0.1, 5, 4)]}), 'c', 'jorho-pop', 0.35],
  [W(13, 6) - 0.05, ({u, T}) => ({bg: 'bed', mv: {o: [0.05, 0.1, 1.0 + 0.2 * u], z: 1.6}, cards: ear(T, D0, {face: {mouth: 'flat', eye: 1.2, lid: 0.1, look: [0, 0]}})}), 'p', 'vine-boom', 0.35],
];
/** small rings on the fountain water that travel outward */
function splash0(T: number): CardP { return thing('rip', <g>{[0, 1, 2].map((i) => { const k = (T * 0.8 + i / 3) % 1; return <ellipse key={i} rx={40 + 380 * k} ry={8 + 60 * k} fill="none" stroke="#fff" strokeWidth={7} opacity={1 - k} />; })}</g>, [-440, -90, 880, 180], [0, -1.1, 0.54], 1.72); }

export const ALL = tame(SHOTS, {0: ['een+id', 0, 0.12, 1.75], 1: ['crush', 0, 0.2, 1.9], 2: ['crush', 0, 0.1, 1.3], 3: ['een', 0, 0.12, 1.35], 4: ['een', 0, 0.12, 1.2], 6: ['crush', -0.3, 0.2, 1.8], 8: ['crush', -0.25, 0.1, 1.35], 14: ['crush', 0, 0.12, 1.4], 15: ['een', 0, 0.08, 1.15], 16: ['een', 0, 0.12, 1.45], 17: ['een', -0.15, 0.1, 1.3], 21: ['een', 0, 0.2, 1.5], 23: ['een+why', 0, 0.02, 1.85], 24: ['een', 0, 0.05, 1.0], 25: ['een', 0, 0.12, 1.35], 26: ['crush', -0.2, 0.15, 1.6], 27: ['een', 0, 0.08, 1.15]});
export const Speed07: React.FC = () => <Film vo={vo as never} wav="stick/speed_p07.wav" shots={ALL} over={(t) => <><Stop t={t} at={STOP} /><Stop t={t} at={GO} back /><Big t={t} a={W(4, 4)} b={L[5].a - 0.12} s="200 per second" size={110} /><Big t={t} a={W(5, 5)} b={L[6].a - 0.12} s="2 per second" size={110} /><Big t={t} a={W(7, 2)} b={L[8].a - 0.12} s="below 20 = silence" size={100} /><End t={t} dur={vo.dur} /></>}
  sounds={[]} music={[[0, STOP - 0.4, 'blue-yung-kai', 0.12], [L[3].a - 0.1, L[5].b, 'Investigations', 0.1], [GO, vo.dur, 'Curb_Credits', 0.14]]} />;
