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
 "basecamp": {"id": "d-basecamp", "alt": "Basecamp's system: staff update the back office, which feeds the website guests use; takeaway goes to Uber Eats, delivery and tables to Tock, and our marketing brings guests back.",
   "cols": [[{"id": "staff", "label": "Restaurant staff", "kind": "people"}],
            [{"id": "office", "label": "Back office", "sub": "Menu, events, promotions, awards, gallery, reviews, chefs", "kind": "ours"}],
            [{"id": "site", "label": "basecampkitchen.uk", "sub": "Always current, no developer needed", "kind": "ours"},
             {"id": "mkt", "label": "Marketing", "sub": "Promotions and email campaigns", "kind": "ours"}],
            [{"id": "uber", "label": "Uber Eats", "sub": "Takeaway", "kind": "ext"},
             {"id": "tock", "label": "Tock", "sub": "Delivery and tables", "kind": "ext"}],
            [{"id": "guests", "label": "Guests", "kind": "people"}]],
   "edges": [("staff", "office"), ("office", "site"), ("office", "mkt"), ("site", "uber"), ("site", "tock"), ("uber", "guests"), ("tock", "guests"), ("mkt", "guests")]},
 "rk": {"id": "d-rk", "alt": "RK Education's website: pages written with the client become a static site that loads fast for students and costs little to host.",
   "cols": [[{"id": "copy", "label": "Pages written with RK", "kind": "plain"}],
            [{"id": "site", "label": "Static website", "sub": "Quick to load, nothing to maintain", "kind": "ours"}],
            [{"id": "host", "label": "Low-cost hosting", "kind": "ext"}],
            [{"id": "students", "label": "Students and families", "kind": "people"}]],
   "edges": [("copy", "site"), ("site", "host"), ("host", "students")]},
 "crystal": {"id": "d-crystal", "alt": "Crystal Himalayans' system: the team keeps a trek catalogue; trekkers search it, even with typos, send an enquiry from any trek, and each enquiry moves through a pipeline to a booking.",
   "cols": [[{"id": "team", "label": "Trek team", "kind": "people"}],
            [{"id": "cat", "label": "Trek catalogue", "sub": "Managed in a CMS", "kind": "ours"}],
            [{"id": "search", "label": "Search", "sub": "Copes with typos", "kind": "ours"}],
            [{"id": "enq", "label": "Enquiry on every trek", "kind": "ours"}],
            [{"id": "pipe", "label": "Enquiry pipeline", "sub": "Each enquiry through to a booking", "kind": "ours"}],
            [{"id": "trekkers", "label": "Trekkers", "kind": "people"}]],
   "edges": [("team", "cat"), ("cat", "search"), ("search", "enq"), ("enq", "pipe"), ("pipe", "trekkers")]},
 "astro": {"id": "d-astro", "alt": "AstroEngine: 62 chapters and 4,197 verses of the Brihat Parashara Hora Shastra became 2,089 rules and 134 remedies; the engine applies them to a birth chart and every line of the reading cites its verse.",
   "cols": [[{"id": "bphs", "label": "Brihat Parashara Hora Shastra", "sub": "62 chapters, 4,197 verses", "kind": "plain"}],
            [{"id": "rules", "label": "2,089 rules", "sub": "Every chart statement, made checkable", "kind": "ours"},
             {"id": "rem", "label": "134 remedies", "kind": "ours"}],
            [{"id": "engine", "label": "AstroEngine", "sub": "Applies the rules to a birth chart", "kind": "ours"}],
            [{"id": "reading", "label": "The reading", "sub": "Every line points to its verse", "kind": "ours"}],
            [{"id": "reader", "label": "The person reading", "kind": "people"}]],
   "edges": [("bphs", "rules"), ("bphs", "rem"), ("rules", "engine"), ("rem", "engine"), ("engine", "reading"), ("reading", "reader")]},
 "seal": {"id": "d-seal", "alt": "Seal Social: a person verifies their ID through Persona, whose documents never reach our servers, gets a paid account with no ads, and sees only the people they follow, newest first.",
   "cols": [[{"id": "person", "label": "A real person", "kind": "people"}],
            [{"id": "persona", "label": "Persona ID check", "sub": "Documents never touch our servers", "kind": "ext"}],
            [{"id": "acct", "label": "Verified account", "sub": "Paid, so no ads and no data sold", "kind": "ours"}],
            [{"id": "feed", "label": "Your feed", "sub": "People you follow, newest first", "kind": "ours"}]],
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
   "logo": ("/assets/img/clients/basecamp-logo.svg", 1478, 437), "draw": "basecamp",
   "short": "A restaurant in Cardiff. We built their website and the back office their staff use to run it, and we look after their marketing.",
   "tags": ["Web application", "Website", "Marketing"]},
  {"slug": "rk-education", "name": "RK Education", "where": "Australia", "status": ("done", "Delivered"),
   "logo": ("/assets/img/clients/rk-logo.png", 620, 482), "draw": "rk",
   "short": "A simple static website for an education and visa consultancy: quick to load, cheap to host, nothing to maintain.",
   "tags": ["Website"]},
  {"slug": None, "name": "Crystal Himalayans", "where": "Nepal", "status": ("progress", "Launching February 2027"),
   "logo": None, "draw": "crystal",
   "short": "A trek catalogue for a Nepal trekking operator: search that copes with typos, an enquiry form on every trek, and a pipeline that takes each enquiry through to a booking.",
   "tags": ["Web application", "Content management"]},
]

