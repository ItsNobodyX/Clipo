#!/usr/bin/env python3
"""Generate the CLIPO info pages (About, Privacy, Terms) from one shared shell."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#FFD400">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="https://getclipo.vercel.app/{slug}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CLIPO">
<meta property="og:url" content="https://getclipo.vercel.app/{slug}">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://getclipo.vercel.app/assets/og-image-social.png">
<meta property="og:image:secure_url" content="https://getclipo.vercel.app/assets/og-image-social.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CLIPO logo and a preview of its privacy-first browser background remover">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogtitle}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://getclipo.vercel.app/assets/og-image-social.png">
<meta name="twitter:image:alt" content="CLIPO logo and a preview of its privacy-first browser background remover">
<link rel="icon" href="/assets/logo-mark.png" type="image/png" sizes="512x512">
<link rel="apple-touch-icon" href="/assets/logo-mark.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/sora-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/dmsans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="CLIPO home">
      <img class="brand-icon" src="assets/logo-mark.webp" width="44" height="44" alt="">
      <img class="brand-word" src="assets/logo-wordmark.webp" width="112" height="30" alt="CLIPO">
    </a>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="index.html#editor">Tool</a>
      <a href="index.html#how">How it works</a>
      <a href="index.html#why">Why CLIPO</a>
      <a href="index.html#pricing">Pricing</a>
      <a href="index.html#faq">FAQ</a>
      <a href="/about"{about_current}>About</a>
    </nav>
    <div class="header-cta">
      <a class="btn btn-primary btn-sm" href="index.html#editor">Open the editor</a>
      <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu">
        <svg class="icon icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap footer-top">
    <div class="footer-brand">
      <a class="brand" href="index.html" aria-label="CLIPO home">
        <img class="brand-icon" src="assets/logo-mark.webp" width="40" height="40" alt="">
        <img class="brand-word" src="assets/logo-wordmark.webp" width="100" height="27" alt="CLIPO">
      </a>
      <p>Privacy first background removal that runs entirely in your browser. Free, open source and built by an independent developer.</p>
    </div>
    <nav class="fcol" aria-label="Product">
      <h3>Product</h3>
      <a href="index.html#editor">Background remover</a>
      <a href="index.html#how">How it works</a>
      <a href="index.html#why">Why CLIPO</a>
      <a href="index.html#pricing">Pricing</a>
      <a href="index.html#faq">FAQ</a>
    </nav>
    <nav class="fcol" aria-label="Resources">
      <h3>Resources</h3>
      <a href="/about">About CLIPO</a>
      <a href="/privacy">Privacy policy</a>
      <a href="/terms">Terms of use</a>
      <a class="flink" href="https://www.producthunt.com/@itsnobodyx" target="_blank" rel="noopener noreferrer"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M13.604 8.4h-3.405V12h3.405c.995 0 1.801-.806 1.801-1.8 0-.995-.806-1.8-1.801-1.8zM12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zm1.604 14.4h-3.405V18H7.801V6h5.804c2.319 0 4.2 1.88 4.2 4.2 0 2.319-1.881 4.2-4.2 4.2z"/></svg> Product Hunt</a>
      <a class="flink" href="https://github.com/ItsNobodyX/Clipo/issues" target="_blank" rel="noopener noreferrer"><svg class="icon icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Z"/><path d="M12 8v5m0 3h.01"/></svg> Report an issue</a>
    </nav>
    <div class="fcol">
      <h3>Connect</h3>
      <a class="flink" href="https://github.com/ItsNobodyX" target="_blank" rel="noopener noreferrer" aria-label="Nikhil Kumar on GitHub"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0 0 22 12.017C22 6.484 17.522 2 12 2z"/></svg> GitHub</a>
      <a class="flink" href="https://github.com/ItsNobodyX/Clipo" target="_blank" rel="noopener noreferrer" aria-label="CLIPO repository on GitHub"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0 0 22 12.017C22 6.484 17.522 2 12 2z"/></svg> GitHub Repo</a>
      <a class="flink" href="https://www.linkedin.com/in/nikhilkumar-sh" target="_blank" rel="noopener noreferrer" aria-label="Nikhil Kumar on LinkedIn"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.45v6.29zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z"/></svg> LinkedIn</a>
      <a class="flink" href="https://www.linkedin.com/company/kimitechnologies/" target="_blank" rel="noopener noreferrer" aria-label="Kimi Technologies on LinkedIn"><img class="flogo" src="assets/kimi-mark.webp" width="18" height="18" alt=""> Kimi Technologies</a>
      <a class="flink" href="mailto:connect.kimitech@gmail.com" aria-label="Email CLIPO"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z"/></svg> Email</a>
      <p class="fnote">Open source under the Apache License 2.0.<br>No accounts, no uploads, no tracking.</p>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© 2026 CLIPO · Built by Nikhil Kumar · <span class="nowrap">Apache License 2.0</span></p>
    <div class="fb-right">
      <a class="ph-badge" href="https://www.producthunt.com/products/clipo-3" target="_blank" rel="noopener noreferrer">
        <img alt="CLIPO on Product Hunt" width="250" height="54" loading="lazy" onerror="this.closest('.ph-badge').style.display='none'" src="https://api.producthunt.com/widgets/embed-image/v1/featured.svg?post_id=1171516&amp;theme=light&amp;t=1781442219443">
      </a>
    </div>
  </div>
</footer>

<script src="js/site.js" defer></script>
</body>
</html>
"""

