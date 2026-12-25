#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OGL v3: changing wordmark, scrapbook of work, tumbling words."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import data as D
from lib import *
S = Site("v3", "Only Good Lab", "", "#080b14")
S.fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Inter+Tight:ital,wght@0,400..600;1,400..600&family=Krona+One&family=League+Gothic&display=swap">'
T3 = "assets/three/"; M = T3 + "img/mock-"
C8 = ["#0b63e5", "#012852", "#cfe4ff", "#5aa9ff", "#a9d2ff", "#0356aa", "#008aff", "#05132f"]
def eb(t, cls=""): return f'<p class="eb {cls}">({t})</p>'
def ltr(t): return "".join("<i>%s</i>" % ("&nbsp;" if c == " " else c) for c in t)
def link(t, u, x=False): return f'<a class="go" href="{u}"{" target=_blank rel=noopener" if x else ""}><span>{ltr(t)}</span><b class="sr">{t}</b><svg viewBox="0 0 20 14"><path d="M0 7h18M12 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a>'
STRIPE = '<div class="stripe" aria-hidden="true">' + "".join(f'<i style="background:{c};flex:{f}"></i>' for c, f in zip(C8, (17, 8, 7, 21, 9, 6, 11, 21))) + "</div>"
UND = '<u aria-hidden="true">' + "".join(f'<i style="background:{c}"></i>' for c in (C8[0], C8[1], C8[3], C8[4], C8[6])) + "</u>"
ALL = D.WEB + D.BRAND
BY = {p["slug"]: p for p in ALL}
def cat(p): return p["client"] if p["type"] == "Website" else p["sector"]
def low(t): return t[0].lower() + t[1:]
def em(t, w, tag="em"): return e(t).replace(e(w), f"<{tag}>{e(w)}</{tag}>", 1)
MOCK = {"motosaka": "motosaka", "halfpastnine": "halfpastnine", "aksb": "aksb", "9ners": "9ners", "embun": "embun", "ambung": "ambung", "dins": "dins", "matchaaa": "matchaaa", "seriampuan": "seriampuan", "nelfar": "nelfar", "imagify": "imagify", "weekendcrumbs": "weekendcrumbs-hand"}
def cover(p): return f"{M}{MOCK[p['slug']]}.webp" if p["slug"] in MOCK else p["image"]
DOT = "".join
NAVL = [(t.lower(), u) for t, u in D.NAV]
CLIENTS = ["BÖN Estates", "Ciner8", "DP Fix", "EasyEat", "Health & Beyond", "Jal Yoga", "Klinik Len Seng", "Setia EcoHill Mall", "Perioq", "Pferd", "Moobo", "Redawn", "AUM", "AEON Style"]
def logos(): return f'<div class="mq" data-speed="50" aria-label="{D.IND_K}"><ul>{DOT(f"<li>{e(c)}</li>" for c in CLIENTS)}</ul></div>'
PILE = [(w, {"scroll-stopping.": "c1", "Lab.": "c2"}.get(w, "")) for w in (D.TAG + " " + D.H1A + " " + D.H1B).split()]
def ring(t, r=44, fs=9, id_="rg"): return f'<svg viewBox="0 0 120 120" class="ring"><path id="{id_}" d="M60 {60-r}a{r} {r} 0 1 1-.1 0" fill="none"/><text font-size="{fs}" textLength="{2*3.1416*r*.985:.0f}"><textPath href="#{id_}">{t}</textPath></text></svg>'
FL = "M44 38h32v5h-4v14l15 27a7 7 0 0 1-6 10H39a7 7 0 0 1-6-10l15-27V43h-4z"

