# Only Good Lab — brand spec
Source: OGL Company Profile.pdf (28pp) + OGL Rate Card.pdf (8pp). Sampled, not invented.

## Colour — pixel-sampled from the PDFs at 120–200dpi
| Token | Hex | Sampled from |
|---|---|---|
| `--ink` | `#04060C` | rate card ground, every page |
| `--ink-2` | `#05132F` | profile cover, deep navy corner |
| `--navy` | `#012852` | profile p3 mid navy |
| `--navy-deep` | `#011A2F` | profile p28 contact navy |
| `--blue-glow` | `#024C90` | profile cover hotspot |
| `--paper` | `#F0F0F0` | rate-card side cards |
| `--paper-2` | `#E7E1E1` | profile off-white body panel |
| `--white` | `#FFFFFF` | headings |
| `--grey` | `#8A93A3` | secondary text (derived, not sampled) |

### There is no flat brand blue — there is one gradient

This is the single most important finding, and it took three passes to get right.
Every blue fill on the rate card is the **same vertical linear ramp**, applied over
different heights. Verified against the native `794×1123` bitmap embedded in page 2
(not a re-render), profiling columns that avoid all glyph antialiasing:

| Element | Height | Measured | Linear? |
|---|---|---|---|
| Starter price pill (x=90) | 50px | `#0360BD` → `#002958` | B slope −2.333/px, midpoint predicted 144 vs actual 143 |
| Advanced price pill (x=560) | 50px | pixel-identical to Starter | same |
| Featured centre card (x=310) | 488px | `#0466C7` → `#002855` | B slope −0.237/px, midpoint predicted 142 vs actual 143 |

Extrapolated past the antialiased edges, both resolve to the same endpoints:

```css
--blue-grad: linear-gradient(180deg, #0466C7 0%, #002856 100%);
```

Display type uses a **shallower** ramp — same start, stops short of the dark end.
Measured down the cap height of "MANAGEMENT": `#0360BD` → `#013F7F` over ~64px.
Reusing the fill gradient on type makes it go too dark at the baseline.

```css
--blue-grad-text: linear-gradient(180deg, #0463C1 0%, #013F7F 100%);
--blue:      #02478F;  /* the ramp's midpoint — flat equivalent      */
--blue-link: #0356AA;  /* upper-mid ramp — flat blue on paper        */
--blue-top:  #0466C7;  /* ramp start                                 */
--blue-deep: #002856;  /* ramp end                                   */
--blue-lift: #2E86E8;  /* DERIVED, not sampled — see below           */
```

Values discarded along the way, all of which were just points on this ramp:
`#0453AC` (guessed), `#035EB9` (ramp at ~y684), `#0250A0`, `#024E9C` (ramp at ~62%),
`#0362C1`. None of them is a distinct brand colour.

### The master ramp

The rate-card gradient is itself a *slice* of a longer one. The full-width bar along
the bottom of **16 of the 28 profile slides** is a single linear gradient; fitted
across 2880px at 144dpi it runs `R +0.0027/px, G −0.0461/px, B −0.0789/px` with a
max residual of 2.9/255 (~1.1%) — linear to within rounding.

```css
--blue-ramp: linear-gradient(90deg, #008AFF 0%, #070319 100%);
```

Solving the rate-card values for their position along that bar:

| Rate-card value | Position on the ramp | RGB distance to the fit |
|---|---|---|
| `#0366C7` pill top | 24.8% | 2.4 |
| `#0356AA` link | 37.5% | 1.4 |
| `#02478F` flat mid | 48.6% | 1.4 |
| `#002856` pill bottom | 72.9% | 5.1 |

So the pill gradient is the 25–73% segment of the slide bar. Two separately designed
documents landing on one ramp is a good sign the brand has been read correctly.
**Any further blue should be read off this ramp at a percentage, not picked.**

### Contrast rule on the dark ground

| Ramp position | Hex | Contrast on `#04060C` |
|---|---|---|
| 0% | `#008AFF` | 5.87:1 |
| 8% | `#007FEC` | 5.06:1 |
| **14%** | `#0177DF` | **4.54:1 — AA floor for small text** |
| 20% | `#016FD1` | 4.05:1 |
| 30% | `#0261BA` | 3.30:1 |

**On OGL's dark ground, small accent text must sit in the top 14% of the ramp.**
Everything below fails AA — which is exactly why the rate card never sets small blue
text on black. `--blue-lift` `#008AFF` is ramp 0%: sampled, not invented. (The value
is fitted from the 16 slides; the single measured pixel at x=0 is `#0088FC`.)

The template's one accent token is `#FF4400`. Everywhere Arpeggio uses that orange,
this site uses `--accent` = `#0362C1`. That is the only colour substitution of substance.

