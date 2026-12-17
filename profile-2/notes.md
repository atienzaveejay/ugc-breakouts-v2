# Profile 2.0, first pass (15 Dec 2026)

Prototype: `index.html` (switch A / B at the top, or open `index.html#a` / `#b`). Screenshots in `shots/`. All numbers are sample data for a made-up account, @sample.creator.

## What Ivan asked (11 Dec call)

- "I think a lightweight win could be an improvement in our profile page, profile analysis."
- Veejay: "it's very barebones and it's not visually appealing too."
- Ivan: "It's not a feature, it's a redesign anyway."
- Ivan: "profile 2.0 can make it better... how do we make a profile that looks sick."
- 14 Dec: Ivan called it "the A-B profile 2.0 design" and said to go ahead without inspo.

## The current page (live, ugcbreakouts.com/account/profile)

From the live code: a handle row, a 3-number strip (usual views, biggest breakout, broke out), "Your numbers" (time frame, 6 numbers, a chart with 5 tabs), a teal "Play your story" button, the biggest breakout as one small row with its Breakout Score, "What your breakouts share", then "Change my TikTok". Every part is the same small white box, so nothing stands out. The biggest result (41x) is 18px, the same size as follower count.

## What changed and why

- **One hero number.** The biggest breakout multiple is now the largest thing on the page (A), or the breakout count leads (B). Refactoring UI: hierarchy through size, weight and color, not more boxes.
- **Breakouts come before account totals.** The page is about breakouts, so "Your numbers" (followers, likes, chart) moved down. Nothing was removed.
- **Uses what the Rewind story already works out.** Best day, best length, hashtags, engagement, hook style and the top breakouts are already worked out for the Rewind cards. The profile page didn't show them before.
- **Same app look.** Colors, font (Plus Jakarta Sans), Breakout Score ring, teal story button and button styles all come from the live CSS. Corners are smaller (12px cards, 8px buttons), not 16px. There are no pills, no eyebrow labels, no gradients and no confetti.
- **Chart tabs** are now underline tabs, not pill chips.

## A vs B

- **A, the report:** a big "41x your usual views" hero, then a bar chart of the last 30 videos against your usual, then your top 3 breakouts, then what works for you.
- **B, your grid:** looks like your own TikTok profile grid, with breakouts outlined in coral and their multiple shown on the video. A switch shows all videos or breakouts only. What your breakouts share sits beside the grid on desktop.

## Questions for Lester (data)

1. The profile page payload has `usualLabel`, `biggestLabel`, `rateLabel`, `biggest`, `share`, `numbers`, `chart` and `videos`. These fields come from the **Rewind story** cards: `day` (best day + multiple), `length` (best length), `hashtags`, `engagement` and `top` (ranked breakouts with multiples). Can the profile page get them too?
2. **Per-video multiple** (views ÷ usual) and a **breakout flag** on each video in `videos`: both options need them. Is the flag "Breakout Score 60 or more"? A treats 3x usual as a breakout only as a placeholder.
3. **Bar chart (A):** do we have views for the last 30 videos, newest first? Pinned posts and slideshows are left out of "usual", so should they also be left out of the chart?
4. **Grid (B):** do we have thumbnail images for every video read (all 62), or only for the ones we analyzed? Does `videos` include all of them or only the ones in the time frame?
5. **Followers total** (18.4K) shows on the Rewind reading screen (`followersLabel`). Is it on the profile payload too?

## Questions for Ivan

1. A or B? Or a mix: A's hero and chart above B's grid?
2. Should "Your numbers" (followers, likes, chart) stay on this page, or move behind a link? It doesn't say anything about breakouts.
3. Is it OK that the page leads with the biggest multiple? For a new creator with no breakout yet it would say "closest so far", like the Rewind does today.

## Not done

Nothing has been committed, pushed or sent. Empty states (no TikTok connected, still reading, no breakouts) are not redesigned yet.

## v9 (16 Dec)