def shell(body, cls=""):
    nl = DOT(f'<a class="tile" href="{{H}}{u}">{t}</a>' for t, u in NAVL[:4])
    mm = DOT(f'<a href="{{H}}{u}">{t}</a>' for t, u in NAVL)
    thumbs = DOT(f'<a href="{D.IG}" target="_blank" rel="noopener" aria-label="Instagram: {e(D.VIS[v]["caption"])}">{img(D.vis(v), "")}</a>' for v in ("ciner8-sharing", "easyeat-ready", "bon-merdeka", "dpfix-breathe"))
    fn = f'<i style="background:{C8[0]}"></i>', f'<i style="background:{C8[3]}"></i>', f'<i style="background:{C8[4]}"></i>', f'<i style="background:{C8[6]}"></i>', f'<i style="background:{C8[2]}"></i>'
    fnav = NAVL
    fl = DOT((fn[i - 1] if i else "") + f'<a href="{{H}}{u}">{t}</a>' for i, (t, u) in enumerate(fnav))
    words = " ".join(f'<span class="{c}">{w}</span>' for w, c in PILE)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav" data-nav><a class="tile mk" href="{{H}}index.html" aria-label="Only Good Lab home">{mark()}</a><nav aria-label="Main">{nl}<button class="tile res" aria-expanded="false" aria-controls="drop">journal <svg viewBox="0 0 10 6"><path d="m1 1 4 4 4-4" fill="none" stroke="currentColor"/></svg></button><a class="tile chat" href="{{H}}contact.html"><s></s><span>contact{UND}</span></a><button class="tile burger" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><i></i><i></i><i></i></button></nav></header>
