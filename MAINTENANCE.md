# SealQ B2B website — maintenance notes

Last updated: 2026-12-26 (Asia/Shanghai)

## Production path

- Repository: `jasonyuan886/sealq-b2b` (branch `main`) — every push triggers a Vercel production deployment for project `sealq-b2b`.
- Live domain: https://go.freshlocksealer.com (Vercel project also aliases `sealq-b2b.vercel.app`).
- `vercel.json`: `buildCommand` = `bash build.sh`, `outputDirectory` = `public`, `cleanUrls` = true, `trailingSlash` = false.
- **Source of truth: `site/`.** Edit files there. `public/` is generated and ignored by git.
- `build.sh` only copies `site/` to `public/` and runs file guard rails. It does not download anything.

### Why the build changed on 2026-12-26

Until 2026-12-22 `build.sh` downloaded a signed ZIP from a third-party file store
(`kimi.com/apiv2-files/...`) and applied `overrides/patch.py` on every build. That
signed URL now returns HTTP 400, so every future Vercel build would have failed.
The full production output was vendored into `site/` and the build was made
self-contained. Do not reintroduce a network dependency into the build.

The old top-level `index.html`, `index_*.html`, `wholesale*.html`, `overrides/`
and the `blog/*.html` snapshot files are historical inputs from before the
vendor step; they are **not served** and should not be edited for content.

## QA before pushing

```bash
python3 tools/verify_site.py site
```

The stdlib-only checker validates: required files, title/description/canonical,
single H1, JSON-LD parsing, internal links and assets, sitemap coverage/valid
XML, robots sitemap line, IndexNow key file, and absence of Cloudflare email
obfuscation left-overs. Expect `0 error(s), 0 warning(s)`.

Cloudflare sits in front of the domain and rewrites email links at the edge;
the HTML in `site/` must stay clean (plain `mailto:` links) so the Vercel
deployment is portable.

## Editing rules

- Every page is standalone static HTML. Header/footer are duplicated: apply
  shared changes across all pages with a script.
- CSS/JS live in `site/assets/`. After editing `site.css` (or JS), bump the
  query string `?v=YYYYMMDDx` in every HTML page. Currently `?v=20261226a`.
- When replacing an image binary, also change its `?v=` query in HTML `<img>` tags.
- Keep `<img>` `width`/`height` equal to the real file dimensions (DPR-independent),
  `loading="lazy"` for below-the-fold images, and `fetchpriority="high"` on the LCP image.
- SEO copy: one H1 per page, title ≤ ~60 chars, meta description ≤ ~155 chars.

## Publishing a blog post

1. Create `site/blog/<slug>/index.html` with:
   - self-canonical URL, `og:type=article`, `og:image`, `article:published_time` / `modified_time`;
   - `BlogPosting` + `BreadcrumbList` JSON-LD in `<head>`, plus a visible FAQ and matching `FAQPage` JSON-LD;
   - internal links to `/products/...`, `/wholesale`, `/oem-odm` or relevant posts; a `.related-reading` block and a `.article-cta` block.
2. Add the newest card first in `site/blog/index.html` (`.article-list`). Update the three cards in the homepage `#insights` list.
3. Add the URL to `site/sitemap.xml` (canonical HTTPS URL, no trailing slash, no query string) and refresh `lastmod` for edited pages.
4. Add the post to `site/blog/posts.json` (newest first) and to the Blog articles list in `site/llms.txt`.
5. Update visible `Updated ...` date, `<meta property="article:modified_time">` and JSON-LD `dateModified` on pages with substantive edits.
6. Run the QA command; deploy; verify live URLs and submit them to IndexNow.

## 2026-12-26 change log (this round)