Prototype: `v9/index.html` (one responsive page: phone under 900px, desktop with the side nav above). Screenshots in `v9/shots/`: phone-first, phone-full, phone-share, desktop-first, desktop-full, desktop-share. Sample data for @maria.makes.ugc, taken from Ivan's mock.

**Base:** Ivan's own Profile 2.0 mock (16 Dec, 6:45 AM, 13 screens in `ivan-mock-2026-12-16/`), improved. v8 was only used for parts (chart code, sheets, motion). Brief: Ivan's 16 Dec call notes (bars too thin on mobile, try Social Pulse style cards, possible info overload) and the 9:26 AM chat with Veejay: too many numbers; keep it clean and easy to read at a glance; like other analytics apps, one big number and one graph per block with details on tap or hover; keep the big number on top; the circle hero is great for a demo video.

### What we kept from Ivan

- The circle hero as the first thing on the page: handle, "My biggest breakout", the 41x circle with the hook, "128K views. I usually get 3.1K.", Why it worked (hook, format, topic), "What's your breakout? ugcbreakouts.com". Share and Download sit right under it.
- His section order and tab names (Overview, Breakouts, Last 30 videos, What works), his Breakout Score, level and Viral Pro progress, "Try a new hook here", "My top breakouts" with "Make another like this", followers by month, best day and best length charts, and "Get today's idea".
- All his sample numbers, except the ones fixed below.

### What we changed and why

- **The hero card is now the share image** (Ivan: "above the fold highly shareable"). Share opens a sheet with that card as a 9:16 image, plus an achievement card ("2 breakouts this week"). It has Save image and Copy link. Download saves the hero card directly. Our logo stays small at the foot, so the creator's 41x is the hero.
- **One big number and one chart per block, details on tap** (Veejay and Ivan, 9:26 AM). The 5-stat row (likes, comments, shares, saves, engagement) moved into a sheet behind "See this video's likes, saves and shares". The 8-number account grid is now one number (6.2K followers) with the month bars, and the other 7 numbers sit behind "All my account numbers". Line and bar charts show their detail in a line above the chart when you tap or hover.
- **Last 30 videos: 30 thin bars became 30 thick tiles** (Ivan 16 Dec: bars too thin on mobile, or switch to cards). It keeps his "8 of 30" headline, so all 30 videos still show. Each tile is 44px tall, shows its multiple and can be tapped. The posting-gap markers moved onto the tiles, so the separate "How often I posted" dot grid is gone (its 30-day window did not match the 30-video chart).
- **Repeats merged** (Ivan: info overload). The Breakout Score card, the "13 points to Viral Pro" card and both "How to raise my score" blocks are now one card. Best day and best length appear once, as charts, not as both cards and charts. Best hook, topic, format, sound and hashtags are one list under What works. Usual views now appear twice instead of 3 times: in the hero sentence and as the one number on the usual-views chart. The "Over time" views-per-video chart was dropped because the usual-views chart says the same thing more simply.
- **Numbers fixed so they agree across the page** (Ivan: "I didn't QA it very well"):
  - Sephora haul: 4.8K views was 1.5x a 3.1K usual, not 0.4x. It is now 1.2K views.
  - Followers: his title said 4.1K to 6.2K, the axis said 4.2K to 6.1K, one card said 90 days and another said 4 months. Now: 4.1K on 1 Sep, +2.1K by month, 6.2K now.
  - Engagement: his line ended above 7% but the label said 6.8%. It now ends at 6.8%.
  - Posting gaps: one of his "3+ day" gaps was 2 days. Gaps are now marked on the videos, not on days.
  - Chart axis: it ran to 40x while the tallest bar was 19x. The tiles need no axis.
  - Bottom nav: the Library tab was highlighted on the profile page. It no longer is.
  - The 41x and 27x breakouts are dated before the last 30 videos, which explains why the chart tops out at 19x.
- **House rules restored:**
  - Underline tabs instead of pill tabs.
  - No pills anywhere: no "Trending up", hashtag, "New hook", "Next level" or red multiple badges.
  - No caps eyebrow labels. "MY BIGGEST BREAKOUT" is now "My biggest breakout".
  - No gradients: the circle, covers and charts are flat.
  - 12px cards, 8px buttons.
  - Exactly 6 type sizes (13/15/17/22/28/72), none under 13px. Checked with a script at 390 and 1440.
  - No sideways scroll at either width.
