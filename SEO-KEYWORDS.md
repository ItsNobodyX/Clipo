# CLIPO · search strategy

The site is written to rank for a small number of **specific, high-intent queries** rather than one
broad head term it cannot win yet. Google rewards pages that answer the query that was typed; each
cluster below maps to a page that already contains that language in its title, headings, body copy
and structured data.

Domain: `https://getclipo.vercel.app`

---

## 1. Primary target · the money query

| Query | Intent | Where it is answered |
|---|---|---|
| `remove background from image free` | Ready to use a tool | `index.html` · title, H1, hero copy, editor |
| `free background remover no sign up` | Rejected the signup wall | `index.html` · hero eyebrow, pricing section |
| `background remover without uploading` | Privacy-driven, mid-funnel | `index.html` · Why CLIPO table, FAQ |
| `ai background remover in browser` | Wants no install | `index.html` · H1, How it works |
| `transparent png maker online` | Output-driven | `index.html` · editor, export buttons |

**Why these:** they are bottom-of-funnel, low-competition variants of a term dominated by remove.bg
and Canva. "No sign up", "without uploading" and "in browser" are exactly where a privacy-first
tool wins, and the page states each of them in the first screen.

## 2. Privacy and compliance cluster

| Query | Page |
|---|---|
| `background remover that doesn't upload images` | `index.html` (#why) |
| `offline background remover` / `background remover offline after first load` | `index.html` (#faq) |
| `is remove.bg safe for private photos` (informational, comparison intent) | `index.html` (#why) |
| `GDPR compliant background remover` / `DPDP compliant image tool` | `privacy.html` |
| `background remover for confidential documents` | `index.html` (#why audience cards) |

`privacy.html` carries the DPDP and GDPR language, so it can rank for compliance-flavoured
searches and then hand the visitor to the tool.

## 3. Developer and open-source cluster

| Query | Page |
|---|---|
| `open source background remover` | `index.html`, `about.html`, `README.md` |
| `self hosted background removal` | `about.html` (#licence), README deployment section |
| `background removal javascript library` / `imgly background removal alternative` | `README.md` |
| `apache 2.0 background remover` | `about.html`, `terms.html` |
| `clipo github` / `clipo background remover` (brand) | all pages, `Organization` schema |

GitHub is the strongest referring surface here: repository description, topics and README rank on
their own and pass visitors through to the live site.

## 4. Use-case long tail (add pages as content grows)

| Query | Suggested page |
|---|---|
| `remove background from product photo for amazon` | `/use-cases/ecommerce.html` |
| `passport photo background remover` | `/use-cases/documents.html` |
| `remove background from signature image` | `/use-cases/documents.html` |
| `make transparent logo png` | `/use-cases/logos.html` |
| `remove background from car photo for listing` | `/use-cases/ecommerce.html` |

Each use-case page should be 600–900 words, show a real before/after, and link back to the editor.
This is the highest-value expansion: one page per audience beats one page for everyone.

## 5. Comparison cluster (bottom-funnel, needs care)

Queries like `clipo vs remove.bg`, `remove.bg alternative free`, `photoroom alternative no upload`
are worth targeting **once there is something to compare against** · a table of published,
verifiable facts (price, upload policy, licence, limits), not opinion. Keep competitor claims to
what their own pricing and privacy pages state, and date the page.

---

## Page-level metadata already in place

| Page | Title | Meta description focus |
|---|---|---|
| `/` | CLIPO · Free AI Background Remover That Runs in Your Browser | free, no upload, no sign-up, transparent PNG |
| `/about.html` | About CLIPO · an open-source background remover built for privacy | open source, author, stack, licence |
| `/privacy.html` | Privacy Policy · CLIPO never uploads your images | DPDP, GDPR, on-device processing |
| `/terms.html` | Terms of Use · CLIPO, free and open source under Apache 2.0 | licence, no warranty, cost |

## Technical checklist (done)

- Unique title and description per page; canonical URL on each
- Open Graph and Twitter `summary_large_image` with a 1200×630 image
- JSON-LD: `WebApplication` (with `Offer` price 0), `Organization`, `FAQPage`, `AboutPage`
- `sitemap.xml` and `robots.txt` with the sitemap reference
- Semantic headings (one `h1` per page), descriptive `alt` text, `figcaption` on the feature image
- Self-hosted fonts with `preload` · no third-party font request
- Mobile-first responsive layout; no layout shift from unsized images
- Fast paint: one CSS file, two deferred scripts, no framework

## Off-page actions that actually move rankings

1. **Google Search Console** · verify the domain, submit `sitemap.xml`, fix any coverage errors.
2. **Bing Webmaster Tools** · same sitemap; Bing feeds ChatGPT-style answers.
3. **GitHub** · repository description in plain words, topics: `background-remover`,
   `image-processing`, `wasm`, `onnx`, `privacy`, `open-source`. Link the live demo at the top.
4. **Product Hunt** · the launch page is already linked from the footer; keep it alive with updates.
5. **Directories and lists** · AlternativeTo, awesome-privacy style lists, Hacker News "Show HN",
   r/webdev and r/privacy (read each community's self-promotion rules first).
6. **Backlinks from real writing** · a short technical post ("running a segmentation model in the
   browser with WASM") on Dev.to or Hashnode with a link back does more than any meta tag.

## Honest expectations

Ranking for `remove background` (millions of results, brands with big budgets) is not realistic in
the first year. Ranking for `background remover no upload`, `open source background remover` and the
long-tail use cases **is** realistic within weeks, because those pages answer the query precisely
and few sites compete for them. Measure with Search Console impressions per query, not with a
homepage rank check.
