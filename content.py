import re


def slugify(t):
    """Title -> url slug."""
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

# -*- coding: utf-8 -*-
"""
Only Good Lab — all site copy in one place.

Provenance rules used throughout:
  * VERIFIED  — taken from OGL Company Profile.pdf or OGL Rate Card.pdf.
  * TEMPLATE  — kept from the Arpeggio template on the client's instruction
                ("for our works section, keep the template ones").
  * PLACEHOLDER — template content retained because OGL supplied no equivalent.
                Everything marked PLACEHOLDER must be replaced before launch;
                README.md lists them.
Nothing here is invented.
"""

# ---------------------------------------------------------------- brand ----
SITE = {
    "name": "Only Good Lab",
    "short": "OGL",
    "established": "2025",
    "email": "hello@onlygoodlab.com",                 # VERIFIED
    "phone_display": "+60 11-1545 6770",              # VERIFIED
    "phone_href": "+601115456770",
    "whatsapp": "601115456770",
    "domain": "onlygoodlab.com",                      # VERIFIED
    "location": "Kota Damansara, Selangor",           # VERIFIED
    "timezone": "Asia/Kuala_Lumpur",
    "tz_label": "Current time zone (GMT+8)",
    "entity": "GOVIRAL DIGITAL SDN BHD",              # VERIFIED (profile p11/p14)
    "entity_no": "201801040129 (1302160-T)",          # VERIFIED
    "tagline": "You bring the story. We'll make sure it's scroll-stopping.",  # VERIFIED
}

NAV = [
    ("Home", "index.html"),
    ("About", "about.html"),
    ("Work", "work.html"),
    ("Pricing", "pricing.html"),
    ("Journal", "journal.html"),
    ("Contact", "contact.html"),
]

LEGAL_NAV = [
    ("Privacy Policy", "legal/privacy-policy.html"),
    ("Terms of Service", "legal/terms-of-service.html"),
    ("Disclaimer", "legal/disclaimer.html"),
    ("404", "404.html"),
]

SOCIALS = [
    ("WA", "Whatsapp", "https://wa.me/601115456770"),
    ("IG", "Instagram", "https://www.instagram.com/onlygoodlab"),
    ("LI", "Linkedin", "https://www.linkedin.com"),
    ("EMAIL", "Email", "mailto:hello@onlygoodlab.com"),
]

# ----------------------------------------------------------------- home ----
HOME_HERO = {
    # OGL's cover composition: a script line sitting above a big caps statement.
    "script": "We Are Your",                                    # VERIFIED (profile cover)
    "script_caps": "Digital Agency",                            # VERIFIED (profile cover)
    "h1_line1": "Build your brand,",                            # VERIFIED (rate card p8)
    "h1_line2": "made in the Lab.",                             # VERIFIED (rate card p8)
    "sub": SITE["tagline"],                                     # VERIFIED
    "wordmark": "Only Good Lab",
    # The hero ground is built in CSS from OGL's own field treatment
    # (rate-card grid + cover gradient + monogram) — no photograph.
}

# The sticky statement panel that follows the hero.
HOME_STATEMENT = {
    "lines": ["Clarity,", "structure,", "and care."],           # VERIFIED (profile p3)
    "body": ("At Only Good Lab, we are committed to doing work properly. We believe good "
             "creative and digital work comes from clarity, structure, and care, not scale "
             "or spectacle."),                                  # VERIFIED (profile p3)
}

