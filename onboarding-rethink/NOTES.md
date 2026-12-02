# Onboarding funnel: 3 Dec update (Ivan call, 3 Dec ~1 AM PH)

Same prototype, brought up to Ivan's 3 Dec call. Review page title is now "Onboarding funnel". Not pushed (GitHub Pages auto-deploys; Veejay reviews before Ivan). Spec: the static board in the handover folder `onboarding-rethink-2026-12-02/` (index.html, notes.md 3 Dec section).

## What changed

| Ivan said (3 Dec) | Prototype now |
|---|---|
| Questionnaire first, then the funnel | Steps 2 to 7 unchanged. Finishing them lands on the new search loading screen. |
| First search: "this will take two to three minutes. This is what we're doing ... why don't you try to make your own script?" | New screen "Finding your lip oil breakouts": timer, what the search does, button Make your own script. |
| Make your own script: "start with idea, what's the product" | Live Script page layout (Start with your idea, Brief Buddy, Suggested products) with her search term in the box. |
| Script loading: "this will take one minute. Check out our breakouts and we'll let you know when it's done." | New screen "Writing your script" with that line and button Check out breakouts. |
| While both load, browse breakouts; notify them | Breakouts shows a strip for the search and the script. Each turns dark with See results / See script when done. The strip also shows on Script, Results, Analyze, Library and Home, so the notification appears wherever she is. |
| Script done should notify (today only search does) | See script opens the finished script (sample lines; the live Script page is unchanged). Ticks Write your first script. |
| Chips: "these are all good" | Page 1 chips are now the 7 live products (Lip oil, Moisturizer, Pilates, Crocs, Owala, Rhode beauty, Nike). Formats and Hashtags rows removed to match. Top 5 rule kept. |
| "I'm gonna make library available for the not pro user" | Library stays fully unlocked on Free. |
| Glowing button: "maybe, maybe not" | The 27 Nov red dot stays, marked OPTIONAL on the review page. |
| Ask Lester: partial search results while loading | Noted on the review page footer, not built. |
| Use one test account that never finishes onboarding | Noted here for testing the live app. |
| (board fix) new user is on Free | Top bar shows a "Free" label next to the avatar. |

Old flow removed: "Watch top breakouts while you wait".

## Prototype timing (sped up)
Search runs 45 s, script 20 s (copy says 2 to 3 minutes and about 1 minute). Opening Breakouts makes the script finish 5 s and the search 10 s later, so both notifications can be seen.

## Sample data
Only Lip oil has its own sample set (copied from the 3 Dec board). Other chips reuse the closest older sample set: Moisturizer > #SkinTok, Pilates > Resistance bands, Crocs > Unboxing, Owala > #TikTokMadeMeBuyIt, Rhode beauty > GRWM, Nike > Day in my life. Their hooks may mention other products.

## Wording added that Ivan did not say (needs Veejay's OK)
- Same as the board: "Finding your lip oil breakouts", the line on what the search does, "We'll let you know when your results are ready", "Writing your script", button labels Make your own script and Check out breakouts, both notification texts, "Top lip oil breakouts".
- New in the prototype: strip lines "We'll let you know when it's ready" / "We'll let you know when it's done", "Your script" page title and its 3 sample lines (hook, body, CTA), "Script page, same as live" note.
- Page 1 still says "A product, a format or a #hashtag" and "It takes 1 to 2 minutes" (live copy, not changed) while chips are products only and the new screen says 2 to 3 minutes.

## Open questions (same as the board)
1. While she waits, Breakouts for her search topic, or a category like top beauty breakouts?
2. Notifications as a strip (built) or a pop-up?
3. If she skips Make your own script, she stays on the loading screen and can use the nav. OK?

---

# Onboarding rethink: notes for Ivan's 27 Nov DM

Prototype: `index.html` (review page with a jump bar and notes) wraps `app.html` (the clickable app at phone width). `data.js` holds the live onboarding props plus the sample breakouts. `live.css` is the live stylesheet as captured on 25 Nov, untouched.

Built only from Ivan's 27 Nov notes. Steps 2 to 7 run the live flow code from the 25 Nov capture unchanged. Analysis and the Script Writer are stand-ins marked "same as live".

## Each of Ivan's points, and what the prototype does

