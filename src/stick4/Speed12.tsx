// Script 003, part 12: seven thirty. Voice: stick/003-speed/p12.txt. Places: street:{curb,kerbx} park:{bench,benchw} clinic:{clinic,shelf} rest:{rest,restc,restd}
import React from 'react';
import vo from '../stick/speed_p12.json';
import {cl, ease, lerp, pop, walk} from '../stick/rig';
import {gust, rings, speed} from './cast';
import {Film, type Shot} from './film';
import {Big, bus, CLIN, type CP, doc, End, flame, guests, heart, her, HZ, me, note, pr, REST, seatC, smoke, Stop, SUN, watch, word, tame} from './flash';
import type {CardP, V} from './world';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED12_S = vo.dur;
type EE = Parameters<typeof me>[0];
const T0 = (i: number) => L[i].a - 0.12, D = (p: object, x = 0.12) => doc(p as never, [x, 0.74, 0]), R = {lit: 1.4}, SEAT = {fL: [-30, -2] as [number, number], fR: [28, 0] as [number, number]};
/** the hug on the pavement */
const hug = (T: number, p: object = {}, q: object = {}): CardP[] => [me({t: T, turn: -0.5, lean: 2, aL: [-150, -232], aR: [-128, -300], face: {mouth: 'o', lid: 0.2, look: [-6, 1]}, ...p} as EE, [25.95, -26.12, 0.16], SUN), her({t: T, hw: 0.25 + 0.2 * S(T * 2), turn: 0.4, aL: [-60, -130], aR: [96, -196], face: {mouth: 'o', eye: 1.25, lift: 5, look: [6, -1]}, ...q} as CP, [25.35, -26, 0.16], SUN)];
/** bench: he at -0.9; she at x */
const he = (T: number, p: object = {}): CardP => me({t: T, ...SEAT, turn: 0.3, aL: [-60, -120], aR: [60, -120], face: {mouth: 'flat', look: [4, 0]}, ...p} as EE, [-0.88, -0.26, 0], SUN);
const she = (T: number, x: number, p: object = {}): CardP => her({t: T, ...SEAT, turn: -0.3, aL: [-54, -124], aR: [54, -124], hw: 0.06 + 0.04 * S(T * 2), face: {mouth: 'smile', look: [-4, 0]}, ...p} as CP, [x, -0.26, 0], SUN);
const flash = (T: number, u: number, k: number): CardP[] => [flame(T), seatC({t: T + k, turn: -0.5, hw: 0.1, aL: [-60, -150], aR: [70, -170], bob: -14 * (1 - ease(u / 0.25)), face: {mouth: 'smile', look: [-5, 0]}})];
const G: V = [0.3, 1.36, 1.6];
export const SHOTS: Shot[] = [
  [0, ({u, T}) => ({bg: 'curb', haze: HZ, ct: 40.2 + u, lit: 1.1, mv: {o: [0.05, 0, 3.0 + 0.3 * u], z: 1.25, r: 0.02 * Math.exp(-u * 4) * S(u * 45)}, cards: [bus(-25 - 22 * u, 'busf', false), ...hug(T, {}, {hw: 1})], threads: gust(T, [24, -20, 1.2], [24, -30, 1.4], 2, 12, 2.6)}), 'c', 'meme-jet', 0.4],
  [W(0, 2) + 0.05, ({u, T}) => ({bg: 'kerbx', haze: HZ, ct: 42 + u, mv: {o: [0.1, 0, 0.6 + 0.2 * u], z: 1.1}, cards: [me({t: T, turn: -0.4, lean: 4, aL: [-150, -232], aR: [-128, -300], face: {mouth: 'o', look: [-7, 0]}}, [26.1, -28.35, 0.16]), her({t: T, hw: 0.9 - 0.4 * u, face: {mouth: 'o', eye: 1.2, look: [4, 0]}}, [26.05, -27.7, 0.16]), bus(-30 - 26 * u, 'busr', false)], threads: speed(T, [23, -27, 1.4], [0, -8, 0], 1.8, 14)}), 'c', 'air-horn', 0.16],
  [T0(1), ({u, T}) => ({bg: 'curb', haze: HZ, ct: 44 + u, lit: 1.1, mv: {o: [0.15, 0.12, 5.4 + 0.2 * u], z: 1.8}, cards: hug(T, {}, {hw: lerp(1, 0.1, ease(u / 0.9))}), threads: gust(T, [24, -22, 1.5], [26.5, -28, 1.6], 1.2, 8, 1.6)}), 'p', 'jorho-whoosh', 0.3],
  [T0(2), ({u, T}) => ({bg: 'curb', haze: HZ, ct: 45 + u, lit: 1.1, mv: {o: [0.2, 0.0, 4.2 + 0.2 * u], z: 1.4}, cards: [...hug(T), smoke(T, [25.8, -26.2, 1.1], 1.0, 8, 0, 's1')]}), 'l'],
  [W(2, 5) - 0.05, ({u, T}) => ({bg: 'curb', haze: HZ, ct: 47 + u, lit: 1.1, mv: {o: [0.05, 0.15, 5.9 + 0.2 * u], z: 2.0}, cards: hug(T, {}, {face: {mouth: 'o', eye: 1.3, lift: 8, look: [lerp(6, -4, ease((u - 0.4) / 0.4)), 0]}})}), 'p', 'huh-cat', 0.12],
  [T0(3), ({u, T}) => ({bg: 'curb', haze: HZ, ct: 49 + u, lit: 1.1, mv: {o: [0.05, 0.14, 5.7 + 0.2 * u], z: 1.95}, cards: [...hug(T, {}, {smile: 0.3, face: {mouth: 'talk', eye: 1.1, look: [6, 0]}}), smoke(T, [25.8, -26.2, 1.3], 0.8, 8, 0, 's1')]}), 'c', 'mg-shimmer', 0.2],
  [W(3, 2) + 0.35, ({u, T}) => ({bg: 'curb', haze: HZ, ct: 51 + u, lit: 1.1, mv: {o: [0.5, 0.18, 5.9 + 0.2 * u], z: 2.0}, cards: [...hug(T, {face: {mouth: 'smirk', eye: 1.2, look: [-5, 2]}}), smoke(T, [26.2, -26.0, 1.4], 0.9, 9, 0, 's1')]}), 'l', 'vine-boom', 0.2],
  [T0(4), ({u, T}) => ({bg: 'bench', mv: {o: [-0.05, 0, 0.1 + 0.2 * u]}, cards: [me({t: T, turn: 0.4, aL: [-100 + 14 * S(T * 9), -240 + 20 * S(T * 11)], aR: [110 + 14 * S(T * 10), -250 - 24 * S(T * 12)], face: {mouth: S(T * 23) > 0 ? 'yell' : 'o', look: [6, 0]}}, [-0.75, -0.9, 0]), her({t: T, turn: -0.3, aL: [-54, -186], aR: [30, -198], face: {mouth: 'flat', lift: 5, eye: 1.1, look: [-5, 0]}}, [0.65, -0.9, 0])]}), 'c', 'jorho-swish'],
  [T0(5), ({u, T}) => ({bg: 'clinic', lit: 1.1, mv: {o: [0.1, 0.06, 0.8 + 0.2 * u], z: 1.35}, cards: [D({t: T, aL: [-66, -130], aR: [100, -262], face: {mouth: 'flat', look: [0, 0]}}), pr('syringe', [0.62, 0.55, 1.3], 0.8, 0.5)]}), 'p', 'taco-bell-bong', 0.2],
  [T0(6), ({u, T}) => ({bg: 'walk', haze: HZ, mv: {o: [0, 0, 0.8 + 0.5 * u], z: 1.2}, cards: [me({t: T, ...walk(T * 13, 84), lean: 16, face: {mouth: 'yell', look: [0, 0]}}, [26.9, -55.5, 0.16])], threads: speed(T, [26.9, -54, 1.2], [0, -6, 0], 1.6, 14)}), 'p', 'fast-whoosh', 0.35],
  [T0(7), ({u, T}) => ({bg: 'curb', haze: HZ, lit: 1.0, mv: {o: [0.15, 0.05, 4.7 + 0.2 * u], z: 1.6}, cards: [pr('bblue', [25.3, -26.5, 1.25 + 0.1 * cl(u / 1.4)], 0.95 * (1 - 0.2 * cl(u / 1.4)), 0.1 + 0.3 * u, {op: 1 - ease((u - 0.6) / 0.7)}), smoke(T, [25.3, -26.45, 1.2], 0.9, 7, 0, 's1')]}), 'p', 'spongebob-boowomp', 0.25],
  [T0(8), ({u, T}) => ({bg: 'clinic', lit: 1.1, mv: {o: [-0.1, 0, 0.2 + 0.2 * u], z: 1.05}, cards: [D({t: T, turn: -0.4, aL: [-66, -120], aR: [84, lerp(-120, -214, ease((u - 0.3) / 0.4))], face: {mouth: 'flat', look: [-5, 0]}}, 0.3), pr('bblue', [0.62, 0.3, lerp(0.5, 1.0, ease((u - 0.3) / 0.4))], 0.45), me({t: T, turn: 0.5, aL: [-70, -128], aR: [70, -128], face: {mouth: 'o', eye: 1.2, look: [6, 0]}}, [-1.35, -0.75, 0], CLIN), her({t: T, turn: 0.4, face: {mouth: 'o', look: [5, 0]}}, [-0.6, -0.7, 0], CLIN)]}), 'c', 'jorho-pop', 0.3],
  [T0(9), ({u, T}) => ({bg: 'clinic', lit: 1.1, mv: {o: [-0.65, 0.05, 0.7 + 0.15 * u], z: 1.35}, cards: [me({t: T, turn: 0.2, aL: [-70, -128], aR: [30, -310], head: 8, face: {mouth: 'flat', lid: 1}}, [-1.2, -0.75, 0], CLIN), her({t: T, turn: -0.2, smile: 0.4, aL: [-50, -190], face: {mouth: 'laugh', look: [-4, 0]}}, [-0.45, -0.7, 0], CLIN)]}), 'l', 'meme-trombone', 0.15],
  [T0(10), ({u, T}) => ({bg: 'clinic', lit: 1.1, mv: {o: [0.2, 0.1, 1.0 + 0.2 * u], z: 1.4}, cards: [D({t: T, turn: -0.2, aL: [-70, -128], aR: [84, -214], face: {mouth: 'talk', look: [-4, 0]}}, 0.2), pr('bblue', [0.55, 0.3, 1.0], 0.45)]}), 'l', 'jorho-swish'],
  [T0(11), ({u, T}) => ({bg: 'clinic', lit: 1.1, mv: {o: [0.2, 0.18, 1.7 + 0.15 * u], z: 1.75}, cards: [D({t: T, head: 3, face: {mouth: u < 1.1 ? 'talk' : 'flat', lift: 4, look: [0, 0]}}, 0.2)]}), 'p', 'crickets', 0.25],
  [T0(12), ({u, T}) => ({bg: 'benchw', mv: {o: [0, 0, 0.2 + 0.2 * u], z: 1.1}, cards: [he(T, {aR: [40, -300], face: {mouth: 'o', lid: 0.8}}), pr('bblue', [-0.72, -0.4, 1.35], 0.4, -1.9)]}), 'c', 'clock-tick', 0.6],
  [T0(13), ({u, T}) => ({bg: 'bench', mv: {o: [-0.55, 0.05, 0.7 + 0.2 * u], z: 1.45}, cards: [he(T, {aL: [-50, -190], aR: [50, -190], bob: 3 * S(T * 2), face: {mouth: 'o', lid: 0.95}})]}), 'p', 'heartbeat-loud', 0.35],
  [T0(14) + 0.12, ({u, T}) => ({bg: 'bench', mv: {o: [-0.2, 0, 0.15 + 0.15 * u], z: 1.05}, cards: [he(T, {face: {mouth: 'flat', lid: 0.6, look: [2, 0]}}), she(T, lerp(1.3, -0.08, ease(u / 1.0)), {bob: -10 * Math.abs(S(cl(u) * 9.4)) * (u < 1 ? 1 : 0)})]}), 'l', 'jorho-whoosh', 0.2],
  [W(14, 9) - 0.05, ({u, T}) => ({bg: 'bench', mv: {o: [-0.5, 0.05, 0.75 + 0.25 * u], z: 1.45}, cards: [he(T, {aL: [-60, -196], aR: [56, -196], face: {mouth: 'worry', eye: 1.4, look: [8, 2]}}), she(T, -0.08), heart(T, 2 + u * 1.4, [-0.84, -0.42, 1.04], 0.62), smoke(T, [-0.95, -0.2, 1.1], 0.8, 6, 0)]}), 'p', 'heartbeat-loud', 0.7],
  [T0(15), ({u, T}) => ({bg: 'bench', mv: {o: [0, 0, 0.0 + 0.1 * u]}, cards: [he(T, {face: {mouth: 'flat', look: [6, 0]}}), she(T, lerp(-0.08, 1.0, ease(u / 1.0)), {turn: 0.3, bob: -10 * Math.abs(S(cl(u) * 9.4)) * (u < 1 ? 1 : 0)})]}), 'c', 'jorho-swish'],
  [T0(16), ({u, T}) => ({bg: 'benchw', mv: {o: [-0.1, 0, 0.1 + 0.2 * u]}, cards: [he(T, {face: {mouth: 'smile', lid: 0.2, look: [6, 0]}}), she(T, 1.0)]}), 'c', 'crickets', 0.35],
  [T0(17), ({u, T}) => ({bg: 'bench', mv: {o: [-0.55, 0.06, 0.7 + 0.1 * u], z: 1.5}, cards: [he(T, {face: {mouth: 'worry', lid: 0.1, look: [8, 0]}}), heart(T, 1.4, [-0.84, -0.42, 1.04], 0.42)]}), 'p', 'heartbeat-loud', 0.4],
  [T0(18), ({u, T}) => ({bg: 'bench', mv: {o: [-0.5, 0.08, 0.95 + 0.15 * u], z: 1.65}, cards: [he(T, {aL: [-40, -170], aR: [36, -170], face: {mouth: 'worry', brow: 1, look: [4, 6]}})]}), 'l'],
  [T0(19), ({u, T}) => ({bg: 'bench', mv: {o: [-0.5, 0.12, 1.2 + 0.15 * u], z: 1.85}, cards: [he(T, {turn: 0.5, face: {mouth: 'worry', brow: 0.6, eye: 1.1, look: [7, 0]}})]}), 'p'],
  [T0(20), ({u, T}) => ({bg: 'bench', mv: {o: [0.3, 0.05, 0.6 + 0.1 * u], z: 1.35}, cards: [he(T), she(T, 0.72, {turn: -0.5, face: {mouth: 'flat', eye: 1.1, lift: 4, look: [-6, 0]}})]}), 'l'],
  [T0(21), ({u, T}) => ({bg: 'bench', mv: {o: [0, 0.05, 0.6 + 0.1 * u], z: 1.4}, cards: watch(6, 52, [0, -0.9, 1.15], 1.05, 0.03 * S(T * 3), u * 6)}), 'c', 'clock-tick', 0.6],
  [W(21, 5) - 0.05, ({u, T}) => ({bg: 'bench', mv: {o: [0.35, 0.1, 0.95 + 0.15 * u], z: 1.65}, cards: [she(T, 0.72, {head: -5, smile: 1, aL: [-54, -124], aR: [30, -204], bob: -4 * Math.abs(S(T * 11)), face: {mouth: 'laugh', look: [-4, 0]}})]}), 'p', 'mg-shimmer', 0.25],
  [T0(22), ({u, T}) => ({bg: 'bench', mv: {o: [0.35, 0.12, 1.15 + 0.15 * u], z: 1.8}, cards: [she(T, 0.72, {turn: -0.4, smile: 0.6, face: {mouth: 'talk', look: [-6, 0]}})]}), 'l'],
  [T0(23), ({u, T}) => ({bg: 'bench', mv: {o: [0.1, 0.02, 0.3 + 0.15 * u], z: 1.15}, cards: [he(T, {turn: 0.5, face: {mouth: 'o', eye: 1.1, look: [7, 0]}}), she(T, 0.62, {turn: -0.4, aL: [-90, -210 + 8 * S(T * 6)], smile: 0.4, face: {mouth: 'talk', look: [-6, 0]}})]}), 'l', 'jorho-swish'],
  [W(23, 4) - 0.05, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0, 0.08, 0.5 + 0.1 * u], z: 1.35}, cards: [note('bk', <>{word('BOOKED', -40, 44)}{word('7:30', 50, 92, '#1fa58f')}</>, 330, 230, [0, -0.9, 1.1], 1.2 * pop(u, 0, 0.25) + 0.001, 0.03)]}), 'p', 'ding', 0.35],
  [T0(24), ({u, T}) => ({bg: 'bed', mv: {o: [0, 0.05, 0.6 + 0.1 * u], z: 1.35}, cards: [note('bk', <>{word('Dinner tonight?', -34, 40)}{word('7:00', 54, 92, '#e2574c')}</>, 380, 230, [0, -1.5, 1.2], 1.2 * pop(u, 0, 0.25) + 0.001, -0.03)]}), 'c', 'phone-buzz', 0.4],
  // every dinner so far: she sits down at 7:29
  [T0(25), ({u, T}) => ({bg: 'restc', ...R, mv: {o: [0.02, 0, 0.15 + 0.2 * u], z: 1.15}, cards: flash(T, u, 0)}), 'c', 'camera-shutter', 0.5],
  [L[25].a + 0.42, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.25, 0.02, 0.25 + 0.2 * u], z: 1.15}, cards: [...guests(T), ...flash(T, u, 1.3)]}), 'c', 'camera-shutter', 0.5],
  [T0(26), ({u, T}) => ({bg: 'restd', ...R, mv: {o: [0.05, 0.03, 1.0 + 0.3 * u], z: 1.2}, cards: [her({t: T, ...walk(T * 4.2, 30), aL: [-60, -128], aR: [60, -128], face: {mouth: 'smile', look: [-3, 0]}}, [lerp(2.0, 1.7, u / 1.2), lerp(2.8, 1.8, u / 1.2), 0], REST)]}), 'c', 'ding-2', 0.35],
  [W(26, 4) - 0.1, ({u, T}) => ({bg: 'rest', ...R, mv: {o: [0.35, 0.05, 0.4 + 0.2 * u], z: 1.3}, cards: flash(T, u, 2.6)}), 'c', 'camera-shutter', 0.5],
  [T0(27), ({u, T}) => ({bg: 'restc', ...R, sat: 0.6, mv: {o: [0.02, 0.02, 0.3 + 0.2 * u], z: 1.25}, cards: [flame(T), seatC({t: T, turn: -0.8, aL: [-52, -190], aR: [40, -196], head: 6, face: {mouth: 'flat', lid: 0.2, look: [-7, 0]}})]}), 'l', 'clock-tick', 0.5],
  [W(27, 7) - 0.05, ({u, T}) => ({bg: 'walk', haze: HZ, mv: {o: [0, 0, 0.7 + 0.3 * u], z: 1.15}, cards: [me({t: T, ...walk(T * 10, 70), lean: 14, face: {mouth: 'yell', brow: 1, look: [0, 3]}}, [26.9, -55.5 - 0.3 * u, 0.16])], threads: speed(T, [26.9, -54, 1.2], [0, -5, 0], 1.6, 10)}), 'c', 'fast-whoosh', 0.3],
  [T0(28) + 0.12, ({u, T}) => ({bg: 'bench', mv: {o: [-0.5, 0.12, 1.1 + 0.2 * u], z: 1.75}, cards: [he(T, {turn: 0.5, face: {mouth: 'o', eye: 1.25, look: [7, 0]}})]}), 'c', 'mg-shimmer', 0.3],
  [W(28, 4) - 0.05, ({u, T}) => ({bg: 'bench', mv: {o: [0.25, 0.1, 0.95 + 0.15 * u], z: 1.65}, cards: [she(T, 0.55, {turn: -0.4, smile: 0.9, face: {mouth: 'smile', look: [-5, 0]}})]}), 'l'],
  [T0(29), ({u, T}) => ({bg: 'bench', mv: {o: [-0.15, 0.02, 0.35 + 0.15 * u], z: 1.2}, cards: [he(T, {turn: 0.5, face: {mouth: 'smile', eye: 1.1, lid: 0.1, look: [7, 0]}}), she(T, 0.45, {smile: 0.8})]}), 'c', 'heartbeat-loud', 0.3],
  // the gap gets smaller
  [T0(30), ({u, T}) => ({bg: 'benchw', mv: {o: [0, 0, 0.3 + 0.15 * u], z: 1.1}, cards: [he(T, {face: {mouth: 'flat', lid: 0.3, look: [5, 0]}}), she(T, 0.35)]}), 'c', 'clock-tick', 0.5],
  [W(30, 6) - 0.05, ({u, T}) => ({bg: 'benchw', mv: {o: [-0.1, 0, 0.9 + 0.15 * u], z: 1.25}, cards: [he(T, {aL: [-60, -120], aR: [80, -230 + 6 * S(T * 6)], face: {mouth: 'smile', look: [6, 0]}}), she(T, 0.18, {smile: 0.7, face: {mouth: 'laugh', look: [-4, 0]}})]}), 'c', 'clock-tick', 0.5],
  [T0(31), ({u, T}) => ({bg: 'bench', mv: {o: [-0.4, 0.03, 0.5 + 0.2 * u], z: 1.35}, cards: [he(T, {turn: 0.4, face: {mouth: 'smile', lid: 0.25, look: [5, 0]}}), she(T, -0.12, {smile: 0.9})]}), 'c', 'mg-shimmer', 0.3],
  [W(31, 5) - 0.05, ({u, T}) => ({bg: 'benchw', mv: {o: [-0.15, 0.05, 0.5 - 0.5 * ease(u / 1.4)], z: 1.12}, cards: [he(T, {turn: 0.4, face: {mouth: 'smile', lid: 0.9}}), she(T, -0.2, {head: -12, lean: -4, smile: 0.9, face: {mouth: 'smile', lid: 0.9}})]}), 'c'],
  // the shelf
  [T0(32), ({u, T}) => ({bg: 'clinicw', lit: 0.8, mv: {o: [0.2, 0.05, 0.2 + 0.6 * ease(u / 2)], z: 1.1}, cards: []}), 'c', 'jorho-whoosh', 0.25],
  [W(32, 5) - 0.05, ({u}) => ({bg: 'shelf', lit: 0.85, mv: {o: [0, 0, 0.0 + 0.1 * u], z: 1.3}, cards: []}), 'c', 'sus-dexter', 0.2],
  [W(32, 15) - 0.1, ({u, T}) => ({bg: 'shelf', lit: 0.9, mv: {o: [0.14, 0, 0.04 + 0.05 * u], z: 1.2}, cards: [pr('bgreen', G, 0.26)], threads: rings([G[0], G[1] - 0.05, G[2]], T, 2, 0.14, 0.6)}), 'l', 'mg-shimmer', 0.35],
  [T0(33), ({u, T}) => ({bg: 'shelf', lit: 0.9, mv: {o: [0.26, -0.02, 0.16 + 0.05 * u], z: 1.6}, cards: [pr('bgreen', G, 0.26)], threads: rings([G[0], G[1] - 0.05, G[2]], T, 3, 0.14, 0.9)}), 'p', 'jorho-ting', 0.35],
  [T0(34), ({u, T}) => ({bg: 'shelf', lit: 0.85, mv: {o: [0.27, -0.03, 0.22 + 0.08 * u], z: 1.9}, cards: [pr('bgreen', G, 0.26), note('nm', <>{word('EEN', 20, 60)}</>, 170, 84, [G[0], G[1] - 0.06, G[2] - 0.035], 0.14 * pop(u, 0.15, 0.25) + 0.001, -0.04)]}), 'p', 'bass-boosted-vine-boom', 0.4],
];

const ALL = tame(SHOTS);
export const Speed12: React.FC = () => <Film vo={vo as never} wav="stick/speed_p12.wav" shots={ALL} over={(t) => <><Stop t={t} at={0} back /><Big t={t} a={T0(25)} b={T0(27)} s="7:29" /><End t={t} dur={vo.dur} /></>}
  sounds={[[0, 'meme-impact', 0.35, 1.5]]} music={[[L[1].a, L[12].a - 0.2, 'blue-yung-kai', 0.12], [L[14].a, L[31].b + 0.2, 'experience-einaudi', 0.17], [L[32].a, vo.dur, 'Investigations', 0.14]]} />;
