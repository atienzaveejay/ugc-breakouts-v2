# UGC Breakouts paywall v2: notes for Lester

Mock: `paywall.html`, one file that works offline. (In the working folder it is `index.html` plus `assets/`, joined by `build-single-file.py`.) It is a small copy of the app as a free user who has used every free search, analysis and script. Tap anything locked and the matching paywall opens.

The mock now holds three designs of the same paywall to choose from. Switch with **A / B / C** in the panel on the left (on phones: the A B C buttons on top). "Where it opens" jumps to each of the six places. Plans, prices and checkout links are the same as live in all three.

Links: add `?opt=b` or `?opt=c` to open a design (no `opt` = A), and `#script-limit` and so on to open a place. Example: `paywall.html?opt=c#script-limit`.

## The three designs

| | A. Locked video | B. Free vs paid | C. Creator quote |
|---|---|---|---|
| Top | Dark. Headline about the video. The video with two locked rows (or three videos). | Light. Headline with the number she gets. No picture. | Dark. The headline is a creator's quote, with the credit under it. |
| Plans | Two rows, plus "Compare plans" | One grid: Free, Creator, Pro. Tap a paid column to pick it. | Two rows, plus "Compare plans" |
| Order on phones | Top, plans, quotes, questions | Top, grid, quotes, questions | Top, quotes, plans, questions |
| Desktop, left column | Top, quotes, questions | Top, quotes, questions | Quote, quotes, questions |
| Desktop, right column | Plans and button | Grid and button | Plans and button |
| The bet | She wants the answer for this video. | She decides faster when her used-up plan sits beside what paid gives. | She trusts another creator more than our headline. |
| The cost | Quotes sit below the first phone screen. | No video. It sells the plan more than the result. | Nothing on top shows the product. |
| Words shown (average of the six places) | 168 | 187 | 157 |

Same in all three: the pill, the X, yearly or monthly, the two plans and prices, the button and the line under it, the moving quotes, the five questions.

