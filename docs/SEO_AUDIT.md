# SEO audit: wagleus.com

Audit date: 22 December 2026, run on the `fuller-pages` branch (17 pages plus privacy).
I had no SEO tool connected (Ahrefs, Semrush, Search Console), so search demand and difficulty below are estimates from live search results, not measured volumes. The live site was also checked: it returns 200 in about 0.4s, and its sitemap still lists the 15 URLs from before this branch.

## Summary

The technical side is in good shape. Every page has exactly one H1, a canonical URL, Open Graph tags, breadcrumbs, a description and structured data that parses. Every image has alt text, and the sitemap and robots.txt are correct.

Page length is no longer the main problem. Before this branch most pages had 100 to 250 words. Now every page except contact and privacy has 260 to 820, and the case studies hold real detail: modules, stack, screenshots and how the work runs.

The main problems are these:

1. **Few signals from other sites.** Searches like "web development company in Nepal" or "SEO audit services Nepal" are answered almost entirely by directories: Clutch, GoodFirms, TechBehemoths and Sortlist. A new domain will not outrank them on those phrases. Being listed inside them is the quickest way to show up.
2. **Indexing.** A `site:wagleus.com` search in a non-Google engine returned nothing. Search Console is the only way to know what Google has indexed. After this branch is merged, submit the sitemap and request indexing for the new pages.
3. **No pages answer the questions buyers search for.** Every page describes us. None answers a question a restaurant owner, consultancy or trekking company would type into Google. The case studies give us material for those pages (see the content gaps below).

Overall: a strong foundation that needs authority and content, not more fixes.

## Keyword opportunities

All volume and difficulty figures are estimates.

| Keyword | Difficulty | Opportunity | Current ranking | Intent | Content type |
|---|---|---|---|---|---|
| Wagle Universal Solutions | Easy | High | Unknown (check Search Console) | Navigational | Home, About (done) |
| web application development Nepal | Moderate | High | Unknown | Commercial | /services/web-applications/ (done) |
| restaurant website with admin panel UK | Moderate | High | Unknown | Commercial | Basecamp case study plus a guide |
| trekking company website Nepal | Easy–moderate | High | Unknown | Commercial | Crystal case study (done) plus a guide |
| website for education consultancy | Easy | Medium | Unknown | Commercial | RK case study (done) |
| SEO audit for existing website Nepal | Moderate | Medium | Unknown | Commercial | /services/seo/ (done) |
| software company Nepal for UK clients | Moderate | Medium | Unknown | Commercial | Home, About |
| how much does a restaurant website cost UK | Moderate | Medium | None | Informational | Guide (no prices from us; explain what drives cost) |
| what should a restaurant website have | Easy | Medium | None | Informational | Guide from the Basecamp build |
| how to get a trekking website found on Google | Easy | Medium | None | Informational | Guide from the Crystal build |
| static website vs WordPress small business | Moderate | Medium | None | Informational | Guide from the RK build |
| own the source code website developer | Easy | Medium | None | Commercial | Guide on why code ownership matters |
| MVP development company Nepal | Moderate | Medium | Unknown | Commercial | /services/product-development/ |
| why is my website not on Google | Hard | Medium | None | Informational | Guide linked to /services/seo/ |
| Search Console indexing problems fix | Hard | Low | None | Informational | Guide |
| web development company in Nepal | Hard (directories own the page) | Low on our own site, high through directory listings | Unknown | Commercial | Clutch and GoodFirms profiles |
| software development outsourcing Nepal | Hard | Low | Unknown | Commercial | Directory listings |
| personal website with 3D | Easy | Low | Unknown | Informational | anishwagle.com case study (done) |
| Vedic astrology software | Moderate | Low (for wagleus) | Unknown | Navigational | /products/astroengine/ points to astroengine.ai |

## On-page issues

| Page | Issue | Severity | Fix |
|---|---|---|---|
| /work/, /products/, /work/rk-education/ | Under 250 words, only a list | High | **Fixed:** "At a glance" and "What the work has in common" on /work/; "Why we build our own products" and "Built in Prayogsala" on /products/; "What it shows about us" on RK |
| Product and case study pages | Titles of 73 to 83 characters, cut off in results | Medium | **Fixed:** all of them are now 46 to 60 characters |
| /products/, /services/seo/, /work/crystal-himalayans/ | Descriptions over 160 characters | Low | **Fixed** |
| /work/crystal-himalayans/ | No link to the client's domain | Low | **Fixed:** crystalhimalayatreks.com is in the details, the text and the structured data |
| Service pages | Titles of 63 to 69 characters, because of the company name | Low | Left as they are: the keyword comes first, and only the name gets cut off |
| All pages | All share one og:image | Low | Later: one share image per case study, made from its screenshots |
| /contact/, /privacy/ | Short | None | They are meant to be short. Neither needs to rank. |