ABOUT_BODY = """
<main id="main" class="page">
  <div class="wrap">
    <header class="page-head">
      <p class="kicker">About</p>
      <h1>A background remover that keeps the photo <em class="serif">where it belongs</em>.</h1>
      <p class="lead">CLIPO is a small, open source tool with one job: cut a subject out of an image without asking you to hand that image to a stranger's server.</p>
      <p class="page-meta">Maintained by Nikhil Kumar (ItsNobodyX) · Kimi Technologies · Apache License 2.0</p>
    </header>

    <div class="prose">
      <h2>Why CLIPO exists</h2>
      <p>Almost every background remover works the same way. You upload a photo to a server, a model runs in a data centre, and the result comes back. That is fine for a product photo. It is not fine for a passport scan, a patient record, an unreleased prototype or a client's face that you promised would stay private.</p>
      <p>Modern browsers can run the same class of segmentation model locally. CLIPO is that idea packaged as a static site: no backend, no database, no account, no upload. The photo is decoded in the tab, processed in the tab and exported from the tab.</p>

      <h2>How it works</h2>
      <ul>
        <li>You add a JPEG, PNG or WebP file by dropping it, pasting it or browsing.</li>
        <li>The file is read into browser memory and drawn to a canvas. No network request carries it anywhere.</li>
        <li>On the first run, the page fetches the BRIA RMBG-1.4 segmentation model (about 44 MB) from Hugging Face and caches it in the browser.</li>
        <li>The model runs through WebAssembly and ONNX Runtime Web, returning a soft alpha matte around the subject.</li>
        <li>You choose a transparent, solid, gradient or image background, then export a PNG or JPEG at the original resolution.</li>
      </ul>

      <h2>What it is built with</h2>
      <ul>
        <li><strong>BRIA RMBG-1.4</strong> as the segmentation model, run through Transformers.js</li>
        <li><strong>Transformers.js</strong>, <strong>ONNX Runtime Web</strong> and <strong>WebAssembly</strong> for on device inference</li>
        <li><strong>Canvas 2D</strong> for compositing and export</li>
        <li>Hand written <strong>HTML, CSS and JavaScript</strong>, with no framework, no build step and no tracking scripts</li>
      </ul>

      <h2>Who maintains it</h2>
      <p>CLIPO is built and maintained by <strong>Nikhil Kumar</strong>, an independent developer working under <strong>Kimi Technologies</strong>. The source lives on GitHub, and issues, bug reports and pull requests are genuinely welcome. The project is small enough that a good report changes it quickly.</p>
      <p>
        <a href="https://github.com/ItsNobodyX">GitHub profile</a> ·
        <a href="https://github.com/ItsNobodyX/Clipo">CLIPO repository</a> ·
        <a href="https://www.linkedin.com/in/nikhilkumar-sh">LinkedIn</a> ·
        <a href="https://www.linkedin.com/company/kimitechnologies/">Kimi Technologies on LinkedIn</a> ·
        <a href="mailto:connect.kimitech@gmail.com">connect.kimitech@gmail.com</a>
      </p>

      <h2>Licence</h2>
      <p>CLIPO is released under the <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>. You may use it commercially, modify it, rebrand it and self host it, provided you keep the copyright and licence notices. The software is provided as is, without warranty of any kind.</p>

      <div class="callout">
        <strong>Free, and staying free.</strong> There is no paid tier, no credit system and no plan to add one. If you want to support the project, star the repository or send a bug report with a reproducible case.
      </div>

      <p class="page-back"><a class="btn btn-dark" href="index.html#editor">Back to the editor</a></p>
    </div>
  </div>
</main>
"""

