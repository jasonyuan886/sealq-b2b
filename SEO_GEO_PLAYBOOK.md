# SealQ B2B — SEO / GEO / Blog acquisition playbook

Updated: 2026-12-26 (Asia/Shanghai)

Scope: https://go.freshlocksealer.com only (SealQ B2B). This file is the
working map for organic search, AI answer-engine visibility (GEO) and the blog
as a lead-acquisition channel. Operational edit/deploy steps live in
[MAINTENANCE.md](MAINTENANCE.md).

## 1. Funnel and page roles

| Stage | Page | Primary job / intent |
|---|---|---|
| Entry / brand | `/` | Handheld vacuum sealer wholesale; PVS02 + valve-bag system |
| Money page | `/wholesale` | MOQ, program comparison, quote request |
| Money page | `/products/pvs02-handheld-vacuum-sealer` | PVS02 specs, wet-food design, product FAQ |
| Money page | `/products/valve-vacuum-sealer-bags` | Bag sizes, film, MOQ, product FAQ |
| Money page | `/oem-odm` | Private label scope and sampling path |
| RU entry | `/ru` | Russian-language wholesale home |
| Blog hub | `/blog` | Guide index, article cards, RSS, product CTA |

### Blog cluster (9 guides, each with internal links + CTA)

| Guide slug | Primary buyer intent / query theme |
|---|---|
| `handheld-vacuum-sealer-vs-heat-bar-sealer` | handheld vacuum sealer vs heat-bar sealer; which format to stock |
| `vacuum-sealing-wet-food-handheld-pump` | vacuum sealing wet food / marinades; wet-food demo differentiator |
| `valve-vacuum-sealer-bags-wholesale-guide` | valve vacuum sealer bags wholesale; film, measured sizes, MOQ |
| `vacuum-sealer-uses-beyond-food` | non-food niches: camping, travel, coffee, pet, cosmetics |
| `handheld-vacuum-sealer-wholesale-buying-guide` | handheld vacuum sealer wholesale buying guide |
| `embossed-vacuum-sealer-bags-complete-guide` | vacuum sealer bag types, film construction, sourcing basics |
| `oem-vacuum-sealer-private-label-guide` | private-label / OEM vacuum sealer launch path |
| `vacuum-sealer-certifications-explained` | CE / RoHS / FCC / food-contact documents |
| `russia-cis-vacuum-sealer-wholesale` | Russia & CIS distribution: EAC, localization, customs |

## 2. On-page / technical signals

- One H1 per indexable page; self-canonical HTTPS URLs; title ≤ 60 chars and
  meta description ≤ 155 chars (checked by `tools/verify_site.py`).
- Structured data: `Product` + `BreadcrumbList` on both product pages;
  `FAQPage` on home, wholesale, OEM, both product pages and all 9 blog posts;
  `BlogPosting` + `BreadcrumbList` + `FAQPage` on each guide; `CollectionPage`
  + `ItemList` on `/blog`; `WebSite` + `Organization` + `ContactPoint` on home.
- Visible FAQ answers must stay word-for-word consistent with FAQPage JSON-LD.
- `sitemap.xml`: 16 canonical indexable URLs, refreshed `lastmod`; `robots.txt`
  links the sitemap and allows the main search + AI crawlers.
- Internal links: every guide has a `.related-reading` block and `.article-cta`;
  product and wholesale pages link to the two most relevant guides; home and
  `/blog` show the newest posts.
- Crawl/build guard: `tools/verify_site.py` checks metadata, links, assets,
  JSON-LD parsing, sitemap coverage and Cloudflare leftovers.
- Performance baseline (Lighthouse mobile lab, local, single run): home
  performance 80 after Round 3; CLS 0; SEO/accessibility/best-practices 100.
  Self-hosted fonts removed the third-party Google Fonts dependency.

## 3. GEO (Generative Engine Optimization) assets

- `https://go.freshlocksealer.com/llms.txt` — concise, current fact sheet
  (company, PVS02 specs, bag specs, MOQ/lead times, contacts, page index).
- `https://go.freshlocksealer.com/llms-full.txt` — extracted main text of 14
  public pages (home, wholesale, 2 products, OEM, 9 guides) for LLM retrieval.
- `https://go.freshlocksealer.com/blog/feed.xml` — RSS 2.0 feed of all 9 posts;
  autodiscovery link is in every page head; RSS link is visible on `/blog`.
