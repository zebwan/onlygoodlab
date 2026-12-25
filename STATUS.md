# Only Good Lab — build status

**Updated 30 Sep 2026.** Structurally complete and verified, now carrying the client's real
portfolio: 10 websites, 19 visuals, 15 video edits.

```bash
cd "/Users/mysense/Desktop/Only Good Lab" && python3 build.py && rsync -a --delete --exclude '.git' ./ "/private/tmp/claude-501/-Users-mysense-Desktop/8a0a0af3-8ed3-4884-af62-c8d227e6570c/scratchpad/ogl-site/"
```

Preview: launch config `ogl` on **:9820**, serving the rsync'd scratchpad copy — not the
Desktop folder, which 404s under the app sandbox (`preview-server-desktop-tcc` memory).

---

## What this is

A faithful rebuild of the Arpeggio Framer template (`arpeggio.framer.website`) as a static
site, rebranded to Only Good Lab. `python3 build.py` regenerates **20 pages** from
`content.py`. No Node, no dependencies.

`python3 compress_media.py` turns the export masters listed in `media_manifest.py` into web
deliverables. It skips anything already built, so it is safe to re-run when new work lands.

## Verified working

Checked in a real browser, at 1440 / 1024 / 768 / 390:

- **No horizontal overflow at any width**, no console errors, no broken images on any page.
- **The showcase** — two overlapping siblings: a permanently-pinned headline and a transparent
  image track scrolling over it, with three independent linear bindings (headline scale
  0.70→3.00 on *whole-page* progress, media 1→0.6, six cells ±350→0).
- **Both circle wipes** — dark→paper into the services stretch and back again, as radial masks
  that start 1.8 viewports early so the ground has changed before the copy arrives, and that
  keep growing relative to section height so a tall mobile section still fills.
- **The wordmark layer** — morphs from gutter-width at the hero's foot into a 19px mark in the
  bar, blur bar riding in behind it. The nav bar itself never changes, as in the original.
- **Menu overlay** — measured open sequence (scrim 0.7s, blur(10px)→0 at t=0.25, links on a
  60ms stagger from t=0.30, legal at t=0.55), live GMT+8 clock, scroll lock.
- **Work index** — 4 full-width "Latest" rows + a 2-up grid of the remaining 3, with a working
  live search and category filter (verified across every category).
- Page loader (10 columns), per-character reveals, marquees, counters, accordion with row 1
  open, custom cursor, Lenis (desktop ≥1200px only), video autoplay.

## Brand — see `BRAND.md`

The finding that matters: **OGL has no flat brand blue.** Every blue in both PDFs is a slice of
one ramp, `linear-gradient(90deg, #008AFF, #070319)`, verified on the bottom bar of 16 of the
28 profile slides and again on the rate card's pills and featured card. `#008AFF` (ramp 0%) is
the only OGL blue that clears AA for small text on `#04060C`.

## Deliberate deviations from the template

| Template | This build | Why |
|---|---|---|
| Menu "Membership" → `#pricing` anchor on the home page | A standalone `pricing.html` | OGL's rate card is five service groups with a unit table. It does not fit in a homepage band. The home page keeps a pricing *band* as well, linking through. |
| Light-dominant (white grounds throughout) | Dark-dominant, with one paper stretch | OGL's own profile and rate card are both near-black. Matching the client's lightness, per the `match-client-site-lightness` rule. The paper stretch preserves the template's light/dark contrast event. |
| `#FF4400` orange accent | OGL blue | The single colour substitution of substance. |
| Serif accent (Playfair Display) | Script accent (Parisienne) | OGL's cover uses a script in exactly that slot. |
| 8-logo client ticker in the shared CTA | Omitted | OGL supplied no client logos. Inventing a logo wall implies clients they may not have. |

## Work — three streams

`/work.html` carries three tabbed streams. The template's placeholder projects are gone.

**Websites (10)** — taken from the client's own portfolio at mhdshazwn.com, captions verbatim.
Each is a full-bleed hero row that links straight to the live site, grouped Live (4) / Concepts (6).
The four live sites also get a short case-study page.

**Visuals (19)** — campaign and social design for BÖN Estates, Ciner8, DP Fix, EasyEat,
Health & Beyond, Jal Yoga, Klinik Len Seng and Setia EcoHill Mall. Those sectors line up with
the cross-industry chart on page 9 of the company profile.

**Video (15)** — product reels, brand films and event coverage for the same brands plus
Perioq, Pferd, Moobo, Redawn and AUM.

Captions describe what each piece *is*, read off the artwork. No performance claims are made
anywhere, because none were supplied.

## Art direction — where the imagery comes from

The template's stock photography is gone from the home page. Three decisions:

**Home showcase** now features the four concept builds the client picked: Shazwan Folio,
Seri Ampuan, Tepung, TatzMy. Full set still on `/work.html`.

**The scrolling collage** behind "Clarity, structure, and care." is now the client's own
campaign work (Ciner8, BÖN, EasyEat, Jal Yoga, DP Fix) instead of template stock. Edit
`SHOWCASE_VISUALS` in `content.py` to change which six.

**The showcase has a video background again** — Mixkit clip 30, "blurred abstract cars lights
at night with bokeh effect": dark, cyan/blue, soft enough not to fight the pinned headline.
Compressed to **560 KB** (14s, 1280w, silent) with a 12 KB poster, and OGL's own field graded
over the top so the section still reads as the brand rather than as stock.

