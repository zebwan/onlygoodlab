#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Give the downloaded template assets readable names.

The originals come from the Arpeggio template as content-hash filenames. This
maps each one to the role it plays, so the markup reads sensibly and the client
can see at a glance which files to replace. Run once; it is idempotent.

Every image here is TEMPLATE PLACEHOLDER material, retained on the client's
instruction ("keep the template ones, cause i wanna put new ones later").
"""
import os, shutil

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/img")

MAP = {
    # hero
    "ZONJFsb6qvHbr3qYd9EEQmWTI0.jpg": "hero.jpg",
    "dHtsWyw1OkKQWhvA3Lw3juGsIfY.jpg": "hero-alt.jpg",
    # statement collage (the scattered cards behind the sticky headline)
    "7hKW1D2Z66jCTMhiIhocF4qAQkM.jpeg": "collage-1.jpg",
    "B8OCk06RO4GmIcu5CmKkN88tQjE.jpeg": "collage-2.jpg",
    "84O1PXpsg97c53yMNb7jWGUvE0.jpeg":  "collage-3.jpg",
    "m2fx9hnfkcanKhogi1JvDymBSBk.jpeg": "collage-4.jpg",
    "8lp0N4wGalcaQ8pt6vRyCOwg8.jpeg":   "collage-5.jpg",
    "SK1GJ7nBDzWaswVvdhQgBA.jpeg":      "collage-6.jpg",
    # work rows
    "zdq2kOaby07TtfUL0I8qCKshVTs.jpeg": "work-boreal.jpg",
    "gTQBmB5PROzhcHoImpqxZ2btuE.jpeg":  "work-stride.jpg",
    "9vY7DNMWp9tCsWhKr5bgIp3VKM4.jpeg": "work-velocity.jpg",
    # benefits bento
    "kMKd9NTvf9O2me1pvCl9a31nIXc.jpg":  "benefit-plans.jpg",
    "dYt9qWfUVyoLg8A9R9c2qRsm1OI.jpeg": "benefit-pricing.jpg",
    "KKPNqFmYKU78dG8kH5H2wLfBfL4.png":  "benefit-dashboard.png",
    "mi6FmwszrjhrjwyFZ8sNs4ziPQ.jpeg":  "abstract-1.jpg",
    "qVSaqR2OeYk0QOzBxoRhDhlEius.jpeg": "abstract-2.jpg",
    "HlMCaxXBIb4gEhqdY2SU8gXY.jpeg":    "abstract-3.jpg",
    # faq / about photography
    "ijL9Q3PG9g3R6PTARFjsLesDBU.jpeg":  "faq.jpg",
    "Zl5VwPMnVv9Fdse4ezcp9OQmk.jpeg":   "studio.jpg",
    "IghUEBaXpIGtCVxOruDBuHtavPA.jpeg": "about-1.jpg",
    "ZlPtxSMUZxnXeIIN6vosudMPA.jpeg":   "about-2.jpg",
    "I0RlbeWBF9Juc3YhcLVts6RRDA.jpeg":  "about-3.jpg",
    # journal cards
    "zXlDZ1dgrl8tuApqqAo8e6Utumo.jpeg": "journal-1.jpg",
    "rqCVfLnFzHvBhssFlJGSeSIff4U.jpeg": "journal-2.jpg",
    "fhzk6SLsvsdAQCWSJfM5OXQTERg.png":  "journal-3.jpg",
    "9Z5aXfRedzw4zQn06M31oVPQ8.jpg":    "journal-4.jpg",
    "PIxpbFpiHq656ZNK0IU4R8BLA.jpg":    "journal-5.jpg",
    "AvA1cgyFsNBzB5fQS5lTHrLbWrc.jpg":  "journal-6.jpg",
    # testimonial portraits
    "XiIfSvRwRK70JwYw4eKJvLe31TQ.jpeg": "person-1.jpg",
    "m63rfuRpZs7T0cj9ZkxsefM9c4.jpeg":  "person-2.jpg",
    "LQE9zAV3E0j3FdIaWQHoNPoYcs.jpeg":  "person-3.jpg",
    "iPOHoy2h1Qc5n8G5ICwcHNkbmQ.png":   "person-4.png",
    "foCyFuBcfsZ1Kl4vVIxiwgqc.png":     "person-5.png",
    "VW5U5r7eyAbBwu5vKp9TIZFxzlk.png":  "person-6.png",
    "fWEZGEXg2taT7tg5f5ADxk6REc.png":   "person-7.png",
}

def main():
    made = kept = missing = 0
    for src, dst in MAP.items():
        s, d = os.path.join(IMG, src), os.path.join(IMG, dst)
        if os.path.exists(d):
            kept += 1
        elif os.path.exists(s):
            shutil.copy(s, d); made += 1
        else:
            missing += 1
            print(f"  missing source: {src}")
    print(f"mapped {made} new, {kept} already present, {missing} missing")

if __name__ == "__main__":
    main()
