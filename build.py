#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Only Good Lab — static site generator.

Rebuilds the Arpeggio Framer template's structure and motion as plain
HTML/CSS/JS, rebranded to Only Good Lab. No Node, no build deps — just:

    python3 build.py

Copy lives in content.py. Design tokens live in assets/css/tokens.css.
Motion lives in assets/js/motion.js.
"""
import os, shutil, html, hashlib
import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))

# ============================================================== helpers ====

def e(s):
    return html.escape(str(s), quote=True)

def rel(depth):
    """Path prefix back to site root for a page nested `depth` folders deep."""
    return "../" * depth


_VER = {}
def ver(path):
    """Short content hash for an asset, appended as ?v= so browsers cannot
    serve a stale stylesheet or script after a rebuild."""
    if path not in _VER:
        full = os.path.join(ROOT, path)
        try:
            with open(full, "rb") as f:
                _VER[path] = hashlib.sha1(f.read()).hexdigest()[:8]
        except OSError:
            _VER[path] = "0"
    return _VER[path]

def appear(from_, **tr):
    """Framer-style load animation. from_ e.g. {'y':100,'opacity':0.001}"""
    import json
    return (f" data-appear='{json.dumps(from_)}'"
            f" data-appear-t='{json.dumps(tr)}'")

def reveal(kind="up", delay=None):
    d = f' data-reveal-delay="{delay}"' if delay is not None else ""
    return f' data-reveal="{kind}"{d}'

MARK_SVG = None
def mark(cls="", ):
    """Inline the OGL hexagon monogram so it inherits currentColor."""
    global MARK_SVG
    if MARK_SVG is None:
        with open(os.path.join(ROOT, "assets/brand/ogl-mark.svg")) as f:
            MARK_SVG = f.read().strip()
    svg = MARK_SVG
    if cls:
        svg = svg.replace("<svg ", f'<svg class="{cls}" ', 1)
    return svg

def wordmark(tag="span", cls="wm"):
    """The OGL lockup rebuilt as live text (it is text in the source PDF)."""
    return (f'<{tag} class="{cls}">'
            f'<span class="wm__l">Only</span>'
            f'<span class="wm__l">Good</span>'
            f'<span class="wm__foot"><i>ESTD</i><b>Lab</b><i>{C.SITE["established"]}</i></span>'
            f'</{tag}>')

ARROW = ('<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" width="18" height="18">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')

# ================================================================ shell ====

def head(title, desc, depth=0, css_extra=""):
    r = rel(depth)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="{r}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Anton&family=Parisienne&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/tokens.css?v={ver("assets/css/tokens.css")}">
<link rel="stylesheet" href="{r}assets/css/shell.css?v={ver("assets/css/shell.css")}">
<link rel="stylesheet" href="{r}assets/css/pages.css?v={ver("assets/css/pages.css")}">{css_extra}
<script>document.documentElement.className+=" is-loading";</script>
</head>
<body>
<div class="loader" data-loader aria-hidden="true">{"".join("<span></span>" for _ in range(10))}</div>
"""

def nav(depth=0):
    r = rel(depth)
    social = "".join(
        f'<a href="{e(u)}" aria-label="{e(full)}"{" target=_blank rel=noopener" if u.startswith("http") else ""}>{e(ab)}</a>'
        for ab, full, u in C.SOCIALS)
    return f"""<header class="nav" data-nav>
  <div class="nav__inner">
    <div class="nav__social">{social}</div>
    <div class="nav__spacer"></div>
    <button class="burger" data-menu-toggle aria-expanded="false" aria-controls="menu" aria-label="Open menu">
      <span></span><span></span>
    </button>
  </div>
</header>
"""

def logolayer(depth=0, maximized=False):
    """The fixed wordmark layer. On the home page it starts maximized, glued to
    the bottom of the viewport; everywhere else it starts in the bar."""
    r = rel(depth)
    return f"""<div class="nav-blur" data-navblur aria-hidden="true"></div>
<div class="logolayer" data-logolayer="{'maximized' if maximized else 'minimized'}">
  <a class="logolayer__wm" data-wm href="{r}index.html">Only Good Lab<sup>&reg;</sup></a>
</div>
"""


def menu(depth=0, active=""):
    r = rel(depth)
    links = "".join(
        f'<a href="{r}{e(h)}" data-menu-link class="{"is-current" if h==active else ""}">{e(n)}</a>'
        for n, h in C.NAV)
    legal = "".join(f'<a href="{r}{e(h)}">{e(n)}</a>' for n, h in C.LEGAL_NAV)
    return f"""<div class="menu" id="menu" data-menu aria-hidden="true">
  <div class="menu__top">
    <a class="nav__mark" href="{r}index.html" style="opacity:1;pointer-events:auto">
      {mark("nav__glyph")}<span class="wm">Only Good Lab<sup>®</sup></span>
    </a>
    <button class="menu__close" data-menu-close aria-label="Close menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>
    </button>
  </div>
  <div class="menu__body">
    <div class="menu__studio">
      <p class="h2">We are based in <em>Kota&nbsp;Damansara</em> and work across Malaysia.</p>
      <div class="menu__clock" data-clock="{e(C.SITE['timezone'])}">00:00:00</div>
      <div class="menu__tz">{e(C.SITE['tz_label'])}</div>
    </div>
    <nav class="menu__links">
      {links}
      <div class="menu__legal">{legal}</div>
    </nav>
  </div>
</div>
"""

