#!/usr/bin/env python3
"""Writes wagleus.com's static pages.

The site is plain HTML on GitHub Pages with no build step on the server. This script
is a local convenience: it holds the shared header, footer and contact block, the
system drawings, and each page's content, and writes finished HTML into the repo.
Edit here, run `python3 docs/build-pages.py`, commit the output. docs/ is never
published (_config.yml).
"""
import html, json, os, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.wagleus.com"
ORG_ID = "https://wagleus.com/#organization"
PERSON_ID = "https://anishwagle.com/#person"
EMAIL = "support@wagleus.com"
PHONE_HREF = "+9779740831677"
PHONE = "+977 974-083-1677"
UPDATED = "2026-12-22"
MAIL = f"mailto:{EMAIL}?subject=Project%20enquiry"
e = html.escape

ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
OUT = '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M4 2h6v6M10 2 3 9" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV = [("Work", "/work/"), ("Services", "/services/"), ("Products", "/products/"), ("About", "/about/"), ("Contact", "/contact/")]


# ---------------------------------------------------------------- system drawings
# A drawing is columns of nodes, read left to right on wide screens and top to
# bottom on phones. kind: ours (we built it, crimson), ext (a service we connect
# to, dashed), people (who uses it), plain.

def _wrap(s, n):
    return textwrap.wrap(s, n) or [""]

def _layout(cols, wide):
    if wide:
        W, nw, colgap, rowgap, pad = 1200, 200, None, 22, 24
        colgap = (W - 2 * pad - nw) / max(1, len(cols) - 1) if len(cols) > 1 else 0
    else:
        W, pad, rowgap = 360, 12, 46
    boxes, y_cursor = {}, pad
    heights = []
    for ci, col in enumerate(cols):
        if wide:
            hs = [30 + 22 + 18 * len(_wrap(n.get("sub", ""), 24)) if n.get("sub") else 52 for n in col]
            heights.append(sum(hs) + rowgap * (len(col) - 1))
        else:
            per = (W - 2 * pad - 12 * (len(col) - 1)) / len(col)
            wrapn = 34 if len(col) == 1 else 15
            hs = [30 + 22 + 17 * len(_wrap(n.get("sub", ""), wrapn)) if n.get("sub") else 52 for n in col]
            heights.append(max(hs))
    H = (max(heights) + 2 * pad) if wide else (sum(heights) + rowgap * (len(cols) - 1) + 2 * pad)
    for ci, col in enumerate(cols):
        if wide:
            hs = [30 + 22 + 18 * len(_wrap(n.get("sub", ""), 24)) if n.get("sub") else 52 for n in col]
            y = (H - (sum(hs) + rowgap * (len(col) - 1))) / 2
            x = pad + ci * colgap
            for n, h in zip(col, hs):
                boxes[n["id"]] = (x, y, nw, h, 24)
                y += h + rowgap
        else:
            per = (W - 2 * pad - 12 * (len(col) - 1)) / len(col)
            wrapn = 34 if len(col) == 1 else 15
            for i, n in enumerate(col):
                boxes[n["id"]] = (pad + i * (per + 12), y_cursor, per, heights[ci], wrapn)
            y_cursor += heights[ci] + rowgap
    return W, H, boxes

def _svg(d, wide):
    cols, edges = d["cols"], d["edges"]
    W, H, boxes = _layout(cols, wide)
    nodes = {n["id"]: n for col in cols for n in col}
    out = [f'<svg class="sys {"sys--wide" if wide else "sys--tall"}" viewBox="0 0 {W} {H:.0f}" role="img" aria-labelledby="{d["id"]}-{"w" if wide else "t"}">',
           f'<title id="{d["id"]}-{"w" if wide else "t"}">{e(d["alt"])}</title>']
    for i, (a, b, *lab) in enumerate(edges):
        ax, ay, aw, ah, _ = boxes[a]; bx, by, bw, bh, _ = boxes[b]
        if wide:
            x1, y1, x2, y2 = ax + aw, ay + ah / 2, bx, by + bh / 2
            mx = (x1 + x2) / 2
            p = f"M{x1:.0f} {y1:.0f} C{mx:.0f} {y1:.0f} {mx:.0f} {y2:.0f} {x2:.0f} {y2:.0f}"
        else:
            x1, y1, x2, y2 = ax + aw / 2, ay + ah, bx + bw / 2, by
            my = (y1 + y2) / 2
            p = f"M{x1:.0f} {y1:.0f} C{x1:.0f} {my:.0f} {x2:.0f} {my:.0f} {x2:.0f} {y2:.0f}"
        cls = "wire wire--ours" if nodes[a].get("kind") == "ours" or nodes[b].get("kind") == "ours" else "wire"
        out.append(f'<path class="{cls}" d="{p}" pathLength="1" style="--i:{i}"/>')
    for i, (nid, (x, y, w, h, wrapn)) in enumerate(boxes.items()):
        n = nodes[nid]; k = n.get("kind", "plain")
        out.append(f'<g class="node node--{k}" style="--i:{i}">')
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{14 if k != "people" else h/2:.0f}"/>')
        if k == "ours":
            out.append(f'<circle cx="{x + w - 14:.0f}" cy="{y + h - 14:.0f}" r="4"/>')
        ty = y + 30
        out.append(f'<text class="t1" x="{x + 16:.0f}" y="{ty:.0f}">{e(n["label"])}</text>')
        for j, line in enumerate(_wrap(n.get("sub", ""), wrapn) if n.get("sub") else []):
            out.append(f'<text class="t2" x="{x + 16:.0f}" y="{ty + 22 + j * (18 if wide else 17):.0f}">{e(line)}</text>')
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)

def drawing(d, caption=True):
    legend = ('<figcaption class="sys-key"><span class="key key--ours">Built by us</span>'
              '<span class="key key--ext">Services it connects to</span></figcaption>') if caption else ""
    return f'<figure class="sys-figure" data-draw>{_svg(d, True)}{_svg(d, False)}{legend}</figure>'

DRAW = {
 "astro": {"id": "d-astro", "alt": "AstroEngine: two Sanskrit texts, the Brihat Parashara Hora Shastra and the Muhurta Chintamani, became 2,349 rules and 134 remedies in our own rule language. The engine finds and weighs what applies to a chart, a language model writes only from the verses it is handed, and every line of the reading points to its verse.",
   "cols": [[{"id": "texts", "label": "Two Sanskrit texts", "sub": "BPHS and the Muhurta Chintamani", "kind": "plain"}],
            [{"id": "rules", "label": "2,349 rules", "sub": "In our own rule language", "kind": "ours"},
             {"id": "rem", "label": "134 remedies", "kind": "ours"}],
            [{"id": "engine", "label": "AstroEngine", "sub": "Finds and weighs what applies to a chart", "kind": "ours"}],
            [{"id": "llm", "label": "A language model", "sub": "Writes only from the verses it is handed", "kind": "ext"}],
            [{"id": "reading", "label": "The reading", "sub": "Every line points to its verse", "kind": "ours"}]],
   "edges": [("texts", "rules"), ("texts", "rem"), ("rules", "engine"), ("rem", "engine"), ("engine", "llm"), ("llm", "reading")]},
 "seal": {"id": "d-seal", "alt": "Seal Social: a person checks their ID once with a specialist provider, whose photos never reach us, gets one paid account with no ads, and sees their family and friends in the order they posted.",
   "cols": [[{"id": "person", "label": "A real person", "kind": "people"}],
            [{"id": "persona", "label": "ID check, once", "sub": "We never receive the photos", "kind": "ext"}],
            [{"id": "acct", "label": "One verified account", "sub": "$12 a year, no ads, no data sold", "kind": "ours"}],
            [{"id": "feed", "label": "Your feed", "sub": "Family and friends, in order", "kind": "ours"}]],
   "edges": [("person", "persona"), ("persona", "acct"), ("acct", "feed")]},
}


# ---------------------------------------------------------------- page frame

def header(path):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{n}</a>' for n, h in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="header" id="header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Wagle Universal Solutions, home">
      <img src="/assets/img/logo-mark.png" alt="" width="44" height="30">
      <span>Wagle<small>Universal Solutions</small></span>
    </a>
    <nav class="nav" aria-label="Main">{links}<a class="btn btn-primary btn-sm" href="{MAIL}">Email us</a></nav>
    <details class="menu">
      <summary>Menu</summary>
      <div>{links}<a href="{MAIL}">Email us</a><a href="tel:{PHONE_HREF}">Call {PHONE}</a></div>
    </details>
  </div>
</header>'''

def contact_block(title="Have a project in mind?"):
    return f'''<section class="contact" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <h2 id="contact-h">{e(title)}</h2>
    <div class="contact-ways">
      <a class="contact-mail" href="{MAIL}">{EMAIL}</a>
      <a class="contact-mail contact-tel" href="tel:{PHONE_HREF}">{PHONE}</a>
    </div>
    <div class="contact-meta">
      <span>Nepal · UTC+5:45</span>
      <span>We reply within 24 hours</span>
      <span>Clients in the UK, Australia and Nepal</span>
    </div>
  </div>
</section>'''

FOOTER = f'''<footer class="footer">
  <div class="wrap">
    <div></div>
    <address>
      <strong>Wagle Universal Solutions Pvt. Ltd.</strong><br>
      Imadol-3, Lalitpur, Nepal<br>
      Company registration no. 333041/80/81 · VAT no. 619905129
    </address>
    <nav aria-label="Footer">
      <a href="/work/">Work</a>
      <a href="/services/">Services</a>
      <a href="/about/">About</a>
      <a href="https://www.linkedin.com/company/wagle-universal-solutions" rel="noopener">LinkedIn</a>
      <a href="https://www.facebook.com/WagleUniversalSolutions" rel="noopener">Facebook</a>
      <a href="/privacy/">Privacy</a>
      <span>© <span data-year>2026</span></span>
    </nav>
  </div>
