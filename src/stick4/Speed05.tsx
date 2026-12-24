// Script 003, part 5: the empty table. Voice: stick/003-speed/p05.txt. Places: rest:{restx,rest,restc,resth,restd,restw,restt}
import React from 'react';
import vo from '../stick/speed_p05.json';
import {cl, ease, INK, lerp, walk} from '../stick/rig';
import {thing} from './cast';
import {Film, type Shot} from './film';
import {Big, End, flame, guests, her, me, pr, REST, seatC, seatE, watch, tame} from './flash';
import type {CardP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED05_S = vo.dur;
const R = {lit: 1.35}, puddle = (p: V, k: number): CardP => thing('pud', <g><ellipse rx={150 * k} ry={24 * k} fill="#a9def7" opacity={0.75} stroke={INK} strokeWidth={5} /><ellipse cx={-30 * k} cy={-5} rx={50 * k} ry={6} fill="#fff" opacity={0.8} /></g>, [-170, -40, 340, 80], p, 1.72);
const DOORP: V = [1.95, 2.75, 0];
export const SHOTS: Shot[] = [
  [0, ({u, T}) => ({bg: 'restx', mv: {o: [-0.1, 0, 0.8 + 0.4 * u], z: 1.1}, cards: [me({t: T, wet: true, back: true, ...walk(T * 4.4, 40), aL: [-74, -128], aR: [74, -128]}, [lerp(-0.9, 0, ease(u / 1.4)), lerp(-1.7, -0.7, ease(u / 1.4)), 0])]}), 'c', 'clock-tick', 0.5],
  [W(0, 2) - 0.15, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0, 0.1, 0.5 + 0.1 * u], z: 1.3}, cards: watch(7, 0, [0, -0.9, 1.16], 1.0, 0.03 * S(T * 5), 0)}), 'p', 'ding', 0.35],
  [L[1].a - 0.12, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.5, 0, 0.1 + 0.2 * u], z: 1.25}, cards: [...guests(T).slice(0, 2), flame(T), me({t: T, wet: true, aL: [-96, -128], aR: [96, -128], face: {mouth: 'flat', eye: 1, look: [0, 0]}}, [1.25, 1.0, 0], REST), puddle([1.25, 0.9, 0.01], cl(u / 0.8))]}), 'c', 'crickets', 0.3],
  [L[2].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.05, 0, 0.1 + 0.3 * u]}, cards: [flame(T), seatE({t: T, wet: true, aL: [-52, -184], aR: [50, -184], face: {mouth: 'smile', eye: 1.1, look: [6, 0]}})]}), 'l', 'jorho-whoosh', 0.25],
  [W(2, 7) - 0.05, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.1, 0.08, 0.35 + 0.15 * u], z: 1.35}, cards: [flame(T), seatE({t: T, wet: true, aL: [-52, -184], aR: [96, -300 - 8 * S(T * 12)], face: {mouth: 'smirk', eye: 1.15, brow: -1, look: [4, 0]}})]}), 'p', 'meme-tada', 0.25],
  [L[3].a - 0.12, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.05, -0.02, 0.05 + 0.3 * u]}, cards: [flame(T), ...guests(T).slice(2)]}), 'c', 'record-scratch', 0.16],
  [L[4].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.1, 0.05, 0.4 + 0.1 * u], z: 1.35}, cards: [flame(T), seatE({t: T, wet: true, head: 10, aL: [-52, -184], aR: [46, -238], face: {mouth: 'flat', lift: 8, eye: 1.05, look: [7, 0]}})]}), 'l', 'huh-cat', 0.14],
  [L[5].a - 0.12, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.05, 0.02, 0.1 + 0.1 * u], z: 1.05}, cards: [...guests(T).slice(0, 2), flame(T), seatE({t: T, wet: true, aL: [-52, -184], aR: [50, -184], face: {mouth: 'flat', look: [8, 0]}}), {...seatC({t: 1, aL: [-52, -190], aR: [40, -186], face: {mouth: 'smile', look: [-6, 0]}}), op: 0.42 + 0.08 * S(T * 5), sh: undefined}]}), 'c', 'mg-shimmer', 0.3],
  [L[6].a - 0.1, ({u, T}) => ({bg: 'restw', ...R, mv: {o: [0.1, 0, 0.3 + 0.2 * u]}, cards: [...guests(T), flame(T), seatE({t: T, turn: 0.8, aL: [-52, -184], aR: [50, -184], face: {mouth: 'flat', look: [6, 0]}})]}), 'c', 'clock-tick', 0.6],
  [L[7].a - 0.12, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.05, 0.1, 0.5 + 0.1 * u], z: 1.3}, cards: [...watch(7, 11, [0.16, -0.9, 1.14], 0.95, 0.04 * S(T * 3), u * 6), me({t: T, turn: 0.4, aL: [-60, -140], aR: [60, -190], face: {mouth: 'flat', look: [8, 5]}}, [-0.62, -0.6, -0.1], REST)]}), 'l', 'clock-tick', 0.7],
  [L[8].a - 0.12, ({u, T}) => ({bg: 'restd', ...R, mv: {o: [0, 0, 0.2 + 0.5 * u]}, cards: []}), 'l', 'crickets', 0.25],
  // half an hour in four pictures
  [L[9].a - 0.12, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [-0.1 + 0.1 * u, 0.02, 0.25]}, cards: [...guests(T * 6), flame(T), seatE({t: T, head: 14, lean: 4, aL: [-52, -184], aR: [40, -226], face: {mouth: 'flat', lid: 0.45, look: [6, 2]}})]}), 'c', 'clock-tick', 0.6],
  [L[9].a + 0.36, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [-0.35, 0.02, 0.5], z: 1.1}, cards: [...guests(T * 6).slice(1), flame(T), seatE({t: T, aL: [-86, -300 + 4 * S(T * 9)], aR: [86, -300], prop: undefined, face: {mouth: 'yawn', lid: 0.8}})]}), 'c', 'clock-tick', 0.7],
  [L[9].a + 0.82, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [-0.2, -0.05, 0.7 + 0.1 * u], z: 1.2}, cards: [...guests(T * 6).slice(2), flame(T), seatE({t: T, lean: 16, head: 26, aL: [-20, -170], aR: [60, -178], face: {mouth: 'flat', lid: 1}})]}), 'c', 'clock-tick', 0.8],
  [L[10].a - 0.14, ({u, T}) => { const k = ease(u / 1.5), at: V = [lerp(2.15, 1.75, k), lerp(3.2, 1.9, k), 0]; return {bg: 'restd', ...R, mv: {o: [0.05, 0, 0.5 + 0.2 * u], z: 1.1}, cards: [her({t: T, ...walk(T * 4.4, 30), aL: [-60, -128], aR: [60, -128], hw: 0.1, face: {mouth: 'smile', look: [-3, 0]}}, at, REST)]}; }, 'c', 'ding-2', 0.35],
  [W(10, 3) + 0.25, ({u, T}) => ({bg: 'restd', ...R, mv: {o: [0.8, 0.0, 1.3 + 0.2 * u], z: 1.25}, cards: [her({t: T, ...walk(T * 4.4, 30), aL: [-60, -128], aR: [64, -196], face: {mouth: 'smile', look: [5, 6]}}, [1.75, lerp(2.0, 1.6, u), 0], REST), pr('phone', [1.98, lerp(1.95, 1.55, u), 0.84], 0.3, 0.1)]}), 'p', 'jorho-pop', 0.25],
  [L[11].a - 0.12, ({u, T}) => ({bg: 'restd', ...R, mv: {o: [0.8, 0.04, 1.6 + 0.15 * u], z: 1.35}, cards: [her({t: T, aL: [-66, -140], aR: [66, -140], lean: -3 * ease(u / 0.3), face: {mouth: 'o', eye: 1.25, lift: 8, look: [-7, 0]}}, [1.7, 1.7, 0], REST)]}), 'l', 'vine-boom', 0.3],
  [W(11, 3) + 0.15, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.3, 0.02, 0.05 + 0.15 * u]}, cards: [...guests(T).slice(0, 2), flame(T), seatE({t: T, turn: 0.9, aL: [-52, -184], aR: [96, -290 + 8 * S(T * 11)], face: {mouth: 'smile', eye: 1.2, look: [8, -1]}}), her({t: T, turn: -0.6, aL: [-60, -130], aR: [60, -130], face: {mouth: 'o', eye: 1.2, look: [-7, 1]}}, [1.55, 0.75, 0], REST)]}), 'c', 'jorho-swish'],
  [L[12].a - 0.12, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.0, 0.05, 0.3 + 0.2 * u], z: 1.2}, cards: [flame(T), her({t: T, turn: -0.4, aL: [-60, -130], aR: [56, -200], head: 4, face: {mouth: 'talk', eye: 1.1, lift: 5, look: [-6, 0]}}, [0.8, 0.45, 0], REST)]}), 'l', 'jorho-whoosh', 0.25],
  [L[13].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.08, 0.06, 0.35 + 0.2 * u], z: 1.35}, cards: [flame(T), seatE({t: T, bob: -5 * Math.abs(S(T * 8)), aL: [-104, -250], aR: [104, -250], face: {mouth: 'smirk', eye: 1.1, lid: 0.15, brow: -1, look: [4, 0]}})]}), 'p', 'crowd-cheer', 0.14],
  [W(13, 5) - 0.05, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.05, 0.02, 0.45 + 0.2 * u], z: 1.45}, cards: [flame(T), seatC({t: T, turn: -0.1, aL: [-54, -186], aR: [30, -204], head: 7, face: {mouth: 'flat', eye: 1.05, look: [2, 8]}}), pr('phone', [0.86, 0.0, 0.92], 0.3, 0.1)]}), 'l', 'mg-shimmer', 0.25],
  [W(13, 9) + 0.1, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.05, 0.06, 0.65 + 0.2 * u], z: 1.7}, cards: [flame(T), seatC({t: T, turn: -0.3, aL: [-54, -186], aR: [30, -194], head: -3, face: {mouth: 'smirk', eye: 1.05, look: [-7, 0]}})]}), 'p', 'jorho-ting', 0.25],
  [L[14].a + 0.0, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0, 0.1, 0.55 + 0.1 * u], z: 1.45}, cards: watch(7, 30, [0, -0.9, 1.16], 1.05, 0, u * 6)}), 'p', 'bass-boosted-vine-boom', 0.35],
];

export const ALL = tame(SHOTS);
export const Speed05: React.FC = () => <Film vo={vo as never} wav="stick/speed_p05.wav" shots={ALL} over={(t) => <><Big t={t} a={L[9].a} b={L[9].a + 0.36} s="7:10" x={1210} y={150} /><Big t={t} a={L[9].a + 0.36} b={L[9].a + 0.82} s="7:20" x={1210} y={150} /><Big t={t} a={L[9].a + 0.82} b={L[10].a - 0.14} s="7:29" x={1210} y={150} /><End t={t} dur={vo.dur} /></>}
  sounds={[]} music={[[0, L[3].a - 0.12, 'Fluffing_a_Duck', 0.1], [L[5].a, L[10].a - 0.14, 'Jeopardy_Think', 0.09], [L[10].a, vo.dur, 'blue-yung-kai', 0.13]]} />;
