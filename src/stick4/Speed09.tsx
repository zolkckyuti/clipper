// Script 003, part 9: the second dinner; everything loses its colour except him. Voice: stick/003-speed/p09.txt. Places: rest:{rest,restc,resth,restw,restt,restd,restx}
import React from 'react';
import vo from '../stick/speed_p09.json';
import {cl, ease, lerp, pop, walk} from '../stick/rig';
import {Film, type Shot} from './film';
import {End, Felt, flame, guests, her, ICE, me, mote, note, REST, seatC, seatE, smoke, Stop, thing2, word, tame} from './flash';
import type {CardP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED09_S = vo.dur;
const R = {lit: 1.4}, STOP = L[6].a - 0.55, ST = {lit: 1.2, sat: ICE - 0.08}, FL: V = [0, 0.015, 0.955];
const HB: [number, number] = [-196, -196], EB: [number, number] = [150, -186];
/** her, mid-word, hand on his: a photograph */
const C = (sat = 0.12): CardP => ({...seatC({t: 1, still: true, turn: -0.45, aL: HB, aR: [40, -190], head: 4, smile: 0.5, face: {mouth: 'o', eye: 1.1, look: [-6, 0]}}), sat});
const talk = (T: number, p: object = {}) => seatC({t: T, turn: -0.4, aL: [-70, -200 + 10 * S(T * 5)], aR: [62, -206 + 14 * S(T * 6.3)], head: 4 * S(T * 2.1), smile: 0.3, face: {mouth: 'talk', eye: 1.1, look: [-5, 0]}, ...p});
const E = (T: number, p: object = {}) => seatE({t: T, turn: 0.4, aL: [-52, -184], aR: EB, face: {mouth: 'worry', eye: 1.2, look: [7, 0]}, ...p});
const Soup = <g stroke="#1b1230" strokeWidth={7} strokeLinejoin="round"><path d="M-90,-30 Q-84,40 -30,44 L30,44 Q84,40 90,-30Z" fill="#5aa9ff" /><ellipse cy={-30} rx={90} ry={20} fill="#ff9d3d" /><circle cx={-30} cy={-32} r={8} fill="#6dc25a" strokeWidth={4} /><circle cx={22} cy={-28} r={8} fill="#6dc25a" strokeWidth={4} /></g>;
const fl = (T: number) => flame(T, FL, 0.16, true);
export const SHOTS: Shot[] = [
  [0, ({u, T}) => ({bg: 'restx', mv: {o: [0, 0, 0.7 + 0.4 * u], z: 1.1}, cards: [me({t: T, back: true, ...walk(T * 4, 36), aL: [-74, -128], aR: [74, -128]}, [lerp(-1.6, -0.75, ease(u)), lerp(-1.9, -1.2, ease(u)), 0]), her({t: T, back: true, ...walk(T * 4 + 0.6, 30), aL: [-60, -128], aR: [60, -128]}, [lerp(-0.3, 0.35, ease(u)), lerp(-1.8, -1.0, ease(u)), 0])]}), 'c', 'ding-2', 0.3],
  [W(0, 4) - 0.05, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0, 0.02, 0.05 + 0.2 * u]}, cards: [...guests(T), flame(T), talk(T), E(T, {aR: [50, -184], face: {mouth: 'smile', look: [7, 0]}})]}), 'l', 'jorho-whoosh', 0.2],
  [L[1].a - 0.12, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.02, 0.02, 0.2 + 0.2 * u], z: 1.2}, cards: [flame(T), talk(T)]}), 'l'],
  [W(1, 5) - 0.05, ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.02, 0.1, 0.6 + 0.15 * u], z: 1.75}, cards: [flame(T), talk(T, {face: {mouth: 'talk', eye: 1.2, look: [-5, 0]}})], threads: mote(20, [0.6, -0.1, 1.4], [0.5, 0.3, 0.3], T, 0.6)}), 'p', 'mg-shimmer', 0.25],
  [W(1, 9) - 0.05, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.05, 0.05, 0.35 + 0.15 * u], z: 1.4}, cards: [flame(T), E(T, {lean: 6, aR: [50, -184], face: {mouth: 'o', eye: 1.25, lift: 5, look: [7, 0]}})]}), 'l', 'jorho-swish'],
  [L[2].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [-0.06, 0.08, 0.55 + 0.2 * u], z: 1.6, r: 0.004 * S(T * 60)}, cards: [flame(T), E(T, {aL: [-40, -200], aR: [40, -200], squash: 0.04 * S(T * 30), face: {mouth: 'flat', eye: 1.25, brow: -1, look: [0, 0]}}), smoke(T, [-0.75, 0.1, 1.05], 0.5, 4, 0)]}), 'p', 'heartbeat-loud', 0.45],
  [W(2, 6) - 0.05, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [-0.35, 0.02, 0.35 + 0.1 * u], z: 1.25}, cards: [...guests(T).slice(0, 2), flame(T), talk(T), E(T, {lean: -5, aL: [-60, -120], aR: [60, -120], bob: 4 * S(T * 2), face: {mouth: 'o', lid: 1}})]}), 'c', 'heartbeat-loud', 0.35],
  [L[3].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [0.05, 0.1, 0.1 + 0.1 * u], z: 1.15}, cards: [flame(T), E(T, {aR: [50, -184], face: {mouth: 'flat', lid: 0.4, look: [4, -8]}}), note('tax', <>{word('TAX', -46, 60)}{[0, 1, 2, 3].map((i) => <path key={i} d={`M-90,${-14 + i * 26} L${40 + 20 * S(i * 4)},${-14 + i * 26}`} stroke="#8d90a3" strokeWidth={8} />)}</>, 230, 230, [-0.15, 0.0, 1.72 + 0.02 * S(T * 3)], 0.95 * pop(u, 0.05, 0.25) + 0.001, 0.06)]}), 'c', 'jorho-pop', 0.3],
  [L[4].a - 0.12, ({u, T}) => ({bg: 'resth', ...R, mv: {o: [0.05, 0.1, 0.12 + 0.1 * u], z: 1.15}, cards: [flame(T), E(T, {aR: [50, -184], face: {mouth: 'smile', lid: 0.4, look: [4, -8]}}), thing2('soup', Soup, [-110, -70, 220, 130], [-0.15, 0.0, 1.72 + 0.02 * S(T * 3)], 1.0 * pop(u, 0.05, 0.25) + 0.001), smoke(T, [-0.15, 0.02, 1.8], 0.5, 5, 0)]}), 'c', 'jorho-pop', 0.35],
  // her hand
  [L[5].a - 0.35, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0, 0, 0.45 + 0.2 * u], z: 1.25}, cards: [flame(T), seatC({t: T, turn: -0.5, aL: [lerp(-70, HB[0], ease((u - 0.3) / 0.6)), lerp(-200, HB[1], ease((u - 0.3) / 0.6))], aR: [40, -190], smile: 0.5, face: {mouth: 'smile', eye: 1.1, look: [-6, 0]}}), E(T, {aR: EB, face: {mouth: 'flat', eye: 1.1, look: [7, 3]}})]}), 'l', 'mg-shimmer', 0.25],
  [W(5, 4) - 0.1, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [-0.02, -0.12, 1.0 + 0.2 * u], z: 1.8}, cards: [seatC({t: T, turn: -0.5, aL: HB, aR: [40, -190], smile: 0.6, face: {mouth: 'talk', eye: 1.1, look: [-6, 0]}}), E(T, {aR: EB, face: {mouth: 'o', eye: 1.4, look: [7, 4]}})]}), 'p', 'heartbeat-loud', 0.75],
  // gone
  [STOP, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, 0.02, 0.0 + 0.12 * u]}, cards: [...guests(1, true), fl(T), C(), E(T, {face: {mouth: 'o', eye: 1.3, look: [7, 0]}})]}), 'c', 'mg-whoosh', 0.35],
  [L[7].a - 0.12, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.02, 0.05, 0.4 + 0.12 * u], z: 1.45}, cards: [fl(T), C()]}), 'l'],
  [W(7, 5) - 0.1, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.05, 0.06, 0.4 + 0.12 * u], z: 1.45}, cards: [fl(T), E(T, {lean: 5, face: {mouth: 'worry', eye: 1.2, look: [7, 0]}})]}), 'l'],
  [L[8].a - 0.12, ({u}) => ({bg: 'restc', ...ST, mv: {o: [0.02, 0.1, 0.6 + 0.06 * u], z: 1.7}, cards: [C()]}), 'p', 'camera-shutter', 0.45],
  [L[9].a - 0.12, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, -0.12, 1.1 + 0.08 * u], z: 1.8}, cards: [C(), E(T, {aR: [EB[0] - 6 * S(T * 5), EB[1] - 4]})]}), 'c'],
  [L[10].a - 0.12, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [0, 0.0, 0.85 + 0.1 * u], z: 1.7}, cards: [thing2('fl3', <path d="M0,0 Q-17,-16 -8,-42 Q-2,-60 6,-72 Q12,-48 13,-34 Q18,-12 0,0Z" fill="#cfcac4" stroke="#1b1230" strokeWidth={3} />, [-50, -90, 100, 100], FL, 0.24)]}), 'p'],
  [L[11].a - 0.12, ({u, T}) => ({bg: 'restw', ...ST, mv: {o: [0.05, 0, 0.1 + 0.3 * u]}, cards: [...guests(1, true), fl(T), C(), E(T, {turn: 0.6, head: 6 * S(T)})]}), 'c', 'crickets', 0.12],
  [W(11, 5) - 0.05, ({u, T}) => ({bg: 'restw', ...ST, mv: {o: [0.25, -0.15, 1.2 + 0.25 * u], z: 1.35}, cards: [...guests(1, true), fl(T), C(), E(T, {turn: 0.7, lean: 10, aL: [-30, -214], aR: [24, -218], face: {mouth: 'flat', lid: 0.35, look: [5, 4]}})]}), 'p'],
  [L[12].a - 0.12, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [0.15, 0.02, 0.15 + 0.1 * u], z: 1.1}, cards: [fl(T), E(T, {turn: 0.2, aL: [-52, -184], aR: [92 + 8 * S(T * 7), -270], face: {mouth: 'o', look: [lerp(-7, 8, cl(u)), -2]}})]}), 'l', 'clock-tick', 0.4],
  [L[13].a - 0.12, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [-0.3, 0.12, 0.15 + 0.1 * u], z: 1.15, p: 0.05}, cards: [...guests(1, true).slice(0, 2), fl(T), C(), E(T, {turn: 0, head: -14, lean: -6, aL: [-52, -184], aR: [60, -190], face: {mouth: 'flat', lid: 0.2, look: [lerp(-6, 6, cl(u)), -9]}})]}), 'c', 'clock-tick', 0.45],
  [L[14].a - 0.12, ({u, T}) => ({bg: 'restc', ...ST, mv: {o: [0.02, 0.03, 0.75 + 0.1 * u], z: 1.9}, cards: [C()]}), 'l', 'clock-tick', 0.5],
  [W(14, 5) - 0.05, ({u, T}) => ({bg: 'rest', ...ST, mv: {o: [-0.05, 0.03, 0.35 + 0.1 * u], z: 1.2}, cards: [...guests(1, true), fl(T), C(), E(T, {lean: 14, turn: 0.7, aL: [-20, -200], aR: [40, -206], face: {mouth: 'worry', brow: 1, look: [8, 0]}})]}), 'c', 'clock-tick', 0.55],
  // smoke
  [L[15].a - 0.12, ({u, T}) => ({bg: 'resth', ...ST, mv: {o: [-0.05, 0.05, 0.35 + 0.15 * u], z: 1.35}, cards: [fl(T), smoke(T, [-0.8, 0.14, 1.05], 0.9, 8, 0.8, 's1'), E(T, {aR: [50, -184], face: {mouth: 'worry', eye: 1.3, look: [-4, 7]}}), smoke(T + 0.5, [-0.55, 0.0, 0.95], 0.7, 7, 0.8, 's2')]}), 'p', 'scan-beep', 0.2],
  [W(15, 5) - 0.05, ({u, T}) => ({bg: 'restd', ...ST, mv: {o: [0, 0, 0.4 + 0.3 * u], z: 1.05}, cards: [me({t: T, back: u > 0.35, turn: -0.4, ...(u > 0.35 ? walk(T * 4, 36) : {}), aL: [-74, -128], aR: [74, -128], face: {mouth: 'worry', brow: 1, look: [-7, 0]}}, [lerp(1.1, 1.95, ease(u / 1.5)), lerp(0.9, 2.7, ease(u / 1.5)), 0], REST), smoke(T, [lerp(1.1, 1.95, ease(u / 1.5)), lerp(0.88, 2.66, ease(u / 1.5)), 1.0], 0.9, 8, 0.8, 's1')]}), 'c', 'jorho-whoosh', 0.2],
  [L[16].a - 0.14, ({u, T}) => ({bg: 'rest', ...ST, sat: 0.35, mv: {o: [0, 0.02, 0.1 + 0.15 * u], z: 1.05}, cards: [...guests(1, true), fl(T), C(0.25)]}), 'c', 'meme-violin', 0.16],
  [L[17].a - 0.12, ({u, T}) => ({bg: 'restt', ...ST, sat: 0.35, mv: {o: [0, 0, 0.05 + 0.1 * u], z: 1.05}, cards: [thing2('hand', <g stroke="#1b1230" strokeWidth={8}><path d="M210,-10 L30,0" stroke="#1b1230" strokeWidth={48} strokeLinecap="round" /><path d="M210,-10 L30,0" stroke="#f5786b" strokeWidth={32} strokeLinecap="round" /><circle cx={6} cy={2} r={30} fill="#fdfbf8" /></g>, [-40, -60, 270, 130], [0.02, -0.1, 0.83], 0.6, {n: [0, 0, 1], sat: 0.4})]}), 'c'],
  [L[18].a - 0.12, ({u, T}) => ({bg: 'restx', sat: 0.55, mv: {o: [-0.1, 0, 1.1 - 0.4 * u], z: 1.2}, cards: [me({t: T, ...walk(T * 2.6, 26), turn: -0.2, head: 6, aL: [-70, -122], aR: [70, -122], face: {mouth: 'worry', lid: 0.35, look: [0, 6]}}, [lerp(0.4, -0.6, u / 1.3), -1.9, 0]), smoke(T, [lerp(0.4, -0.6, u / 1.3), -1.85, 1.0], 0.8, 5, 0.6)]}), 'c', 'jorho-swish'],
];
const ALL = tame(SHOTS);
export const Speed09: React.FC = () => <Film vo={vo as never} wav="stick/speed_p09.wav" shots={ALL} over={(t) => <><Stop t={t} at={STOP} /><Felt t={t} a={L[11].a} b={L[15].a - 0.12} from={60} to={840} /><End t={t} dur={vo.dur} /></>}
  sounds={[]} music={[[0, STOP - 0.1, 'blue-yung-kai', 0.13], [L[11].a - 0.1, vo.dur, 'interstellar-piano', 0.16]]} />;