SERVICES = [
  {"slug": "web-applications", "name": "Web applications", "line": "Systems your team runs every day, like the back office behind Basecamp's website.",
   "title": "Web application development from Nepal · Wagle Universal Solutions",
   "desc": "Custom web applications and back-office systems built and kept running by Wagle Universal Solutions, for businesses in the UK, Australia and Nepal.",
   "lede": "Back offices, booking and enquiry systems, and the tools your team uses every day, built around how your business actually works.",
   "what": ["The back office behind basecampkitchen.uk: staff update the menu, events, promotions with start and end dates, awards, gallery, reviews, chefs and contact details themselves.",
            "The trek catalogue and enquiry pipeline for Crystal Himalayans: search that copes with typos, an enquiry on every trek, each enquiry tracked to a booking."],
   "draw": "basecamp", "examples": [("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/"), ("Crystal Himalayans", "/work/#crystal-himalayans")],
   "stack": ["ASP.NET Core MVC", "Next.js", "Payload CMS", "PostgreSQL", "MongoDB Atlas", "Docker", "AWS"],
   "faq": [("Do you work with businesses outside Nepal?", "Yes. Our clients are in the United Kingdom, Australia and Nepal. We work over email and calls, and you click through every milestone on a staging link."),
           ("How is a project priced?", "After a call, we write down what will be built and what won't. You then get a proposal with milestones and a price before any code is written. We aim to do the best work at the best price we can give."),
           ("What happens after launch?", "We stay on for fixes and changes. Basecamp has worked with us since 2024."),
           ("Which technologies do you use?", "Whatever suits the job and is easy to keep running. Recent work uses ASP.NET Core, Next.js, Payload CMS, PostgreSQL, MongoDB, Docker and AWS.")]},
  {"slug": "websites", "name": "Websites", "line": "Clear, fast sites that are cheap to host and easy to keep current, like RK Education's.",
   "title": "Website design and development · Wagle Universal Solutions, Nepal",
   "desc": "Fast, clear websites for small businesses, from simple static sites to sites your staff update themselves. Clients in the UK, Australia and Nepal.",
   "lede": "From a simple site that costs almost nothing to run, to one your staff update themselves every week.",
   "what": ["RK Education, Australia: a static website that loads quickly, costs little to host and needs no maintenance.",
            "Basecamp Indian Kitchen, Cardiff: a restaurant site that staff keep current themselves, with takeaway through Uber Eats and tables through Tock."],
   "draw": "rk", "examples": [("RK Education", "/work/rk-education/"), ("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")],
   "stack": ["Static HTML", "ASP.NET Core MVC", "Next.js"],
   "faq": [("Static or editable?", "If your content rarely changes, a static site is the fastest and cheapest to run. If it changes every week, like a restaurant's events and offers, you need one your staff can edit. We'll tell you which on the first call."),
           ("How is a project priced?", "After a call, we write down what will be built and what won't. You get a proposal with milestones and a price before any code is written."),
           ("Do you look after the site after launch?", "Yes, if you want us to. We stay on for fixes and changes."),
           ("Do you work with businesses outside Nepal?", "Yes, in the United Kingdom, Australia and Nepal.")]},
  {"slug": "product-development", "name": "Product development", "line": "From the first idea to a product people use and pay for, the way we built AstroEngine.",
   "title": "Software product development · Wagle Universal Solutions, Nepal",
   "desc": "From the first idea to software people use and pay for. Wagle Universal Solutions builds and runs its own products, AstroEngine and Seal Social.",
   "lede": "We build products of our own and run them for real users, so we know what it takes to get from an idea to software people pay for.",
   "what": ["AstroEngine (live): we read all 62 chapters and 4,197 verses of the Brihat Parashara Hora Shastra and turned them into 2,089 rules a computer can check, so every line of a reading points back to its verse.",
            "Seal Social (in progress): a social network for ID-verified people. Paid, so no ads; you see the people you follow, newest first."],
   "draw": "astro", "examples": [("AstroEngine", "/products/astroengine/"), ("Seal Social", "/products/seal-social/")],
   "stack": ["Next.js", "PostgreSQL", "Payments", "ID verification"],
   "faq": [("Can you build our idea from scratch?", "Yes. We start by writing down the smallest version that proves the idea, then build it in milestones you can try on a staging link."),
           ("Will you run it after launch?", "We run our own products for real users, and we can stay on to keep yours running."),
           ("How is a project priced?", "After a call and a written scope, you get a proposal with milestones and a price before any code is written.")]},
  {"slug": "marketing", "name": "Marketing", "line": "Promotions, email campaigns and your wider online presence, as we do for Basecamp.",
   "title": "Marketing for small businesses · Wagle Universal Solutions",
   "desc": "Promotions, email campaigns and online presence for small businesses, run alongside the website, as we do for Basecamp Indian Kitchen in Cardiff.",
   "lede": "Promotions, email campaigns and your online presence, run by the same team that runs your website.",
   "what": ["Basecamp Indian Kitchen: banners and campaigns for seasonal offers, festivals and events, email campaigns to their guest list, and keeping them consistent wherever guests find them online."],
   "draw": "basecamp", "examples": [("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")],
   "stack": [],
   "faq": [("Why have one team for the site and the marketing?", "A promotion only works if the site shows it on the right dates. When the same team runs both, the offer, the email and the website agree."),
           ("Do you work with businesses outside Nepal?", "Yes. Basecamp is in Cardiff, United Kingdom.")]},
]