- **Motion kept subtle:** digits pop in, tiles and bars rise in, lines draw, the score ring fills, the sheets slide, and button labels change to "Saved to Photos" or "Link copied" with a check that draws. Reduced motion is respected.

### Questions for Ivan (max 3)

1. Achievement card: which wins should it support? For example X views this week, N breakouts this week or month, or a new best multiple. And if a creator has none this week, should it hide or fall back to the biggest breakout?
2. Last 30 videos as tiles instead of bars: does the 6 x 5 tile grid read as a chart to you, or should phone show the last 12 as thick bars and desktop the full 30?
3. The share card leaves out the 5 engagement numbers and the Why it worked row so the 41x stands out. Is that the right cut, or do you want Why it worked on the image too?

### Questions for Lester (data for share cards, max 3)

1. Can the server render the hero card and the achievement card as 1080x1920 PNGs (for Save image and Download), or should we draw them in the browser?
2. "Copy link" needs a public URL per card (for example ugcbreakouts.com/c/<id>) that shows the card and a sign-up button. Is that OK to build, and should cards stay public forever or expire?
3. For the achievement card we need, per creator: views and video count for the last 7 days, and the breakouts (multiple and date) in the last 7 and 30 days. Can the profile payload include these, plus the cover image and hook text of the biggest breakout for the circle?

### Not done

Nothing committed, pushed or sent. No real image export (Save image, Download and Copy link only show the state change). Empty states (no breakout yet, still reading, no TikTok connected) are not designed. The video covers are flat color blocks, not real thumbnails.

## v10 (16 Dec)

Prototype: `v10/index.html` (copied from v9, v9 untouched). Screenshots in `v10/shots/`: phone-first, phone-full, phone-share, desktop-first. All taken after the hero video and every poster had loaded. Same sample data and number fixes as v9 (usual 3.1K, 41x = 128K, 8 of 30, 6.2K followers and so on).

Veejay's brief: "we have to improve his" (go further than a cleanup) and "let's put actual videos here too so it's easier to visualize".

### Patterns borrowed from real creator analytics

1. **YouTube Studio: compare to your own typical, and say why in a sentence.** Studio compares each video with the channel's typical results (for example retention against the last 10 videos of similar length), and the overview gives plain-language notes on why views are above or below usual. We already use "my usual", so v10 adds one plain line under each section heading: "Half my breakouts came in my last 10 videos", "My breakouts have these in common", "What works for me, put into one video".
2. **TikTok Studio: open a video and see its numbers next to the video itself.** The video sheet now plays the real clip beside its 41x and the 5 engagement numbers. Before, it showed a colored block.
3. **Spotify Wrapped: one story per card, cards built to be posted.** Share cards were already 9:16. Now they carry real faces: the hero card uses the 41x frame in its circle, and the "2 breakouts this week" card shows the two breakout covers with their multiples.
4. **Instagram and most dashboards: one headline number plus a change against the last period.** This was kept from v9, for example "3.1K, up from 2.4K a month ago". No new numbers were added.
5. **Wrapped and Studio both end on what to do next.** v10 ends with a "My next video" card that turns What works into one specific video: a hook to try, format, topic, length and when to post. It has "Write this script" and "Another hook" buttons.

### What improved over Ivan's mock, and why

