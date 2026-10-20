# wagleus.com: portfolio site plan

Written 2026-10-20, revised the same day after the four open decisions were answered.
Status at end of day: the new site is built at the repo root and ready to deploy (see PRODUCT.md and DESIGN.md for what shipped).
Companion to `PRODUCT.md` and `DESIGN.md` in this repo. Both of those predate this plan and
get replaced during the redesign (section 7).

Sources used: this repo, `Wagle Universal Solutions/00_Foundation/` (constitution, mission,
vision and values), and the project folders for AstroEngine, basecamp-next, Crystal
Himalayans, prayogsala and sealchat. Anything marked `[VERIFY]` is a fact I could not confirm
from those files and must not go live until someone checks it.

---

## 1. What the site is for

Most projects arrive by referral. Someone hears about Wagle Universal Solutions from a
previous client, and before they get in touch they look the company up. The site is what
they find. It is a brochure that proves the referral was right, not a lead-generation
machine.

Client work also funds the company's own products (AstroEngine, Seal Social and whatever comes
next). That is the business model, and the site should make both halves visible: the client
work as evidence of delivery, the in-house products as evidence of ambition and depth.

A referred visitor should leave the site believing:

1. This company has delivered real software for businesses like mine, in Nepal and abroad.
2. It builds and runs its own products, so it knows what happens after launch.
3. It holds itself to standards it is willing to write down.
4. Getting in touch is a single email.

**Success looks like:** you can send one link after a referral call and it does the
convincing. Search traffic is a bonus, not the goal (section 6).

## 2. Who it is for

Equal weight to two kinds of client, both arriving mostly by referral:

- **Nepal businesses**, like Crystal Himalayans. Often comparing you with local agencies on
  price and on trust.
- **Overseas small businesses** (UK, Australia, US), like Basecamp Indian Kitchen and RK
  Education. Often wary of hiring a team abroad they have never met.

The same pages serve both. There is no separate Nepal landing page. What each group needs is
slightly different, and the site covers both: overseas clients need to see that the company
is registered, reachable and real; Nepal clients need to see that the work is at an
international standard.

Also reading: Prayogsala viewers who want to know whether the company behind the channel is
real.

## 3. What we say

**Core message:** We build software for businesses in Nepal and abroad, and we build our own
products too.

| Message | Proof on hand |
|---|---|
| We have delivered for clients in three countries. | Basecamp Indian Kitchen (UK), RK Education (Australia), Crystal Himalayans (Nepal). |
| We build and run our own products. | AstroEngine: a rule engine for the Brihat Parashara Hora Shastra, built from all 62 chapters and 4,197 verses into 2,089 machine-checkable rules and 134 remedies. Live at astroengine.ai. |
| We plan before we build, and in writing. | Crystal Himalayans ran from a terms of reference and a formal proposal to a phased build plan with milestones. The "How we work" section shows that shape without client details. |
| We put our standards in writing. | The company constitution: open publication of research, a ban on building products that exploit people, a commitment to a sustainable working pace. See section 4. |

**What the site does not say: that client fees fund the in-house products.** It is true and
there is nothing wrong with it, but on a client-facing page it invites the question "will my
project get your full attention, or is it paying for your real interests?" Show the in-house
products as proof of skill. Leave the funding model for conversations where it helps.

### Where the company is

Registered at Imadol-3, Lalitpur, Nepal (registration no. 333041/80/81, VAT no. 619905129),
shown in the footer and the structured data. Decided 2026-10-20: the site does not mention
remote work, where the founder lives, or travel, and never claims an office.

### Prayogsala, AstroEngine and Seal Social

Prayogsala is the company's R&D arm: AstroEngine and Seal Social were both built under it. But
prayogsala.com has become a build-in-public site centred on the YouTube channel. Its hero
says "I quit my job at 28" and "I am not an expert at any of this", which is right for
viewers and wrong for a client deciding whether to pay for software. It also says "left
Kathmandu", which reads as a contradiction next to a Kathmandu address.

Decision: prayogsala.com stays as it is; it works for its audience. wagleus.com controls the
route clients take:

- AstroEngine and Seal Social appear under Wagle Universal Solutions, with their own links, not
  routed through prayogsala.com.
- Prayogsala is mentioned once, on the About page in the founder section: the founder
  documents his experiments publicly on Prayogsala, and AstroEngine began as one of them.
- Optional: one quiet "work with the company" link on prayogsala.com pointing to
  wagleus.com, since `prayogsala/PRODUCT.md` already lists clients as its third audience.

The site must not imply a bigger team than exists, invent metrics or testimonials, or show
client internals. The Basecamp migration plan, for example, records leaked credentials in the
old codebase. That stays private, permanently.

## 4. Mission, vision and values on the site

Decided: plain client-facing version. The canonical text stays in
`00_Foundation/Mission_Vision_Values.md`.

