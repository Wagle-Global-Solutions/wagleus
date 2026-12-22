# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Plain static HTML, CSS and JS at the repo root, hosted on GitHub Pages at www.wagleus.com
(user decision, 2026-10-20). No framework, no build step, no third-party requests. Pages:
`index.html`, `clients/<client>/index.html`, `privacy/index.html`, `404.html`. Each page
carries its own copy of the header and footer. The old `pages/*.html` URLs are instant-forward
stubs. `_config.yml` keeps PRODUCT.md, DESIGN.md and `docs/` off the published site. The site
is meant to grow page by page as new client and product information arrives.

## Users

Prospective clients who have already been referred. Most work reaches Wagle Universal
Solutions by referral: someone hears the name from a previous client, then looks the company
up before getting in touch. They arrive with a name and no evidence. Two groups, equal weight:

- Nepal businesses (example: Crystal Himalayans), often comparing against local agencies on
  price and on trust, and needing to see work at an international standard.
- Small businesses abroad, so far in the UK and Australia (examples: Basecamp Indian Kitchen,
  RK Education), wary of hiring a team they have never met, and needing to see that the
  company is registered, reachable and real.

Usually non-technical decision-makers, on a phone as often as a laptop, often opening the
link from WhatsApp or email.

## Product Purpose

A proof-of-work site with two jobs (user decision, 2026-12-22): the link the founder sends
after a referral, and a site that people searching for a software company like ours can find
on Google. A visitor should leave believing the company has delivered real software
for businesses like theirs, builds and runs its own products, holds itself to written
standards, and can be reached with one email. Each service, client and product has its own page so it can rank. Projects cost thousands of dollars and are
not impulse buys, so contact stays phone and email only: no form, because nobody would check
it (user decision, 2026-12-22). Positioning in the founder's words: we build the best, at the
best price.

Client work funds the company's own products. The site shows both halves but does not state
the funding model on client-facing pages.

## Positioning

A small software company from Nepal that delivers client projects in Nepal and abroad and
also builds its own products: AstroEngine (live) and Seal Social (in progress). The own-product
work is the proof a typical agency or freelancer cannot truthfully claim.

## Operating Context

- Pages live today: home (work, products, services, process, beliefs, contact), the
  Basecamp case study, privacy, 404. Planned as information arrives: RK Education and
  Crystal Himalayans case studies, AstroEngine and Seal Social pages, an About page.
- Original page plan (for reference):
  terms. Structure and copy rules in `docs/SITE_PLAN.md` §5.
- Two separate groups on the site, visibly different: "Clients we have worked for" and "Our
  own products".
- Contact is email (support@wagleus.com) and the business phone +977 974-083-1677. No
  contact form, ever (user decision, 2026-12-22).
- Links will mostly be pasted into WhatsApp, LinkedIn and email, so every page needs a proper
  title, description and Open Graph image.
- Analytics: none today. The privacy page says so; update it if analytics are ever added.

## Capabilities and Constraints

- Company: Wagle Universal Solutions Pvt. Ltd., founded 2024, registered at Imadol-3,
  Lalitpur, Nepal. Company registration no. 333041/80/81; VAT no. 619905129 (shown in the footer). Do not mention remote work, where the founder lives, or travel on the site (user decision, 2026-10-20). Never claim an office.
- Services: custom web applications, SaaS product development.
- Clients we have worked for:
  - Basecamp Indian Kitchen, Cardiff, United Kingdom (since June 2024, ongoing): we built
    basecampkitchen.uk and its back office (ASP.NET Core MVC, MongoDB Atlas, Docker, AWS). Staff
    edit the hero section and both its buttons, menu items, events, promotions (with start and
    end dates), awards, gallery, the about section, home banners and carousel, chefs, reviews,
    contact details and settings. There is no spreadsheet import. Takeaway links out to Uber
    Eats; delivery and table bookings link out to Tock. We also run their marketing:
    promotions, email marketing and overall online presence. The promotion designs are NOT
    shown on the site (user decision); marketing is described in words only. A testimonial
    has been requested.
  - RK Education, Australia: a simple static website for an education and visa consultancy
    (rkeducation.com.au). Year unconfirmed.
  - Crystal Himalayans, Nepal: trek catalogue and enquiry system, Next.js, Payload CMS,
    PostgreSQL. In progress, expected in production February 2027; not launched; currently runs on placeholder trek content. Shown
    by name and scope only until launch, and only with written client consent.