def footer(depth=0):
    r = rel(depth)
    site_links = "".join(f'<a href="{r}{e(h)}">{e(n)}</a>' for n, h in C.NAV)
    legal_links = "".join(f'<a href="{r}{e(h)}">{e(n)}</a>' for n, h in C.LEGAL_NAV)
    socials = "".join(
        f'<a href="{e(u)}"{" target=_blank rel=noopener" if u.startswith("http") else ""}>'
        f'<span>{e(full)}</span>{ARROW}</a>' for ab, full, u in C.SOCIALS)
    N = C.NEWSLETTER
    return f"""<footer class="foot">
  <div class="foot__sign">
    <span class="script">We Are Your</span>
    <span class="caps">Digital Agency</span>
  </div>

  <div class="foot__grid">
    <div class="foot__col">
      <h4>Sitemap</h4>
      <div class="foot__links">{site_links}</div>
    </div>
    <div class="foot__col">
      <h4>Legal</h4>
      <div class="foot__links">{legal_links}</div>
    </div>
    <div class="foot__col foot__news">
      <h4>Newsletter</h4>
      <p class="h3">{e(N['title'])}</p>
      <p class="muted" style="font-size:16px;margin-top:8px">{e(N['body'])}</p>
      <form class="foot__form" onsubmit="return false">
        <input type="email" placeholder="Your email" aria-label="Your email" required>
        <button type="submit" aria-label="Subscribe">{ARROW}</button>
      </form>
      <p class="foot__small">{e(N['small'])}</p>
    </div>
    <div class="foot__col">
      <h4>Elsewhere</h4>
      <div class="foot__social">{socials}</div>
    </div>
  </div>

  <div class="foot__bar">
    <div>
      <span class="foot__status">Open for projects</span>
      <a class="foot__phone" href="tel:{e(C.SITE['phone_href'])}">{e(C.SITE['phone_display'])}</a>
      <p style="margin-top:10px">{e(C.SITE['location'])}<br>
         <a href="mailto:{e(C.SITE['email'])}">{e(C.SITE['email'])}</a></p>
    </div>
    <div>
      <p><strong>{e(C.SITE['name'])}</strong> is a digital creative studio working with small and
      medium-sized businesses on branding, websites and ongoing creative support.</p>
      <p style="margin-top:10px">Operated by {e(C.SITE['entity'])} ({e(C.SITE['entity_no'])}).</p>
    </div>
    <div>
      <p>© 2026 {e(C.SITE['name'])} — All rights reserved.</p>
      <p style="margin-top:10px">{e(C.SITE['domain'])}</p>
    </div>
  </div>
</footer>
"""

def tail(depth=0):
    return f"""<script src="{rel(depth)}assets/js/lenis.min.js?v={ver("assets/js/lenis.min.js")}"></script>
<script src="{rel(depth)}assets/js/motion.js?v={ver("assets/js/motion.js")}"></script>
</body>
</html>
"""

WRITTEN = set()


def page(path, title, desc, body, depth=0, active=""):
    out = (head(title, desc, depth) + nav(depth)
           + logolayer(depth, maximized=(path == "index.html"))
           + menu(depth, active) + body + footer(depth) + tail(depth))
    WRITTEN.add(path)
    full = os.path.join(ROOT, path)
    if os.path.dirname(full):
        os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(out)
    return len(out)

# ====================================================== shared sections ====

def sec_title(eyebrow, label, heading, sub=None, center=True):
    """The template's section header: •eyebrow / label, then heading, then sub."""
    s = f'<p class="muted" style="font-size:19px;max-width:44ch">{e(sub)}</p>' if sub else ""
    return f"""<div class="sechead {'sechead--c' if center else ''}"{reveal('up')}>
  <div class="sechead__tag"><span class="dot"></span>{e(eyebrow)}<em>{e(label)}</em></div>
  <h2 class="h2 sechead__h">{heading}</h2>
  {s}
</div>"""

def cta_block(depth=0):
    r = rel(depth)
    K = C.CTA
    return f"""<section class="section cta field">
  <div class="wrap cta__in"{reveal('up')}>
    <div class="cta__tag"><span class="dot"></span>{e(K['eyebrow'])}</div>
    <h2 class="h2 cta__h">{e(K['title'])}</h2>
    <p class="lead muted">{e(K['body'])}</p>
    <div class="cta__btns">
      <a class="btn btn--primary" href="{r}{e(K['primary'][1])}">{e(K['primary'][0])}{ARROW}</a>
      <a class="btn btn--ghost" href="{r}{e(K['secondary'][1])}">{e(K['secondary'][0])}{ARROW}</a>
    </div>
  </div>
</section>"""

# =============================================================== HOME ======

