---
tags: [project, campaign, tjr, reachclipping]
date: 2026-12-12
---
# TJR $100,000 clipping campaign (Reach Clipping, Content Rewards)

Back to [[START HERE]] · style: [[Bar style]] + the TJR reference (below) + [[deagzzz text styles]]

- **Campaign:** contentrewards.com/c/campaigns/a2730f07-…, rules at reachclipping.com/TJR.
  - **Pay:** $0.50 per 1K views. Minimum 5K views; payout $2.50 minimum, $500 maximum per video.
  - **Platforms:** TikTok, IG Reels, YT Shorts.
- **Rules:**
  - **Hashtags:** the caption must include **#TJR**.
  - **Source:** any video, stream or clip featuring TJR, and the clip must feature TJR.
  - **Look for:** funny moments, memorable quotes, reactions.
  - **Don't:** no logos of any kind, nothing that shows TJR in a negative light, no hate farming or false narratives.
    No botting, reposts or collab posts. No AI-generated content.
  - **Audience:** 50 %+ from English-speaking countries, and the account niche must not be vastly different.
  - **Submission:** within 30 minutes of posting. One strike and you're out.
- **User (2026-12-12):** prioritise **motivational** TJR clips; they get the views.
- **Sources:**
  - YouTube @TJRTrades: listing works, but downloads are bot-checked. Not bypassed (vault rule).
  - TikTok @tylerjrichez: yt-dlp lists and downloads fine (330 videos). The 2023 uploads have burned-in captions and emoji
    graphics mid-frame. Crop above them when the face sits high (7253208659054841131), or skip the video.
  - The 2026 uploads (1080x1920) only have a small caption line at the top, which a centred square crop leaves out.
  - Kick (kick.com/tjr): live trading and gambling VODs.
  - Instagram returned 429.
- **Reference video (user upload, `footage/tjr/ref_tjr.mp4`, 12 s, 720x1280):**
  - **Layout:** the bar layout with a square panel.
  - **Hook:** two white lines plus a small third line, "Everyone follows the same success while… / Wait for it…".
  - **Swap:** at the reveal the top text changes to "We wrote our own success", and the footage cuts from generic crowds
    (graduations) to TJR's lifestyle shots (private jet, Rolls-Royce, Miami skyline, yacht).
  - **Edit:** music only, with an RGB-split glitch, a fade to white and a picture-in-picture pop-in.
- **Template additions (`src/bar/BarClip.tsx`, bar block):**
  - `hook_sub`: the small third line;
  - `hook2: [t, lines]`: the hook swap;
  - `glitch: [t]`: RGB split, red and cyan copies pulled apart for 0.2 s;
  - `wflash: [t]`: a white fade.
- **Clips (2026-12-12):**
  - **tjr_skill:** "If you get the skill of trading… the money will come eventually… you're an infinite money glitch". It ends on the
    AMG he bought a fan, with the hook swapped to "Now he's buying his fans cars". Composite source `footage/tjr/skill_mix.mkv`.
  - **tjr_cashflow:** "work your ass off for 10 years… I am on the side of cash flow… cash flowed more than most founders sell for".
- **User (2026-12-13):** only ONE TJR clip per batch (one dedicated channel). Prioritise virality and retention.
- **tjr_money (2026-12-13):** "Once you realize 10, 20, 30K a day is normal… money is nothing… it's a number on a screen… it'll come
  right back".
  - Source: TikTok 7253928507724565806, cropped to 600 px square above the burned-in captions.
  - Captions sit at dz_y 1400, because the face is low in that crop.
- **Batch 7 (2026-12-14):**
  - **tjr_broke:** "-$2,000 in the bank, $100 a day in fees, DoorDashed 2 days straight on 3 hours of sleep". It ends on the AMG B-roll
    with the hook swapped to "Now he's buying his fans cars".
  - **tjr_98:** "98% of traders fail… they give up or run out of money". The hook swaps on "give up".
  - **Lessons:**
    - Put `hook2` on the exact payoff word (read its time from the prep JSON), never on a piece start, or it spoils the line.
    - Merge "$2 ,000" into one token in the prep JSON.
- **Source:** the 2023 TikToks (podcast set). Crop 600x600 at (60,0) to stay above the burned-in captions.