</footer>'''

ORG = {
  "@type": ["Organization", "ProfessionalService"], "@id": ORG_ID,
  "name": "Wagle Universal Solutions Pvt. Ltd.", "alternateName": "Wagle Universal Solutions",
  "url": SITE + "/", "logo": SITE + "/assets/img/logo-lockup.png", "image": SITE + "/assets/img/og.png",
  "description": "A software company from Nepal building web applications, websites and products for clients in the UK, Australia and Nepal, and products of its own.",
  "foundingDate": "2024", "email": EMAIL, "telephone": "+977-9740831677", "vatID": "619905129",
  "priceRange": "$$",
  "address": {"@type": "PostalAddress", "streetAddress": "Imadol-3", "addressLocality": "Lalitpur", "addressCountry": "NP"},
  "areaServed": ["Nepal", "United Kingdom", "Australia"],
  "founder": {"@id": PERSON_ID},
  "subOrganization": {"@type": "Organization", "@id": "https://prayogsala.com/#organization", "name": "Prayogsala", "url": "https://prayogsala.com/", "description": "The R&D wing of Wagle Universal Solutions."},
  "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "telephone": "+977-9740831677", "availableLanguage": ["English", "Nepali"]},
  "sameAs": ["https://www.linkedin.com/company/wagle-universal-solutions", "https://www.facebook.com/WagleUniversalSolutions"],
}

def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(trail)]}

def page(path, title, desc, body, ld=(), contact_title="Have a project in mind?", og_desc=None):
    graph = [dict(ORG)] if path == "/" else [{"@id": ORG_ID}]
    graph = [g for g in graph if len(g) > 1] + list(ld)
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False) if graph else ""
    doc = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{SITE}{path}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Wagle Universal Solutions">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(og_desc or desc)}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}/assets/img/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="/assets/favicon/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon/favicon-32x32.png">
  <link rel="apple-touch-icon" href="/assets/favicon/apple-touch-icon.png">
  <link rel="manifest" href="/assets/favicon/site.webmanifest">
  <link rel="preload" href="/assets/fonts/satoshi-700.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/satoshi-500.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/site.css">
  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{contact_block(contact_title)}
{FOOTER}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    PAGES.append(path)

def redirect(old_file, new_path):
    out = os.path.join(ROOT, old_file)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Moved · Wagle Universal Solutions</title>
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{SITE}{new_path}">
  <meta http-equiv="refresh" content="0; url={new_path}">
</head>
<body>
  <p>This page has moved. <a href="{new_path}">Continue</a>.</p>
</body>
</html>
''')

PAGES = []

def head_block(crumb, h1, lede, extra=""):
    c = " / ".join([f'<a href="{h}">{e(n)}</a>' for n, h in crumb[:-1]] + [e(crumb[-1][0])])
    return f'''  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb">{c}</nav>
    <header class="cs-head">
      <h1>{h1}</h1>
      <p class="hero-lede">{lede}</p>{extra}
    </header>
  </div>'''

def block(title, inner, cls=""):
    return f'''    <section class="cs-block {cls}">
      <h2>{title}</h2>
      {inner}
    </section>'''

def next_link(text, href):
    return f'''    <a class="next" href="{href}"><span>{e(text)}</span><svg width="40" height="40" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'''

def faq(items):
    lis = "".join(f'<details class="qa"><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in items)
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(__import__("re").sub("<[^>]+>", "", a))}} for q, a in items]}
    return f'<div class="faq">{lis}</div>', ld


# ---------------------------------------------------------------- shared facts

CLIENTS = [
  {"slug": "basecamp-indian-kitchen", "name": "Basecamp Indian Kitchen", "where": "Cardiff, United Kingdom", "status": ("live", "Ongoing since 2024"),
   "logo": ("/assets/img/clients/basecamp-logo.svg", 1478, 437),
   "short": "A restaurant in Cardiff. We built their website and the back office their staff use to run it, and we look after their marketing.",
   "tags": ["Web application", "Website", "Marketing"]},
  {"slug": "rk-education", "name": "RK Education", "where": "Australia", "status": ("done", "Delivered"),
   "logo": ("/assets/img/clients/rk-logo.png", 620, 482),
   "short": "A simple static website for an education and visa consultancy: quick to load, cheap to host, nothing to maintain.",
   "tags": ["Website"]},
  {"slug": "crystal-himalayans", "name": "Crystal Himalayans", "where": "Nepal", "status": ("progress", "Launching February 2027"),
   "logo": None,
   "short": "A trek catalogue for a Nepal trekking company with trekkers from around the world: search that copes with typos, an enquiry form on every trek, and a pipeline that takes each enquiry through to a booking.",
   "tags": ["Web application", "Content management"]},
  {"slug": "anishwagle-com", "name": "anishwagle.com", "where": "Our founder's site", "status": ("live", "Live"),
   "logo": None, "ours": True,
   "short": "A personal site that works as a digital card: who Anish is, in his own words, with 3D prayer flags, a wall of 51 photos you can open full screen, and a link to everything he builds.",
   "tags": ["Website", "3D and motion"]},
]
CLIENT_WORK = [c for c in CLIENTS if not c.get("ours")]

SERVICES = [
  {"slug": "web-applications", "name": "Web applications", "line": "Systems your team runs every day, like the back office behind Basecamp's website.",
   "title": "Web application development from Nepal · Wagle Universal Solutions",
   "desc": "Custom web applications and back-office systems built and kept running by Wagle Universal Solutions, for businesses in the UK, Australia and Nepal.",
   "lede": "Back offices, booking and enquiry systems, and the tools your team uses every day, built around how your business actually works.",
   "what": ["The back office behind basecampkitchen.uk: staff update the menu, events, promotions with start and end dates, awards, gallery, reviews, chefs and contact details themselves.",
            "The trek catalogue and enquiry pipeline for Crystal Himalayans: search that copes with typos, an enquiry on every trek, each enquiry tracked to a booking."],
   "draw": None, "examples": [("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/"), ("Crystal Himalayans", "/work/crystal-himalayans/")],
   "includes": [("A written scope first", "What the system does, who uses it and what it stores, agreed before any code."),
                ("An admin your staff run", "Your team makes everyday changes themselves, without waiting on a developer."),
                ("Staff accounts", "Each person signs in with their own account."),
                ("A staging site", "Every milestone goes up on a real link for you to try before it goes live."),
                ("Hosting and deployment", "On a managed platform or on your own server, whichever suits you. We set up the servers, the domain and the backups."),
                ("Training", "A session for whoever will run the admin day to day.")],
   "stack": ["ASP.NET Core MVC", "Next.js", "Payload CMS", "PostgreSQL", "MongoDB Atlas", "Docker", "AWS"],
   "faq": [("Do you work with businesses outside Nepal?", "Yes. Our clients are in the United Kingdom, Australia and Nepal. We work over email and calls, and you click through every milestone on a staging link."),
           ("How is a project priced?", "After a call, we write down what will be built and what won't. You then get a proposal with milestones and a price before any code is written. We aim to do the best work at the best price we can give."),
           ("Do you build everything at once?", "No. We build the smallest version that lets you start using it, then add the rest in phases. You start getting value sooner, and each phase still gets the polish it deserves."),
           ("What happens after launch?", "We stay on for fixes and changes. Basecamp has worked with us since 2024. You also get the full source code, so you're never tied to us."),
           ("Where will it be hosted?", "Wherever suits you. A managed platform takes care of the servers for you; your own private server (a VPS) gives you full control and often costs less as the site grows. We deploy to either."),
           ("Which technologies do you use?", "Whatever suits the job and is easy to keep running. Recent work uses ASP.NET Core, Next.js, Payload CMS, PostgreSQL, MongoDB, Docker and AWS.")]},
  {"slug": "websites", "name": "Websites", "line": "Clear, fast sites that are cheap to host and easy to keep current, like RK Education's.",
   "title": "Website design and development · Wagle Universal Solutions, Nepal",
   "desc": "Fast, clear websites for small businesses, from simple static sites to sites your staff update themselves. Clients in the UK, Australia and Nepal.",
   "lede": "From a simple site that costs almost nothing to run, to one your staff update themselves every week.",
   "what": ["RK Education, Australia: a static website that loads quickly, costs little to host and needs no maintenance.",
            "Basecamp Indian Kitchen, Cardiff: a restaurant site that staff keep current themselves, with takeaway through Uber Eats and tables through Tock.",
            "anishwagle.com, our founder's personal site: 3D prayer flags, scroll-driven motion and a photo wall, still a static site with nothing to maintain."],
   "draw": None, "examples": [("RK Education", "/work/rk-education/"), ("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/"), ("anishwagle.com", "/work/anishwagle-com/")],
   "includes": [("Works on any phone", "Laid out for small screens first, because that's where most visitors are."),
                ("Built to be found", "Page titles, descriptions, structured data and a sitemap from day one."),
                ("Search Console and analytics", "Connected, so you can see who finds you and how."),
                ("Hosting set up for you", "Domain, hosting and HTTPS configured, on a managed service or your own server, at the lowest running cost that suits the site."),
                ("Privacy and terms pages", "Your own text, or a standard one you approve."),
                ("The source code", "Handed over, so the site is yours.")],
   "stack": ["Static HTML", "ASP.NET Core MVC", "Next.js"],
   "faq": [("Static or editable?", "If your content rarely changes, a static site is the fastest and cheapest to run. If it changes every week, like a restaurant's events and offers, you need one your staff can edit. We'll tell you which on the first call."),
           ("How is a project priced?", "After a call, we write down what will be built and what won't. You get a proposal with milestones and a price before any code is written."),
           ("Do you look after the site after launch?", "Yes, if you want us to. We stay on for fixes and changes."),
           ("Do you work with businesses outside Nepal?", "Yes, in the United Kingdom, Australia and Nepal.")]},
  {"slug": "product-development", "name": "Product development", "line": "From the first idea to a product people use and pay for, the way we built AstroEngine.",
   "title": "Software product development · Wagle Universal Solutions, Nepal",
   "desc": "From the first idea to software people use and pay for. Wagle Universal Solutions builds and runs its own products, AstroEngine and Seal Social.",
   "lede": "We build products of our own and run them for real users, so we know what it takes to get from an idea to software people pay for.",
   "what": ["AstroEngine (live): we read all 62 chapters and 4,197 verses of the Brihat Parashara Hora Shastra and turned them into 2,103 rules a computer can check, so every line of a reading points back to its verse. A second text, the Muhurta Chintamani, now runs a free kundali milan and a muhurat calendar.",
            "Seal Social (in progress): a social network where every account is one ID-checked person, $12 a year with no ads, and your feed is your family and friends in the order they posted."],
   "draw": "astro", "examples": [("AstroEngine", "/products/astroengine/"), ("Seal Social", "/products/seal-social/")],
   "includes": [("The smallest version that proves it", "We write down the least the product must do to be worth paying for, and build that first."),
                ("Payments", "One-off payments, discounts and refunds, as AstroEngine takes them."),
                ("Sign-in without passwords", "Passkeys, as Seal Social uses."),
                ("Outside checks", "Services like ID verification, wired in so you keep as little personal data as possible."),
                ("Many languages", "AstroEngine's readings come in 20."),
                ("Running it", "We run our own products for real users, and we can run yours.")],
   "stack": ["Next.js", "TypeScript", "Payload CMS", "PostgreSQL", "Passkeys", "Payments", "ID verification"],
   "faq": [("Can you build our idea from scratch?", "Yes. We start by writing down the smallest version that proves the idea, then build it in milestones you can try on a staging link."),
           ("Will you run it after launch?", "We run our own products for real users, and we can stay on to keep yours running."),
           ("How is a project priced?", "After a call and a written scope, you get a proposal with milestones and a price before any code is written.")]},
  {"slug": "marketing", "name": "Marketing", "line": "Promotions, email campaigns and your wider online presence, as we do for Basecamp.",
   "title": "Marketing for small businesses · Wagle Universal Solutions",
   "desc": "Promotions, email campaigns and online presence for small businesses, run alongside the website, as we do for Basecamp Indian Kitchen in Cardiff.",
   "lede": "Promotions, email campaigns and your online presence, run by the same team that runs your website.",
   "what": ["Basecamp Indian Kitchen: banners and campaigns for seasonal offers, festivals and events, email campaigns to their guest list, and keeping them consistent wherever guests find them online."],
   "draw": None, "examples": [("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")],
   "includes": [("Seasonal and event promotions", "Festival menus, set menus and events, each with its own dates."),
                ("Banners on your own site", "Designed for the offer and shown while it runs."),
                ("Email campaigns", "Sent to your own customer list."),
                ("Your online presence", "Listings and profiles kept consistent with the site.")],
   "stack": [],
   "faq": [("Why have one team for the site and the marketing?", "A promotion only works if the site shows it on the right dates. When the same team runs both, the offer, the email and the website agree."),
           ("Do you work with businesses outside Nepal?", "Yes. Basecamp is in Cardiff, United Kingdom.")]},
  {"slug": "seo", "name": "SEO audits and fixes", "line": "An audit of the site you already have, then the fixes, so search engines can find and read it.",
   "title": "SEO audit and fixes for existing websites · Wagle Universal Solutions",
   "desc": "We audit existing websites for search problems and fix them: indexing, titles, structured data, speed on phones and broken links. From Nepal, for any country.",
   "lede": "You already have a website, but people can't find it. We audit it, tell you plainly what's wrong, and fix it.",
   "what": ["astroengine.ai, our own product: a library of articles, each with its own description, structured data and sitemap entry, checked in Google Search Console.",
            "wagleus.com, this site: every page has its own title, description and structured data, and the build fails if any link breaks."],
   "draw": None, "examples": [("AstroEngine", "/products/astroengine/")],
   "includes": [("Indexing", "Which of your pages Google has, which it skipped, and why."),
                ("Titles and descriptions", "What each page shows in search results, rewritten where it's missing or weak."),
                ("Structured data", "Telling search engines what your business is, where, and what each page is about."),
                ("Speed on phones", "What slows your pages down, and the fixes."),
                ("Broken links and redirects", "Old addresses that lead nowhere, sent to the right page."),
                ("A plain-language report", "What we found, what we fixed, and what's left.")],
   "stack": ["Google Search Console", "Schema.org structured data", "XML sitemaps"],
   "faq": [("Do I need a new website?", "Usually not. Most fixes are to titles, descriptions, structured data, redirects and speed, on the site you already have. If something can't be fixed without a rebuild, the audit says so."),
           ("How soon will it show?", "Search engines take weeks to read a site again, so changes show up over weeks, not days. We won't promise a ranking. Nobody honest can."),
           ("Does it matter what my site is built with?", "Most fixes work on any platform. Some need access to your hosting or your content management system.")]},
]

