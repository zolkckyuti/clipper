// Script 003, part 6: the three-second smile. Only she keeps her colour. Voice: stick/003-speed/p06.txt. Places: rest:{rest,restc,resth,restw,restt}
import React from 'react';
import vo from '../stick/speed_p06.json';
import {cl, ease, INK, lerp, seg} from '../stick/rig';
import {thing} from './cast';
import {Film, type Shot} from './film';
import {End, Felt, flame, guests, heart, ICE, mote, note, seatC, seatE, Stop, tame} from './flash';
import type {CardP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED06_S = vo.dur;
const R = {lit: 1.4}, ST = {lit: 1.45, sat: ICE + 0.2}, STOP = L[2].a - 0.12, FL: V = [0, 0.015, 0.955];
/** her in the frozen moment: k = how far the smile has come */
const C = (k: number, more: object = {}): CardP => ({...seatC({t: 1, still: true, turn: -0.35, aL: [-52, -190], aR: [40, -200], head: 3, smile: k, face: {mouth: 'smile', eye: 1.1, look: [-5, 0]}, ...more}), sat: 1});
const E = (T: number, p: object = {}) => seatE({t: T, turn: 0.4, lean: 5, aL: [-26, -236], aR: [30, -236], face: {mouth: 'smile', eye: 1.15, lid: 0.1, look: [7, 0]}, ...p});
const fl = (T: number) => flame(T, FL, 0.16, true), M = (T: number, c: V = [0.4, 0, 1.3]) => mote(34, c, [0.8, 0.4, 0.45], T, 0.7);
const Frame = <g><rect x={-210} y={-250} width={420} height={500} fill="none" stroke="#d9a441" strokeWidth={44} /><rect x={-232} y={-272} width={464} height={544} fill="none" stroke={INK} strokeWidth={7} /><rect x={-188} y={-228} width={376} height={456} fill="none" stroke={INK} strokeWidth={7} /></g>;
export const SHOTS: Shot[] = [
  [0, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.02, 0.03, 0.25 + 0.25 * u], z: 1.2 + 0.1 * u}, cards: [flame(T), seatC({t: T, turn: -0.35, aL: [-52, -190], aR: [40, -200], head: lerp(-4, 3, ease(u / 0.8)), smile: 0.35 * ease((u - 0.3) / 0.6), face: {mouth: u < 0.3 ? 'flat' : 'smile', eye: 1.1, look: [-5, 0]}})]}), 'c', 'mg-shimmer', 0.3],
  [L[1].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.06, 0.03, 0.3 + 0.2 * u], z: 1.25}, cards: [flame(T), seatE({t: T, aL: [-60, -196], aR: [50, -190], face: {mouth: 'o', eye: 1.35, look: [6, 0]}})]}), 'l', 'jorho-swish'],
  [W(1, 3) - 0.08, ({u, T}) => ({bg: 'resth', ...R, lit: 1.15, mv: {o: [-0.08, -0.02, 0.55 + 0.25 * u], z: 1.6}, cards: [flame(T), seatE({t: T, aL: [-60, -196], aR: [50, -160], face: {mouth: 'worry', eye: 1.35, look: [2, 7]}}), heart(T, 2.2 + u * 1.6, [-0.68, -0.02, 1.0], 0.62)]}), 'p', 'heartbeat-loud', 0.7],
  [STOP, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, 0.02, 0.05 + 0.12 * u]}, cards: [...guests(1, true), fl(T), C(0.35), seatE({t: 1, turn: 0.6, aL: [-60, -196], aR: [50, -186], face: {mouth: 'o', eye: 1.35, look: [6, 0]}})], threads: M(T, [0, 0, 1.4])}), 'c', 'mg-whoosh', 0.35],
  [L[3].a - 0.12, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.02, 0.04, 0.35 + 0.12 * u], z: 1.35 + 0.08 * u}, cards: [fl(T), C(0.42)], threads: M(T, [0.6, -0.1, 1.35])}), 'l'],
  [W(3, 3) + 0.25, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, -0.02, 0.9 + 0.15 * u], z: 1.7}, cards: [thing('flame2', <g><ellipse cy={-26} rx={44} ry={54} fill="#ffb84a" opacity={0.3} /><path d="M0,0 Q-17,-16 -8,-42 Q-2,-60 6,-72 Q12,-48 13,-34 Q18,-12 0,0Z" fill="#ffc94a" stroke={INK} strokeWidth={3} /><path d="M0,-4 Q-7,-14 2,-36 Q9,-16 0,-4Z" fill="#fff6d8" /></g>, [-50, -90, 100, 100], FL, 0.24)], threads: M(T, [0, -0.1, 1.05])}), 'p', 'jorho-ting', 0.25],
  [L[4].a - 0.12, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.0, 0.07, 0.55 + 0.12 * u], z: 1.6}, cards: [fl(T), C(0.5)], threads: M(T, [0.6, -0.1, 1.35])}), 'p', 'camera-shutter', 0.3],
  [L[5].a - 0.12, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [-0.02, 0, 0.2 + 0.15 * u], z: 1.08}, cards: [...guests(1, true).slice(0, 2), fl(T), C(0.55), E(T)], threads: M(T, [0, 0, 1.4])}), 'l', 'clock-tick', 0.5],
  [W(5, 3) - 0.05, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.05, 0.04, 0.35 + 0.15 * u], z: 1.35}, cards: [fl(T), E(T, {head: 8 * S(T * 0.9), bob: 3 * S(T * 2)})], threads: M(T, [-0.5, -0.1, 1.35])}), 'l', 'clock-tick', 0.5],
  // the moment it reaches her eyes
  [L[6].a - 0.12, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.0, 0.1, 0.62 + 0.1 * u], z: 1.75 + 0.06 * u}, cards: [fl(T), C(lerp(0.55, 0.75, cl(u / 1.4)))], threads: M(T, [0.6, -0.1, 1.35])}), 'c', 'mg-shimmer', 0.3],
  [W(6, 5) - 0.1, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.03, 0.14, 0.85 + 0.12 * u], z: 2.15 + 0.1 * u}, cards: [fl(T), C(0.75 + 0.25 * seg(u, 0.1, 0.9))], threads: M(T, [0.65, -0.1, 1.4])}), 'p', 'jorho-ting', 0.35],
  [L[7].a - 0.12, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.08, 0.06, 0.4 + 0.12 * u], z: 1.4}, cards: [fl(T), E(T, {face: {mouth: 'o', eye: 1.3, look: [6, 0]}})], threads: M(T, [-0.5, -0.1, 1.35])}), 'l'],
  [W(7, 4) - 0.05, ({u, T}) => ({bg: 'restw', ...ST, mv: {o: [0.15, -0.05, 0.4 + 0.25 * u], z: 1.1}, cards: [...guests(1, true), fl(T), C(1), E(T, {turn: 0.7})]}), 'c', 'jorho-whoosh', 0.2],
  [W(7, 9) - 0.05, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.02, 0.06, 0.5 + 0.12 * u], z: 1.45}, cards: [fl(T), C(1), thing('frame', Frame, [-240, -280, 480, 560], [0.5, -0.12, 1.32], 0.95 * lerp(1.25, 1, ease(u / 0.3)))], threads: M(T, [0.6, -0.2, 1.35])}), 'p', 'jorho-flash', 0.3],
  [W(7, 13) - 0.05, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.02, 0.02, 0.2 + 0.12 * u], z: 1.2}, cards: [fl(T), E(T, {lean: 0, aL: [-66, -190], aR: [84, -210 + 10 * S(T * 7)], face: {mouth: 'flat', brow: -1, eye: 1.05, look: [7, 0]}}), note('art', <g transform="translate(0,20)"><circle cy={-30} r={34} fill="none" stroke={INK} strokeWidth={6} /><path d="M-10,-36 l0,8 M10,-36 l0,8 M-12,-16 Q0,-4 12,-16 M0,4 L0,50 M-30,20 L30,20" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" /></g>, 170, 190, [-0.42, 0.5, 1.12], 0.8, 0.05)]}), 'l', 'pen-scribble', 0.4],
  [L[8].a - 0.12, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, 0.03, 0.15 + 0.35 * u], z: 1.05}, cards: [...guests(1, true), fl(T), C(1), E(T, {head: 6 * S(T * 0.9)})], threads: M(T, [0, 0, 1.4])}), 'c', 'mg-shimmer', 0.3],
  [W(8, 4) - 0.05, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.0, 0.09, 0.6 + 0.12 * u], z: 1.65}, cards: [fl(T), C(1)], threads: M(T, [0.6, -0.1, 1.35])}), 'l'],
  [L[9].a - 0.12, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.08, 0.08, 0.5 + 0.15 * u], z: 1.55}, cards: [fl(T), E(T, {face: {mouth: 'smile', eye: 1.15, lid: 0.25, look: [7, 0]}, bob: 3 * S(T * 2)}), heart(T, 2.4, [-0.3, 0.0, 1.62], 0.32)], threads: M(T, [-0.5, -0.1, 1.35])}), 'p', 'heartbeat-loud', 0.5],
];
export const ALL = tame(SHOTS);
export const Speed06: React.FC = () => <Film vo={vo as never} wav="stick/speed_p06.wav" shots={ALL} over={(t) => <><Stop t={t} at={STOP} /><Felt t={t} a={L[4].a} b={vo.dur - 0.1} from={30} to={296} /><End t={t} dur={vo.dur} /></>}
  sounds={[]} music={[[0, vo.dur, 'blue-yung-kai', 0.2]]} />;