Drafts for sign-off:

**Mission.** We build software and systems that make people's work simpler, and we build
them to keep working for years, not months.

**Vision.** To become a company people trust across generations: running systems others
depend on, publishing what we learn, and training the engineers who come after us.

**Values.**

1. Build for decades. We choose simple, readable systems over clever ones that are hard to
   maintain.
2. Earn trust by being useful. We do not build products that depend on manipulating the
   people who use them.
3. Plan for things going wrong. Backups, no single points of failure, and your data treated
   as if it were ours.
4. Leaders are caretakers. Authority here comes from competence and is held on behalf of the
   people who come next.
5. Keep learning, keep teaching. We publish our research and write down what we learn so it
   outlasts us.
6. Respect people. We argue hard about ideas and treat every person with honesty and
   dignity.

**What we will and will not build**, a short section on the About page, from constitution
§3.4 and §1.2:

- Research and methods we develop are published openly (§3.4.1). Client software stays
  private to the client (§3.4.2).
- We do not build gambling platforms, predatory lending, debt-trap products, or anything
  whose business depends on addiction or deception (§3.4.3).
- We work at a sustainable pace by policy, which is why our estimates hold (§1.2.2).
- `[VERIFY]` Who owns the code we write for a client. The constitution covers subsidiary IP,
  not client IP. State this only once the standard client contract says it.

Not on the site: the family trust, lineage, equity and governance structure, and the defense
clause.

Housekeeping: `00_Foundation/Long_Term_Goals.md` currently contains the Ownership and Equity
Policy (its header says `WUS-01-OEQ`), not the long-term goals. The real `WUS-00-LTG`
document seems to be missing or overwritten.

## 5. Site structure

Plain HTML, CSS and JS on GitHub Pages (section 7). New pages get clean URLs by living in a
folder as `index.html` (for example `/clients/basecamp-indian-kitchen/`), which GitHub Pages
serves without any setup. The old `pages/about-us.html` and `pages/contact-us.html` stay at
their paths as small files that forward instantly to the new pages, so existing links keep
working.

```
/                               Home
/clients/basecamp-indian-kitchen
/clients/crystal-himalayans
/clients/rk-education
/products/astroengine           Live
/products/seal-social           In progress
/services
/about                          Story, founder, mission, vision, values, what we will not build
/contact
/privacy, /terms
```

Two separate groups, as decided: **Clients we have worked for** and **Our own products**.
They should look different on the page, because they prove different things.

**Homepage order:**

1. Hero: who you are, the core message, and the email address.
2. Clients we have worked for: three, each with country, what we built, a live link, and a
   link to its page.
3. Our own products: AstroEngine and Seal Social, each with its status shown plainly.
4. Services, short.
5. How we work, in four steps.
6. Mission in one sentence, linking to About.
7. Contact: email and phone.

### Client pages: name, link and what we built

Decided 2026-10-20: no client screenshots. The work that matters is mostly backend (Basecamp's
back office runs every part of the site), so a front-end screenshot undersells it, and the
sites belong to the clients. Screenshots are reserved for our own products.

A name and a link alone would be a logo wall, so every client entry carries a written proof
panel instead: what the system does and what it manages. Each client page: client, country,
year, what we built, what the client can do with it, stack, a link to the live site, and a
quote if the client gives one. Clients who do not consent to being named come off the site.

Per client:

- **Basecamp Indian Kitchen.** Website, back office and marketing (promotions, email
  marketing, online presence), ongoing since June 2024. Full facts in `PRODUCT.md`.
  Testimonial requested.
- **Crystal Himalayans.** Trek catalogue and enquiry system on Next.js, Payload CMS and
  PostgreSQL. Not launched, and the build still runs on placeholder trek content, so
  a demo today would show fake treks. Until launch: name, scope and stack only, marked
  in progress, with the client's written consent. Full description and live link after
  launch.
- **RK Education.** A simple static website for an education and visa consultancy.
  `[VERIFY]` Year.

### Product pages

- **AstroEngine.** The strongest page on the site. The extraction work (62 chapters, 4,197
  verses, 2,089 rules, 158 blocked rules closed by re-reading the verses) is specific and
  unusual. Product screenshots plus a short account of how it was built.