AFTER = '''<ul class="cs-services">
        <li><strong>Backups</strong><span>On a regular schedule, and a copy before every change to the database.</span></li>
        <li><strong>Security checks and updates</strong><span>The software under your site kept current.</span></li>
        <li><strong>Uptime monitoring</strong><span>We know when the site goes down, usually before you do.</span></li>
        <li><strong>Traffic monitoring</strong><span>We watch how busy it gets, and tell you when it's time for bigger servers.</span></li>
        <li><strong>Incidents</strong><span>If something breaks, we respond and fix it.</span></li>
      </ul>
      <p class="modules-note">All of this is optional. You choose what the plan covers.</p>'''

OWN = '''<div class="prose">
        <p>When the project is paid for, you get the full source code. If you'd rather host it yourself, or hire another engineer to look after it, you can. We'd rather you stay because the support is good than because you can't leave.</p>
      </div>'''


# ---------------------------------------------------------------- pages

def shot(name, alt, domain=None, w=1440, h=900):
    bar = f'<div class="shot-bar"><i></i><i></i><i></i>{domain}</div>' if domain else ''
    return f'<figure class="shot">{bar}<img src="/assets/shots/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"></figure>'

def closer_look(prefix, domain, alts, phone_alt):
    """Four desktop screenshots in a 2x2 grid, then one phone screenshot."""
    grid = "".join(shot(f"{prefix}-{i + 1}", a, domain) for i, a in enumerate(alts))
    phone = shot(f"{prefix}-m", phone_alt, None, 600, 1298)
    return block("A closer look", f'<div class="shots">{grid}</div><div class="shots shots--phones">{phone}</div>', "cs-block--full")

def status_html(s):
    k, t = s
    return f'<span class="status{" status--live" if k == "live" else " status--progress" if k == "progress" else ""}">{e(t)}</span>'

def logo_tile(c):
    if c["logo"]:
        white = c["slug"] == "rk-education"
        src, w, h = c["logo"]
        return white, f'<img class="case-logo{" case-logo--rk" if white else ""}" src="{src}" alt="{e(c["name"])} logo" width="{w}" height="{h}">'
    return False, f'<div class="case-wordmark"><strong>{e(c["name"])}</strong></div>'

AW_TILE = '''<figure class="shot aw-desktop"><div class="shot-bar"><i></i><i></i><i></i>anishwagle.com</div><img src="/assets/shots/anishwagle-hero.webp" alt="anishwagle.com: the name Wagle D. Anish over Himalayan peaks, with prayer flags carrying his titles" width="1440" height="900" loading="lazy"></figure>
  <figure class="shot aw-phone"><img src="/assets/shots/anishwagle-m-gallery.webp" alt="anishwagle.com on a phone: the photo wall" width="600" height="1298" loading="lazy"></figure>'''

CH_TILE = '''<figure class="shot aw-desktop"><div class="shot-bar"><i></i><i></i><i></i>staging.crystalhimalayatreks.com</div><img src="/assets/shots/crystal-1.webp" alt="Crystal Himalayans: Nepal's trails, planned in the detail that matters, with a trek search box" width="1440" height="900" loading="lazy"></figure>
  <figure class="shot aw-phone"><img src="/assets/shots/crystal-m2.webp" alt="A Crystal Himalayans trek page on a phone" width="600" height="1298" loading="lazy"></figure>'''
SHOT_TILES = {"anishwagle-com": AW_TILE, "crystal-himalayans": CH_TILE}

def client_card(c, wide=False):
    href = f"/work/{c['slug']}/" if c["slug"] else None
    white, inner = logo_tile(c)
    if c["slug"] in SHOT_TILES:
        white, inner = False, SHOT_TILES[c["slug"]]
    cls = "case-media case-media--white" if white else "case-media"
    if c["slug"] in SHOT_TILES:
        cls += " aw-tile"
    media = f'<a class="{cls}" href="{href}" aria-label="{e(c["name"])} case study">{inner}</a>' if href else f'<div class="{cls}">{inner}</div>'
    more = f'<div class="case-more"><a class="link" href="{href}">Read the case study {ARROW}</a></div>' if href else ""
    anchor = c["name"].lower().replace(" ", "-")
    tags = "".join(f"<li>{e(t)}</li>" for t in c["tags"])
    return f'''<article class="case{" case--wide" if wide else ""}" id="{anchor}">
  {media}
  <div class="case-body">
    <h3>{e(c["name"])}</h3>
    {status_html(c["status"])}
    <p><span class="where">{e(c["where"])}.</span> {e(c["short"])}</p>
    <ul class="tags">{tags}</ul>
    {more}
  </div>
</article>'''

def cs_hero(c):
    white, inner = logo_tile(c)
    return f'<div class="cs-hero{" cs-hero--white" if white else ""}">{inner}</div>'

PRODUCTS_BLOCK = f'''<a class="case-media ae-tile" href="/products/astroengine/" aria-label="AstroEngine">
  <figure class="shot ae-desktop">
    <div class="shot-bar"><i></i><i></i><i></i>astroengine.ai</div>
    <img src="/assets/shots/astroengine-desktop.webp" alt="AstroEngine home page: the live sky over Kathmandu beside the free reading form" width="1600" height="1000" loading="lazy">
  </figure>
  <figure class="shot ae-verse">
    <img src="/assets/shots/astroengine-verse.webp" alt="The opening verse, BPHS 3.1, and the rule that every line has a verse behind it" width="1240" height="870" loading="lazy">
  </figure>
</a>
<div class="products-row">
  <div class="ae-copy case-body">
    <h3>AstroEngine</h3>
    {status_html(("live", "Live"))}
    <p>Vedic astrology that cites its sources. We turned every statement about a birth chart in the Brihat Parashara Hora Shastra into a rule a computer can check, so every line of a reading points back to its verse. A second text, the Muhurta Chintamani, runs the free kundali milan and a muhurat calendar.</p>
    <div class="figures"><div><strong>62</strong><span>chapters</span></div><div><strong>4,197</strong><span>verses</span></div><div><strong>2,103</strong><span>rules</span></div><div><strong>134</strong><span>remedies</span></div></div>
    <div class="case-more"><a class="link" href="/products/astroengine/">How we built it {ARROW}</a><a class="link" href="https://www.astroengine.ai" rel="noopener">astroengine.ai {OUT}</a></div>
  </div>
  <div class="note">
    <div class="note-head"><h3>Seal Social</h3>{status_html(("progress", "In progress"))}</div>
    <p>A social network where every account is one real, ID-checked person. $12 a year with no ads, and your feed is your family and friends, in the order they posted.</p>
    {drawing(DRAW["seal"], caption=False)}
    <div class="case-more"><a class="link" href="/products/seal-social/">More about Seal Social {ARROW}</a></div>
  </div>
</div>
<p class="rnd">Both started in <a class="link" href="https://prayogsala.com/" rel="noopener">Prayogsala {OUT}</a>, our R&amp;D wing, where we try ideas in public before they become products.</p>'''