def build_home():
    H = C.HOME_HERO
    S = C.HOME_STATEMENT

    hero = f"""<section class="hero">
  <div class="hero__bg" aria-hidden="true"{appear({'scale':1.12}, type='tween', duration=2.4, ease=[0.5,0.26,0.31,1.01], delay=0.2)}></div>
  <div class="hero__glow" aria-hidden="true"></div>
  {mark("hero__mark-bg")}
  <div class="hero__scrim" aria-hidden="true"></div>
  <div class="hero__plus" aria-hidden="true"></div>

  <div class="wrap hero__in">
    <div class="hero__row">
      <h1 class="h1 hero__h"{appear({'opacity':0.001,'y':100}, type='spring', stiffness=121, damping=27, mass=0.3, delay=0.9)}>
        {e(H['h1_line1'])}<br>{e(H['h1_line2'])}
      </h1>
      <div class="hero__accent"{appear({'opacity':0.001,'y':100}, type='spring', stiffness=121, damping=27, mass=0.3, delay=1.2)}>
        <span class="script">{e(H['script'])}</span>
        <span class="hero__caps">{e(H['script_caps'])}</span>
      </div>
    </div>
    <p class="hero__sub"{appear({'opacity':0.001,'y':100}, type='spring', stiffness=121, damping=27, mass=0.3, delay=1.5)}>
      <span class="dot"></span>{e(H['sub'])}
    </p>
  </div>

  <!-- The wordmark lives on the fixed .logolayer so it can morph into the nav
       bar on scroll; the hero only reserves the height it occupies. -->
  <div class="hero__markspace" aria-hidden="true"></div>
</section>"""

    # --- The showcase. Two OVERLAPPING siblings, not one section:
    #     1. .stmt  — sticky, 100svh, opaque. Pins when the hero leaves and is
    #        never released; it is simply covered by the next opaque section.
    #     2. .simgs — relative, TRANSPARENT, tall. Image pairs scroll over the
    #        pinned headline. Both are z-index:auto, so paint order is DOM order.
    #     Three independent linear bindings run at once (see motion.js §3d):
    #       A  headline  scale 0.70 -> 3.00, driven by WHOLE-PAGE progress
    #       B  media     scale 1.00 -> 0.60, driven by the image track
    #       C  each cell translateX ±350 -> 0, driven by its own entry
    #     Nothing fades: opacity is a hard 1 throughout.
    lines = "".join(f"<span>{e(l)}</span>" for l in S["lines"])

    pairs = ""
    for row in range(3):
        a, b = C.SHOWCASE_VISUALS[row * 2], C.SHOWCASE_VISUALS[row * 2 + 1]
        pairs += f"""<div class="simgs__row">
  <figure class="simgs__c" data-bind="enter" data-bind-x="-350,0" data-bind-min="861">
    <img src="assets/img/visuals/{e(a)}.webp" alt="" loading="lazy" width="350" height="540">
  </figure>
  <figure class="simgs__c" data-bind="enter" data-bind-x="350,0" data-bind-min="861">
    <img src="assets/img/visuals/{e(b)}.webp" alt="" loading="lazy" width="350" height="540">
  </figure>
</div>"""

    statement = f"""<section class="stmt">
  <div class="stmt__media" data-bind="track" data-bind-scale="1,0.6" aria-hidden="true">
    <video class="stmt__vid" src="assets/video/showcase-bg.mp4"
           poster="assets/img/showcase-bg.webp"
           autoplay loop muted playsinline preload="metadata"></video>
    <div class="stmt__field"></div>
    {mark("stmt__mark")}
  </div>
  <div class="stmt__scrim" aria-hidden="true"></div>
  <div class="wrap stmt__in">
    <h2 class="stmt__h" data-bind="page" data-bind-scale="0.70,3.00">{lines}</h2>
    <p class="stmt__b">{e(S['body'])}</p>
  </div>
</section>

<section class="simgs" data-bind-track>{pairs}</section>"""

    # --- work rows (TEMPLATE content, kept on the client's instruction) ---
    # The home page showcases four concept builds; the full set lives on /work.
    rows = ""
    for w in [x for x in C.WEBSITES if x["slug"] in C.HOME_SHOWCASE]:
        rows += f"""<a class="wrow{' wrow--light' if w.get('light') else ''}" href="{e(w['href'])}" target="_blank" rel="noopener">
  <div class="wrow__head wrap">
    <h3 class="wrow__t">{e(w['title'])}</h3>
    <span class="line"></span>
    <span class="wrow__c">{e(w['client'])}</span>
  </div>
  <p class="wrow__d wrap">{e(w['caption'])}</p>
  <div class="wrow__img">
    <img src="{e(w['image'])}" alt="{e(w['title'])}" loading="lazy">
    <span class="wrow__live">View live{ARROW}</span>
  </div>
</a>"""
    work = f"""<section class="works" id="work">{rows}
  <div class="wrap works__more"{reveal('up')}>
    <a class="btn btn--ghost" href="work.html">View all work{ARROW}</a>
  </div>
</section>"""

    # --- metrics ---
    mrows = ""
    for i, m in enumerate(C.METRICS):
        num = (f'<span data-count-to="{m["to"]}" data-count-suffix="{m.get("suffix","")}">0</span>'
               if not m.get("raw") else f'<span>{m["to"]}</span>')
        mrows += f"""<div class="metric"{reveal('up', round(i*0.08,2))}>
  <div class="metric__n">{num}</div>
  <p class="metric__l">{e(m['label'])}</p>
</div>"""
    HL = C.HIGHLIGHT
    metrics = f"""<section class="section field metrics">
  <div class="wrap">
    {sec_title("Our achievements", "metrics & milestones",
               "Behind every statistic<br>is a business that needed clarity.", center=False)}
    <div class="metrics__grid" data-reveal-stagger="0.08">{mrows}</div>

    <div class="hl"{reveal('scale')}>
      <div class="hl__l">
        <div class="sechead__tag"><span class="dot"></span>{e(HL['eyebrow'])}</div>
        <h3 class="h2 hl__k">{e(HL['kicker'])}</h3>
        <p class="lead muted">{e(HL['body'])}</p>
        <a class="btn btn--primary" href="{e(HL['cta'][1])}">{e(HL['cta'][0])}{ARROW}</a>
      </div>
      <div class="hl__r">{mark("hl__mark")}</div>
    </div>
  </div>
</section>"""

    # --- industries marquee ---
    chips = "".join(f'<span class="chip">{e(n)}<i>{e(p)}</i></span>' for n, p in C.INDUSTRIES)
    industries = f"""<section class="marq-sec">
  <div class="marq" data-marquee data-speed="46" data-dir="left">
    <div class="marq__lane" data-marquee-lane>{chips}</div>
  </div>
</section>"""

    # --- what we do ---
    svc = ""
    for i, s in enumerate(C.SERVICES):
        items = "".join(f"<li>{e(x)}</li>" for x in s["items"])
        svc += f"""<div class="svc"{reveal('up', round(i*0.1,2))}>
  <div class="svc__n">{e(s['num'])}</div>
  <div class="svc__b">
    <h3 class="svc__t">{e(s['name'])} <span>—</span></h3>
    <p class="svc__d muted">{e(s['blurb'])}</p>
  </div>
  <ul class="svc__l">{items}</ul>
</div>"""
    services = f"""<section class="section svcs on-paper" id="services" data-wipe>
  <div class="svcs__wipe" aria-hidden="true"></div>
  <div class="wrap">
    <div class="svcs__head">
      <h2 class="svcs__mega" data-split data-split-stagger="0.014">what we do</h2>
      <p class="svcs__sub" data-split data-split-stagger="0.008">A small number of services, executed with discipline and consistency.</p>
    </div>
    <div class="svcs__list">{svc}</div>
    <div class="svcs__cta"{reveal('up')}>
      <a class="btn btn--primary" href="work.html">View our work{ARROW}</a>
      <a class="btn btn--ghost" href="pricing.html">Explore plans{ARROW}</a>
    </div>
  </div>
</section>"""

    # --- benefits bento ---
    ben = ""
    for i, b in enumerate(C.BENEFITS):
        cls = "card-blue" if b["tone"] == "blue" else "card-paper"
        media = (f'<div class="ben__m"><img src="{e(b["img"])}" alt="" loading="lazy"></div>'
                 if b.get("img") else "")
        if media:
            cls += " ben--media"
        ben += f"""<div class="ben {cls}"{reveal('up', round(i*0.07,2))}>
  {media}
  <h3 class="h3">{e(b['title'])}</h3>
  <p class="{'muted' if b['tone']!='blue' else ''}">{e(b['body'])}</p>
</div>"""
    proc = "".join(
        f'<div class="proc"><span class="proc__n">{i+1:02d}</span><h4>{e(t)}</h4><p>{e(d)}</p></div>'
        for i, (t, d) in enumerate(C.PROCESS))
    benefits = f"""<section class="section bens on-paper" style="background:var(--paper)">
  <div class="wrap">
    {sec_title("Why choose us", "benefits", "Partnership, not just projects.",
               "We focus on a small number of services and execute them with discipline.")}
    <div class="bens__grid">{ben}</div>
  </div>
  <div class="marq proc__marq" data-marquee data-speed="38" data-dir="left">
    <div class="marq__lane" data-marquee-lane>{proc}{proc}</div>
  </div>
</section>"""

    # --- pricing preview ---
    grp = C.PRICING[0]
    tiers = ""
    for t in grp["tiers"]:
        items = "".join(f"<li>{e(x)}</li>" for x in t["items"])
        pop = " is-pop" if t.get("popular") else ""
        cls = "card-blue" if t.get("popular") else "card-paper"
        tiers += f"""<div class="tier {cls}{pop}"{reveal('up')}>
  {'<span class="tier__badge">Most picked</span>' if t.get('popular') else ''}
  <h3 class="tier__n">{e(t['name'])}</h3>
  <p class="tier__best">{e(t['best'])}</p>
  <div class="tier__p"><b>{e(t['price'])}</b><span>{e(t['unit'])}</span></div>
  <h4 class="tier__ih">What we include</h4>
  <ul class="tier__l">{items}</ul>
</div>"""
    pricing = f"""<section class="section pricing" id="pricing">
  <div class="wrap">
    {sec_title("Membership plans", "pricing", "Published rates. No hidden fees.",
               "Our social media retainers, in full. The complete rate card covers websites, ads, video and brand work.")}
    <p class="pricing__note"{reveal('up')}>{e(grp['note'])}</p>
    <div class="tiers">{tiers}</div>
    <div class="pricing__more"{reveal('up')}>
      <a class="btn btn--primary" href="pricing.html">See the full rate card{ARROW}</a>
    </div>
  </div>
</section>"""

    # --- faq ---
    # The template's accordion ships an "Expanded Top" variant: row 1 starts open.
    faq_items = "".join(f"""<div class="acc{' is-open' if i == 0 else ''}" data-acc-item>
  <button class="acc__h" data-acc-head><span>{e(q)}</span><i class="acc__i"><span></span><span></span></i></button>
  <div class="acc__b" data-acc-body><p>{e(a)}</p></div>
</div>""" for i, (q, a) in enumerate(C.FAQ))
    faq = f"""<section class="section field faq">
  <div class="wrap faq__in">
    <div class="faq__l">
      {sec_title("Popular queries", "faq", "Quick, clear answers.",
                 "The questions clients ask before we start.", center=False)}
      <div class="acc-group" data-accordion="single">{faq_items}</div>
    </div>
    <aside class="faq__r"{reveal('up')}>
      <img src="assets/img/faq.jpg" alt="" loading="lazy">
      <h4 class="h3">Still looking for answers?</h4>
      <p class="muted">We will walk you through the process, scope and a cost estimate.</p>
      <a class="btn btn--paper" href="contact.html">Book a call{ARROW}</a>
    </aside>
  </div>
</section>"""

    # --- testimonials (PLACEHOLDER content) ---
    tcards = "".join(f"""<figure class="tcard">
  <blockquote>{e(q)}</blockquote>
  <figcaption><b>{e(n)}</b><span>{e(r)}{(" · " + o) if o else ""}</span></figcaption>
</figure>""" for n, r, o, q in C.TESTIMONIALS)
    testimonials = f"""<section class="section tests">
  <div class="wrap">{sec_title("Client stories", "testimonials", "Inspiring client experiences.")}</div>
  <div class="marq" data-marquee data-speed="34" data-dir="left">
    <div class="marq__lane" data-marquee-lane>{tcards}</div>
  </div>
</section>"""

    # --- journal ---
    jcards = "".join(f"""<a class="jcard" href="journal/{e(j['slug'])}.html"{reveal('up', round(i*0.07,2))}>
  <div class="jcard__i"><img src="{e(j['image'])}" alt="" loading="lazy"></div>
  <div class="jcard__m"><span>{e(j['cat'])}</span><span>{e(j['read'])}</span></div>
  <h3 class="jcard__t">{e(j['title'])}</h3>
  <p class="muted">{e(j['excerpt'])}</p>
</a>""" for i, j in enumerate(C.JOURNAL[:3]))
    journal = f"""<section class="section field jsec">
  <div class="wrap">
    {sec_title("Insights & innovation", "journal", "Straight from the Lab.",
               "Notes on branding, digital foundations and the work we build.")}
    <div class="jgrid">{jcards}</div>
    <div class="pricing__more"{reveal('up')}>
      <a class="btn btn--ghost" href="journal.html">Read the journal{ARROW}</a>
    </div>
  </div>
</section>"""

    wipe_back = ('<section class="wipe-back" aria-hidden="true" data-wipe="up">'
                 '<span class="wipe-back__fill"></span></section>')
    body = (hero + statement + work + metrics + industries + services +
            benefits + wipe_back + pricing + faq + testimonials + journal + cta_block(0))
    return page("index.html",
                f"{C.SITE['name']} — We Are Your Digital Agency",
                C.ABOUT["intro"], body, 0, "index.html")