# ---------------------------------------------------------------- pages

def status_html(s):
    k, t = s
    return f'<span class="status{" status--live" if k == "live" else " status--progress" if k == "progress" else ""}">{e(t)}</span>'

def client_card(c, wide=False):
    href = f"/work/{c['slug']}/" if c["slug"] else None
    media = drawing(DRAW[c["draw"]], caption=False)
    media = f'<a class="case-media case-media--draw" href="{href}" aria-label="{e(c["name"])} case study">{media}</a>' if href else f'<div class="case-media case-media--draw">{media}</div>'
    logo = f'<img class="case-mini-logo" src="{c["logo"][0]}" alt="" width="{c["logo"][1]}" height="{c["logo"][2]}">' if c["logo"] else ""
    more = f'<div class="case-more"><a class="link" href="{href}">Read the case study {ARROW}</a></div>' if href else ""
    anchor = f' id="{c["name"].lower().replace(" ", "-")}"'
    return f'''<article class="case{" case--wide" if wide else ""}"{anchor}>
  {media}
  <div class="case-body">
    <h3>{logo}{e(c["name"])}</h3>
    {status_html(c["status"])}
    <p><span class="where">{e(c["where"])}.</span> {e(c["short"])}</p>
    <ul class="tags">{"".join(f"<li>{e(t)}</li>" for t in c["tags"])}</ul>
    {more}
  </div>
</article>'''