| Ivan wrote | Prototype |
|---|---|
| Q1: page 1 chips should be better thought out, each with an amazing top 5 | Same live page 1. The chips are now 6 formats and 4 products, each with its own hand-picked top 5 (sample data). The live Hashtags row stays, and each of its 8 tags gets its own top 5 too. |
| "product review": the 5 videos given aren't the very best | Tapping Product review ends on a results page whose first 5 are the strongest for that topic, with the rest of the search after them ("See all 48"). |
| User has nothing to do while the first search runs: make top 5 to 10 breakouts available and prompt them to go there | After the questions, Home shows the running search with one button: "Watch top breakouts while you wait". It opens Breakouts with the top 6 for the same topic, ready right away. |
| (same point) make sure those videos are extremely relevant | The 6 shown match the topic of her search, not the general Top Breakouts list. |
| Return to results when the search is done | A bar at the top of Breakouts shows the search time. When it finishes it turns dark with "See results". Home shows the same "Your results are ready" block. |
| Library: move Searches to the left, unlock Searches only (call 27 Nov: unlock them all) | Library tabs are now Searches, Analyzed, Saved, Scripts, all unlocked. Each keeps what she made for free; the limit is on making more (searches, analyses, scripts), and Saved says saving is on Creator and Pro. |
| Not a clear path from start to all features: each screen needs one clear next step | Each screen has one primary action: Start my search, then Watch top breakouts, then See results, then Analyze #1 (bar at the bottom of results), then Write a script, then the checklist's next task. |
| Task checklist: search, create script, analyze video, connect account, plus a few already-done steps | "Get started" on Home: Create your account (ticked), Tell us what you film (ticked after the questions), Search for breakouts, Write your first script, Analyze a video, Connect your TikTok. Count and segment bar at the top. The next task gets the one Start button. |
| Glowing button on features they haven't tried? (call 27 Nov: a notification dot, "unread basically") | A small red dot, like an unread badge, on the Write a script card, the Script tab, the Analyze button on result #1, and the avatar (Connect). It goes away once the feature is used. Also from the call ("analysis is ready, it's very hidden"): an analyzed video's card swaps Analyze for a teal "Analysis ready · open" button. |

## Decided on the 27 Nov call

**Library:** unlock all four tabs and limit the actions instead (Ivan: "unlock them all and then maybe like more analysis more save more searches"). Built.

**New features:** paused. Ivan: "no features... Pause for now. Log ideas." Marketing and ads come first. Usability fixes to what exists are fine. The ideas below are logged for later, not proposed.

**Logged ideas: free features with a light dev lift (paused)**
1. Hooks only, free: from any breakout, show the 3 hook options from the Script Writer's Choose a Hook step without writing the full script. Reuses an existing step.
2. Weekly Top Breakouts for her niche, free: the Breakouts page already ranks videos; filter it by the topics from onboarding step 2.
3. One free analysis per search: let her analyze the #1 result of each free search, so the checklist's Analyze step never hits a paywall.

Not checked: what the free plan includes today for analysis, saving and scripts. Please confirm before choosing.

## The chips, and why each one

Rule used: a chip stays only if it is something a UGC creator can film this week, and if it can have a hand-picked top 5. Sources are files already in the repo or the handover folder.

| Chip | Group | Why | Source |
|---|---|---|---|
| Product review | Formats | Ivan's own example. The most common paid UGC ask. | Live chip (`onboarding-live-2026-11-25/data.json`); "Honest review" format #6 in `research/hooks-formats-2026-11-02.md` |
| Unboxing | Formats | Easy to film with no talking, and named in TikTok Shop's own guide. | Live step 3 style option; format #9 in hooks-formats |
| GRWM | Formats | Live chip and a live style option. Fits beauty, the biggest niche in step 2. | Live chip; format #12 in hooks-formats; sample set in `top-breakouts/app-data.json` |
| Before and after | Formats | Clear payoff, works for home and beauty. Note the claim risk flagged in hooks-formats. | Live step 3 style option; format #10 in hooks-formats |
| Day in my life | Formats | Live chip. Works for any niche, so it suits creators who don't have a product yet. | Live chip ("Day in my life"); format #13 in hooks-formats |
| Storytime | Formats | Live chip and live style option. Talking head, no product needed. | Live chip; live step 3 option |
| Lip liner | Products | Kept from the live product chips; beauty is the largest niche. | Live chip |
| Self-tanner | Products | Kept from the live product chips; strong before-and-after visuals. | Live chip |
| Resistance bands | Products | Adds a fitness product so the products aren't all beauty. | `top-breakouts/app-data.json` (Fitness sample) |
| Closet organizer | Products | Adds a home product; "My closet is 4 feet wide" is already in the sample set. | `top-breakouts/app-data.json` (Home sample) |