# TEMPLATE — client asked to keep the template's project entries as placeholders.
# `cat` maps each project onto the template's own category list so the /work
# filter functions in the demo. The template exposes category as a separate CMS
# field we cannot read, so these are INFERRED from each project's discipline,
# not scraped. They go when the real projects do.
WORKS = [
    {
        "slug": "boreal-vr-headset", "title": "Boreal VR Headset", "client": "Nordvision", "cat": "Product Design",
        "discipline": "VR Headset Product Design", "year": "2024", "date": "December 12, 2024",
        "image": "assets/img/work-boreal.jpg",
        "excerpt": "Product design and launch identity for a consumer VR headset.",
        "services": ["Brand Identity", "Product Design", "Launch Campaign"],
    },
    {
        "slug": "stride-apex", "title": "Stride Apex", "client": "Stride Athletics", "cat": "Product Design",
        "discipline": "Digital Product Design", "year": "2024", "date": "October 11, 2024",
        "image": "assets/img/work-stride.jpg",
        "excerpt": "A training platform rebuilt around a single, legible progress model.",
        "services": ["UX Design", "Design System", "Web Development"],
    },
    {
        "slug": "velocity-motors", "title": "Velocity Motors", "client": "Velocity Motors Group", "cat": "Web Design",
        "discipline": "Automotive Website Revamp", "year": "2024", "date": "October 14, 2024",
        "image": "assets/img/work-velocity.jpg",
        "excerpt": "A configurator-led site revamp for a performance automotive group.",
        "services": ["Web Design", "Motion", "CMS Build"],
    },
    {
        "slug": "frost-tracker", "title": "Frost Tracker", "client": "Avalon Drift", "cat": "Mobile App",
        "discipline": "Winter Sports Companion app", "year": "2024", "date": "September 4, 2024",
        "image": "assets/img/work-frost.jpg",
        "excerpt": "A companion app for backcountry skiers, built around conditions and safety.",
        "services": ["Product Design", "Mobile App", "Brand Identity"],
    },
    {
        "slug": "hoekstra-studio", "title": "Hoekstra Lens", "client": "Hoekstra Studio", "cat": "UI/UX",
        "discipline": "Digital Product Configurator", "year": "2024", "date": "November 3, 2024",
        "image": "assets/img/work-hoekstra.jpg",
        "excerpt": "A made-to-order configurator for a Dutch eyewear studio.",
        "services": ["UI/UX Design", "3D Design", "Web Development"],
    },
    {
        "slug": "mercate-diretto", "title": "Mercato Diretto", "client": "Consorzio Produttori Locali", "cat": "Web Design",
        "discipline": "Digital Marketplace Platform", "year": "2024", "date": "July 19, 2024",
        "image": "assets/img/work-mercate.jpg",
        "excerpt": "A marketplace connecting artisanal producers directly with restaurants.",
        "services": ["Web Design", "Platform Build", "Brand Identity"],
    },
    {
        "slug": "vespa-tours-florence", "title": "Vespa Stories", "client": "Vespa Tours Milano", "cat": "Web Design",
        "discipline": "Tourism Platform Design", "year": "2024", "date": "June 11, 2024",
        "image": "assets/img/work-vespa.jpg",
        "excerpt": "A booking and storytelling platform for a city tour operator.",
        "services": ["Web Design", "Booking Flow", "Motion"],
    },
]

# The work index partitions these: the first four render as full-width "Latest"
# rows, the remaining three as a 2-up grid. Matches the template's own split.
WORK_LATEST = 4

# The template's category filter, verbatim.
WORK_CATEGORIES = ["Categories", "Branding", "UI/UX", "Motion Design", "Digital Campaign",
                   "Product Design", "Web Design", "Mobile App", "Industrial Design",
                   "3D Design", "Framer Development"]

# VERIFIED — profile p10 (70% / 50+) and p9 (12 industries listed on the chart).
METRICS = [
    {"label": "Revenue growth achieved for clients in one year", "to": 70, "suffix": "%"},
    {"label": "Satisfied clients trust us with their ideas", "to": 50, "suffix": "+"},
    {"label": "Industries worked across", "to": 12, "suffix": ""},
    {"label": "Established in Kota Damansara", "to": 2025, "suffix": "", "raw": True},
]

HIGHLIGHT = {                                                   # replaces the template's award block
    "eyebrow": "Performance snapshot",
    "kicker": "Up to 70% revenue growth",
    "body": ("Helped clients achieve up to 70% revenue growth in just one year, and more than 50 "
             "satisfied clients trust us to bring their ideas to life."),   # VERIFIED (profile p10)
    "cta": ("See how we work", "about.html"),
}

INDUSTRIES = [  # VERIFIED — profile p9 cross-industry chart
    ("Finance", "12.5%"), ("Lifestyle", "12.5%"), ("Government Bodies", "9.4%"),
    ("Real Estate", "9.4%"), ("Blockchain", "9.4%"), ("Healthcare", "9.4%"),
    ("Fitness", "6.3%"), ("Oil & Gas", "6.3%"), ("Tourism", "6.3%"),
    ("Food & Beverage", "6.3%"), ("Agriculture", "3.1%"), ("Automotive", "3.1%"),
]

