# -*- coding: utf-8 -*-
"""Shared words and work for the three extra OGL sites (v2, v3, v4).
Everything factual comes from ../content.py (company profile, rate card, supplied portfolio).
Added here: six more concept websites, brand groupings and three notes written from the rate card."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import content as C

S = dict(C.SITE)
S["phone"] = S["phone_display"]
S["reg"] = S["entity"] + " " + S["entity_no"]
S["description"] = "A digital creative studio in Kota Damansara, Selangor. Branding, websites, video and social media for small and medium-sized businesses."
WA = "https://wa.me/601115456770"
IG = "https://www.instagram.com/onlygoodlab"

NEW = [
 dict(slug="ambung", title="Ambung", client="Raw bird nest supplier", img="ambung", href="https://zebwan.github.io/ambung/",
      caption="A supplier concept from Sabah that opens on a harvest film. The film moves only as fast as you scroll."),
 dict(slug="matchaaa", title="MATCH-AAA", client="Matcha bar", img="matchaaa", href="https://zebwan.github.io/match-haa/",
      caption="A matcha bar concept in Kuala Lumpur's Chinatown, with big slanted type and photography shot like a long afternoon."),
 dict(slug="weekendcrumbs", title="Weekend Crumbs", client="Bakery", img="weekendcrumbs", href="https://zebwan.github.io/weekendcrumbs/",
      caption="A Bangsar bakery concept. A ribbon of dough follows you down the page, past the croissants and into the menu."),
 dict(slug="dins", title="Din's Smash Burgers", client="Burger shop", img="dins", href="https://zebwan.github.io/dins-crave/",
      caption="A Petaling Jaya burger concept with loud lettering, a burger with a face and a menu you can order from."),
 dict(slug="halfpastnine", title="Half Past Nine", client="Café", img="halfpastnine", href="https://zebwan.github.io/halfpastnine/",
      caption="A slow-morning café concept in TTDI, built around hand-drawn line art and a simple way to book a table."),
 dict(slug="embun", title="Embun", client="Skincare store", img="embun", href="https://zebwan.github.io/embun/",
      caption="A Malaysian skincare store concept with collections, product pages and a working bag."),
]
WEB = []
for w in C.WEBSITES:
    WEB.append(dict(slug=w["slug"], title=w["title"], client=w["client"], kind=w["kind"], caption=w["caption"], href=w["href"], image=w["image"], type="Website"))
for w in NEW:
    WEB.append(dict(slug=w["slug"], title=w["title"], client=w["client"], kind="concept", caption=w["caption"], href=w["href"],
                    image=f"assets/three/web/{w['img']}.webp", type="Website"))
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

SERVICES = [
 dict(key="branding", name="Digital Branding", line="Bringing clarity and consistency to how a business communicates, visually, verbally and digitally.",
      items=["Brand Guidelines", "2D Logo", "Stationery", "Business Cards", "Product Packaging", "Presentation Deck"]),
 dict(key="websites", name="Websites", line="Landing pages, custom CMS sites and full business websites, with one year of free domain and launch support.",
      items=["Web & UI/UX Design", "Landing Page", "Custom CMS Page", "Business Website", "E-Commerce", "Payment Gateway"]),
 dict(key="video", name="Video Production", line="Reels, brand films and event coverage, from pre-production planning to the final edit.",
      items=["Short-form Reels", "Corporate Video", "Commercial Campaign", "Event Coverage", "2D Animation"]),
 dict(key="social", name="Social Media", line="Monthly retainers that cover planning, captions, design and a clear performance summary.",
      items=["Facebook & Instagram", "Feed Posts", "Caption Writing", "Channel Management", "Monthly Insights"]),
 dict(key="ads", name="Ads & SEO", line="Audience research, campaign set-up and optimisation, so the work you publish gets seen by the right people.",
      items=["Digital Ads", "Search Engine Optimisation", "Data Analytics", "Content Angles", "Campaign Management"]),
]
STATS = [("70%", "Revenue growth achieved", "for clients in one year"), ("50+", "Satisfied clients", "trust us with their ideas"), ("12", "Industries worked across", "from finance to food")]

NOTES = [
 dict(slug="how-to-read-our-rate-card", title="How to read our rate card", kind="Pricing", read="3 min",
  intro="We publish our prices, so you can plan before you talk to us. Here is what each part means.",
  body=[("Retainers are monthly", "Social Media Management runs as a retainer, billed monthly with a minimum commitment of three months. It starts at RM 1,500 a month. Traffic & Leads Management starts at RM 800 a month."),
        ("Websites are one project, one price", "A landing page is RM 2,000, a custom CMS site of up to five pages is RM 2,500 and a business website of up to ten pages is RM 4,500. Each one includes a free domain for the first year and launch support."),
        ("Ad spend is always separate", "The money you spend on Meta or Google goes straight from you to the platform. It is never part of our fee, and paid ads management is an add-on unless your package lists it."),
        ("Some work is quoted", "Corporate and commercial shoots depend on days, crew and locations, so we quote them once we know the plan.")]),
 dict(slug="what-happens-in-discovery", title="What happens in a discovery session", kind="Process", read="2 min",
  intro="Every project begins the same way: a conversation before any design.",
  body=[("We learn how the business works", "We ask about your customers, your goals and what you have tried already. Good creative work comes from clarity, and this is where we get it."),
        ("We agree on the foundation", "Some businesses need a brand first. Some need a website, and some need content that keeps pace with them. Discovery tells us which one comes first."),
        ("You leave with a timeline", "Timelines depend on scope, feedback speed and revisions. You get a clear one before the work starts, along with the number of revision rounds included.")]),
 dict(slug="what-a-unit-buys-you", title="What one unit buys you", kind="Brand Builder", read="2 min",
  intro="Brand Builder is sold in units, so you can spend them on whatever you need next.",
  body=[("Small pieces cost one unit", "One unit covers a digital or printed marketing piece, or a stationery item."),
        ("Bigger pieces cost more", "A five-second animated GIF or a single backdrop is two units. Business cards are three, a 2D logo with two variations is four, product packaging is five and a landing page is ten."),
        ("Pick a pack", "Junior is 10 units for RM 800, Executive is 20 units for RM 1,200 and Senior is 30 units for RM 2,400. Illustration and presentation decks are quoted separately.")]),
]
FAQ = [
 ("Are paid ads included in the packages?", "Paid ads management and monitoring are not included by default. They are available as an add-on, depending on your needs and budget."),
 ("Is ad spend included in the price?", "No. All ad spend is separate and paid directly by the client to the platform."),
 ("How long does each project take?", "Timelines vary with scope, feedback speed and revisions. A clear timeline is shared during discovery or onboarding."),
 ("How many revision rounds are included?", "Each project includes a fixed number of revision rounds. More can be arranged if needed."),
 ("How do we get started?", "Every project begins with a discovery session to understand your brand, goals and direction before any work starts."),
 ("Do you work with small businesses?", "Yes. Only Good Lab works with small and medium-sized businesses, as a long-term partner rather than a one-off vendor."),
]
UNITS = [("Digital marketing collateral","1"),("Marketing collateral","1"),("Stationery","1"),("2D animation (5-second GIF)","2"),("Backdrop design","2"),("Business cards","3"),("2D logo (2 variations)","4"),("Product packaging","5"),("Landing page","10")]
PRICING = C.PRICING
LEGAL = {
 "privacy": ("Privacy Policy", [("What we collect","When you write to us we receive the details you choose to send, such as your name, contact details and what you need help with."),("How we use it","We use those details to reply to you and to prepare a quote or a project. We do not sell them."),("Your choices","Ask us to correct or delete your details at any time by writing to hello@onlygoodlab.com.")]),
 "terms": ("Terms of Use", [("This website","These terms cover the use of this website. Project work is covered by the separate agreement we sign with each client."),("The work shown","Client names and artwork belong to their owners and are shown as examples of our work. Projects marked as concepts are our own studies, and the businesses in them are fictional."),("Prices","Prices are from our published rate card and may change. The quote you receive is the one that counts.")]),
}

# what kind of business each website is for (the live ones only carry the client's name)
SECTOR = {"motosaka": "Automotive detailing", "9ners": "Car and bike detailing", "nelfar": "Property management", "aksb": "Highway engineering"}
for _p in WEB: _p["sector"] = SECTOR.get(_p["slug"], _p["client"])
