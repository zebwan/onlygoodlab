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

NAV = [("About", "{H}index.html#about"), ("Services", "{H}index.html#services"), ("Work", "{H}work.html"), ("Notes", "{H}notes.html")]
def shell(body, cls=""):
    links = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV)
    m = "".join(f'<a href="{u}">{t}</a>' for t, u in NAV + [("Pricing", "{H}lab.html"), ("Contact", "{H}contact.html")])
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav"><a class="logo" href="{{H}}index.html">Only Good Lab</a><nav aria-label="Main">{links}</nav><a class="nav-lab" href="{{H}}lab.html">Lab</a><button class="burger" aria-expanded="false" aria-controls="menu">Menu</button></header>
<div class="menu" id="menu" aria-hidden="true" inert><div class="menu-top"><b>Only Good Lab</b><button class="menu-x" aria-label="Close menu"><svg viewBox="0 0 24 24"><path d="M4 4l16 16M20 4 4 20" stroke="currentColor" stroke-width="2"/></svg></button></div><nav aria-label="Menu">{m}</nav><p class="menu-mark" aria-hidden="true">OGL</p></div>
<main id="main" class="{cls}">{body}</main>
<footer class="foot"><div class="foot-in"><div class="foot-top"><div class="foot-cols">
<div><h2>Agency</h2><a href="{{H}}index.html#services">Services</a><a href="{{H}}work.html">Work</a><a href="{{H}}contact.html">Contact</a></div>
<div><h2>Lab</h2><a href="{{H}}notes.html">Notes</a><a href="{{H}}lab.html">Pricing</a><a href="{{H}}privacy.html">Privacy</a><a href="{{H}}terms.html">Terms</a></div>
<div><h2>Social</h2><a href="{D.IG}" target="_blank" rel="noopener">Instagram</a><a href="{D.WA}" target="_blank" rel="noopener">WhatsApp</a><a href="mailto:{D.S['email']}">Email</a></div></div>
<form class="news" novalidate><label for="nl">Get our notes</label><div><input id="nl" type="email" name="email" placeholder="you@email.com" autocomplete="email" required><button aria-label="Write to us from this address">→</button></div><p class="news-msg" role="status"></p></form></div>
<div class="foot-bot"><p class="foot-word" aria-label="Only Good Lab"><span>ONLY GOOD</span><span>LAB</span></p><div class="foot-side">{FLASK}<p>© 2026 Only Good Lab</p></div></div></div></footer>'''
def state(txt, tag="p", cls=""): return f'<{tag} class="state {cls}" data-redact>{txt}</{tag}>'
def btn(t, u, ext=False): return f'<a class="btn" href="{u}"{" target=_blank rel=noopener" if ext else ""}><span>{t}</span></a>'
def shot(p, *a, **k): return img(p, *a, **k)

FEATURE = [("matchaaa", D.WEBBY["matchaaa"]["title"], "Website"), ("bon", "BÖN Estates", "Social & video"), ("ambung", "Ambung", "Website")]
PORTRAIT = {"matchaaa": T3 + "img/p-matchaaa.webp", "ambung": T3 + "img/p-ambung.webp", "bon": "assets/img/visuals/bon-connected.webp"}
rows = "".join(f'<a class="srow" href="{{H}}lab.html#{s["key"]}" data-badge="{s["key"]}"><h3>{s["name"]}</h3></a>' for s in D.SERVICES)
badges = "".join(f'<div class="badge" data-b="{k}">{v}</div>' for k, v in BADGES.items())
cards = "".join(f'<a class="card" href="{{H}}work/{k}.html"><div class="card-img">{shot(PORTRAIT[k], t)}</div><div class="card-t"><h3><span>{e(t)}</span></h3><p>{e(c)}</p></div></a>' for k, t, c in FEATURE)
notes = "".join(f'<li><a href="{{H}}notes/{n["slug"]}.html"><i>{i:02d}</i><h3>{e(n["title"])}</h3><p><span class="kind">{n["kind"]}</span><span>{n["read"]}</span></p></a></li>' for i, n in enumerate(D.NOTES, 1))
SL = [("ciner8-sharing", "Ciner8"), ("easyeat-ready", "EasyEat"), ("bon-merdeka", "BÖN Estates"), ("dpfix-breathe", "DP Fix"), ("jalyoga-1111", "Jal Yoga"), ("hb-burnout", "Health & Beyond"), ("kls-ultrasound", "Klinik Len Seng")]
slides = "".join(f'<figure class="slide{" on" if i==0 else ""}" data-t="{e(t)}" data-c="{e(D.VIS[s]["caption"])}">{shot(D.vis(s), t)}</figure>' for i, (s, t) in enumerate(SL))
home = f'''<section class="hero"><video class="hero-v" autoplay muted loop playsinline poster="{{R}}{T3}img/v2-hero.webp" aria-hidden="true"><source src="{{R}}{T3}v2-hero-m.mp4" type="video/mp4" media="(max-width:767px)"><source src="{{R}}{T3}v2-hero.mp4" type="video/mp4"></video><div class="hero-t"><h1>Only Good Lab</h1><p>Your digital agency, <em>Good from the start</em></p></div></section>
<section class="about" id="about">{state("Only Good Lab is a digital creative studio in Kota Damansara, started in 2025. We bring branding, websites, video and social media under one roof, so your business looks and sounds like itself everywhere.")}
<div class="about-g"><div class="about-img">{shot(T3+"img/bw-laser.webp","Sparks flying from a cutting tool in a dark workshop")}<span class="about-mark" aria-hidden="true">{mark()}<b>OGL</b></span></div><div class="about-t"><p>We work with small and medium-sized businesses as a long-term partner. That means building the foundation first, then the content that keeps it moving, with clarity, structure and care instead of scale or spectacle.</p>{btn("See how we work","{H}lab.html")}</div></div></section>
<section class="services" id="services">{state("Good creative work comes from clarity. Every project begins with a discovery session, where we learn the business before we design anything. From there we build a solid brand and a digital home, then keep both of them growing with content people want to stop for.")}<div class="srows">{rows}</div>{badges}</section>
<section class="work"><h2 class="sr">Selected work</h2><div class="cards">{cards}</div><p class="more"><a href="{{H}}work.html">All projects →</a></p></section>
<section class="posts"><h2>Latest notes</h2><ol>{notes}</ol><p class="more"><a href="{{H}}notes.html">Notes →</a></p></section>
<section class="agenda">{state("<b>Concept work</b> is how we keep learning between client projects. We pick a business we would love to meet, a bakery, a burger shop, a skincare store, and build it a complete website. Some of our favourite ideas started here.","p","pad")}
<div class="band"><div class="band-bg">{shot(T3+"img/bw-crew.webp","")}</div><div class="band-pic"><div class="band-in">{shot(T3+"img/p-weekendcrumbs.webp","The Weekend Crumbs bakery website on a phone")}</div></div><div class="band-l"><p>Bakery concept</p><h3>Weekend Crumbs</h3></div><p class="band-r">{e(D.WEBBY["weekendcrumbs"]["caption"])}</p><a class="band-a" href="{{H}}work/weekendcrumbs.html">See the project</a></div></section>
<section class="art"><div class="art-l"><div class="slides" tabindex="0" role="group" aria-label="Social visuals">{slides}</div><div class="dots" aria-hidden="true">{"".join(f'<i{" class=on" if i==0 else ""}></i>' for i in range(len(SL)))}</div><div class="art-c"><h3>{SL[0][1]}</h3><div class="pn"><button class="prev" disabled>Prev</button><button class="next">Next</button></div><p>{e(D.VIS[SL[0][0]]["caption"])}</p></div></div>
<div class="art-r">{state("Social visuals are where a brand shows up most often. We plan the month, write the captions and design every post, so the feed feels like one voice: festive greetings, product launches, awareness posts and the everyday ones in between.")}</div></section>
<section class="contact" id="contact">{state("You bring the story and we'll make sure it's scroll-stopping. If you have something you'd like to build, we'd love to hear about it.","p","big")}{btn("Get in touch","{H}contact.html")}</section>'''
S.page("index.html", "Only Good Lab | Digital agency in Kota Damansara", D.S["description"], shell(home, "home"), "p-home")

# ---------------------------------------------------------------- work list
ALL = [("matchaaa",), ("bon",), ("ambung",), ("ciner8",), ("weekendcrumbs",), ("motosaka",), ("jalyoga",), ("dins",), ("easyeat",), ("9ners",), ("halfpastnine",), ("setia-ecohill",), ("nelfar",), ("dpfix",), ("embun",), ("aksb",), ("pferd",), ("chup",), ("health-beyond",), ("tatzmy",), ("seriampuan",), ("klinik-len-seng",), ("imagify",), ("folio",), ("tepung",), ("reels",)]
ALL = [D.WEBBY.get(a[0]) or D.BRANDBY[a[0]] for a in ALL]
def cat(p): return ("Website concept" if p["kind"] == "concept" else "Website") if p["type"] == "Website" else p["type"]
IND = [0, 26, 60, 0, 8, 34, 2, 44, 12, 52, 0, 18, 30, 6, 56, 14, 40, 0, 10, 48, 22, 4, 36, 16, 58, 0]
li = "".join(f'<li style="--in:{IND[i]}"><a href="{{H}}work/{p["slug"]}.html"><i>{i+1:02d}</i><h2>{e(p["title"])}</h2><span>{cat(p)}</span></a></li>' for i, p in enumerate(ALL))
S.page("work.html", "Work | Only Good Lab", "Websites, brand films, reels and social campaigns by Only Good Lab.",
  shell(f'<section class="wl">{state("Every project is a chance to make something clear, useful and a little hard to scroll past. Here is what we have been building.","h1")}<ol class="wlist">{li}</ol></section>'))

# ---------------------------------------------------------------- case pages
for i, p in enumerate(ALL):
    nx = ALL[(i + 1) % len(ALL)]
    if p["type"] == "Website":
        media = [img(p["image"], f"{p['title']} website, opening screen", lazy=False)]
        for k in range(1, 6):
            f = f"{T3}web/{p['slug']}-{k}.webp"
            if os.path.exists(os.path.join(ROOT, f)): media.append(img(f, f"{p['title']} website, further down the page"))
        body = e(p["caption"]) + (" This one is a concept: our own study, made for a business that does not exist." if p["kind"] == "concept" else "")
        if p["slug"] == "folio": body = e(p["caption"]) + " Made as a self-initiated concept."
        act = btn("Visit the website", p["href"], True)
    else:
        media = [img(D.vis(v), f"{p['title']}: {D.VIS[v]['caption']}") for v in p["visuals"]]
        media += [f'<div class="film">{clip(v, D.VID[v]["caption"])}<button data-film="{{R}}{D.reel(v)}" aria-label="Play {e(D.VID[v]["caption"])} with sound">Play with sound</button></div>' for v in p["videos"]]
        body = e(p["caption"]); act = btn("Ask about this work", "{H}contact.html")
    fig = "".join(f'<figure>{m}</figure>' for m in media)
    S.page(f"work/{p['slug']}.html", f"{p['title']} | Only Good Lab", p["caption"],
      shell(f'<section class="case"><a class="back" href="{{H}}work.html">← Back to work</a><p class="case-c">{cat(p)}</p><h1>{e(p["title"])}</h1><p class="case-p">{body}</p>{act}</section><section class="case-m {"wide" if p["type"]=="Website" else "tall"}">{fig}</section><section class="case-n"><p>Next project</p><a href="{{H}}work/{nx["slug"]}.html">{e(nx["title"])} →</a></section>'))

# ---------------------------------------------------------------- notes
nl = "".join(f'<li><a href="{{H}}notes/{n["slug"]}.html"><i>{i:02d}</i><h3>{e(n["title"])}</h3><p><span class="kind">{n["kind"]}</span><span>{n["read"]}</span></p></a></li>' for i, n in enumerate(D.NOTES, 1))
faq = "".join(f'<details><summary><span>{e(q)}</span><i></i></summary><div><p>{e(a)}</p></div></details>' for q, a in D.FAQ)
S.page("notes.html", "Notes | Only Good Lab", "Plain answers about how we price, plan and make our work.",
  shell(f'<section class="wl">{state("Plain answers about how we price, plan and make our work.","h1")}</section><section class="posts in"><h2>Latest notes</h2><ol>{nl}</ol></section><section class="faq"><h2>Common questions</h2>{faq}</section>'))
for n in D.NOTES:
    b = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in n["body"])
    S.page(f"notes/{n['slug']}.html", f"{n['title']} | Only Good Lab", n["intro"], shell(f'<article class="note"><a class="back" href="{{H}}notes.html">← All notes</a><p class="case-c">{n["kind"]}, {n["read"]}</p><h1>{e(n["title"])}</h1><p class="lead">{e(n["intro"])}</p>{b}{btn("Ask us about it","{H}contact.html")}</article>'))

# ---------------------------------------------------------------- lab = services and prices
PMAP = {"social": "social", "ads": "traffic", "websites": "web", "video": "video", "branding": "brand"}
PR = {g["key"]: g for g in D.PRICING}
blocks = ""
for s in D.SERVICES:
    g = PR[PMAP[s["key"]]]
    tiers = "".join(f'<li><b>{e(t["name"])}</b><span>{e(t["price"])} <small>{e(t["unit"])}</small></span><p>{e(t["best"])}</p>{"<ul>"+"".join(f"<li>{e(x)}</li>" for x in t["items"])+"</ul>" if t["items"] else ""}</li>' for t in g["tiers"])
    units = ('<h3>What each piece costs in units</h3><dl class="units">' + "".join(f"<div><dt>{e(a)}</dt><dd>{b}</dd></div>" for a, b in D.UNITS) + "</dl>") if s["key"] == "branding" else ""
    blocks += f'<section class="lsec" id="{s["key"]}"><div class="lhead"><h2>{s["name"]}</h2><p>{e(s["line"])}</p></div><div class="lbody"><p class="lnote">{e(g["note"])}</p><ul class="tiers">{tiers}</ul>{units}</div></section>'
S.page("lab.html", "Services and pricing | Only Good Lab", "What we do and what it costs, from the Only Good Lab rate card.",
  shell(f'<section class="wl">{state("This is the whole lab: what we make, how it works and what it costs.","h1")}</section>{blocks}<section class="contact">{state("Not sure which one you need? Tell us what you are working on and we will point you to the right place.","p","big")}{btn("Get in touch","{H}contact.html")}</section>'))

# ---------------------------------------------------------------- contact + legal
rowsC = [("Start a project", D.WA + "?text=Hi%20Only%20Good%20Lab%2C%20I%27d%20like%20to%20start%20a%20project.", 1), ("Send an email", f"mailto:{D.S['email']}", 0), ("See the prices", "{H}lab.html", 0), ("Follow the work", D.IG, 1)]
cl = "".join('<li><a href="%s"%s><span>%s</span><i>→</i></a></li>' % (u, ' target="_blank" rel="noopener"' if x else "", t) for t, u, x in rowsC)
S.page("contact.html", "Contact | Only Good Lab", "Start a project with Only Good Lab in Kota Damansara, Selangor.",
  shell(f'<section class="ct"><h1>Good from the start.</h1><p class="case-c">Let’s create</p><ul>{cl}</ul><p class="ct-d">{D.S["email"]}<br>{D.S["phone"]}<br>Kota Damansara, Selangor, Malaysia</p></section>'))
for k, (t, b) in D.LEGAL.items():
    S.page(k + ".html", f"{t} | Only Good Lab", t, shell(f'<article class="note"><h1>{t}</h1>{"".join(f"<h2>{e(h)}</h2><p>{e(x)}</p>" for h, x in b)}</article>'))
S.write()