## Content gaps

Each of these guides would come from work we have actually done. None needs invented facts.

| Topic | Why it matters | Format | Priority | Effort |
|---|---|---|---|---|
| What a restaurant website should let staff change themselves | People search for this. It draws on Basecamp's back office | Guide that links to the case study | High | Half a day |
| How a trekking company gets found online | Nepal operators search this. It draws on the Crystal build | Guide | High | Half a day |
| Static site or CMS: which one your business needs | Common question. RK and Basecamp give both sides | Comparison guide | Medium | Half a day |
| Why you should own your website's source code | A key point in our pitch, and few competitors write about it | Article | Medium | 2 hours |
| What an SEO audit checks, with a real example | Supports /services/seo/. Use this audit as the example | Guide | Medium | Half a day |
| How we keep software running after launch | The maintenance list we already have, written for buyers | Article | Low | 2 hours |

These guides would need a small /guides/ section in the generator. They are not built yet.

## Technical checklist

| Check | Status | Details |
|---|---|---|
| HTTPS, www canonical | Pass | Every page has a canonical URL on www.wagleus.com |
| robots.txt | Pass | Allows everything and points to the sitemap |
| XML sitemap | Pass (local) / Warning (live) | 18 URLs locally. The live sitemap has 15 until this branch is merged |
| One H1 per page | Pass | 18 of 18 pages |
| Image alt text | Pass | No image is missing alt text |
| Structured data | Pass | Organization, WebSite, BreadcrumbList, Service plus FAQPage, CreativeWork, WebApplication and Person. It parses at build time |
| Internal links | Pass | Every page is in the navigation or the footer. In the main content, most pages get 3 or more links from other pages; /about/ gets 2 and /contact/ none, which is fine for both |
| Old URLs | Pass | /clients/… and /pages/… redirect to the new pages |
| Mobile | Pass | Checked at 390px. Viewport is set |
| Page weight | Pass | One CSS file and one deferred JS file. Screenshots are webp, 1.8 MB in total and lazy-loaded; only one file is over 200 KB |
| Search Console coverage | Unknown | Needs Anish's Search Console account |

## Competitors

The directories, not individual firms, own the generic "web development company in Nepal" search. Individual firms appear only through their directory listings. This table compares our site with Clutch's listing and with a typical Kathmandu agency site seen in the results.

| Dimension | wagleus.com | Clutch Nepal listing | Typical Kathmandu agency |
|---|---|---|---|
| Keywords ranked | Unknown, probably few | Many generic ones | Some generic plus local |
| Content depth | Deep case studies on real projects | Reviews and profiles | Service pages, a few blog posts |
| How often new content appears | None yet | Constant | Occasional |
| Links from other sites | Own products and the founder's site | Very strong | Moderate |
| Technical | Clean, fast, structured data | Strong | Often a slower CMS |
| Search result features | None yet | Lists, reviews | Sometimes FAQ results |
| Winner | Depth and honesty | Authority | Volume |

## Action plan

### Quick wins (this week)

1. **Merge this branch, then submit the sitemap in Search Console and request indexing for the new pages** (/services/seo/, /work/crystal-himalayans/, /work/anishwagle-com/). Impact high, effort 30 minutes. Needs Anish's Search Console account.
2. **Create free profiles on Clutch and GoodFirms** that link to wagleus.com and the case studies. Impact high, effort 1 to 2 hours. Anish has to create the accounts himself. Reviews come later, from real clients only.
3. **Ask Basecamp and RK Education for a "Website by Wagle Universal Solutions" footer link.** Impact medium, effort one email each. Only Anish can ask them.
4. **Link from Crystal Himalayans' footer to wagleus.com at launch in February.** Impact medium.

### Strategic (this quarter)

1. **Publish one guide a month** from the content-gap table, starting with the restaurant guide and the trekking guide. Each links to its case study and service page. Impact high, effort half a day each.
2. **Add one share image per case study.** Impact low to medium.
3. **Add Search Console data to this audit every quarter.** Real queries will show which pages to grow next.