PRIVACY_BODY = """
<main id="main" class="page">
  <div class="wrap">
    <header class="page-head">
      <p class="kicker">Privacy</p>
      <h1>Privacy policy</h1>
      <p class="lead">Short version: your images never leave your device, and CLIPO does not collect personal data.</p>
      <p class="page-meta">Last updated 17 December 2026 · Applies to getclipo.vercel.app and to self hosted copies</p>
    </header>

    <div class="prose">
      <h2>1. Images are processed on your device</h2>
      <p>When you add an image to CLIPO, the file is read into your browser memory and processed by a segmentation model running locally through WebAssembly. The image is never transmitted to us or to any third party. There is no upload endpoint, no storage bucket and no database behind this tool.</p>

      <h2>2. What we do not collect</h2>
      <ul>
        <li>No images, thumbnails or derived files</li>
        <li>No names, email addresses or accounts, because there is no sign up</li>
        <li>No analytics, advertising identifiers or behavioural profiles</li>
        <li>No cookies for tracking or marketing</li>
        <li>No server side history of what you edited</li>
      </ul>

      <h2>3. Network requests the page makes</h2>
      <p>CLIPO is a static site, but three kinds of request can leave your browser:</p>
      <ul>
        <li><strong>The AI model.</strong> On the first background removal the page downloads the BRIA RMBG-1.4 model (about 44 MB) from Hugging Face, a public model host. Like any web request this exposes your IP address to that CDN, but it carries no image data. The file is then cached by your browser, so later runs need no network at all.</li>
        <li><strong>The hosting provider.</strong> The site is served by Vercel, which keeps standard access logs (IP address, user agent, requested URL, timestamp) for security and abuse prevention. We do not run analytics tooling against those logs.</li>
        <li><strong>The Product Hunt badge.</strong> The footer embeds a badge image from api.producthunt.com. It loads a static SVG and we receive no data from it.</li>
      </ul>

      <h2>4. Local browser storage</h2>
      <p>CLIPO does not write cookies. Your browser may cache the model and static assets with its own HTTP cache, and may store font files the same way. Clearing site data removes them.</p>

      <h2>5. Self hosted copies</h2>
      <p>Because CLIPO is open source, anyone can host their own copy. A self hosted copy is operated by whoever deployed it, and their privacy practices apply, not ours. The code itself behaves the same way: processing stays in the browser.</p>

      <h2>6. Children</h2>
      <p>CLIPO is a general purpose utility with no accounts and no data collection. It is not directed at children under 13, and we do not knowingly collect information from anyone.</p>

      <h2>7. Your rights</h2>
      <p>Data protection laws such as India's DPDP Act and the GDPR give you rights over personal data held about you. We hold none: no account, no profile and no stored images. If you have a question about a request your browser made to our hosting provider, write to us and we will explain what is logged and for how long.</p>

      <h2>8. Contact</h2>
      <p>Questions about this policy: <a href="mailto:connect.kimitech@gmail.com">connect.kimitech@gmail.com</a>, or open an issue on <a href="https://github.com/ItsNobodyX/Clipo">GitHub</a>.</p>

      <h2>9. Changes</h2>
      <p>If this policy changes, the last updated date above changes with it. Material changes are noted in the repository release notes.</p>

      <p class="page-back"><a class="btn btn-dark" href="index.html#editor">Back to the editor</a></p>
    </div>
  </div>
</main>
"""

