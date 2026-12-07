// deagzzzshorts text styles (user training 2026-12-07): the 11 measured styles in src/dz/styles.json, copied unchanged
// from the user's spec (vault/02 Style Guide/deagzzz text styles spec.md, reference sheet vault/assets/deagzzz_text_styles_ref.png).
// Drawn as SVG so every layer of the spec maps to a real filter, back to front:
//   back shadows -> glow 0 -> mid shadows -> glow 1..n -> under_fill shadows -> stroke2/stroke (outside) -> fill
//   (+ evolving turbulence clipped to the letters, + bevel edges) -> centre stroke -> finish (edge soften, chroma bleed)
// All spec numbers are px at 1440 wide; this frame is 1080 wide, so everything is scaled by S = 0.75.
// Shadow blur is an AE-style radius (SVG sigma = blur / 2); Deep Glow radius is used as the sigma itself (matched by eye
// against the reference sheet: radius / 2 gave a visibly weaker bloom).
import React, {useMemo} from 'react';
import {measureText} from '@remotion/layout-utils';
import STYLES from './styles.json';

export type DzStyleId = keyof typeof STYLES;
type Fill = {type: 'solid'; color: string} | {type: 'linear_gradient'; angle_deg: number; stops: [number, string][]};
type Slot = {fill?: Fill; glow_color?: string; glow_scale?: number; stroke?: Stroke; bevel?: Bevel; turbulence?: Turb};
type Stroke = {enabled: boolean; width: number; color: string; position: 'outside' | 'center' | 'inner'; softness: number};
type Bevel = {enabled: boolean; radius: number; angle_deg: number; highlight_color: string; highlight_strength: number;
  shadow_color: string; shadow_strength: number; inner_rim_width: number; inner_rim_color: string; inner_rim_strength: number};
type Turb = {enabled: boolean; scale_px: number; octaves: number; evolution_hz: number; seed: number; strength: number; bias: number;
  color_hi: string; color_lo: string; drift_vx?: number; drift_vy?: number};
type Shadow = {dx: number; dy: number; blur: number; spread?: number; color: string; opacity: number; layer: 'back' | 'mid' | 'under_fill'};
type Glow = {radius: number; opacity: number; color: string; blend: 'normal' | 'add'};
type Style = {
  font: {italic: boolean; size: number; tracking_em: number; word_gap_em: number; line_height: number; skew_deg: number; stretch_x: number};
  layout: {auto_split_lines: number; asterisk_wrap: boolean; default_y_ratio: number};
  color_mode: string; split_ratio?: number;
  palette: {fill: Fill; glow_color: string; glow_scale: number};
  slots?: Record<string, Slot>; bevel?: Bevel; stroke?: Stroke; stroke2?: Stroke;
  shadow: Shadow[]; glow: Glow[];
  texture: {turbulence?: Turb; flicker?: {enabled: boolean; freq_hz: number; depth: number}};
  animation: {entry: string; word_stagger_s?: number; word_fade_s?: number; char_stagger_s?: number; char_fade_s?: number;
    fade_in_s?: number; exit_fade_s: number; scale_start: number; scale_end: number; float_amp_px: number; float_rot_deg: number;
    entry_blur_y?: number; entry_blur_dur_s?: number};
  finish: {edge_soften_px: number; chroma_bleed: number};
};
export const DZ = STYLES as unknown as Record<DzStyleId, Style>;

const S = 1080 / 1440, W = 1080, H = 1920;
const c01 = (x: number) => Math.max(0, Math.min(1, x));
const cubicOut = (x: number) => 1 - Math.pow(1 - c01(x), 3);
const backOut = (x: number) => { const k = 1.70158, p = c01(x) - 1; return 1 + (k + 1) * p ** 3 + k * p ** 2; };
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);

