#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OGL v4: one metal logo travels the whole page, from daylight grass to a night beach."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import data as D
from lib import *
S = Site("v4", "Only Good Lab", "", "#0a66e8")
S.fonts = '<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700&display=swap"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fragment+Mono&display=swap">'
T3 = "assets/three/"; M = T3 + "img/mock-"; J = "".join
ALL = D.WEB + D.BRAND; BY = {p["slug"]: p for p in ALL}
MOCK = {"motosaka": "motosaka", "halfpastnine": "halfpastnine", "aksb": "aksb", "9ners": "9ners", "embun": "embun", "ambung": "ambung", "dins": "dins", "matchaaa": "matchaaa", "seriampuan": "seriampuan", "nelfar": "nelfar", "imagify": "imagify", "weekendcrumbs": "weekendcrumbs-hand"}
def cover(s): return f"{M}{MOCK[s]}.webp" if s in MOCK else BY[s]["image"]
from PIL import Image as _I
def edge(s):
    im = _I.open(os.path.join(ROOT, cover(s))).convert("RGB").resize((24, 30)); px = [im.getpixel((x, y)) for x in (0, 23) for y in range(30)]
    c = [sum(v[k] for v in px) // len(px) for k in range(3)]; return "#%02x%02x%02x" % tuple(c)
def fit(s): return "" if s in MOCK or cover(s).endswith("-hand.webp") else f' fit" style="--b:{edge(s)}'
state = D.kind
def sect(p): return p["client"] if p["type"] == "Website" else p["sector"]
OPER = D.OPERATED.replace("(1302160-T)", '<span style="white-space:nowrap">(1302160-T)</span>')
PHONE, MAIL = "+60 11-1545 6770", "hello@onlygoodlab.com"
IGI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor"/></svg>'
WAI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3.5 20.5l1.3-4.4A8.6 8.6 0 1 1 8 19.3z"/><path d="M9 8.2c-.6 3 3.6 7 6.6 6.6l.6-1.6-2-1.2-1 .9c-1-.4-1.900-1.300-2.300-2.300l.9-1-1.200-2z" fill="currentColor" stroke="none"/></svg>'
UP = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 17 17 3M6 3h11v11" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
NAV = D.NAV
def scene(n, cls=""): return f'<div class="scene {n} {cls}" aria-hidden="true"><div class="cam"><picture><source media="(max-width:767px)" srcset="{{R}}{T3}img/v4-{n}-m.webp"><img src="{{R}}{T3}img/v4-{n}.webp" alt="" loading="{"lazy" if n=="night" else "eager"}"></picture>{"<svg class=ringo viewBox=" + chr(34) + "0 0 1000 220" + chr(34) + "><ellipse cx=500 cy=110 rx=490 ry=100 /><path d=" + chr(34) + "M10 110H990M500 10V210M150 38 850 182M850 38 150 182" + chr(34) + "/></svg>" if n == "beach" else "<div class=glow></div>"}</div>{"<div class=mist></div><div class=mist></div>" if n == "beach" else "<canvas class=aur width=180 height=90></canvas><canvas class=stz></canvas>"}<div class="bits"></div></div>'
def footer(): return f'''<footer class="foot"><nav aria-label="Footer">{J(f'<a href="{{H}}{u}">{t}</a>' for t,u in NAV)}</nav><div class="fc"><p class="m">{D.OPEN}</p><a href="mailto:{MAIL}">{MAIL}</a><a href="tel:+601115456770">{PHONE}</a></div><div class="fc"><p class="m">Elsewhere</p><a href="{D.IG}" target="_blank" rel="noopener">Instagram</a><a href="{D.WA}" target="_blank" rel="noopener">Whatsapp</a></div><div class="fc"><p class="m">Legal</p>{J(f'<a href="{{H}}{u}">{t}</a>' for t,u in D.LEGAL_NAV)}</div>
<div class="fb"><span>{D.AGENCY}</span><a href="#top" class="btt">Back to top ↑</a><span>{D.COPYR}</span></div></footer>'''
PIECES = f'<div class="pieces" aria-hidden="true"><div class="pc" data-p="a">{J(f"<img src={chr(34)}{{R}}{T3}mark/a{i}.webp{chr(34)} alt={chr(34)}{chr(34)} width=540 height=540 loading=lazy>" for i in range(3))}</div><div class="pc" data-p="b">{J(f"<img src={chr(34)}{{R}}{T3}mark/b{i}.webp{chr(34)} alt={chr(34)}{chr(34)} width=540 height=540 loading=lazy>" for i in range(3))}<b>Drag &amp; Drop</b></div></div>'
def night(inner="", cls=""): return f'<section class="night {cls}" data-night>{scene("night")}{inner}{footer()}{PIECES}</section>'
def shell(body, cls=""):
    ml = J(f'<a href="{{H}}{u}">{t}</a>' for t, u in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="load" aria-hidden="true">{mark()}<div class="lb"><span>0%</span><i></i></div></div>
<header class="bar" data-bar><div class="bar-t"><a class="lg" href="{{H}}index.html" aria-label="Only Good Lab home">{mark()}<b>Only Good Lab</b></a><button class="mb" aria-expanded="false" aria-controls="mn"><span><i>Menu</i><i>Close</i></span><s></s></button></div><div class="bar-in" id="mn" inert><nav aria-label="Main">{ml}</nav><a class="mr" href="{{H}}pricing.html"><span>{D.PRICES}</span>{UP}</a><div class="mc"><p><a href="tel:+601115456770">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a></p><div><a class="wb" href="{D.WA}" target="_blank" rel="noopener">Whatsapp {WAI}</a><a class="ic" href="{D.IG}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a></div></div></div></header>
<a class="tab" href="{{H}}pricing.html" aria-label="Pricing">{mark()}<span>Pricing</span></a><canvas class="mk" width="540" height="540" aria-hidden="true"></canvas>
<main id="main" class="{cls}">{body}</main><div class="cur" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M6 3.5v13l11-6.5z" fill="currentColor"/></svg><span>PLAY</span></div>
<dialog class="film"><button aria-label="Close the film"></button><video playsinline controls></video><p></p></dialog>'''

why = lambda h1=False: f'''<section class="why" data-why>{scene("beach","pin")}<div class="wt">{J(f'<div class="st s{i}"><b>{n}</b><p>{t}</p></div>' for i,(n,t) in enumerate(((D.METRICS[0][0],"Revenue growth achieved<br>for clients in one year"),(D.METRICS[1][0],"Satisfied clients<br>trust us with their ideas"),(D.METRICS[2][0],"Industries<br>worked across"))))}<div class="st s3"><h2>{D.WHY}</h2><p class="ind">{D.WHY_H} {D.WHY_P}</p></div></div></section>'''
CL = ["BÖN Estates", "Ciner8", "DP Fix", "EasyEat", "Health & Beyond", "Jal Yoga", "Klinik Len Seng", "Setia EcoHill Mall", "Perioq", "Pferd", "Moobo", "Redawn", "AUM", "Motosaka", "9NERS", "AKSB Global"]
def pcard(s, i, w="", label="Project"):
    p = BY[s]
    return f'<a class="pj {w}" href="{{H}}work/{s}.html" data-t="{ {"Website": "live" if p.get("kind")!="concept" else "concept"}.get(p["type"], "social") }"><div class="ph{fit(s)}">{img(cover(s), p["title"])}<span>{label} {i:02d}</span><em>{e(state(p))}</em></div><p><b>{e(p["title"])}</b><i>{e(sect(p))}</i></p></a>'
SELW = ["motosaka", "dins", "ambung", "ciner8", "weekendcrumbs", "bon"]
CON = ["ambung", "matchaaa", "weekendcrumbs", "dins", "halfpastnine", "embun"]
SVCN = [s["name"].strip() for s in D.SERVICES]
REELS = ["bon-craftsmen", "moobo-interview", "pferd-reels-1"]
sv = f'<div class="sv" data-sv><div class="svt"><p>{D.WHAT}</p><h2 class="sr">{", ".join(SVCN)}</h2><div class="svn" aria-hidden="true">{J(f"<span>{e(n)}</span>" for n in SVCN)}</div></div></div>'
home = f'''<section class="hero" id="top" data-hero><div class="hbg" aria-hidden="true"><video muted loop playsinline preload="metadata" poster="{{R}}{T3}img/v4-reeds.webp" data-d="{{R}}{T3}v4-reeds.mp4" data-m="{{R}}{T3}v4-reeds-m.mp4"></video></div><h1 class="hw">{D.H1A} {D.H1B}</h1><div class="bdg" aria-label="50+ satisfied clients, 12 industries"><span><b>50+</b>Satisfied<br>clients</span><span><b>12</b>Industries</span></div><a class="ex" href="#studio">Scroll to explore ↓</a></section>
<section class="ceo" id="studio"><div class="wrap"><figure>{img(T3+"img/bw-wall.webp","A person in black standing against a white wall, seen from behind")}<figcaption><b>Studio</b><i>{D.S["location"]}</i></figcaption></figure><p class="say ind">{D.CLARITY_P}</p></div></section>
{why()}
<section class="cli"><h2 class="lt">{D.IND_K}</h2><ul class="lgs" data-names="{e("|".join(CL))}">{J(f"<li><span>{e(c)}</span></li>" for c in CL[:8])}</ul></section>
<section class="wks"><p class="m c">{D.WORK_K}</p><h2 class="lt">Work built<br>in the Lab.</h2><div class="pjs">{J(pcard(s, i+1, "sm" if i%4 in (0,3) else "lg") for i, s in enumerate(SELW))}</div><p class="c"><a class="btn" href="{{H}}work.html">{D.ALLWORK}</a></p></section>
<section class="con" data-con><div class="cst"><h2>{D.CON_H}</h2><div class="cds">{J(f'<a class="cd{"" if s in MOCK else " w"}" href="{{H}}work/{s}.html">{img(cover(s), BY[s]["title"])}</a>' for s in CON)}</div><div class="ctt">{J(f'<h3>{e(BY[s]["title"])}</h3>' for s in CON)}</div><div class="cls">{J(f'<div><p>{e(sect(BY[s]))}</p><a href="{e(BY[s]["href"])}" target="_blank" rel="noopener">View live {UP}</a><p>{D.CON_P}</p><a href="{{H}}work/{s}.html">{D.VIEWWORK} {UP}</a></div>' for s in CON)}</div><div class="ctl" role="group" aria-label="Concepts"><button aria-label="Previous concept">←</button><span><b>01</b> / {len(CON):02d}</span><button aria-label="Next concept">→</button></div></div></section>
<section class="vid" data-vid><button class="vf" data-film="{{R}}{D.reel("bon-craftsmen")}" data-t="BÖN Estates — {D.VID["bon-craftsmen"]["caption"]}" aria-label="Play the BÖN Estates brand film">{J(clip(v) for v in REELS)}<span class="pl"><svg viewBox="0 0 20 20"><path d="M6 3.500v13l11-6.500z" fill="currentColor"/></svg>PLAY</span></button></section>
{night(sv)}'''
S.page("index.html", *D.meta("index.html"), shell(home, "home"), "home-p")

# ---------------------------------------------------------------- inner pages
def page(path, body, cls="in"): S.page(path, *D.meta(path), shell(body, cls), "")
def ul(xs): return "<ul>" + J(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
HOW1, HOW2, HOW3 = [x.strip() + "." for x in D.A["how"].rstrip(".").split(". ")]
S.page("about.html", *D.meta("about.html"), shell(f'''<h1 class="sr">{D.A["h1"]}</h1>{why()}
<section class="team">{img(T3+"img/bw-crew.webp","Three crew members lifting a roll of backdrop paper in a studio")}</section>
<section class="spl"><div>{img(T3+"img/bw-camera.webp","A camera on a tripod in a dark studio")}</div><div><p class="say">{D.A["who"]}</p><h2 class="lt l">{D.A["who_title"]}</h2><i class="m2">{D.S["location"]}</i></div></section>
<section class="how"><div class="wrap"><h2 class="lt l">{D.A["h1"]}</h2><p class="say hw2">{D.A["intro"]}</p>{J(f"<div class=hr><h3>{e(t)}</h3><p>{e(x)}</p></div>" for t,x in D.BENEFITS)}</div></section>
<section class="how"><div class="wrap"><h2 class="lt l">{D.A["how_title"]}</h2><p class="say hw2">{D.A["how"]} {D.A["pillars_body"]}</p>{J(f"<div class=hr><h3>{e(t)}</h3><p>{e(x)}</p></div>" for t,x in D.PROCESS)}</div></section>
<section class="how"><div class="wrap"><h2 class="lt l">{D.WHAT}</h2><p class="say hw2">{D.WHAT_P}</p>{J(f'<div class="hr" id="{x["key"]}"><h3>{e(x["name"])}</h3><div><p>{e(x["line"])}</p>{ul(x["items"])}</div></div>' for x in D.SERVICES)}</div></section>
<section class="how"><div class="wrap"><h2 class="lt l">{D.IND_H}</h2><p class="say hw2">{D.GROWTH_P} {D.IND_P}</p><div class="ing">{J(f"<p class=un><span>{e(a)}</span><b>{b}</b></p>" for a,b in D.IND)}</div></div></section>{night()}''', "in"), "beach-p")
ORDER = ["motosaka", "dins", "ambung", "ciner8", "weekendcrumbs", "bon", "seriampuan", "embun", "9ners", "matchaaa", "easyeat", "halfpastnine", "aksb", "jalyoga", "imagify", "tatzmy", "setia-ecohill", "nelfar", "dpfix", "chup", "tepung", "health-beyond", "pferd", "folio", "klinik-len-seng", "reels"]
secs = sorted({sect(p) for p in ALL})
page("work.html", f'''<section class="wp"><h1>{D.WORK_H}</h1><p class="wp-p">{D.WORK_P}</p><details><summary>Client</summary><ul>{J(f'<li><b>{e(s)}</b> {", ".join(f"""<a href="{{H}}work/{p["slug"]}.html">{e(p["title"])}</a>""" for p in ALL if sect(p)==s)}</li>' for s in secs)}</ul></details><p class="qk"><a href="{{H}}about.html">{D.HOW_BTN}</a><a href="{{H}}contact.html">{D.BOOK}</a></p><details><summary>{D.WORK_K} ({len(ALL)})</summary><ul class="ix">{J(f'<li><a href="{{H}}work/{s}.html">{e(BY[s]["title"])}</a><i>{e(state(BY[s]))}</i></li>' for s in ORDER)}</ul></details>
<div class="flt" data-flt><button aria-expanded="false">Filter</button><div role="group" aria-label="Filter the work">{J(f'<button data-go="{k}"{" class=on" if k=="all" else ""}>{t}</button>' for k,t in (("all","All"),("live",D.LIVE_H),("concept",D.CON_H),("social","Visuals and video")))}</div></div>
<div class="pjs wide">{J(pcard(s, i+1, ("sm","lg","lg","sm","lg","sm","mid","big")[i%8], "Project") for i, s in enumerate(ORDER))}</div></section>{night()}''')
for i, s in enumerate(ORDER):
    p = BY[s]; nx = ORDER[(i+1) % len(ORDER)]; web = p["type"] == "Website"
    if web:
        pics = J(f'<div class="cp w">{img(f, p["title"]+" website")}</div>' for f in [p["image"]] + [f"{T3}web/{s}-{n}.webp" for n in range(1, 6) if os.path.exists(os.path.join(ROOT, f"{T3}web/{s}-{n}.webp"))])
        act = f'<a class="btn" href="{e(p["href"])}" target="_blank" rel="noopener">View live site</a>'
        top = f'<div class="cv">{img(cover(s), p["title"], lazy=False)}</div>'
    else:
        pics = J(f'<div class="cp">{img(D.vis(v), D.VIS[v]["caption"])}</div>' for v in p["visuals"]) + J(f'<button class="cp" data-film="{{R}}{D.reel(v)}" data-t="{e(D.VID[v]["caption"])}" aria-label="Play {e(D.VID[v]["caption"])}">{clip(v, D.VID[v]["caption"])}</button>' for v in p["videos"])
        act = f'<a class="btn" href="{{H}}contact.html">{D.BOOK}</a>'; top = ""
    S.page(f"work/{s}.html", f'{p["title"]} — Only Good Lab', p["caption"], shell(f'''<section class="cs"><h1 class="lt l">{e(p["title"])}</h1><div class="cm"><p class="say">{e(p["caption"])}</p><dl>{J(f'<div><dt class="m2">{a}</dt><dd>{e(b)}</dd></div>' for a,b in D.facts(p))}</dl></div>{top}<div class="ca"><p>{D.line(p)}</p>{act}</div><div class="cps {"web" if web else "soc"}">{pics}</div></section><section class="nxt"><p class="m2">Next project</p><a href="{{H}}work/{nx}.html"><h2>{e(BY[nx]["title"])}</h2>{img(cover(nx), "")}</a></section>{night()}''', "in"))
pr = J(f'<div class="hr pr" id="{q["key"]}"><div><h2>{e(q["title"])} {e(q["title2"])}</h2><p>{e(q["note"])}</p></div><div>{J(f"""<div class="tr"><div><h3>{e(t["name"])}</h3><p>{e(t["best"])}</p>{"<ul>"+J(f"<li>{e(x)}</li>" for x in t["items"])+"</ul>" if t["items"] else ""}</div><p class="pp"><b>{e(t["price"])}</b><i>{e(t["unit"])}</i></p></div>""" for t in q["tiers"])}{J(f"<p class=un><span>{e(a)}</span><b>{b}</b></p>" for a,b in D.UNITS) if q["key"]=="brand" else ""}</div></div>' for q in D.PRICING)
page("pricing.html", f'''<section class="pg"><h1>{D.RATE_H}</h1><p class="say">{D.TAG}</p>{pr}</section>
<section class="pg fq" id="faq"><h2 class="lt l">{D.FAQ_H}</h2><p class="fq-p">{D.FAQ_P}</p>{J(f'<details class="fa"><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a,b in D.FAQ)}<div class="hr cu"><h3>{D.CUSTOM_H}</h3><div><p>{D.CUSTOM_P}</p><a class="ul" href="{D.WA}" target="_blank" rel="noopener">WhatsApp us</a></div></div></section>{night()}''')
page("journal.html", f'<section class="pg"><h1>{D.JOUR_H}</h1><p class="say">{D.JOUR_P}</p><div class="nts">{J(f"""<a href="{{H}}journal/{n["slug"]}.html"><div>{img(f,"")}</div><i class="m2">{e(n["kind"])}, {e(n["read"])}</i><h2>{e(n["title"])}</h2><p>{e(n["intro"])}</p></a>""" for n,f in zip(D.NOTES,(T3+"img/bw-sketch.webp",T3+"img/bw-laser.webp",T3+"img/bw-edit.webp")))}</div></section>{night()}')
for n in D.NOTES:
    page(f'journal/{n["slug"]}.html', f'<section class="pg art"><p class="m2">{e(n["kind"])} · {n["date"]} · {e(n["read"])} read</p><h1>{e(n["title"])}</h1><p class="say">{e(n["intro"])}</p><div class="cy">{J(f"<h2>{e(a)}</h2><p>{e(b)}</p>" for a,b in n["body"])}<a class="btn" href="{{H}}journal.html">{D.READ}</a></div></section>{night()}')
S.page("contact.html", *D.meta("contact.html"), shell(night(f'''<section class="ctc" id="top"><h1>{D.CON_H1}</h1><p class="cl">{D.CTA_H}<br>{D.CTA_P}</p>
<div class="rw"><div><h2>{D.PROCESS[0][0]}</h2><p>{D.PROCESS[0][1]}</p></div><div class="rt"><a href="tel:+601115456770">{PHONE}</a><a href="{D.WA}" target="_blank" rel="noopener">WhatsApp us {WAI}</a><a href="mailto:{MAIL}">{MAIL}</a></div></div>
<div class="rw"><div><h2>{D.RATES_H}</h2><p>{D.RATES_P}</p></div><div class="rt"><a href="{{H}}pricing.html">{D.PRICES}</a><a href="{{H}}journal.html">{D.READ}</a></div></div>
<div class="rw"><div><h2>Studio</h2><p>{D.S["location"]}<br>{OPER}</p></div></div>
<div class="rw"><div><h2>Elsewhere</h2><p class="so"><a href="{D.IG}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a><a href="{D.WA}" target="_blank" rel="noopener" aria-label="Whatsapp">{WAI}</a></p></div></div></section>''', "cn"), "in"), "night-p")
for k, (t, b) in D.LEGAL.items():
    page(f"legal/{k}.html", f'<section class="pg art"><p class="m2">{D.LEGAL_D}</p><h1>{t}</h1><div class="cy">{J(f"<h2>{e(a)}</h2><p>{e(x)}</p>" for a,x in b)}</div></section>{night()}')
S.write()