<div class="drop" id="drop" inert><div class="drop-in"><a class="dc" href="{{H}}work/ambung.html">{img(M+"ambung.webp","")}<span>Ambung</span></a><a class="dc" href="{{H}}work/dins.html">{img(M+"dins.webp","")}<span>Din’s Smash Burgers</span></a><div class="dl"><a href="{{H}}journal.html">{low(D.READ)}</a><a href="{{H}}pricing.html">{low(D.PRICES)}</a><a href="{{H}}work.html">{low(D.ALLWORK)}</a></div></div></div>
<div class="menu" id="menu" inert><button class="menu-x" aria-label="Close menu"></button><nav aria-label="Menu">{mm}</nav><a class="ig" href="{D.IG}" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/></svg></a></div>
<main id="main" class="{cls}">{body}</main>
<footer class="foot" data-tone="dark"><div class="pile" aria-label="{" ".join(w for w,_ in PILE)}"><p aria-hidden="true">{words}</p></div><div class="fl-line">{link(low(D.BOOK),"{H}contact.html")}</div><nav class="fnav" aria-label="Footer">{fl}</nav>
<div class="fbig"><div class="finfo">{eb(low(D.OPEN))}<p>Kota Damansara, Selangor<br><a href="tel:+601115456770">+60 11-1545 6770</a><br><a href="mailto:hello@onlygoodlab.com">hello@onlygoodlab.com</a></p>{eb("instagram")}<div class="thumbs">{thumbs}</div></div>
<div class="made"><button class="disc" data-film="{{R}}{D.reel("bon-craftsmen")}" data-t="BÖN Estates, brand film" aria-label="Play a film we made">{ring("MADE IN THE LAB • MADE IN THE LAB • MADE IN THE LAB • ",46,8,"rd")}<svg class="tri" viewBox="0 0 20 20"><path d="M6 3.5v13l11-6.5z" fill="currentColor"/></svg></button><p>made in the lab</p></div></div>
<div class="legal"><span>{D.COPYR} {D.OPERATED}</span><span>{DOT(f'<a style="white-space:nowrap" href="{{H}}{u}">{t}</a>' for t, u in D.LEGAL_NAV)}</span></div></footer>
<a class="top" href="#main" aria-label="Back to top"><svg viewBox="0 0 16 16"><path d="M8 14V2M3 7l5-5 5 5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></a><div class="cur" aria-hidden="true"></div>
<dialog class="film"><button aria-label="Close the film"></button><video playsinline controls></video><p></p></dialog>'''

# ------------------------------------------------------------------ home
ICON = ["M12 2c5 0 8 4 8 9v19H4V11c0-5 3-9 8-9z", "M4 2h16v4l-5 10 5 10v4H4v-4l5-10L4 6z", "M5 2h14l3 5-3 5 3 4-3 5 3 4-3 5H5l-3-5 3-5-3-4 3-5-3-4z", "M4 6c0-3 16-3 16 0v5c0 2-2 3-2 5s2 3 2 5v5c0 3-16 3-16 0v-5c0-2 2-3 2-5s-2-3-2-5z", "M12 2l8 7-4 3 4 4-4 4 4 3-8 7-8-7 4-3-4-4 4-4-4-3z"]
IC = ["#5aa9ff", "#0b63e5", "#008aff", "#012852", "#0356aa"]
def scard(i, tag="li"):
    s = D.SERVICES[i]
    return f'<{tag} class="scard"><a href="{{H}}about.html#{s["key"]}"><svg class="ic" viewBox="0 0 24 32"><path d="{ICON[i]}" fill="{IC[i]}"/></svg><h3>{s["name"]}</h3><svg class="ar" viewBox="0 0 24 20"><path d="M0 10h22M13 1l9 9-9 9" fill="none" stroke="currentColor" stroke-width="2"/></svg><p>{e(" · ".join(s["items"]))}</p></a></{tag}>'
FEAT = [("motosaka", "ice", 1.5), ("weekendcrumbs", "ice", .7), ("ambung", "deep", 1), ("dins", "deep", 1.5), ("ciner8", "sky", .8), ("halfpastnine", "sky", 1.5), ("bon", "sky", .8)]
def fcard(s, bg, r):
    p = BY[s]
    return f'<a class="fc" data-bg="{bg}" href="{{H}}work/{s}.html"><h3>{e(p["title"])}</h3><div class="fi" style="aspect-ratio:{r}">{img(cover(p), p["title"])}</div><p><span class="eb">({e(cat(p))})</span><span class="vw">view <b><svg viewBox="0 0 12 12"><path d="M1 11 11 1M3 1h8v8" fill="none" stroke="currentColor" stroke-width="1.4"/></svg><svg viewBox="0 0 12 12"><path d="M1 11 11 1M3 1h8v8" fill="none" stroke="currentColor" stroke-width="1.4"/></svg></b></span></p></a>'
FLASH = [M+"halfpastnine.webp", D.vis("ciner8-sharing"), M+"dins.webp", D.vis("sehm-opening-1"), M+"ambung.webp", D.vis("easyeat-seconds"), M+"motosaka.webp", M+"weekendcrumbs-hand.webp"]
BOOKS = [(t, x, c, h) for (t, x), c, h in zip(D.BENEFITS, ("#012852", "#0b63e5", "#05132f", "#0356aa"), (462, 438, 468, 492))]
books = DOT(f'<div class="book{" on" if i==0 else ""}" style="--c:{c};--h:{h}px"><button aria-expanded="{"true" if i==0 else "false"}"><span>{t}</span><i>({i+1:02d})</i></button><div class="bt"><p>{e(x)}</p></div></div>' for i, (t, x, c, h) in enumerate(BOOKS))
SL = ["bon", "ciner8", "jalyoga", "setia-ecohill", "dpfix", "health-beyond"]
slides = DOT(f'<div class="sl{" on" if i==0 else ""}" aria-hidden="{"false" if i==0 else "true"}"><div class="si">{img(BY[s]["image"], BY[s]["title"])}</div><div class="st">{eb(e(BY[s]["sector"]))}<h3>{e(BY[s]["title"])}</h3><p>{e(BY[s]["caption"])}</p><a class="wavy" href="{{H}}work/{s}.html">{low(D.VIEWWORK)}</a><em>{D.kind(BY[s])}</em></div></div>' for i, s in enumerate(SL))
news = f'<section class="news-s" data-tone="dark"><div class="stars" aria-hidden="true"></div><div class="nl">{eb("newsletter")}<h2 class="big">{D.NEWS_H}</h2><p>{D.NEWS_P}</p></div><form class="nf" novalidate><label class="sr" for="em">Your email</label><input id="em" name="email" type="email" placeholder="email" autocomplete="email" required><button>submit <svg viewBox="0 0 20 14"><path d="M0 7h18M12 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><p role="status">{D.NEWS_S}</p></form></section>'
def pop(f): return f'<span class="pop">{img(f,"")}</span>'
HOW1, HOW2, HOW3 = [x.strip() + "." for x in D.A["how"].rstrip(".").split(". ")]
home = f'''<section class="hero" data-hero><h1>{D.H1A}<br>{D.H1B}</h1><p class="hr">We Are Your Digital <span class="melt" tabindex="0">{DOT(f"<i>{c}</i>" for c in "Agency")}<svg class="hop" viewBox="0 0 20 26"><path d="M10 1c5 8 8 12 8 16a8 8 0 0 1-16 0c0-4 3-8 8-16z" fill="#5aa9ff"/></svg></span></p><div class="wm" role="img" aria-label="only good lab"></div>{logos()}</section>
<section class="flash" data-tone="tile" aria-label="{D.WORK_K}">{DOT(f'<div class="{"on" if i==0 else ""}">{img(f,"",lazy=i>1)}</div>' for i,f in enumerate(FLASH))}</section>
<section class="feat" data-tone="tile" data-now="paper"><div class="faller" aria-hidden="true"><div>{ring("made in the Lab • made in the Lab • made in the Lab • ",50,9,"rf")}<svg viewBox="0 0 120 120"><path d="{FL}" fill="currentColor"/><circle cx="55" cy="80" r="3" fill="var(--bg)"/><circle cx="64" cy="73" r="2" fill="var(--bg)"/></svg></div></div>
{eb(low(D.WORK_K))}<h2><span class="type" aria-label="websites, visuals and video"><b>websites</b><i></i></span><br>made to stop the <em>scroll.</em></h2><div class="fg">{DOT(fcard(*f) for f in FEAT)}</div><p class="r">{link(low(D.ALLWORK),"{H}work.html")}</p></section>
<section class="serv" data-tone="tile">{eb(low(D.WHAT))}<h2>{em(low(D.WHAT_P),"consistency.")}</h2><div class="mq cards" data-speed="40" data-drag><ul>{DOT(scard(i) for i in range(3))}</ul></div><p class="r pad">{link(low(D.PLANS),"{H}pricing.html")}</p></section>
<section class="bel"><div class="wrap">{eb(low(D.A["who_title"]))}<h2 class="inl">{pop(D.vis("bon-connected"))}<em>clarity,</em> structure,<br>{pop(D.vis("ciner8-morning"))}and <em>care.</em></h2><div class="two"><div class="px">{img(T3+"img/bw-crew.webp","Three crew members lifting a roll of backdrop paper in a studio")}</div><div class="tx"><p>{D.CLARITY_P}</p>{link(low(D.HOW_BTN),"{H}about.html")}</div></div></div></section>
<section class="shelf-s"><div class="wrap sh"><div>{eb(low(D.WHY))}<h2>{em(low(D.WHY_H),"projects.")}</h2></div><div class="shelf">{books}</div><p class="r">{link(low(D.PRICES),"{H}pricing.html")}</p></div></section>
<section class="stmt"><div class="wrap"><div class="sbar">{eb(low(D.A["who_title"]))}{eb("Kota Damansara")}</div><h2>a creative<br><em>digital lab.</em></h2><div class="two s"><div class="px strip" data-swap>{DOT(img(f,"") for f in (M+"embun.webp", M+"seriampuan.webp", M+"nelfar.webp", M+"imagify.webp"))}</div><p class="wr">{D.A["who"]}</p></div><div class="three">{eb(low(D.A["how_title"]))}<p>{HOW1} {HOW2}</p><p>{HOW3}</p></div></div></section>
<section class="morph"><div class="wrap">{eb(low(D.CTA_K))}<h2>{em(low(D.CTA_H),"conversation.")}</h2><p>{D.CTA_P}</p><svg class="street" viewBox="0 0 1280 260" role="img" aria-label="A row of lab glass, one of them following your pointer"></svg><p class="hint"><span class="hd">← hover to move →</span><span class="hm">← drag to move →</span></p></div></section>
{news}
<section class="rev"><div class="wrap">{eb("visuals and video")}<div class="car" role="group" aria-label="Visuals and video"><button class="pv" aria-label="Previous"><svg viewBox="0 0 30 24"><path d="M30 12H2M13 1 2 12l11 11" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="sls">{slides}</div><button class="nx" aria-label="Next"><svg viewBox="0 0 30 24"><path d="M0 12h28M17 1l11 11-11 11" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div></div></section>'''
PRELO = f'<div class="pre" aria-hidden="true"><svg viewBox="0 0 200 200"><path class="l" style="--n:0;stroke:{C8[6]}" d="M30 60Q60 58 84 118"/><path class="l" style="--n:1;stroke:{C8[4]}" d="M92 40q34 2 34 44v36"/><path class="l" style="--n:2;stroke:{C8[2]}" d="M60 150h70"/><path class="l" style="--n:3;stroke:{C8[3]}" d="M150 70v60"/><path class="m" transform="translate(66 62) scale(1.15)" d="{MARKP}"/></svg></div>'
S.page("index.html", *D.meta("index.html"), PRELO + shell(home, "home"), "home-p", ("glyphs.js",))

# ------------------------------------------------------------------ blocks for inner pages
def faq(items, t="Quick,", s="clear answers."):
    q = DOT(f'<div class="q"><button aria-expanded="false"><i style="background:{C8[(0,3,6,5,4,1)[i%6]]}"></i><b>{e(a)}</b><s></s></button><div><p>{e(b)}</p></div></div>' for i, (a, b) in enumerate(items))
    return f'<section class="faq" id="faq"><div class="wrap"><h2 class="cond">{t}<em>{s}</em></h2><p class="faq-p">{D.FAQ_P}</p><div class="qs">{q}</div></div></section>'
CTA = f'<section class="cta" data-tone="dark"><div class="wrap"><h2>{D.H1A.lower().replace("brand","<mark>brand</mark>")}<br>made in the Lab.</h2><div class="cr"><p>{D.CTA_H} {D.CTA_P}</p>{link(low(D.BOOK),"{H}contact.html")}</div></div>{STRIPE}</section>'
def head(eyebrow, title, intro): return f'<section class="ph"><div class="wrap40">{eb(eyebrow,"line")}<h1 class="cond">{title}</h1><p class="ph-i">{intro}</p></div></section>'
WM = "".join(f'<li>{w}<i style="background:{C8[(0,3,6,5,4)[i]]}"></i></li>' for i, w in enumerate([D.PROCESS[0][0], *(x["name"] for x in D.SERVICES), D.PROCESS[2][0]]))
def page(path, body, cls=""): S.page(path, *D.meta(path), shell(body, cls))
# about
strip = DOT(f'<li>{img(f,"")}</li>' for f in (M+"weekendcrumbs-hand.webp", D.vis("ciner8-morning"), M+"seriampuan.webp", M+"halfpastnine.webp", D.vis("bon-merdeka"), M+"dins.webp", D.vis("dpfix-protect")))
steps = DOT(f"<div><h3>{e(t)}</h3><p>{e(x)}</p></div>" for t, x in D.PROCESS)
stats = DOT(f'<div><b>{n}</b><h3>{a}</h3></div>' for n, a in D.METRICS)
inds = DOT(f"<p><span>{e(a)}</span><b>{b}</b></p>" for a, b in D.IND)
sc = DOT(f'<div id="{D.SERVICES[i]["key"]}">{scard(i,"div")}<p>{e(D.SERVICES[i]["line"])}</p></div>' for i in range(3))
page("about.html", f'''<section class="ah"><div class="wrap">{eb(low(D.A["eyebrow"]))}<h1>a creative <em>digital lab.</em></h1>{STRIPE}</div></section>
<section class="ab" data-tone="dark"><h2 class="cond">Clarity, structure,<em>and care.</em></h2></section>
<section class="a2"><div class="wrap g">{eb(low(D.A["who_title"]))}<div><h2>{em(low(D.WHY_H),"projects.")}</h2><p>{D.A["intro"]}</p><p>{D.A["who"]}</p></div></div><div class="mq str" data-speed="45" data-drag><ul>{strip}</ul></div></section>
<section class="a3"><div class="wrap g">{eb(low(D.WHY))}<h2>{em(low(D.WHY_P),"discipline.")}</h2></div><div class="wrap"><ul class="stack">{DOT(f"<li>{w.lower()}</li>" for w, _ in D.BENEFITS)}</ul></div></section>
<section class="sv"><div class="wrap svg2"><div class="stk">{eb("services")}<h2>what we <em>do</em></h2><p>{D.WHAT_P}</p></div><div class="sc">{sc}</div></div></section>
<div class="mq words" data-speed="50" aria-hidden="true"><ul>{WM}</ul></div>
<section class="a4" data-tone="dark"><div class="wrap">{eb("cross-industry experience")}<h2>{em(low(D.IND_K),"worked")}</h2></div>{logos()}<div class="wrap ind"><h2>{em(low(D.IND_H),"working.")}</h2><p class="ind-p">{D.IND_P}</p><div class="inds">{inds}</div><h2 class="st-h">{em(low(D.STAT_H),"clarity.")}</h2><p class="ind-p">{D.GROWTH_P}</p><div class="stats">{stats}</div></div></section>
<section class="a5"><div class="wrap">{eb(low(D.A["how_title"]))}<h2>{em(low(D.A["pillars_body"]),"business.")}</h2><div class="tw"><p>{HOW1} {HOW2}</p><p>{HOW3}</p></div><p class="r">{link(low(D.BOOK),"{H}contact.html")}</p></div></section>
<section class="a6"><div class="wrap"><h2 class="cond">how {pop(T3+"img/bw-sketch.webp")} we work</h2><div class="steps">{steps}</div></div></section>{faq(D.FAQ)}{CTA}''', "in")
# work
def tag(p): return ("concept" if p.get("kind") == "concept" else "live") if p["type"] == "Website" else "social" if p["visuals"] else "video"
ORDER = ["motosaka", "ambung", "bon", "dins", "ciner8", "weekendcrumbs", "9ners", "easyeat", "matchaaa", "halfpastnine", "jalyoga", "embun", "setia-ecohill", "seriampuan", "dpfix", "aksb", "imagify", "health-beyond", "tatzmy", "klinik-len-seng", "chup", "nelfar", "folio", "tepung", "pferd", "reels"]
FB = ["#cfe4ff", "#0b63e5", "#a9d2ff", "#012852", "#e4e8ee", "#5aa9ff"]
def fit(s): return "" if s in MOCK else f' class="fit" style="--b:{FB[ORDER.index(s) % 6]}"'
g = DOT(f'<li data-f="{tag(BY[s])}"{fit(s)}><a href="{{H}}work/{s}.html">{img(cover(BY[s]), BY[s]["title"])}<span><b>{e(BY[s]["title"])}</b><i>({e(cat(BY[s]))})</i></span></a></li>' for s in ORDER)
KH = "M50 14a19 19 0 0 1 11 34l9 36H30l9-36a19 19 0 0 1 11-34z"
k = DOT(f'<li data-f="film"><button data-film="{{R}}{D.reel(v)}" data-t="{e(D.VID[v]["brand"])}, {e(D.VID[v]["caption"])}" aria-label="Watch {e(D.VID[v]["caption"])}"><div class="kh"><img src="{{R}}{D.poster(v)}" alt="" loading="lazy" width="720" height="1280"></div><span class="eb">({e(D.VID[v]["brand"])})</span></button></li>' for v in D.VID)
page("work.html", f'''{head(low(D.WORK_K),D.WORK_H,D.WORK_P)}
<section class="wk"><div class="wrap40"><div class="wbar"><button class="sq shuf" aria-label="Shuffle the work"><svg viewBox="0 0 20 16"><path d="M0 4h4c5 0 7 8 12 8h3M0 12h4c2 0 3-1 4-2M11 6c2-1 3-2 5-2h3M16 1l3 3-3 3M16 9l3 3-3 3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button><div class="fs" role="group" aria-label="Filter the work">{DOT(f'<button class="sq{" on" if f=="all" else ""}" data-go="{f}">{t}</button>' for f,t in (("all","all"),("live",low(D.LIVE_H)),("concept",low(D.CON_H)),("social","visuals"),("film","video")))}</div></div><ul class="grid">{g}{k}</ul></div></section>''', "in")
# cases
for i, s in enumerate(ORDER):
    p = BY[s]; nx = BY[ORDER[(i + 1) % len(ORDER)]]; web = p["type"] == "Website"
    if web:
        ph = [f"{T3}web/{s}-{n}.webp" for n in range(1, 6) if os.path.exists(os.path.join(ROOT, f"{T3}web/{s}-{n}.webp"))]
        pics = [f'<div class="cp" style="--r:1.6">{img(f, p["title"]+" website")}</div>' for f in [p["image"]] + ph]
        act = link("view live site", p["href"], True)
    else:
        pics = [f'<div class="cp" style="--r:{dim(D.vis(v))[0]/dim(D.vis(v))[1]:.3f}">{img(D.vis(v), D.VIS[v]["caption"])}</div>' for v in p["visuals"]] + [f'<button class="cp fv" style="--r:.5625" data-film="{{R}}{D.reel(v)}" data-t="{e(D.VID[v]["caption"])}" aria-label="Play {e(D.VID[v]["caption"])}">{clip(v, D.VID[v]["caption"])}<span>play with sound</span></button>' for v in p["videos"]]
        act = link(low(D.BOOK), "{H}contact.html")
    mt = DOT(f'{eb(a.lower())}<p>{e(b)}</p>' for a, b in D.facts(p))
    pic = "".join(pics)
    hs = [D.vis(v) for v in p.get("visuals", [])] + [D.poster(v) for v in p.get("videos", [])]
    hero = f'<section class="chero" data-tone="tile">{img(cover(p), p["title"], lazy=False)}</section>' if web else f'<section class="chero multi" data-tone="tile" style="--b:{FB[i % 6]}">{DOT(img(f, p["title"], lazy=False) for f in hs[:4])}</section>'
    S.page(f"work/{s}.html", f"{p['title']} — Only Good Lab", p["caption"], shell(f'''{hero}<section class="ph c"><div class="wrap40">{eb(low(D.kind(p)),"line")}<h1 class="cond">{e(p["title"])}</h1><p class="ph-i">{e(p["caption"])}</p></div><div class="wrap cg"><div class="meta">{mt}</div><div class="copy"><p>{D.line(p)}</p>{act}</div></div></section><section class="cps {"web" if web else "soc"}"><div class="wrap">{pic}</div></section><section class="nxt"><div class="wrap">{eb("next project")}<a href="{{H}}work/{nx["slug"]}.html" class="cond">{e(nx["title"])}</a></div></section>''', "in"))