FOUNDER = f'''<section class="section" id="founder" aria-labelledby="founder-h">
  <div class="wrap founder">
    <img class="founder-photo" src="/assets/img/founder.webp" alt="Anish Wagle, founder and CEO of Wagle Universal Solutions" width="960" height="1200" loading="lazy">
    <div class="founder-text">
      <h2 id="founder-h">Anish Wagle, founder and CEO</h2>
      <p>I studied computer engineering and spent almost six years as a software engineer before starting Wagle Universal Solutions in 2024. I lead a small team, and when you work with us, you talk to me: from the first call to the day your system is live, and after.</p>
      <p>Our aim is simple: the best work we can do, at the best price we can give.</p>
      <div class="case-more"><a class="link" href="/about/">About the company {ARROW}</a><a class="link" href="https://anishwagle.com/" rel="noopener">More about Anish {OUT}</a></div>
    </div>
  </div>
</section>'''

STEPS = '''<ol class="steps">
  <li><h3>A call, then a written scope</h3><p>We agree in writing what is being built, and what is not, before any code. Changes later are quoted by email before we start them.</p></li>
  <li><h3>The smallest useful version first</h3><p>We build the core that lets you start working or earning, then finish the rest in phases, each with the polish it deserves.</p></li>
  <li><h3>Milestones you click through</h3><p>Each phase, with its price agreed up front, ends on a staging link you try before it goes live.</p></li>
  <li><h3>Launch, and the code is yours</h3><p>Fixes after launch, a maintenance plan if you want one, and the full source code either way.</p></li>
</ol>'''
STEPS_NOTE = "This is our usual structure. We shape it around what each client needs."

WHY = '''<ul class="cs-services why">
        <li><strong>You talk to the founder</strong><span>From the first call to launch and after, you deal with the person responsible for the work.</span></li>
        <li><strong>Earning sooner</strong><span>The smallest useful version goes live first, so the project starts paying for itself while we build the rest.</span></li>
        <li><strong>The code is yours</strong><span>Full source code on handover. Host it yourself or hire someone else to look after it if you want.</span></li>
        <li><strong>We run software ourselves</strong><span>AstroEngine is live and we run it ourselves, so we build what we know how to keep running.</span></li>
      </ul>'''

