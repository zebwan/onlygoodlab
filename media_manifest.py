# -*- coding: utf-8 -*-
"""
Source media -> web slug mapping, read by compress_media.py.

`src` paths point at the ORIGINAL export masters, which stay outside the repo.
Only the compressed output is committed. Re-point `src` if the originals move.

Brands were read off the creatives themselves. Where a caption states a fact
(a price, a claim, a date) it is copied from the artwork, not invented.
"""
import os

HOME = os.path.expanduser("~")
DL = os.path.join(HOME, "Downloads")
ZIP = ("/private/tmp/claude-501/-Users-mysense-Desktop/"
       "8a0a0af3-8ed3-4884-af62-c8d227e6570c/scratchpad/media/zip")

# --------------------------------------------------------------- video ----
# preview_start seconds in, so the 6s grid loop opens on something legible
# rather than a fade-up from black.
VIDEOS = [
    {"slug": "perioq-unboxing",  "src": f"{DL}/Perioq Unboxing + Cooking Reels.mp4",            "preview_start": 4},
    {"slug": "road-opening",     "src": f"{DL}/Road Opening Ceremony.mp4",                      "preview_start": 8},
    {"slug": "pferd-reels-1",    "src": f"{DL}/Pferd Reels 1.mp4",                              "preview_start": 3},
    {"slug": "pferd-reels-2",    "src": f"{DL}/Pferd Reels 2.mp4",                              "preview_start": 3},
    {"slug": "bon-craftsmen",    "src": f"{DL}/Why We Call Ourselves Craftsmen of Good Living.mp4", "preview_start": 5},
    {"slug": "redawn-magdrain",  "src": f"{DL}/Redawn Magdrain Showcase.mp4",                    "preview_start": 4},
    {"slug": "aum-ads",          "src": f"{DL}/AUM Ads Reels.mp4",                               "preview_start": 3},
    {"slug": "jalyoga-trial",    "src": f"{ZIP}/Past Works (Reels)/Health & Lifestyle/Jal Yoga RM99 Trial Class(4).mp4", "preview_start": 4},
    {"slug": "moobo-interview",  "src": f"{ZIP}/Past Works (Reels)/Products/Moobo Street Interview.mp4", "preview_start": 6},
    {"slug": "pferd-paddleball", "src": f"{ZIP}/Past Works (Reels)/Products/Pferd Paddle Ball.mp4", "preview_start": 3},
    {"slug": "jalyoga-flashsale","src": f"{ZIP}/Past Works (Visuals)/Jal Yoga/2024/Ads/November/Video/Jal Yoga Flash Sale Ads.mp4", "preview_start": 2},
    {"slug": "hb-verichana",     "src": f"{ZIP}/Past Works (Visuals)/Health & Beyond/2025/12. December/Ads/H&B Verichana New Year Promo/H&B Verichana New Year Promo.mp4", "preview_start": 4},
    {"slug": "sehm-christmas",   "src": f"{ZIP}/Past Works (Visuals)/Setia EcoHill Mall/Design Retainer/Oct 14 (10 units)/SEHM Christmas 2024/1080 x 1920 px/SEHM Christmas 2024 (A4) (1920 x 1080 px) (1080 x 1920 px).mp4", "preview_start": 1},
    {"slug": "hb-merdeka",       "src": f"{ZIP}/Past Works (Visuals)/Health & Beyond/2025/8. August 2025/Post/h&b merdeka post.mp4", "preview_start": 2},
    {"slug": "hb-bundle",        "src": f"{ZIP}/Past Works (Visuals)/Health & Beyond/2025/8. August 2025/Post/h&B bundle wellness promo post.mp4", "preview_start": 1},
]

# -------------------------------------------------------------- visuals ---
# `11 (1).png` is byte-identical to `11.png` and is skipped.
VISUALS = [
    {"slug": "bon-merdeka",      "src": f"{DL}/11.png"},
    {"slug": "bon-craftsmen",    "src": f"{DL}/13.png"},
    {"slug": "bon-connected",    "src": f"{DL}/9.png"},
    {"slug": "ciner8-morning",   "src": f"{DL}/2.png"},
    {"slug": "ciner8-energy",    "src": f"{DL}/3 (1).png"},
    {"slug": "ciner8-sharing",   "src": f"{DL}/6.png"},
    {"slug": "dpfix-christmas",  "src": f"{DL}/Complimentary (2).png"},
    {"slug": "dpfix-breathe",    "src": f"{DL}/POST 1 (1).png"},
    {"slug": "dpfix-protect",    "src": f"{DL}/POST 6.png"},
    {"slug": "easyeat-ready",    "src": f"{DL}/POST 1.png"},
    {"slug": "easyeat-clean",    "src": f"{DL}/POST 3.png"},
    {"slug": "easyeat-seconds",  "src": f"{DL}/POST 4.png"},
    {"slug": "hb-burnout",       "src": f"{ZIP}/Past Works (Visuals)/Health & Beyond/2025/8. August 2025/Post/7.png"},
    {"slug": "jalyoga-1111",     "src": f"{ZIP}/Past Works (Visuals)/Jal Yoga/2024/Ads/November/Old/8(1).png"},
    {"slug": "kls-ultrasound",   "src": f"{ZIP}/Past Works (Visuals)/Klinik Len Seng/Ads/2024/October 24/Chinese/2.png"},
    {"slug": "kls-xray",         "src": f"{ZIP}/Past Works (Visuals)/Klinik Len Seng/Ads/2024/October 24/Chinese/4.png"},
    # 12000x8000 event photography — larger cap, these are the only landscape stills
    {"slug": "sehm-opening-1",   "src": f"{ZIP}/Past Works (Visuals)/Setia EcoHill Mall/2025/12.December 2025/Photos/DSC06907.jpg", "max_w": 1800},
    {"slug": "sehm-opening-2",   "src": f"{ZIP}/Past Works (Visuals)/Setia EcoHill Mall/2025/12.December 2025/Photos/DSC06976.jpg", "max_w": 1800},
    {"slug": "sehm-opening-3",   "src": f"{ZIP}/Past Works (Visuals)/Setia EcoHill Mall/2025/12.December 2025/Photos/DSC07070.jpg", "max_w": 1800},
]