# pricing
pr = ""
for n, q in enumerate(D.PRICING):
    ti = DOT(f'<div class="pt"><h3>{e(t["name"])}</h3><p class="pp">{e(t["price"])} <small>{e(t["unit"])}</small></p><p>{e(t["best"])}</p>{"<ul>"+DOT(f"<li>{e(x)}</li>" for x in t["items"])+"</ul>" if t["items"] else ""}</div>' for t in q["tiers"])
    u = ('<div class="units">' + DOT(f"<p><span>{e(a)}</span><b>{b}</b></p>" for a, b in D.UNITS) + "</div>") if q["key"] == "brand" else ""
    pr += f'<section class="prs" id="{q["key"]}" style="--c:{C8[(0,6,5,1,3)[n]]}"><div class="wrap"><div class="stk2">{eb(e(q["title"]))}<h2>{e(q["title"].lower())} <em>{e(q["title2"].lower())}</em></h2><p>{e(q["note"])}</p></div><div class="pts">{ti}{u}</div></div></section>'
page("pricing.html", head(low(D.RATE_K), D.RATE_H, D.TAG) + pr + faq(D.FAQ) + f'<section class="cus"><div class="wrap"><h2>{em(low(D.CUSTOM_H),"custom?")}</h2><p>{D.CUSTOM_P}</p>{link("whatsapp us",D.WA,True)}</div></section>' + CTA, "in")
# journal
nn = DOT(f'<li><a href="{{H}}journal/{n["slug"]}.html"><div>{img(f,"")}</div>{eb(n["kind"]+", "+n["read"])}<h2>{e(n["title"])}</h2><p>{e(n["intro"])}</p></a></li>' for n, f in zip(D.NOTES, (T3+"img/bw-sketch.webp", T3+"img/bw-wall.webp", T3+"img/bw-edit.webp")))
page("journal.html", head(low(D.JOUR_K), D.JOUR_H, D.JOUR_P) + f'<section class="nt"><div class="wrap40"><ul>{nn}</ul></div></section>' + news, "in")
for n in D.NOTES:
    page(f"journal/{n['slug']}.html", f'<section class="ph art"><div class="wrap40">{eb(n["kind"]+" · "+n["date"]+" · "+n["read"]+" read","line")}<h1 class="cond">{e(n["title"])}</h1></div><div class="wrap copy"><p class="lead">{e(n["intro"])}</p>{DOT(f"<h2>{e(a)}</h2><p>{e(b)}</p>" for a,b in n["body"])}{link(low(D.READ),"{H}journal.html")}</div></section>' + CTA, "in")