- **Real videos make the page feel alive in a demo.** The 41x video plays muted on a loop inside the circle. A soft dark scrim keeps the hook and the 41x readable. This scrim is the only gradient on the page. The 41x counts up from 1 as the page loads.
- **The top breakout cards are real covers.** On desktop they play on hover. On phone the card most in view plays, and a tap opens the video sheet with the clip playing.
- **The last 30 videos grid shows real covers on the 8 breakout tiles.** The covers are tinted coral, so the tiles still read as breakouts at a glance. The other 22 tiles stay plain.
- **The "Try a new hook" rows show the real covers:** the Sephora haul, a woman talking to camera for "hey guys, quick update", and a morning glass of water for the 5 am routine.
- **One story from top to bottom:** biggest win (the hero), then more wins (top breakouts), then how I'm trending (last 30 videos, usual views going up, lowest 3), then what works, then my next video. Ivan's mock ended on a score card. v10 ends on what to make next.
- **A specific next action you can tap.** Ivan's "Get today's idea" was vague. The score card now says "My next one is ready", and its "See my next video" button scrolls to the plan and highlights it. "Another hook" swaps the hook line with a small blur transition.
- **Kept everything Ivan liked:** the big number on top, the circle hero, shareable above the fold, Share and Download, his tab names, the score and level.
- **House rules re-checked at 390 and 1440 by script:**
  - Exactly 6 type sizes (13/15/17/22/28/72).
  - No sideways scroll.
  - No button label overflows its button.
  - 12px cards, 8px buttons.
  - Underline tabs, no pills, no caps eyebrow labels.
  - Solid bottom nav on phone.

### Pexels credits (free Pexels license, hotlinked: small SD mp4s and poster frames, nothing downloaded)

- 41x moisturizer POV (hero, card 1, share card, next video): https://www.pexels.com/video/a-woman-applying-moisturizer-on-her-face-while-looking-at-a-mirror-5937419/
- 27x "3 things I stopped doing to my skin at night": https://www.pexels.com/video/woman-scrubbing-her-face-with-soap-7593973/
- 19x GRWM serum: https://www.pexels.com/video/a-woman-applying-makeup-on-her-face-12322643/
- 14x SPF check: https://www.pexels.com/video/a-woman-applying-sunscreen-on-her-face-7467138/
- Sephora haul (lowest): https://www.pexels.com/video/a-woman-in-a-hijab-holding-a-makeup-kit-4621002/
- "hey guys, quick update" (lowest): https://www.pexels.com/video/expressive-woman-speaking-indoors-36931662/
- "trying the 5 am routine" (lowest): https://www.pexels.com/video/woman-drinking-a-glass-of-water-while-seated-on-bed-6446182/
- Poster frames only, on the other 6 breakout tiles:
  - https://www.pexels.com/video/woman-applying-cream-on-her-face-8996171/
  - https://www.pexels.com/video/close-up-video-of-woman-applying-serum-on-her-face-8131891/
  - https://www.pexels.com/video/a-woman-rubbing-a-facial-care-product-on-her-face-7597966/
  - https://www.pexels.com/video/woman-applying-cosmetic-product-on-her-face-7191148/
  - https://www.pexels.com/video/close-up-of-a-young-woman-applying-cream-on-her-face-12322665/
  - https://www.pexels.com/video/woman-applying-moisturizer-to-her-face-6925816/

### Open questions (max 3)

1. Ivan: the "My next video" card adds one new idea, a ready-made hook built from what works. Should "Write this script" open the Script tab with this hook filled in? And do we write the hook ourselves or does the AI write it?
2. Lester: can we get a short muted preview (or at least the cover image) for each TikTok video? The live video plays in the hero and the top breakouts. Without it, the page falls back to the cover images.
3. Ivan: on phone, the top breakout cards play when they scroll into view, not on tap, because the tap opens the video sheet. Is auto-play in view OK, or should a tap play the card inline instead?

### Not done

Nothing committed, pushed or sent. Save image, Download and Copy link still only show the state change. Empty states are not designed. The hooks in "Another hook" are sample text.

## v11 (17 Dec)

Prototype: `v11/index.html` (copied from v10, v10 untouched). Screenshots in `v11/shots/`: phone-full, desktop-l30.

Veejay's brief: v2 of v10 that keeps more of Ivan's graphs, plus the lines and grids on his graphs.