- `robots.txt` explicitly welcomes: GPTBot, OAI-SearchBot, ChatGPT-User,
  PerplexityBot, Perplexity-User, ClaudeBot, Claude-User, Claude-SearchBot,
  anthropic-ai, Google-Extended, Applebot-Extended, meta-externalagent, CCBot,
  Bingbot, Googlebot. `/api/` is disallowed.
- Each new guide opens with a scannable **Quick answer** block (`.key-takeaways`)
  followed by a definition, comparison table, evidence and owner-level detail —
  the structure answer engines quote most reliably.
- Key facts are repeated consistently across product pages, FAQ, llms files and
  posts (PVS02: −60 kPa, 1200 mAh, 80–100 cycles/charge, 210 g, <60 dB,
  USB-C ~2 h, auto-off 120 s; bags: PA/PE 90 microns, measured S/M/L,
  6,000 pcs/size; custom sizes/printing/packaging are subject to a project-specific MOQ and detailed discussion; starter sets from 500).
- IndexNow: after publish, submit the 16 sitemap URLs with the key file
  `/e482acbb55a0d7d3.txt` (HTTP 200 on 2026-12-26).

## 4. Conversion paths

- Blog → product page / wholesale → contact form at `/#contact` or `/wholesale#quote`.
- Every guide has a mid/end `.article-cta` plus related reading. Newest guides
  add explicit quote CTAs (`Request quote` or `Wholesale programs`).
- No public prices: all CTAs lead to a written quotation; do not invent price.
- Contact endpoint: `POST /api/contact` (OPTIONS probe returned 200 on 2026-12-26;
  no real inquiry was sent during testing).

## 5. Measurement status and next steps

Verified on 2026-12-26 after Round 4 build (before push, local QA):
- 19 HTML pages checked, 0 validator errors/warnings; sitemap 16 URLs;
  axe-core 4.10.2: 0 violations on the 16 sitemap pages; RSS valid (9 items);
  both new articles render at 1440 px and 390 px with no horizontal overflow
  and 0 JS errors in headless Chrome.
- Google Search Console ownership/sitemap submission has been blocked on the
  Site Verification API historically; this is not changed by the website repo.
  Need owner/Coze action, then review: Pages indexed, queries, impressions, CTR.
- Off-site acquisition not touched in this round (no directory signups, no
  outreach/email). Real customer replies still require owner approval.

### Content backlog (next candidates)

1. **Private-label vacuum sealer cost drivers & MOQ** — what changes a quote
   (logo, colour, box, manual, kit, tooling), without publishing prices.
2. **Mason-jar vacuum sealing with 86/70 mm lids** — compatible jars, use cases,
   kit packaging for B2B.
3. **Vacuum sealer for small restaurants / delis** — handheld vs chamber,
   where a cordless valve system fits and where it does not.
4. **Sous-vide vacuum storage buyer guide** — bag suitability and selling story.
5. Customer-facing case study / sample inspection PDF — needs approved real
   data from the owner before writing.

### Weekly review (owner/Coze data)

- Search Console: impressions/clicks for query clusters above; index status of
  the 16 URLs; any new queries to turn into articles.
- AI answer sampling: ask the main assistants “best handheld vacuum sealer
  wholesale supplier / valve bag manufacturer” and check whether SealQ is cited;
  fix only factual gaps, never fabricate claims.
- Leads: source, landing page, product/quantity/country from the contact form.
- Keep facts in one place: update `llms.txt`, `llms-full.txt`, product schema,
  FAQ and sitemap `lastmod` together with any spec change.


## 6. Corrected commercial facts (owner confirmation, 2026-12-26)

- **Valve bag MOQ = 6,000 pieces per size** for standard stock bags.
- **Custom sizes, printing and packaging: do not publish a fixed MOQ.** The minimum depends on the project and must be discussed with the buyer in detail; say “subject to a project-specific MOQ, confirmed with our team”.
- Keep these corrections mirrored across visible copy, FAQPage schema, Product schema Standard MOQ, llms.txt, llms-full.txt and posts.json.
- Historical generic industry ranges in the July articles (e.g. 1,000–3,000 unit sealer orders or 5,000+ printed boxes) are market commentary, not SealQ's valve-bag MOQ. Do not quote them as SealQ terms.