# contact
def acc(c, t, items): return f'<div class="q"><button aria-expanded="false"><i style="background:{c}"></i><b>{t}</b><s></s></button><div><ul>{DOT(f"<li>{x}</li>" for x in items)}</ul></div></div>'
opts = lambda n, xs: f'<div class="ops">{DOT(f"<label><input type={chr(34)}radio{chr(34)} name={chr(34)}{n}{chr(34)} value={chr(34)}{x}{chr(34)}><span>{x}</span></label>" for x in xs)}</div>'
BENCH = f'''<svg class="bench" viewBox="0 0 460 330" aria-hidden="true"><g stroke="#f3f4f6" stroke-width="1.4" stroke-linejoin="round"><path d="M270 0v44" fill="none"/><path d="M222 88a48 44 0 0 1 96 0z" fill="#0b63e5"/><path d="M262 88a8 8 0 0 0 16 0z" fill="#cfe4ff"/><rect x="24" y="66" width="150" height="12" fill="#0356aa"/><rect x="24" y="126" width="150" height="12" fill="#0356aa"/><rect x="38" y="30" width="16" height="36" fill="#5aa9ff"/><rect x="58" y="22" width="12" height="44" fill="#cfe4ff"/><rect x="74" y="36" width="20" height="30" fill="#008aff"/><path d="M120 34h20v4h-3v8l10 16a3 3 0 0 1-3 4h-28a3 3 0 0 1-3-4l10-16v-8h-3z" fill="#a9d2ff"/><rect x="40" y="98" width="50" height="28" fill="#012852"/><circle cx="120" cy="112" r="14" fill="#008aff"/><rect x="24" y="210" width="330" height="16" fill="#0b63e5"/><path d="M44 226h16l-6 92h-6zM318 226h16l-4 92h-6z" fill="#0356aa"/><rect x="86" y="226" width="120" height="56" fill="#012852"/><path d="M146 226v56M132 250h6M154 250h6" fill="none"/><path d="M92 150h34v6h-5v18l18 30a5 5 0 0 1-4 6H83a5 5 0 0 1-4-6l18-30v-18h-5z" fill="#cfe4ff"/><path d="M88 188h42l9 16a5 5 0 0 1-4 6H83a5 5 0 0 1-4-6z" fill="#008aff"/><rect x="164" y="160" width="86" height="50" rx="3" fill="#080b14"/><rect x="170" y="166" width="74" height="38" fill="#5aa9ff"/><path d="M280 178h34v32h-34zM314 184h8a7 7 0 0 1 0 16h-8" fill="#f3f4f6" fill-opacity=".9"/><path d="M380 318V250h44v68zM402 250c-30-8-34-40-26-58 14 8 24 24 26 42 0-22 8-40 24-52 8 22 2 60-24 68z" fill="#0356aa"/></g><path d="M0 319h460" stroke="#f3f4f6" stroke-opacity=".3"/></svg>'''
page("contact.html", f'''<section class="ct" data-tone="dark"><div class="wrap40">{eb(low(D.OPEN),"line")}<h1 class="cond">{D.CON_H1}</h1><p class="ph-i">{D.CON["body"]}</p></div><div class="wrap cgr"><div><div class="qs one">{acc(C8[3],"how we <em>work</em>",[x for _, x in D.PROCESS])}{acc(C8[0],"why choose <em>us</em>",[x for _, x in D.BENEFITS])}</div>{BENCH}</div>
<form class="steps-f" novalidate><div class="bar"><i class="on"></i><i></i><i></i><i></i></div>
<fieldset class="on"><legend class="sr">Your name</legend><div class="hv"><input name="first" placeholder="Your name" aria-label="Your name" autocomplete="name" required><input name="phone" type="tel" placeholder="Phone" aria-label="Phone" autocomplete="tel"></div><input name="business" placeholder="Company" aria-label="Company" autocomplete="organization" required></fieldset>
<fieldset><legend>What do you need?</legend>{opts("need",D.CON["form_services"])}</fieldset>
<fieldset><legend>Budget</legend>{opts("budget",D.CON["budgets"])}</fieldset>
<fieldset><legend>Tell us about the project</legend><textarea name="more" rows="5" aria-label="Tell us about the project"></textarea></fieldset>
<p class="err" role="alert"></p><div class="acts"><button type="button" class="bk" hidden>back</button><button type="submit" class="nx2"><span>next</span> →</button><button type="button" class="em" hidden>send by email</button></div><p class="fine">Nothing is stored here. The last step opens WhatsApp or your email app with your answers filled in.</p></form></div>
<div class="wrap">{eb("cross-industry experience")}<h2>{em(low(D.IND_K),"worked")}</h2></div>{logos()}</section>''', "in dk")
for kx, (t, b) in D.LEGAL.items():
    page(f"legal/{kx}.html", f'<section class="ph art"><div class="wrap40">{eb("legal","line")}<h1 class="cond">{t}</h1></div><div class="wrap copy"><p class="lead">{D.LEGAL_D}</p>{DOT(f"<h2>{e(a)}</h2><p>{e(x)}</p>" for a,x in b)}</div></section>', "in")
S.write()