# ============================================================== ABOUT ======

def build_about():
    A = C.ABOUT
    pillars = "".join(f"""<div class="svc"{reveal('up', round(i*0.09,2))}>
  <div class="svc__n">{e(s['num'])}</div>
  <div class="svc__b">
    <h3 class="svc__t">{e(s['name'])} <span>&mdash;</span></h3>
    <p class="svc__d muted">{e(s['blurb'])}</p>
  </div>
  <ul class="svc__l">{''.join(f'<li>{e(x)}</li>' for x in s['items'])}</ul>
</div>""" for i, s in enumerate(C.SERVICES))

    ind = "".join(f'<span class="chip">{e(n)}<i>{e(p)}</i></span>' for n, p in C.INDUSTRIES)

    body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>{e(A['eyebrow'])}</div>
    <h1 class="h1" data-split data-split-stagger="0.012">{e(A['h1'])}</h1>
    <p class="lead">{e(A['intro'])}</p>
  </div>
</section>

<section class="section field">
  <div class="wrap split2">
    <div{reveal('up')}>
      <h2 class="t-48">{e(A['who_title'])}</h2>
      <p class="muted" style="margin-top:18px">{e(A['who'])}</p>
    </div>
    <div{reveal('up', 0.1)}>
      <h2 class="t-48">{e(A['how_title'])}</h2>
      <p class="muted" style="margin-top:18px">{e(A['how'])}</p>
    </div>
  </div>
  <div class="wrap">
    <div class="figgrid" data-reveal-stagger="0.08">
      <img src="assets/img/about-1.jpg" alt=""{reveal('up')} loading="lazy">
      <img src="assets/img/about-2.jpg" alt=""{reveal('up')} loading="lazy">
      <img src="assets/img/about-3.jpg" alt=""{reveal('up')} loading="lazy">
    </div>
  </div>