# VERIFIED — profile p3 (three pillars around Discovery), p5, p7, rate card p6.
SERVICES = [
    {
        "num": "{01}", "name": "Creative Foundation",
        "blurb": ("Creative transformation is not reinvention for its own sake. It is bringing "
                  "clarity and consistency to how a business communicates, visually, verbally "
                  "and digitally."),
        "items": ["Digital Branding", "Web & UI/UX Design", "Video Production",
                  "Social Media Content", "Channel Management", "Brand Guidelines"],
    },
    {
        "num": "{02}", "name": "Digital Foundation",
        "blurb": ("In a constantly shifting digital landscape, long-term progress comes from "
                  "structure and consistency. We help businesses stay focused, responsive and "
                  "confident in how they evolve."),
        "items": ["Digital Ads", "Search Engine Optimisation", "E-Commerce & Digital Platforms",
                  "Data Analytics & Business Intelligence", "Technology Consulting",
                  "Implementation & Integration"],
    },
    {
        "num": "{03}", "name": "Ongoing Creative Support",
        "blurb": ("A retainer for businesses that need creative output to keep pace with them. "
                  "Work is built in the Lab, carefully, collaboratively, and with long-term "
                  "clarity in mind."),
        "items": ["Digital Marketing Collateral", "Marketing Collateral", "Stationery",
                  "2D Animation", "Business Cards", "Product Packaging"],
    },
]

# VERIFIED — profile p3 + rate-card FAQ 5.
PROCESS = [
    ("Discovery", "Every project begins with a discovery session to understand your brand, goals and direction before any work starts."),
    ("Creative & Digital Foundation", "Brand, digital and creative systems built to be practical, consistent and long-lasting."),
    ("Review & Delivery", "A fixed number of revision rounds, then final delivery with a clear timeline agreed up front."),
]

BENEFITS = [
    {"title": "Retainer Plans", "tone": "paper", "img": "assets/img/benefit-plans.jpg",
     "body": "Monthly retainer packages with a minimum three-month commitment and monthly billing."},
    {"title": "Transparent Pricing", "tone": "paper", "img": None,
     "body": "A published rate card. Clear inclusions, clear tiers, no hidden fees."},
    {"title": "Built in the Lab", "tone": "blue", "img": None,
     "body": "A small number of services, executed with discipline and consistency."},
    {"title": "Long-Term Partner", "tone": "paper", "img": "assets/img/benefit-pricing.jpg",
     "body": "We work as a long-term partner rather than a one-off vendor."},
]

