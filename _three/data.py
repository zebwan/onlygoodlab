# -*- coding: utf-8 -*-
"""Shared words and work for the three extra OGL sites (v2, v3, v4).
Everything factual comes from ../content.py (company profile, rate card, supplied portfolio).
Added here: the brand groupings, which the main site shows piece by piece."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import content as C

S = dict(C.SITE)
S["phone"] = S["phone_display"]
S["reg"] = S["entity"] + " " + S["entity_no"]
S["description"] = "A digital creative studio in Kota Damansara, Selangor. Branding, websites, video and social media for small and medium-sized businesses."
WA = "https://wa.me/601115456770"
IG = "https://www.instagram.com/onlygoodlab"

WEB = []
for w in C.WEBSITES:
    WEB.append(dict(slug=w["slug"], title=w["title"], client=w["client"], kind=w["kind"], year=w["year"], caption=w["caption"], href=w["href"], image=w["image"], type="Website"))
WEBBY = {w["slug"]: w for w in WEB}

BRANDS = [
 ("bon", "BÖN Estates", "Property", ["bon-connected", "bon-craftsmen", "bon-merdeka"], ["bon-craftsmen"],
  "Social posts and a brand film for a property developer, from location stories to a Merdeka greeting."),
 ("ciner8", "Ciner8", "Supplements", ["ciner8-sharing", "ciner8-morning", "ciner8-energy"], [],
  "Campaign visuals for a daily supplement: the morning routine, steady energy and a reason to share."),
 ("easyeat", "EasyEat", "Food & Beverage", ["easyeat-ready", "easyeat-seconds", "easyeat-clean"], [],
  "Launch visuals for ready-to-eat chicken, from the first teaser to the product story."),
 ("dpfix", "DP Fix", "Home services", ["dpfix-breathe", "dpfix-protect", "dpfix-christmas"], [],
  "Service campaigns for air-conditioning and mattress cleaning, plus a Christmas post."),
 ("jalyoga", "Jal Yoga", "Fitness", ["jalyoga-1111"], ["jalyoga-trial", "jalyoga-flashsale"],
  "An 11.11 sale visual, a trial class reel and flash sale video ads for a yoga studio."),
 ("health-beyond", "Health & Beyond", "Wellness", ["hb-burnout"], ["hb-verichana", "hb-bundle", "hb-merdeka"],
  "Awareness posts and short videos for a treatment and wellness centre."),
 ("setia-ecohill", "Setia EcoHill Mall", "Retail", ["sehm-opening-1", "sehm-opening-2", "sehm-opening-3"], ["sehm-christmas"],
  "Event photography for the AEON Style opening, and the mall's Christmas 2024 campaign."),
 ("pferd", "Pferd", "Products", [], ["pferd-reels-1", "pferd-paddleball", "pferd-reels-2"],
  "Product reels for an equestrian and sports clothing label."),
 ("klinik-len-seng", "Klinik Len Seng", "Healthcare", ["kls-ultrasound", "kls-xray"], [],
  "Chinese-language ads for the clinic's ultrasound and X-ray services."),
 ("reels", "More reels", "Products", [], ["perioq-unboxing", "moobo-interview", "redawn-magdrain", "aum-ads", "road-opening"],
  "Unboxings, street interviews, product showcases and ceremony coverage for Perioq, Moobo, Redawn, AUM and AEON Style."),
]
VIS = {v["slug"]: v for v in C.VISUALS}
VID = {v["slug"]: v for v in C.VIDEOS}
def vis(s): return f"assets/img/visuals/{s}.webp"
def poster(s): return f"assets/img/video/{s}.webp"
def reel(s): return f"assets/video/{s}.mp4"
def preview(s): return f"assets/video/{s}-preview.mp4"
BRAND = [dict(slug=a, title=b, sector=c, visuals=d, videos=e, caption=f, type=("Social & video" if d and e else "Video" if e else "Social"),
              image=(vis(d[0]) if d else poster(e[0]))) for a, b, c, d, e, f in BRANDS]
BRANDBY = {b["slug"]: b for b in BRAND}

# ---------------------------------------------------------------- the words
# One set of wording for every version. All of it comes from the main site
# (content.py and build.py), so change it there and rebuild. same_words.py checks it.
import importlib.util as _u, re as _re, html as _h
_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
_s = _u.spec_from_file_location("ogl_v1_build", os.path.join(_ROOT, "build.py")); _b = _u.module_from_spec(_s); _s.loader.exec_module(_b)
def meta(page):
    """Browser title and description of the same page on the main site."""
    t = open(os.path.join(_ROOT, page), encoding="utf-8").read()
    return tuple(_h.unescape(_re.search(p, t).group(1)) for p in (r"<title>([^<]*)</title>", r'<meta name="description" content="([^"]*)"'))
NAV = C.NAV
LEGAL_NAV = [x for x in C.LEGAL_NAV if x[0] != "404"]
AGENCY = "We Are Your Digital Agency"
H1A, H1B = C.HOME_HERO["h1_line1"], C.HOME_HERO["h1_line2"]
TAG = S["tagline"]
CLARITY = C.HOME_STATEMENT["lines"]
CLARITY_P = C.HOME_STATEMENT["body"]
GROWTH_H, GROWTH_P, HOW_BTN = C.HIGHLIGHT["kicker"], C.HIGHLIGHT["body"], C.HIGHLIGHT["cta"][0]
WHAT, WHAT_P = "What we do", "A small number of services, executed with discipline and consistency."
SERVICES = [dict(key=k, name=x["name"], line=x["blurb"], items=x["items"]) for k, x in zip(("creative", "digital", "ongoing"), C.SERVICES)]
WHY, WHY_H, WHY_P = "Why choose us", "Partnership, not just projects.", "We focus on a small number of services and execute them with discipline."
BENEFITS = [(b["title"], b["body"]) for b in C.BENEFITS]
PROCESS = C.PROCESS
RATES_H, RATES_P = "Published rates. No hidden fees.", "The complete rate card covers websites, ads, video and brand work."
FAQ, FAQ_H, FAQ_P = C.FAQ, "Quick, clear answers.", "The questions clients ask before we start."
CUSTOM_H, CUSTOM_P = "Need something custom?", "Need something outside the box? We've got you."
A = C.ABOUT
IND, IND_K, IND_H, IND_P = C.INDUSTRIES, "Where we have worked", "Twelve industries, one way of working.", "The share of our work by sector, as recorded in our company profile."
WORK_K, WORK_H = "Selected work", "Work built in the Lab."
WORK_P = f"Websites, visuals and video, made for brands across {len(set(v['sector'] for v in C.VISUALS + C.VIDEOS))} sectors."
STAT_H = "Behind every statistic is a business that needed clarity."
LIVE_H, LIVE_P = C.WEB_GROUPS[0][1:]
CON_H, CON_P = C.WEB_GROUPS[1][1:]
VIS_H, VIS_P = "Design that holds a feed together.", "Campaign and social work across property, wellness, retail and F&B."
VID_H, VID_P = "Made to stop the scroll.", "Product reels, brand films and event coverage."
JOUR_K, JOUR_H, JOUR_P = "Journal", "Notes from the Lab.", "Writing on branding, digital foundations and how we build."
JOUR_HOME, JOUR_HOME_P = "Straight from the Lab.", "Notes on branding, digital foundations and the work we build."
CTA_K, CTA_H, CTA_P = C.CTA["eyebrow"], C.CTA["title"], C.CTA["body"]
BOOK, PRICES, ALLWORK, VIEWWORK, PLANS, READ = "Book a call", "See pricing", "View all work", "View our work", "Explore plans", "Read the journal"
CON = C.CONTACT
CON_H1 = CON["h1_1"] + " " + CON["h1_2"]
NEWS_H, NEWS_P, NEWS_S = C.NEWSLETTER["title"], C.NEWSLETTER["body"], C.NEWSLETTER["small"]
OPEN = "Open for projects"
FOOT_P = "Only Good Lab is a digital creative studio working with small and medium-sized businesses on branding, websites and ongoing creative support."
OPERATED = f"Operated by {S['entity']} ({S['entity_no']})."
COPYR = "© 2026 Only Good Lab — All rights reserved."
METRICS = [(f"{m['to']}{m['suffix']}", m["label"]) for m in C.METRICS]
NOTES = [dict(slug=j["slug"], title=j["title"], kind=j["cat"], read=j["read"], date=j["date"], intro=j["excerpt"], body=j["body"]) for j in C.JOURNAL]
PRICING = C.PRICING
RATE_K, RATE_H = "Rate card", "Published rates."
UNITS = next(p["units"] for p in PRICING if p["key"] == "brand")
LEGAL_D = "Last updated 29 September 2026."
LEGAL = {k: (t, list(b) + [("Contact", f"Questions about this page: {S['email']} or {S['phone']}.")]) for k, (t, b) in _b.LEGAL_BODIES.items()}
def kind(p):
    """What a project is called, the same everywhere."""
    if p["type"] == "Website": return "Concept" if p["kind"] == "concept" else "Live website"
    return "Visuals and video" if p["visuals"] and p["videos"] else "Video" if p["videos"] else "Visuals"
def line(p):
    """One sentence on what kind of work it is, taken from the main site's Work page."""
    if p["type"] == "Website": return (CON_P if p["kind"] == "concept" else LIVE_P) + "."
    return f"{VIS_H} {VIS_P}" if p["visuals"] else f"{VID_H} {VID_P}"
def facts(p):
    """The same fact list the main site's project pages use."""
    if p["type"] == "Website": return [("Client", p["client"]), ("Year", p["year"]), ("Type", "Website"), ("Studio", S["name"])]
    return [("Client", p["title"]), ("Type", kind(p)), ("Studio", S["name"])]

# what kind of business each website is for (the live ones only carry the client's name)
SECTOR = {"motosaka": "Automotive detailing", "9ners": "Car and bike detailing", "nelfar": "Property management", "aksb": "Highway engineering"}
for _p in WEB: _p["sector"] = SECTOR.get(_p["slug"], _p["client"])