Where each idea comes from:
- Locked preview (A): [SaaSFrame, 138 upgrade screens](https://www.saasframe.io/blog/upgrade-prompt-design-examples) says a locked feature should look like a preview of the product.
- Her own usage beside the offer (B): the same SaaSFrame page says to show the user's current plan and usage beside the offer.
- A review on top (C): [RevenueCat's paywall redesigns](https://www.revenuecat.com/blog/growth/paywall-redesigns-case-studies) show one that led with a testimonial. [Adapty](https://adapty.io/blog/paywall-optimization-tests/) looked at 100 top iOS app paywalls and only 27% add social proof.
- One version per place (all three): [ELLE.fr](https://theaudiencers.com/contextual-paywalls-on-elle-fr-increase-conversion-rates-by-20/) built seven paywalls matched to the section and tested them against one generic paywall.

## What changed on 29 Dec

- Two more designs added (B and C). A is the earlier design.
- Removed in all three: the credit line under the video ("@handle on TikTok. Not affiliated with us.").
- The question "Why not ChatGPT?" is now "Why not just use an AI chat?". Same answer. Live still names ChatGPT in three places: the homepage questions, the script writer info, and today's paywall popup ("How is this different from ChatGPT?").
- One quote credit now reads "UGC creator" to match the approved reviews on the homepage.
- The search term stays on one line in a headline ("lip oil" never splits).
- Earlier the same day: about half the words (351 down to 176), plans moved up on phones, "Not now" became an X, each plan became one row with "Compare plans", questions start closed.

## The six versions

All text sits in `VIEWS` (A and B) and `LEADS` (C). `{term}` = what she last searched or picked (mock: "lip oil"). The `#` links only exist in the mock.

| Opens from | Key | Mock link | Pill |
|---|---|---|---|
| 4th search | `searches` | `#search-limit` | 3 of 3 free searches used |
| 4th analysis | `analyses` | `#analysis-limit` | 3 of 3 free analyses used |
| Get more scripts | `scripts` | `#script-limit` | 3 of 3 free scripts used |
| After the free breakouts | `breakouts` | `#more-breakouts` | Free breakouts end here |
| A locked saved video | `library` | `#library-lock` | Your saved search |
| Upgrade button | `upgrade` | `#plans-button` | none |

`breakouts` replaces today's `videos`. `library` and `upgrade` are new. Old `?reason=` links still open the right version.

### A. Headline and picture

| Key | Headline | Picture |
|---|---|---|
| `searches` | 3.4K followers, 654K views. See why it worked. | 1 video. Rows: Why it worked, Your script |
| `analyses` | What made this one hit 654K views? | 1 video. Rows: Why it worked, What to film |
| `scripts` | Your {term} script is next. | 1 video. Rows: What to say, Shot checklist |
| `breakouts` | See every {term} breakout. | 3 videos, 2 locked |
| `library` | Open all your {term} results. | 3 videos, 2 locked |
| `upgrade` | Know what to film before you hit record. | 1 video. Rows: Why it worked, Your script |

- The numbers and photo come from a real breakout. Template: `{followers} followers, {views} views. See why it worked.`
- Which breakout: the one she tapped. If she hit a search or script limit, use the breakout from her last search with the most views per follower.
- Only use this headline when views are at least 10x followers. Otherwise use "Why did this one take off?" with the same card.
- The locked rows are grey bars. Don't send the locked text to the browser.
- Tapping a locked row or video scrolls to the plans.

### B. Headline and grid

| Key | Headline | Row on top (tinted) |
|---|---|---|
| `searches` | Get {searches} searches a month. | Searches |
| `analyses` | Analyze every breakout. | Analyses |
| `scripts` | Get {scripts} scripts a month. | Scripts |
| `breakouts` | See every {term} breakout. | Analyses |
| `library` | Open all your {term} results. | Analyses |
| `upgrade` | Know what to film before you hit record. | none (Searches, Scripts, Analyses) |

- The number in the headline follows the picked plan: 300 searches on Pro, 100 on Creator.
- Free column: her real usage, `{used} of {limit} used`.
- Paid columns: searches and scripts a month from the plan's limits. Analyses says "Every breakout".
- A paid column is one radio button. It picks the same plan as the rows in A and C.
- The price under each plan name follows yearly or monthly.
- Under the grid: "Both paid plans include Top Breakouts and Your Library."
- The grid uses CSS subgrid so the three columns share row heights. Fixed row heights are the fallback.

### C. The quote on top

| Key | Headline | Credit |
|---|---|---|
| `searches` | "It feels better than a regular search directly on TikTok…" | UGC creator, 5.3K followers |
| `analyses` | "I especially love the feature that explains why a certain video worked." | UGC creator |
| `scripts` | "I love that it provides a script, I feel like that is the hardest part sometimes!" | UGC creator, 6.1K followers |
| `breakouts` | "…you can search any topic and see what's actually working for other creators!" | UGC creator, 5.3K followers |
| `library` | "I love the breakdowns it gives. It's different than just regular analytics." | UGC creator |
| `upgrade` | "Honestly this site is a life saver!!" | UGC creator, 10.2K followers |

- All six are pieces of the approved reviews on the homepage, word for word. "…" marks a cut.
- The creator quoted on top is left out of the moving row below, so nobody is quoted twice.
- The opening quote mark hangs to the left of the text.

## Plans and button

- Read from the same `plans` prop as today. Pro is picked first and shows "Most popular" (`popular: true`).
- Yearly shows the monthly price struck through, then the yearly price divided by 12. (B shows only the price per month.)
- Row text in A and C: "{searches} searches, {scripts} scripts a month". The compare table has searches, scripts and the three Creator features ("Your Library" is the short form).
- Under the button: the amount billed, then "Full refund if it's not for you."
- Button goes to `/checkout?plan={slug}`. In the mock it only shows the slug.
- X, Esc and a click outside all close it. Keep today's close and checkout-start tracking.
- Reopening starts fresh: compare table and questions closed. The picked plan stays.

## Reviews

- Moves by itself at 24px a second and loops. Swipe or drag any time. Holds on touch or hover and picks up from the same spot 3 seconds after a swipe.
- Pause and next buttons sit beside the title (in C: beside the credit).
- Reduced motion on: no movement, no pause button, cards snap when swiped.
- Six quotes, credited by role and follower count. No names, photos or stars.

## Sizes

- Under 900px wide: full screen. Button and price stay pinned at the bottom.
- 900px and up: 980px modal, up to 700px tall, two columns.
- Checked on 320, 360, 390 and 430 wide phones, a 390x664 screen (Safari with its bars showing) and a 1280x800 desktop, in all three designs and all six places.
- Type sizes: 13, 15, 17, 20, 32 and 36px. The quote headline in C is 28px on phones. Any headline drops to 28px under 350px wide. Colors and sizes are CSS variables at the top of the file.

## Open questions

- Analyses on the paid plans: the `plans` prop says "Every breakout open to analyze", but `app.pricing.pro_analyses` is 100. Is there a monthly cap? B's grid says "Every breakout".
- Refund wording: the live popup says email support@ugcbreakouts.com within 30 days. The homepage says email dev@igniteamz.com for the latest payment. The mock uses the homepage wording. Which is right?
- Breakout Score: the live popup says 99 means 99x more views. The homepage says it is a score from 0 to 100. The mock uses the homepage wording.
- Locked videos: do they hide the view count today? Is it OK to show followers and views on the paywall (A)?
- "Cancel anytime" was in the 14 Dec mock. It is left out until the cancel steps are confirmed.