# VERIFIED — the full rate card, verbatim.
PRICING = [
    {
        "key": "social", "title": "Social Media", "title2": "Management",
        "note": "Retainer only. Minimum 3-month commitment. Monthly billing.",
        "tiers": [
            {"name": "Starter Formula", "price": "RM 1,500", "unit": "/month",
             "best": "Best for brands building a consistent online presence.",
             "items": ["All Meta Platforms (IG & FB)", "9 feed posts per month", "Caption writing",
                       "Visual design static or simple motion", "Monthly performance summary"]},
            {"name": "Growth Formula", "price": "RM 2,500", "unit": "/month", "popular": True,
             "best": "Best for brands ready to grow visibility and engagement.",
             "items": ["All Meta Platforms (IG & FB)", "6 feed posts per month",
                       "3 short-form video Reels", "3 Hybrid Ads, Monitoring and Management",
                       "Monthly insights and optimisation"]},
            {"name": "Advanced Formula", "price": "RM 3,500", "unit": "/month",
             "best": "Best for brands focused on momentum and results.",
             "items": ["All Meta Platforms (IG & FB)", "12 feed posts per month",
                       "3 short-form video Reels", "6 Hybrid Ads, Monitoring and Management",
                       "Monthly strategy review"]},
        ],
    },
    {
        "key": "traffic", "title": "Traffic & Leads", "title2": "Management",
        "note": "Static posts, videos, and Reels to drive awareness and leads.",
        "tiers": [
            {"name": "Starter System", "price": "RM 800", "unit": "/month",
             "best": "Brands testing paid ads with a performance-first approach.",
             "items": ["Up to 3 ads", "Up to 3 content angles", "CVR rate optimisation",
                       "Audience research and campaign setup", "Ads management and optimisation"]},
            {"name": "Growth System", "price": "RM 1,600", "unit": "/month", "popular": True,
             "best": "Best for brands ready to grow visibility and engagement.",
             "items": ["Up to 6 ads", "Up to 6 content angles", "CVR rate optimisation",
                       "Audience research and campaign setup", "Ads management and optimisation"]},
            {"name": "Advanced System", "price": "RM 2,400", "unit": "/month",
             "best": "Best for brands focused on momentum and results.",
             "items": ["Up to 10 ads", "Up to 10 content angles", "CVR rate optimisation",
                       "Audience research and campaign setup", "Ads management and optimisation"]},
        ],
    },
    {
        "key": "web", "title": "Website Design", "title2": "and Development",
        "note": "Project based. 1 year free domain. Launch support.",
        "tiers": [
            {"name": "Landing Page", "price": "RM 2,000", "unit": "project",
             "best": "Low cost, fast launch, and every click becomes your customer lead.",
             "items": ["One-page website", "Copy guidance", "Mobile optimisation",
                       "Layout and structure planning", "Customer inquiry form (WhatsApp / Email / Form)"]},
            {"name": "Custom CMS Page", "price": "RM 2,500", "unit": "project", "popular": True,
             "best": "Brands that value flexibility, identity, and long-term control over their content.",
             "items": ["Up to 5 pages", "Easily editable layout", "Fully custom CMS design",
                       "Dynamic content zones", "CRM & automation integration"]},
            {"name": "Business Website", "price": "RM 4,500", "unit": "project",
             "best": "High investment, but you own your brand, your data, and your future.",
             "items": ["Up to 10 pages", "CMS-ready build", "Order & Inventory Management",
                       "Payment Gateway Integration", "Multi-Product & Inventory Management System"]},
        ],
    },
    {
        "key": "video", "title": "Corporate", "title2": "Commercial",
        "note": "Project based. Clean, purposeful and brand aligned.",
        "tiers": [
            {"name": "Corporate Visual Package", "price": "Per quote", "unit": "",
             "best": "Company profile, corporate presentation, business websites, employer branding.",
             "items": ["Pre-production planning", "Half-day shoot photo or video",
                       "1 main edited video or 20 edited photos", "Final delivery for digital use"]},
            {"name": "Commercial Campaign", "price": "Per quote", "unit": "", "popular": True,
             "best": "Product or service launches, advertising and campaign, social media content, brand awareness.",
             "items": ["Creative concept and direction", "Up to 3 days shoot",
                       "Brand-aligned editing", "Final assets for marketing"]},
        ],
    },
    {
        "key": "brand", "title": "Brand Builder", "title2": "Creative Services",
        "note": "Project-based. Thoughtfully crafted brand foundations.",
        "tiers": [
            {"name": "Junior", "price": "RM 800", "unit": "10 units",
             "best": "A starting allocation for smaller collateral needs.", "items": []},
            {"name": "Executive", "price": "RM 1,200", "unit": "20 units", "popular": True,
             "best": "The common allocation for an active brand rollout.", "items": []},
            {"name": "Senior", "price": "RM 2,400", "unit": "30 units",
             "best": "A full allocation for a complete brand foundation.", "items": []},
        ],
        # VERIFIED — rate card p6 unit table
        "units": [
            ("Digital Marketing Collateral", "1"), ("Marketing Collateral", "1"),
            ("Stationery", "1"), ("2D Animation (5 Seconds GIF)", "2"),
            ("Backdrop Design (Standard Single Slide)", "2"), ("Business Cards (AI File Provided)", "3"),
            ("2D Logo (2 Variations)", "4"), ("Product Packaging (T&C Applied)", "5"),
            ("Landing Page", "10"), ("Illustration", "Quotation Basis"),
            ("Presentation Deck 10 Slides", "Quotation Basis"),
        ],
    },
]

# VERIFIED — rate card p7, verbatim.
FAQ = [
    ("Are paid ads included in the packages?",
     "Paid ads management and monitoring are not included by default. Ads services are available "
     "as an add-on, depending on your needs and budget."),
    ("Is ad spend included in the price?",
     "No. All ad spend is separate and paid directly by the client to the platform."),
    ("How long does each project take?",
     "Timelines vary based on scope, feedback speed, and revisions. A clear timeline will be "
     "shared during the discovery or onboarding stage."),
    ("How many revision rounds are included?",
     "Each project includes a fixed number of revision rounds. Additional revisions can be "
     "arranged if needed."),
    ("How do we get started?",
     "Every project begins with a discovery session to understand your brand, goals, and "
     "direction before any work starts."),
]

# PLACEHOLDER — OGL supplied no testimonials. Kept from the template so the section
# reads correctly; must be replaced with real client quotes before launch.
TESTIMONIALS = [
    ("Noah Kristiansen", "Head of Projects", "TWBE",
     "The team transformed our brand with stunning visuals and innovative designs. Their responsiveness and creativity exceeded our expectations."),
    ("Sophia Williams", "Marketing Manager", "Austrian Air",
     "The innovative approach and fast delivery were exactly what we needed. The team was collaborative and brought our ideas to life beautifully."),
    ("Nicolás Sánchez", "Content Strategist", "Greenbay",
     "The creativity and professionalism were unmatched. Our project was delivered on time and captured exactly what we envisioned."),
    ("Emma Lee Robinson", "Creative Lead", "Bright 5",
     "Transformed our brand with stunning visuals and innovative designs. Their team was responsive and exceeded our expectations."),
    ("Sarah Johnson", "Marketing Director", "BrightWave Media",
     "The innovative approach and attention to detail exceeded our expectations. Their ability to understand our vision made all the difference."),
    ("Lucas Peterson", "Client Services Manager", "Pulse Digital",
     "Working with the team was a game-changer. Their attention to detail and unique design solutions helped elevate our client's brand significantly."),
]