</section>

<section class="section svcs on-paper" data-wipe>
  <div class="svcs__wipe" aria-hidden="true"></div>
  <div class="wrap">
    <div class="svcs__head">
      <h2 class="svcs__mega" data-split data-split-stagger="0.014">how we work</h2>
      <p class="svcs__sub">{e(A['pillars_body'])}</p>
    </div>
    <div class="svcs__list">{pillars}</div>
  </div>
</section>

<section class="wipe-back" aria-hidden="true" data-wipe="up">
  <span class="wipe-back__fill"></span>
</section>

<section class="section field">
  <div class="wrap">
    {sec_title("Cross-industry experience", "where we have worked",
               "Twelve industries, one way of working.",
               "The share of our work by sector, as recorded in our company profile.")}
    <div class="metrics__grid" data-reveal-stagger="0.06" style="--cols:4">
      {''.join(f'<div class="metric"{reveal("up")}><div class="metric__n" style="font-size:clamp(26px,2.4vw,36px)">{e(p)}</div><p class="metric__l">{e(n)}</p></div>' for n, p in C.INDUSTRIES)}
    </div>
  </div>
</section>

{cta_block(0)}"""
    return page("about.html", f"About — {C.SITE['name']}", A["intro"], body, 0, "about.html")


# =============================================================== WORK ======

def build_work():
    """Three streams: websites (full-bleed hero rows, click through to live),
    visuals, and video. Tabs filter between them client-side."""

    # --- websites: the template's full-bleed project row, one per site ------
    web = ""
    for kind, title, mono in C.WEB_GROUPS:
        items = [w for w in C.WEBSITES if w["kind"] == kind]
        web += f"""<div class="wgroup" id="{kind}">
  <div class="wrap wgroup__h">
    <h3 class="t-48">{e(title)}</h3><span class="line"></span>
    <span class="wrow__c">{e(mono)}</span>
  </div>
</div>"""
        for w in items:
            ext = ' target="_blank" rel="noopener"'
            web += f"""<a class="wrow{' wrow--light' if w.get('light') else ''}" href="{e(w['href'])}"{ext}
   data-proj data-title="{e(w['title'].lower())}" data-client="{e(w['client'].lower())}"
   data-disc="{e(w['caption'].lower()[:90])}" data-cat="{e(kind)}">
  <div class="wrow__head wrap">
    <span class="wrow__n">{e(w['n'])}</span>
    <h3 class="wrow__t">{e(w['title'])}</h3>
    <span class="line"></span>
    <span class="wrow__c">{e(w['client'])} &middot; {e(w['year'])}</span>
  </div>
  <p class="wrow__d wrap">{e(w['caption'])}</p>
  <div class="wrow__img">
    <img src="{e(w['image'])}" alt="{e(w['title'])}" loading="lazy">
    <span class="wrow__live">View live{ARROW}</span>
  </div>
</a>"""

    # --- visuals -----------------------------------------------------------
    vis = "".join(f"""<figure class="vcard{' vcard--wide' if v.get('wide') else ''}"{reveal('up', round((i % 6) * 0.05, 2))}>
  <div class="vcard__i">
    <img src="assets/img/visuals/{e(v['slug'])}.webp" alt="{e(v['brand'])} &mdash; {e(v['caption'])}" loading="lazy">
  </div>
  <figcaption><b>{e(v['brand'])}</b><span>{e(v['caption'])}</span><i>{e(v['sector'])}</i></figcaption>
</figure>""" for i, v in enumerate(C.VISUALS))

    # --- video -------------------------------------------------------------
    # The grid plays a 6s silent preview. The full reel carries preload="none"
    # so none of its bytes are fetched until the card is opened.
    vid = "".join(f"""<figure class="vidcard{' vidcard--wide' if v.get('wide') else ''}"{reveal('up', round((i % 6) * 0.05, 2))}
   data-video="{e(v['slug'])}" data-brand="{e(v['brand'])}" data-caption="{e(v['caption'])}">
  <div class="vidcard__i">
    <video class="vidcard__prev" src="assets/video/{e(v['slug'])}-preview.mp4"
           poster="assets/img/video/{e(v['slug'])}.webp"
           muted loop playsinline preload="none" aria-hidden="true"></video>
    <button class="vidcard__play" type="button" aria-label="Play {e(v['brand'])} &mdash; {e(v['caption'])}">
      <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>
    </button>
  </div>
  <figcaption><b>{e(v['brand'])}</b><span>{e(v['caption'])}</span><i>{e(v['sector'])}</i></figcaption>