type Ch = {ch: string; slot: string; word: number; idx: number};
/** Split the text into lines and give every character its colour slot (spec "color_mode"). */
const layoutChars = (st: Style, raw: string, accent?: number[]): Ch[][] => {
  const words = raw.toUpperCase().split(/\s+/).filter(Boolean);
  const n = st.layout.auto_split_lines >= 2 && words.length > 1 ? 2 : 1;
  let lines: string[][] = [words];
  if (n === 2) {   // balanced split by characters
    let best = 1, bd = 1e9;
    for (let k = 1; k < words.length; k++) { const d = Math.abs(words.slice(0, k).join(' ').length - words.slice(k).join(' ').length); if (d < bd) { bd = d; best = k; } }
    lines = [words.slice(0, best), words.slice(best)];
  }
  const out: Ch[][] = []; let wi = 0, ci = 0;
  const total = words.join('').replace(/[^A-Z0-9$]/g, '').length;
  const punct = (c: string) => /[?!*]/.test(c);
  lines.forEach((lw, li) => {
    const row: Ch[] = [];
    lw.forEach((w, k) => {
      if (k > 0) row.push({ch: ' ', slot: '', word: wi, idx: ci});
      const letters = w.replace(/[^A-Z0-9$]/g, '').length; let lk = 0;
      for (const c of w) {
        let slot = 'fill';
        const m = st.color_mode, isP = punct(c);
        if (m === 'two_line_dual') slot = isP ? 'punct' : li === 0 ? 'line0' : 'line1';
        else if (m === 'accent_last_word') slot = (accent ? accent.includes(wi) : wi === words.length - 1) ? 'accent' : 'base';
        else if (m === 'split_two') slot = ci < Math.round(total * (st.split_ratio ?? 0.5)) ? 'slot_a' : 'slot_b';
        else if (m === 'flag_tricolor_two_line') {
          const flagWord = n === 2 ? li === 1 && k === 0 : true;   // first word of line 2 carries the flag
          if (n === 2 && li === 0) slot = 'line0';
          else if (flagWord && !isP) { const a = Math.ceil(letters / 3), b = Math.floor((letters - a) / 2); slot = lk < a ? 'tri0' : lk < a + b ? 'tri1' : 'tri2'; }
          else slot = 'plain';
        }
        row.push({ch: c, slot, word: wi, idx: ci});
        if (!isP && /[A-Z0-9$]/.test(c)) { ci++; lk++; }
      }
      wi++;
    });
    out.push(row);
  });
  return out;
};

const slotOf = (st: Style, name: string): Required<Pick<Slot, 'fill' | 'glow_color' | 'glow_scale'>> & Slot => {
  const s = (st.slots ?? {})[name] ?? {};
  return {fill: s.fill ?? st.palette.fill, glow_color: s.glow_color ?? st.palette.glow_color, glow_scale: s.glow_scale ?? st.palette.glow_scale,
    stroke: s.stroke, bevel: s.bevel ?? st.bevel, turbulence: s.turbulence ?? st.texture.turbulence};
};

export type DzProps = {text: string; style: DzStyleId; t: number; dur: number; y?: number; accent?: number[]; maxW?: number; id: string};