- **Last 30 videos is Ivan's bar chart again** (v10 had swapped it for tiles): 30 bars, gridlines at 3x, 10x and 40x, dashed "usual" line, below-usual bars hang under the line, gold dotted lines with a dot on top for 3+ day gaps, 11x/14x/19x labels, "30 videos ago" to "latest", his legend. Bars are thicker than in his mock (his note: too thin on mobile). Tap or hover a bar: the others fade and the readout names the video.
- **Ivan's "How often I posted" grid is back**, as 7 weeks of days (30 posts), gap days in gold, "4 a week" and "2 gaps of 3+ days". Tap a day to see what went out. Post dates match the breakout cards (14x on Sat 12 Dec, 19x on Tue 15 Dec).
- **Line charts get his horizontal gridlines with y labels** (2K/2.5K/3K, 4%/5.5%/7%) and a light fill under the line.
- **Followers bars get his +420/+610/+700/+370 labels** and faint gridlines.
- **Best day bars get his value labels** (0.9x, 2.1x ...) over the dashed usual line, plus a 2x gridline.
- **Best length rows get his grey tracks and the 1.2x/2.0x values on the right**, dashed usual line kept.
- Desktop: the posting grid sits under the bar chart so both columns end level.
- Re-checked at 390 and 1440: still 6 type sizes, no sideways scroll.

## v12 (17 Dec)

Prototype: `v12/index.html` (copied from v11; v10 and v11 untouched). Screenshots in `v12/shots/`.

Veejay's call: our chart style over Ivan's, except his line charts. Keep all of Ivan's chart types.

- **Ivan's chart types, our style:** the 30-bar chart keeps his chart type, but without his 3x/10x/40x grid, value labels or dotted lines. It has v10's look: thick rounded bars, dashed usual line, a thin solid gold mark for gaps, and a tap readout. The posting grid, followers-added bars, best day and best length are back in v10 style, with no value labels, tracks or gridlines.
- **Line charts in Ivan's style:** gridlines with y labels, a gradient fill fading down, an open dot at the end, and start/middle/end labels.
- **Ivan's line chart types added:** "Views per video" (coral, weekly average over 12 weeks, in Last 30 videos) and "Followers over time" (teal, inside All my account numbers, next to engagement). Weekly followers follow the monthly adds (+420/+610/+700/+370). Views per video for the last 7 weeks are the averages of the 30 sample videos.
- Re-checked at 390 and 1440: 6 type sizes, no sideways scroll.

## v13 (17 Dec)

Prototype: `v13/index.html` (copied from v12; v10, v11 and v12 untouched). Screenshots in `v13/shots/`: phone-full, desktop-full, desktop-l30.

A polish audit of v12 against the design checklist, with fixes only. No new features and no copy changes.

- **Checked and passing, no change needed:**
  - 6 type sizes (13/15/17/22/28/72), none under 13px.
  - No sideways scroll at 390 or 1440, and no JS errors.
  - Every tap readout works: followers bars, 30-bar chart, posting grid days and gap days, all 4 line charts (mouse and touch), best day, best length.
  - The tabs scroll to their sections, and the Share, video and account sheets open and close.
- **Fix 1, phone:** the "What works for me" list card touched the "Best day to post" card with no gap, because `.wwg` only had a gap in the desktop query. It now stacks with the same 12px gap as the other cards.
- **Fix 2, desktop:** in Last 30 videos, the right column ran about 165px longer than the left after v12 added "Views per video". The columns now sit as rows:
  - The 30-bar chart is full width.
  - The posting grid sits beside "Try a new hook here".
  - The two line charts sit side by side.
  - Each row ends level. The phone order is unchanged.
- **Fix 3:** the footer and `<title>` now say v13.
- **Not a bug:**
  - The hook-row thumbnails looked blank in a full-page capture, but they lazy-load once scrolled into view.
  - The sidebar only looks short in full-page captures. It is sticky at 100vh in a real browser.

## v14 (18 Dec)

Prototype: `v14/index.html` (copied from v13; v13 and earlier untouched). Switch the hero with "Hero option A / B / C" above it, or open `v14/index.html#a`, `#b`, `#c`. Screenshots in `v14/shots/`: phone-hero-A, phone-hero-B, phone-hero-C, phone-full, desktop-full, desktop-hero-A/B/C.

