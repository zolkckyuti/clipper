---
tags: [style, standing-rules, hooks, retention]
date: 2026-12-06
---
# Retention playbook (hooks, pacing, payoff)

Back to [[START HERE]] · [[Bar style]] · user, 2026-12-06: "we need better clips… what makes audiences stay to watch… you're not applying what I'm giving you".

## The 1.3M-view reference, beat by beat (BYB Trevor "20,000$ Card Loses Value because of this brutal mistake💀", 15.2 s)
| t | what happens |
|---|---|
| 0.0 | First spoken words are the stakes: "This card, I promise you, **$20,000**." The hook text says the same number. Picture, sound and text agree in the first second. |
| 1.8–3.1 | The twist lands at once: "Yeah… what is it now?" "**500 bucks.**" The viewer now has a loss and no reason for it. |
| 3.6–7.0 | "Why?" is asked on screen; the explanation starts but is not finished. |
| 7.5–10.5 | Payoff: "sometimes the players… if you don't sign on time" (the late redemption). A cutout of NBA legends on "players", red arrow + name on Trevor. |
| 10.8–15.2 | Laughter reaction, then it ends abruptly and loops. |
- 9 cuts in 15 s (a new picture every ~1.5 s): host cam, Trevor, laughing guests, cutaway, colour flash.
- No silence over 0.3 s anywhere. Mean loudness −15 dB (loud, dense).
- Topic is money + loss + a mistake: emotion, not information.

## What our first Bar batch got wrong (measured)
- **Openings were setups, not stakes.** Trevor pre-snap opened on a 5.6 s question; Aspire brand on Emma's 7 s question; Popdarts wire on a name ("Kyle Stevenson representing South Carolina").
- **Some opened on the payoff.** Aspire school said "got kicked out" in the first 4 s, so the hook's question was answered before the viewer had a reason to stay.
- **Long holds:** 4.8–6.1 s on one picture in the podcast clips (reference: ~1.5 s).
- **Informational topics** (a percentage, a shell series, a brand decision) with no number, loss or conflict in the hook.
- **Cuts clipped words** (fixed by kreek/cut_lint.py).

## The rules (apply to every clip)
1. **Pick the moment for emotion:** money, a loss, a mistake, a reveal, conflict, disbelief, a gift reaction. Skip "interesting information" unless it carries a number and a surprise.
2. **Second 0 = stakes.** Cold open on the most charged spoken line: a number, a claim, a reaction ("That's for me?"). Never open on a question someone asks, an intro, a name or a title card.
3. **Hook text = concrete stake + withheld cause.** A number or specific thing, plus "this/THIS/why/what happened" that only the clip answers. The hook text and the first spoken line point at the same thing. Never put the answer in the hook or in the first 40 % of the clip.
4. **Payoff at 55–75 % of the clip**, then a reaction, then end within ~1.5 s (abrupt end → loop). Under 20 s; 12–16 s is the sweet spot.
5. **A new picture every 1–2 s:** speaker / reaction / punch-in / cutaway / flash. Never hold one framing more than 2.5 s.
6. **No dead air** over 0.3 s; let each speaker finish the sentence (cut rule).
7. **Point at the subject** with repo assets (e.g. `public/res/circle_arrow.png`, cutouts) when the stake is an object or a person the viewer must find.

## Research notes (web, 2026-12-06)
Sources are mostly creator/vendor blogs with weak numbers; they agree on the mechanics, not on exact figures:
- Shorts' "Viewed vs swiped away": keep swipe-away under ~25 % in the first seconds; slow intros, logos and static openings lose viewers.
- Curiosity gaps / open loops and shock or stakes hooks hold better than direct address or instructions.
- Rewatches (loops) push retention over 100 %, a plausible distribution signal; end so the last beat flows into the first.
Links: fliki.ai/blog/youtube-shorts-algorithm-explained · unityfilms.net/youtube-shorts-analytics · virvid.ai/blog/first-3-seconds-hook-faceless-shorts-2026 · greenfroglabs.com/blog/anatomy-of-viral-hook · vidiq.com/es/blog/post/double-youtube-watch-time-looping-shorts · clippingcollective.com/guides/clipping-campaign-data-2026

## Hook text formula (user 2026-12-06: "everything except the hooks is good, the hooks are just not engaging enough")
Placement is already right (measured on the reference): hook in the top bar directly above the video (y 286-384), white
Montserrat ExtraBold, natural case, ending in one emoji; subtitles one word at a time mid-video. Only the wording changes.
- **Shape:** line 1 = a concrete, specific stake (number, name, loss, superlative); line 2 = the withheld cause or outcome
  with a pointer word: "because of THIS", "just so he could do THIS", "but changed THIS", "and nobody knew who won".
  Reference: "20,000$ Card Loses Value / because of this brutal mistake💀".
- **Specific beats vague:** "$20,000 card", "a Tiger Woods card for 4 years", "at 16" beat "this card", "a gift", "young".
- **Loss / conflict / disbelief verbs:** loses, refused, got kicked out, admits, nobody knew, cloned, ruined, turned down.
- **Never state the answer.** The clip may open on the stake (even "got kicked out"), but the cause stays hidden until
  the payoff.
- **Truthful:** every word must be backed by the footage (no invented prices, rarity or reactions).
- Emoji: 💀 (brutal/fail), 😳 (shock), 😭 (sad/funny), 👀 (reveal). One, at the end.
- First batch rewrite (2026-12-06): "He kept a Tiger Woods card for 4 years / just so he could do THIS😳", "Even Trevor
  Lawrence admits / he's wrong THIS often😳", "Speed got kicked out of school at 16 / because of THIS😭", "Speed refused to
  sign with a brand / because of THIS👀", "The national title came down to ONE throw / and nobody knew who won😳",
  "Bungie is adding THIS / to an extraction shooter😳", "Bungie cloned Marathon's Assassin / but changed THIS👀",
  "The announcer spotted a 'unicorn' / in the semifinal… watch the table👀".