# Written from the rate card. Shared by every version of the site.
JOURNAL = [{'slug': 'how-to-read-our-rate-card',
  'title': 'How to read our rate card',
  'excerpt': 'We publish our prices, so you can plan before you talk to us. Here is what each part means.',
  'date': '25 December 2026',
  'cat': 'Pricing',
  'read': '3 min',
  'image': 'assets/img/journal-1.jpg',
  'body': [('Retainers are monthly',
            'Social Media Management runs as a retainer, billed monthly with a minimum commitment of three '
            'months. It starts at RM 1,500 a month. Traffic & Leads Management starts at RM 800 a month.'),
           ('Websites are one project, one price',
            'A landing page is RM 2,000, a custom CMS site of up to five pages is RM 2,500 and a business '
            'website of up to ten pages is RM 4,500. Each one includes a free domain for the first year and '
            'launch support.'),
           ('Ad spend is always separate',
            'The money you spend on Meta or Google goes straight from you to the platform. It is never part '
            'of our fee, and paid ads management is an add-on unless your package lists it.'),
           ('Some work is quoted',
            'Corporate and commercial shoots depend on days, crew and locations, so we quote them once we '
            'know the plan.')]},
 {'slug': 'what-happens-in-discovery',
  'title': 'What happens in a discovery session',
  'excerpt': 'Every project begins the same way: a conversation before any design.',
  'date': '25 December 2026',
  'cat': 'Process',
  'read': '2 min',
  'image': 'assets/img/journal-2.jpg',
  'body': [('We learn how the business works',
            'We ask about your customers, your goals and what you have tried already. Good creative work '
            'comes from clarity, and this is where we get it.'),
           ('We agree on the foundation',
            'Some businesses need a brand first. Some need a website, and some need content that keeps pace '
            'with them. Discovery tells us which one comes first.'),
           ('You leave with a timeline',
            'Timelines depend on scope, feedback speed and revisions. You get a clear one before the work '
            'starts, along with the number of revision rounds included.')]},
 {'slug': 'what-a-unit-buys-you',
  'title': 'What one unit buys you',
  'excerpt': 'Brand Builder is sold in units, so you can spend them on whatever you need next.',
  'date': '25 December 2026',
  'cat': 'Brand Builder',
  'read': '2 min',
  'image': 'assets/img/journal-3.jpg',
  'body': [('Small pieces cost one unit',
            'One unit covers a digital or printed marketing piece, or a stationery item.'),
           ('Bigger pieces cost more',
            'A five-second animated GIF or a single backdrop is two units. Business cards are three, a 2D '
            'logo with two variations is four, product packaging is five and a landing page is ten.'),
           ('Pick a pack',
            'Junior is 10 units for RM 800, Executive is 20 units for RM 1,200 and Senior is 30 units for RM '
            '2,400. Illustration and presentation decks are quoted separately.')]}]

# ---------------------------------------------------------------- about ----
ABOUT = {
    "eyebrow": "Who we are",
    "h1": "A creative digital lab.",
    "intro": ("Only Good Lab works with small and medium-sized businesses to bring their brands "
              "to market through clarity, structure, and consistency, ensuring their digital "
              "presence is built properly from the start."),          # VERIFIED (profile p2)
    "who_title": "Who we are",
    "who": ("Only Good Lab is a digital creative studio focused on helping small and medium-sized "
            "businesses build strong foundations for growth. We specialise in branding, websites, "
            "and ongoing creative support, working as a long-term partner rather than a one-off "
            "vendor. Every project is approached with intention, restraint, and respect for how a "
            "business actually operates."),                            # VERIFIED (profile p3)
    "how_title": "How we work",
    "how": ("We do not aim to be everything to everyone. Instead, we focus on a small number of "
            "services and execute them with discipline and consistency. Our work is built in the "
            "Lab, carefully, collaboratively, and with long-term clarity in mind."),  # VERIFIED
    "pillars_title": "Three foundations, one discovery",
    "pillars_body": ("Every engagement starts with discovery, then moves through the foundation "
                     "that fits the business."),
}

