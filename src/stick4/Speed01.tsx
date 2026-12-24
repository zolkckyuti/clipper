// Script 003, part 1: cold open. Voice: stick/003-speed/p01.txt. Places: street:{curb,lane,kerbx} rest:rest
import React from 'react';
import vo from '../stick/speed_p01.json';
import {ease, lerp, seg} from '../stick/rig';
import {Film, type Shot} from './film';
import {bus, type CP, End, Felt, her, HZ, ICE, me, pr, Stop, watch, SUN, tame} from './flash';
import {thing} from './cast';
const S = Math.sin, L = vo.lines, W = (i: number, j: number) => L[i].w[j][1] as number; export const SPEED01_S = vo.dur;
const F = {haze: HZ, ct: 40.2}, ST = {...F, sat: ICE};
const C: Omit<CP, 't'> = {hw: 1, lean: -6, aL: [-120, -214], aR: [96, -300], fL: [-30, -6], fR: [26, -16], face: {mouth: 'laugh', look: [5, 0]}};
const K = L[2].a - 0.1, plate = (y: number) => thing('plate', <g><rect x={-120} y={-30} width={240} height={60} rx={8} fill="#ffd84a" stroke="#1b1230" strokeWidth={6} /><text y={17} textAnchor="middle" fontSize={48} fontWeight={800} fontFamily="Montserrat, Arial" fill="#1b1230">2 L8 4 U</text></g>, [-130, -40, 260, 80], [22.6, y - 0.15, 0.72], 0.85);
export const SHOTS: Shot[] = [
  // moving: she steps back, the bus is right there
  [0, ({u, T}) => ({bg: 'curb', ...F, ct: 40 + u, lit: 1.1, mv: {o: [-0.9, 0, 3.3 + 0.35 * u], z: 1.15}, cards: [bus(-15.4 - 2.2 * u, 'busf', false), her({t: T, ...C, hw: 0.3 + 0.7 * ease(u), lean: -3 - 4 * u}, [23.4, -26, 0])]}), 'c', 'air-horn', 0.16],
  [W(0, 7) - 0.12, ({u, T}) => ({bg: 'lane', ...F, ct: 41 + u, mv: {o: [-0.5, 0.1, 5.4 + 1.2 * u], z: 1.3, r: 0.03}, cards: [bus(-19.2 - 1.6 * u, 'busn', false), her({t: T, ...C}, [23.5, -24.4, 0])]}), 'p', 'bass-boosted-vine-boom', 0.3],
  [L[1].a - 0.12, ({u}) => ({bg: 'kerbx', ...ST, mv: {o: [0.1 + 0.25 * u, 0, 1.6], z: 1.15}, cards: [bus(-22.6, 'busr'), her({t: 1, ...C}, [23.2, -26, 0], SUN, true)]}), 'c', 'record-scratch', 0.16],
  [K, ({u, T}) => ({bg: 'curb', ...ST, lit: 1.1, mv: {o: [0.1, 0, 2.4 + 0.2 * u], z: 1.2}, cards: [bus(-18), her({t: 1, ...C}, [23.4, -26, 0], SUN, true), me({t: T, aL: [-74, -128], aR: [76, -128], face: {mouth: 'smirk', look: [-6, 0]}}, [25.5, -26.2, 0.16])]}), 'l', 'jorho-swish'],
  [L[3].a - 0.1, ({u, T}) => ({bg: 'curb', ...ST, lit: 1.1, mv: {o: [0.35, 0.05, 4.5 + 0.2 * u], z: 1.5}, cards: [me({t: T, head: 4, aL: [-96, -150], aR: [108, -300 + 4 * S(T * 9)], face: {mouth: 'smirk', eye: 1.1, brow: -1, look: [0, 0]}}, [25.4, -26.2, 0.16])]}), 'p', 'jorho-pop', 0.3],
  [L[4].a - 0.1, ({u, T}) => ({bg: 'lane', ...ST, mv: {o: [-0.2, 0.1, 2.6 + 0.3 * u], z: 1.15}, cards: [bus(-16.5, 'busn'), her({t: 1, ...C}, [23.3, -25, 0], SUN, true), me({t: T, aL: [-70, -122], aR: [74, -124], face: {mouth: 'flat', look: [-6, 0]}}, [25.5, -25.6, 0.16])]}), 'c', 'clock-tick', 0.5],
  [W(4, 4) - 0.05, ({u}) => ({bg: 'kerbx', ...ST, mv: {o: [0, 0.1, 1], z: 1.1}, cards: [...watch(3, 1 + u * 22, [22.0, -27.6, 1.55], 1.7, 0.06, u * 200)]}), 'p', 'clock-tick', 0.6],
  [L[5].a - 0.1, ({u, T}) => ({bg: 'kerbx', ...ST, mv: {o: [-0.1 + 0.2 * u, 0.05, 2], z: 1.25}, cards: [bus(-22.8, 'busr'), her({t: 1, ...C}, [23.2, -26.2, 0], SUN, true), me({t: T, aL: [-90, -170], aR: [88, -170], bob: 0, face: {mouth: 'smile', look: [-5, -2]}, lean: 3 * S(T * 3)}, [23.0, -24.7, 0])]}), 'l', 'jorho-swish'],
  [L[6].a - 0.08, ({u, T}) => ({bg: 'lane', ...ST, mv: {o: [-1.2, 0.0, 9 + 0.6 * u], z: 1.25, y: -0.03}, cards: [bus(-17.2, 'busn'), me({t: T, back: true, head: -6, aL: [-74, -130], aR: [92, -268], face: {}}, [23.1, -20.2, 0])]}), 'u', 'mg-swoosh', 0.3],
  [L[7].a - 0.08, ({u, T}) => ({bg: 'lane', ...ST, mv: {o: [-1.35, -0.55, 11.2 + 0.5 * u], z: 1.7}, cards: [bus(-17.2, 'busn'), plate(-17.4), me({t: T, lean: 8, back: true, peek: true, aL: [-80, -128], aR: [120, -200], face: {mouth: 'o', look: [6, 2]}}, [21.6, -18.6, 0], SUN, {h: 1.2})]}), 'p', 'scan-beep', 0.25],
  [L[8].a - 0.1, ({u, T}) => ({bg: 'curb', ...ST, lit: 1.1, mv: {o: [-0.35, 0.05, 4.2 + 0.25 * u], z: 1.3}, cards: [bus(-18.6), her({t: 1, ...C}, [23.4, -26, 0], SUN, true), me({t: T, lean: -6, aL: [lerp(-80, -176, ease(u / 0.5)), lerp(-130, -214, ease(u / 0.5))], aR: [70, -126], face: {mouth: 'flat', eye: 1.1, look: [-8, 0]}}, [25.0, -26.1, 0.16])]}), 'l', 'mg-swoosh2', 0.3],
  [W(8, 5) - 0.05, ({u, T}) => ({bg: 'curb', ...ST, lit: 1.05, mv: {o: [-0.15, 0.25, 5.3 + 0.25 * u], z: 1.75}, cards: [her({t: 1, ...C}, [23.5, -26, 0], SUN, true), me({t: T, lean: -6, aL: [-172, -218 + S(T * 40) * 2], aR: [70, -126], face: {mouth: 'worry', eye: 1.35, lift: 8, brow: 1, look: [-7, 3]}}, [25.0, -26.1, 0.16])]}), 'p', 'vine-boom', 0.4],
  [W(8, 9) - 0.02, ({u}) => ({bg: 'lane', ...ST, lit: 0.95, mv: {o: [-0.7, 0.1, 6.1 + 0.4 * u], z: 1.5}, cards: [bus(-19.4, 'busn'), her({t: 1, ...C}, [23.3, -24.3, 0], SUN, true)]}), 'c', 'meme-impact', 0.3],
  [L[9].a - 0.15, ({u, T}) => ({bg: 'bed', mv: {o: [0, 0, 0.2 + 0.2 * u], z: 1.1}, cards: [pr('clock', [0.05, -1.6, 1.05], 1.25, S(T * 40) * 0.03)]}), 'c', 'jorho-ring', 0.4],
  [W(9, 7) - 0.05, ({u, T}) => { const p = lerp(-2.6, 2.4, u / 1.5), b = Math.abs(S(T * 13)); return {bg: 'restx', mv: {o: [lerp(-0.7, 0.7, u / 1.5), 0, 0.8], z: 1.15}, cards: [me({t: T, lean: 14, turn: 0.8, aL: [-70, -190], aR: [96, -170], fL: [-50 * S(T * 13), -30 * b], fR: [50 * S(T * 13), -30 * (1 - b)], face: {mouth: 'yell', eye: 1.2, brow: 1, look: [6, 0]}}, [p, -1.7, 0.06 * b])]}; }, 'r', 'fast-whoosh', 0.3],
];
export const ALL = tame(SHOTS, {0: ['crush', -0.3, 0.05, 2.6], 1: ['crush', 0.25, 0, 1.7], 2: ['crush', 0, 0.2, 2.5], 3: ['crush+een', 0, 0.2, 2.5], 4: ['een', 0.1, 0.05, 1.5], 5: ['crush+een', 0.05, 0.2, 2.4], 7: ['crush+een', 0, 0.2, 2.6], 8: ['een', 0.4, 0.1, 2.6], 9: ['plate', 0.35, -0.15, 1.7], 10: ['crush+een', 0, 0.15, 2.1], 11: ['crush+een', 0, 0.1, 1.55], 12: ['crush', 0.25, 0, 1.8]});
export const Speed01: React.FC = () => <Film vo={vo as never} wav="stick/speed_p01.wav" shots={ALL} over={(t) => <><Stop t={t} at={L[1].a - 0.12} /><Felt t={t} a={L[4].a} b={L[9].a - 0.15} from={4} to={86} /><End t={t} dur={vo.dur} /></>}
  sounds={[[L[1].a + 0.2, 'heartbeat-loud', 0.4, 2.4], [seg(0, 0, 1), 'cinematic-suspense-riser', 0.16, 2.9]]} music={[[L[9].a - 0.1, vo.dur, 'Sneaky_Snitch', 0.14]]} />;