- **Prayogsala.** No product page. One mention on About (section 3, "Prayogsala,
  AstroEngine and Seal Social").
- **Seal Social.** One short page: what it is (an ID-verified, ad-free, paid social network with
  no algorithmic feed) and its status. Name decided 21 October 2026: Seal Social, on seal.social.

## 6. Search

Because clients arrive by referral, the site does not need to rank for service keywords. It
needs to look right when someone types "Wagle Universal Solutions" into Google, and when a
link to it is pasted into WhatsApp, LinkedIn or email.

- A unique `<title>` and meta description on every page. The current homepage `<title>` is
  empty, so a referred visitor searching the company name sees a poor result.
- Structured data: `Organization` with the registered address, founding date and social
  profiles, and `Person` for the founder.
- XML sitemap, canonical URLs, and an Open Graph image per page so shared links show a proper
  preview. Most links to this site will be pasted into chats, so this matters more than
  ranking.
- Credit links ("Built by Wagle Universal Solutions") in the footers of client sites, with
  consent, and on astroengine.ai. Add it to the proposal template as a standard clause.
- Google Business Profile, set up as a service-area business with the address hidden and
  Nepal as the service area. It is what appears when a referred client searches the company
  name. Listing Imadol as a storefront with nobody there breaks Google's rules and risks the
  profile being suspended.

### Tools: removed

Decided 2026-10-20: the 12 free developer tools come off the site. They would bring
developer traffic, not clients, and rebuilding them would have taken about four weeks.
Their pages fall through to the existing `404.html`, and Google drops them from its index
over a few weeks. GitHub Pages cannot send a 410 Gone status, and a 404 does the same job
here. Remove them from `sitemap.xml` at the same time.

## 7. Build approach

### Redesign

Decided: full redesign. The August "foundry specimen" look in `DESIGN.md` goes. The logo mark
stays unless you say otherwise. Next step is a design exercise: two or three distinct
visual directions, mocked on the homepage and one client page, to choose from before
building. `PRODUCT.md` gets rewritten first so the design work starts from this plan rather
than the old positioning.

### Stack and hosting

Decided: stay on plain HTML, CSS and JS, hosted on GitHub Pages. Without the tools the site
is about 11 pages. Copying the header and footer into each one is a small, manageable chore,
and there is nothing for a framework to earn its keep on. GitHub Pages is free, serves HTTPS
on the custom domain, and its rules allow a company brochure site (they forbid shops and paid
software services, which this is not).

What it cannot do, and why that is fine here:

- No server-side redirects. Old URLs forward with a tiny HTML file instead (section 5).
- No 410 status for removed pages. A 404 works.
- No custom response headers. Nothing on a static brochure site needs them.

The Bootstrap vendor stack goes in the redesign. Hand-written CSS for 11 pages will be
smaller and easier to change.

### Contact

Done on the current site, 2026-10-20: the Web3Forms contact form is removed and replaced with
"email support@wagleus.com", and the phone number is now +977 974-083-1677 everywhere it
appeared. The redesign carries both over.

- `[VERIFY]` Is +977 974-083-1677 on WhatsApp? Overseas clients will try WhatsApp before
  they try an international call. If it is, add a `wa.me` link.
- The Web3Forms access key is still in the repo's git history. It is a public key, so low
  risk, but delete the form from your Web3Forms dashboard so nobody can use it.

### Analytics

Cloudflare Web Analytics (free, and works on any host including GitHub Pages) or Plausible.
No cookies, so no consent banner. Plus Google Search Console.

## 8. Content needed from you

Before launch:

- Written permission from each client to be named and linked.
- AstroEngine screenshots are captured. Seal Social screenshots once there is something to show.
- One or two sentences from each client that we can quote, with a name.
- Confirmed facts for every `[VERIFY]` above.
- Founder bio and a current photo.
- Company registration number for the footer. The address is settled: Imadol-3, Lalitpur.
- Sign-off on the mission, vision and values text in section 4.

## 9. Schedule

From go-ahead, one person part-time alongside client work.

| Week | Work | Depends on |
|---|---|---|
| 0 | Contact changes (done). Fix the empty homepage title. Set up Search Console. Send consent and quote requests to the three clients. | Nothing |
| 1 | Rewrite `PRODUCT.md`. Design exercise: two or three directions, pick one. | Section 10 answers |
| 2 | Design system in CSS, shared header and footer, forwarding files for old URLs, remove tools and Bootstrap. | Chosen direction |
| 3 | Home, About, Services. | Approved text |
| 4 | Client and product page templates. AstroEngine and Seal Social pages. | |
| 5 | Client pages. | Client consent |
| 6 | Accessibility and performance pass, check old URLs forward, launch. | |
| After | Crystal Himalayans page updated once it launches. | |

## 10. Still open

Nothing. Seal Social is confirmed as actively being built (2026-10-20) and is labelled "In
progress". `sealchat/PRODUCT.md` still describes the work as stopped, so update it to
match.

## 11. Risks

- **Looking bigger than you are.** The site says "we" for the company and names the founder
  plainly. No "our team of experts" unless there is a team.
- **Missing client consent.** Without permission to be named, a client comes off the site.
  Ask in week 0, because it is the slowest item on the list.
- **Content is the bottleneck, not code.** Consent, quotes and confirmed facts all come
  from you. The schedule slips week for week with them.
