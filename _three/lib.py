import os, html, hashlib, re, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
e = lambda s: html.escape(str(s), quote=True)
MARK = open(os.path.join(ROOT, "assets/brand/ogl-mark.svg")).read().strip()
MARKP = re.search(r' d="([^"]+)"', MARK).group(1)
def mark(cls="mark"): return MARK.replace("<svg", f'<svg class="{cls}"', 1)
_dim = {}
def dim(p):
    if p not in _dim:
        from PIL import Image
        with Image.open(os.path.join(ROOT, p)) as im: _dim[p] = im.size
    return _dim[p]
class Site:
    def __init__(s, folder, name, fonts, theme):
        s.folder, s.name, s.fonts, s.theme = folder, name, fonts, theme
        s.out = os.path.join(ROOT, folder); s.pages = {}
        s.src = os.path.join(ROOT, "_three", folder)
    def ver(s, f): return hashlib.sha1(open(os.path.join(s.src, f), "rb").read()).hexdigest()[:8]
    def page(s, path, title, desc, body, cls="", scripts=()):
        """path like 'index.html' or 'work/x.html'. In body: {H} = this site's root, {R} = the shared repo root."""
        d = path.count("/"); H = "../" * d; R = "../" * (d + 1)
        doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="{s.theme}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="icon" href="{{R}}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{s.fonts}
<link rel="stylesheet" href="{{H}}style.css?v={s.ver('style.css')}">
<script>document.documentElement.classList.add("js")</script>
</head>
<body class="{cls}">
{body}
<script src="{{R}}assets/js/lenis.min.js" defer></script>
{"".join(f'<script src="{{H}}{f}?v={s.ver(f)}" defer></script>' for f in scripts)}<script src="{{H}}main.js?v={s.ver('main.js')}" defer></script>
</body>
</html>'''
        doc = re.sub(r'>([^<]+)<', lambda m: '>' + re.sub(r"(?<=\w)(?:'|&#x27;)(?=\w)", '’', m.group(1)) + '<', doc)
        s.pages[path] = doc.replace("{H}", H).replace("{R}", R)
    def write(s):
        os.makedirs(s.out, exist_ok=True)
        keep = set(s.pages) | {f for f in os.listdir(s.src) if f.endswith((".css", ".js"))}
        for dp, _, fs in os.walk(s.out):
            for f in fs:
                r = os.path.relpath(os.path.join(dp, f), s.out)
                if r not in keep and r.endswith((".html", ".css", ".js")): os.remove(os.path.join(dp, f))
        for p, h in s.pages.items():
            f = os.path.join(s.out, p); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "w").write(h)
        for f in [f for f in os.listdir(s.src) if f.endswith((".css", ".js"))]: shutil.copy(os.path.join(s.src, f), os.path.join(s.out, f))
        print(s.folder, len(s.pages), "pages")
def img(p, alt="", cls="", lazy=True, extra=""):
    w, h = dim(p)
    return f'<img src="{{R}}{p}" alt="{e(alt)}" width="{w}" height="{h}"' + (f' class="{cls}"' if cls else "") + (' loading="lazy" decoding="async"' if lazy else "") + (" " + extra if extra else "") + ">"
PRE = {"moobo-interview": "assets/three/moobo-interview-preview.mp4"}
def clip(slug, alt="", cls=""):
    """silent grid preview: the file is only fetched when it scrolls into view"""
    return f'<video class="{cls}" data-src="{{R}}{PRE.get(slug, f"assets/video/{slug}-preview.mp4")}" poster="{{R}}assets/img/video/{slug}.webp" muted loop playsinline preload="none" aria-label="{e(alt)}"></video>'
