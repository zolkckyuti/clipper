"""Cut rules for spoken clips (user rule 2026-12-06: "let speaker finish speaking before cutting").

snap(pieces, words): moves piece boundaries off words: an end that falls inside a word moves to that word's end + 0.12 s
(never into the next word), a start inside a word moves to its start - 0.06 s. Whisper sometimes stretches a word over
the pause after it, so a word's usable end is capped at start + 0.7 s.
lint(pieces, words) then reports, in source/episode time:
  ERROR  a boundary still inside a word (a word cut in half);
  ERROR  a piece ends while the speaker is mid-sentence: the last word has no . ? ! and the next word follows within
         0.35 s (no breath pause), so the cut chops the line. Fix it by ending on the sentence end, or list the boundary
         in cfg "cut_ok" (source seconds) when the interruption is the point;
  WARN   a piece starts mid-sentence (the previous word ends < 0.3 s before it without . ? !).
kreek/prep_ae.py snaps and lints every clip that has transcript words and stops on an ERROR. Narrated clips (no words)
pass: kreek/tyr_vo.py places whole VO lines and refuses overlaps itself.
CLI: python3 kreek/cut_lint.py kreek/clips/<name>.ae.json   (lints the cfg as written, after snapping)"""
import json, sys

PAD_END, PAD_START, MAX_WORD = 0.12, 0.06, 0.7


def load_words(cfg):
    W = []
    for f in cfg.get('words', []): W += json.load(open(f))
    return sorted(([a, min(b, a + MAX_WORD), t] for a, b, t in W if t.strip()), key=lambda w: w[0])


def spoken(p):   # pieces cut from the main source (other sources, e.g. a trailer card, carry no transcript)
    return p[0] != 'freeze' and not (isinstance(p[-1], dict) and 'src' in p[-1])


def snap(pieces, W):
    out = []
    for p in pieces:
        if not spoken(p) or not W: out.append(p); continue
        p = list(p); a, b = p[1], p[2]
        for i, (wa, wb, t) in enumerate(W):
            if wa < b < wb:
                nxt = W[i + 1][0] - 0.03 if i + 1 < len(W) else wb + PAD_END
                b = round(max(b, min(wb + PAD_END, nxt)), 3)
            if wa < a < wb:
                prv = W[i - 1][1] + 0.02 if i > 0 else wa - PAD_START
                a = round(min(a, max(wa - PAD_START, prv)), 3)
        p[1], p[2] = a, b; out.append(p)
    return out


def lint(pieces, W, cut_ok=()):
    ok = lambda t: any(abs(t - x) <= 0.05 for x in cut_ok)
    end_sent = lambda t: t.rstrip('"\'').endswith(('.', '?', '!'))
    errs, warns = [], []
    for i, p in enumerate(pieces):
        if not spoken(p) or not W: continue
        a, b = p[1], p[2]
        for wa, wb, t in W:
            if wa < b - 0.02 < wb - 0.05 and not ok(b): errs.append(f'piece {i} ends at {b} inside "{t}" ({wa:.2f}-{wb:.2f})')
            if wa + 0.05 < a + 0.02 < wb and not ok(a): errs.append(f'piece {i} starts at {a} inside "{t}" ({wa:.2f}-{wb:.2f})')
        before = [w for w in W if w[1] <= b + 0.05]; after = [w for w in W if w[0] >= b - 0.02]
        if before and after and not end_sent(before[-1][2]) and after[0][0] - before[-1][1] < 0.35 and not ok(b):
            errs.append(f'piece {i} ends at {b} mid-sentence: "...{" ".join(w[2] for w in before[-3:])}" | next "{after[0][2]}" at {after[0][0]:.2f}')
        prev = [w for w in W if w[1] <= a + 0.05]
        if prev and not end_sent(prev[-1][2]) and a - prev[-1][1] < 0.3 and not ok(a):
            warns.append(f'piece {i} starts at {a} mid-sentence (after "{prev[-1][2]}")')
    return errs, warns


if __name__ == '__main__':
    CFG = json.load(open(sys.argv[1])); W = load_words(CFG)
    pieces = snap(CFG['pieces'], W); errs, warns = lint(pieces, W, CFG.get('cut_ok', []))
    for x, y in zip(CFG['pieces'], pieces):
        if x != y: print('SNAP ', x[1:3], '->', y[1:3])
    for w in warns: print('WARN ', w)
    for e in errs: print('ERROR', e)
    print(f"{CFG['name']}: {'OK' if not errs else f'{len(errs)} cut error(s)'}" + ('' if W else ' (no transcript: narrated clip)'))
    sys.exit(1 if errs else 0)
