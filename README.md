# Only Good Lab

Website for **Only Good Lab** (OGL) — a digital creative studio in Kota Damansara, Selangor.

A static site: 20 pages, no framework, no build dependencies. `build.py` generates every page
from `content.py`, so all copy lives in one file.

```bash
python3 build.py          # regenerate all pages
python3 compress_media.py # export masters -> web video, posters and visuals
```

Nothing to install — the only requirements are Python 3 and, for the media script, `ffmpeg`
and Pillow.

## Versions

| Link | What it is |
|---|---|
| `/` and `/v1/` | the current site; `/v1/` is a copy made by `_three/v1.py`, run by `build.py` |
| `/v2/` `/v3/` `/v4/` | three alternative designs, each built by `python3 _three/<version>/build.py`, with the main site's wording (`python3 _three/same_words.py` checks it) |
| `/v5/` | one page that sells the workspace, with real recordings of it. Built by `python3 build.py` inside `_three/v5`. Set `APP` at the top of that file to the workspace's address once it is online: the plan buttons then open sign-up instead of WhatsApp |

## Structure

| Path | What it is |
|---|---|
| `build.py` | the generator — run after any change to content or markup |
| `content.py` | every string on the site, each marked VERIFIED / TEMPLATE / PLACEHOLDER |
| `media_manifest.py` | source media → slug/brand mapping |
| `compress_media.py` | turns 4K export masters into web deliverables |
| `assets/css/tokens.css` | palette, type scale, layout, easings |
| `assets/css/shell.css` | nav, wordmark layer, menu, loader, cursor, footer |
| `assets/css/pages.css` | all section styles |
| `assets/js/motion.js` | the motion engine |
| `BRAND.md` | the measured brand — colour ramp evidence, type, logo provenance |
| `STATUS.md` | build status, art-direction decisions, what still needs doing |

## Pages

Home · About · Work · Pricing · Journal · Contact · 404 · 4 case studies · 6 journal posts ·
3 legal pages.

`/work.html` carries three tabbed streams — **Websites** (10, linking to the live sites),
**Visuals** (19) and **Video** (15).

## Before this goes live

This is a **review build**. Four things must be dealt with first:

1. **Testimonials on the home page are placeholder text from the original template.** The
   names and companies are fictional. Replace them with real client quotes or remove the
   section — do not launch with them as they are.
2. ~~Journal posts are placeholder articles.~~ Done: three finished articles.
3. **The contact form is not wired to anything.** It renders and validates in the browser but
   submits nowhere. Needs FormSubmit, HubSpot or SenseBeat.
4. **Some imagery is still the original template's licensed stock** — the journal cards,
   benefit tiles, FAQ and About photography. The hero, showcase and all work imagery are
   OGL's own or CSS.

Everything above is flagged inline in `content.py`.

## Media

Video sits behind a strict loading policy so it cannot hurt the performance score: grid
previews are 6-second silent clips whose `src` is withheld until the card scrolls into view,
and full reels carry `preload="none"` so nothing downloads until a card is opened.

The showcase background loop is Mixkit clip 30 (`videoFree` licence). **If you swap it, check
the licence first** — Mixkit badges everything "Free Stock Video" but most of the good clips
are *Mixkit Restricted*, which is 720p personal use only and not usable here. The clip's own
page shows `data-license="videoFree"` or `"videoRestricted"`.

## Credits

Structure and motion are rebuilt from the Arpeggio Framer template. Brand colour, type and
logo are OGL's own, measured from the company profile and rate card — see `BRAND.md`.
