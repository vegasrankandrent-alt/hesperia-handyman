#!/usr/bin/env python3
"""Static site generator for Hesperia Handyman.

  python3 build.py            -> staging build (noindex, robots blocked) into ./docs
  python3 build.py --prod     -> production build (indexable) into ./docs

Edit URLs below, and copy/services/cities in content.py.
"""
import json, os, shutil, sys, html
from datetime import date
from content import *

STAGING_URL = "https://hesperia-handyman.pages.dev"
PROD_URL = "https://www.hesperiahandyman.com"

PROD = "--prod" in sys.argv
STAGING = not PROD
SITE_URL = PROD_URL if PROD else STAGING_URL
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
TODAY = date.today().isoformat()

PAGES = []  # (path, priority) for sitemap


def esc(s):
    return html.escape(s, quote=True)


def px(key, w=1200):
    pid = IMG[key][0]
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"


def img(key, cls="", eager=False, sizes="(max-width: 800px) 100vw, 50vw"):
    alt = IMG[key][1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="{px(key, 1200)}" srcset="{px(key, 600)} 600w, {px(key, 1200)} 1200w, {px(key, 1800)} 1800w" '
            f'sizes="{sizes}" width="1200" height="800" alt="{esc(alt)}" {load}>')


def tel_link(cls="", label=None):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{label or "Call " + PHONE}</a>'


# ---------------------------------------------------------------- layout

def nav(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES)
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{r}" aria-label="{BRAND} home"><span class="logo-mark">{LOGO_MARK}</span><span class="logo-text">{LOGO_A} <b>{LOGO_B}</b></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav id="main-nav" class="main-nav" aria-label="Main">
      <ul>
        <li><a href="{r}">Home</a></li>
        <li class="has-sub"><a href="{r}services/">Services</a><ul class="sub">{svc}</ul></li>
        <li class="has-sub"><a href="{r}service-areas/">Areas We Serve</a><ul class="sub">{loc}</ul></li>
        <li><a href="{r}about/">About</a></li>
        <li><a href="{r}contact/">Contact</a></li>
      </ul>
    </nav>
    {tel_link("btn btn-call header-call", PHONE)}
  </div>
</header>"""


from urllib.parse import quote_plus

MAP_QUERY = quote_plus(f"{STREET}, {CITY}, {STATE} {ZIP}")
MAP_EMBED = f"https://www.google.com/maps?q={MAP_QUERY}&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAP_QUERY}"
MAP_DIRECTIONS = f"https://www.google.com/maps/dir/?api=1&destination={MAP_QUERY}"


def footer_map():
    return f"""
  <div class="wrap footer-map">
    <div class="footer-map-text">
      <h2 class="footer-h">Find {BRAND} in {CITY}, {STATE}</h2>
      <address>
        <strong>{BRAND}</strong><br>
        {STREET}<br>
        {CITY}, {STATE} {ZIP}<br>
        {tel_link("", PHONE)}
      </address>
      <p>We bring the tools to your home or rental property anywhere in {CITY} and nearby {REGION} communities.</p>
      <p class="footer-map-links"><a href="{MAP_DIRECTIONS.replace('&', '&amp;')}" target="_blank" rel="noopener">Get Directions</a> &middot; <a href="{MAP_LINK.replace('&', '&amp;')}" target="_blank" rel="noopener">View on Google Maps</a></p>
    </div>
    <div class="footer-map-frame">
      <iframe src="{MAP_EMBED.replace('&', '&amp;')}" title="Map of {BRAND} at {STREET}, {CITY}, {STATE} {ZIP}" width="600" height="300" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>"""


def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]} in {CITY}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">Handyman {c["name"]}</a></li>' for c in CITIES)
    return f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    <div><h2>Need something fixed? We can help.</h2><p>Handyman services in {CITY}, {STATE} and nearby High Desert communities. Call for an honest quote.</p></div>
    {tel_link("btn btn-call btn-lg")}
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{BRAND}</p>
      <p>Handyman services serving {CITY}, {STATE} {ZIP} and surrounding {REGION} communities.</p>
      <p><strong>Phone:</strong> {tel_link("", PHONE)}<br><strong>Address:</strong> {STREET}, {CITY}, {STATE} {ZIP}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Hours:</strong> {HOURS}<br><strong>Service area:</strong> {CITY}, {STATE} {HOME_ZIPS}</p>
    </div>
    <div><p class="footer-h">Services</p><ul>{svc}</ul></div>
    <div><p class="footer-h">Areas We Serve</p><ul><li><a href="{r}">Handyman {CITY}</a></li>{loc}</ul></div>
    <div><p class="footer-h">Company</p><ul><li><a href="{r}about/">About Us</a></li><li><a href="{r}contact/">Contact Us</a></li><li><a href="{r}services/">All Services</a></li><li><a href="{r}service-areas/">All Areas We Serve</a></li></ul></div>
  </div>
{footer_map()}
  <div class="wrap footer-bottom"><p>&copy; {date.today().year} {BRAND} &middot; Handyman in {CITY}, {STATE}. All rights reserved.</p><p class="footer-legal"><a href="{r}privacy-policy/">Privacy Policy</a> &middot; <a href="{r}terms-and-conditions/">Terms &amp; Conditions</a> &middot; <a href="{r}cookie-policy/">Cookie Policy</a> &middot; <a href="{r}disclaimer/">Disclaimer</a></p></div>
</footer>
<a class="mobile-call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">&#9742; Call Now: {PHONE}</a>
<script src="{r}assets/js/main.js" defer></script>"""


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": f"{SITE_URL}/#business",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "telephone": PHONE,
        "image": px("hero", 1200),
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "hasMap": MAP_LINK,
        "openingHours": HOURS_SCHEMA,
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Handyman services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES]},
    }


