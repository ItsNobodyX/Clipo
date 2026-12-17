# CLIPO

**Remove any background. Right in your browser.**

CLIPO is a free, open source AI background remover and compositor. It runs a segmentation model
entirely on your device through WebAssembly: no uploads, no accounts, no watermarks, no per image
fees. Add an image, cut out the subject, place it on a transparent, solid, gradient or custom
background, and export a full resolution PNG or JPEG.

[**Live demo**](https://getclipo.netlify.app) · [Report a bug](https://github.com/ItsNobodyX/Clipo/issues) · [About the author](https://github.com/ItsNobodyX)

![CLIPO pipeline: original photo, cutout on transparency, and a restyled background](assets/pipeline-strip.webp)

---

## Contents

- [Why CLIPO](#why-clipo)
- [Features](#features)
- [How it works](#how-it-works)
- [Tech stack](#tech-stack)
- [Quick start](#quick-start)
- [Project structure](#project-structure)
- [Deployment](#deployment)
- [Customising the brand](#customising-the-brand)
- [SEO and metadata](#seo-and-metadata)
- [Browser support](#browser-support)
- [Privacy model](#privacy-model)
- [Licence](#licence)
- [Author and contact](#author-and-contact)

## Why CLIPO

Cloud background removers are convenient until the file is something you cannot hand over: a
passport scan, a patient record, an unreleased product, a client's face. CLIPO removes that
decision by never uploading anything. The model is downloaded once, cached, and then executed
locally, so the tool also keeps working offline.

| | CLIPO | Typical cloud remover |
|---|---|---|
| Where the image is processed | Your device | Their servers |
| Account required | No | Usually |
| Watermark on free output | Never | Common |
| Credits or per image limits | None | Often |
| Works offline | After first load | No |
| Source you can audit or self host | Yes, Apache 2.0 | Closed |
| Cost | Free | Subscription |

## Features

- **On device AI**: segmentation through BRIA RMBG-1.4 on Transformers.js and ONNX Runtime Web
- **No upload path**: the app has no backend and no storage, so the file stays in memory
- **Three step workflow**: add image, remove background, compose and export
- **Backgrounds**: transparent, solid colour with a hex picker, four gradient presets, or your own image
- **Full resolution export**: transparent PNG or JPEG at the original pixel size
- **Fast input**: drag and drop, clipboard paste, or file picker for JPEG, PNG and WebP up to 20 MB
- **Two quality levels**: the 44 MB quantised model by default, or the 176 MB full precision build on demand
- **Nothing is cropped**: the export keeps your photo's own dimensions, however tall or wide it is
- **Cached model**: the model downloads once, then runs offline
- **Resilient engine**: three CDN fallbacks, an import timeout, and an automatic CPU retry if the GPU path fails
- **Accessible**: keyboard drop zone, ARIA live status, visible focus states, reduced motion support
- **No runtime dependencies**: hand written HTML, CSS and JavaScript, no framework and no build step
- **Self hosted fonts**: Sora, DM Sans, Poppins and Instrument Serif, served from `assets/fonts`
- **SEO ready**: canonical URLs, Open Graph and Twitter cards, JSON-LD (`WebApplication`, `Organization`, `FAQPage`), sitemap, robots
- **Light design system**: black type on warm white, yellow accent, scroll reveal, marquee and hover motion

## How it works

1. **Add your image.** The file is validated, read with `URL.createObjectURL` and decoded in the tab.
2. **Segment.** On first use the page imports Transformers.js from the first CDN that answers, then
   downloads the quantised BRIA RMBG-1.4 model (about 44 MB) from Hugging Face. Inference returns a
   mask, which is applied to the alpha channel of a canvas at the original resolution.
3. **Compose.** A `<canvas>` at the cutout's native size draws the chosen background, then the
   subject scaled to fit.
4. **Export.** `canvas.toBlob()` writes a PNG with alpha, or a JPEG flattened onto white when the
   background is transparent, straight to your downloads folder.

### Engine reliability

Background removal depends on a remote model download, so `js/app.js` treats it as a network
operation rather than a given:

- Transformers.js is imported from jsDelivr, then esm.sh, with a 30 second timeout on each
- the model is fetched from Hugging Face with real download progress in the interface
- `q8` (44 MB) is the default; `fp32` (176 MB) is offered in the interface for maximum quality
- the model and processor stay in memory, so the second image needs no download at all
- failures show the actual error message plus a **Try again** button, and the console keeps the full stack

If a network blocks every CDN, the tool says so in plain words instead of failing quietly.

## Tech stack

| Layer | Choice |
|---|---|
| Markup | Semantic HTML5, one page plus About, Privacy and Terms |
| Styling | Hand written CSS with custom properties, no preprocessor |
| Behaviour | Vanilla ES modules (`js/site.js`, `js/app.js`) |
| Inference | BRIA RMBG-1.4 via Transformers.js 3.5, ONNX Runtime Web, WebAssembly |
| Compositing | Canvas 2D |
| Type | Sora, DM Sans, Poppins, Instrument Serif, self hosted WOFF2 |

## Quick start

CLIPO is a static site: no install, no build, no environment variables.

```bash
git clone https://github.com/ItsNobodyX/Clipo.git
cd Clipo

# any static server works, for example:
python3 -m http.server 8080
# then open http://localhost:8080
```

Opening `index.html` directly from the filesystem also works in most browsers, but a local server is
recommended so the model and fonts load with the right headers.

The first background removal needs a connection to fetch the model. After that the browser cache
serves it and the tool runs offline.

## Project structure

```
Clipo/
├── index.html            Landing page and the editor
├── about.html            About, how it is built, licence
├── privacy.html          Privacy policy
├── terms.html            Terms of use
├── css/
│   └── styles.css        Full design system, layout and motion
├── js/
│   ├── app.js            Editor: intake, inference, compositing, export
│   └── site.js           Navigation, sticky header, scroll reveal
├── assets/
│   ├── logo-mark.png     Square brand mark for search engines
│   ├── logo-mark.webp    Brand mark used in the interface
│   ├── logo-wordmark.png CLIPO wordmark (master file)
│   ├── logo-wordmark.webp  Wordmark used in the header and footer
│   ├── logo-lockup.webp  Full lockup for the author card
│   ├── kimi-mark.webp    Kimi Technologies mark for the footer
│   ├── panel-original.webp    Demo panel 1
│   ├── panel-cutout.webp      Demo panel 2
│   ├── panel-restyled.webp    Demo panel 3
│   ├── pipeline-strip.webp    All three panels in one image (README)
│   ├── og-image.png      1200x630 social card
│   ├── favicon.ico       Multi size icon
│   ├── favicon.svg       Vector icon
│   ├── favicon-192.png, favicon-512.png, apple-touch-icon.png
│   └── fonts/            Sora, DM Sans, Poppins, Instrument Serif
├── robots.txt
├── sitemap.xml
├── site.webmanifest
├── NOTICE                Third party components and their licences
├── LICENSE               Apache License 2.0
├── SEO-KEYWORDS.md       Search strategy per page
└── build_pages.py        Regenerates the three info pages from one shell
```

`build_pages.py` keeps the info pages consistent: they share one header and footer, so editing the
shared shell once updates all three. Run `python3 build_pages.py` after changing it.

## Deployment

The site is a folder of static files, so anything that serves files will host it.

**Netlify** (current host)

1. Connect the repository at [app.netlify.com](https://app.netlify.com).
2. Build command: none. Publish directory: repository root.
3. Add the custom domain, then update the canonical, Open Graph and sitemap URLs.

**Vercel**

```bash
vercel --prod
```

Framework preset: *Other*. Output directory: `.` and no build step.

**GitHub Pages**

Settings, Pages, Source: *Deploy from a branch*, branch `main`, folder `/ (root)`.

**Any web server**

Copy the folder into your document root. No PHP, Node or database is required.

> Deploying to a different domain? Update `https://getclipo.netlify.app/` in `index.html`,
> `about.html`, `privacy.html`, `terms.html`, `robots.txt` and `sitemap.xml`.

## Customising the brand

The palette and type live in one place: the `:root` block at the top of `css/styles.css`.

```css
--yellow: #ffd400;   /* accent: buttons, highlights, markers */
--white: #ffffff;    /* page background */
--ink: #0c0c0d;      /* headings and primary text */
--body: #4b4b52;     /* paragraph text */
```

To rebrand: replace `assets/logo-mark.png`, `assets/logo-wordmark.png` and the favicon set, then
change `--yellow`. The viewfinder motif in `assets/favicon.svg` is plain SVG, so it is easy to redraw.

## SEO and metadata

Each page ships with:

- a unique `<title>`, meta description, canonical URL and `robots` directive
- Open Graph and Twitter card tags pointing at `assets/og-image.png` (1200x630)
- JSON-LD structured data: `WebApplication`, `Organization` and `FAQPage` on the home page,
  `AboutPage` on the About page
- `sitemap.xml`, `robots.txt` and `site.webmanifest`
- descriptive `alt` text on every demo panel and on the social card

See [`SEO-KEYWORDS.md`](SEO-KEYWORDS.md) for the queries the site is written to rank for and the
pages that target them.

## Browser support

| Browser | Status |
|---|---|
| Chrome and Edge 90+ | Supported |
| Firefox 90+ | Supported |
| Safari 16.4+ | Supported |
| Opera, Brave, Vivaldi | Supported (Chromium) |
| Mobile Chrome and Safari | Supported, low memory devices may be slow |
| Internet Explorer | Not supported |

WebAssembly and JavaScript must be enabled. Devices with under about 2 GB of free memory may fail on
very large images; the interface reports that instead of failing silently.

## Privacy model

- No backend, no database, no upload endpoint.
- No analytics, cookies or tracking scripts.
- The only outbound requests are the CDN model download on first run, the hosting provider, and the
  Product Hunt badge in the footer.
- See [`privacy.html`](privacy.html) for the full policy.

## Licence

CLIPO's own source is released under the [Apache License 2.0](LICENSE): free for commercial use,
modification, rebranding and self hosting, with the copyright and licence notices kept intact.

The software is provided **as is**, without warranty of any kind.

**Third party note:** the segmentation model, [BRIA RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4),
is released under the **Creative Commons BY-NC 4.0** licence, which covers non-commercial use. The
browser downloads it at run time from Hugging Face; it is not bundled in this repository. If you
plan to run CLIPO as a paid service or inside a commercial product, licence the model from BRIA AI
or swap in a model you can use on your own terms. The images you export belong to you. Details are
in [`NOTICE`](NOTICE).

## Contributing

Issues and pull requests are welcome.

1. Fork the repository and create a branch: `git checkout -b fix/model-download-error`.
2. Keep the code dependency free: plain HTML, CSS and ES modules.
3. Test in at least two engines (Chromium and Firefox or Safari), including a mobile viewport.
4. Open a pull request describing the problem, the fix and how you verified it.

Please report bugs with the browser, version, image dimensions and the exact message shown in the
interface.

## Author and contact

**Nikhil Kumar** · [ItsNobodyX](https://github.com/ItsNobodyX) · [LinkedIn](https://www.linkedin.com/in/nikhilkumar-sh)
**Kimi Technologies** · [LinkedIn company page](https://www.linkedin.com/company/kimitechnologies/)
**Email** · [connect.kimitech@gmail.com](mailto:connect.kimitech@gmail.com)
**Repository** · [github.com/ItsNobodyX/Clipo](https://github.com/ItsNobodyX/Clipo)

---

<p align="center">CLIPO: remove backgrounds, keep your privacy.</p>
