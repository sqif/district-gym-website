# District Gym website

A one-page website for **District Gym** in Wadi Al Safa 2, Liwan, Dubai. It has a hero, about and facilities, three programs, a photo gallery, Google reviews, membership prices in AED, an enquiry form and a map. The look is dark with the gym's blue (`#03B6FC`) and the Sarpanch font.

> Designed and directed by Saifeldin Badran. Code written with AI assistance from Claude (Anthropic). See [Credits](#credits).

> **Concept / portfolio sample.** Built to show the gym what a website could look like. It is not the official site until the gym approves it. The gym's name, logo, photos and public Google reviews belong to the gym, so keep this repository private.

## What is on the page

- **Hero and stats bar:** open 24/7, 7 personal trainers, 4.7 Google rating, free parking.
- **About and facilities:** short intro plus six facility cards.
- **Programs:** Private Training (the only thing you book), Women's Only Zone, Strength and Conditioning (both walk-in). Each opens a detail view.
- **Gallery:** four photos with a tap-to-enlarge viewer (arrow keys and Esc work).
- **Reviews:** nine real Google reviews.
- **Membership:** individual, couple and family prices in tabs.
- **Contact:** an enquiry form that emails the owner through Web3Forms. If it fails, or no key is set yet, it opens WhatsApp with the message already written.
- **Location:** embedded Google Map, address, call and WhatsApp buttons.
- **SEO:** title, description, share image, canonical link, structured data for a gym, `robots.txt`, `sitemap.xml`.

## How it was built

1. **Brief.** Dark, premium, mobile-first, one HTML file, Tailwind CSS. Content came from the gym's Google listing: prices, phone number, address, hours, reviews and photo.
2. **Draft in one file.** The first version was a single `index.html` using the Tailwind CDN, so it could be previewed and changed quickly.
3. **Content fixes.** Features the gym does not have (sauna, group HIIT, class schedule) were removed. The rules were set to match how the gym works: walk in any time, and only one-on-one training needs booking.
4. **Branding.** The logo was added top left, the yellow accent was changed to the logo's blue, and the font was matched to the gym's lettering. Real Eurostile is a paid font, so the closest free match (Sarpanch Black, italic) is used.
5. **Features.** Clickable program views, WhatsApp links with a prefilled message, a call button, the map link, then the about section, gallery, form and map embed.
6. **Production build.** The CDN scripts were replaced with a compiled CSS file (`site/styles.css`) and fonts hosted in the project, so the page loads fast and works without third-party scripts.
7. **Testing.** Rendered at phone, tablet and desktop widths (360 to 1440 px wide) with no sideways scrolling. The form was tested with success, failure, spam and missing-key cases, plus the gallery viewer, menu and links.
8. **Pitch material.** A printable one-page mockup, a homepage screenshot and a QR card linking to a short walkthrough video were made from the finished page (kept outside this repo).

## Credits

**Designed and directed by Saifeldin Badran. Built with AI assistance from Claude (Anthropic).**

What I did:
- Chose the business and the goal: a portfolio sample for a real local gym, and a possible pitch to the owner.
- Supplied the content: prices, phone number, address, Google reviews, the gym's photo and logo, and what the gym does and does not offer.
- Made the design decisions: the blue theme from the logo, the Eurostile-style lettering, the three zones, the walk-in versus booking rules, and the page sections.
- Reviewed each version and asked for changes until it matched the gym.
- Got the gym owner's permission to use the name, logo, photos and reviews.

What Claude did: wrote the HTML, Tailwind CSS, JavaScript and build script, set up the form, SEO and deploy files, and helped test it.

## Folders

| Path | What it is |
| --- | --- |
| `site/` | The finished site. Upload this folder to Cloudflare Pages or Netlify. |
| `src/` | The page source (`index.src.html`) and the 404 page. Edit these. |
| `assets/images/` | Logo, gallery photos, favicons, share image. |
| `build.py` | Compiles Tailwind, copies fonts and images into `site/`, and writes a single-file preview to `dist/`. |

## Build

```bash
npm install
python3 build.py
```

Needs Node 18+ and Python 3. Open `dist/district-gym.html` to preview offline. Always edit `src/` and rebuild, because `build.py` overwrites `site/`.

## Before going live

1. Set the real domain: `cd site && ./set-domain.sh https://your-domain.ae` (it replaces `https://YOUR-DOMAIN.com` in `index.html`, `sitemap.xml` and `robots.txt`).
2. Put your Web3Forms key in place of `YOUR_WEB3FORMS_ACCESS_KEY` in `src/index.src.html`, then rebuild.
3. The page is set to `noindex, nofollow` while it is only a sample. Change it back to `index, follow` at launch.
4. Delete the footer line with `id="concept-note"` once the gym approves.
5. Replace the gallery with fresh photos from the owner.

Hosting: Cloudflare Pages (free, commercial use allowed). Point it at this repo with output directory `site` and no build command, or upload `site/` directly.
