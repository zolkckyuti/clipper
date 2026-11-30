// One-word caption timing helper (moved here from the retired src/jorho/kit.tsx when the Jorho, VverPaldo and R3born
// pipelines were merged into the single kreek pipeline, 2026-11-30). Maps raw whisper words onto a cut timeline.
import type {TL} from '../e3/kit';

export type Word = {text: string; at: number; color: string};
const PAL = ['#F9FC35', '#21F5E6', '#58EE28', '#FFFFFF']; // yellow, cyan, green, white (measured Jorho caption colours)
const hash = (s: string, i: number) => [...s].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7 + i * 13);

export const wordsFrom = (raw: {text: string; startMs: number}[], tl: TL, fix: Record<string, string> = {}, colors: Record<string, string> = {}): Word[] => {
  const out: Word[] = [];
  raw.forEach((w) => {
    if (!tl.segs.some(([x, y]) => w.startMs >= x && w.startMs < y)) return; // word was cut
    const bare = w.text.trim().replace(/^[-]+|[.,!?]+$/g, '');
    const text = fix[bare] ?? bare;
    if (!text) return;
    out.push({text, at: tl.out(w.startMs), color: colors[text] ?? PAL[hash(text, out.length) % PAL.length]});
  });
  return out;
};
