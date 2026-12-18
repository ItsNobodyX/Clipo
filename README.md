<div align="center">
  <img src="assets/logo-wordmark.webp" alt="CLIPO" width="220">
  <h1>CLIPO</h1>
  <p><strong>Remove any background. Right in your browser.</strong></p>
  <p>A private, free, open-source AI background remover and compositor.</p>
  <p>
    <a href="https://getclipo.vercel.app"><strong>Open the live demo</strong></a>
    &nbsp;·&nbsp;
    <a href="https://github.com/ItsNobodyX/Clipo/issues">Report a bug</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/ItsNobodyX/Clipo/blob/main/LICENSE">Apache-2.0</a>
  </p>
  <p>
    <a href="https://github.com/ItsNobodyX/Clipo/stargazers"><img src="https://img.shields.io/github/stars/ItsNobodyX/Clipo?style=social" alt="GitHub stars"></a>
    <a href="https://github.com/ItsNobodyX/Clipo/network/members"><img src="https://img.shields.io/github/forks/ItsNobodyX/Clipo?style=social" alt="GitHub forks"></a>
    <a href="https://github.com/ItsNobodyX/Clipo/issues"><img src="https://img.shields.io/github/issues/ItsNobodyX/Clipo?color=ffd400" alt="Open issues"></a>
    <a href="https://github.com/ItsNobodyX/Clipo/blob/main/LICENSE"><img src="https://img.shields.io/github/license/ItsNobodyX/Clipo?color=ffd400" alt="Apache 2.0 license"></a>
  </p>
</div>

CLIPO runs image segmentation entirely on your device using WebAssembly. Your image is never uploaded: add a photo, remove its background, compose it over a transparent, solid, gradient, or custom background, then export a full-resolution PNG or JPEG.

| Original | Background removed | New background |
|:---:|:---:|:---:|
| ![Original photo before editing](assets/panel-original.webp) | ![Photo cutout on a transparent background](assets/panel-cutout.webp) | ![Cutout composited over a new background](assets/panel-restyled.webp) |

> If CLIPO is useful to you, consider giving the project a star. It helps others discover a privacy-first alternative.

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
- [Contributing](#contributing)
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
│   ├── og-image-social.png  1200x630 social preview image with CLIPO branding
│   ├── og-image.png      Original social artwork
│   ├── favicon-192.png, favicon-512.png, apple-touch-icon.png
│   ├── logo-mark.png     Square CLIPO mark used for the browser favicon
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

**Vercel** (current host)

1. Import the repository from the [Vercel dashboard](https://vercel.com/dashboard).
2. Choose the *Other* framework preset, leave the build command empty, and set the output directory to `.`.
3. Add the custom domain in project settings. If the domain changes, update the canonical, Open Graph, robots, and sitemap URLs.

The repository includes a `vercel.json` configuration for clean URLs, so the About, Privacy, and Terms pages are available at `/about`, `/privacy`, and `/terms`.

**Other static hosts**

GitHub Pages, Netlify, or any web server can serve the repository root. No PHP, Node runtime, or database is required.

> Deploying to a different domain? Update `https://getclipo.vercel.app/` in `index.html`,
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
change `--yellow`. The browser favicon, app icons and social preview all use CLIPO's branded artwork.

## SEO and metadata

Each page ships with:

- a unique `<title>`, meta description, canonical URL and `robots` directive
- Open Graph and Twitter cards pointing at `assets/og-image-social.png` (1200x630), with page-specific titles, descriptions, and image alt text
- JSON-LD structured data: `WebSite`, `WebApplication`, `Organization` and `FAQPage` on the home page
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

Contributions of all kinds are welcome: bug reports, documentation improvements, accessibility fixes, and code changes. For larger changes, open an issue first so we can align on the approach before you invest time in implementation.

### Report a bug

[Open an issue](https://github.com/ItsNobodyX/Clipo/issues/new) and include, where relevant:

- Browser and version, plus your operating system and device.
- Image format and dimensions (please do not attach private or sensitive images).
- The steps to reproduce the issue and the exact message shown in the interface.

### Submit a change

1. Fork the repository and create a focused branch, for example `git checkout -b fix/model-download-error`.
2. Keep the app dependency-free: plain HTML, CSS, and ES modules.
3. Make the smallest change that addresses the issue; preserve existing accessibility and privacy guarantees.
4. Test the affected flow in at least two browser engines (Chromium, Firefox, or Safari), including a mobile viewport when relevant.
5. Open a pull request with the reason for the change, a concise summary, and the browsers or checks used to verify it. Link the related issue if one exists.

Please be respectful and constructive in issue discussions and reviews. By participating, you agree to follow the project licence and its contribution terms.

## Author and contact

**Nikhil Kumar** · [ItsNobodyX](https://github.com/ItsNobodyX) · [LinkedIn](https://www.linkedin.com/in/nikhilkumar-sh)
**Kimi Technologies** · [LinkedIn company page](https://www.linkedin.com/company/kimitechnologies/)
**Email** · [connect.kimitech@gmail.com](mailto:connect.kimitech@gmail.com)
**Repository** · [github.com/ItsNobodyX/Clipo](https://github.com/ItsNobodyX/Clipo)

---

<p align="center">CLIPO: remove backgrounds, keep your privacy.</p>