- Own products:
  - AstroEngine, live at astroengine.ai: a rule engine for the Brihat Parashara Hora
    Shastra; all 62 chapters and 4,197 verses read, 2,089 machine-checkable rules and 134
    remedies extracted.
  - Seal Social (seal.social, formerly the working name Sealchat), in progress: an ID-verified, paid, ad-free
    social network with no algorithmic feed.
- Prayogsala is the R&D wing of Wagle Universal Solutions, where AstroEngine and Seal Social
  were built; prayogsala.com is also the founder's build-in-public and YouTube site. Named as
  the R&D wing on About and in the products section, with a link (user decision, 2026-12-22).
- Founder: Anish Wagle (Wagle D. Anish), Founder and CEO. His own page is anishwagle.com; the
  site links to it from the founder section and About. Shared JSON-LD @ids:
  https://anishwagle.com/#person and https://wagleus.com/#organization.
- The 12 former free developer tools are removed.
- Client work is shown by name, live link and a written description of what was built (for
  Basecamp, the back office and everything it manages). No client screenshots: the work that
  matters is mostly backend, and the sites belong to the clients. Screenshots are for the
  company's own products only. Clients who do not consent to being named come off the site.

## Brand Commitments

- Name "Wagle Universal Solutions" and the WUSPL logo (`assets/img/WUSPL Logo/`, black
  single-colour mark: a W formed by two tower blocks under column capitals with nested peaks
  between them) are fixed. Colours, typography and layout are free; the August 2026
  "foundry specimen" look is explicitly rejected. Look: a studio portfolio in the manner of
  MetaLab and thoughtbot (user choice, 2026-10-20). Brand colour: rhododendron crimson
  #c41e3a, for actions and status only. No colour added for its own sake; other colour comes
  from the work (client logos, product screenshots).
- Mission, vision and values appear in the plain client-facing wording drafted in
  `docs/SITE_PLAN.md` §4. The canonical text stays in
  `Wagle Universal Solutions/00_Foundation/Mission_Vision_Values.md`.
- Nothing from the company constitution appears on the site, including the "what we will
  not build" list: the constitution is not public yet (user decision, 2026-12-22).
- Social: LinkedIn (wagle-universal-solutions), Facebook (WagleUniversalSolutions).

## Evidence on Hand

- Founder photo: `assets/img/founder.jpg`.
- Restaurant photography for Basecamp: `assets/img/IMG_8295.JPG`, `IMG_8298.JPG`,
  `IMG_8307.JPG`, `IMG_8316.JPG`, `2-01.jpg`, `A1 TAKEAWAY-1_11zon.jpg`.
- AstroEngine screenshots (desktop, mobile, sample-reading verse): `assets/shots/`.
- Client logos, original files only, never inverted or recoloured: `assets/img/clients/`
  (Basecamp SVG, RK PNG). Crystal Himalayans has no logo yet.
- basecampkitchen.uk already links back to wagleus.com in its footer.
- No testimonials, press, or outcome metrics are on hand. Do not fabricate any. Client quotes
  and consent are being requested.

## Product Principles

- Proof over claims: a referred visitor already has the name; every section must show
  something they could not have learned from the referral.
- Small-team honesty: say "we" for the company and name the founder plainly; never imply a
  team, an office, or a scale that does not exist.
- Clients and own products are different kinds of proof and are presented separately.
- Built for the chat-app link: fast on a phone, previews well, readable in one sitting.
