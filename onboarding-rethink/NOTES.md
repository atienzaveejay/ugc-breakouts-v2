# Onboarding funnel: 4 Dec v5 (Ivan's 4 Dec 12:08 and 12:12 PM Slack DM)

| Ivan (4 Dec, Slack DM) | Prototype now |
|---|---|
| 12:08 "results and breakouts use the video card of our UGCB LIVE website version - these card layouts are not what i'm looking for" / "should be this" + screenshot of the live web Breakouts grid | Results and Breakouts both use the live web card: markup copied from ugcbreakouts.com/top (article.r4c, read 4 Dec), styles from live.css untouched. Big teal score + info button, Views / Likes / Comments / Shares strip, @handle · followers · age, quoted hook, Analyze video. The old results list card (rank badge, score ring, "Nx their followers") is gone. Results data unchanged (real live top 5 for chips with LV data, sample otherwise). |
| 12:12 "searching animation - you have lip liner and videos of that - but we wont have the videos of the search - just make them general videos" | The scanner wall now shows 8 general live videos from other niches (FoodTok, travel, home workout, Owala, nurse, GymTok, dental, #ugccreator; Pilates as a spare), the same wall for every search. The "Nx usual" labels on lit tiles were removed, since those numbers were her search's results. |

Not changed: Home "New Breakouts this week" list (live Home, SAME AS LIVE). Screenshots: `shots-4dec-v5/`.

---

# Onboarding funnel: 4 Dec v4 (Ivan's 4 Dec 5:33 AM Slack notes)

| Ivan (4 Dec, Slack DM) | Prototype now |
|---|---|
| First search loading: "new visual, not a mixing bowl. something about finding or searching" | Search scanner: a magnifier sweeps a 4 x 2 wall of real video thumbnails; the chip's real top 5 light up one by one with "Nx usual". Live search steps, timer and counters stay. The script loading keeps the live bowl (it is the live page). |
| "'got a minute?' isnt the best hook - try our script writer (better description)" | Card title "Try our Script Writer", line "Give it a product or an idea and get a script you can film today: a hook, the body and a call to action, in your style. Your search keeps running.", button "Write a lip liner script". |
| Home: "checklist is the focus - should be below breakout and script" | Checklist moved below Breakout Finder and Write a script. The results-ready block stays at the top. |
| Her first results: "should be video cards from LIVE breakouts" | Results cards use real live data for every chip (thumbnail, handle, Breakout Score, likes, comments, shares, engagement), read 4 Dec from the Library searches (0 searches spent). Breakouts page Top Breakouts (Beauty) uses the live list from /top?category=Beauty. Thumbnails saved in `live-thumbs/` (86 files). Handles are no longer blurred (Ivan 26 Nov: no blur). |
| "script writer pages look like a totally new design - make sure it's clear we're not updating these?" | Black "SAME AS LIVE" label on the Script start page, script loading and the finished script, saying what (if anything) is new on each. |
| "home page items below the fold - not on this mock - dont want lester to be confused" | Added the live Home below the cards (read 4 Dec on the Pro account), under a "SAME AS LIVE" label: last-search suggestion, New Breakouts this week (4 real cards), Your TikTok (live copy), Recent searches / analyses / scripts (each once she has one). |
| "processing bars (top of screen)- should not be a timer or a progress bar - those can get stuck - just a circular motion that 'it's working'" | Top bars show a spinner and the line only: no timer, no progress bar. Same on the search loading card, the Home search card and the onboarding pill. The script loading keeps the live mixer's own bar (live page). |
| 5:19 AM questionnaire: "remove rhode beauty from products - add 1 more topic and jobs to even it out" | Products: Rhode beauty out (5 left). Topics: Christmas added (all 5 under a week old, 64x to 1946x usual; seasonal, swap in January). Jobs: Hairstylist added (14 to 136 days, 67x to 810x, all on topic). Both from existing Library searches, 0 searches spent; real thumbnails. Same list in the questionnaire demo. Corporate 9 to 5 was the other job option (skipped earlier by Veejay); wear test and cheap vs expensive failed (off-topic or old). |

Wording added by us (needs OK): the Script Writer card line and button; the three SAME AS LIVE labels; "Everything below here is the live Home, not changing."; Recent scripts row text "lip liner · 0:30 · 4 parts" copies the live row format.


---

# Onboarding funnel: 4 Dec v2 (Ivan's 3 Dec Slack notes)

Built from Ivan's notes in the Slack DM thread under "Onboarding funnel prototype (clickable, mobile)", 3 Dec (5:28, 8:29 to 8:41, 11:38 AM). Only those notes are built. Base: commit f46ce6e (the version Ivan saw). Not pushed. Screenshots: `shots-4dec/`.

## Each note and what changed

| Ivan (3 Dec, Slack) | Prototype now |
|---|---|
| 5:28 "let's find/add more to the list - they're pretty product based, maybe add other categories sahm, professions" + 8:29 to 8:31 "pilates workout/fitness", "#ugccreator is a good one", "home workout is good", "travel tips or hotel review" | Page 1 has two new chip rows. Topics: Home workout, Travel tips, #ugccreator. Jobs: Nurse. Each candidate was searched live on 4 Dec (Pro account) and kept only with a strong top 5, as Veejay promised at 7:51 and 8:40. Results below. The new chips open their real top 5 (captions, x usual, followers, age) in the prototype. |
| 5:28 "1 - by category 2 - top strip 3 - home" | Read as where the chips show (page 1 by category, then the top strip and Home). Page 1 now groups chips by category. Top strip and Home not changed: see open question 1. |
| 8:36 "First search loading - make the animation better - entertaining like the bowl mixer - add some pizzazzz" | Search loading uses the live script writer's bowl mixer (same classes as live.css): breakout videos drop into the bowl as they are found, it stirs while the score is worked out, sparkles at the end. |
| 8:36 "one section with the visual and time line" | Section 1 card: the bowl, a progress bar, the 3 live search steps as a timeline (Finding your Viral Breakouts, Calculating Breakout Score, Building strategy), a timer, and the live counters Videos checked and Breakouts found. |
| 8:36 "the other visual is 'while you wait, try to make a script' (better wording)" | Section 2, its own card: "Got a minute? Write a lip liner script" / "Your results keep loading while you write. We'll let you know the moment they're ready." / button Write my script. |
| 8:41 "add an 'or' inbetween text entry and brief buddy" | Script start page now matches the live page: Start with your idea card, OR divider, Start with a brand brief card (PDF tag), then How it works. |
| 8:41 "Make your own script (loading) - same notes as the search loading - more entertaining" | Script loading is the live bowl mixer as is: 3 ingredients (Breaking out, Your hook, Your style) and the 5 live steps, spread over the clock. The 3 Dec line sits in its own card: About 1 minute / Check out our breakouts and we'll let you know when it's done / Check out breakouts. |
| 8:41 "make sure we dont change the script output (looks different in your mock)" | Finished script now uses the live script page markup and styles (read from ugcbreakouts.com/script/49syji7ynkl9 on 4 Dec): < Your script, Idea card with Practice full screen and Rewrite the whole script, Save script / Share / Copy, Hook, Body with 3 numbered beats, CTA, Practice full screen, the AI note, Not quite right? Rewrite. The old stand-in note and 3 grey cards are gone. |
| 8:41 "be able to cross out 'connect your tiktok' (others should be good/easy to accomplish)" | Connect your TikTok has an × button. Crossed out, it stays in the list struck through, counts as done, and has Undo. No × on the other tasks. |
| 8:41 "be able to cross out checklist when done" | When all 6 are done, an × next to "6 of 6 done" closes the checklist. |
| 11:38 "for the starting questionnaire - let's have a pretty/good looking summary screen - where it shows their answers and makes it feel like we really understand them" | New screen after step 7 (finish or skip): "Nice to meet you, Maya", her TikTok (if connected), one sentence that plays her answers back, then every answer as tags. Then the search loading screen. |

## Chip check, 4 Dec (live searches, Pro account; bar from file 85: recent, well above usual, topic is the point)

| Search | Verdict | Top 5 (x usual, age) |
|---|---|---|
| home workout | In | 228x 4 mo, 529x 6 mo, 62x 14 d, 144x 35 d, 60x 2 mo. All home workout clips. Captions are short. |
| travel tips | In | 82x 6 d, 607x 46 d, 864x 9 mo, 267x 3 mo, 814x 8 mo. Travel hacks; #2 is a travel app promo. |
| #ugccreator | In | 47x 46 d, 250x 3 mo, 56x 3 yr, 54x 19 mo, 51x 5 mo. 4 of 5 are UGC how-to; #3 (Perfect Day) is 3 years old and off topic. |
| nurse | In | 1951x 48 d, 41x 36 d, 433x 5 mo, 411x 3 mo, 114x 4 mo. All recent; #3 ("#war") is vague. |
| fitness | Out | 3 of 5 are 11 to 23 months old, vague gym clips. Home workout covers it. |
| hotel review | Out | 2 yr, 12 mo, 16 mo, 7 mo (only 9x), 9 d. |
| sahm | Out | #1 19 mo, #4 9 mo; #2, #3, #5 are good (58 d to 5 mo). Mixed. |
| teacher | Out | 14 mo, 4 yr, 11 mo in the top 5, vague captions. |
| pilates workout | Not run | Pilates is already a chip with the best top 5 (3 Dec). |

8 searches used. Results reflect 4 Dec; a later search may differ.

## Added by us, not worded by Ivan (needs Veejay's OK)
- Chip group names "Topics" and "Jobs", and which chips went in (from the check above).
- Search loading: "Searching lip liner", "Usually 2 to 3 minutes. You can leave this page, the search keeps going.", the counters' sample numbers, breakout chips showing "Nx usual" + caption. The step names and counter labels are live.
- "Got a minute? Write a lip liner script", "Your results keep loading while you write. We'll let you know the moment they're ready.", button "Write my script". If a script is already running: "Your script is on its way" / "Check out our breakouts and we'll let you know when both are done."
- Script loading card title "About 1 minute" (the line under it is Ivan's 3 Dec wording).
- Brand brief card: the live copy joins "Paste or upload a brief" and "Brief Buddy writes from it" with a long dash; shown with a comma here.
- Finished script: the spoken lines are the live lip oil example with the product swapped in ("This lip liner feels like butter."). Sample only; for non-beauty chips they read oddly.
- Checklist: × buttons, "Crossed out. You can still connect from your account.", Undo, "All done. Close this list with the × above.", toast "Checklist closed".
- Summary screen: all copy ("Nice to meet you, Maya", "Here's what you told us. Every search and script starts from this.", the sentence, the row labels, "Skipped", "That's me, show my breakouts", "Change my answers"); red tags for things she won't do; sample answers used by the review jumps.
- Prototype only: `?still=1` stops animations for screenshots.

## Proposals, not built
- Show the new Topics and Jobs chips on the top strip and Home too (Ivan's "2 - top strip 3 - home"), once he confirms that reading.
- Try "stay at home mom" or "#momtok" for SAHM, and other jobs (e.g. hairstylist, real estate agent), each with the same top-5 check.
- Let the summary screen's sentence be edited in place.
- A partial top 5 inside the search bowl while it loads (needs Lester: partial results, Ivan 3 Dec call).

## Open questions
1. "1 - by category 2 - top strip 3 - home": is this where the chips should show (built: page 1 by category), or an order for something else?
2. Summary screen: keep "Change my answers" going back to step 2, or let her tap a row to edit it?
3. Crossed-out Connect: should the avatar's red dot also go away (it does now)?
4. Hotel review, SAHM and Teacher failed the check: drop them, or try other wordings first?

## Diff audit against f46ce6e (every hunk mapped to a note)

| File, hunk (new lines) | What | Note |
|---|---|---|
| app.html 198 to 297 (CSS) | Mixer card, while-you-wait card | 8:36, 8:41 loading |
| | sw4 start page rules (copied from live CSS) | 8:41 "or" |
| | Newer live script output rules | 8:41 script output |
| | Checklist × / crossed / Undo | 8:41 checklist |
| | Summary screen | 11:38 |
| | `.still` (screenshots only) | Re-render, no visual change in use |
| app.html 305 | `?still=1` switch | Re-render only |
| app.html 314 | `ckHidden` in state | 8:41 close checklist |
| app.html 350 | `setFor` uses a chip's own set first | 5:28 / 8:29 chips |
| app.html 459 to 483 | `summary()` and helpers | 11:38 |
| app.html 524 to 544 | Checklist: × on Connect, crossed row, Undo, close × when all done | 8:41 checklist |
| app.html 581 to 625 | Bowl, steps, search mixer, counters, script mixer | 8:36, 8:41 loading |
| app.html 628 to 631 | `wait()`: section 1 mixer, section 2 while-you-wait card | 8:36 |
| app.html 710 to 752 | `script()`: mixer loading, live start page with OR, live output (`scriptOut`) | 8:41 |
| app.html 791, 794 | `render()` knows the summary screen | 11:38 |
| app.html 810 | `finishOnboarding` goes to the summary (from the checklist, Connect still goes Home) | 11:38 |
| app.html 818, 825 to 828 | Timer tick updates the mixers and counters | 8:36, 8:41 loading |
| app.html 879 to 883 | Buttons: sumgo, sumedit, crossconnect, uncross, hideck | 11:38, 8:41 checklist |
| app.html 893 to 913 | Review jumps: sum, sample answers, wait at 24 s, script writing at 13 s, home-crossed | Review shell for the above |
| data.js 3 | Header comment | 5:28 / 8:29 chips |
| data.js 12 | Topics and Jobs chip rows | 5:28 / 8:29 chips |
| data.js 16 to 41 | Real top 5 for Home workout, Travel tips, #ugccreator, Nurse | 5:28 / 8:29 chips |
| index.html 37, 41, 54 | Title, jumps "Your answers", "Checklist, Connect crossed out", "Checklist done, close it" | 11:38, 8:41 |
| index.html 63 to 74, 88 | Side notes for page 1, steps 2 to 7, summary, loading, Home, Script; lede | All notes |

No hunk outside these notes. Removed: the 3 grey sample script cards and the "Script page, same as live" stand-in (replaced by the live output, 8:41); the old Script start card markup (replaced by the live sw4 page, 8:41).

---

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

### 4 Dec v3, chip list with Brands and Hashtags rows
- Ivan 4 Dec: brands row ("rhode skin, owala, 2-3 more"), N/A-style options, and a hand-picked pre-fetched 5 per chip for Lester.
- Brands tested live: Rhode skin, Owala and Medicube in; Crocs, Nike, Stanley, Sol de Janeiro, e.l.f., Glow Recipe, Dyson out (mostly old or off-topic top results).
- Jobs: Dental hygienist added. Hashtags row back: #ugccreator, #GymTok, #FoodTok (real top 5s replace the old made-up #GymTok/#FoodTok sets).
- Each new chip's 5 are hand-picked from the live search's top 9: recent, on topic, strong multiplier. Captions, multipliers, followers/usual views, ages and lengths are real; images are sample.
- Product chips (Mascara, Moisturizer, Sunscreen, Pilates, Rhode beauty): real top 5s read from the existing Library searches on 4 Dec (no searches spent; captions cut short where long). Every chip now opens a real hand-picked 5. Rhode beauty avoids the two videos already used under Rhode skin.

### 4 Dec v6, Ivan 9:40 to 9:43 PM
- New video card (Ivan's screenshot) on every video card: search results, Breakouts and Library > Analyzed. Video with play, length and save; then the Breakout Score with its info button and label, "X views from Y followers", likes / comments / shares / saves, handle and age, caption, Analyze video.
- Breakout Score info button now opens this copy (Ivan's words): "Breakout Score shows how much this video beat the creator's usual views. Higher means the format is doing the heavy lifting, so it's a strong idea to try."
- Saves show a dash, as in Ivan's screenshot (no saves count in our data).

## For Lester (Ivan, 4 Dec 9:40 PM)
1. After a search or a script finishes, the loading circle on the bottom menu goes on Library, not on Breakouts or Script. (Ivan: no new demo needed, so the prototype still shows the old spot.)
2. Live desktop site, Script results: move the 3 buttons (Save, Share, Copy) from the top of the page to the bottom.
3. Live desktop site, Script results: remove the first "Rewrite the whole script" button, the one above the fold.
4. Use the new video card for every video card (search results, Breakouts, Analyzed), with the new Breakout Score info copy above.

## 4 Dec v7 (Ivan, 10:17 PM)
- Loading circle in the bottom menu is on Library only (was on Breakouts and Script). Inside Library, the Searches and Scripts tabs show a circle while each one runs.

## 4 Dec v8 (Ivan, 10:26 PM)
- Card: saved shows a number and sits with the other numbers (the dash on the far right was a typo in Ivan's mock); likes, comments, shares, saved evenly spaced.
- Info button on the right of "Breakout Score", smaller (18px, was 24px). Ivan confirmed 10:36 PM: "smaller footprint" meant the info button.
- Saved count is a sample (about 6% of likes): our search data has no saves. Ivan "ok" 10:36 PM.