Brief: Ivan, 18 Dec: "More options and ideas for profile 2.0". Still open from 15 and 16 Dec: more graphs and charts, a more visual above the fold for demos, highly shareable, one big number per graph, big number on top, circle hero for demo videos.

- **3 hero options, each with the big number on top. Same sample data, nothing new invented.** Each one replays its reveal when picked, so each can be screen-recorded from the start.
  - **A, the circle (improved):** the ring is now 41 segments, one for each "usual", and they light up one by one as the 41x counts up from 1. 128K counts up too. The circle is a little bigger on phone (296px). Everything else is as in v13.
  - **B, the 41x as a chart:** 41x in 72px on top, then two bars: my usual (3.1K) as a thin dark sliver and this video (128K) as a 9:16 bar, 41 times taller, with the video playing inside and faint lines marking each "usual". The bar grows up from the usual line as the 41x counts up. Tapping the video opens it. Why it worked and the footer are kept.
  - **C, this week:** "2 breakouts this week" on top (from the existing share card), then this week's 4 videos as bars against the dashed usual line. The 19x and 14x play inside their bars, and the 0.7x and 1.0x sit flat on the line. Tap a bar for its title, multiple, views and day. Below it: "107K views on 4 videos. I usually get 3.1K a video."
- **2 new charts, each one big number + one chart + tap readout, in our style:**
  - **Breakouts, "My latest breakout" 19x, up from 4.2x:** the 8 breakouts in the last 30 videos, oldest to latest (4.2x to 19x), with a dashed usual line. The latest one is in coral.
  - **Last 30 videos, "Views from my 8 breakouts" 78% of my views (232K of 299K):** one thick bar, with each of the 30 videos as a block sized by its views and the breakouts in coral. Tap a block for its views and share. On desktop it sits full width under the 30-bar chart.
- Nothing Ivan put in was removed. Labels changed only on the new parts. The footer and `<title>` now say v14.
- Checked at 390 and 1440 with a script, for each option:
  - 6 type sizes (13/15/17/22/28/72), none under 13px.
  - No sideways scroll and no JS errors.
  - The tap readouts work: option C bars, both new charts, the 30-bar chart and best day.
  - No em dashes.

### Open questions

1. Which hero, A, B or C? Or should B or C be a second share card instead of the hero?
2. The share sheet's first card is still the circle (A), even when B or C is picked. Should it follow the chosen hero?
3. C has no Why it worked row, and "See this video's likes, saves and shares" under it still opens the 41x video.

### Not done

Nothing committed, pushed or sent.

## v15 (18 Dec)

Prototype: `v15/index.html` picks between 5 versions, `v15/a.html` to `v15/e.html` (v14 and earlier untouched). Shared parts are in `v15/core.css` and `v15/core.js`. Screenshots in `v15/shots/`, per version: `<x>-phone-top`, `<x>-phone-full`, `<x>-share-card` (9:16), `<x>-share-card-1x1`, `<x>-phone-share`, `<x>-desktop-top`, `<x>-desktop-share`, `<x>-anim-strip` (3 frames) and `<x>-anim.webm` (390x844 screen recording).

Brief: Veejay, 18 Dec: more versions of the profile, "very, very shareable", "play with psychology". Built from the 3 reels he sent (research/shareable-reels-2026-12-18.md): Ryan Naghibzadeh's app animations people post (real objects: a receipt printing, a ticket tearing, a badge peeling like a sticker) and Charles Liu's 20 psychology principles.

Each version is built around one object to share. Under it, every version keeps the same profile core, cleaned up: the 41x big number card (A, D, E), Breakout Score with "13 points to Viral Pro", my top breakouts, the 30-video bar chart with tap readout, and My next video (in E the ticket is the plan, so this becomes What works for me).