/** One caption in a deagzzz style. t = seconds since it appeared, dur = its life (entry, life scale + float, exit). */
export const DzText: React.FC<DzProps> = ({text, style, t, dur, y, accent, maxW = 1000, id}) => {
  const st = DZ[style];
  const A = st.animation;
  const txt = st.layout.asterisk_wrap && text.includes('*') ? text : text;
  const lines = useMemo(() => layoutChars(st, txt, accent), [st, txt, accent]);
  const fam = 'LemonMilkBold', fstyle = st.font.italic ? 'italic' : 'normal';
  let fs = st.font.size * S;
  const ls = st.font.tracking_em, wsp = st.font.word_gap_em;
  const widthOf = (row: Ch[], size: number) => measureText({text: row.map((c) => c.ch).join(''), fontFamily: fam, fontSize: size, fontWeight: '700',
    letterSpacing: `${ls * size}px`}).width + Math.max(0, row.filter((c) => c.ch === ' ').length) * wsp * size;
  const wMax = Math.max(...lines.map((r) => widthOf(r, fs) * st.font.stretch_x));
  if (wMax > maxW) fs *= maxW / wMax;
  const lh = fs * st.font.line_height;
  const cy = y ?? st.layout.default_y_ratio * H;
  const words = Math.max(...lines.flat().map((c) => c.word)) + 1;

  // per-character alpha from the entry animation
  const alpha = (c: Ch) => {
    if (A.entry === 'word_fade') return c01((t - c.word * (A.word_stagger_s ?? 0.13)) / (A.word_fade_s ?? 0.11));
    if (A.entry === 'typewriter') return c01((t - c.idx * (A.char_stagger_s ?? 0.06)) / (A.char_fade_s ?? 0.07));
    return 1;
  };
  let gA = A.entry === 'word_fade' || A.entry === 'typewriter' ? 1 : c01(t / (A.fade_in_s ?? 0.08));
  gA *= c01((dur - t) / A.exit_fade_s);
  // life: scale_start -> scale_end, slow float; entries that move the whole caption
  const life = c01(t / Math.max(0.01, dur));
  let sc = A.scale_start + (A.scale_end - A.scale_start) * life, dy = 0, blurY = 0;
  if (A.entry === 'pop_scale') sc *= 0.7 + 0.3 * backOut(t / 0.22);
  if (A.entry === 'ending_slam') {
    const p = c01(t / (A.entry_blur_dur_s ?? 0.22));
    sc *= 1.25 - 0.25 * cubicOut(p); dy = -60 * S * (1 - cubicOut(p)); blurY = ((A.entry_blur_y ?? 22) * S / 2) * (1 - p);
  }
  const fx = A.float_amp_px * S * Math.sin((t / 2.6) * 2 * Math.PI), fy = A.float_amp_px * S * Math.sin((t / 3.4) * 2 * Math.PI + 1);
  const rot = A.float_rot_deg * Math.sin((t / 3.1) * 2 * Math.PI);
  const flick = st.texture.flicker?.enabled ? 1 - st.texture.flicker.depth * 0.5 * (1 + Math.sin(2 * Math.PI * st.texture.flicker.freq_hz * t)) : 1;

  const P = `dz${id}`;
  const slotsUsed = [...new Set(lines.flat().map((c) => c.slot).filter(Boolean))];
  const lineY = (li: number) => cy + (li - (lines.length - 1) / 2) * lh + fs * 0.36;   // caps sit centred on cy
  const textProps = {x: W / 2, textAnchor: 'middle' as const, fontFamily: fam, fontStyle: fstyle, fontWeight: 700, fontSize: fs,
    letterSpacing: ls * fs, wordSpacing: wsp * fs};
  /** the caption's letters; paint(c) gives the per-char fill, opacity mult and stroke */
  const Letters: React.FC<{fill: (c: Ch) => string; op?: (c: Ch) => number; stroke?: string; sw?: number; filter?: string; style?: React.CSSProperties; tx?: number; ty?: number}> =
    ({fill, op = () => 1, stroke, sw, filter, style: css, tx = 0, ty = 0}) => <g filter={filter} style={css} transform={`translate(${tx} ${ty})`}>
      {lines.map((row, li) => <text key={li} {...textProps} y={lineY(li)} stroke={stroke ? stroke : undefined} strokeWidth={sw} strokeLinejoin="round"
        fill={stroke ? 'none' : undefined}>
        {row.map((c, k) => <tspan key={k} fill={stroke ? 'none' : fill(c)} fillOpacity={c.ch === ' ' ? 0 : alpha(c) * op(c)} strokeOpacity={alpha(c) * op(c)}>{c.ch}</tspan>)}
      </text>)}
    </g>;
  const gradId = (slot: string) => `${P}g_${slot}`;
  const fillOf = (c: Ch) => { const f = slotOf(st, c.slot).fill; return f.type === 'solid' ? f.color : `url(#${gradId(c.slot)})`; };

  const shadowsAt = (layer: Shadow['layer']) => st.shadow.map((s, i) => s.layer !== layer ? null : [...Array(Math.ceil(s.opacity))].map((_, k) =>
    <Letters key={`${layer}${i}_${k}`} fill={() => s.color} op={() => Math.min(1, s.opacity - k)} filter={`url(#${P}sh${i})`} tx={s.dx * S} ty={s.dy * S} />));
  const glowAt = (i: number) => { const g = st.glow[i]; return [...Array(Math.ceil(g.opacity))].map((_, k) =>
    <Letters key={`gl${i}_${k}`} fill={(c) => (g.color === 'inherit' ? slotOf(st, c.slot).glow_color : g.color)}
      op={(c) => Math.min(1, g.opacity - k) * slotOf(st, c.slot).glow_scale} filter={`url(#${P}gl${i})`}
      style={g.blend === 'add' ? {mixBlendMode: 'screen'} : undefined} />); };
  const strokes = (pos: 'under' | 'over') => [st.stroke2, st.stroke, ...slotsUsed.map((s) => slotOf(st, s).stroke)].map((sk, i) => {
    if (!sk || !sk.enabled) return null;
    const isSlot = i >= 2, slotName = isSlot ? slotsUsed[i - 2] : '';
    if ((sk.position === 'center') !== (pos === 'over')) return null;
    return <Letters key={`st${pos}${i}`} fill={() => 'none'} stroke={sk.color} sw={(sk.position === 'outside' ? 2 : 1) * sk.width * S}
      op={(c) => (isSlot ? (c.slot === slotName ? 1 : 0) : 1)} filter={sk.softness > 0.5 ? `url(#${P}soft)` : undefined} />;
  });
  // turbulence + bevel per slot (a slot can carry its own; otherwise the style's)
  const turbSlots = slotsUsed.filter((s) => slotOf(st, s).turbulence?.enabled);
  const bevSlots = slotsUsed.filter((s) => slotOf(st, s).bevel?.enabled);
  const evo = (tb: Turb) => t * tb.evolution_hz * 0.5;   // seed cross-fades: the noise churns in place, it does not slide

  return <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: gA}}>
    <defs>
      {slotsUsed.map((s) => { const f = slotOf(st, s).fill; if (f.type !== 'linear_gradient') return null;
        const a = ((f.angle_deg - 90) * Math.PI) / 180;   // 180 = top -> bottom
        return <linearGradient key={s} id={gradId(s)} x1={0.5 - Math.cos(a) / 2} y1={0.5 - Math.sin(a) / 2} x2={0.5 + Math.cos(a) / 2} y2={0.5 + Math.sin(a) / 2}>
          {f.stops.map(([o, c], k) => <stop key={k} offset={o} stopColor={c} />)}</linearGradient>; })}
      {st.shadow.map((s, i) => <filter key={i} id={`${P}sh${i}`} x="-50%" y="-100%" width="200%" height="300%">
        {(s.spread ?? 0) > 0 && <feMorphology in="SourceGraphic" operator="dilate" radius={(s.spread ?? 0) * S} result="d" />}
        <feGaussianBlur in={(s.spread ?? 0) > 0 ? 'd' : 'SourceGraphic'} stdDeviation={(s.blur * S) / 2} /></filter>)}
      {st.glow.map((g, i) => <filter key={i} id={`${P}gl${i}`} x="-50%" y="-150%" width="200%" height="400%">
        <feGaussianBlur stdDeviation={g.radius * S} /></filter>)}
      <filter id={`${P}soft`} x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation={0.6 * S} /></filter>
      {bevSlots.map((s) => { const b = slotOf(st, s).bevel!; const a = (b.angle_deg * Math.PI) / 180, r = b.radius * S;
        const lx = Math.cos(a) * r, ly = -Math.sin(a) * r;   // light direction (maths angle, y down on screen)
        return <filter key={s} id={`${P}bv_${s}`} x="-10%" y="-50%" width="120%" height="200%">
          <feGaussianBlur in="SourceAlpha" stdDeviation={r * 0.5} result="b" />
          <feOffset in="b" dx={-lx} dy={-ly} result="toL" /><feComposite in="SourceAlpha" in2="toL" operator="out" result="hlA" />
          <feGaussianBlur in="hlA" stdDeviation={r * 0.25} result="hlB" />
          <feFlood floodColor={b.highlight_color} floodOpacity={Math.min(1, b.highlight_strength)} /><feComposite in2="hlB" operator="in" result="HL" />
          <feOffset in="b" dx={lx} dy={ly} result="fromL" /><feComposite in="SourceAlpha" in2="fromL" operator="out" result="shA" />
          <feGaussianBlur in="shA" stdDeviation={r * 0.25} result="shB" />
          <feFlood floodColor={b.shadow_color} floodOpacity={Math.min(1, b.shadow_strength)} /><feComposite in2="shB" operator="in" result="SH" />
          <feMorphology in="SourceAlpha" operator="erode" radius={Math.max(0.5, b.inner_rim_width * S)} result="er" />
          <feComposite in="SourceAlpha" in2="er" operator="out" result="rimA" />
          <feFlood floodColor={b.inner_rim_color} floodOpacity={Math.min(1, b.inner_rim_strength * 2)} /><feComposite in2="rimA" operator="in" result="RIM" />
          <feMerge result="m"><feMergeNode in="SH" /><feMergeNode in="HL" /><feMergeNode in="RIM" /></feMerge>
          <feComposite in="m" in2="SourceAlpha" operator="in" />
        </filter>; })}
      {turbSlots.map((s) => { const tb = slotOf(st, s).turbulence!; const ph = evo(tb), k0 = Math.floor(ph);
        const [lr, lg, lb] = hex(tb.color_lo), [hr, hg, hb] = hex(tb.color_hi);
        const fn = (lo: number, hi: number) => { const d = hi - lo; return {slope: 2.2 * d, intercept: lo + d * (tb.bias - 0.6)}; };
        return [0, 1].map((k) => <filter key={`${s}${k}`} id={`${P}tb_${s}_${k}`} x="0" y="0" width="100%" height="100%" colorInterpolationFilters="sRGB">
          <feTurbulence type="fractalNoise" baseFrequency={1 / (tb.scale_px * S)} numOctaves={tb.octaves} seed={tb.seed + k0 + k} />
          <feColorMatrix type="matrix" values="0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0 0 0 0 1" />
          <feComponentTransfer>
            <feFuncR type="linear" {...fn(lr, hr)} /><feFuncG type="linear" {...fn(lg, hg)} /><feFuncB type="linear" {...fn(lb, hb)} />
          </feComponentTransfer></filter>); })}
      {turbSlots.map((s) => <mask key={s} id={`${P}mk_${s}`} maskUnits="userSpaceOnUse" x={0} y={0} width={W} height={H}>
        <Letters fill={(c) => (c.slot === s ? '#fff' : '#000')} /></mask>)}
      <filter id={`${P}fin`} x="-10%" y="-60%" width="120%" height="220%">
        <feGaussianBlur in="SourceGraphic" stdDeviation={`${(st.finish.edge_soften_px * S) / 2} ${(st.finish.edge_soften_px * S) / 2 + blurY}`} result="e" />
        <feGaussianBlur in="SourceGraphic" stdDeviation={`${st.finish.chroma_bleed * S} ${st.finish.chroma_bleed * S + blurY}`} result="c" />
        <feComponentTransfer in="c" result="c2"><feFuncA type="linear" slope={0.3} /></feComponentTransfer>
        <feMerge><feMergeNode in="c2" /><feMergeNode in="e" /></feMerge>
      </filter>
    </defs>
    <g transform={`translate(${W / 2 + fx} ${cy + dy + fy}) rotate(${rot}) scale(${sc * st.font.stretch_x} ${sc}) skewX(${st.font.skew_deg}) translate(${-W / 2} ${-cy})`}
      filter={`url(#${P}fin)`}>
      {shadowsAt('back')}
      {st.glow.length > 0 && glowAt(0)}
      {shadowsAt('mid')}
      {st.glow.slice(1).map((_, i) => glowAt(i + 1))}
      {shadowsAt('under_fill')}
      {strokes('under')}
      <Letters fill={fillOf} />
      {turbSlots.map((s) => { const tb = slotOf(st, s).turbulence!; const fr = evo(tb) % 1;
        const ox = (tb.drift_vx ?? 0) * S * t, oy = (tb.drift_vy ?? 0) * S * t;
        // 'normal' turbulence (aura, gold sweep) is a texture over the fill, not a replacement: half strength matched the sheet
        return <g key={s} mask={`url(#${P}mk_${s})`} opacity={c01(tb.strength) * flick * ((tb as Turb & {blend?: string}).blend === 'two_tone' ? 1 : 0.5)}>
          {[0, 1].map((k) => <g key={k} opacity={k === 0 ? 1 : fr} transform={`translate(${ox % (tb.scale_px * S * 8)} ${oy})`}>
            <rect x={-W} y={cy - 2 * lh - 200} width={3 * W} height={4 * lh + 400} filter={`url(#${P}tb_${s}_${k})`} /></g>)}
        </g>; })}
      {bevSlots.map((s) => <Letters key={s} fill={(c) => (c.slot === s ? '#fff' : 'none')} filter={`url(#${P}bv_${s})`} />)}
      {strokes('over')}
    </g>
    {words === 0 && null}
  </svg>;
};