# -------------------------------------------------------------- contact ----
CONTACT = {
    "eyebrow": "Let's connect",
    "h1_1": "Let's",
    "h1_2": "connect.",
    "body": ("Your next stage of growth starts with one conversation. Let's bring clarity to what "
             "comes next."),                                           # VERIFIED (profile p28)
    "channels": [
        ("Phone", SITE["phone_display"], "tel:+601115456770"),
        ("Email", SITE["email"], "mailto:hello@onlygoodlab.com"),
        ("Website", SITE["domain"], "https://onlygoodlab.com"),
        ("Studio", SITE["location"], None),
    ],
    "form_services": ["Digital Branding", "Web & UI/UX Design", "Social Media Management",
                      "Digital Ads", "SEO", "Video Production", "Something else"],
    "budgets": ["Under RM 2,000", "RM 2,000 – 5,000", "RM 5,000 – 10,000", "RM 10,000+",
                "Not sure yet"],
}

CTA = {
    "eyebrow": "Anything left out?",
    "title": "Your next stage of growth starts with one conversation.",   # VERIFIED
    "body": "Let's bring clarity to what comes next.",                     # VERIFIED
    "primary": ("Book a call", "contact.html"),
    "secondary": ("See pricing", "pricing.html"),
}

NEWSLETTER = {
    "title": "Stay in the Loop",
    "body": "Notes on branding, digital foundations and the work we build in the Lab.",
    "small": "We respect your inbox. No spam, just useful updates.",
}


# ============================================================== PORTFOLIO ==
# Three streams of work. Websites come from the client's own portfolio
# (mhdshazwn.com) with their captions verbatim. Visuals and video are the
# supplied client files; each caption describes what the piece IS, read off the
# artwork itself — no performance claims are made anywhere, because none were
# supplied.

