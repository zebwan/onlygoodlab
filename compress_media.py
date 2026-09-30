#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Only Good Lab — media compression.

Turns the client's export masters (4K, 25-47 Mbps) into web deliverables.
Run it again any time new work is added; it skips anything already built.

    python3 compress_media.py

For each source video it produces three files:
  assets/video/<slug>.mp4          full reel, 1080 wide, CRF 30, AAC 96k  (~8 MB)
  assets/video/<slug>-preview.mp4  6s silent loop for the grid            (~0.3 MB)
  assets/img/video/<slug>.webp     poster frame                          (~35 KB)

The preview is what the page autoplays. The full reel carries preload="none",
so it costs nothing until someone actually clicks it.
"""
import os, subprocess, sys, json, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
VID_OUT = os.path.join(ROOT, "assets/video")
POSTER_OUT = os.path.join(ROOT, "assets/img/video")
IMG_OUT = os.path.join(ROOT, "assets/img/visuals")

# --- encode settings -------------------------------------------------------
FULL_W      = 1080   # long edge of the short dimension; vertical reels stay 1080x1920
FULL_CRF    = 30
PREVIEW_W   = 720
PREVIEW_CRF = 32
PREVIEW_SEC = 6
FPS         = 30


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-800:])


def probe(path):
    out = subprocess.run([FFMPEG.replace("ffmpeg", "ffprobe"), "-v", "quiet",
                          "-print_format", "json", "-show_format", "-show_streams", path],
                         capture_output=True, text=True).stdout
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    return {"dur": float(d["format"].get("duration", 0)),
            "size": int(d["format"]["size"]),
            "w": v["width"] if v else 0, "h": v["height"] if v else 0}


def encode_video(src, slug, preview_start=0.0):
    """Full reel + silent preview loop + poster. Returns a stats dict."""
    os.makedirs(VID_OUT, exist_ok=True)
    os.makedirs(POSTER_OUT, exist_ok=True)
    info = probe(src)
    vertical = info["h"] >= info["w"]
    # scale the SHORT edge so vertical reels land at 1080x1920, landscape at 1920x1080
    scale_full = f"scale={FULL_W}:-2" if vertical else f"scale=-2:{FULL_W}"
    scale_prev = f"scale={PREVIEW_W}:-2" if vertical else f"scale=-2:{PREVIEW_W}"

    full = os.path.join(VID_OUT, f"{slug}.mp4")
    prev = os.path.join(VID_OUT, f"{slug}-preview.mp4")
    post = os.path.join(POSTER_OUT, f"{slug}.webp")

    if not os.path.exists(full):
        run([FFMPEG, "-y", "-v", "error", "-i", src,
             "-vf", f"{scale_full},fps={FPS}",
             "-c:v", "libx264", "-preset", "slow", "-crf", str(FULL_CRF),
             "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "96k", "-ac", "2",
             "-movflags", "+faststart", full])

    if not os.path.exists(prev):
        run([FFMPEG, "-y", "-v", "error", "-ss", str(preview_start), "-t", str(PREVIEW_SEC),
             "-i", src, "-vf", f"{scale_prev},fps={FPS}",
             "-c:v", "libx264", "-preset", "slow", "-crf", str(PREVIEW_CRF),
             "-profile:v", "high", "-pix_fmt", "yuv420p", "-an",
             "-movflags", "+faststart", prev])

    if not os.path.exists(post):
        tmp = os.path.join(POSTER_OUT, f"{slug}.png")
        run([FFMPEG, "-y", "-v", "error", "-ss", str(preview_start + 1), "-i", src,
             "-frames:v", "1", "-vf", scale_prev, tmp])
        from PIL import Image
        im = Image.open(tmp).convert("RGB")
        im.save(post, "WEBP", quality=80, method=6)
        os.remove(tmp)

    return {"src": info["size"], "full": os.path.getsize(full),
            "prev": os.path.getsize(prev), "post": os.path.getsize(post),
            "dur": info["dur"], "w": info["w"], "h": info["h"]}


def encode_image(src, slug, max_w=1400, quality=82):
    """Social/ad creative -> WebP at a sane size."""
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None          # the event photos are 12000x8000
    os.makedirs(IMG_OUT, exist_ok=True)
    dst = os.path.join(IMG_OUT, f"{slug}.webp")
    if os.path.exists(dst):
        return {"src": os.path.getsize(src), "out": os.path.getsize(dst)}
    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.save(dst, "WEBP", quality=quality, method=6)
    return {"src": os.path.getsize(src), "out": os.path.getsize(dst)}


if __name__ == "__main__":
    import media_manifest as M
    tot_src = tot_out = 0

    print("== video ==")
    for item in M.VIDEOS:
        if not os.path.exists(item["src"]):
            print(f"  MISSING {item['src']}"); continue
        s = encode_video(item["src"], item["slug"], item.get("preview_start", 0))
        out = s["full"] + s["prev"] + s["post"]
        tot_src += s["src"]; tot_out += out
        print(f"  {item['slug']:28s} {s['src']/1e6:>7.1f} MB -> {out/1e6:>6.2f} MB "
              f"({100 - out / s['src'] * 100:>4.1f}% smaller)  {s['dur']:>5.1f}s {s['w']}x{s['h']}")

    print("\n== visuals ==")
    for item in M.VISUALS:
        if not os.path.exists(item["src"]):
            print(f"  MISSING {item['src']}"); continue
        s = encode_image(item["src"], item["slug"], item.get("max_w", 1400))
        tot_src += s["src"]; tot_out += s["out"]
        print(f"  {item['slug']:28s} {s['src']/1e6:>7.2f} MB -> {s['out']/1e6:>6.2f} MB")

    print(f"\ntotal {tot_src/1e6:.0f} MB -> {tot_out/1e6:.1f} MB "
          f"({100 - tot_out / max(1, tot_src) * 100:.1f}% smaller)")
