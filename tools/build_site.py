"""Regenerates the whole easiesttech.tech site into the repo root.
Usage: python tools/build_site.py   (needs Pillow for the images)
Files: engine.py (layout, CSS, images), content.py (data), content2.py / content3.py (pages)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import *
import content2, content3

pages = content2.pages_a() + content3.pages_b()
for pg in pages:
    p = pg["path"]
    out = ROOT / "404.html" if p == "/404.html" else ROOT / "index.html" if p == "/" else ROOT / p.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(pg), encoding="utf-8", newline="\n")
(ROOT / "style.css").write_text(CSS, encoding="utf-8", newline="\n")
(ROOT / "favicon.svg").write_text(FAVICON, encoding="utf-8", newline="\n")
urls = [pg["path"] for pg in pages if not pg.get("skip_sitemap")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    "<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (SITE, u, TODAY) for u in urls) + "</urlset>\n"
(ROOT / "sitemap.xml").write_text(sm, encoding="utf-8", newline="\n")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf-8", newline="\n")
make_images()
print("built", len(pages), "pages;", len(urls), "in sitemap")
