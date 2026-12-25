"""Checks that v2, v3 and v4 say what the main site says.

Every sentence on their pages must appear on the main site. Short labels a layout needs
(Menu, Next, Drag & Drop...) are listed below; brand captions come from data.py.
"""
import glob, html, os, re, sys
from html.parser import HTMLParser
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D
UI = """menu|close|close menu|skip to content|next project|prev|next|next →|back|play|play with sound|submit|send by email|all|filter|drag & drop|back to top ↑|scroll to explore ↓|ogl|only good|lab
← hover to move →|← drag to move →|(newsletter)|your email|view|newsletter|visuals and video|live website|concept|industries|50+|12|0%|services|quick,|clear answers.|journal|legal|satisfied|clients|only good lab|50+satisfied|12industries
nothing is stored here. the last step opens whatsapp or your email app with your answers filled in.|project""".replace("\n", "|").split("|")
def norm(t): return re.sub(r"\s+", " ", html.unescape(t).replace("’", "'").replace("\xa0", " ")).strip().lower()
class P(HTMLParser):
    def __init__(s): super().__init__(); s.skip = 0; s.out = [""]
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in ("script", "style", "svg", "textarea"): s.skip += 1
        if t in ("h1","h2","h3","p","li","a","button","div","section","summary","label","dt","dd","legend"): s.out.append("")
        else: s.out[-1] += " \x01"
    def handle_endtag(s, t):
        if t in ("script", "style", "svg", "textarea"): s.skip -= 1
        if t in ("h1","h2","h3","p","li","a","button","div","section","summary","label","dt","dd","legend"): s.out.append("")
    def handle_data(s, d):
        if not s.skip: s.out[-1] += d
def texts(f):
    h = open(f, encoding="utf-8").read(); p = P(); p.feed(h[h.find("<body"):]); return [norm(x) for x in p.out if norm(x.replace("\x01", ""))]
MASTER = [f for f in glob.glob(R + "/*.html") + glob.glob(R + "/work/*.html") + glob.glob(R + "/journal/*.html") + glob.glob(R + "/legal/*.html")]
squash = lambda t: re.sub(r"[^a-z0-9%+&@]", "", t)
own = " ".join(b["caption"] + " " + b["title"] + " " + b["sector"] for b in D.BRAND)
big = squash(norm(" ".join(" ".join(texts(f)) for f in MASTER) + " " + own))
ok = {squash(u) for u in UI}
bad = {}
for v in ("v2", "v3", "v4"):
    fs = glob.glob(f"{R}/{v}/**/*.html", recursive=True)
    for f in fs:
        for t in texts(f):
            t = re.sub(r"\(?project \d+\)?|\(\d+\)", "", t)
            t = t.replace(", ", " \x01") if len(t) < 80 else t
            # labels that only touch each other (a price beside its name) are checked one by one
            if squash(t) not in big and all(squash(x) in big or squash(x) in ok or squash(x).isdigit() or squash(x) == "50+satisfied" for x in t.split("\x01") if squash(x)): continue
            for piece in [t] if squash(t) in big or squash(t) in ok else re.split(r"(?<=[.?!])\s+", t):
                q = squash(piece)
                if q and not q.isdigit() and q not in big and q not in ok: bad.setdefault((v, piece), []).append(os.path.relpath(f, R))
    print(v, len(fs), "pages read")
for (v, t), fs in sorted(bad.items()): print(f"  {v} ({len(fs)}x) {t[:150]!r}  {fs[0]}")
KEY = [D.H1A + D.H1B, D.AGENCY, D.TAG, "".join(D.CLARITY), D.CLARITY_P, D.GROWTH_P, D.WHAT_P, *[x["line"] for x in D.SERVICES], *[i for x in D.SERVICES for i in x["items"]], D.WHY_H, D.WHY_P,
       *[y for x in D.BENEFITS + D.PROCESS for y in x], D.RATES_H, *[y for x in D.FAQ for y in x], D.FAQ_H, D.FAQ_P, D.CUSTOM_H, D.CUSTOM_P, *[D.A[k] for k in ("h1", "intro", "who", "how", "pillars_body")], *[a + b for a, b in D.IND], D.IND_H, D.IND_P,
       D.WORK_H, D.WORK_P, D.VIS_H, D.VIS_P, D.VID_H, D.JOUR_H, D.JOUR_P, D.JOUR_HOME, D.CTA_H, D.CTA_P, D.CON_H1, D.CON["body"], D.NEWS_H, D.NEWS_P, D.NEWS_S, D.OPERATED, D.COPYR, *[m[1] for m in D.METRICS],
       *[i for g in D.PRICING for t in g["tiers"] for i in [t["name"], t["price"], t["best"], *t["items"]]], *[a + b for a, b in D.UNITS], *[x for n in D.NOTES for x in [n["title"], n["intro"], *[z for y in n["body"] for z in y]]]]
for v in ("v2", "v3", "v4"):
    all_ = squash(norm(" ".join(" ".join(texts(f)) for f in glob.glob(f"{R}/{v}/**/*.html", recursive=True))))
    miss = [k for k in KEY if squash(norm(k)) not in all_]; print(v, "has", len(KEY) - len(miss), "of", len(KEY), "key lines; missing:", miss)
print("NOT ON THE MAIN SITE:", len(bad)); sys.exit(bool(bad))
