"""Copies the main site into v1/ so it has its own link next to v2, v3 and v4.

Never edit v1/ by hand: change the main site, then run build.py (which calls this).
Pages share the repo's assets folder. Page-to-page links stay inside v1/.
"""
import os, re, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "v1")
def main():
    pages = [f for f in os.listdir(ROOT) if f.endswith(".html")]
    for d in ("work", "journal", "legal"):
        pages += [f"{d}/{f}" for f in os.listdir(os.path.join(ROOT, d)) if f.endswith(".html")]
    shutil.rmtree(OUT, ignore_errors=True)
    for p in pages:
        h = open(os.path.join(ROOT, p), encoding="utf-8").read()
        h = re.sub(r'(?<=["\s,(])((?:\.\./)*)assets/', r'../\1assets/', h)
        if 'name="robots"' not in h:
            h = h.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
        f = os.path.join(OUT, p); os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "w", encoding="utf-8").write(h)
    print("v1", len(pages), "pages")
if __name__ == "__main__": main()