</figure>""" for i, v in enumerate(C.VIDEOS))

    tabs = "".join(
        f'<button class="wtab{" is-on" if i == 0 else ""}" type="button" data-worktab="{e(k)}">{e(lab)}</button>'
        for i, (k, lab) in enumerate(C.WORK_TABS))

    body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>Selected work</div>
    <h1 class="h1" data-split data-split-stagger="0.012">Work built in the Lab.</h1>
    <p class="lead">Websites, visuals and video, made for brands across {len(set(v['sector'] for v in C.VISUALS + C.VIDEOS))} sectors.</p>
    <div class="wtabs">{tabs}</div>
  </div>
</section>

<div class="wpanel is-on" data-workpanel="websites">
  <section class="works">{web}</section>
</div>

<div class="wpanel" data-workpanel="visuals">
  <section class="section field">
    <div class="wrap">
      {sec_title("Visuals", "social & campaign design", "Design that holds a feed together.",
                 "Campaign and social work across property, wellness, retail and F&amp;B.")}
      <div class="vgrid">{vis}</div>
    </div>
  </section>
</div>

<div class="wpanel" data-workpanel="video">
  <section class="section field">
    <div class="wrap">
      {sec_title("Video", "reels & campaign film", "Made to stop the scroll.",
                 "Product reels, brand films and event coverage. Tap any card to play with sound.")}
      <div class="vgrid vgrid--video">{vid}</div>
    </div>
  </section>
</div>

<div class="lightbox" data-lightbox hidden>
  <button class="lightbox__close" type="button" data-lightbox-close aria-label="Close">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>
  </button>
  <div class="lightbox__stage">
    <video data-lightbox-video controls playsinline preload="none"></video>
    <p class="lightbox__cap" data-lightbox-cap></p>
  </div>
</div>
{cta_block(0)}"""
    n = page("work.html", f"Work — {C.SITE['name']}",
             "Websites, visuals and video by Only Good Lab.", body, 0, "work.html")

    # --- case-study pages for the live sites -------------------------------
    for i, w in enumerate([x for x in C.WEBSITES if x["kind"] == "live"]):
        cs = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>{e(w['client'])} &middot; {e(w['year'])}</div>
    <h1 class="h1" data-split data-split-stagger="0.012">{e(w['title'])}</h1>
    <p class="lead">{e(w['caption'])}</p>
    <a class="btn btn--primary" style="margin-top:26px" href="{e(w['href'])}" target="_blank" rel="noopener">View live site{ARROW}</a>
  </div>
</section>
<div class="cs__hero"{reveal('fade')}><img src="../{e(w['image'])}" alt="{e(w['title'])}"></div>
<div class="cs__meta">
  <div><span>Client</span><b>{e(w['client'])}</b></div>
  <div><span>Year</span><b>{e(w['year'])}</b></div>
  <div><span>Type</span><b>Website</b></div>
  <div><span>Studio</span><b>{e(C.SITE['name'])}</b></div>
</div>
<section class="section field">
  <div class="wrap"><div class="prose"{reveal('up')}>
    <p>{e(w['caption'])}</p>
    <p><a href="{e(w['href'])}" target="_blank" rel="noopener">Open the live site &rarr;</a></p>
  </div></div>
</section>
{cta_block(1)}"""
        slug = w["href"].rstrip("/").split("/")[-1].replace(".com", "").replace("www.", "") or w["title"].lower()
        page(f"work/{C.slugify(w['title'])}.html", f"{w['title']} — {C.SITE['name']}",
             w["caption"], cs, 1, "work.html")
    return n


# ============================================================ PRICING ======

def build_pricing():
    groups = ""
    for g in C.PRICING:
        tiers = ""
        for t in g["tiers"]:
            items = "".join(f"<li>{e(x)}</li>" for x in t["items"])
            cls = "card-blue" if t.get("popular") else "card-paper"
            tiers += f"""<div class="tier {cls}"{reveal('up')}>
  {'<span class="tier__badge">Most picked</span>' if t.get('popular') else ''}
  <h3 class="tier__n">{e(t['name'])}</h3>
  <p class="tier__best">{e(t['best'])}</p>
  <div class="tier__p"><b>{e(t['price'])}</b><span>{e(t['unit'])}</span></div>
  {f'<h4 class="tier__ih">What we include</h4><ul class="tier__l">{items}</ul>' if items else ''}
</div>"""
        units = ""
        if g.get("units"):
            rows = "".join(f"<tr><td>{e(n)}</td><td>{e(u)}</td></tr>" for n, u in g["units"])
            units = f"""<table class="unit-table"{reveal('up')}>
  <thead><tr><th>Items</th><th>Unit(s)</th></tr></thead><tbody>{rows}</tbody>
</table>"""
        cols = len(g["tiers"])
        groups += f"""<section class="pgroup">
  <div class="pgroup__h"{reveal('up')}>
    <h2 class="stack-head"><span class="l1">{e(g['title'])}</span><span class="l2">{e(g['title2'])}</span></h2>
    <span class="pill">{e(g['note'])}</span>
  </div>
  <div class="tiers" style="--cols:{cols}">{tiers}</div>
  {units}
</section>"""

    # The template's accordion ships an "Expanded Top" variant: row 1 starts open.
    faq_items = "".join(f"""<div class="acc{' is-open' if i == 0 else ''}" data-acc-item>
  <button class="acc__h" data-acc-head><span>{e(q)}</span><i class="acc__i"><span></span><span></span></i></button>
  <div class="acc__b" data-acc-body><p>{e(a)}</p></div>