# --- websites -------------------------------------------------------------
# `light: True` marks a preview shot of a light-background site, which needs a
# deeper scrim behind the overlaid title to stay legible.
WEBSITES = [
    {"n": "01", "kind": "live", "client": "Motosaka", "title": "Motosaka Detailing", "slug": "motosaka", "year": "2026",
     "caption": "An automotive detailing brand in Malaysia, given a bolder and more premium online presence from first concept to live website.",
     "image": "assets/img/web/motosaka.webp", "href": "https://motosakadetailing.com"},
    {"n": "02", "kind": "live", "client": "9NERS", "title": "9NERS Detailing Studio", "slug": "9ners", "year": "2026",
     "caption": "A car and bike detailing studio in Johor Bahru, with a full price list, gallery and online store, and booking handled over WhatsApp.",
     "image": "assets/img/web/9ners.webp", "href": "https://9nersstudio.com"},
    {"n": "03", "kind": "live", "client": "Nelfar Zulkifli", "title": "Nelfar Zulkifli", "slug": "nelfar", "year": "2026",
     "caption": "A personal site for a property and strata management professional in Johor Bahru, built around her projects and field experience.",
     "image": "assets/img/web/nelfar.webp", "href": "https://nelfarzulkifli.com", "light": True},
    {"n": "04", "kind": "live", "client": "AKSB Global", "title": "AKSB Global", "slug": "aksb", "year": "2026",
     "caption": "A multi-page corporate website for a highway maintenance and engineering company.",
     "image": "assets/img/web/aksb.webp", "href": "https://aksbglobal.com"},
    {"n": "05", "kind": "concept", "client": "Design portfolio", "title": "Shazwan Folio", "slug": "folio", "year": "2026",
     "caption": "A portfolio concept laid out like a design canvas, with rulers, selection handles and a cursor that inverts whatever it passes over.",
     "image": "assets/img/web/folio.webp", "href": "https://zebwan.github.io/shazwan-folio/", "light": True},
    {"n": "06", "kind": "concept", "client": "Visual studio", "title": "Imagify", "slug": "imagify", "year": "2026",
     "caption": "A minimal visual-studio concept working across identity, image and film.",
     "image": "assets/img/web/imagify.webp", "href": "https://zebwan.github.io/imagify/", "light": True},
    {"n": "07", "kind": "concept", "client": "Fashion house", "title": "Chup Studio", "slug": "chup", "year": "2026",
     "caption": "A fashion-house concept built around calm layouts, bold typography and smooth motion.",
     "image": "assets/img/web/chup.webp", "href": "https://zebwan.github.io/chup/", "light": True},
    {"n": "08", "kind": "concept", "client": "Tattoo studio", "title": "TatzMy Studio", "slug": "tatzmy", "year": "2026",
     "caption": "A custom tattoo studio concept in Kuala Lumpur, covering Bornean tribal, oriental and fine-line work.",
     "image": "assets/img/web/tatzmy.webp", "href": "https://zebwan.github.io/tatzmy/"},
    {"n": "09", "kind": "concept", "client": "Residential development", "title": "Seri Ampuan", "slug": "seriampuan", "year": "2026",
     "caption": "A low-rise residence concept in Penang, carried by long scroll transitions and full-bleed photography.",
     "image": "assets/img/web/seriampuan.webp", "href": "https://zebwan.github.io/seri-ampuan/", "light": True},
    {"n": "10", "kind": "concept", "client": "Bakery and kopi", "title": "Tepung", "slug": "tepung", "year": "2026",
     "caption": "A neighbourhood bakery concept in Kuala Lumpur, with warm type, a daily menu and a shopfront that feels open.",
     "image": "assets/img/web/tepung.webp", "href": "https://zebwan.github.io/tepung/", "light": True},
    {"n": "11", "kind": "concept", "client": 'Raw bird nest supplier', "title": 'Ambung', "slug": "ambung", "year": "2026",
     "caption": 'A supplier concept from Sabah that opens on a harvest film. The film moves only as fast as you scroll.',
     "image": "assets/three/web/ambung.webp", "href": "https://zebwan.github.io/ambung/"},
    {"n": "12", "kind": "concept", "client": 'Matcha bar', "title": 'MATCH-AAA', "slug": "matchaaa", "year": "2026",
     "caption": "A matcha bar concept in Kuala Lumpur's Chinatown, with big slanted type and photography shot like a long afternoon.",
     "image": "assets/three/web/matchaaa.webp", "href": "https://zebwan.github.io/match-haa/"},
    {"n": "13", "kind": "concept", "client": 'Bakery', "title": 'Weekend Crumbs', "slug": "weekendcrumbs", "year": "2026",
     "caption": 'A Bangsar bakery concept. A ribbon of dough follows you down the page, past the croissants and into the menu.',
     "image": "assets/three/web/weekendcrumbs.webp", "href": "https://zebwan.github.io/weekendcrumbs/"},
    {"n": "14", "kind": "concept", "client": 'Burger shop', "title": "Din's Smash Burgers", "slug": "dins", "year": "2026",
     "caption": 'A Petaling Jaya burger concept with loud lettering, a burger with a face and a menu you can order from.',
     "image": "assets/three/web/dins.webp", "href": "https://zebwan.github.io/dins-crave/", "light": True},
    {"n": "15", "kind": "concept", "client": 'Café', "title": 'Half Past Nine', "slug": "halfpastnine", "year": "2026",
     "caption": 'A slow-morning café concept in TTDI, built around hand-drawn line art and a simple way to book a table.',
     "image": "assets/three/web/halfpastnine.webp", "href": "https://zebwan.github.io/halfpastnine/", "light": True},
    {"n": "16", "kind": "concept", "client": 'Skincare store', "title": 'Embun', "slug": "embun", "year": "2026",
     "caption": 'A Malaysian skincare store concept with collections, product pages and a working bag.',
     "image": "assets/three/web/embun.webp", "href": "https://zebwan.github.io/embun/"},
]

WEB_GROUPS = [
    ("live",    "Live Websites", "Built, launched, and running today"),
    ("concept", "Concepts",      "Self-initiated design studies"),
]