PRODUCTS_BLOCK = f'''<a class="case-media ae-tile" href="/products/astroengine/" aria-label="AstroEngine">
  <figure class="shot ae-desktop">
    <div class="shot-bar"><i></i><i></i><i></i>astroengine.ai</div>
    <img src="/assets/shots/astroengine-desktop.webp" alt="AstroEngine home page with the free reading form" width="1600" height="1000" loading="lazy">
  </figure>
  <figure class="shot ae-verse">
    <img src="/assets/shots/astroengine-verse.webp" alt="A line from a sample reading with the verse it comes from, BPHS 17.28" width="1240" height="1080" loading="lazy">
  </figure>
</a>
<div class="products-row">
  <div class="ae-copy case-body">
    <h3>AstroEngine</h3>
    {status_html(("live", "Live"))}
    <p>Vedic astrology readings that cite their sources. We turned every statement about a birth chart in the Brihat Parashara Hora Shastra into a rule a computer can check, so every line of a reading points back to its verse.</p>
    <div class="figures"><div><strong>62</strong><span>chapters</span></div><div><strong>4,197</strong><span>verses</span></div><div><strong>2,089</strong><span>rules</span></div><div><strong>134</strong><span>remedies</span></div></div>
    <div class="case-more"><a class="link" href="/products/astroengine/">How we built it {ARROW}</a><a class="link" href="https://www.astroengine.ai" rel="noopener">astroengine.ai {OUT}</a></div>
  </div>
  <div class="note">
    <div class="note-head"><h3>Seal Social</h3>{status_html(("progress", "In progress"))}</div>
    <p>A social network where everyone is a real, verified person. You see the people you follow, in the order they posted.</p>
    <ul class="facts-list">
      <li><span>Accounts</span><span>ID-verified through Persona. The documents never touch our servers.</span></li>
      <li><span>Price</span><span>Paid, so there are no ads.</span></li>
      <li><span>Feed</span><span>People you follow, newest first.</span></li>
    </ul>
    <div class="case-more"><a class="link" href="/products/seal-social/">More about Seal Social {ARROW}</a></div>
  </div>
</div>
<p class="rnd">Both started in <a class="link" href="https://prayogsala.com/" rel="noopener">Prayogsala {OUT}</a>, our R&amp;D wing, where we try ideas in public before they become products.</p>'''

FOUNDER = f'''<section class="section" id="founder" aria-labelledby="founder-h">
  <div class="wrap founder">
    <img class="founder-photo" src="/assets/img/founder.webp" alt="Anish Wagle smiling on a suspension bridge in the hills of Nepal" width="960" height="1200" loading="lazy">
    <div class="founder-text">
      <p class="eyebrow">Who you'll work with</p>
      <h2 id="founder-h">Anish Wagle, founder and CEO</h2>
      <p>I studied computer engineering and spent almost six years as a software engineer before starting Wagle Universal Solutions in 2024. When you work with us, you talk to me: from the first call to the day your system is live, and after.</p>
      <p>Our aim is simple: the best work we can do, at the best price we can give.</p>
      <div class="case-more"><a class="link" href="/about/">About the company {ARROW}</a><a class="link" href="https://anishwagle.com/" rel="noopener">More about Anish {OUT}</a></div>
    </div>
  </div>
</section>'''

STEPS = '''<ol class="steps">
  <li><h3>A call, then a written scope</h3><p>We agree in writing what is being built, and what is not, before any code.</p></li>
  <li><h3>A proposal with milestones</h3><p>Fixed stages, each ending in something you can see and approve, with the price agreed up front.</p></li>
  <li><h3>A staging site to click through</h3><p>You try every milestone on a real link before it goes live.</p></li>
  <li><h3>Launch, then we keep it running</h3><p>We stay on after launch for fixes and changes.</p></li>
</ol>'''