</div>""" for i, (q, a) in enumerate(C.FAQ))

    body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>Rate card</div>
    <h1 class="h1" data-split data-split-stagger="0.012">Published rates.</h1>
    <p class="lead">{e(C.SITE['tagline'])}</p>
  </div>
</section>

<section class="section field"><div class="wrap">{groups}</div></section>

<section class="section faq">
  <div class="wrap faq__in">
    <div class="faq__l">
      {sec_title("Client questions", "faq", "Before you start with Only Good Lab.", center=False)}
      <div class="acc-group" data-accordion="single">{faq_items}</div>
    </div>
    <aside class="faq__r"{reveal('up')}>
      <img src="assets/img/faq.jpg" alt="" loading="lazy">
      <h4 class="h3">Need something custom?</h4>
      <p class="muted">Need something outside the box? We've got you.</p>
      <a class="btn btn--primary" href="tel:{e(C.SITE['phone_href'])}">{e(C.SITE['phone_display'])}{ARROW}</a>
    </aside>
  </div>
</section>
{cta_block(0)}"""
    return page("pricing.html", f"Pricing — {C.SITE['name']}",
                "Only Good Lab's published rate card: social media, ads, websites, video and brand work.",
                body, 0, "pricing.html")


# ============================================================ JOURNAL ======

def build_journal():
    cards = "".join(f"""<a class="jcard" href="journal/{e(j['slug'])}.html"{reveal('up', round(i*0.06,2))}>
  <div class="jcard__i"><img src="{e(j['image'])}" alt="" loading="lazy"></div>
  <div class="jcard__m"><span>{e(j['cat'])}</span><span>{e(j['read'])}</span></div>
  <h3 class="jcard__t">{e(j['title'])}</h3>
  <p class="muted">{e(j['excerpt'])}</p>
</a>""" for i, j in enumerate(C.JOURNAL))
    body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>Journal</div>
    <h1 class="h1" data-split data-split-stagger="0.012">Notes from the Lab.</h1>
    <p class="lead">Writing on branding, digital foundations and how we build.</p>
  </div>
</section>
<section class="section field"><div class="wrap"><div class="jgrid">{cards}</div></div></section>
{cta_block(0)}"""
    n = page("journal.html", f"Journal — {C.SITE['name']}",
             "Notes on branding, digital foundations and the work we build in the Lab.",
             body, 0, "journal.html")

    for i, j in enumerate(C.JOURNAL):
        nxt = C.JOURNAL[(i + 1) % len(C.JOURNAL)]
        post = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>{e(j['cat'])} &middot; {e(j['date'])} &middot; {e(j['read'])} read</div>
    <h1 class="h1" data-split data-split-stagger="0.012">{e(j['title'])}</h1>
    <p class="lead">{e(j['excerpt'])}</p>
  </div>
</section>
<div class="cs__hero"{reveal('fade')}><img src="../{e(j['image'])}" alt=""></div>
<section class="section field">
  <div class="wrap">
    <div class="prose"{reveal('up')}>
      <p><strong>PLACEHOLDER ARTICLE.</strong> This post keeps the template's topic so the
      article layout can be reviewed. Replace the body with real editorial before launch.</p>
      <h2>Why this matters</h2>
      <p>Only Good Lab is a digital creative studio focused on helping small and medium-sized
      businesses build strong foundations for growth. We specialise in branding, websites, and
      ongoing creative support, working as a long-term partner rather than a one-off vendor.</p>
      <blockquote>Good creative and digital work comes from clarity, structure, and care, not
      scale or spectacle.</blockquote>
      <h2>How we approach it</h2>
      <p>We do not aim to be everything to everyone. Instead, we focus on a small number of
      services and execute them with discipline and consistency.</p>
      <ul>
        <li>Discovery before any work starts</li>
        <li>A fixed number of revision rounds, agreed up front</li>
        <li>A clear timeline shared at onboarding</li>
      </ul>
      <p>Our work is built in the Lab, carefully, collaboratively, and with long-term clarity
      in mind.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="eyebrow" style="margin-bottom:22px">Read next</p>
    <div class="jgrid" style="--cols:1">
      <a class="jcard" href="{e(nxt['slug'])}.html">
        <div class="jcard__i" style="aspect-ratio:16/6"><img src="../{e(nxt['image'])}" alt="" loading="lazy"></div>
        <h3 class="jcard__t">{e(nxt['title'])}</h3>
        <p class="muted">{e(nxt['excerpt'])}</p>
      </a>
    </div>
  </div>
</section>
{cta_block(1)}"""
        page(f"journal/{j['slug']}.html", f"{j['title']} — {C.SITE['name']}",
             j["excerpt"], post, 1, "journal.html")
    return n


# ============================================================ CONTACT ======

def build_contact():
    K = C.CONTACT
    chans = ""
    for label, val, href in K["channels"]:
        inner = f"<span>{e(label)}</span><b>{e(val)}</b>"
        chans += (f'<a href="{e(href)}">{inner}</a>' if href else f"<div>{inner}</div>")
    svc = "".join(f"<option>{e(s)}</option>" for s in K["form_services"])
    bud = "".join(f"<option>{e(b)}</option>" for b in K["budgets"])
    body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>{e(K['eyebrow'])}</div>
    <h1 class="h1"><span data-split data-split-stagger="0.02">{e(K['h1_1'])}</span><br>
      <span data-split data-split-stagger="0.02" data-split-delay="0.12">{e(K['h1_2'])}</span></h1>
    <p class="lead">{e(K['body'])}</p>
  </div>
</section>

<section class="section field">
  <div class="wrap cgrid">
    <div{reveal('up')}>
      <div class="chan">{chans}</div>
      <p class="muted" style="margin-top:22px;font-size:16px">
        Operated by {e(C.SITE['entity'])} ({e(C.SITE['entity_no'])}).
      </p>
      <a class="btn btn--primary" style="margin-top:22px"
         href="https://wa.me/{e(C.SITE['whatsapp'])}" target="_blank" rel="noopener">WhatsApp us{ARROW}</a>
    </div>

    <form class="form"{reveal('up', 0.1)} onsubmit="return false">
      <div class="form__two">
        <div class="field-row"><label for="f-name">Your name</label><input id="f-name" required></div>
        <div class="field-row"><label for="f-co">Company</label><input id="f-co"></div>
      </div>
      <div class="form__two">
        <div class="field-row"><label for="f-mail">Email</label><input id="f-mail" type="email" required></div>
        <div class="field-row"><label for="f-tel">Phone</label><input id="f-tel" type="tel"></div>
      </div>
      <div class="form__two">
        <div class="field-row"><label for="f-svc">What do you need?</label><select id="f-svc">{svc}</select></div>
        <div class="field-row"><label for="f-bud">Budget</label><select id="f-bud">{bud}</select></div>
      </div>
      <div class="field-row"><label for="f-msg">Tell us about the project</label><textarea id="f-msg"></textarea></div>
      <button class="btn btn--primary" type="submit">Send enquiry{ARROW}</button>
      <p class="muted" style="font-size:14px">
        NOT CONNECTED &mdash; this form needs a handler (FormSubmit, HubSpot or SenseBeat) wiring up before launch.
      </p>
    </form>
  </div>