def build():
    # ---------- home
    cards = "".join(client_card(c, wide=(i == 0 or c.get("ours"))) for i, c in enumerate(CLIENTS))
    services = "".join(f'<li><a href="/services/{s["slug"]}/"><h3>{e(s["name"])}</h3><p>{e(s["line"])}</p>{ARROW}</a></li>' for s in SERVICES)
    page("/", "Wagle Universal Solutions · Software company in Nepal",
         "Software company from Nepal building web applications, websites and products for clients in the UK, Australia and Nepal, and products of our own.",
         f'''  <section class="hero">
    <div class="wrap">
      <h1>We build software for businesses in Nepal and abroad.</h1>
      <div class="hero-foot">
        <div>
          <p class="hero-lede">Web applications, websites and marketing for our clients, and products of our own. The best work we can do, at the best price we can give.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="{MAIL}">Email {EMAIL}</a>
            <a class="btn btn-outline" href="tel:{PHONE_HREF}">Call {PHONE}</a>
          </div>
        </div>
        <dl class="facts">
          <div><dt>Clients in</dt><dd>The United Kingdom, Australia and Nepal</dd></div>
          <div><dt>Our products</dt><dd>AstroEngine, live. Seal Social, in progress.</dd></div>
          <div><dt>Company</dt><dd>Wagle Universal Solutions Pvt. Ltd., registered in Lalitpur, Nepal, since 2024</dd></div>
        </dl>
      </div>
    </div>
  </section>
  <section class="section" id="work">
    <div class="wrap">
      <div class="section-top">
        <h2>Client work</h2>
        <p>Three businesses in three countries, from a restaurant back office in Cardiff to a trek booking system in Nepal, and our founder's own site.</p>
      </div>
      <div class="work">{cards}</div>
    </div>
  </section>
  <section class="section" id="products">
    <div class="wrap">
      <div class="section-top">
        <h2>Our own products</h2>
        <p>We build software of our own too, from the first idea to running it for real users.</p>
      </div>
      {PRODUCTS_BLOCK}
    </div>
  </section>
  <section class="section" id="services">
    <div class="wrap">
      <div class="section-top">
        <h2>What we do</h2>
        <p>Each of these is something we already do for a client or for ourselves.</p>
      </div>
      <ul class="services services--links">{services}</ul>
    </div>
  </section>
  <section class="section" id="process">
    <div class="wrap">
      <div class="section-top">
        <h2>How a project runs</h2>
        <p>{STEPS_NOTE}</p>
      </div>
      {STEPS}
    </div>
  </section>
  <section class="section" id="why">
    <div class="wrap">
      <div class="section-top">
        <h2>Why clients work with us</h2>
        <p>What you get from a small company that builds and runs its own software.</p>
      </div>
      {WHY}
    </div>
  </section>
  {FOUNDER}
  <section class="section" id="about">
    <div class="wrap mission">
      <blockquote>We build software and systems that make people's work simpler, and we build them to keep working for years, not months.</blockquote>
    </div>
  </section>''', ld=[{"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Wagle Universal Solutions", "publisher": {"@id": ORG_ID}}])

    # ---------- work index
    page("/work/", "Case studies: websites and web apps · Wagle Universal Solutions",
         "Work by Wagle Universal Solutions: a restaurant back office in Cardiff, a consultancy site in Australia, a trek booking system in Nepal and a 3D personal site.",
         head_block([("Home", "/"), ("Work", "/work/")], "Our work",
                    "Three businesses in three countries, and our founder's own site. Each case study says what we built, how, and what it does.") +
         f'''
  <div class="wrap">
    <div class="work work--page">{"".join(client_card(c, wide=(i == 0 or c.get("ours"))) for i, c in enumerate(CLIENTS))}</div>
{block("At a glance", '''<ul class="cs-services">
        <li><strong>Basecamp Indian Kitchen</strong><span>Cardiff, United Kingdom, since June 2024. A restaurant website, a back office the staff use to change it themselves, and their promotions and email marketing. <a class="link" href="/work/basecamp-indian-kitchen/">Case study</a></span></li>
        <li><strong>RK Education</strong><span>Australia. A static website for an education and visa consultancy: quick on any phone, cheap to host, nothing to maintain. <a class="link" href="/work/rk-education/">Case study</a></span></li>
        <li><strong>Crystal Himalayans</strong><span>Nepal, for trekkers from around the world, launching February 2027. A trek catalogue with typo-tolerant search, a page for every trek, and an enquiry pipeline the company runs from its admin. <a class="link" href="/work/crystal-himalayans/">Case study</a></span></li>
        <li><strong>anishwagle.com</strong><span>Our founder's own site. A static page with 3D prayer flags, a story that moves as you scroll, and 51 photos you can open full screen. <a class="link" href="/work/anishwagle-com/">Case study</a></span></li>
      </ul>''')}
{block("What the work has in common", '''<div class="prose">
        <p>Every project starts with the smallest version that does the job, so the client can start using it sooner. A consultancy that needs a clear website gets a static site. A restaurant that changes its offers every week gets a back office. A trekking company that answers the same questions every day gets a catalogue that answers them first.</p>
        <p>When a project is paid for, the client gets the full source code. Read more about <a class="link" href="/services/">our services</a> or how we <a class="link" href="/about/">work</a>.</p>
      </div>''')}
{next_link("Our own products", "/products/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/")])], contact_title="Need something like this?")

    # ---------- Basecamp
    b = CLIENTS[0]
    page("/work/basecamp-indian-kitchen/", "Restaurant website and back office, Cardiff · Case study",
         "How Wagle Universal Solutions built basecampkitchen.uk and the back office Basecamp Indian Kitchen's staff use to run it, and runs their marketing.",
         head_block([("Home", "/"), ("Work", "/work/"), ("Basecamp Indian Kitchen", "")], "Basecamp Indian Kitchen",
                    "Their website, the back office behind it, and their marketing.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Location</dt><dd>Cardiff, United Kingdom</dd></div>
      <div><dt>Since</dt><dd>June 2024</dd></div>
      <div><dt>Status</dt><dd>{status_html(("live", "Ongoing"))}</dd></div>
      <div><dt>Live site</dt><dd><a class="link" href="https://www.basecampkitchen.uk" rel="noopener">basecampkitchen.uk {OUT}</a></dd></div>
    </dl>
    {cs_hero(CLIENTS[0])}
{block("Overview", '''<div class="prose">
        <p>Basecamp cooks regional Indian and Himalayan food in Cardiff, slow-cooked with fresh ingredients and no artificial additives. The restaurant seats 110, holds 200 standing, and has a private room for meetings and events.</p>
        <p>A place like that changes every week: a new event, a festival menu, a promotion that runs for a weekend, another award. The website has to keep up without the team waiting on a developer, and the marketing has to bring guests back for each of those moments.</p>
      </div>''')}
{block("What we do for them", '''<ul class="cs-services">
        <li><strong>Website and back office</strong><span>We built basecampkitchen.uk and the system staff use to keep it current.</span></li>
        <li><strong>Promotions</strong><span>Banners and campaigns for seasonal offers, festivals and events.</span></li>
        <li><strong>Email marketing</strong><span>Campaigns to the restaurant's guest list.</span></li>
        <li><strong>Online presence</strong><span>Keeping Basecamp consistent and current wherever guests find it online.</span></li>
      </ul>''')}
{block("What staff run themselves", '''<div>
        <ul class="modules">
          <li>Home banners</li><li>Menu</li><li>Takeaway</li><li>Pre-theatre menu</li>
          <li>What's on: offers and news</li><li>Special events</li><li>Private events</li><li>Reservations</li>
          <li>Awards</li><li>Gallery</li><li>Team</li><li>About and contact details</li>
        </ul>
        <p class="modules-note">Takeaway links out to Uber Eats. Delivery and table bookings link out to Tock.</p>
      </div>''')}
{block("Why a back office, not a developer", '''<div class="prose">
        <p>If every change waits on a developer, the site falls behind, and a promotion that goes up late is a promotion lost. With the back office, the staff who know about a change make it themselves, the same day: a new dish, a new award, photos from last weekend.</p>
      </div>''')}
{block("How a seasonal offer goes out", '''<ol class="steps steps--3">
        <li><h3>Staff add it, with dates</h3><p>This Christmas it was a set menu, running from 6 November to 25 December 2026.</p></li>
        <li><h3>The site shows it</h3><p>It appears under Latest News and Promotions on the home page, with its dates.</p></li>
        <li><h3>We market it</h3><p>Banners and an email campaign to the guest list, built around the same offer.</p></li>
      </ol>''')}
{block("What guests find", '''<div>
        <ul class="modules">
          <li>Home</li><li>About</li><li>News and promotions</li><li>Awards</li>
          <li>Menu</li><li>Takeaway</li><li>Theatre meal</li><li>Events</li>
          <li>Team</li><li>Gallery</li><li>Contact</li><li>Book a table, on every page</li>
        </ul>
      </div>''')}
{closer_look("basecamp", "basecampkitchen.uk", ["The home page in December: a Christmas banner under the Base Camp logo and a menu with Book a Table", "Latest News and Promotions, showing the Christmas Set Menu with its dates", "Our Awards: the restaurant's 2026 awards, each one added by staff", "Private dining, venue hire and catering, each with its own photo"], "basecampkitchen.uk on a phone")}
{block("The back office", '<div class="shots">' + shot("basecamp-admin-1", "The website report: visitors, Book a Table clicks, menu views and event bookings over 30 days, with visitors by device", "basecampkitchen.uk/admin") + shot("basecamp-admin-2", "Reservations for a special event, grouped by night, with covers booked, dietary notes and a Seat button for each party", "basecampkitchen.uk/admin") + shot("basecamp-admin-3", "Editing the Takeaway page, with a live preview of the page beside the form", "basecampkitchen.uk/admin") + shot("basecamp-admin-4", "Special events: which ones are live, in the main menu or taking bookings, with dates and seats", "basecampkitchen.uk/admin") + '</div><p class="modules-note">Staff run all of this themselves, with no developer in the loop. Guest names in these screenshots are made up.</p>', "cs-block--full")}
{block("Stack", '<ul class="stack-list"><li>Next.js</li><li>React</li><li>Supabase</li><li>PostgreSQL</li></ul>')}
{block("Services used", '<p class="prose"><a class="link" href="/services/web-applications/">Web applications</a> · <a class="link" href="/services/websites/">Websites</a> · <a class="link" href="/services/marketing/">Marketing</a></p>')}
{next_link("Next: RK Education", "/work/rk-education/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")]),
                 {"@type": "CreativeWork", "name": "Basecamp Indian Kitchen website and back office", "creator": {"@id": ORG_ID}, "url": SITE + "/work/basecamp-indian-kitchen/", "about": {"@type": "Restaurant", "name": "Basecamp Indian Kitchen", "url": "https://www.basecampkitchen.uk", "address": {"@type": "PostalAddress", "addressLocality": "Cardiff", "addressCountry": "GB"}}}],
         contact_title="Need something like this?")

    # ---------- RK
    page("/work/rk-education/", "Education consultancy website, Australia · Case study",
         "A fast static website for RK Education, an education and visa consultancy in Australia: quick to load, cheap to host and nothing to maintain.",
         head_block([("Home", "/"), ("Work", "/work/"), ("RK Education", "")], "RK Education",
                    "A simple website for an education and visa consultancy in Australia.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Location</dt><dd>Australia</dd></div>
      <div><dt>Work</dt><dd>Website</dd></div>
      <div><dt>Status</dt><dd>{status_html(("done", "Delivered"))}</dd></div>
      <div><dt>Live site</dt><dd><a class="link" href="https://www.rkeducation.com.au" rel="noopener">rkeducation.com.au {OUT}</a></dd></div>
    </dl>
    {cs_hero(CLIENTS[1])}
{block("Overview", '''<div class="prose">
        <p>RK Education and Visa Services, incorporated in 2019, helps students study abroad: counselling, choosing a university and course, the paperwork for the application and the visa, and getting ready for interviews.</p>
        <p>What they needed was a clear website that students and families can trust, that loads quickly on any phone, and that doesn't need anyone to look after it. So we built a static site: plain pages with nothing to break, very cheap to host, and nothing to update unless the business changes.</p>
      </div>''')}
{block("What's on the site", '''<div>
        <ul class="modules">
          <li>Home</li><li>About</li><li>Study abroad</li><li>Contact</li>
        </ul>
        <p class="modules-note">Each of their services has its own section: expert counselling, student profiling, standardised tests, university and course selection, documentation and visa applications, interview preparation and internships.</p>
      </div>''')}
{block("Who it's for", '''<div class="prose">
        <p>Students and their families, deciding who to trust with a study-abroad application. They want to know what help is on offer, from counselling and choosing a course to the visa and the interview, and how to get in touch. The site gives each of those services its own section.</p>
      </div>''')}
{block("Why static", '''<ul class="cs-services">
        <li><strong>Quick to load</strong><span>Plain pages with nothing to wait for.</span></li>
        <li><strong>Cheap to host</strong><span>No server or database to pay for.</span></li>
        <li><strong>Nothing to maintain</strong><span>No plugins or updates to keep up with.</span></li>
      </ul>''')}
{block("Stack", '<ul class="stack-list"><li>Static HTML</li><li>Bootstrap</li><li>JavaScript</li></ul>')}
{block("What it shows about us", '''<div class="prose">
        <p>Not every business needs an app. A consultancy's website has one job: to tell a student and their family who they are dealing with, what help they can get, and how to get in touch. A static site does that on any phone, and costs almost nothing to keep online.</p>
        <p>We suggest the smallest thing that does the job, and build more only when the business needs it. See <a class="link" href="/services/websites/">websites</a>, or a larger build for <a class="link" href="/work/basecamp-indian-kitchen/">Basecamp Indian Kitchen</a>.</p>
      </div>''')}
{block("Services used", '<p class="prose"><a class="link" href="/services/websites/">Websites</a></p>')}
{next_link("Next: Crystal Himalayans", "/work/crystal-himalayans/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("RK Education", "/work/rk-education/")]),
                 {"@type": "CreativeWork", "name": "RK Education website", "creator": {"@id": ORG_ID}, "url": SITE + "/work/rk-education/", "about": {"@type": "Organization", "name": "RK Education", "url": "https://www.rkeducation.com.au"}}],
         contact_title="Need a website like this?")

    # ---------- Crystal Himalayans
    page("/work/crystal-himalayans/", "Trekking company website in Nepal · Case study",
         "The trek catalogue and enquiry system we are building for Crystal Himalayans, a Nepal trekking operator: typo-tolerant search, day-by-day treks, enquiries.",
         head_block([("Home", "/"), ("Work", "/work/"), ("Crystal Himalayans", "")], "Crystal Himalayans",
                    "A trek catalogue and enquiry system for a Nepal trekking company whose trekkers come from around the world.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Location</dt><dd>Nepal</dd></div>
      <div><dt>Customers</dt><dd>Trekkers from around the world</dd></div>
      <div><dt>Work</dt><dd>Web application</dd></div>
      <div><dt>Status</dt><dd>{status_html(("progress", "On staging, with sample data"))}</dd></div>
      <div><dt>Launch</dt><dd>February 2027</dd></div>
      <div><dt>Domain</dt><dd><a class="link" href="https://www.crystalhimalayatreks.com" rel="noopener">crystalhimalayatreks.com {OUT}</a></dd></div>
    </dl>
    <div class="shots shots--lead">{shot("crystal-1", "The Crystal Himalayans home page: Nepal's trails, planned in the detail that matters, with a trek search box", "staging.crystalhimalayatreks.com")}</div>
{block("Overview", '''<div class="prose">
        <p>Crystal Himalayans is a Nepali company that runs treks in Nepal for travellers from around the world. Until now, anyone planning a trek had to contact them to learn how hard a route is, what happens each day, or what guidance comes with it.</p>
        <p>The new website answers those questions on its own. A trekker can research and compare treks, then send an enquiry in one visit, and the company gets a second way to be found alongside the referrals it already has.</p>
        <p>Until launch, <a class="link" href="https://www.crystalhimalayatreks.com" rel="noopener">crystalhimalayatreks.com</a> shows a coming-soon page that points trekkers to the company directly.</p>
      </div>''')}
{block("A closer look", '<div class="shots">' + shot("crystal-2", "Trekking routes: search by trek, region or what you're after, with filters for region, difficulty, duration and rating", "staging.crystalhimalayatreks.com") + shot("crystal-3", "The Annapurna Base Camp Trek page: route, price, region, duration, difficulty and rating", "staging.crystalhimalayatreks.com") + shot("crystal-4", "A day-by-day itinerary next to the Enquire about this trek button", "staging.crystalhimalayatreks.com") + shot("crystal-5", "Destinations: every region, with how many treks run there", "staging.crystalhimalayatreks.com") + '</div><div class="shots shots--phones">' + shot("crystal-m", "The home page on a phone", None, 600, 1298) + shot("crystal-m2", "A trek page on a phone", None, 600, 1298) + '</div><p class="modules-note">From the staging site, with sample treks and enquiries. Nothing here is live yet: features may change before launch, more will be added, and the photos and copy change when the company sends its own.</p>', "cs-block--full")}
{block("What a trekker gets", '''<ul class="cs-services">
        <li><strong>Search that forgives typos</strong><span>Type a trek or a place the way you'd spell it, and still find it. Filter by price, location, difficulty, duration and rating.</span></li>
        <li><strong>Browse by destination</strong><span>Every trek in a region, in one list.</span></li>
        <li><strong>A full page for every trek</strong><span>Photo gallery, route and difficulty, a day-by-day itinerary, what's included and what isn't, notes to read before you go, and the guidance on offer.</span></li>
        <li><strong>An enquiry on every trek</strong><span>Name, phone or WhatsApp, email, travel date, group size and a message. No account and no payment.</span></li>
        <li><strong>A blog and a newsletter</strong><span>Written by the company, with share buttons on every page.</span></li>
      </ul>''')}
{block("What the company runs", '''<ul class="cs-services">
        <li><strong>Treks</strong><span>Add, edit and remove treks from the admin panel.</span></li>
        <li><strong>Guides</strong><span>A list of guides, and one assigned to each booking. The admin is warned if that guide is already booked on overlapping dates.</span></li>
        <li><strong>An enquiry pipeline</strong><span>Each enquiry moves through New, Lead, In Progress, Booked or Cancelled, so nothing is lost.</span></li>
        <li><strong>An alert for every enquiry</strong><span>An email with a link that opens WhatsApp straight to the person who asked, because a fast reply often wins the booking.</span></li>
      </ul>''')}
{block("The back office", '<div class="shots">' + shot("crystal-admin-1", "Admin dashboard: new enquiries waiting for a reply with a WhatsApp button, the pipeline by status, and the catalogue counts", "staging.crystalhimalayatreks.com/admin") + shot("crystal-admin-2", "The enquiries list: trek, travel date, status and assigned guide", "staging.crystalhimalayatreks.com/admin") + shot("crystal-admin-3", "One enquiry: travellers, message, status, assigned guide and a guide availability warning", "staging.crystalhimalayatreks.com/admin") + shot("crystal-admin-4", "Editing a trek: name, region, difficulty, duration, price, rating and cover image", "staging.crystalhimalayatreks.com/admin") + '</div><p class="modules-note">From the staging site, with sample enquiries. Features may change before launch. Once live, the company runs all of this itself, with no developer in the loop.</p>', "cs-block--full")}
{block("How we're building it", '''<div class="prose">
        <p>Trek pages are generated ahead of time and refreshed when the admin publishes a change, so they load fast and search engines can read every one. Each trek page has its own description and structured data.</p>
        <p>While the company settles on its logo, we picked working colours for the site, and both can be swapped later without a rebuild. Until the real treks, photos and itineraries arrive, the system runs on sample data, and the client reviews it on a staging site.</p>
      </div>''')}
{block("Stack", '<ul class="stack-list"><li>Next.js</li><li>Payload CMS</li><li>PostgreSQL</li></ul>')}
{block("Services used", '<p class="prose"><a class="link" href="/services/web-applications/">Web applications</a> · <a class="link" href="/services/websites/">Websites</a></p>')}
{next_link("Next: anishwagle.com", "/work/anishwagle-com/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("Crystal Himalayans", "/work/crystal-himalayans/")]),
                 {"@type": "CreativeWork", "name": "Crystal Himalayans trek catalogue and enquiry system", "creator": {"@id": ORG_ID}, "url": SITE + "/work/crystal-himalayans/", "about": {"@type": "Organization", "name": "Crystal Himalayans", "url": "https://www.crystalhimalayatreks.com", "address": {"@type": "PostalAddress", "addressCountry": "NP"}}}],
         contact_title="Need something like this?")

    # ---------- anishwagle.com
    sh = lambda n, alt, w=1440, h=900, bar=True: (f'<figure class="shot">' + ('<div class="shot-bar"><i></i><i></i><i></i>anishwagle.com</div>' if bar else '') + f'<img src="/assets/shots/anishwagle-{n}.webp" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"></figure>')
    page("/work/anishwagle-com/", "Personal website with 3D and motion · Case study",
         "How we built anishwagle.com: a static personal site with 3D prayer flags, scroll-driven motion, a 51-photo wall that opens full screen, and nothing to maintain.",
         head_block([("Home", "/"), ("Work", "/work/"), ("anishwagle.com", "")], "anishwagle.com",
                    "Our founder's personal site: a digital card that introduces him the way he'd introduce himself.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Work</dt><dd>Personal website</dd></div>
      <div><dt>Launched</dt><dd>December 2026</dd></div>
      <div><dt>Status</dt><dd>{status_html(("live", "Live"))}</dd></div>
      <div><dt>Live site</dt><dd><a class="link" href="https://anishwagle.com/" rel="noopener">anishwagle.com {OUT}</a></dd></div>
    </dl>
    <div class="shots shots--lead">{sh("hero", "The opening: the name Wagle D. Anish over Himalayan peaks, a portrait on a cord, and prayer flags printed with the titles Engineer, Entrepreneur, Creator and Philosopher")}</div>
{block("Overview", '''<div class="prose">
        <p>A personal site is the page people find when they search your name, and the link you send after you meet someone. Most are a photo and a list of jobs. This one is a story told in the person's own voice: what the D in his name stands for, why he left a career at 28, how he means to spend his life, and where he stands.</p>
        <p>It ends where a business card would: a short introduction and a link to every company and project he runs, so whoever finds him can find the rest.</p>
      </div>''')}
{block("More than a static page", '''<ul class="cs-services">
        <li><strong>3D prayer flags</strong><span>Drawn live in the browser, printed with his titles like woodblock prints on cotton. The prints are generated in code, not downloaded as images.</span></li>
        <li><strong>A story that moves as you scroll</strong><span>The portrait swings onto its cord, the flags drift past, and the sky darkens toward dusk as the story goes on.</span></li>
        <li><strong>A wall of 51 photos</strong><span>Each one drifts at its own speed, so the wall has depth. Click or tap any photo to see it full screen, then step through with the arrow keys or a swipe.</span></li>
        <li><strong>Cloth from code</strong><span>The woven backgrounds are drawn by the browser, so they cost nothing to download.</span></li>
        <li><strong>A calm version</strong><span>Visitors who ask their device for less motion get the whole story, still.</span></li>
        <li><strong>Found by name</strong><span>Structured data ties the person to his company and every project, so search engines connect them.</span></li>
      </ul>''')}
{block("A closer look", '''<div class="shots">''' + sh("dee", "The D section: a paragliding photo beside the story of the D in his name") + sh("gallery", "The photo wall: dozens of photos pinned at slight angles on a green cloth background") + sh("release", "The motto, I am the experiment, over a photo of him standing at the edge of a lake") + sh("ports", "Where the experiments land: a short introduction with his roles and links to each project") + '''</div>
      <div class="shots shots--phones">''' + sh("m-hero", "The opening on a phone", 600, 1298, False) + sh("m-gallery", "The photo wall on a phone", 600, 1298, False) + '''</div>''', "cs-block--full")}
{block("Nothing to maintain", '''<div class="prose">
        <p>For all that, it is a static site: plain files with no server and no database, hosted on GitHub Pages with HTTPS on its own domain. There is nothing to update and nothing to break.</p>
      </div>''')}
{block("Stack", '<ul class="stack-list"><li>HTML</li><li>CSS</li><li>JavaScript</li><li>three.js</li><li>GSAP</li><li>Lenis</li><li>GitHub Pages</li></ul>')}
{block("Want one like it?", '<p class="prose">A site like this works for founders, consultants, artists and anyone whose name is their business. See <a class="link" href="/services/websites/">websites</a>, or email us.</p>')}
{next_link("Next: Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("anishwagle.com", "/work/anishwagle-com/")]),
                 {"@type": "CreativeWork", "name": "anishwagle.com", "creator": {"@id": ORG_ID}, "url": SITE + "/work/anishwagle-com/", "about": {"@id": PERSON_ID}}],
         contact_title="Want a site like this?")

    # ---------- products
    page("/products/", "Our own products · Wagle Universal Solutions",
         "Software we build and run ourselves: AstroEngine, astrology readings that cite their sources, and Seal Social, a social network for ID-verified people.",
         head_block([("Home", "/"), ("Products", "/products/")], "Our own products",
                    "We build and run software of our own. It's how we know what it takes to keep software running after launch.") + f'''
  <div class="wrap">
    {PRODUCTS_BLOCK}
{block("Why a software company builds its own products", '''<div class="prose">
        <p>Building for a client ends at launch. Running a product doesn't: payments fail, people sign in from new devices, readers arrive in languages you didn't plan for, and something breaks at night. We run AstroEngine and Seal Social ourselves, so we deal with all of that first-hand.</p>
        <p>What we learn there goes into client work: passkeys for sign-in, payments, readings in 20 languages, admin panels staff can use, backups and monitoring.</p>
      </div>''')}
{block("What each one involved", '''<ul class="cs-services">
        <li><strong>AstroEngine</strong><span>A rule engine built from two classical texts, readings in 20 languages, birthplaces down to the village, a free kundali milan, a muhurat calendar, payments for $9.99 PDF readings, and a library of articles. <a class="link" href="/products/astroengine/">How we built it</a></span></li>
        <li><strong>Seal Social</strong><span>Sign-in with passkeys instead of passwords, an ID check where we never receive the photos, and a $12 yearly membership that comes with five accounts to give. <a class="link" href="/products/seal-social/">How we're building it</a></span></li>
      </ul>''')}
{block("Built in Prayogsala", f'''<div class="prose">
        <p>Prayogsala, our R&amp;D wing, is Nepali for laboratory: it's where we try ideas in public before they become products. Seal Social is being built in public on the Prayogsala YouTube channel.</p>
        <p><a class="link" href="https://prayogsala.com/" rel="noopener">prayogsala.com {OUT}</a></p>
      </div>''')}
{next_link("Client work", "/work/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/")])])

    page("/products/astroengine/", "AstroEngine: Vedic astrology software that cites its sources",
         "How we built AstroEngine: two classical texts turned into rules a computer can check, for birth chart readings, kundali milan and a muhurat calendar that cite their verses.",
         head_block([("Home", "/"), ("Products", "/products/"), ("AstroEngine", "")], "AstroEngine",
                    "Vedic astrology that cites its sources, built from two classical texts.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Status</dt><dd>{status_html(("live", "Live"))}</dd></div>
      <div><dt>Built in</dt><dd>Prayogsala, our R&amp;D wing</dd></div>
      <div><dt>Source texts</dt><dd>Brihat Parashara Hora Shastra, Muhurta Chintamani</dd></div>
      <div><dt>Languages</dt><dd>20</dd></div>
      <div><dt>Live site</dt><dd><a class="link" href="https://www.astroengine.ai" rel="noopener">astroengine.ai {OUT}</a></dd></div>
    </dl>
    {drawing(DRAW["astro"])}
{block("The problem", '''<div class="prose">
        <p>An astrology reading is usually one person's word. You can't check where any line came from.</p>
        <p>We wanted every line of a reading to point back to the classical text it comes from, so anyone can check it.</p>
      </div>''')}
{block("What we built", '''<div class="prose">
        <p>We read every chapter of the Brihat Parashara Hora Shastra and turned each statement about a birth chart into a rule a computer can check. The engine applies those rules to a birth chart, and every line of the reading cites its verse.</p>
        <p>Later we added a second text, the Muhurta Chintamani, written around 1600 and still the classic on choosing a good time and on matching a couple. Its chapter on marriage runs the kundali milan, and its rules for each rite run the muhurat calendar. The same rule holds: every verdict shows its verse, and if the text doesn't say it, neither do we.</p>
        <div class="figures"><div><strong>62</strong><span>chapters</span></div><div><strong>4,197</strong><span>verses</span></div><div><strong>2,103</strong><span>rules</span></div><div><strong>134</strong><span>remedies</span></div></div>
      </div>''')}
{block("Our own rule language", '''<div class="prose">
        <p>A verse like "if the lord of the lagna is in the 10th or the 4th" is a condition about a chart, so we wrote a small language for such conditions. Each one is a tree in JSON: <em>all</em>, <em>any</em>, <em>not</em> and <em>at least</em> nest over placements, aspects, dignity, strength, the running dasha and more, and <em>exists</em> handles "any planet that&hellip;".</p>
        <p>The hard part was where things are counted from. Most of the text counts houses from somewhere other than the ascendant: the 6th from the dasha lord, a kendra from the Moon, the 5th from the Karakamsha, the ascendant of the navamsha chart. The language makes each of those a reference frame, so a house number inside a rule means what the verse meant.</p>
        <p>Every rule names the verses it came from, its topics and whether the result is good or hard, and a cancelling rule can annul another. A JSON Schema is generated from the language itself and validates all 2,103 rules from the first book and 246 from the Muhurta Chintamani.</p>
      </div>''')}
{block("Where AI is used, and where it isn't", '''<div class="prose">
        <p>A language model never decides what a chart says. Code finds which rules hold, weighs them and picks the verses; the model only puts them into words.</p>
        <p><strong>Reading the text.</strong> A model helped turn verses into rules, constrained to the generated schema so it could only write conditions the engine can run. Every rule was then validated and checked against its verse, chapter by chapter, and the record of each chapter is kept.</p>
        <p><strong>Writing the reading.</strong> The paid reading is written one page at a time. The model gets the verses in the book's own words, the placements behind them and the engine's weighing. It may not name a placement, a date or a remedy it was not given, and may not turn a hard verse into good news.</p>
        <p><strong>Twenty languages.</strong> Readings and the kundali milan are translated by a model, and the numbers are checked after translation.</p>
        <p><strong>Ask AstroEngine.</strong> One call sorts a message: which person, which part of life, which rite. The answer comes from the engine's lines for that chart. Code then checks the wording and sends it back for a rewrite, up to twice. A message from someone who may be in danger gets a fixed reply that no model writes.</p>
      </div>''')}
{block("Unknown is not false", '''<div class="prose">
        <p>Every condition answers yes, no or unknown. Without a birth time the engine still reads from the Sun, and holds back everything that depends on the clock instead of guessing. A rule that needs a chart nobody supplied answers "unknown", never "no", so "you didn't ask" is never told as "this isn't in your chart".</p>
      </div>''')}
{block("Weighing, not shrugging", '''<div class="prose">
        <p>On almost every chart one verse promises wealth and another warns of loss. A reading that says both has said nothing, so the engine weighs them. A cancelling rule removes a result, an exception weakens it, and opposite results subtract. Each finding carries a weight from how specific its conditions are, the planet's strength and how large a claim the verse makes, and each part of life ends up with a direction and a measure of how much the text says.</p>
        <p>Houses split a topic further. The 2nd house is what is saved and the 11th is income as it arrives, so "strong savings, squeezed income" comes out as two answers, not as a contradiction. Where both sides really are equal, the reading says the text is divided.</p>
      </div>''')}
{block("The text over the popular version", '''<div class="prose">
        <p>Reading every verse turned up places where common practice differs from the book. The text teaches seven chara karakas, not the popular eight. It accepts an Arudha landing on its own house, which the modern convention "corrects". It names the Moon and Mercury as yogakarakas for Libra, where the usual formula would give Saturn. The engine follows the text, and where the tradition is genuinely split it makes the choice a setting.</p>
        <p>158 rules were once blocked on something the language couldn't express. Most turned out to be misread compounds or broken type in the scan, settled by reading the verse again against a second edition. The list of blocked rules ran to zero.</p>
      </div>''')}
{block("Accuracy underneath", '''<ul class="cs-services">
        <li><strong>Planet positions</strong><span>Swiss Ephemeris, with our Lahiri frame agreeing with its own to a thousandth of an arcsecond.</span></li>
        <li><strong>Charts beyond the birth chart</strong><span>The divisional charts, the yearly chart, the sky today, sign-based dasha systems and ashtakavarga, all from the text's own methods.</span></li>
        <li><strong>Tests</strong><span>More than 900 automated tests, many checked directly against a verse.</span></li>
      </ul>''')}
{block("What a visitor gets", '''<ul class="cs-services">
        <li><strong>A free reading in a minute or two</strong><span>Written from their own chart, with no account, in English or 19 other languages.</span></li>
        <li><strong>Birth places down to villages</strong><span>Typed the way people say them, with coordinates as a fallback.</span></li>
        <li><strong>Their planets' years</strong><span>A timeline of which period they're in and when the next one opens.</span></li>
        <li><strong>A full reading, if it rings true</strong><span>Every part of life, year by year, sent as a PDF for $9.99, every line traced to its verse.</span></li>
        <li><strong>A free kundali milan</strong><span>Both births in; out come the eight checks out of 36 points, the faults, and which faults the Muhurta Chintamani itself lifts, each with its Sanskrit verse.</span></li>
        <li><strong>A muhurat calendar</strong><span>A month at a time for eight rites, in the chosen place's own time, with the verse behind every day's verdict.</span></li>
        <li><strong>A marriage reading</strong><span>Both charts read together, with the book's best days for the wedding and their times, as a PDF for $9.99.</span></li>
        <li><strong>A library to learn from</strong><span>Articles on the planets, the signs, dashas and the partner chart.</span></li>
      </ul>''')}
{block("Rules it keeps", '''<ul class="cs-services">
        <li><strong>No fear</strong><span>No curses, no doom dates, no "you will".</span></li>
        <li><strong>Nothing to buy after</strong><span>It never sells gemstones or paid rituals.</span></li>
        <li><strong>Says what it doesn't know</strong><span>"Not in the text" is an answer it gives.</span></li>
      </ul>
      <p class="modules-note">Sidereal zodiac, Lahiri ayanamsa, whole-sign houses, and two texts: the Brihat Parashara Hora Shastra for the chart, the Muhurta Chintamani for matching and timing.</p>''')}
{closer_look("astroengine", "astroengine.ai", ["The home page: the sky over Kathmandu, live, beside the free reading form", "Kundali milan from the Muhurta Chintamani: both births in, the eight checks out", "The muhurat calendar: every day judged by the book, with its verse", "Every line has a verse behind it, from two classical texts"], "astroengine.ai on a phone: the live sky, turned back to any year")}
{block("Ask AstroEngine, open to testers", '<div class="prose"><p>A chat that already knows the visitor\'s chart. Sign in with Google, and the chart sits beside the conversation; add up to 10 people, keep notes, or remove everything. Answers cite their verse, and the page says plainly that it is an AI, not a human. It is open to testers only for now.</p></div>' + shot("astroengine-ask", "Ask AstroEngine: a greeting cited to the Muhurta Chintamani, suggested questions, and the visitor\'s own chart beside the chat", "astroengine.ai/ask", 1440, 719), "cs-block--full")}
{block("Stack", '<ul class="stack-list"><li>TypeScript rule engine and its own rule language</li><li>JSON Schema</li><li>Swiss Ephemeris</li><li>OpenAI models for writing, translation and chat</li><li>Next.js</li><li>Payload CMS</li><li>PostgreSQL on Supabase</li><li>Payments</li></ul>')}
{block("What it shows about us", '<p class="prose">Turning a 62-chapter text into rules that hold up is careful, slow work, and it is the same work as turning a business\'s rules into software that behaves correctly. We do both the same way: read everything, write it down, and make every rule checkable.</p>')}
{next_link("Seal Social", "/products/seal-social/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/"), ("AstroEngine", "/products/astroengine/")]),
                 {"@type": "WebApplication", "name": "AstroEngine", "url": "https://astroengine.ai/", "applicationCategory": "LifestyleApplication", "operatingSystem": "Web", "creator": {"@id": ORG_ID}}])

    page("/products/seal-social/", "Seal Social: a social network for ID-verified people",
         "Seal Social is a social network where every account is one ID-checked person: $12 a year, no ads, no data sold, and a feed of your family and friends in order.",
         head_block([("Home", "/"), ("Products", "/products/"), ("Seal Social", "")], "Seal Social",
                    "A social network where every account is one real, ID-checked person.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Status</dt><dd>{status_html(("progress", "Invited testers only"))}</dd></div>
      <div><dt>Built in</dt><dd>Prayogsala, our R&amp;D wing</dd></div>
      <div><dt>Price</dt><dd>$12 a year, with five accounts to give</dd></div>
      <div><dt>Site</dt><dd><a class="link" href="https://seal.social/" rel="noopener">seal.social {OUT}</a></dd></div>
    </dl>
    {drawing(DRAW["seal"])}
{block("The problem", '''<div class="prose">
        <p>On most social apps, many accounts aren't people, an algorithm picks what you see to keep you scrolling, and the company earns by selling ads against what it knows about you. A checkmark you can buy only proves someone paid.</p>
        <p>Seal Social is paid for by its members instead, and every promise it makes comes with a way to check it.</p>
      </div>''')}
{block("Five promises", '''<ul class="cs-services">
        <li><strong>One real person, one account</strong><span>Everyone checks a government ID once, so someone you block stays blocked.</span></li>
        <li><strong>Your feed is your friends, in order</strong><span>No suggestions. When you're caught up, it says so.</span></li>
        <li><strong>No ads, no data for sale</strong><span>Membership is the only income. No trackers or analytics anywhere.</span></li>
        <li><strong>We check your ID once, then let it go</strong><span>A specialist provider runs the check, and we never receive the photos.</span></li>
        <li><strong>You can leave with everything</strong><span>Download what you've posted and delete your account whenever you want.</span></li>
      </ul>''')}
{block("What it keeps", '''<ul class="cs-services">
        <li><strong>Kept</strong><span>Real name, country, birth year, and one-way fingerprints of the ID number and of the name and birth date, which can't be turned back into either.</span></li>
        <li><strong>Never kept</strong><span>Photos of the ID, the selfie and video, and the document number.</span></li>
      </ul>''')}
{block("What exists today", '''<ul class="cs-services">
        <li><strong>Built, October 2026</strong><span>The founding list, sign-in with a passkey and no password, your page in four styles, posts, photos and articles for the world or just your friends, and leaving with everything.</span></li>
        <li><strong>Next</strong><span>The ID check. Nobody from outside joins until it works, because without it the seal would mean nothing.</span></li>
      </ul>''')}
{closer_look("seal", "seal.social", ["The seal.social home page: a social network for real people, with the founding list", "The promises, each with a way to check it yourself", "What Seal Social keeps about you, and what it never keeps", "Where the $12 goes, line by line, for you and five gifts"], "seal.social on a phone")}
{block("Stack", '<ul class="stack-list"><li>Next.js</li><li>TypeScript</li><li>PostgreSQL</li><li>Passkeys</li><li>ID verification</li></ul>')}
{block("What it shows about us", '<p class="prose">Privacy designed in from the start: keep the least personal data the product can work with, store a one-way fingerprint instead of an ID number, and write every promise so a user can check it.</p>')}
{next_link("AstroEngine", "/products/astroengine/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/"), ("Seal Social", "/products/seal-social/")]),
                 {"@type": "WebApplication", "name": "Seal Social", "url": "https://seal.social/", "applicationCategory": "SocialNetworkingApplication", "operatingSystem": "Web", "creator": {"@id": ORG_ID}}])

    # ---------- services
    page("/services/", "Services · Wagle Universal Solutions",
         "What Wagle Universal Solutions does: web applications, websites, product development, marketing and SEO fixes, for businesses in the UK, Australia and Nepal.",
         head_block([("Home", "/"), ("Services", "/services/")], "What we do",
                    "Each of these is something we already do for a client or for ourselves.") + f'''
  <div class="wrap">
    <ul class="services services--links">{services}</ul>
    <section class="section" id="process" style="padding-bottom:0">
      <div class="section-top"><h2>How a project runs</h2><p>{STEPS_NOTE}</p></div>
      {STEPS}
    </section>
{block("The code is yours", OWN)}
{block("After launch, if you want us", AFTER)}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Services", "/services/")])])

    for s in SERVICES:
        faq_html, faq_ld = faq(s["faq"])
        ex = " · ".join(f'<a class="link" href="{h}">{e(n)}</a>' for n, h in s["examples"])
        stack = f'<ul class="stack-list">{"".join(f"<li>{e(t)}</li>" for t in s["stack"])}</ul>' if s["stack"] else ""
        page(f"/services/{s['slug']}/", s["title"], s["desc"],
             head_block([("Home", "/"), ("Services", "/services/"), (s["name"], "")], e(s["name"]), e(s["lede"])) + f'''
  <div class="wrap">
    {drawing(DRAW[s["draw"]]) if s["draw"] else ""}
{block("Where we've done it", '<div><ul class="cs-services">' + "".join(f"<li><strong>{'Example' if len(s['what']) == 1 else ['First example', 'Second example', 'Third example'][i]}</strong><span>{e(w)}</span></li>" for i, w in enumerate(s["what"])) + f'</ul><p class="modules-note">{ex}</p></div>')}
{block("What you get", '<ul class="cs-services">' + "".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in s["includes"]) + '</ul>')}
{block("How it runs", STEPS)}
{block("The code is yours", OWN)}
{block("After launch, if you want us", AFTER)}
{block("Technology", stack) if stack else ""}
{block("Questions", faq_html)}
{next_link("See all our work", "/work/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Services", "/services/"), (s["name"], f"/services/{s['slug']}/")]),
                     {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": ORG_ID}, "areaServed": ["Nepal", "United Kingdom", "Australia"], "url": f"{SITE}/services/{s['slug']}/"},
                     faq_ld], contact_title="Tell us what you need")

    # ---------- about
    page("/about/", "About Wagle Universal Solutions · Software company, Nepal",
         "Wagle Universal Solutions Pvt. Ltd. is a software company registered in Lalitpur, Nepal, founded in 2024 by Anish Wagle. Its R&D wing is Prayogsala.",
         head_block([("Home", "/"), ("About", "/about/")], "About us",
                    "A software company from Nepal, founded in 2024, building for clients in three countries and running products of our own.") + f'''
  <div class="wrap">
    <div class="founder founder--page">
      <img class="founder-photo" src="/assets/img/founder.webp" alt="Anish Wagle, founder and CEO of Wagle Universal Solutions" width="960" height="1200">
      <div class="founder-text">
        <h2>Anish Wagle, founder and CEO</h2>
        <p>I studied computer engineering and spent almost six years as a software engineer before starting Wagle Universal Solutions in 2024. I lead a small team, and when you work with us, you talk to me: from the first call to the day your system is live, and after.</p>
        <p>Our aim is simple: the best work we can do, at the best price we can give.</p>
        <div class="case-more"><a class="link" href="https://anishwagle.com/" rel="noopener">More about Anish (Wagle D. Anish) {OUT}</a></div>
      </div>
    </div>
{block("Mission", '<blockquote class="pull">We build software and systems that make people\'s work simpler, and we build them to keep working for years, not months.</blockquote>')}
{block("How we work", WHY)}
{block("What we do", '<ul class="cs-services">' + "".join(f'<li><strong><a class="link" href="/services/{s["slug"]}/">{e(s["name"])}</a></strong><span>{e(s["line"])}</span></li>' for s in SERVICES) + '</ul>')}
{block("Our clients", '<ul class="cs-services">' + "".join(f'<li><strong><a class="link" href="/work/{c["slug"]}/">{e(c["name"])}</a></strong><span>{e(c["where"])}. {e(c["short"])}</span></li>' for c in CLIENT_WORK) + '</ul>')}
{block("Prayogsala, our R&amp;D wing", f'<div class="prose"><p>Prayogsala, Nepali for laboratory, is where we try ideas in public before they become products. AstroEngine and Seal Social both started there, and Seal Social is being built in public on the Prayogsala YouTube channel.</p><p><a class="link" href="https://prayogsala.com/" rel="noopener">prayogsala.com {OUT}</a></p></div>')}
{block("Prayogsala, up close", '<div class="shots">' + shot("prayogsala-1", "The Prayogsala home page: I am not an expert, I am the experiment", "prayogsala.com") + shot("prayogsala-2", "The films: every experiment is filmed before it counts", "prayogsala.com") + shot("prayogsala-3", "Nepal's 77 districts, with the ones reached so far filled in", "prayogsala.com") + shot("prayogsala-4", "The photograph library, free to reuse under CC BY 4.0", "prayogsala.com/photographs") + '</div><div class="shots shots--phones">' + shot("prayogsala-m", "prayogsala.com on a phone", None, 600, 1298) + '</div>', "cs-block--full")}
{block("The company", '''<dl class="cs-meta cs-meta--plain">
        <div><dt>Name</dt><dd>Wagle Universal Solutions Pvt. Ltd.</dd></div>
        <div><dt>Founded</dt><dd>2024</dd></div>
        <div><dt>Registered</dt><dd>Imadol-3, Lalitpur, Nepal</dd></div>
        <div><dt>Registration no.</dt><dd>333041/80/81</dd></div>
        <div><dt>VAT no.</dt><dd>619905129</dd></div>
        <div><dt>Clients in</dt><dd>United Kingdom, Australia, Nepal</dd></div>
      </dl>''')}
{next_link("See our work", "/work/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("About", "/about/")]),
                 {"@type": "AboutPage", "url": SITE + "/about/", "mainEntity": {"@id": ORG_ID}},
                 {"@type": "Person", "@id": PERSON_ID, "name": "Anish Wagle", "alternateName": "Wagle D. Anish", "jobTitle": "Founder and CEO", "url": "https://anishwagle.com/", "worksFor": {"@id": ORG_ID}}])

    # ---------- contact
    page("/contact/", "Contact Wagle Universal Solutions · Email or call",
         "Email support@wagleus.com or call +977 974-083-1677 to talk about a project. You talk to the founder, and we reply within 24 hours.",
         head_block([("Home", "/"), ("Contact", "/contact/")], "Let's talk about your project",
                    "Email or call. You'll talk to the founder, and we reply within 24 hours.") + f'''
  <div class="wrap">
    <div class="ways">
      <a class="way" href="{MAIL}"><span>Email</span><strong>{EMAIL}</strong>{ARROW}</a>
      <a class="way" href="tel:{PHONE_HREF}"><span>Phone</span><strong>{PHONE}</strong>{ARROW}</a>
    </div>
{block("What to put in your first email", '''<ul class="cs-services">
        <li><strong>What you need</strong><span>A few lines on the business and the problem. No technical detail needed.</span></li>
        <li><strong>When</strong><span>Any date you're working towards.</span></li>
        <li><strong>Budget</strong><span>A rough range, if you have one. It helps us suggest the right size of solution.</span></li>
      </ul>''')}
{block("Already have a website?", '<p class="prose">Send us its address. We\'ll start with an <a class="link" href="/services/seo/">audit</a> and tell you plainly what we\'d fix, and what we wouldn\'t.</p>')}
{block("What happens next", STEPS)}
{block("The code is yours", OWN)}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Contact", "/contact/")]),
                 {"@type": "ContactPage", "url": SITE + "/contact/", "mainEntity": {"@id": ORG_ID}}], contact_title="Ready when you are")

    # ---------- old URLs
    redirect("clients/basecamp-indian-kitchen/index.html", "/work/basecamp-indian-kitchen/")
    redirect("pages/about-us.html", "/about/")
    redirect("pages/contact-us.html", "/contact/")

    # ---------- sitemap
    urls = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>" for p in PAGES + ["/privacy/"])
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')


if __name__ == "__main__":
    build()
    # self-check: every page parses as JSON-LD and links only to pages that exist
    import re
    for p in PAGES:
        f = os.path.join(ROOT, p.strip("/"), "index.html") if p != "/" else os.path.join(ROOT, "index.html")
        s = open(f).read()
        json.loads(re.search(r'ld\+json">(.*?)</script>', s, re.S).group(1))
        for href in re.findall(r'href="(/[^"#?]*)', s):
            if href.startswith("/assets/"):
                assert os.path.exists(os.path.join(ROOT, href.lstrip("/"))), (p, href)
            elif href.endswith("/"):
                assert os.path.exists(os.path.join(ROOT, href.strip("/"), "index.html")) or href == "/", (p, href)
    print(f"wrote {len(PAGES)} pages")
