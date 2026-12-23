// Script 002, part 12: the way out. Voice: stick/002-spider/p12.txt. Places: street:{up,far,swing,cling,curb,canyon} lobby:lobby
import React from 'react';
import vo from '../stick/spider_p12.json';
import {cl, ease, INK, lerp, Pip, pop, seg, walk} from '../stick/rig';
import {cat, CT, dust, een, gust, HANG, KT, on, rings, silk} from './cast';
import {BOX, Film, prop, type Shot} from './film';
import type {CardP, ThreadP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPIDER12_S = vo.dur;
const HZ = 0.0015, street = on(0.16, CT), OPEN_S = L[8].a - 0.45;
/** he hangs from his line and turns slowly: back = his back to us */
const down = (T: number, q: V, h: number, face: object, back = false, roll = 0.05 * S(T * 2.2), o: object = {}): [CardP, ThreadP] => [een({t: T, ...HANG, back, face, ...o} as never, {p: q, h, roll, tint: CT}), silk([[q[0], q[1] + 0.04, q[2] + 30], [q[0], q[1] + 0.04, q[2] + 6], [q[0] - S(roll) * h * 0.36, q[1] + 0.04, q[2] + h * 0.36]], 3, (T * 0.6) % 1.3)];
const FILM = <rect x={-17} y={-34} width={34} height={56} rx={6} fill="#2c2b38" stroke={INK} strokeWidth={5} />;
const person = (i: number, T: number, x: number, y: number, who: 'pip' | 'nora'): CardP => ({key: 'pp' + i, box: BOX, px: 3, h: 1.75, p: [x, y, 0.16], tint: CT, sh: {o: [0, 0.02, 0.012], a: 0.42, b: 9, flat: true}, el: <Pip id={'q' + i} x={0} y={0} cut who={who} t={T + i} back={i % 2 === 0} aL={[-70, -140]} aR={[96, -310 + 5 * S(T * 5 + i)]} prop={FILM} face={{mouth: 'o', look: [2, -6]}} />});
/** the two lift doors, k = how far open */
const doors = (k: number): CardP[] => [-1, 1].map((s) => prop('ldoor', [s * (0.36 + 0.7 * k), 0.12, 1.1], 2.315, 0, {key: 'dr' + s, tint: [1, 0.9, 0.78], clip: s < 0 ? [0.3445 + 0.311 * k, 0, 1, 1] : [0, 0, 0.6555 - 0.311 * k, 1]}));
export const SHOTS: Shot[] = [
  [0, ({u, T}) => { const b = 0.35 * Math.exp(-u * 4) * S(u * 22), [c, t] = down(T, [16, -42.4, 59.2 - b], 1.8, {mouth: 'worry', eye: 1.4, lift: 8, brow: 1, look: [0, -8]}); return {bg: 'swing', haze: HZ, mv: {o: [0, 0.2, 0.6 + 0.1 * u], z: 1.35, r: b * 0.05}, cards: [c], threads: [t]}; }, 'c', 'jorho-snap', 0.5],
  [L[1].a - 0.12, ({u, T}) => { const [c, t] = down(T, [16, -36, 60.4 - 2.4 * u], 2.6, {mouth: 'worry', eye: 1.2, look: [0, 7]}); return {bg: 'swing', haze: HZ, mv: {o: [-1 + u, 0.4, 0.5 * u]}, cards: [c], threads: [t]}; }, 'd', 'mg-swoosh', 0.3],
  [W(1, 3) - 0.05, ({u, T}) => { const [c, t] = down(T, [15.6, 4, 20 - 3.4 * u], 2.8, {mouth: 'flat', eye: 1.1, look: [0, 5]}); return {bg: 'canyon', haze: HZ, mv: {o: [0, 0, 0.5 * u], r: 0.04 - 0.05 * u}, cards: [c], threads: [t]}; }, 'c', 'jorho-swish'],
  [L[2].a - 0.06, ({u, T}) => { const [c, t] = down(T, [16, -42.4, 59.5 - 0.5 * u], 1.8, {mouth: 'flat', eye: 1.05, lid: 0.3, look: [0, 0]}); return {bg: 'swing', haze: HZ, mv: {o: [0, 0.35, 0.9], z: 1.6}, cards: [c], threads: [t]}; }, 'p', 'clock-tick', 0.5],
  [L[3].a - 0.06, ({u, T}) => { const [c, t] = down(T, [16, -42.4, 59.5 - 0.5 * u], 1.8, {mouth: 'flat'}, true); return {bg: 'swing', haze: HZ, mv: {o: [0, 0.05, 0.6 + 0.2 * u], z: 1.4}, cards: [c], threads: [t]}; }, 'c', 'spongebob-boowomp', 0.3],
  [L[4].a - 0.1, ({u, T}) => { const [c, t] = down(T, [23.6, -23, 4.3 - 0.6 * u], 1.75, {mouth: 'worry', eye: 1.15, brow: 1, look: [0, 7]}); return {bg: 'curb', haze: HZ, lit: 1.15, mv: {o: [0, 0.3, 0.8 * u], z: 1.1}, cards: [c, person(0, T, 21.6, -25.4, 'nora'), person(1, T, 22.8, -25.2, 'pip'), person(2, T, 25.0, -25.4, 'pip')], threads: [t]}; }, 'l', 'crowd-cheer', 0.14],
  [W(4, 6) - 0.05, ({u, T}) => ({bg: 'curb', haze: HZ, lit: 1.15, mv: {o: [-0.8, 0.0, 3.2 + 0.3 * u], z: 1.5}, cards: [person(3, T, 22.4, -26.4, 'nora'), person(1, T, 23.5, -26.2, 'pip')]}), 'p', 'camera-shutter', 0.45],
  [L[5].a - 0.1, ({u, T}) => { const z = 0.75 * (1 - ease(u / 0.32)), [c, t] = down(T, [24, -26.4, 0.16 + z], 1.72, {mouth: 'o', eye: 1.2, look: [0, 8]}, false, 0, {aL: [-84, -150], aR: [88, -150], fL: [-30, 0], fR: [30, 0], squash: 0.25 * Math.exp(-Math.max(0, u - 0.3) * 8) * cl((u - 0.28) / 0.05)}); return {bg: 'curb', haze: HZ, lit: 1.15, mv: {o: [-0.6, -0.45, 2.0 + 0.2 * u], z: 1.25}, cards: [c, dust((u - 0.28) / 0.9, [24, -26.45, 0.17], 0.8)], threads: [t]}; }, 'd', 'jorho-pop', 0.4],
  [L[6].a - 0.1, ({u, T}) => { const j = Math.abs(S(u * 8)); return {bg: 'curb', haze: HZ, lit: 1.15, mv: {o: [-0.6, -0.4, 2.2 + 0.2 * u], z: 1.4}, cards: [street({t: T, eyes: 6, squash: 0.15 * (1 - j), aL: [-124, -310], aR: [128, -310], face: {mouth: 'yell', eye: 1.15, look: [0, -3]}}, 24, -26.4, 0.22 * j)]}; }, 'p', 'anime-wow', 0.2],
  [L[7].a - 0.1, ({u, T}) => ({bg: 'curb', haze: HZ, lit: 1.15, mv: {o: [-0.6, -0.25, 2.5 + 0.1 * u], z: 1.8}, cards: [street({t: T, eyes: 6, head: -6, hair: 0, aL: [-84, -140], aR: [132, -330], face: {mouth: 'worry', eye: 1.2, brow: 1, look: [lerp(0, 5, u), -9]}}, 24, -26.4)]}), 'c', 'jorho-swish'],
  [W(7, 4) - 0.02, ({u, T}) => ({bg: 'canyon', haze: HZ, mv: {o: [0, 0, 1 + 0.8 * u], p: 0.12 * ease(u / 0.8), r: 0.02}, cards: []}), 'u', 'mg-shimmer', 0.25],
  [L[7].b + 0.1, ({u, T}) => ({bg: 'lobby', mv: {o: [0, 0, 0.1 + 0.2 * u]}, cards: [cat({t: T, lid: 0.4, look: [0, 0], tail: 6 * S(T * 2)}, [0, 0.95, 0.02], 0.6), ...doors(ease((u - 0.25) / 0.7))]}), 'c', 'ding', 0.45],
  [W(8, 2) - 0.06, ({u, T}) => ({bg: 'lobby', mv: {o: [0, -0.3, 0.5 + 0.2 * u], z: 1.35, p: -0.015}, cards: [cat({t: T, lid: 0.4, look: [0, 0], head: 3 * S(u * 12), tail: 10 * S(T * 4)}, [0.05, lerp(0.7, -0.9, cl(u / 1.1)), 0.02 + 0.02 * Math.abs(S(u * 12))], 0.6)]}), 'c', 'jorho-swish'],
  [L[8].b - 0.12, ({u, T}) => ({bg: 'lobby', mv: {o: [0.0, -0.62, 1.4 + 0.1 * u], z: 1.7, p: -0.13}, cards: [cat({t: T, lid: lerp(0.45, 1, seg(u, 0.15, 0.25) * (1 - seg(u, 0.35, 0.45))), look: [0, 0]}, [0.12, -1.0, 0.02], 0.6)]}), 'p', 'vine-boom', 0.4],
];
export const Spider12: React.FC = () => <Film vo={vo as never} wav="stick/spider_p12.wav" shots={SHOTS} over={(t) => t > vo.dur - 0.12 ? <rect width={1920} height={1080} fill="#000" /> : null}
  sounds={[]} music={[[0, L[5].a, 'experience-einaudi', 0.16], [L[7].b + 0.35, vo.dur, 'Curb_Credits', 0.16]]} />;