# --- visuals --------------------------------------------------------------
VISUALS = [
    {"slug": "bon-merdeka",     "brand": "BÖN Estates",       "sector": "Property",        "caption": "Merdeka greeting post"},
    {"slug": "bon-craftsmen",   "brand": "BÖN Estates",       "sector": "Property",        "caption": "Brand story: craftsmen of good living"},
    {"slug": "bon-connected",   "brand": "BÖN Estates",       "sector": "Property",        "caption": "Connectivity and location post"},
    {"slug": "ciner8-morning",  "brand": "Ciner8",            "sector": "Supplements",     "caption": "Morning routine campaign"},
    {"slug": "ciner8-energy",   "brand": "Ciner8",            "sector": "Supplements",     "caption": "Sustained energy, not spikes"},
    {"slug": "ciner8-sharing",  "brand": "Ciner8",            "sector": "Supplements",     "caption": "Referral and sharing post"},
    {"slug": "dpfix-breathe",   "brand": "DP Fix",            "sector": "Home services",   "caption": "Air-conditioning service campaign"},
    {"slug": "dpfix-protect",   "brand": "DP Fix",            "sector": "Home services",   "caption": "Mattress cleaning campaign"},
    {"slug": "dpfix-christmas", "brand": "DP Fix",            "sector": "Home services",   "caption": "Christmas seasonal post"},
    {"slug": "easyeat-ready",   "brand": "EasyEat",           "sector": "Food & Beverage", "caption": "Product launch teaser"},
    {"slug": "easyeat-clean",   "brand": "EasyEat",           "sector": "Food & Beverage", "caption": "Eat clean without compromise"},
    {"slug": "easyeat-seconds", "brand": "EasyEat",           "sector": "Food & Beverage", "caption": "Ready in seconds, tastes home-cooked"},
    {"slug": "hb-burnout",      "brand": "Health & Beyond",   "sector": "Wellness",        "caption": "Stress management awareness post"},
    {"slug": "jalyoga-1111",    "brand": "Jal Yoga",          "sector": "Fitness",         "caption": "11.11 flash sale campaign"},
    {"slug": "kls-ultrasound",  "brand": "Klinik Len Seng",   "sector": "Healthcare",      "caption": "Ultrasound services, Chinese-language ad"},
    {"slug": "kls-xray",        "brand": "Klinik Len Seng",   "sector": "Healthcare",      "caption": "X-ray flash sale, Chinese-language ad"},
    {"slug": "sehm-opening-1",  "brand": "Setia EcoHill Mall","sector": "Retail",          "caption": "AEON Style opening, event coverage", "wide": True},
    {"slug": "sehm-opening-2",  "brand": "Setia EcoHill Mall","sector": "Retail",          "caption": "AEON Style opening, ribbon cutting", "wide": True},
    {"slug": "sehm-opening-3",  "brand": "Setia EcoHill Mall","sector": "Retail",          "caption": "AEON Style opening, floor walkthrough", "wide": True},
]

# --- video ----------------------------------------------------------------
# Each entry has three files built by compress_media.py: a full reel, a silent
# 6s preview for the grid, and a poster. See STATUS.md for the loading policy.
VIDEOS = [
    {"slug": "perioq-unboxing",   "brand": "Perioq",            "sector": "Food & Beverage", "caption": "Unboxing and cooking reel"},
    {"slug": "bon-craftsmen",     "brand": "BÖN Estates",       "sector": "Property",        "caption": "Craftsmen of good living, brand film"},
    {"slug": "road-opening",      "brand": "AEON Style",        "sector": "Retail",          "caption": "Road opening ceremony coverage", "wide": True},
    {"slug": "pferd-reels-1",     "brand": "Pferd",             "sector": "Products",        "caption": "Product reel, part one"},
    {"slug": "pferd-reels-2",     "brand": "Pferd",             "sector": "Products",        "caption": "Product reel, part two"},
    {"slug": "pferd-paddleball",  "brand": "Pferd",             "sector": "Products",        "caption": "Paddle ball product reel"},
    {"slug": "moobo-interview",   "brand": "Moobo",             "sector": "Products",        "caption": "Street interview"},
    {"slug": "redawn-magdrain",   "brand": "Redawn",            "sector": "Products",        "caption": "Magdrain product showcase"},
    {"slug": "aum-ads",           "brand": "AUM",               "sector": "Products",        "caption": "Ads reel"},
    {"slug": "jalyoga-trial",     "brand": "Jal Yoga",          "sector": "Fitness",         "caption": "RM99 trial class campaign"},
    {"slug": "jalyoga-flashsale", "brand": "Jal Yoga",          "sector": "Fitness",         "caption": "Flash sale ads"},
    {"slug": "hb-verichana",      "brand": "Health & Beyond",   "sector": "Wellness",        "caption": "Verichana new year promo"},
    {"slug": "hb-merdeka",        "brand": "Health & Beyond",   "sector": "Wellness",        "caption": "Merdeka post"},
    {"slug": "hb-bundle",         "brand": "Health & Beyond",   "sector": "Wellness",        "caption": "Bundle wellness promo"},
    {"slug": "sehm-christmas",    "brand": "Setia EcoHill Mall","sector": "Retail",          "caption": "Christmas 2024 campaign"},
]

WORK_TABS = [("websites", "Websites"), ("visuals", "Visuals"), ("video", "Video")]


# The four concept builds the client asked to feature on the home page.
HOME_SHOWCASE = ["folio", "seriampuan", "tepung", "tatzmy"]

# Six of the client's own campaign visuals for the scrolling showcase behind
# "Clarity, structure, and care." — replaces the template's stock collage.
SHOWCASE_VISUALS = [
    "ciner8-morning", "bon-connected",
    "easyeat-ready",  "jalyoga-1111",
    "dpfix-breathe",  "ciner8-sharing",
]