- Build reliability: vendored full production site into `site/` (46 files, all pages + CSS/JS + images + video), replaced the expired external ZIP download, added guard rails and `tools/verify_site.py`.
- Technical SEO: regenerated a valid 14-URL sitemap (all indexable pages incl. the Dec 20 and new Dec 26 posts, fresh `lastmod`, proper hreflang on `/` and `/ru`); enlarged meta coverage (og:site_name, image dimensions/alt, twitter title/description/image, og:locale).
- Fixed the Dec 20 post which had copied buying-guide metadata: wrong og:title/og:description, wrong article:published_time/updated date, wrong BlogPosting description, wrong breadcrumb name, stray `>` after canonical, empty WhatsApp number; added its missing CTA + related links and an `ItemList` to the blog CollectionPage schema.
- Fixed a layout/contrast bug: `.prose a` made the outline CTA button blue-on-blue (invisible) on article pages; added higher-specificity rules and bumped CSS to `?v=20261226a`.
- Moved the appended sections (homepage use-cases/freshness, product gallery/size chart, wholesale comparison, blog FAQ blocks) inside `<main>`; moved the five July posts' FAQ sections into the article `.prose` wrapper and restyled them with the existing `.faq-list` component.
- Content consistency: aligned bag dimensions on home, RU home, wholesale, valve-bag product page, Product JSON-LD and measured size-chart images to S 21.0×21.5 (usable 19.8×17.8), M 27.5×25.5 (24.7×23.8), L 33.4×29.5 (30.5×28) cm. The old 22×21 / 26×28 / 30×34 spec table contradicted the visuals.
- Rewrote `llms.txt` from the live claims (suction-only valve system, correct specs/MOQ/lead time, measured sizes, 7 posts) and restored missing Dec 20/new posts to `blog/posts.json`.
- Image performance: added intrinsic width/height + async decoding on all local images, recompressed 8 large WebPs (total ≈323 KB saved; all max 1200 px), and cache-busted image URLs with `?v=20261226a`.
- New article: `site/blog/valve-vacuum-sealer-bags-wholesale-guide/index.html` (≈1,590 words, 6 FAQs, product tables, 3 related posts, CTA) and new cards on blog index + homepage.
- Security headers: added `Strict-Transport-Security`, `X-Frame-Options: SAMEORIGIN`, and `/videos/*` caching to `vercel.json`.

## 2026-12-26 Round 2 — accessibility audit (axe-core 4.10.2, all 14 sitemap pages)

- Baseline axe run: 23 violations across 14 pages — 92 contrast nodes plus empty table header (wholesale), heading-order (blog) and 7 complementary-landmark issues (related-reading asides inside main).
- Contrast: darkened --muted from #667d94 to #4f6578 (≥4.9:1 on the light-blue hero and ≥5.9:1 on paper); replaced low-contrast inline #999/#777 text colors in home, wholesale and PVS02 pages with #5b6472.
- Added a visible Feature header + scope=col to the wholesale comparison table header cells.
- Added a visually-hidden <h2>All sourcing guides</h2> before the blog card list (fixes h1→h3 heading-order jump; card styling unchanged).
- Converted <aside class=related-reading> to <div class=related-reading> in all 7 posts to avoid a complementary landmark nested inside <main>.
- Re-ran axe on all 14 sitemap pages: **0 violations**. CSS query bumped to ?v=20261226b.

## 2026-12-26 Round 3 — performance (Lighthouse mobile lab, local)

Baseline after Round 2: homepage performance 65; FCP 2.2 s, LCP 3.8 s (LCP element H1 blocked by .reveal opacity animation), TBT 710 ms; new article performance 97 / accessibility 100 / SEO 100 / best-practices 100.

