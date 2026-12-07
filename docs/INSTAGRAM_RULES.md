# Instagram rules that shape the posts (checked 7 Dec 2026)

Re-check these every few months; platform rules change.

## Image size
- Feed portrait 4:5 (1080 x 1350) is the long-standing default; Instagram added native 3:4 (1080 x 1440) uploads in
  2025, and the profile grid now shows every post as a 3:4 tile. We use **1080 x 1440**: no crop on the grid.
- Keep every slide in a carousel the same shape.
- Sources: linearity.io/blog/instagram-size-guide, nealschaffer.com/instagram-post-size,
  krumzi.com/blog/instagram-carousel-size-guide (all read 7 Dec 2026).

## Hashtags
- **Hard limit of 5 hashtags** per post or Reel since December 2025; tags in the comments count toward it.
- Sources: later.com/blog/instagram-hashtags, socialmediatoday.com (Instagram implements new limits on hashtag use),
  businesstoday.in (19 Dec 2025).

## Captions and alt text (checked 7 Dec 2026)
- Caption limit 2,200 characters; about the first 125 show in the feed before "more" (an observed cut, not an official
  figure). Sources: sendible.com/insights/instagram-character-limit, hootsuite.com caption preview tool (read 7 Dec 2026).
- Alt text: Meta's Content Publishing API documents `alt_text` "up to 1000 character", for single images and images in
  a carousel (not Reels or Stories). The app's limit is unpublished; some guides quote 100. We keep to 100.
  Sources: adaptlypost.com/blog/instagram-api-alt-text-character-limit (quoting Meta's reference),
  lilachbullock.com (read 7 Dec 2026). In the app: Advanced settings -> Accessibility -> Write alt text, one box per
  carousel image (help.instagram.com/503708446705527).

## Publishing through the API (for later automation)
- Carousels: at most 10 items, JPEG, aspect 4:5 to 1.91:1, cropped to the first image; 100 API posts per 24 hours.
  Our 12-slide 3:4 posts therefore go up by hand in the app (in-app carousels allow up to 20 items and 3:4).
  Source: the research report of 7 Dec 2026 (Meta Content Publishing guide as quoted by third parties).
- Music on business accounts: Meta's Sound Collection (royalty-free, usable commercially); the main music library is
  for personal, non-commercial use.

## Ranking signals (official)
- Adam Mosseri (Jan 2025): watch time, likes and sends are the top three signals; sends matter more for non-followers.
  Originality is a stated 2026 priority. Hashtags help categorisation, not reach.

## AI label
- From **2 Dec 2026** realistic AI-generated images need Instagram's AI label; unlabeled realistic AI posts are not
  recommended, and accounts that keep skipping it can lose recommendations profile-wide. Stylised art and minor AI
  edits are exempt. Our photos are photorealistic, so **every post goes out with the AI label on**.
- The separate "AI-generated profile" label is for accounts whose featured *person* is AI-generated; it does not
  apply to food photos.
- Sources: techcrunch.com (2 Dec 2026), petapixel.com (3 Dec 2026), thenextweb.com, letsdatascience.com.

## Model licences (for the photos)
- Z-Image-Turbo (Tongyi-MAI), Qwen-Image-Edit-2511 (Qwen), Qwen-Image-Edit-2511-Lightning (lightx2v): Apache 2.0,
  commercial use allowed. FLUX.1-dev and FLUX.2-dev are non-commercial: do not use them.
- Fonts: Playfair Display, EB Garamond, Bodoni Moda, Jost, Cormorant Garamond, Pinyon Script, Lora, DM Serif Display,
  Manrope - all SIL Open Font Licence (licences in `fonts/`).