> **Licence trap, worth knowing before swapping it.** Mixkit labels everything "Free Stock
> Video", but there are two licences and only the item page tells you which. Most of the
> good dark/technical clips — 31771, 31510, 12748, 23282, 47051, 47282 — are **Mixkit
> Restricted**, whose free download is *720p, personal use only*. Not usable on a client
> site. Check `data-license` on the clip's own page: it reads `videoFree` or
> `videoRestricted`. Clip 30 is `videoFree`.

**The hero ground is built in CSS from OGL's own material** — the rate card's
near-black field and 40px blue grid, the company profile's cover gradient, soft corner blooms,
and the monogram ghosted large. No photograph, no video, so the home page now loads **354 KB
across 9 requests** and the hero can never be the LCP bottleneck.

That was not the first choice. Three other routes were tried and rejected on the evidence:

| Tried | Why not |
|---|---|
| Client event photography | Ribbon-cuttings and group shots — documentation, not a hero |
| Frames from the client's own reels | Every frame carries burned-in subtitles ("craftsmen", "vision and style"); they are finished social edits, not raw footage. Warm-toned against a cool navy brand |
| Stock (Unsplash, Pexels, Pixabay) | All three block automated access — 503, 403, 403. Openverse and Wikimedia are reachable but carry no usable art direction. Mixkit and Coverr do work — that is where the bokeh loop came from |

If real hero photography turns up later, drop it in and the CSS field can go — but the current
version is genuinely on-brand and costs nothing.

## Media pipeline

Source masters were 4K exports at 25–47 Mbps. After `compress_media.py`:

| | before | after |
|---|---|---|
| 15 videos + 19 visuals | **2,097 MB** | **128 MB** (93.9% smaller) |

Each video becomes three files: the full reel (1080 wide, CRF 30, ~8 MB), a silent 6-second
preview for the grid (~300 KB), and a WebP poster (~35 KB). A side-by-side of the Perioq reel
at 4K versus the 8 MB encode is indistinguishable at 1080.

**Why this does not cost the performance score.** `/work.html` loads **913 KB and zero video
bytes** at rest. Grid previews have their `src` withheld until the card scrolls into view and
pause when it leaves, so at most a couple decode at once. The full reel is not touched until a
card is opened. Largest single file is 21.9 MB, well under GitHub's 100 MB hard limit; total
shipping payload is **137 MB**, inside GitHub Pages' 1 GB.

One caveat for GitHub: every re-encode writes a new blob and git history keeps the old one.
If the reels get replaced often, consider hosting them outside the repo.

## Mobile

Fixed after a full-page sweep at 390px that flags any screen which is >80% one flat colour:

- **`.stmt` was 260vh on mobile** — a stale rule from the first implementation, when the
  showcase was a scroll track rather than a pinned panel. It made the pinned headline 2.6
  screens tall, so you scrolled past **two entirely empty screens**. Now 100svh.
- The reverse wipe was 84vh; right on desktop where you watch the dome grow, most of a blank
  screen on a phone. Now 40vh.
- Work rows cropped 16:8, leaving a 195px strip at 390w — too squat for a website screenshot
  to read. Now 4:3 on mobile.
- Section padding, section headers and the image-track gaps all tightened roughly a third.

Home page dropped from 20,293px to 18,053px and no longer has a single near-empty screen.

**The showcase does not overlap on phones.** Its whole mechanic is images scrolling *over* a
centred headline, which needs width — at 390px there is no room either side, so the images sat
half off-screen and covered the copy. Below **860px** the panel stops being sticky, the slide
binding opts out (`data-bind-min="861"`), and the six visuals become a plain full-bleed 2-up
grid underneath the statement. Above 860px nothing changed: still pinned, still sliding.

## Launch blockers — content, not code

1. **Testimonials** — six invented quotes and attributions, still the template's. OGL supplied
   none. These must not go live as-is.
2. ~~Journal~~ — three finished articles, the template stubs are gone.
3. **Contact form** — renders and validates but is **not wired to any handler**. Needs
   FormSubmit, HubSpot or SenseBeat.
4. **Remaining template imagery** — the hero, showcase collage, benefit and journal images are
   still the template author's licensed assets. The work streams no longer use any of them;
   161 unreferenced files (33 MB) are quarantined in `_unused/` and git-ignored.

## Possible next steps

- Replace the placeholder content above.
- The template's per-breakpoint components (tablet/phone testimonial cards are separate
  components, not restyled desktop ones) are approximated with CSS rather than duplicated.
- The hero's plus-grid is a static CSS tile; the original animates 12 plus-bars in on load
  (±367px, spring, 1.3s delay) and disables that below 810px.

## Files

| File | What it is |
|---|---|
| `build.py` | the generator — run after any content or markup change |
| `content.py` | every string, marked VERIFIED / TEMPLATE / PLACEHOLDER |
| `BRAND.md` | the measured brand: ramp evidence, contrast rule, type, logo provenance |
| `compress_media.py` | export masters -> web video/posters/visuals (idempotent) |
| `media_manifest.py` | source file -> slug/brand mapping, edit this to add work |
| `map_assets.py` | renames the template's hash-named assets (idempotent) |
| `assets/css/tokens.css` | palette, type scale, layout, easings |
| `assets/css/shell.css` | nav, wordmark layer, menu, loader, cursor, footer |
| `assets/css/pages.css` | all section styles |
| `assets/js/motion.js` | the motion engine |