</section>"""
    return page("contact.html", f"Contact — {C.SITE['name']}", K["body"], body, 0, "contact.html")


# ============================================================== LEGAL ======

LEGAL_BODIES = {
    "privacy-policy": ("Privacy Policy", [
        ("Who we are", f"{C.SITE['name']} is a digital creative studio operated by {C.SITE['entity']} "
                       f"({C.SITE['entity_no']}), based in {C.SITE['location']}."),
        ("What we collect", "When you contact us we collect the name, email address, phone number and "
                            "project details you choose to give us. We do not collect payment details through this site."),
        ("How we use it", "To reply to your enquiry, to prepare a proposal, and to keep a record of work discussed."),
        ("Sharing", "We do not sell your data. We share it only with service providers who help us operate, "
                    "and only as far as they need it."),
        ("Your choices", f"Write to {C.SITE['email']} to ask what we hold, correct it, or have it deleted."),
    ]),
    "terms-of-service": ("Terms of Service", [
        ("Scope", "These terms cover use of this website. Project work is governed by the separate "
                  "proposal and quotation agreed with you."),
        ("Quotations", "Rates published on this site are indicative and current at the time of publication. "
                       "A binding figure is the one in your written quotation."),
        ("Revisions", "Each project includes a fixed number of revision rounds. Additional revisions can be "
                      "arranged and are quoted separately."),
        ("Advertising spend", "Ad spend is separate from management fees and is paid directly by the client "
                              "to the platform."),
        ("Intellectual property", "Ownership of delivered work transfers on final payment unless your "
                                  "agreement states otherwise."),
    ]),
    "disclaimer": ("Disclaimer", [
        ("General", "The content on this site is provided for general information about our services."),
        ("Results", "Any figures shown describe past engagements and are not a promise of comparable "
                    "results for other businesses."),
        ("External links", "We are not responsible for the content of sites we link to."),
        ("Portfolio", "Project imagery may include placeholder material while this site is in review."),
    ]),
}

def build_legal():
    for slug, (title, secs) in LEGAL_BODIES.items():
        blocks = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in secs)
        body = f"""<section class="phead">
  <div class="wrap">
    <div class="phead__tag"><span class="dot"></span>Legal</div>
    <h1 class="h1">{e(title)}</h1>
    <p class="lead">Last updated 29 September 2026.</p>
  </div>
</section>
<section class="section field">
  <div class="wrap"><div class="prose"{reveal('up')}>{blocks}
    <h2>Contact</h2>
    <p>Questions about this page: <a href="mailto:{e(C.SITE['email'])}">{e(C.SITE['email'])}</a>
       or {e(C.SITE['phone_display'])}.</p>
  </div></div>
</section>"""
        page(f"legal/{slug}.html", f"{title} — {C.SITE['name']}",
             f"{title} for {C.SITE['name']}.", body, 1)


def build_404():
    body = f"""<section class="nf field">
  <div class="wrap">
    <div class="nf__n">404</div>
    <h1 class="h2" style="margin-top:18px">This page is not in the Lab.</h1>
    <p class="lead muted" style="margin:14px auto 0;max-width:46ch">
      The link may be out of date, or the page may have moved.</p>
    <div class="cta__btns" style="margin-top:28px">
      <a class="btn btn--primary" href="index.html">Back to home{ARROW}</a>
      <a class="btn btn--ghost" href="contact.html">Contact us{ARROW}</a>
    </div>
  </div>
</section>"""
    return page("404.html", f"Page not found — {C.SITE['name']}",
                "The page you were looking for is not here.", body, 0)


def build_favicon():
    with open(os.path.join(ROOT, "assets/brand/ogl-mark.svg")) as f:
        svg = f.read()
    svg = svg.replace('fill="none"', 'fill="none" style="color:#0466C7"', 1)
    svg = svg.replace("<svg ", '<svg style="background:#04060C" ', 1)
    with open(os.path.join(ROOT, "assets/brand/favicon.svg"), "w") as f:
        f.write(svg)


# =============================================================== MAIN ======

def prune():
    """Delete generated pages this run no longer produces, so renaming or
    dropping a project cannot leave an orphan page being served."""
    gone = []
    for sub in ("", "work", "journal", "legal"):
        d = os.path.join(ROOT, sub) if sub else ROOT
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith(".html"):
                continue
            relp = f"{sub}/{f}" if sub else f
            if relp not in WRITTEN:
                os.remove(os.path.join(d, f))
                gone.append(relp)
    return gone


def main():
    build_favicon()
    built = [
        ("index.html", build_home()),
        ("about.html", build_about()),
        ("work.html", build_work()),
        ("pricing.html", build_pricing()),
        ("journal.html", build_journal()),
        ("contact.html", build_contact()),
        ("404.html", build_404()),
    ]
    build_legal()
    gone = prune()          # prune BEFORE counting, so the total is honest
    for name, size in built:
        print(f"  {name:22s} {size:>8,} bytes")
    extra = [p for p in ("work", "journal", "legal")
             for p in [os.path.join(ROOT, p)]]
    total = 0
    for d in extra:
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith(".html"):
                    total += 1
                    print(f"  {os.path.basename(d)+'/'+f:22s} "
                          f"{os.path.getsize(os.path.join(d,f)):>8,} bytes")
    if gone:
        print("\n  pruned stale pages: " + ", ".join(gone))
    print(f"\n{len(built)+total} pages written to {ROOT}")

    import runpy             # keep the /v1/ copy in step
    runpy.run_path(os.path.join(ROOT, "_three", "v1.py"), run_name="__main__")


if __name__ == "__main__":
    main()
