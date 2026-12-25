#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OGL v2: big statements, black and white film, blue footer."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import data as D
from lib import *
S = Site("v2", "Only Good Lab", "", "#ffffff")
S.fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,400..700;1,14..32,400..700&display=swap">'
T3 = "assets/three/"

# ---------------------------------------------------------------- badges that follow the pointer on the service rows
def ring(txt, r, size, fill, cls=""):
    i = abs(hash((txt, r))) % 99999
    return (f'<path id="r{i}" d="M150 {150-r}a{r} {r} 0 1 1-.1 0" fill="none"/>'
            f'<text font-size="{size}" font-weight="700" fill="{fill}" class="{cls}" textLength="{2*math.pi*r*.985:.0f}"><textPath href="#r{i}">{e(txt)}</textPath></text>')
def hexm(x, y, s, fill): return f'<path transform="translate({x} {y}) scale({s})" d="{MARKP}" fill="{fill}"/>'
BLUE, INK = "#1e90ff", "#04060C"
BADGES = {
 "branding": f'<svg viewBox="0 0 300 300"><circle cx="150" cy="150" r="146" fill="{INK}" stroke="{BLUE}" stroke-width="7"/><circle cx="150" cy="150" r="92" fill="{BLUE}"/>{ring("ONLY GOOD LAB • DIGITAL BRANDING • ", 110, 23, BLUE)}{hexm(98,92,1.78,INK)}</svg>',
 "websites": f'<svg viewBox="0 0 300 300"><rect x="8" y="42" width="284" height="216" rx="26" fill="{BLUE}" stroke="{INK}" stroke-width="8"/><path d="M8 92h284" stroke="{INK}" stroke-width="8"/><circle cx="40" cy="68" r="8" fill="{INK}"/><circle cx="66" cy="68" r="8" fill="{INK}"/><circle cx="92" cy="68" r="8" fill="{INK}"/><text x="150" y="168" font-size="66" font-weight="700" letter-spacing="-3" text-anchor="middle" fill="{INK}">MADE IN</text><text x="150" y="230" font-size="66" font-weight="700" letter-spacing="-3" text-anchor="middle" fill="#fff">THE LAB</text></svg>',
 "video": f'<svg viewBox="0 0 300 300"><g transform="rotate(-8 150 150)"><path d="M26 104h248v148a14 14 0 0 1-14 14H40a14 14 0 0 1-14-14z" fill="{INK}" stroke="{BLUE}" stroke-width="7"/><path d="m24 98 244-50 8 40L32 138z" fill="{BLUE}" stroke="{INK}" stroke-width="7"/><path d="m66 90 34 32 30-7-34-31zM128 77l34 32 30-7-34-31zM190 64l34 32 30-7-34-31z" fill="{INK}"/>{hexm(112,140,1.32,"#fff")}</g></svg>',
 "social": f'<svg viewBox="0 0 300 300"><path d="M150 4 272 74v140l-122 70L28 214V74z" fill="{INK}" stroke="{BLUE}" stroke-width="7"/><path d="M82 92h136a18 18 0 0 1 18 18v66a18 18 0 0 1-18 18h-52l-34 34v-34H82a18 18 0 0 1-18-18v-66a18 18 0 0 1 18-18z" fill="{BLUE}"/><path d="M150 178c-46-28-40-62-17-62 10 0 15 8 17 13 2-5 7-13 17-13 23 0 29 34-17 62z" fill="{INK}"/></svg>',
 "ads": f'<svg viewBox="0 0 300 300"><path d="{"".join(("M" if i==0 else "L")+f"{150+(146 if i%2==0 else 124)*math.cos(i*math.pi/18):.1f} {150+(146 if i%2==0 else 124)*math.sin(i*math.pi/18):.1f}" for i in range(36))}Z" fill="{BLUE}" stroke="{INK}" stroke-width="5"/><circle cx="150" cy="150" r="94" fill="{INK}"/><path d="M92 190l38-42 28 24 50-62" fill="none" stroke="{BLUE}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/><path d="M176 102h36v36" fill="none" stroke="{BLUE}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/></svg>',
}
# footer drawing: two people tending the OGL mark in a flask
FLASK = f'''<svg viewBox="0 0 240 230" class="lab" aria-hidden="true"><g fill="{INK}"><path d="M94 40h52v9h-6v46l44 88a17 17 0 0 1-15 25H71a17 17 0 0 1-15-25l44-88V49h-6z"/><path d="M0 218h240v7H0z"/>
<path d="M22 80c-9 0-16-8-15-17 1-10 9-16 18-15 9 0 15 8 15 16 0 5-2 9-5 12l9 8 34 8c6 1 9 5 8 9s-5 6-10 5l-32-6-3 26c-1 9 2 17 4 26l8 66H36l-10-50-5 50H4l3-72c-3-24-4-44 5-58 3-4 6-6 10-8z"/>
<path d="M218 80c9 0 16-8 15-17-1-10-9-16-18-15-9 0-15 8-15 16 0 5 2 9 5 12l-9 8-34 8c-6 1-9 5-8 9s5 6 10 5l32-6 3 26c1 9-2 17-4 26l-8 66h17l10-50 5 50h17l-3-72c3-24 4-44-5-58-3-4-6-6-10-8z"/></g>
{hexm(97,122,.8,"#1e90ff")}<g stroke="{INK}" stroke-width="5" stroke-linecap="round"><path d="M120 28V8M98 30 86 14M142 30l12-16M78 40 60 30M162 40l18-10"/></g></svg>'''

