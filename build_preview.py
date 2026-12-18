#!/usr/bin/env python3
"""Build one self contained HTML file (clipo-preview.html) from the CLIPO sources.

CSS, JavaScript, fonts, logo and demo panels are inlined as data URIs. About,
Privacy and Terms open as full screen views so the single file has no dead links.
Only the Product Hunt badge and the AI model stay remote.
"""
import base64
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "clipo-preview.html"


def b64(path: pathlib.Path, mime: str) -> str:
    return "data:" + mime + ";base64," + base64.b64encode(path.read_bytes()).decode("ascii")


html = (ROOT / "index.html").read_text(encoding="utf-8")
css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
site_js = (ROOT / "js" / "site.js").read_text(encoding="utf-8")
app_js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")

# ---------- fonts ----------
for name in ["sora-var", "dmsans-var", "poppins-800", "instrument-serif", "instrument-serif-italic"]:
    css = css.replace(
        'url("../assets/fonts/%s.woff2")' % name,
        'url("%s")' % b64(ROOT / "assets" / "fonts" / (name + ".woff2"), "font/woff2"),
    )

# ---------- full screen legal views ----------
css += """
/* ---------- Single file build: legal views ---------- */
.legal-view {
  position: fixed; inset: 0; z-index: 200;
  background: var(--white); overflow-y: auto; overscroll-behavior: contain;
  padding: 28px 0 80px;
}
.legal-view[hidden] { display: none !important; }
.legal-bar {
  position: sticky; top: 0; z-index: 2;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
  padding: 14px 0 18px; margin-bottom: 8px;
  background: linear-gradient(var(--white) 70%, rgba(255,255,255,0));
}
.legal-bar .brand { gap: 10px; }
.legal-close {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 11px 20px; border-radius: 999px; font-weight: 700;
  background: var(--ink); color: #fff;
}
.legal-close .icon { width: 16px; height: 16px; }
.legal-view .page-head { margin-top: 20px; }
"""

# ---------- inline stylesheet, drop preloads and manifest ----------
html = re.sub(r'\n<link rel="preload"[^>]*>', "", html)
html = html.replace('<link rel="manifest" href="site.webmanifest">', "")
html = html.replace('<link rel="stylesheet" href="css/styles.css">', "<style>\n" + css + "\n</style>")

# ---------- icons ----------
favicon = (ROOT / "assets" / "favicon.svg").read_text(encoding="utf-8")
favicon_uri = "data:image/svg+xml;base64," + base64.b64encode(favicon.encode()).decode()
html = html.replace(
    '<link rel="icon" href="assets/favicon.ico" sizes="any">\n'
    '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
    '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">',
    '<link rel="icon" href="%s" type="image/svg+xml">' % favicon_uri,
)

# ---------- images ----------
images = {
    "assets/logo-mark.webp": b64(ROOT / "assets" / "logo-mark.webp", "image/webp"),
    "assets/logo-wordmark.webp": b64(ROOT / "assets" / "logo-wordmark.webp", "image/webp"),
    "assets/logo-lockup.webp": b64(ROOT / "assets" / "logo-lockup.webp", "image/webp"),
    "assets/kimi-mark.webp": b64(ROOT / "assets" / "kimi-mark.webp", "image/webp"),
    "assets/panel-original.webp": b64(ROOT / "assets" / "panel-original.webp", "image/webp"),
    "assets/panel-cutout.webp": b64(ROOT / "assets" / "panel-cutout.webp", "image/webp"),
    "assets/panel-restyled.webp": b64(ROOT / "assets" / "panel-restyled.webp", "image/webp"),
}
for path, uri in images.items():
    html = html.replace('src="%s"' % path, 'src="%s"' % uri)

# ---------- scripts ----------
html = html.replace(
    '<script src="js/site.js" defer></script>\n<script src="js/app.js" defer></script>',
    "<script>\n" + site_js + "\n</script>\n<script>\n" + app_js + "\n</script>",
)


def view_body(name: str) -> str:
    src = (ROOT / name).read_text(encoding="utf-8")
    head = re.search(r'<header class="page-head">(.*?)</header>', src, re.S).group(1)
    prose = re.search(r'<div class="prose">(.*?)</div>\s*</div>\s*</main>', src, re.S).group(1)
    prose = prose.replace('href="index.html#editor"', 'href="#" data-close-view')
    prose = prose.replace('index.html#', '#')
    return head + '\n<div class="prose">' + prose + "</div>"


VIEWS = []
for slug, title in [("about", "About CLIPO"), ("privacy", "Privacy policy"), ("terms", "Terms of use")]:
    VIEWS.append(
        '''<section class="legal-view" id="view-%s" hidden aria-labelledby="view-%s-title">
  <div class="wrap">
    <div class="legal-bar">
      <span class="brand">
        <img class="brand-icon" src="%s" width="40" height="40" alt="">
        <img class="brand-word" src="%s" width="100" height="27" alt="CLIPO">
      </span>
      <button class="legal-close" type="button" data-close-view>
        Close <svg class="icon icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
      </button>
    </div>
    <div class="page-head">
      <h1 id="view-%s-title">%s</h1>
    </div>
    %s
  </div>
</section>''' % (slug, slug, images["assets/logo-mark.webp"], images["assets/logo-wordmark.webp"], slug, title, view_body(slug + ".html"))
    )

view_js = """
/* Single file build: About, Privacy and Terms open as full screen views. */
(function () {
  var map = { "about.html": "about", "privacy.html": "privacy", "terms.html": "terms" };
  var current = null;

  function openView(slug) {
    var view = document.getElementById("view-" + slug);
    if (!view) return;
    view.hidden = false;
    document.body.style.overflow = "hidden";
    current = view;
    view.scrollTop = 0;
    var close = view.querySelector("[data-close-view]");
    if (close) close.focus({ preventScroll: true });
  }

  function closeView() {
    if (!current) return;
    current.hidden = true;
    current = null;
    document.body.style.overflow = "";
  }

  document.addEventListener("click", function (event) {
    var link = event.target.closest("a[href]");
    if (link) {
      var slug = map[link.getAttribute("href")];
      if (slug) {
        event.preventDefault();
        openView(slug);
        return;
      }
    }
    if (event.target.closest("[data-close-view]")) {
      event.preventDefault();
      closeView();
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") closeView();
  });
})();
"""

html = html.replace("</footer>", "</footer>\n\n" + "\n\n".join(VIEWS) + "\n<script>" + view_js + "</script>")

OUT.write_text(html, encoding="utf-8")
leftovers = sorted(set(re.findall(r'(?:href|src)="(assets/[^"]+|css/[^"]+|js/[^"]+)"', html)))
print("wrote %s: %.0f KB" % (OUT.name, len(html) / 1024))
print("remaining local references:", leftovers or "none")