Gradient signatures actually used by OGL:
- Cover: radial hotspot `#024C90` top-left → `#05132F` → `#02070B` bottom-right.
- Rate card: near-black `#04060C` with a faint 40px blue grid + soft cyan/blue corner glows.
- Contact page: bright `#0B5CB8` top → `#011A2F` bottom.

## Type (embedded fonts in the PDFs)
- Display / UI: **HelveticaWorld Bold + Regular** → web stack `Inter Display, Inter, Helvetica Neue, Arial`.
  OGL's headings are plain Helvetica-style grotesque, tight tracking, sentence or ALL-CAPS.
- Condensed display (rate card "RATE CARD", "SOCIAL MEDIA MANAGEMENT"): a **bold condensed grotesque**.
  Web equivalent: `Archivo Narrow / Oswald`-class. Used for big two-line stacked headlines where
  line 1 is near-white and line 2 is `--blue`.
- Secondary: **Poppins Bold**, **Neue Montreal**, **Montserrat** appear in sub-decks.
- Script accent: **Amsterdam-Three** — cover's "We Are Your". Used ONCE, small, above a big caps word.
  Embedded subsetted in the PDF (only those glyphs), so it cannot be reused on the web.
  Web substitute: **Parisienne** — monoline, same slant and loop geometry. The high-contrast
  scripts (Great Vibes, Pinyon Script, Tangerine) are wrong for it; Alex Brush has the wrong
  entry strokes. This font occupies the slot Arpeggio gives Playfair Display.

## Logo
- Lockup: hexagonal outline monogram + "ONLY / GOOD / LAB" stacked, with "ESTD" and "2025" flanking "LAB".
- Standalone mark: the hexagon monogram alone (used centred + glowing on every rate-card page).
- Always white on dark.
- **`assets/brand/ogl-mark.svg` is the one to use** — a true vector traced from the PDF's own
  drawing operators (2 subpaths, evenodd, `currentColor`, viewBox `-1 -1 59.84 66.14`), so it
  recolours and scales cleanly. The `.png` files are raster crops kept only for reference.
- The wordmark is live text in the PDF, not artwork: "ONLY"/"GOOD" in HelveticaWorld-Bold
  ~31pt on 30pt leading, with ESTD 5.9pt · LAB 9.3pt · 2025 5.9pt sharing one baseline.
  Rebuild it as HTML text, not an image.

## Verified facts (from the PDFs — safe to publish)
- Name: Only Good Lab (OGL). Established 2025.
- Email: hello@onlygoodlab.com · Phone: +60 11-1545 6770 · Site: onlygoodlab.com
- Location: Kota Damansara, Selangor
- Entity named in the profile: GOVIRAL DIGITAL SDN BHD (201801040129) (1302160-T)
- Positioning: "We Are Your Digital Agency" / "Build your brand, made in the Lab"
- Tagline: "You bring the story. We'll make sure it's scroll-stopping."
- Stats claimed in the profile: 70% revenue growth for clients in one year; 50+ satisfied clients.
- Three pillars: Creative Foundation · Digital Foundation · Ongoing Creative Support (Retainer),
  all circling Discovery.

### Services
Creative Foundation: Digital Branding · Web & UI/UX Design · Video Production · Social Media Content & Channel Management
Digital Foundation: Digital Ads · SEO · E-Commerce & Digital Platforms · Data Analytics & Business Intelligence

### Pricing (rate card, RM)
- Social Media Management — retainer, min 3 months, monthly billing.
  Starter Formula RM1,500 · Growth Formula RM2,500 (popular) · Advanced Formula RM3,500
- Traffic & Leads Management — Starter System RM800 · Growth System RM1,600 (popular) · Advanced System RM2,400
- Website Design & Development — project based, 1 yr free domain, launch support.
  Landing Page RM2,000 · Custom CMS Page RM2,500 (popular) · Business Website RM4,500
- Corporate & Commercial video — Corporate Visual Package: per quote · Commercial Campaign: per quote
- Brand Builder Creative Services — Junior 10 units RM800 · Executive 20 units RM1,200 · Senior 30 units RM2,400

### FAQ (verbatim from the rate card)
1. Are paid ads included in the packages? — Paid ads management and monitoring are not included by default. Ads services are available as an add-on, depending on your needs and budget.
2. Is ad spend included in the price? — No. All ad spend is separate and paid directly by the client to the platform.
3. How long does each project take? — Timelines vary based on scope, feedback speed, and revisions. A clear timeline will be shared during the discovery or onboarding stage.
4. How many revision rounds are included? — Each project includes a fixed number of revision rounds. Additional revisions can be arranged if needed.
5. How do we get started? — Every project begins with a discovery session to understand your brand, goals, and direction before any work starts.

## NOT in the source — must stay template content or be asked about
- Client work / case studies (user said: keep the template's).
- Testimonials, team members, awards, journal articles.