def build():
    # ---------- home
    cards = "".join(client_card(c, wide=(i == 0)) for i, c in enumerate(CLIENTS))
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
        <p>Three businesses in three countries. Their sites belong to them, so instead of screenshots, here is the system we built for each.</p>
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
        <p>Every project, large or small, runs through the same four steps.</p>
      </div>
      {STEPS}
    </div>
  </section>
  {FOUNDER}
  <section class="section" id="about">
    <div class="wrap mission">
      <blockquote>We build software and systems that make people's work simpler, and we build them to keep working for years, not months.</blockquote>
    </div>
  </section>''', ld=[{"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Wagle Universal Solutions", "publisher": {"@id": ORG_ID}}])

    # ---------- work index
    page("/work/", "Our work · Wagle Universal Solutions",
         "Client work by Wagle Universal Solutions: a restaurant back office in Cardiff, a consultancy website in Australia and a trek booking system in Nepal.",
         head_block([("Home", "/"), ("Work", "/work/")], "Our work",
                    "Three businesses in three countries, and two products of our own. Each drawing shows the system we built, because the sites belong to our clients.") +
         f'''
  <div class="wrap">
    <div class="work work--page">{"".join(client_card(c, wide=(i == 0)) for i, c in enumerate(CLIENTS))}</div>
{next_link("Our own products", "/products/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/")])], contact_title="Need something like this?")

    # ---------- Basecamp
    b = CLIENTS[0]
    page("/work/basecamp-indian-kitchen/", "Restaurant website and back office, Cardiff · Basecamp Indian Kitchen case study",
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
    {drawing(DRAW["basecamp"])}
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
          <li>Hero section, including both buttons</li><li>Menu items</li><li>Events</li><li>Promotions, with start and end dates</li>
          <li>Awards</li><li>Gallery</li><li>About section</li><li>Home banners and carousel</li>
          <li>Chefs and team</li><li>Reviews and feedback</li><li>Contact details</li><li>Site settings and staff accounts</li>
        </ul>
        <p class="modules-note">Takeaway links out to Uber Eats. Delivery and table bookings link out to Tock.</p>
      </div>''')}
{block("Stack", '<ul class="stack-list"><li>ASP.NET Core MVC</li><li>MongoDB Atlas</li><li>Docker</li><li>AWS</li></ul>')}
{block("Services used", '<p class="prose"><a class="link" href="/services/web-applications/">Web applications</a> · <a class="link" href="/services/websites/">Websites</a> · <a class="link" href="/services/marketing/">Marketing</a></p>')}
{next_link("Next: RK Education", "/work/rk-education/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")]),
                 {"@type": "CreativeWork", "name": "Basecamp Indian Kitchen website and back office", "creator": {"@id": ORG_ID}, "url": SITE + "/work/basecamp-indian-kitchen/", "about": {"@type": "Restaurant", "name": "Basecamp Indian Kitchen", "url": "https://www.basecampkitchen.uk", "address": {"@type": "PostalAddress", "addressLocality": "Cardiff", "addressCountry": "GB"}}}],
         contact_title="Need something like this?")

    # ---------- RK
    page("/work/rk-education/", "Website for an education and visa consultancy, Australia · RK Education case study",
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
    {drawing(DRAW["rk"])}
{block("Overview", '''<div class="prose">
        <p>RK Education helps students with education and visas in Australia. What they needed was a clear website that students and families can trust, that loads quickly on any phone, and that doesn't need anyone to look after it.</p>
        <p>So we built a static site: plain pages with nothing to break, very cheap to host, and nothing to update unless the business changes.</p>
      </div>''')}
{block("Why static", '''<ul class="cs-services">
        <li><strong>Quick to load</strong><span>Plain pages with nothing to wait for.</span></li>
        <li><strong>Cheap to host</strong><span>No server or database to pay for.</span></li>
        <li><strong>Nothing to maintain</strong><span>No plugins or updates to keep up with.</span></li>
      </ul>''')}
{block("Services used", '<p class="prose"><a class="link" href="/services/websites/">Websites</a></p>')}
{next_link("Next: Basecamp Indian Kitchen", "/work/basecamp-indian-kitchen/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Work", "/work/"), ("RK Education", "/work/rk-education/")]),
                 {"@type": "CreativeWork", "name": "RK Education website", "creator": {"@id": ORG_ID}, "url": SITE + "/work/rk-education/", "about": {"@type": "Organization", "name": "RK Education", "url": "https://www.rkeducation.com.au"}}],
         contact_title="Need a website like this?")

    # ---------- products
    page("/products/", "Our own products · Wagle Universal Solutions",
         "Products built and run by Wagle Universal Solutions: AstroEngine, astrology readings that cite their sources, and Seal Social, a social network for verified people.",
         head_block([("Home", "/"), ("Products", "/products/")], "Our own products",
                    "We build and run software of our own. It's how we know what it takes to keep software running after launch.") + f'''
  <div class="wrap">
    {PRODUCTS_BLOCK}
{next_link("Client work", "/work/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/")])])

    page("/products/astroengine/", "AstroEngine · A rule engine for Vedic astrology, built by Wagle Universal Solutions",
         "How we built AstroEngine: 4,197 verses of the Brihat Parashara Hora Shastra turned into 2,089 checkable rules, so every line of a reading cites its verse.",
         head_block([("Home", "/"), ("Products", "/products/"), ("AstroEngine", "")], "AstroEngine",
                    "Vedic astrology readings that cite their sources, built from one classical text.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Status</dt><dd>{status_html(("live", "Live"))}</dd></div>
      <div><dt>Built in</dt><dd>Prayogsala, our R&amp;D wing</dd></div>
      <div><dt>Source text</dt><dd>Brihat Parashara Hora Shastra</dd></div>
      <div><dt>Live site</dt><dd><a class="link" href="https://www.astroengine.ai" rel="noopener">astroengine.ai {OUT}</a></dd></div>
    </dl>
    {drawing(DRAW["astro"])}
{block("The problem", '''<div class="prose">
        <p>An astrology reading is usually one person's word. You can't check where any line came from.</p>
        <p>We wanted every line of a reading to point back to the classical text it comes from, so anyone can check it.</p>
      </div>''')}
{block("What we built", '''<div class="prose">
        <p>We read every chapter of the Brihat Parashara Hora Shastra and turned each statement about a birth chart into a rule a computer can check. The engine applies those rules to a birth chart, and every line of the reading cites its verse.</p>
        <div class="figures"><div><strong>62</strong><span>chapters</span></div><div><strong>4,197</strong><span>verses</span></div><div><strong>2,089</strong><span>rules</span></div><div><strong>134</strong><span>remedies</span></div></div>
      </div>''')}
{block("What it shows about us", '<p class="prose">Turning a 62-chapter text into rules that hold up is careful, slow work, and it is the same work as turning a business\'s rules into software that behaves correctly. We do both the same way: read everything, write it down, and make every rule checkable.</p>')}
{next_link("Seal Social", "/products/seal-social/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/"), ("AstroEngine", "/products/astroengine/")]),
                 {"@type": "WebApplication", "name": "AstroEngine", "url": "https://astroengine.ai/", "applicationCategory": "LifestyleApplication", "operatingSystem": "Web", "creator": {"@id": ORG_ID}}])

    page("/products/seal-social/", "Seal Social · A social network for verified people, by Wagle Universal Solutions",
         "Seal Social is a social network where everyone is an ID-verified person, paid so there are no ads, with a feed of the people you follow, newest first.",
         head_block([("Home", "/"), ("Products", "/products/"), ("Seal Social", "")], "Seal Social",
                    "A social network where everyone is a real, verified person.") + f'''
  <div class="wrap">
    <dl class="cs-meta">
      <div><dt>Status</dt><dd>{status_html(("progress", "In progress"))}</dd></div>
      <div><dt>Built in</dt><dd>Prayogsala, our R&amp;D wing</dd></div>
      <div><dt>Price</dt><dd>Paid, no ads</dd></div>
      <div><dt>Site</dt><dd><a class="link" href="https://seal.social/" rel="noopener">seal.social {OUT}</a></dd></div>
    </dl>
    {drawing(DRAW["seal"])}
{block("How it works", '''<ul class="cs-services">
        <li><strong>Accounts</strong><span>ID-verified through Persona. The documents never touch our servers.</span></li>
        <li><strong>Price</strong><span>Paid, so there are no ads and nothing to sell about you.</span></li>
        <li><strong>Feed</strong><span>The people you follow, in the order they posted.</span></li>
      </ul>''')}
{next_link("AstroEngine", "/products/astroengine/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Products", "/products/"), ("Seal Social", "/products/seal-social/")]),
                 {"@type": "WebApplication", "name": "Seal Social", "url": "https://seal.social/", "applicationCategory": "SocialNetworkingApplication", "operatingSystem": "Web", "creator": {"@id": ORG_ID}}])

    # ---------- services
    page("/services/", "Services · Wagle Universal Solutions",
         "What Wagle Universal Solutions does: web applications, websites, product development and marketing, for businesses in the UK, Australia and Nepal.",
         head_block([("Home", "/"), ("Services", "/services/")], "What we do",
                    "Each of these is something we already do for a client or for ourselves.") + f'''
  <div class="wrap">
    <ul class="services services--links">{services}</ul>
    <section class="section" id="process" style="padding-bottom:0">
      <div class="section-top"><h2>How a project runs</h2><p>Every project, large or small, runs through the same four steps.</p></div>
      {STEPS}
    </section>
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Services", "/services/")])])

    for s in SERVICES:
        faq_html, faq_ld = faq(s["faq"])
        ex = " · ".join(f'<a class="link" href="{h}">{e(n)}</a>' for n, h in s["examples"])
        stack = f'<ul class="stack-list">{"".join(f"<li>{e(t)}</li>" for t in s["stack"])}</ul>' if s["stack"] else ""
        page(f"/services/{s['slug']}/", s["title"], s["desc"],
             head_block([("Home", "/"), ("Services", "/services/"), (s["name"], "")], e(s["name"]), e(s["lede"])) + f'''
  <div class="wrap">
    {drawing(DRAW[s["draw"]])}
{block("Where we've done it", '<div><ul class="cs-services">' + "".join(f"<li><strong>{'Example' if len(s['what']) == 1 else ['First example', 'Second example'][i]}</strong><span>{e(w)}</span></li>" for i, w in enumerate(s["what"])) + f'</ul><p class="modules-note">{ex}</p></div>')}
{block("How it runs", STEPS)}
{block("Technology", stack) if stack else ""}
{block("Questions", faq_html)}
{next_link("See all our work", "/work/")}
  </div>''', ld=[crumbs_ld([("Home", "/"), ("Services", "/services/"), (s["name"], f"/services/{s['slug']}/")]),
                     {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": ORG_ID}, "areaServed": ["Nepal", "United Kingdom", "Australia"], "url": f"{SITE}/services/{s['slug']}/"},
                     faq_ld], contact_title="Tell us what you need")

    # ---------- about
    page("/about/", "About Wagle Universal Solutions · Software company in Lalitpur, Nepal",
         "Wagle Universal Solutions Pvt. Ltd. is a software company registered in Lalitpur, Nepal, founded in 2024 by Anish Wagle. Its R&D wing is Prayogsala.",
         head_block([("Home", "/"), ("About", "/about/")], "About us",
                    "A software company from Nepal, founded in 2024, building for clients in three countries and running products of our own.") + f'''
  <div class="wrap">
    <div class="founder founder--page">
      <img class="founder-photo" src="/assets/img/founder.webp" alt="Anish Wagle smiling on a suspension bridge in the hills of Nepal" width="960" height="1200">
      <div class="founder-text">
        <p class="eyebrow">Founder and CEO</p>
        <h2>Anish Wagle</h2>
        <p>I studied computer engineering and spent almost six years as a software engineer before starting Wagle Universal Solutions in 2024. When you work with us, you talk to me: from the first call to the day your system is live, and after.</p>
        <p>Our aim is simple: the best work we can do, at the best price we can give.</p>
        <div class="case-more"><a class="link" href="https://anishwagle.com/" rel="noopener">More about Anish (Wagle D. Anish) {OUT}</a></div>
      </div>
    </div>
{block("Mission", '<blockquote class="pull">We build software and systems that make people\'s work simpler, and we build them to keep working for years, not months.</blockquote>')}
{block("What we do", '<ul class="cs-services">' + "".join(f'<li><strong><a class="link" href="/services/{s["slug"]}/">{e(s["name"])}</a></strong><span>{e(s["line"])}</span></li>' for s in SERVICES) + '</ul>')}
{block("Prayogsala, our R&amp;D wing", f'<div class="prose"><p>Prayogsala, Nepali for laboratory, is where we try ideas in public before they become products. AstroEngine and Seal Social both started there.</p><p><a class="link" href="https://prayogsala.com/" rel="noopener">prayogsala.com {OUT}</a></p></div>')}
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
{block("What happens next", STEPS)}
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
