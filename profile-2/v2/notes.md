# Profile page, round 2 (15 Dec 2026)

Page: `index.html` (self-contained, font and reference images embedded). Open one direction alone with `index.html#d1`, `#d2` or `#d3`. Screenshots in `shots/`. All numbers are sample data for @sample.creator. The v1 files one folder up are unchanged.

## Why round 1 failed (our read)

Every section was the same white card on cream, with coral and a plain bar chart. It was tidy, but nothing on it was worth a screenshot. Round 2 starts from research on stats pages people actually post (Spotify Wrapped, Letterboxd, Whoop, Strava, Apple Fitness, creator media kits). The findings table and the sources are in the page.

## Pick: D2, Shareable card

- Ivan asked for a profile that "looks sick". D2 is the one a creator would screenshot without being asked: the page is a poster of their best result and it ends on a card sized for Stories.
- It is built mostly from what the app already has. The live share card already says "My biggest TikTok did", and the Rewind already works out best day, length, hook and hashtag.
- It is bold without being bubbly: hard edges, flat color fields, one wide grotesk, no gradients. If Ivan finds the coral band too loud for a page opened weekly, D1 is the calm fallback with the same data and rules.

## The three directions

- **D1, Dark, premium stats:** one huge light-weight "41x" on near-black, every stat judged against your usual, and a log-scale chart of the last 30 videos (Whoop, Strava, Oura).
- **D2, Shareable card:** full-bleed coral, ink and paper bands, one statement each, a 62-square grid for the breakout rate, ending on a 9:16 share card (Wrapped 2025, Letterboxd).
- **D3, Your videos first:** your #1 cover big, #2 to #4 in three columns and #5 to #8 in four, with the multiple under each cover (Letterboxd "Best of", creator media kits).

## Shared choices

- Typeface: Archivo (variable width 62% to 125%, SIL Open Font License) replaces Plus Jakarta Sans 800. One family, varied by width and weight, the way Spotify Mix works.
- Coral (#FF4F5E family, same as the live app) marks breakouts only. Text colors pass WCAG AA; ratios are listed per direction in the page.
- Corners 0 to 6px, no pills, no shadows on cards (the share card preview is the one floating object), sentence-case labels.
- Video covers are drawn in CSS, not photos. Round 1's stock beauty photos read generic, and the real page will show the creator's own covers. No image credits needed.

## Questions for Lester (data)

1. **Rewind fields on the profile page.** The profile payload has `usualLabel`, `biggestLabel`, `rateLabel`, `biggest`, `share`, `numbers`, `chart` and `videos`. All three directions use the Rewind story fields: `day` (best day and its multiple), `length`, `hashtags`, `engagement` and `top` (ranked breakouts with multiples). Can the profile page get them?
2. **Per-video multiple and a breakout flag** on each item in `videos`. Every direction needs them. What makes a video a breakout: Breakout Score 60 or more, or a multiple of usual? The mockups use "3x your usual or more" as a placeholder.
3. **Thumbnails.** D3 needs a cover image for each of the top 8 breakouts, D1 and D2 for the top 3 to 5. Do we store TikTok cover URLs for every video read, or only for analyzed ones? Do they expire?
4. **Last 30 videos with views** (D1 chart), newest last. Should pinned posts and slideshows be left out, as they are for "usual"?
5. **Order of all videos read** (D2's 62-square grid, oldest first). Do we keep posting dates for all 62, or only a count?
6. **Followers total** (18.4K) is on the Rewind reading screen (`followersLabel`). Is it on the profile payload too?
7. **Share card image.** D2's card would be saved as an image. Does the live share card already render to PNG, or is it only shown inside the story?

## Questions for Ivan

1. D2, or D1 if the coral band is too loud for a page creators open every week?
2. OK to swap the app font to Archivo on this page first, then the rest of the app later?
3. For a creator with no breakout yet, the hero would read "closest so far" with their best multiple, like the Rewind does today. OK?

## Not done

Nothing committed, pushed, published or sent. Empty states (no TikTok connected, still reading, no breakouts) and desktop layouts of the app screens are not designed yet.