TERMS_BODY = """
<main id="main" class="page">
  <div class="wrap">
    <header class="page-head">
      <p class="kicker">Legal</p>
      <h1>Terms of use</h1>
      <p class="lead">Plain terms for a free, open source tool: use it freely, keep your own images lawful, and understand that the software comes without warranty.</p>
      <p class="page-meta">Last updated 17 December 2026</p>
    </header>

    <div class="prose">
      <h2>1. Acceptance</h2>
      <p>By using CLIPO, either the hosted copy at getclipo.vercel.app or a self hosted copy, you agree to these terms. If you do not agree, please do not use the tool.</p>

      <h2>2. Licence</h2>
      <p>CLIPO's source code is released under the <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>. That licence governs your rights to copy, modify, distribute and commercially use the software. These terms govern your use of the hosted service. Where the two conflict on software rights, the Apache License 2.0 prevails.</p>

      <h2>3. Cost</h2>
      <p>CLIPO is free. There is no paid plan, subscription, credit system or usage cap. No payment details are requested anywhere in the tool.</p>

      <h2>4. Your content and your responsibilities</h2>
      <ul>
        <li>You keep all rights to the images you process and to the results you export.</li>
        <li>You confirm you have the right to edit each image you add, for example that you own it, have a licence, or have the subject's consent.</li>
        <li>You will not use the tool to create unlawful, defamatory, harassing or deceptive material, including misleading imagery of real people.</li>
        <li>You are responsible for complying with the laws that apply to you, including copyright and data protection law.</li>
      </ul>

      <h2>5. Accuracy and availability</h2>
      <p>Background removal is an automated estimate. Results vary with lighting, subject edges, hair, transparency and image quality. The hosted site may change, break or be withdrawn at any time, and the model download depends on a third party CDN. Do not rely on CLIPO as the only step in a critical workflow.</p>

      <h2>6. No warranty</h2>
      <p>The software and the hosted service are provided as is, without warranties or conditions of any kind, express or implied, including merchantability, fitness for a particular purpose and non infringement.</p>

      <h2>7. Limitation of liability</h2>
      <p>To the maximum extent permitted by law, the author and Kimi Technologies are not liable for indirect, incidental, special or consequential damages, or for lost data, lost profits or business interruption, arising from the use of or inability to use CLIPO. Because the tool is free, total liability is limited to the amount you paid for it.</p>

      <h2>8. Third party components</h2>
      <p>CLIPO uses <a href="https://huggingface.co/briaai/RMBG-1.4">BRIA RMBG-1.4</a> as its segmentation model, together with <a href="https://github.com/huggingface/transformers.js">Transformers.js</a> and ONNX Runtime Web. Those components keep their own licences, which are reproduced in the repository notices. The RMBG-1.4 model is released for non-commercial use, so review that licence before running CLIPO as a paid service.</p>

      <h2>9. Governing law</h2>
      <p>These terms are governed by the laws of India, and the courts of India have exclusive jurisdiction over any dispute arising from them.</p>

      <h2>10. Contact</h2>
      <p>Questions about these terms: <a href="mailto:connect.kimitech@gmail.com">connect.kimitech@gmail.com</a>.</p>

      <p class="page-back"><a class="btn btn-dark" href="index.html#editor">Back to the editor</a></p>
    </div>
  </div>
</main>
"""

PAGES = [
    dict(
        file="about.html",
        slug="about",
        title="About CLIPO | an open source background remover built for privacy",
        ogtitle="About CLIPO, privacy first background removal",
        desc="CLIPO is an open source, browser based AI background remover built by Nikhil Kumar (ItsNobodyX) of Kimi Technologies. Learn how it works, why it exists and what it is built with.",
        body=ABOUT_BODY,
        about_current=' aria-current="page"',
    ),
    dict(
        file="privacy.html",
        slug="privacy",
        title="Privacy Policy | CLIPO never uploads your images",
        ogtitle="CLIPO privacy policy",
        desc="CLIPO processes every image on your device. No uploads, no accounts, no analytics, no tracking cookies. Read exactly what leaves your browser and what does not.",
        body=PRIVACY_BODY,
        about_current="",
    ),
    dict(
        file="terms.html",
        slug="terms",
        title="Terms of Use | CLIPO, free and open source under Apache 2.0",
        ogtitle="CLIPO terms of use",
        desc="Terms of use for CLIPO: free of charge, Apache 2.0 licensed, your images stay yours, and the software is provided without warranty.",
        body=TERMS_BODY,
        about_current="",
    ),
]

for page in PAGES:
    html = HEAD.format(**page) + page["body"] + FOOTER
    (ROOT / page["file"]).write_text(html, encoding="utf-8")
    print("wrote", page["file"], f"{len(html) / 1024:.0f} KB")