- **A, my December receipt.** The month prints out of a slot line by line, with a short stop per line like a thermal printer. "Tear off and share" tugs the receipt away and opens the share card. "Print again" replays it.
  - Principles: fresh start effect (a month-to-date receipt that resets on the 1st), social currency (a total worth posting), price anchoring (the November number sits next to the December one).
  - Derived: December so far = the last 10 of the 30 sample videos (3 to 15 Dec): 10 videos, 4 breakouts (11x, 7.2x, 14x, 19x), 177K views, 17.7K a video. November = the 18 videos before them: 116K views, 6.4K a video. The bars on the receipt are those 10 December videos.
- **B, my creator card.** A trading card deals in face down and turns over. The 41x counts up as it lands and the Viral Pro bar fills. Tap the card, or Flip, to see the stats on the back. Title above it: "I'm a 41x creator".
  - Principles: identity-based habits ("I'm a 41x creator"), status (Breakout Creator level, score 87), endowed progress (87 of 100, 13 points to Viral Pro).
  - Derived: none. Back of the card uses existing numbers (41x/128K, 19x 2 days ago, 78%, POV hooks, Tuesday 7 PM, 15 to 25s, 6.2K +2.1K since Sep).
- **C, my last 30 videos as a story.** 7 cards you tap through, one number each, with story progress bars. Hold or Pause to stop it. Card 5 hides the biggest breakout behind a blur until you tap ("And my biggest ever?"), then the 41x video comes into focus and the 41x counts up. The last card is "Video 1 of my next 30".
  - Principles: curiosity gap (the 41x waits for a tap), fresh start effect ("Next 30 start now"), social currency (the recap card).
  - Derived: 299K views on the last 30 videos and the date range 30 Oct to 15 Dec (from the posting days in v11). 299K, 78% and 232K were already in v14.
- **D, my sticker sheet.** 6 earned stickers and 3 still to earn. They land on the sheet one by one, and the new one (19x) lifts its corner. Tap any sticker and it peels off from the corner along a fold, lifts off the sheet and becomes the share card. The 3 locked ones show progress.
  - Principles: endowed progress (Viral Pro 87 of 100, 4-week streak 3 of 4), variable reward (a surprise sticker unlocks with the next breakout), social currency (each sticker is a small brag).
  - Derived: "10x club" = 5 videos at 10x or more (41x, 27x, 19x, 14x, 11x). New ideas, not stats: the sticker names, the 4-week streak goal and the surprise sticker.
- **E, a ticket to my next breakout.** A boarding pass for my next video: 3.1K (my usual) to 3x+ (a breakout), the hook, Tue 22 Dec at 7 PM, length, format, topic. The route line draws in. "Remind me" stamps the pass "Booked". Pull the stub down (or tap "Tear and share") and it tears off along the perforation, pivoting on its right corner. The stub's barcode is my last 30 videos.
  - Principles: commitment and consistency (a public "Hold me to it"), loading the trigger (the reminder), social currency (the stub to share).
  - Derived: Tue 22 Dec = the next Tuesday after 18 Dec (best day and time from What works). Reminder time 6:30 PM is a new default.
- **Share flow, all 5:** Share opens a sheet with the card at Story 9:16 or Square 1:1, "UGC Breakouts ugcbreakouts.com" small at the bottom, plus Save image and Copy link (state change only, as in v14).
- **Motion:** real-object physics only. Paper feed, card deal and turn, blur to focus, a peel along a fold, a tear on a pivot. No bounce, confetti, tilt or shimmer. With reduced motion everything shows in its final state.
- Checked at 390 and 1440 with a script, for each version: 6 type sizes (13/15/17/22/28/72), none under 13px; no sideways scroll; no JS errors (also with reduced motion); the share sheet opens with the card at both sizes; no em dashes.

### Open questions

1. Which object, or which 2? They could live together: for example the story (C) as the hero and the receipt (A) as a monthly card in the share sheet.
2. Stickers (D) and the ticket (E) add new things to track: sticker rules and a planned post time with a reminder. Is that OK to build, or should v1 stay with only numbers we already have (A, B, C)?
3. Lester: December so far and November totals (A) need views and dates per video by month. Does the profile payload have dates for every video?

### Not done

Nothing committed, pushed, uploaded or sent. Save image and Copy link only show the state change.