Dropped from live: Moisturizer, Collagen powder, Shoes, Green screen and POV, to make room for the new formats and products. The Hashtags row stays exactly as live (#UGCcreator, #TikTokMadeMeBuyIt, #TikTokShop, #SkinTok, #CleanTok, #MomTok, #FoodTok, #GymTok), each with its own sample top 5. One thing to watch when picking the real top 5: #UGCcreator mostly returns videos about doing UGC, so its picks should be creator how-tos, not product videos.

How the real top 5 could work (for Lester, not built): for each chip, someone runs the search, picks the 5 with the highest multiple over usual views that are clearly filmable, and pins them. Refresh weekly.

## Things to know before sharing

- All videos, view counts, usual views and handles are sample data written for the prototype (see the header of `data.js`). Handles are blurred on screen. No Score badges are shown. Thumbnails are the stock photos from `top-breakouts/assets/`.
- A typed search that doesn't match a chip falls back to a sample set in the prototype. In the app, typed searches can't have a hand-picked top 5.
- The prototype search takes 90 seconds (the live note says 1 to 2 minutes), but finishes 15 seconds after she opens Breakouts so the hand-back can be seen.
- I didn't add a "Write a script" button to breakout cards. The script step is reached from Analyze, Home and the Script tab, which already exist.
- Lock card copy: the live card says "Save breakouts and searches...". Since Searches is now free, the prototype drops "and searches". I'm not sure the lock card copy I used is current live copy (it comes from a 28 Oct audit screenshot).
- The Home layout is the live Home (pink Breakout Finder and teal Write a script cards, from the live CSS). The search block and the checklist sit above them.
- Desktop: the review page shows the phone-width app with notes beside it. The desktop app layout (sidebar) was not designed in this round.

### 3 Dec, Breakouts screen matched to live
- Breakouts now mirrors the live page (ugcbreakouts.com/top, checked 3 Dec in Chrome H): title, "Product or #hashtag" search, Try chips (Collagen powder, Shoes, GRWM, Storytime), Top Breakouts with category chips (All, Beauty, Food, Home, Fashion, Fitness, Tech), cards with Score / Views / Likes / Comments / Shares, handle · followers · days, caption, Analyze video.
- Category is preselected from her step 2 topic (Beauty by default), per Ivan 3 Dec "check out top beauty breakouts". Replaces the made-up "Top lip oil breakouts" list.
- Live layout read from desktop; the phone stacking (one card per row) is assumed. Sample cards only.

### 3 Dec, chips swapped after the live top-5 check (Veejay OK)
- Checked every live chip's top 5 in the real app (marketing-strategy-2026-11-07/85-chip-top5-check-2026-12-03.md). Dropped Nike (fail: #1 at 1x usual, 2 to 4 yr old), Crocs (reseller ad, 4 yr old), Lip oil (old shop posts) and Owala (mixed, 10 mo to 2 yr old).
- New chips: Lip liner, Mascara, Moisturizer, Sunscreen, Pilates, Rhode beauty. Demo search is now Lip liner, with its real live top 5 captions, views and ages (images and lengths are sample).
- The old made-up Lip liner set is kept as "Lip liner (old sample)" so it no longer overrides the real one.

### 3 Dec, results cards matched to live
- Results now mirror the live results page: "Breakouts for lip liner", Showing 5, Sort, the "Make a script from this search" banner, and list cards with thumb + #rank + Breakout Score ring, caption, handle, followers, views, "Nx their F followers · age", likes / comments / shares / eng., "Analyze this video" (turns to "Analysis ready").
- Replaces the big-image card from the 2 Dec board ("card B"); Ivan's pick of card B was not found in his messages, so live wins.
- Scores, likes, comments, shares and images are sample; captions, views, followers and ages are the real lip liner top 5.
