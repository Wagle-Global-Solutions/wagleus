# wagleus.com redesign plan (December 2026)

Builds on `docs/SITE_PLAN.md` (October 2026) and `PRODUCT.md`. Kept off the published site by `_config.yml`.

## What changes, and why

In October the site was planned as a link the founder sends after a referral, and search was meant to cover only the company's own name. Now the goal is wider: **the site should also bring in clients from search, and it should be good enough to share proudly with any client.**

That means three changes:

1. **More pages.** Google ranks pages, not sites. Today there are three indexable pages. Every service, client and product needs its own page.
2. **People and proof.** A visitor who has never heard of the company needs to see who runs it, what was built, and that it is a registered company they can reach.
3. **One signature that makes it memorable.** The calm studio look stays. The art comes from showing the systems we build, not from decoration.

## Direction: "the drawing of the system"

The site's signature is the **system drawing**. Most of the work is backend, and the October decision bars client screenshots. So each case study shows its system as a drawing, in one ink plus crimson. For Basecamp, that's the back office and everything it manages: menu, events, promotions, gallery and reviews flowing to the public site, with Uber Eats and Tock at the edges. The drawings animate gently as you scroll, with lines drawing themselves in. Reduced motion shows them finished.

This is what nobody else's agency site has. It proves the hard part of the work without exposing the client's site. And it's honest, because it describes only what we built.

Everything else stays in the current world: white page, Satoshi, near-black text, rhododendron crimson only for actions and status, and real colour only from the work (client logos, AstroEngine screenshots).

## Site map

```
/                                   Home
/work/                              All client work
/work/basecamp-indian-kitchen/      (moved from /clients/, with a redirect)
/work/rk-education/
/work/crystal-himalayans/           after launch and written consent
/products/astroengine/
/products/seal-social/
/services/web-applications/
/services/websites/
/services/product-development/
/services/marketing/
/about/                             founder, story, mission, standards, Prayogsala as R&D wing
/contact/
/privacy/
```

**Home order:**
1. Hero statement and the email address.
2. Three clients, each with a system drawing thumbnail.
3. Our own products: AstroEngine (live), Seal Social (in progress).
4. Services, each linking to its page.
5. How a project runs.
6. **The founder:** photo, two lines, a link to anishwagle.com.
8. Contact.

**Each service page:** what it is, who it's for, the client or product where we did it (linked), how we'd run it, typical scope and timeline, an FAQ of 4–6 real questions, then contact. One real example beats ten claims.

**About:** the founder (photo, Founder and CEO, a link to anishwagle.com), when and why the company started, mission, vision and values from SITE_PLAN §4, and Prayogsala as the R&D wing where AstroEngine and Seal Social were built. Then registration and VAT numbers.

## Search plan

**On the site:**
- A title and description written for a search on every page. Examples: "Web application development · Wagle Universal Solutions, Nepal" and "Restaurant website and back office, Cardiff · case study".
- Structured data: `Organization` + `ProfessionalService` with `@id` `https://wagleus.com/#organization` (shared with anishwagle.com), `founder` → `https://anishwagle.com/#person`, a `Service` on each service page, `CreativeWork` on case studies, `BreadcrumbList` everywhere.
- Links between pages: services link to cases, cases to services, every page to contact.
- Sitemap with every page, an Open Graph image per page, and the 3 MB unused logo folder removed from the published site.
- The site stays static and fast: no framework, no tracking. The one exception, if you decide on it, is the contact form below.

**Off the site (this is where most early clients come from):**
- **Google Business Profile** as a service-area business, address hidden, with Nepal plus the UK and Australia as service areas (see SITE_PLAN §6 on not claiming a storefront).
- **Clutch and GoodFirms** profiles. Agencies abroad are shortlisted from these.
- **Client reviews** on Google and Clutch, asked for at project hand-over, and a "Site by Wagle Universal Solutions" footer link on every client site. That clause goes into the proposal template.
- **LinkedIn:** each new case study posted from the company page and from Anish's.
- **Search Console** on day one, to see which searches show the site.

**What to expect:** the company name and the "Wagle D. Anish → company" connection within weeks. Specific long searches, like "restaurant back office development" or "visa consultancy website Australia", within 3–6 months as case studies get indexed. Broad searches like "software company Nepal" are crowded and come last, if at all. Most early clients will still come from referrals and reviews, and the site's job is to win them over.

## Decisions (agreed 22 December 2026)

1. **Search goal:** rank for services, not only the company name.
2. **Contact:** phone and email only. No form, ever: projects cost thousands of dollars and aren't impulse buys, and nobody would check a form.
3. **Client screenshots:** none. System drawings instead.
4. **Constitution:** nothing from it on the site, including the "what we will not build" list.
5. **Prayogsala:** named as the R&D wing, with a link.
6. **Crystal Himalayans:** expected in production February 2027. Until then, name and scope only.

Positioning, in Anish's words: we build the best, at the best price.

## Phases

| Phase | What | Time |
|---|---|---|
| 0 | Founder link and shared @ids (done), sitemap | today |
| 1 | Design: system-drawing style, page templates, home redesign, checked on phone and desktop | 3–4 days |
| 2 | Services ×4, About, Contact, Work index; Basecamp case moved to /work/ with a drawing | 3–4 days |
| 3 | AstroEngine and Seal Social pages; RK Education case | 2 days |
| 4 | SEO pass, structured data, OG images, redirects, Search Console, then a design review and launch on your yes | 1–2 days |
| Off-site | Google Business Profile, Clutch, GoodFirms, review requests (I draft, you submit) | alongside |

Nothing goes live without your yes. Work happens on a branch with a local preview you can click through.