- Removed .reveal from the above-the-fold hero blocks only (homepage hero-copy-inner, the two page-hero wrappers on blog index, OEM, PVS02, valve bags and wholesale pages). Below-the-fold reveal animations remain. H1 is now visible at first paint and no longer waits for JS IntersectionObserver + transition.
- Fixed the hero preload query: index/RU preloaded pvs02-cutout.webp?v=20261220d while the <img> used ?v=20261226a, downloading the same 39 KB image twice. Preload now matches the img URL. Also corrected stale query strings in the PVS02 JSON-LD image list.
- Self-hosted the Google Fonts (Figtree, Fraunces, IBM Plex Mono; 17 WOFF2, 286,624 bytes, SIL OFL) under site/fonts/; the rewritten @font-face CSS is appended to site/assets/site.css. Removed the render-blocking onts.googleapis.com stylesheet and preconnects from all 17 HTML pages. No external font dependency remains. CSS query bumped to ?v=20261226c.
- Result of the final self-hosted variant (single Lighthouse mobile run on the local static copy): performance **80** (from 65), FCP 2.0 s, LCP 2.0 s (from 3.8 s), CLS 0, accessibility 100, best-practices 100, SEO 100. Repeat lab runs vary by several points in TBT; treat single scores as directional.
- Tested a preload for the 2 main font files: FCP/LCP 1.2 s but TBT rose in that run (score 75). Kept the no-preload version (80) for now; re-test before adding.


## 2026-12-26 Round 4 — SEO / GEO / blog acquisition

- New guides (both 2026-12-26, 6 FAQs, BlogPosting/Breadcrumb/FAQPage schema, Quick-answer box, 3 related links, CTA):
  - /blog/handheld-vacuum-sealer-vs-heat-bar-sealer — format comparison for distributors (~1,500 words incl. FAQ).
  - /blog/vacuum-sealing-wet-food-handheld-pump — wet-food demo around the sponge tip + drain tube (~1,330 words incl. FAQ).
- Updated blog surfaces: blog index cards + CollectionPage ItemList (9 posts), homepage latest-3 cards, related-reading links from valve guide / buying guide / beyond-food / embossed guide, log/posts.json (9 entries), sitemap.xml (16 URLs), llms.txt (+2 posts, llms-full/RSS links).
- GEO assets: added /llms-full.txt (84.5k chars, main text extracted from 14 public pages), /blog/feed.xml RSS 2.0 (9 items) + autodiscovery link on all 19 HTML pages + visible RSS link on blog index; robots.txt now lists current AI search/citation crawlers (OAI-SearchBot, Perplexity-User, Claude-User, Claude-SearchBot, Applebot-Extended, meta-externalagent, etc.) while /api/ stays disallowed.
- Product pages: added 6-question visible Buyer FAQ + matching FAQPage JSON-LD on PVS02 and valve bags (facts reused from existing published spec); added internal links to new guides through existing sections.
- Assets: copied legacy detail photos detail_sponge.webp, detail_drain.webp, detail_cup.webp into site/images/; added .key-takeaways style; removed empty <noscript> tags; CSS query bumped to ?v=20261226d.
- SEO/GEO strategy and content backlog recorded in SEO_GEO_PLAYBOOK.md.
- QA: verify_site.py 19 HTML pages 0 error/0 warning; sitemap 16 URLs; axe 0 violations on all 16 sitemap pages; RSS parsed 9 items; FAQ visible/schema matches on both new posts and both product pages; headless Chrome desktop 1440 + mobile 390 renders with no horizontal overflow and 0 JS errors.


## 2026-12-26 Round 5 — owner MOQ correction

- Owner correction: **valve bag MOQ = 6,000 pieces per size** for standard stock bags. Custom sizes, printing and packaging have their own MOQ and must be discussed in detail (no published fixed number).
- Replaced all SealQ 3,000 pcs/size claims in HTML, FAQPage schema, Product schema, llms.txt and regenerated llms-full.txt (visible FAQ text and schema still match 100%).
- Product page copy now says “Custom sizes, printing and packaging have their own MOQ and are discussed in detail with our team.”; valve guide body/FAQ and home/wholesale/OEM/RU/compare pages all aligned.
- Removed the old “custom printing from 1,000 pieces” claim and the old embossed-guide generic MOQ tier list; that section now explains MOQ is project-specific and must be quoted separately.
- Kept 500 starter sets / 1,000 bare sealers unchanged (owner only corrected valve bag MOQ and custom/printing quantities). Old generic 1,000–3,000 unit statements remain as market commentary, not SealQ terms.
