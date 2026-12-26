raise SystemExit("v5 is now edited by hand in v5/. Running this would put the old page back.")
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OGL v5: one page that sells the workspace. It leads with the product (recordings of the
real system, sample cafe workspace) and ends every section on a way to start.

Plan contents and add-on prices are copied from the system (public/workspace/market-catalog.js).
When sign-up is online, put its address in APP and every plan button goes straight there.
Until then the buttons open a short form that hands over to WhatsApp.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import data as D
from lib import *
import lib
APP = ""                      # e.g. "https://app.onlygoodlab.com" once the system is live
S = Site("v5", "Only Good Lab", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap">', "#04060c")
ICO = json.load(open(os.path.join(S.src, "icons.json"))); J = "".join; A = "assets/v5/"
def ic(n, c=""): return f'<svg class="ic {c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[n]}</svg>'
WAI = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 20.5l1.3-4.4A8.6 8.6 0 1 1 8 19.3z"/><path d="M9 8.2c-.6 3 3.6 7 6.6 6.6l.6-1.6-2-1.2-1 .9c-1-.4-1.9-1.3-2.3-2.3l.9-1-1.2-2z" fill="currentColor" stroke="none"/></svg>'
IGI = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor"/></svg>'
def start(label, plan="", cls="btn"):
    """Every way to begin goes through here."""
    key = {"Core Pass": "core", "Full-Stack Pass": "full", "7-Day Launch Sprint": "sprint"}.get(plan)
    if APP and key: return f'<a class="{cls}" href="{APP}/?auth=signup&amp;plan={key}">{label}</a>'
    return f'<button type="button" class="{cls}" data-start="{e(plan)}">{label}</button>'

# ------------------------------------------------------------------ the tour
# key, tab, icon, colours of the lanes behind it, then three steps: clip, title, line
TOUR = [
 ("ask", "Ask", "send", "#1f8bff,#0a4fb8", [
   ("ask-service", "Pick a service", "Websites, social, video or branding. Choose one and start."),
   ("ask-brief", "Answer a short brief", "The form asks what your team needs to know, step by step."),
   ("ask-like", "Point at what you like", "Browse our work and ask for your own version of it.")]),
 ("review", "Review", "message-square-text", "#ff9a4d,#c2410c", [
   ("review-pin", "Pin your comment", "Click the exact spot, say what to change, and send it."),
   ("review-website", "Try the real website", "Check it on computer and phone before you approve."),
   ("review-compare", "Compare versions", "Slide between the old and the new to see what changed.")]),
 ("track", "Track", "square-kanban", "#9d7bff,#5a2fd6", [
   ("track-board", "One clear board", "See what is next, what is being made and what needs you."),
   ("track-all", "All your work", "Every project as a picture, with its latest version."),
   ("track-team", "A team that sees it too", "Your comments land with the designer doing the job.")]),
 ("keep", "Keep", "folder", "#2fd6a3,#08795a", [
   ("keep-library", "Your library", "Every approved file stays here, ready to find again."),
   ("keep-files", "Final files", "Open and download what was delivered, any time."),
   ("keep-brand", "Brand Brain", "Your logos, colours, fonts and voice in one place.")]),
]
PH_STILL = {"review-pin", "keep-library", "keep-brand"}
def media(k, first=False):
    w, h = dim(A + k + ".webp")
    d = f'<video class="pc" muted playsinline preload="none" width="{w}" height="{h}" poster="{{R}}{A}{k}.webp" data-src="{{R}}{A}{k}.mp4"></video>'
    p = f'<img class="ph pan" loading="lazy" src="{{R}}{A}p-{k}.webp" alt="" width="{dim(A+"p-"+k+".webp")[0]}" height="{dim(A+"p-"+k+".webp")[1]}">' if k in PH_STILL else f'<video class="ph" muted playsinline preload="none" poster="{{R}}{A}p-{k}.webp" data-src="{{R}}{A}p-{k}.mp4"></video>'
    return d + p
tour = f'''<section class="tour" id="how" data-tour>
<div class="wrap head mid"><h2 data-r>See it work</h2><p data-r>From first request to final file, all in one workspace.</p></div>
<div class="tour-stage"><canvas data-lanes aria-hidden="true"></canvas>
<div class="tour-pill" role="tablist" aria-label="Parts of the workspace"><i class="tour-mark" aria-hidden="true"></i>{J(f'<button type="button" role="tab" data-g="{i}" aria-selected="{"true" if i==0 else "false"}">{ic(g[2])}<span>{g[1]}</span></button>' for i,g in enumerate(TOUR))}</div>
<div class="tour-win">{J(f'<div class="tour-panel{" on" if i==0 and k==0 else ""}" data-p="{i}-{k}" aria-label="{e(s[1])}">{media(s[0])}</div>' for i,g in enumerate(TOUR) for k,s in enumerate(g[4]))}</div></div>
{J(f'<div class="tour-tabs{" on" if i==0 else ""}" data-tabs="{i}" data-c="{g[3]}">' + J(f'<button type="button" class="tour-tab{" on" if i==0 and k==0 else ""}" data-t="{i}-{k}"><i class="bar"><b></b></i><strong>{s[1]}</strong><span class="more"><span>{s[2]}</span></span></button>' for k,s in enumerate(g[4])) + '</div>' for i,g in enumerate(TOUR))}
<p class="note wrap">The café in these clips, Half Past Nine, is an example workspace we made up to show the system.</p>
</section>'''

# ------------------------------------------------------------------ hero
CAN = [("globe","Websites"),("shopping-bag","Online shops"),("image","Social posts"),("clapperboard","Reels"),("pen-tool","Logos"),("utensils","Menus"),("package","Packaging"),("megaphone","Campaign visuals"),("presentation","Presentations")]
lane = J(f'<li>{ic(a)}<span>{b}</span></li>' for a, b in CAN)
hero = f'''<section class="hero" data-theme="dark"><canvas data-lanes="hero" aria-hidden="true"></canvas>
<div class="wrap hero-copy"><p class="tag">Websites, social, video and branding</p>
<h1><span>Your whole <em>creative</em></span> <span><em>team</em> in one place</span></h1>
<p class="lead">Send a brief, review the work and collect your files. Plans start at RM3,200 a month.</p>
{start("Get started", cls="btn big glow")}
<ul class="ticks"><li>{ic("list-ordered")}<b>Unlimited</b> requests in your queue</li><li>{ic("folder-check")}<b>Source files</b> included</li><li>{ic("users")}<b>Your team</b> can join</li></ul></div>
<div class="screen" data-screen><i class="spot"></i><div class="bezel"><video class="pc" muted loop playsinline preload="none" poster="{{R}}{A}hero.webp" data-src="{{R}}{A}track-all.mp4"></video><video class="ph" muted loop playsinline preload="none" poster="{{R}}{A}p-track-all.webp" data-src="{{R}}{A}p-track-all.mp4"></video></div>
<button type="button" class="play" data-film><i>{ic("play")}</i><span>Watch how it works</span></button>
<div class="chip c1"><img src="{{R}}{A}art-brunch-v2.webp" alt="" width="640" height="800"><p><b>Weekend brunch post</b><span>Version 2 is ready</span></p><i>{ic("check")}</i></div></div>
<div class="hero-sheet"><div class="hero-can"><p>What you can ask for</p><div class="belt"><ul>{lane}</ul><ul aria-hidden="true">{lane}</ul></div></div></div></section>'''

# ------------------------------------------------------------------ feature cards
feat = f'''<section class="feat wrap" id="features"><div class="two">
<article class="card tall" data-r><h3>Know what is happening</h3><p>One board shows what is queued, what is being made and what is waiting for your yes.</p><button type="button" class="link" data-goto="2-0">See the board {ic("chevron-right")}</button>
<div class="shot a" data-drift><img class="pc" loading="lazy" src="{{R}}{A}projects.webp" alt="A project board with columns for up next, in progress, your review and completed" width="1700" height="1062"><img class="ph" loading="lazy" src="{{R}}{A}m-projects.webp" alt="The project board on a phone" width="700" height="1515"></div><span class="float f1"><i class="dot"></i>Your review <b>2 projects</b></span></article>
<article class="card tall" data-r><h3>Start with one sentence</h3><p>Tell us what you need. The brief then asks the right questions, so nothing gets missed.</p><button type="button" class="link" data-goto="0-1">See a brief {ic("chevron-right")}</button>
<div class="ask" data-type="Three posts for our matcha week|A menu board for the new shop|A website where people can book a table"><span>{ic("plus")}</span><p><b></b><i></i></p><em>{ic("arrow-up")}</em></div>
<div class="shot b" data-drift><img loading="lazy" src="{{R}}{A}discovery.webp" alt="A page of past work to browse and ask for" width="1500" height="938"></div></article></div>
<article class="card wide" data-r><div class="wide-copy"><h2>Review the real website</h2><p>Click anywhere on your new site, on computer or phone, and leave a note right there.</p><button type="button" class="btn small" data-goto="1-1">See it in the tour</button></div>
<div class="wide-show"><div class="shot c" data-drift><img loading="lazy" src="{{R}}{A}website-review.webp" alt="A website shown full size for review, with a comment box beside it" width="1700" height="1062"></div>
<div class="float f2"><img src="{{R}}{A}art-hiring.webp" alt="" loading="lazy" width="640" height="800"><p><b>Barista hiring post</b><span>Approved, files are ready</span></p></div><i class="pin p1"><b>1</b></i>
<div class="ask in" data-type="Can this button be bigger on phones?|Please move the address higher up|Love this. Approved from my side"><span class="nm">{ic("message-circle")}Note</span><p><b></b><i></i></p><em>{ic("arrow-up")}</em></div></div></article></section>'''

# ------------------------------------------------------------------ globe
n_web, n_vis, n_vid = len(D.C.WEBSITES), len(D.C.VISUALS), len(D.C.VIDEOS)
STATS = [(len(D.IND) if len(D.IND) == 12 else 12, "Industries we have worked in"), (n_web, "Websites and website concepts"), (n_vis, "Campaign visuals"), (n_vid, "Videos and reels")]
globe = f'''<section class="globe" data-theme="dark"><div class="wrap head mid"><h2 data-r>One studio behind<br>all kinds of brands</h2><p data-r>Made in Kota Damansara. Here is what is already in our portfolio.</p></div>
<div class="globe-wrap"><canvas data-globe aria-hidden="true"></canvas><div class="gpin" data-gpin="BÖN Estates|Property;Jal Yoga|Fitness;Setia EcoHill Mall|Retail;DP Fix|Home services;EasyEat|Food"><span><i></i><b></b><em></em></span><u></u></div><i class="gfade"></i></div>
<div class="wrap stats">{J(f'<div><b data-count="{n}">{n}</b><span>{t}</span></div>' for n, t in STATS)}</div></section>'''

PERKS = [("list-ordered","Unlimited requests","Line up as many as you like. We make them one at a time, in the order you choose."),
 ("refresh-cw","Changes included","Reasonable changes within each brief are part of the plan."),
 ("palette","Brand Brain","We keep your logos, colours, fonts and voice, so new work always looks like you."),
 ("layers","Editable source files","Ask for them in the brief and they arrive with the final files."),
 ("users","Room for your team","Invite colleagues to see the work and comment. One person gives the final yes."),
 ("message-circle","One place to talk","Every message stays with its project, not lost in a chat group.")]
perks = f'''<section class="perks" data-theme="light"><i class="aurora" aria-hidden="true">{"<b></b>"*6}</i><div class="wrap"><div class="perks-head"><h2 data-r>In every monthly plan</h2><p data-r>Core Pass and Full-Stack Pass both come with all of this.</p></div>
<ul>{J(f'<li data-r style="--d:{i%3*70}ms">{ic(a)}<h3>{b}</h3><p>{c}</p></li>' for i,(a,b,c) in enumerate(PERKS))}</ul></div></section>'''

# ------------------------------------------------------------------ files + chat
folder = f'''<section class="files" data-theme="dark"><div class="wrap head mid"><p class="tag" data-r>{ic("badge-check")}Included in both monthly plans</p><h2 data-r>Your files, ready to use</h2><p data-r>Approve the work and the final files land in your library. No chasing, no expired links.</p><button type="button" class="btn small" data-goto="3-1" data-r>Open the library {ic("arrow-right")}</button></div>
<div class="fold" data-fold><i class="cone"></i><div class="fold-box"><i class="back"></i><img class="s1" src="{{R}}{A}art-tote.webp" alt="" loading="lazy" width="640" height="800"><img class="s2" src="{{R}}{A}art-hojicha.webp" alt="" loading="lazy" width="640" height="800"><img class="s3" src="{{R}}{A}art-menu.webp" alt="" loading="lazy" width="600" height="800"><i class="front">{mark("fold-mark")}</i></div>
<div class="fcard k1">{ic("download")}<p><span>New menu board</span><b>Final file</b></p></div><div class="fcard k2">{ic("layers")}<p><span>Tote bag design</span><b>Source file</b></p></div><div class="fcard k3">{ic("check")}<p><b>Approved</b><span>Hojicha latte launch</span></p></div></div></section>'''
def W(s): return D.WEBBY[s]["image"]
SCENES = [
 ("Websites","globe","#2fd6a3","We need a website where people can book a table","Three places to start from. Pick one and we will build the brief around it.",[("Half Past Nine","Café concept",W("halfpastnine")),("Weekend Crumbs","Bakery concept",W("weekendcrumbs")),("Din's Smash Burgers","Burger concept",W("dins"))]),
 ("Social","image","#ff9a4d","Three posts to announce our opening","Bold, warm or simple? Here are three we made for other brands.",[("EasyEat","Ready to eat launch",D.vis("easyeat-ready")),("Jal Yoga","11.11 sale",D.vis("jalyoga-1111")),("Ciner8","Morning routine",D.vis("ciner8-morning"))]),
 ("Video","clapperboard","#9d7bff","A short reel for our trial class","Send us your clips, or book a shoot. These show the pace we have in mind.",[("Jal Yoga","Trial class reel",D.poster("jalyoga-trial")),("Pferd","Product reel",D.poster("pferd-reels-1")),("Health & Beyond","Bundle video",D.poster("hb-bundle"))]),
 ("Branding","shapes","#4aa8ff","A menu and loyalty card that match our shop","We will use your Brand Brain, so they match from the first draft.",[("Half Past Nine","Menu board, example",A+"art-menu.webp"),("Half Past Nine","Loyalty card, example",A+"art-loyalty.webp"),("Half Past Nine","Tote bag, example",A+"art-tote.webp")]),
]
chat = f'''<section class="chat" data-theme="dark" id="services"><div class="wrap head mid"><h2 data-r>Ask for it in plain words</h2><p data-r>No design language needed. Real people read it and reply.</p>{start("Send your first request", cls="btn small")}</div>
<div class="wrap chat-live" data-chat><svg class="lines" viewBox="0 0 1280 496" preserveAspectRatio="none" aria-hidden="true"><path d="M88 104C150 104 150 184 220 184"/><path d="M1192 104C1130 104 1130 184 1060 184"/><path d="M88 360C150 360 150 300 220 300"/><path d="M1192 360C1130 360 1130 300 1060 300"/></svg>
<div class="nodes">{J(f'<button type="button" class="node n{i}" style="--c:{s[2]}" data-n="{i}">{ic(s[1])}<span>{s[0]}</span></button>' for i,s in enumerate(SCENES))}</div>
<div class="chat-win" aria-live="off">{J(f"""<div class="scene" data-s="{i}" style="--c:{s[2]}"><div class="s-start">{ic(s[1],"s-ico")}<div class="s-in"><p><b data-text="{e(s[3])}"></b><i></i></p><em>{ic("arrow-up")}</em></div></div>
<div class="s-talk"><p class="me">{s[3]}</p><p class="who">{mark("wm")}Only Good Lab</p><p class="say">{s[4]}</p><div class="s-cards">{J(f'<figure><img loading="lazy" src="{{R}}{p}" alt="{e(t)}, {e(k)}" width="{dim(p)[0]}" height="{dim(p)[1]}"><figcaption><b>{e(t)}</b><span>{e(k)}</span></figcaption></figure>' for t,k,p in s[5])}</div></div></div>""" for i,s in enumerate(SCENES))}</div></div>
<p class="note wrap">An example of how a first request goes. The pictures are our own work and concepts.</p></section>'''

# ------------------------------------------------------------------ work wall
def wcard(t, k, cap, p, href): return f'<a class="wcard" href="{href}"' + (' target="_blank" rel="noopener"' if href.startswith("http") else "") + f'><span class="pic"><img loading="lazy" src="{{R}}{p}" alt="" width="{dim(p)[0]}" height="{dim(p)[1]}"></span><b>{e(t)}</b><span>{e(k)}</span></a>'
wall1 = [wcard(w["title"], "Live website" if w["kind"] == "live" else "Website concept", "", w["image"], w["href"]) for w in D.WEB if w["slug"] in ("motosaka","9ners","halfpastnine","aksb","weekendcrumbs","embun","dins","nelfar")]
SOC = [("BÖN Estates","Property","bon-craftsmen"),("EasyEat","Food & beverage","easyeat-ready"),("DP Fix","Home services","dpfix-breathe"),("Jal Yoga","Fitness","jalyoga-1111"),("Ciner8","Supplements","ciner8-energy"),("Health & Beyond","Wellness","hb-burnout"),("Klinik Len Seng","Healthcare","kls-xray"),("BÖN Estates","Property","bon-merdeka"),("EasyEat","Food & beverage","easyeat-clean")]
wall2 = [wcard(a, b, "", D.vis(c), "{R}v1/work.html#visuals") for a, b, c in SOC]
def row(items, cls=""): return f'<div class="row {cls}"><div>{J(items)}</div><div aria-hidden="true">{J(items).replace("<a ", "<a tabindex=-1 ")}</div></div>'
wall = f'''<section class="wall" data-theme="light" id="work"><div class="wrap head mid"><h2 data-r>{D.WORK_H}</h2><p data-r>Real client work, plus concepts we designed to show what is possible.</p>
<div class="proof" data-r><p>{ic("globe")}<span><b>{n_web}</b> websites and concepts<em>Every one opens</em></span></p><p>{ic("image")}<span><b>{n_vis+n_vid}</b> visuals and videos<em>Across {len(set(v["sector"] for v in D.C.VISUALS + D.C.VIDEOS))} sectors</em></span></p></div></div>
{row(wall1,"big")}{row(wall2,"rev")}<p class="mid"><a class="link" href="{{R}}v1/work.html">See all the work {ic("chevron-right")}</a></p></section>'''

# ------------------------------------------------------------------ plans (names, prices and contents from the system)
PLANS = [
 ("7-Day Launch Sprint","One job, one payment. A simple way to try us.","RM599","one time","Start with a Sprint","Choose one of these",
  [("panel-top","A landing page design with a wordmark"),("image","Three promotional designs with the words written"),("clapperboard","A 30-second reel with two matching graphics")],"No monthly plan needed"),
 ("Core Pass","Design, branding, video and websites up to five pages.","RM3,200","a month","Choose Core Pass","What you get",
  [("list-ordered","Unlimited requests in your queue"),("check","One request in production at a time"),("refresh-cw","Reasonable changes within each brief"),("globe","Websites up to five pages"),("palette","Brand Brain"),("layers","Editable source files")],"Paid by invoice each month"),
 ("Full-Stack Pass","Everything in Core Pass, plus online shops and larger websites.","RM4,800","a month","Choose Full-Stack Pass","Everything in Core Pass, and",
  [("shopping-bag","Online shop setup"),("globe","Websites over five pages"),("package","Your first 20 products added"),("badge-check","Cart, payments and shipping set up")],"Paid by invoice each month"),
]
EXTRA = [("Parallel Slot Boost","A second request at the same time for seven days, when we have room.","RM900","for 7 days"),("Weekend shoot","Half a day of filming in Klang Valley, aimed at 6 to 8 reels.","RM1,800","half a day"),("Performance Deployment","Meta and TikTok ads managed for you, with weekly improvements.","RM1,500","a month"),("Ad account and pixel","We set up your ad account and tracking. A guided 15-minute session is free.","RM350","one time")]
plans = f'''<section class="plans" data-theme="dark" id="plans"><div class="wrap"><div class="head mid"><p class="tag" data-r>Published prices</p><h2 data-r>Pick how you want to start</h2><p data-r>Try one job first, or bring in a creative team every month.</p></div>
<div class="plan-row">{J(f"""<article class="plan{' top' if i==1 else ''}" data-r style="--d:{i*80}ms">{'<i class="best">For steady monthly work</i>' if i==1 else ''}<h3>{p[0]}</h3><p>{p[1]}</p><p class="price"><b>{p[2]}</b><span>{p[3]}</span></p>{start(p[4], p[0], "btn" if i==1 else "btn ghost")}<small>{p[7]}</small><hr><h4>{p[5]}</h4><ul>{J(f'<li>{ic(a)}<span>{b}</span></li>' for a,b in p[6])}</ul></article>""" for i,p in enumerate(PLANS))}</div>
<div class="extra" id="extras" data-r><h3>Add more when you need it</h3><ul>{J(f'<li><h4>{a}</h4><p>{b}</p><p class="amt"><b>{c}</b> {d}</p></li>' for a,b,c,d in EXTRA)}</ul></div></div></section>'''

# ------------------------------------------------------------------ questions
FAQ = [
 ("How many requests can I send?","As many as you like. They wait in your queue and we work on one at a time, in the order you set. If you need two moving together, add a Parallel Slot Boost."),
 ("How long does a request take?","It depends on the job. Your board shows the stage each request is at, and the delivery date once your team has set one."),
 ("What if I want changes?","Pin a comment on the exact spot and send it back. Reasonable changes within the brief are included."),
 ("Do I get the source files?","Yes. Ask for them in your brief and they arrive in your library with the final files."),
 ("Can my team use it too?","Yes. Invite colleagues to view the work and comment. One person on your side gives the final approval."),
 ("Are ads included?","No. Ads management is an add-on at RM1,500 a month, and the ad spend is paid by you directly to the platform."),
 ("How do I pay?","By invoice. The next month is invoiced a week early, and nothing is charged automatically."),
]
faq = f'''<section class="faq" data-theme="light" id="questions"><div class="wrap"><div class="faq-head"><h2 data-r>Good to know first</h2><a class="link" href="{D.WA}" target="_blank" rel="noopener" data-r>Ask us on WhatsApp {ic("chevron-right")}</a></div>
<div class="faq-grid"><article class="demo" data-r><span class="demo-pic"><img loading="lazy" src="{{R}}{A}projects.webp" alt="" width="1700" height="1062"><img class="on" loading="lazy" src="{{R}}{A}m-review.webp" alt="" width="700" height="1515"></span><h3>See it with your own project in mind</h3><p>Tell us what you need made. We will walk you through the workspace and suggest which plan fits, if any.</p>{start("Book a demo", "Demo", "link")}</article>
<div class="qs">{J(f'<details data-r{" open" if i==0 else ""}><summary>{q}<i>{ic("plus")}</i></summary><div><p>{a}</p></div></details>' for i,(q,a) in enumerate(FAQ))}</div></div></div></section>'''

TILES = [("panel-top","Landing page","#1277e0"),("globe","Website","#0f9b74"),("shopping-bag","Online shop","#e0692a"),("pen-tool","Logo","#111827"),("palette","Brand colours","#d9367c"),("utensils","Menu","#1f6f4a"),("shapes","Branding","#2458e6"),("package","Packaging","#b4711d"),("image","Social post","#f08a24"),("gallery-horizontal","Carousel","#7a4be0"),("clapperboard","Reel","#c62f3b"),("megaphone","Campaign","#0a8fc4"),("presentation","Presentation","#4c5669")]
launch = f'''<section class="launch" data-theme="light"><canvas data-dots aria-hidden="true"></canvas><div class="arc" data-arc>{J(f'<span style="--i:{i-6};--b:{c}" title="{e(b)}"><i>{ic(a)}</i><em>{b}</em></span>' for i,(a,b,c) in enumerate(TILES))}</div>
<div class="wrap mid launch-copy"><h2 data-r>What should we<br>make first?</h2><p data-r>Tell us in one line. We will take it from there.</p>{start("Get started")}</div></section>'''

# ------------------------------------------------------------------ footer, nav, dialogs
COLS = [("Workspace","layout-grid",[(s[1],f"#how:{i}-{k}") for i,g in enumerate(TOUR) for k,s in enumerate(g[4]) if (i,k) in ((0,0),(1,0),(1,2),(2,0),(3,0),(3,2))]),
 ("Services","shapes",[(s[0],f"#services:{i}") for i,s in enumerate(SCENES)]),
 ("Plans","badge-check",[("Launch Sprint","#plans"),("Core Pass","#plans"),("Full-Stack Pass","#plans"),("Add-ons","#extras")]),
 ("Studio","users",[("About","{R}v1/about.html"),("Work","{R}v1/work.html"),("Journal","{R}v1/journal.html"),("Contact","{R}v1/contact.html")])]
def a(t, h): 
    if ":" in h and h.startswith("#"): return f'<a href="{h.split(":")[0]}" data-jump="{h[1:]}">{t}</a>'
    return f'<a href="{h}">{t}</a>'
footer = f'''<footer data-theme="dark"><div class="pour" aria-hidden="true"><svg viewBox="0 0 1440 434" preserveAspectRatio="xMidYMin slice"><defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#fff"/><stop offset=".86" stop-color="#cfe6ff" stop-opacity=".85"/><stop offset="1" stop-color="#7cc0ff" stop-opacity="0"/></linearGradient><linearGradient id="pm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#fff"/><stop offset=".55" stop-color="#000"/></linearGradient><mask id="ms"><rect width="1440" height="434" fill="url(#pm)"/></mask><filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="13"/></filter></defs>
<path filter="url(#bl)" fill="url(#pg)" d="M-60-40H1500V8C1180 10 940 22 838 78C764 122 742 176 734 250C730 290 728 308 720 330C712 308 710 290 706 250C698 176 676 122 602 78C500 22 260 10-60 8Z"/><path mask="url(#ms)" fill="#fff" d="M-60-40H1500V8C1180 10 940 22 838 78C764 122 742 176 734 250H706C698 176 676 122 602 78C500 22 260 10-60 8Z"/></svg><span class="pour-mark"><i></i>{mark()}</span></div>
<div class="wrap mid foot-cta"><h2 data-r>Ready to begin?</h2><p data-r>Send one request and see how it feels to have a creative team on call.</p>{start("Get started", cls="btn white")}</div>
<div class="wrap foot-main"><div class="foot-brand"><a class="logo" href="#top">{mark()}<span>Only Good Lab</span></a><p>You bring the story. We make it scroll-stopping.</p><div class="soc"><a href="{D.WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WAI}</a><a href="{D.IG}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a><a href="mailto:{D.S['email']}" aria-label="Email">{ic("mail")}</a></div><p class="addr"><a href="{D.WA}" target="_blank" rel="noopener">{D.S['phone']}</a><a href="mailto:{D.S['email']}">{D.S['email']}</a><span>{D.S['location']}</span></p></div>
<nav class="foot-cols" aria-label="Footer">{J(f'<div class="fcol"><button type="button" aria-expanded="false">{ic(i)}{t}{ic("chevron-down","cv")}</button><div class="fl"><ul>{J(f"<li>{a(x,h)}</li>" for x,h in l)}</ul></div></div>' for t,i,l in COLS)}</nav></div>
<div class="wrap foot-end"><p>© 2026 Only Good Lab. {e(D.S['entity'])} <span style="white-space:nowrap">{e(D.S['entity_no'])}</span></p><p>{J(f'<a href="{{R}}v1/{h}">{t}</a>' for t,h in D.LEGAL_NAV)}</p></div>
<div class="wrap wordmark" aria-hidden="true"><svg viewBox="0 0 1280 210"><text x="640" y="168" text-anchor="middle" textLength="1270" lengthAdjust="spacingAndGlyphs">Only Good Lab</text></svg></div></footer>'''
MEGA1 = J(f'<div><p>{ic(g[2])}{g[1]}</p>{J(f"""<a href="#how" data-jump="how:{i}-{k}"><b>{s[1]}</b><span>{s[2]}</span></a>""" for k,s in enumerate(g[4]))}</div>' for i,g in enumerate(TOUR))
SV = [("Websites","Landing pages, company sites and online shops"),("Social","Posts, carousels and campaign visuals"),("Video","Reels, product videos and shoots"),("Branding","Logos, menus, packaging and more")]
MEGA2 = J(f'<div><a class="sv" href="#services" data-jump="services:{i}" style="--c:{SCENES[i][2]}">{ic(SCENES[i][1])}<b>{t}</b><span>{d}</span></a></div>' for i,(t,d) in enumerate(SV))
nav = f'''<a class="skip" href="#main">Skip to content</a><header class="nav" data-nav><div class="ann"><a href="#plans">Not ready for a monthly plan? <b>Try a Launch Sprint for RM599 {ic("arrow-right")}</b></a><button type="button" aria-label="Close this message" data-ann>{ic("x")}</button></div>
<div class="bar"><div class="wrap"><a class="logo" href="#top" aria-label="Only Good Lab, back to top">{mark()}<span>Only Good Lab</span></a>
<nav aria-label="Main"><button type="button" data-mega="1" aria-expanded="false">Workspace {ic("chevron-down")}</button><button type="button" data-mega="2" aria-expanded="false">Services {ic("chevron-down")}</button><a href="#work">Work</a><a href="#plans">Plans</a></nav>
<div class="acts"><button type="button" class="btn small ghost" data-start="Demo">Book a demo</button>{start("Get started", cls="btn small")}<button type="button" class="burger" aria-label="Menu" aria-expanded="false" data-burger><i></i><i></i></button></div></div>
<div class="mega"><div class="mega-in" data-m="1"><div class="wrap g4">{MEGA1}</div></div><div class="mega-in" data-m="2"><div class="wrap g4">{MEGA2}</div></div></div></div><i class="shade"></i></header>
<div class="drawer" data-drawer aria-hidden="true"><div>{J(f'<div class="fcol"><button type="button" aria-expanded="false">{t}{ic("chevron-down","cv")}</button><div class="fl"><ul>{J(f"<li>{a(x,h)}</li>" for x,h in l)}</ul></div></div>' for t,_,l in COLS[:2])}<a class="dl" href="#plans">Plans</a><a class="dl" href="#work">Work</a><a class="dl" href="#questions">Questions</a></div><p><button type="button" class="btn ghost" data-start="Demo">Book a demo</button>{start("Get started")}</p></div>'''
OPT = ["7-Day Launch Sprint","Core Pass","Full-Stack Pass","Demo"]; ONAME = {"7-Day Launch Sprint":("Launch Sprint","RM599 once"),"Core Pass":("Core Pass","RM3,200 a month"),"Full-Stack Pass":("Full-Stack Pass","RM4,800 a month"),"Demo":("Show me first","A free demo")}
dialogs = f'''<dialog class="dlg" id="start" aria-labelledby="st"><form method="dialog" novalidate><button type="button" class="x" data-close aria-label="Close">{ic("x")}</button><h2 id="st">Let’s get you started</h2><p class="sub">Three quick answers, then we carry on together on WhatsApp.</p>
<fieldset><legend>What fits you best?</legend><div class="opts">{J(f'<label><input type="radio" name="plan" value="{o}"{" checked" if o=="Demo" else ""}><span><b>{ONAME[o][0]}</b><em>{ONAME[o][1]}</em></span></label>' for o in OPT)}</div></fieldset>
<div class="pair"><label>Your name<input name="who" autocomplete="name" required></label><label>Your business<input name="biz" autocomplete="organization"></label></div><label>What do you need made?<textarea name="need" rows="3" placeholder="A website for our new clinic, or three posts for a sale"></textarea></label>
<p class="err" role="alert"></p><button class="btn big" type="submit">{WAI}Continue on WhatsApp</button><small>Nothing is stored on this page. Your answers open in WhatsApp and you press send.</small></form></dialog>
<dialog class="film" id="film" aria-label="How the workspace works"><button type="button" class="x" data-close aria-label="Close">{ic("x")}</button><div class="film-box"><video playsinline muted preload="none" controls poster="{{R}}{A}ask-service.webp" data-src="{{R}}{A}tour.mp4"></video></div><div class="film-steps">{J(f'<button type="button" data-at="{t}"><i><b></b></i>{n}</button>' for t,n in ((0,"Send a brief"),(12.8,"Ask for a change"),(20.7,"The team updates it"),(29.7,"Compare and approve"),(42.5,"Collect the files")))}</div></dialog>
<div class="stick" data-stick><p><b>From RM599</b><span>Try one job first</span></p>{start("Get started", cls="btn small")}</div><a class="wa" href="{D.WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WAI}</a>'''

body = f'''<span id="top"></span>{nav}<main id="main">{hero}<div class="sheet s-first" data-theme="light">{tour}{feat}</div>{globe}<div class="sheet lift">{perks}</div>{folder}{chat}<div class="sheet lift">{wall}</div>{plans}<div class="sheet lift s-last">{faq}{launch}</div></main>{footer}{dialogs}'''
S.page("index.html", "Only Good Lab | Your whole creative team in one place", "Websites, social, video and branding from one team. Send a brief, review the work and collect your files in one simple workspace, from RM3,200 a month.", body)
S.write()