def breadcrumb_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{p}"} for i, (n, p) in enumerate(crumbs)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def breadcrumbs_html(r, crumbs):
    items = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{r}{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def faq_html(faqs, heading):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="section"><div class="wrap narrow"><h2>{heading}</h2><div class="faq">{items}</div></div></section>'


def page(path, title, meta, body, schemas, og_img="hero", priority="0.8"):
    """path: '' for home, 'services/' etc. Always ends with / or is ''."""
    depth = path.count("/")
    r = "../" * depth
    canonical = f"{SITE_URL}/{path}"
    robots = "noindex, nofollow" if (STAGING or path == "thank-you/") else "index, follow, max-image-preview:large"
    banner = '<div class="staging-bar">STAGING SITE: not indexed by search engines</div>' if STAGING else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="geo.region" content="US-CA">
<meta name="geo.placename" content="{CITY}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{px(og_img, 1200)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f1b2d">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Archivo+Narrow:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
{banner}
<a class="skip" href="#main">Skip to content</a>
{nav(r)}
<main id="main">
{body(r)}
</main>
{footer(r)}
</body>
</html>"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
    PAGES.append((path, priority))


def service_cards(r, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude:
            continue
        out.append(f'<a class="card post-card" href="{r}services/{s["slug"]}/">{img(s["img"], "post-thumb", sizes="(max-width: 800px) 100vw, 25vw")}<h3>{s["name"]}</h3><p>{esc(s["short"])}</p><span class="more">Learn more &rarr;</span></a>')
    return f'<div class="cards">{"".join(out)}</div>'


def city_links(r, exclude=None, home=True):
    items = [f'<li><a href="{r}">{CITY}</a></li>'] if home else []
    items += [f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES if c["slug"] != exclude]
    return f'<ul class="pill-list">{"".join(items)}</ul>'


def quote_form(r, service=None, city=None, compact=False, title="Get a Free Quote"):
    def opts(items, sel, first):
        out = f"<option value=\"\">{first}</option>"
        for i in items:
            out += f'<option{" selected" if i == sel else ""}>{i}</option>'
        return out
    svc = opts([s["name"] for s in SERVICES] + ["Other / not sure"], service, "Choose a service")
    cty = opts([CITY] + [c["name"] for c in CITIES] + ["Other"], city, "Choose your city")
    msg = f'<label>What do you need done?<textarea name="job_details" rows="{2 if compact else 3}" required placeholder="e.g. patch a drywall hole, mount a TV, fix a sticking door"></textarea></label><label>Best time to reach you <span class="opt">(optional)</span><input name="best_time" placeholder="e.g. weekday mornings"></label>'
    return f"""<form class="quote-form{' compact' if compact else ''}" action="https://api.web3forms.com/submit" method="POST">
  <p class="form-title">{title}</p>
  <p class="form-sub">Fast response. No obligation.</p>
  <div class="row2"><label>Name<input name="name" autocomplete="name" required></label>
  <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label></div>
  <div class="row2"><label>Service<select name="service" required>{svc}</select></label>
  <label>City<select name="city" required>{cty}</select></label></div>
  {msg}
  <input type="hidden" name="access_key" value="{FORM_KEY}">
  <input type="hidden" name="subject" value="New quote request - {BRAND}">
  <input type="hidden" name="from_name" value="{BRAND} Website">
  <input type="hidden" name="redirect" value="{SITE_URL}/thank-you/">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
  <button class="btn btn-call btn-lg btn-block" type="submit">Get My Free Quote</button>
  <p class="form-note">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</form>"""


TRUST = f"""<ul class="trust">
<li><b>Local to {CITY}</b><span>Serving the High Desert</span></li>
<li><b>One call, many fixes</b><span>Bring us your whole list</span></li>
<li><b>Upfront quotes</b><span>Approve before we start</span></li>
<li><b>{HOURS.split(' ')[0]}</b><span>{HOURS.split(' ', 1)[1]}</span></li>
</ul>"""

HOW = """<section class="section alt"><div class="wrap">
<h2 class="center">How our handyman service works</h2>
<ol class="steps">
<li><b>Call or request a quote</b><span>Tell us what needs fixing, installing or updating. Photos help us give you a faster estimate.</span></li>
<li><b>Get a clear price</b><span>We confirm the scope and the price before any work begins. No surprises.</span></li>
<li><b>We show up ready</b><span>Your handyman arrives on time with the tools and materials for the job.</span></li>
<li><b>Done right, cleaned up</b><span>We finish the work, walk you through it and leave your home clean.</span></li>
</ol></div></section>"""


def svc_link(r, slug, text):
    return f'<a href="{r}services/{slug}/">{text}</a>'


# ---------------------------------------------------------------- pages

def build_home():
    faqs = [
        ("What does a handyman do?", f"A handyman handles the small and mid-size repairs, installs and maintenance jobs around your home: drywall patches, painting, door and window repairs, fixture and ceiling fan installs, TV mounting, minor plumbing, fence and gate repairs and more, anywhere in {CITY}, {STATE}."),
        ("What areas do you serve?", f"We serve {CITY} ({HOME_ZIPS}) plus " + ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}."),
        ("Can you take care of several jobs in one visit?", "Yes. Most customers send us a list. We estimate the time for everything and knock it out in as few visits as possible."),
        ("Do you work with landlords and property managers?", "Yes. We handle rental turnovers, tenant repair requests and routine maintenance for rental homes across the High Desert."),
        ("Are there jobs you don't do?", "We don't do major electrical, plumbing, roofing or structural work that requires a licensed specialty contractor. If your job needs one, we'll tell you up front."),
    ]

    def body(r):
        return f"""
<section class="hero">
  {img("hero", "hero-img", eager=True, sizes="100vw")}
  <div class="hero-overlay"></div>
  <div class="wrap hero-content hero-grid">
    <div>
      <p class="eyebrow">Handyman services &bull; {CITY}, {STATE} {ZIP}</p>
      <h1>Handyman in {CITY}, {STATE}</h1>
      <p class="lead">Drywall repair, painting, door and window fixes, fixture installs, TV mounting and more. One call takes care of your whole to-do list.</p>
      <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-ghost btn-lg" href="#quote">Get a Free Quote</a></div>
    </div>
    <div id="quote" class="hero-form">{quote_form(r, compact=True, title="Get a Free Quote in Minutes")}</div>
  </div>
</section>
<div class="wrap">{TRUST}</div>

<section class="section"><div class="wrap split">
  <div>
    <h2>{CITY}'s go-to handyman for repairs and upgrades</h2>
    <p>Every home has a list of jobs that keep getting pushed back: the hole in the hallway wall, the door that won't latch, the ceiling fan still in the box. {BRAND} takes care of them. We work in homes all over {CITY}, from the neighborhoods off Main St and Bear Valley Rd to homes near Hesperia Lake Park and along I Ave, Ranchero Rd and Maple Ave.</p>
    <p>We handle the jobs homeowners need most: {svc_link(r, "drywall-repair", "drywall repair")}, {svc_link(r, "interior-exterior-painting", "painting")}, {svc_link(r, "door-window-repair", "door and window repair")}, {svc_link(r, "fixture-installation", "fixture and ceiling fan installation")}, {svc_link(r, "tv-mounting-furniture-assembly", "TV mounting")}, {svc_link(r, "minor-plumbing-repairs", "minor plumbing")} and {svc_link(r, "fence-gate-repair", "fence and gate repair")}. You get a clear quote before any work starts.</p>
    <p>Have family back east? We recommend these <a href="https://www.severnhandyman.com/" target="_blank">handyman services</a> in Severn, Maryland, and these <a href="https://www.dalecityhandyman.com/" target="_blank">handyman services</a> in Dale City, Virginia.</p>
    <p>Some jobs need a specialist near the property. For a home on Oahu, look into local <a href="https://oahudryerventcleaning.com" target="_blank">dryer vent cleaning</a>, and for a bigger project in Sunnyvale, talk to a <a href="https://www.sunnyvaleremodelers.com/" target="_blank">remodeling contractor</a> there. Planning a new deck in Trenton, New Jersey? Start with these local <a href="https://trentondeckbuilder.com/" target="_blank">deck builders</a>.</p>
    <p>{tel_link("btn btn-call")}</p>
  </div>
  <div>{img("ladder", "rounded")}</div>
</div></section>

<section class="section alt"><div class="wrap">
  <h2 class="center">Handyman services in {CITY}</h2>
  <p class="center sub-lead">Repairs, installs and maintenance for homes, rentals and small businesses.</p>
  {service_cards(r)}
  <p class="center"><a class="btn btn-outline" href="{r}services/">View all services</a></p>
</div></section>

<section class="section"><div class="wrap split reverse">
  <div>{img("drill", "rounded")}</div>
  <div>
    <h2>Why {CITY} homeowners call {BRAND}</h2>
    <ul class="checks">
      <li><b>One call, many fixes.</b> Bring us the whole list and we'll get it done.</li>
      <li><b>Built for the High Desert.</b> We know what wind, dust, hard water and summer heat do to a home.</li>
      <li><b>On time and tidy.</b> We show up when we say and clean up before we leave.</li>
      <li><b>Honest pricing.</b> You approve the quote before we pick up a tool.</li>
      <li><b>Straight answers.</b> If a job needs a licensed specialist, we'll tell you.</li>
    </ul>
  </div>
</div></section>

{HOW}

<section class="section"><div class="wrap">
  <h2 class="center">Serving {CITY} and nearby communities</h2>
  <p class="center sub-lead">Based in {CITY} ({HOME_ZIPS}), we also serve homes throughout {REGION}.</p>
  {city_links(r, home=False)}
  <p class="center"><a class="btn btn-outline" href="{r}service-areas/">See all areas we serve</a></p>
</div></section>

{faq_html(faqs, "Handyman FAQs")}
"""
    page("", f"Handyman {CITY} CA | Repairs & Installs | Call {PHONE}",
         f"Trusted handyman in {CITY}, CA for drywall repair, painting, doors, fixtures, TV mounting and more. Free quotes. Call {BRAND} at {PHONE}.",
         body, [business_schema(), faq_schema(faqs),
                {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f"{SITE_URL}/"}], priority="1.0")


def build_services_hub():
    crumbs = [("Home", ""), ("Services", "services/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Handyman Services in {CITY}, {STATE}</h1>
  <p class="lead">Repairs, installs and home maintenance for homeowners, landlords and small businesses in {CITY} and nearby High Desert communities.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap">{service_cards(r)}</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Don't see your job listed?</h2>
  <p>We handle plenty of other jobs too, including caulking, weatherproofing, cabinet and drawer repairs, baseboards and trim, shelving, closet systems and small carpentry. Call {tel_link("", PHONE)} and describe what you need, and we'll tell you if it's a fit.</p>
</div></section>
{HOW}"""
    page("services/", f"Handyman Services {CITY} CA | {BRAND}",
         f"Drywall repair, painting, door and window repair, fixture installs, TV mounting, minor plumbing and fence repair in {CITY}, CA. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_service(s):
    crumbs = [("Home", ""), ("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]
    schema = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f'{s["name"]} in {CITY}, {STATE}', "serviceType": s["name"],
        "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "description": s["meta"], "url": f'{SITE_URL}/services/{s["slug"]}/',
    }

    def body(r):
        intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
        signs = "".join(f"<li>{esc(x)}</li>" for x in s["signs"])
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Handyman service &bull; {CITY}, {STATE}</p>
    <h1>{s["name"]} in {CITY}, {STATE}</h1>
    <p class="lead">{esc(s["short"])}</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(s["img"], "rounded", eager=True)}</div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["kw"][0].upper() + s["kw"][1:]}</h2>
  {intro}
</div></section>
<section class="section alt"><div class="wrap two-col">
  <div class="box"><h2>When to call us</h2><ul class="checks">{signs}</ul></div>
  <div class="box"><h2>What's included</h2><ul class="checks">{inc}</ul></div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["name"]} near you</h2>
  <p>We provide {s["name"].lower()} throughout {CITY} ({HOME_ZIPS}) and these nearby communities:</p>
  {"<ul class='pill-list'>" + "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{s["name"]} in {c["name"]}</a></li>' for c in CITIES) + "</ul>"}
</div></section>
<section class="section alt" id="quote"><div class="wrap narrow-form">{quote_form(r, service=s["name"], title=f'Get a {s["name"]} Quote')}</div></section>
{faq_html(s["faqs"], f'{s["name"]} FAQs')}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other handyman services</h2>
  {service_cards(r, exclude=s["slug"])}
</div></section>"""
    page(f'services/{s["slug"]}/', s["title"], s["meta"], body,
         [schema, faq_schema(s["faqs"]), breadcrumb_schema(crumbs)], og_img=s["img"], priority="0.8")


def build_areas_hub():
    crumbs = [("Home", ""), ("Areas We Serve", "service-areas/")]

    def body(r):
        cards = f'<a class="card" href="{r}"><h3>{CITY}, {STATE}</h3><p>Our home base. ZIP codes {HOME_ZIPS}.</p><span class="more">View &rarr;</span></a>'
        cards += "".join(f'<a class="card" href="{r}service-areas/{c["slug"]}/"><h3>{c["name"]}, {STATE}</h3><p>{c["name"]} is {c["dir"]}. ZIP codes {c["zips"]}.</p><span class="more">View &rarr;</span></a>' for c in CITIES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Areas We Serve Near {CITY}, {STATE}</h1>
  <p class="lead">From our base in {CITY} we serve homes throughout {REGION}. If you're close to one of these areas, call and ask; we can likely still help.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap"><div class="cards">{cards}</div></div></section>"""
    names = ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}"
    page("service-areas/", f"Areas We Serve | Handyman {CITY}, Victorville, Apple Valley & More",
         f"{BRAND} serves {CITY}, {names}, CA."[:160],
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_city(c):
    n = c["name"]
    crumbs = [("Home", ""), ("Areas We Serve", "service-areas/"), (f"{n}, {STATE}", f'service-areas/{c["slug"]}/')]
    faqs = [
        (f"Do you really come to {n}?", f"Yes. {n} is {c['dir']}, and it's part of our regular service area. We serve ZIP codes {c['zips']}."),
        (f"What handyman jobs do you do in {n}?", "Drywall repair, painting, door and window repairs, fixture and ceiling fan installs, TV mounting, furniture assembly, minor plumbing, fence and gate repairs and general home maintenance."),
        (f"Do you work on rental properties in {n}?", "Yes. We help landlords and property managers with turnovers, tenant repair requests and routine maintenance."),
    ]
    schema = {
        "@context": "https://schema.org", "@type": "Service", "serviceType": "Handyman services",
        "name": f"Handyman in {n}, {STATE}", "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": {"@type": "City", "name": f"{n}, {STATE}"}, "url": f'{SITE_URL}/service-areas/{c["slug"]}/',
    }

    def body(r):
        svc = "".join(f'<li><a href="{r}services/{s["slug"]}/"><b>{s["name"]}</b></a> &mdash; {esc(s["short"])}</li>' for s in SERVICES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Serving {n}, {STATE} {c["zips"]}</p>
    <h1>Handyman in {n}, {STATE}</h1>
    <p class="lead">Repairs, installs and home maintenance for homes and rentals in {n}, with an upfront quote before we start.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(c["img"], "rounded", eager=True)}</div>
</div></section>
<div class="wrap">{TRUST}</div>
<section class="section"><div class="wrap narrow">
  <h2>Your local handyman in {n}</h2>
  <p>{BRAND} is based nearby in {CITY}, and {n} ({c["dir"]}) is part of our regular service area. We get around quickly using {c["roads"]}, so we can reach homes, rentals and small businesses all over the area, including {c["spots"]}.</p>
  <p>{esc(c["local"])}</p>
  <p>Every job starts with a clear quote. We show up on time, do the work right and clean up before we leave. If a job needs a licensed specialty contractor, we'll tell you.</p>
</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Handyman services we offer in {n}</h2>
  <ul class="svc-list">{svc}</ul>
</div></section>
<section class="section" id="quote"><div class="wrap narrow-form">{quote_form(r, city=n, title=f"Get a Free Quote in {n}")}</div></section>
{faq_html(faqs, f"{n} handyman FAQs")}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other nearby areas we serve</h2>
  {city_links(r, exclude=c["slug"])}
</div></section>"""
    page(f'service-areas/{c["slug"]}/', f"Handyman {n} CA | Repairs & Installs | {BRAND}" if len(f"Handyman {n} CA | Repairs & Installs | {BRAND}") <= 60 else f"Handyman {n} CA | Home Repairs & Installs",
         f"Need a handyman in {n}, CA? Drywall, painting, doors, fixtures, TV mounting and more. Serving {c['zips']}. Call {PHONE}.",
         body, [schema, faq_schema(faqs), breadcrumb_schema(crumbs)], og_img=c["img"], priority="0.8")


def build_about():
    crumbs = [("Home", ""), ("About Us", "about/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>About {BRAND}</h1>
  <p class="lead">Honest, dependable handyman service for homes and rentals in {CITY} and the High Desert.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <h2>Why we do things differently</h2>
    <p>Finding someone reliable for small jobs is hard. Bigger contractors don't want them, and the to-do list keeps growing. We started {BRAND} to be the dependable, local call for the repairs, installs and upkeep every home needs.</p>
    <p>We keep things simple. We listen to what you need, explain your options in plain English and give you a price before any work begins. Then we show up on time, do the job right and clean up after ourselves.</p>
  </div>
  <div>{img("toolbox", "rounded")}</div>
</div></section>
<section class="section alt"><div class="wrap">
  <h2 class="center">What you can expect</h2>
  <div class="cards three">
    <div class="card static"><h3>Straight answers</h3><p>We tell you what needs fixing now, what can wait and when a job needs a licensed specialist.</p></div>
    <div class="card static"><h3>Quality materials</h3><p>We use materials suited to the High Desert climate and can quote options at different price points.</p></div>
    <div class="card static"><h3>Respect for your home</h3><p>Drop cloths, clean work habits and all debris hauled away when the job is done.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>Proudly serving {CITY} and neighbors</h2>
  <p>{CITY} is home base, and we also serve nearby communities:</p>
  {city_links(r, home=False)}
  <p>See our full list of <a href="{r}services/">handyman services</a> or <a href="{r}contact/">get in touch</a> for a quote.</p>
  <h2>Other local pros we recommend</h2>
  <p>Have family on the Central Coast? For repairs and installs in Salinas, we point people to this trusted <a href="https://salinashandymanpro.com/" target="_blank" rel="noopener">handyman</a> team. Planning a wedding, prom or big night out in the South Bay? Our neighbors in Carson offer a reliable <a href="https://carsonlimousine.com/" target="_blank" rel="noopener">limousine rental service</a>.</p>
</div></section>"""
    page("about/", f"About Us | {BRAND} | {CITY}, {STATE}",
         f"Learn about {BRAND}, a local handyman service bringing honest, dependable home repairs to {CITY}, CA and nearby areas. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="toolbox", priority="0.6")


def build_contact():
    crumbs = [("Home", ""), ("Contact Us", "contact/")]
    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Contact {BRAND}</h1>
  <p class="lead">The fastest way to reach us is by phone. You can also send a request below and we'll get back to you with a quote.</p>
</div></section>
<section class="section"><div class="wrap two-col">
  <div class="box">
    <h2>Call or text</h2>
    <p class="big-phone">{tel_link("", PHONE)}</p>
    <p><strong>Hours:</strong> {HOURS}</p>
    <p><strong>Address:</strong> {STREET}, {CITY}, {STATE} {ZIP}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><strong>Service area:</strong> {CITY}, {STATE} {HOME_ZIPS} and nearby communities, including {", ".join(c["name"] for c in CITIES)}.</p>
    <p>Photos of the job and a short description help us give you a faster, more accurate quote.</p>
    {img("belt", "rounded")}
  </div>
  <div class="box">
    {quote_form(r, title="Request a Quote")}
  </div>
</div></section>"""
    page("contact/", f"Contact Us | Handyman {CITY} CA | {PHONE}",
         f"Contact {BRAND} for a quote on handyman services in {CITY}, CA and nearby areas. Call {PHONE} or send a request online.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="belt", priority="0.7")


LEGAL_UPDATED = "December 8, 2026"


def legal_page(slug, name, title, meta, sections):
    crumbs = [("Home", ""), (name, f"{slug}/")]

    def body(r):
        toc = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
        content = "".join(f'<h2 id="{sid}">{h}</h2>\n{html}\n' for sid, h, html in sections)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>{name}</h1>
  <p class="lead">{BRAND} &middot; {STREET}, {CITY}, {STATE} {ZIP} &middot; Last updated: {LEGAL_UPDATED}</p>
</div></section>
<section class="section"><div class="wrap narrow legal">
  <nav class="legal-toc" aria-label="On this page"><p><strong>On this page</strong></p><ol>{toc}</ol></nav>
  {content}
  <p class="legal-related">Related: <a href="{r}privacy-policy/">Privacy Policy</a> &middot; <a href="{r}terms-and-conditions/">Terms &amp; Conditions</a> &middot; <a href="{r}cookie-policy/">Cookie Policy</a> &middot; <a href="{r}disclaimer/">Disclaimer</a></p>
</div></section>"""

    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": name, "url": f"{SITE_URL}/{slug}/",
              "dateModified": "2026-12-08", "publisher": {"@id": f"{SITE_URL}/#business"}}
    page(f"{slug}/", title, meta, body, [business_schema(), breadcrumb_schema(crumbs), schema], priority="0.3")


def contact_block():
    return f"""<p>{BRAND}<br>{STREET}<br>{CITY}, {STATE} {ZIP}<br>Phone: {tel_link("", PHONE)}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""


def build_privacy():
    s = [
        ("overview", "Overview", f"<p>This Privacy Policy explains how {BRAND} (\"we,\" \"us\" or \"our\") collects, uses and protects information when you visit {SITE_URL.replace('https://', '')} (the \"Site\"), call us, or request handyman service in {CITY}, {STATE} and nearby cities. By using the Site, you agree to this policy.</p>"),
        ("information-we-collect", "Information We Collect", """<p><strong>Information you give us.</strong> When you request a quote or contact us, we may collect your name, phone number, the service you need, your city, the best time to reach you, a description of the problem, and the service location.</p>
<p><strong>Information collected automatically.</strong> Like most websites, our hosting and security providers may log basic technical data such as your IP address, browser type, device type, pages visited and the date and time of your visit. We do not use advertising trackers or analytics cookies on this Site.</p>"""),
        ("how-we-use", "How We Use Your Information", """<ul>
<li>To respond to your quote request, call you back and schedule service</li>
<li>To perform the work you request at your property</li>
<li>To send you estimates, invoices and service updates</li>
<li>To keep the Site secure and prevent spam or abuse</li>
<li>To comply with legal obligations</li>
</ul>
<p>We do not sell your personal information, and we do not share it for cross-context behavioral advertising.</p>"""),
        ("sharing", "How We Share Information", """<p>We only share information with service providers who help us run our business, and only as needed:</p>
<ul>
<li><strong>Web3Forms</strong> processes and delivers the quote forms on this Site to our email.</li>
<li><strong>Cloudflare</strong> and <strong>GitHub</strong> host and secure the Site.</li>
<li><strong>Google</strong> provides the map embedded in our footer and the fonts used on the Site.</li>
<li>Parts suppliers or payment processors, when needed to complete your repair or payment.</li>
</ul>
<p>We may also disclose information if required by law, to protect our rights, or in connection with a sale or transfer of the business.</p>"""),
        ("retention", "How Long We Keep Information", "<p>We keep quote requests and service records for as long as needed to serve you, honor any warranty on our work, and meet tax and legal requirements. We then delete or anonymize them.</p>"),
        ("security", "How We Protect Information", "<p>The Site is served over a secure HTTPS connection, and we limit access to your information to people who need it to serve you. No method of transmission or storage is 100% secure, so we cannot guarantee absolute security.</p>"),
        ("california", "Your California Privacy Rights", f"""<p>If you are a California resident, the California Consumer Privacy Act (CCPA), as amended by the California Privacy Rights Act (CPRA), gives you the right to:</p>
<ul>
<li>Know what personal information we collect, use and disclose</li>
<li>Request a copy of your personal information</li>
<li>Request that we correct or delete your personal information</li>
<li>Opt out of the sale or sharing of personal information (we do not sell or share it)</li>
<li>Not be discriminated against for using these rights</li>
</ul>
<p>To make a request, call {tel_link("", PHONE)} or email <a href="mailto:{EMAIL}">{EMAIL}</a>. We will verify your request and respond within the time required by law. Under California's \"Shine the Light\" law, you may also ask whether we shared personal information with third parties for their direct marketing; we do not.</p>"""),
        ("children", "Children's Privacy", "<p>The Site and our services are intended for adults. We do not knowingly collect personal information from children under 16. If you believe a child has sent us information, contact us and we will delete it.</p>"),
        ("links", "Third-Party Links", "<p>The Site links to other websites, such as Google Maps. We are not responsible for their privacy practices, so please review their policies.</p>"),
        ("changes", "Changes to This Policy", "<p>We may update this Privacy Policy from time to time. The \"Last updated\" date at the top shows when it last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about this policy or your information? Contact us:</p>{contact_block()}"),
    ]
    legal_page("privacy-policy", "Privacy Policy", f"Privacy Policy | {BRAND} | {CITY}, {STATE}",
               f"How {BRAND} collects, uses and protects your information when you request handyman service in {CITY}, {STATE}, including your California privacy rights.", s)


def build_terms():
    s = [
        ("agreement", "Agreement to These Terms", f"<p>These Terms &amp; Conditions apply to your use of {SITE_URL.replace('https://', '')} (the \"Site\") and to handyman services provided by {BRAND} in {CITY}, {STATE} and nearby cities. By using the Site or booking service, you agree to these terms.</p>"),
        ("services", "Our Services", "<p>We provide handyman repairs, installations and home maintenance at your home, rental or business. We do not perform work that requires a licensed specialty contractor; if your job needs one, we will tell you and recommend next steps.</p>"),
        ("quotes", "Quotes and Estimates", f"<p>Quotes given by phone, text or through the Site are estimates based on the information you provide. The final price may change after we see the job in person. We will explain any change and get your approval before doing additional work.</p>"),
        ("customer", "Your Responsibilities", """<ul>
<li>Give accurate information about the job and your property</li>
<li>Make sure you own the property or are authorized to approve the work</li>
<li>Provide a safe, legal place to work where we are allowed to perform repairs</li>
<li>Keep children and pets clear of the work area</li>
</ul>"""),
        ("payment", "Payment", "<p>Payment is due when the work is completed unless we agree otherwise in writing. We will give you an itemized invoice listing materials and labor.</p>"),
        ("cancellations", "Scheduling and Cancellations", "<p>Please let us know as early as possible if you need to cancel or reschedule. Arrival times are estimates and can be affected by traffic, weather or earlier jobs.</p>"),
        ("parts-warranty", "Materials and Workmanship", "<p>We use quality materials suited to the job unless you approve otherwise. Manufacturer warranties on products we install are passed on to you. Any workmanship warranty we offer will be stated on your invoice. Warranties do not cover damage from misuse, accidents, lack of maintenance, or repairs done by others.</p>"),
        ("liability", "Limitation of Liability", f"<p>To the fullest extent allowed by law, {BRAND} is not liable for indirect, incidental or consequential damages, such as loss of use or lost income. Our total liability for any claim related to a repair is limited to the amount you paid for that repair. Nothing in these terms limits rights you have under California law that cannot be waived.</p>"),
        ("site-use", "Use of the Site", "<p>Information on the Site is provided for general purposes and may change without notice. You agree not to misuse the Site, submit false information, or try to disrupt its operation. Site content, logos and text belong to us and may not be copied without permission.</p>"),
        ("law", "Governing Law", f"<p>These terms are governed by the laws of the State of California. Any dispute will be handled in the courts of San Bernardino County, California.</p>"),
        ("changes", "Changes to These Terms", "<p>We may update these terms from time to time. The \"Last updated\" date at the top shows when they last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about these terms? Contact us:</p>{contact_block()}"),
    ]
    legal_page("terms-and-conditions", "Terms & Conditions", f"Terms & Conditions | {BRAND} | {CITY}, {STATE}",
               f"Terms and conditions for using the {BRAND} website and booking handyman service in {CITY}, {STATE}.", s)


def build_cookies():
    s = [
        ("what", "What Are Cookies?", "<p>Cookies are small text files that websites store on your device. They help sites work properly, remember preferences, and sometimes track visitors.</p>"),
        ("our-cookies", "Cookies We Use", f"<p>{BRAND} does <strong>not</strong> set its own advertising, analytics or tracking cookies. We do not sell or share cookie data.</p>"),
        ("third-party", "Third-Party Cookies", """<p>Some features on the Site are provided by other companies, which may set their own cookies or collect technical data when they load:</p>
<ul>
<li><strong>Google Maps</strong> &ndash; the map in our footer may set cookies to show the map and remember your map settings.</li>
<li><strong>Google Fonts</strong> &ndash; delivers the fonts used on the Site and may log your IP address.</li>
<li><strong>Cloudflare</strong> &ndash; our hosting and security provider may set strictly necessary cookies to protect the Site from bots and attacks.</li>
<li><strong>Web3Forms</strong> &ndash; processes quote requests when you submit a form.</li>
</ul>
<p>These companies control their own cookies. Please see their privacy policies for details.</p>"""),
        ("manage", "How to Manage Cookies", "<p>You can block or delete cookies in your browser settings. Most browsers also let you block third-party cookies only. Blocking cookies may stop parts of the Site, such as the map, from working, but you can still call us or submit a quote request.</p>"),
        ("changes", "Changes to This Policy", "<p>We may update this Cookie Policy if the tools we use change. The \"Last updated\" date at the top shows when it last changed.</p>"),
        ("contact", "Contact Us", f"<p>Questions about cookies? Contact us:</p>{contact_block()}"),
    ]
    legal_page("cookie-policy", "Cookie Policy", f"Cookie Policy | {BRAND} | {CITY}, {STATE}",
               f"Learn how cookies are used on the {BRAND} website and how to manage them in your browser.", s)


def build_disclaimer():
    s = [
        ("general", "General Information", f"<p>The information on this Site, including repair tips, symptoms and service descriptions, is for general informational purposes only. Every home is different, and only an in-person inspection can confirm what your car needs.</p>"),
        ("no-diy", "Not Professional Advice for DIY Repairs", "<p>Content on this Site is not a substitute for a professional inspection. If you attempt repairs yourself based on information here, you do so at your own risk.</p>"),
        ("pricing", "Prices and Availability", "<p>Any prices, time estimates or service areas mentioned on the Site are approximate and may change. Your quote is confirmed only after we discuss the job with you.</p>"),
        ("trademarks", "Trademarks", f"<p>Brand and product names mentioned on this Site belong to their owners. {BRAND} is an independent handyman service and is not affiliated with or endorsed by any manufacturer.</p>"),
        ("photos", "Images", "<p>Some photos on this Site are stock images used for illustration and may not show our actual team or work.</p>"),
        ("contact", "Contact Us", f"<p>Questions? Contact us:</p>{contact_block()}"),
    ]
    legal_page("disclaimer", "Disclaimer", f"Disclaimer | {BRAND} | {CITY}, {STATE}",
               f"Website disclaimer for {BRAND}, a handyman service in {CITY}, {STATE}.", s)


def build_thanks():
    def body(r):
        return f"""
<section class="section"><div class="wrap narrow center">
  <h1>Thanks! We got your request.</h1>
  <p class="lead">We'll call you back shortly with a quote. Need help right now? Call us.</p>
  <p>{tel_link("btn btn-call btn-lg")}</p>
  <p><a href="{r}">Back to the homepage</a></p>
</div></section>"""
    page("thank-you/", f"Thank You | {BRAND}", "Thanks for your quote request.", body, [], priority="0.1")
    PAGES.pop()  # keep out of sitemap


def build_404():
    robots = '<meta name="robots" content="noindex">'
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Not Found | {BRAND}</title>{robots}<link rel="stylesheet" href="{SITE_URL}/assets/css/style.css"></head>
<body><main class="section"><div class="wrap narrow center"><h1>Page not found</h1><p>Sorry, that page doesn't exist. Need a handyman in {CITY}?</p>
<p><a class="btn btn-call btn-lg" href="tel:{PHONE_TEL}">Call {PHONE}</a></p><p><a href="{SITE_URL}/">Go to the homepage</a> &middot; <a href="{SITE_URL}/services/">Services</a> &middot; <a href="{SITE_URL}/contact/">Contact</a></p></div></main></body></html>"""
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(doc)


def build_meta_files():
    urls = "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        if STAGING:
            f.write("# STAGING - block all crawlers\nUser-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
    build_home()
    build_services_hub()
    for s in SERVICES:
        build_service(s)
    build_areas_hub()
    for c in CITIES:
        build_city(c)
    build_about()
    build_contact()
    build_privacy()
    build_terms()
    build_cookies()
    build_disclaimer()
    build_thanks()
    build_404()
    build_meta_files()
    print(f"Built {len(PAGES)} pages -> {OUT} ({'STAGING' if STAGING else 'PRODUCTION'}, {SITE_URL})")


if __name__ == "__main__":
    main()