OPER = D.OPERATED.replace("(1302160-T)", '<span style="white-space:nowrap">(1302160-T)</span>')
NAV = [(t, "{H}" + u) for t, u in D.NAV]
SOC = [("Whatsapp", D.WA, 1), ("Instagram", D.IG, 1), ("Email", f"mailto:{D.S['email']}", 0)]
def shell(body, cls=""):
    links = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV[1:-1])
    m = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV)
    smap = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV); leg = "".join(f'<a href="{{H}}{u}">{t}</a>' for t, u in D.LEGAL_NAV)
    soc = "".join('<a href="%s"%s>%s</a>' % (u, ' target="_blank" rel="noopener"' if x else "", t) for t, u, x in SOC)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav"><a class="logo" href="{{H}}index.html">Only Good Lab</a><nav aria-label="Main">{links}</nav><a class="nav-lab" href="{{H}}contact.html">Contact</a><button class="burger" aria-expanded="false" aria-controls="menu">Menu</button></header>
<div class="menu" id="menu" aria-hidden="true" inert><div class="menu-top"><b>Only Good Lab</b><button class="menu-x" aria-label="Close menu"><svg viewBox="0 0 24 24"><path d="M4 4l16 16M20 4 4 20" stroke="currentColor" stroke-width="2"/></svg></button></div><nav aria-label="Menu">{m}</nav><p class="menu-mark" aria-hidden="true">OGL</p></div>
<main id="main" class="{cls}">{body}</main>
<footer class="foot"><div class="foot-in"><div class="foot-top"><div class="foot-cols">
<div><h2>Sitemap</h2>{smap}</div><div><h2>Legal</h2>{leg}</div><div><h2>Elsewhere</h2>{soc}</div></div>
<form class="news" novalidate><label for="nl">{D.NEWS_H}</label><p class="news-p">{D.NEWS_P}</p><div><input id="nl" type="email" name="email" placeholder="you@email.com" autocomplete="email" required><button aria-label="Write to us from this address">→</button></div><p class="news-msg" role="status">{D.NEWS_S}</p></form></div>
<div class="foot-bot"><p class="foot-word" aria-label="Only Good Lab"><span>ONLY GOOD</span><span>LAB</span></p><div class="foot-side">{FLASK}<p class="cpy">{D.AGENCY}<br>{D.COPYR}</p></div></div></div></footer>'''
def state(txt, tag="p", cls=""): return f'<{tag} class="state {cls}" data-redact>{txt}</{tag}>'
def btn(t, u, ext=False): return f'<a class="btn" href="{u}"{" target=_blank rel=noopener" if ext else ""}><span>{t}</span></a>'
def page(path, body, cls=""): S.page(path, *D.meta(path), shell(body), cls)
def headline(k, h, p): return f'<section class="wl hd"><p class="case-c">{k}</p>{state(h, "h1", "big")}<p class="wl-p">{e(p)}</p></section>'
def sec(h, p, body, id_=""): return f'<section class="lsec"{f" id={id_}" if id_ else ""}><div class="lhead"><h2>{e(h)}</h2>{f"<p>{e(p)}</p>" if p else ""}</div><div class="lbody">{body}</div></section>'
CTA = f'<section class="contact" id="contact">{state(D.CTA_H + " " + D.CTA_P, "p", "big")}{btn(D.BOOK, "{H}contact.html")}</section>'
def faqs(h, p): return f'<section class="faq"><h2>{h}</h2>{f"<p class=faq-p>{p}</p>" if p else ""}{"".join(f"<details><summary><span>{e(q)}</span><i></i></summary><div><p>{e(a)}</p></div></details>" for q, a in D.FAQ)}</section>'
journal = "".join(f'<li><a href="{{H}}journal/{n["slug"]}.html"><i>{i:02d}</i><h3>{e(n["title"])}</h3><p><span class="kind">{n["kind"]}</span><span>{n["read"]}</span></p></a></li>' for i, n in enumerate(D.NOTES, 1))

FEATURE = [(k, D.WEBBY[k]["title"] if k in D.WEBBY else D.BRANDBY[k]["title"]) for k in ("matchaaa", "bon", "ambung")]
PORTRAIT = {"matchaaa": T3 + "img/p-matchaaa.webp", "ambung": T3 + "img/p-ambung.webp", "bon": "assets/img/visuals/bon-connected.webp"}
def P(k): return D.WEBBY.get(k) or D.BRANDBY[k]
BD = {"creative": "branding", "digital": "websites", "ongoing": "social"}
rows = "".join(f'<a class="srow" href="{{H}}about.html#{s["key"]}" data-badge="{s["key"]}"><h3>{s["name"]}</h3></a>' for s in D.SERVICES)
badges = "".join(f'<div class="badge" data-b="{k}">{BADGES[v]}</div>' for k, v in BD.items())
cards = "".join(f'<a class="card" href="{{H}}work/{k}.html"><div class="card-img">{img(PORTRAIT[k], t)}</div><div class="card-t"><h3><span>{e(t)}</span></h3><p>{e(D.kind(P(k)))}</p></div></a>' for k, t in FEATURE)
SL = [("ciner8-sharing", "Ciner8"), ("easyeat-ready", "EasyEat"), ("bon-merdeka", "BÖN Estates"), ("dpfix-breathe", "DP Fix"), ("jalyoga-1111", "Jal Yoga"), ("hb-burnout", "Health & Beyond"), ("kls-ultrasound", "Klinik Len Seng")]
slides = "".join(f'<figure class="slide{" on" if i==0 else ""}" data-t="{e(t)}" data-c="{e(D.VIS[s]["caption"])}">{img(D.vis(s), t)}</figure>' for i, (s, t) in enumerate(SL))
wc = D.WEBBY["weekendcrumbs"]
home = f'''<section class="hero"><video class="hero-v" autoplay muted loop playsinline poster="{{R}}{T3}img/v2-hero.webp" aria-hidden="true"><source src="{{R}}{T3}v2-hero-m.mp4" type="video/mp4" media="(max-width:767px)"><source src="{{R}}{T3}v2-hero.mp4" type="video/mp4"></video><div class="hero-t"><h1>{D.H1A} {D.H1B}</h1><p>{D.TAG}</p></div></section>
<section class="about" id="about">{state(D.CLARITY_P)}
<div class="about-g"><div class="about-img">{img(T3+"img/bw-laser.webp","Sparks flying from a cutting tool in a dark workshop")}<span class="about-mark" aria-hidden="true">{mark()}<b>OGL</b></span></div><div class="about-t"><p>{D.GROWTH_P}</p>{btn(D.HOW_BTN,"{H}about.html")}</div></div></section>
<section class="services" id="services"><h2 class="sr">{D.WHAT}</h2>{state(D.WHAT_P + " " + D.SERVICES[0]["line"])}<div class="srows">{rows}</div>{badges}</section>
<section class="work"><h2 class="sr">{D.WORK_K}</h2><div class="cards">{cards}</div><p class="more"><a href="{{H}}work.html">{D.ALLWORK} →</a></p></section>
<section class="posts"><h2>{D.JOUR_HOME}</h2><ol>{journal}</ol><p class="more"><a href="{{H}}journal.html">{D.READ} →</a></p></section>
<section class="agenda">{state(D.A["how"],"p","pad")}
<div class="band"><div class="band-bg">{img(T3+"img/bw-crew.webp","")}</div><div class="band-pic"><div class="band-in">{img(T3+"img/p-weekendcrumbs.webp","The Weekend Crumbs bakery website on a phone")}</div></div><div class="band-l"><p>{wc["client"]}</p><h3>{wc["title"]}</h3></div><p class="band-r">{e(wc["caption"])}</p><a class="band-a" href="{wc["href"]}" target="_blank" rel="noopener">View live</a></div></section>
<section class="art"><div class="art-l"><div class="slides" tabindex="0" role="group" aria-label="Visuals">{slides}</div><div class="dots" aria-hidden="true">{"".join(f'<i{" class=on" if i==0 else ""}></i>' for i in range(len(SL)))}</div><div class="art-c"><h3>{SL[0][1]}</h3><div class="pn"><button class="prev" disabled>Prev</button><button class="next">Next</button></div><p>{e(D.VIS[SL[0][0]]["caption"])}</p></div></div>
<div class="art-r">{state(e(D.VIS_H + " " + D.VIS_P))}</div></section>
{CTA}'''
S.page("index.html", *D.meta("index.html"), shell(home, "home"), "p-home")

# ---------------------------------------------------------------- about
def ul(xs): return '<ul class="plain">' + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
def pairs(xs): return "".join(f"<h3>{e(a)}</h3><p>{e(b)}</p>" for a, b in xs)
page("about.html", headline(D.A["eyebrow"], D.A["h1"], D.A["intro"])
  + sec(D.A["who_title"], "", f'<p>{D.A["who"]}</p>') + sec(D.A["how_title"], D.A["pillars_body"], f'<p>{D.A["how"]}</p>' + pairs(D.PROCESS))
  + "".join(sec(s["name"], s["line"], ul(s["items"]), s["key"]) for s in D.SERVICES)
  + sec(D.WHY_H, D.WHY_P, pairs(D.BENEFITS))
  + sec(D.STAT_H, D.GROWTH_P, '<dl class="units big">' + "".join(f"<div><dt>{a}</dt><dd>{n}</dd></div>" for n, a in D.METRICS) + "</dl>")
  + sec(D.IND_H, D.IND_P, '<dl class="units">' + "".join(f"<div><dt>{e(a)}</dt><dd>{b}</dd></div>" for a, b in D.IND) + "</dl>") + CTA)

# ---------------------------------------------------------------- work list
ALL = [P(a) for a in ("matchaaa","bon","ambung","ciner8","weekendcrumbs","motosaka","jalyoga","dins","easyeat","9ners","halfpastnine","setia-ecohill","nelfar","dpfix","embun","aksb","pferd","chup","health-beyond","tatzmy","seriampuan","klinik-len-seng","imagify","folio","tepung","reels")]
INDENT = [0, 26, 60, 0, 8, 34, 2, 44, 12, 52, 0, 18, 30, 6, 56, 14, 40, 0, 10, 48, 22, 4, 36, 16, 58, 0]
li = "".join(f'<li style="--in:{INDENT[i]}"><a href="{{H}}work/{p["slug"]}.html"><i>{i+1:02d}</i><h2>{e(p["title"])}</h2><span>{D.kind(p)}</span></a></li>' for i, p in enumerate(ALL))
page("work.html", headline(D.WORK_K, D.WORK_H, D.WORK_P) + f'<section class="wls"><ol class="wlist">{li}</ol></section>')

# ---------------------------------------------------------------- project pages
for i, p in enumerate(ALL):
    nx = ALL[(i + 1) % len(ALL)]
    if p["type"] == "Website":
        media = [img(p["image"], f"{p['title']} website, opening screen", lazy=False)]
        for k in range(1, 6):
            f = f"{T3}web/{p['slug']}-{k}.webp"
            if os.path.exists(os.path.join(ROOT, f)): media.append(img(f, f"{p['title']} website, further down the page"))
        act = btn("View live site", p["href"], True)
    else:
        media = [img(D.vis(v), f"{p['title']}: {D.VIS[v]['caption']}") for v in p["visuals"]]
        media += [f'<div class="film">{clip(v, D.VID[v]["caption"])}<button data-film="{{R}}{D.reel(v)}" aria-label="Play {e(D.VID[v]["caption"])} with sound">Play with sound</button></div>' for v in p["videos"]]
        act = btn(D.BOOK, "{H}contact.html")
    fig = "".join(f'<figure>{m}</figure>' for m in media); fx = "".join(f"<div><dt>{a}</dt><dd>{e(b)}</dd></div>" for a, b in D.facts(p))
    S.page(f"work/{p['slug']}.html", f"{p['title']} — Only Good Lab", p["caption"],
      shell(f'<section class="case"><a class="back" href="{{H}}work.html">← Work</a><p class="case-c">{D.kind(p)}</p><h1>{e(p["title"])}</h1><p class="case-p">{e(p["caption"])}</p><dl class="fx">{fx}</dl><p class="case-l">{D.line(p)}</p>{act}</section><section class="case-m {"wide" if p["type"]=="Website" else "tall"}">{fig}</section><section class="case-n"><p>Next project</p><a href="{{H}}work/{nx["slug"]}.html">{e(nx["title"])} →</a></section>'))

# ---------------------------------------------------------------- journal
page("journal.html", headline(D.JOUR_K, D.JOUR_H, D.JOUR_P) + f'<section class="posts in"><h2 class="sr">{D.JOUR_K}</h2><ol>{journal}</ol></section>' + CTA)
for n in D.NOTES:
    b = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in n["body"])
    page(f"journal/{n['slug']}.html", f'<article class="note"><a class="back" href="{{H}}journal.html">← {D.JOUR_K}</a><p class="case-c">{n["kind"]} · {n["date"]} · {n["read"]} read</p><h1>{e(n["title"])}</h1><p class="lead">{e(n["intro"])}</p>{b}{btn(D.BOOK,"{H}contact.html")}</article>')

# ---------------------------------------------------------------- pricing
blocks = ""
for g in D.PRICING:
    tiers = "".join(f'<li><b>{e(t["name"])}</b><span>{e(t["price"])} <small>{e(t["unit"])}</small></span><p>{e(t["best"])}</p>{"<ul>"+"".join(f"<li>{e(x)}</li>" for x in t["items"])+"</ul>" if t["items"] else ""}</li>' for t in g["tiers"])
    units = ('<dl class="units">' + "".join(f"<div><dt>{e(a)}</dt><dd>{b}</dd></div>" for a, b in D.UNITS) + "</dl>") if g["key"] == "brand" else ""
    blocks += sec(f'{g["title"]} {g["title2"]}', g["note"], f'<ul class="tiers">{tiers}</ul>{units}', g["key"])
page("pricing.html", headline(D.RATE_K, D.RATE_H, D.TAG) + blocks + faqs(D.FAQ_H, D.FAQ_P) + sec(D.CUSTOM_H, D.CUSTOM_P, btn("WhatsApp us", D.WA, True)) + CTA)

# ---------------------------------------------------------------- contact + legal
rowsC = [("WhatsApp us", D.WA, 1), ("Phone", "tel:+601115456770", 0), ("Email", f"mailto:{D.S['email']}", 0), (D.PRICES, "{H}pricing.html", 0)]
cl = "".join('<li><a href="%s"%s><span>%s</span><i>→</i></a></li>' % (u, ' target="_blank" rel="noopener"' if x else "", t) for t, u, x in rowsC)
page("contact.html", f'<section class="ct"><h1>{D.CON_H1}</h1><p class="wl-p">{D.CON["body"]}</p><p class="case-c">{D.OPEN}</p><ul>{cl}</ul><p class="ct-d">{D.S["phone"]}<br>{D.S["email"]}<br>{D.S["location"]}<br>{OPER}</p></section>')
for k, (t, b) in D.LEGAL.items():
    page(f"legal/{k}.html", f'<article class="note"><p class="case-c">Legal</p><h1>{t}</h1><p class="lead">{D.LEGAL_D}</p>{"".join(f"<h2>{e(h)}</h2><p>{e(x)}</p>" for h, x in b)}</article>')
S.write()
