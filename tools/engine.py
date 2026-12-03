"""Page engine, stylesheet and image assets for easiesttech.tech.
Run tools/build_site.py from anywhere; it writes into the repo root."""
import json, html, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://easiesttech.tech"
EMAIL = "hello@easiesttech.tech"
TODAY = "2026-12-04"
YT = "https://www.youtube.com/@easiesttech6875"
GH = "https://github.com/mh-masum6875"
FB = "https://www.facebook.com/easiesttech/"
BLOG = "https://blog.mhmasum.dev"
PERSONAL = "https://mhmasum.dev"
BENCH = "https://mhmasum.dev/cv-test-bench/"

e = html.escape

def mailto(subject, body):
    q = "subject=%s&body=%s" % (urllib.parse.quote(subject, safe=""), urllib.parse.quote(body, safe=""))
    return "mailto:%s?%s" % (EMAIL, q.replace("&", "&amp;"))

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
        '<rect width="32" height="32" rx="8" class="mk-tile"/>'
        '<path class="mk-br" d="M8.5 13.5v-3a2 2 0 0 1 2-2h3M18.5 8.5h3a2 2 0 0 1 2 2v3M8.5 18.5v3a2 2 0 0 0 2 2h3M18.5 23.5h3a2 2 0 0 0 2-2v-3"/>'
        '<circle cx="16" cy="16" r="3.3" class="mk-dot"/></svg>')

NAV = [("Solutions", "/solutions/"), ("Industries", "/industries/"), ("Services", "/services/"),
       ("How we work", "/how-we-work/"), ("Technology", "/technology/"), ("Resources", "/resources/"),
       ("About", "/about/")]

FOOT = [
    ("Company", [("About", "/about/"), ("How we work", "/how-we-work/"), ("Collaborate", "/collaborate/"), ("Contact", "/contact/")]),
    ("Solutions", [("People counting", "/solutions/people-counting/"), ("Dwell time and zone alerts", "/solutions/dwell-time-and-zone-alerts/"),
                   ("Edge AI deployment", "/solutions/edge-ai-deployment/"), ("Industries", "/industries/"), ("Services", "/services/")]),
    ("Resources", [("Technology", "/technology/"), ("Resources and guides", "/resources/"), ("Free CV Test Bench", BENCH),
                   ("Blog", BLOG + "/"), ("YouTube", YT), ("GitHub", GH)]),
    ("Legal", [("Privacy", "/privacy/"), ("Terms of use", "/terms/"), ("AI-generated footage", "/ai-generated-footage/")]),
]

def jsonld(objs):
    return "".join('<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") for o in objs)

def crumb_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def render(pg):
    path = pg["path"]; url = SITE + path
    title = pg["title"]; desc = pg["desc"]
    img = SITE + "/social-card.png"
    nav = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if (path == h or (h != "/" and path.startswith(h) and path != "/")) else "", n) for n, h in NAV)
    cols = ""
    for h, links in FOOT:
        cols += "<div><h2>%s</h2><ul>%s</ul></div>" % (h, "".join('<li><a href="%s">%s</a></li>' % (l, n) for n, l in links))
    crumbs = pg.get("crumbs")
    crumb_html = ""
    ld = list(pg.get("ld", []))
    if crumbs:
        full = [("Home", "/")] + crumbs
        ld.append(crumb_ld(full))
        parts = ['<a href="/">Home</a>'] + ['<a href="%s">%s</a>' % (p, n) for n, p in crumbs[:-1]] + ['<span aria-current="page">%s</span>' % crumbs[-1][0]]
        crumb_html = '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % " / ".join(parts)
    robots = '<meta name="robots" content="noindex,follow">' if pg.get("noindex") else ""
    extra_head = pg.get("head", "")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{robots}
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0a141c" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
<meta property="og:site_name" content="Easiest Tech">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{pg.get('ogtype','website')}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Easiest Tech: computer vision and edge AI, built to run on your own hardware">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="Easiest Tech: computer vision and edge AI, built to run on your own hardware">
{extra_head}{jsonld(ld)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
<div class="wrap bar">
<a class="brand" href="/" aria-label="Easiest Tech, home">{MARK}<span class="wm">Easiest <b>Tech</b></span></a>
<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Menu" aria-controls="primary">
<nav id="primary" aria-label="Primary"><ul>{nav}</ul></nav>
<a class="btn cta" href="/contact/">Talk to us</a>
</div>
</header>
<main id="main">
{crumb_html}{pg['body']}
</main>
<footer class="site">
<div class="wrap fgrid">
<div class="fabout"><a class="brand" href="/" aria-label="Easiest Tech, home">{MARK}<span class="wm">Easiest <b>Tech</b></span></a>
<p>Computer vision and edge AI for small teams. Run by Maidul Hasan Masum, an AI engineer in Kuala Lumpur, Malaysia (UTC+8).</p>
<p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
{cols}
</div>
<div class="wrap fbase"><p>&copy; 2026 Easiest Tech. We are preparing to register as a company; until then this is a sole-founder studio. Demo footage on this site is AI-generated.</p></div>
</footer>
</body>
</html>
"""

# ---------------------------------------------------------------- CSS
CSS = r""":root{color-scheme:light dark;--bg:#fff;--bg2:#f3f6f9;--card:#fff;--ink:#0e1c27;--muted:#44555f;--line:#dbe3e9;--brand:#1d4ed8;--accent:#0b6b63;--btn:#1d4ed8;--btnink:#fff;--btnhover:#1e40af;--band:#0b1f2e;--bandink:#eef4f8;--bandmuted:#b4c5d0;--bandlink:#7fe3d6;--tile:#1d4ed8;--tilestroke:transparent;--shadow:0 1px 2px rgba(14,28,39,.06),0 8px 24px rgba(14,28,39,.06)}
@media (prefers-color-scheme:dark){:root{--bg:#0a141c;--bg2:#0e1c27;--card:#12232f;--ink:#eaf1f5;--muted:#a1b3bd;--line:#223846;--brand:#8ab8ff;--accent:#3fd8c6;--btn:#8ab8ff;--btnink:#08121a;--btnhover:#b0d0ff;--band:#060d13;--tilestroke:rgba(255,255,255,.22);--shadow:none}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "Segoe UI",system-ui,-apple-system,"Helvetica Neue",Roboto,Arial,sans-serif;overflow-wrap:break-word}
img,svg{max-width:100%}
a{color:var(--brand);text-underline-offset:3px}
a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--brand);outline-offset:3px;border-radius:4px}
.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px;top:0;background:var(--btn);color:var(--btnink);padding:10px 16px;z-index:50;font-weight:600}
.skip:focus{left:8px;top:8px}
/* header */
header.site{position:sticky;top:0;z-index:30;background:var(--bg);border-bottom:1px solid var(--line)}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding-top:10px;padding-bottom:10px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:700;font-size:19px;letter-spacing:-.01em;order:1;margin-right:auto}
.brand .wm b{color:var(--accent);font-weight:700}
.mark{width:32px;height:32px;flex:none}
.mk-tile{fill:var(--tile);stroke:var(--tilestroke);stroke-width:1}
.mk-br{fill:none;stroke:#fff;stroke-width:2.3;stroke-linecap:round;stroke-linejoin:round}
.mk-dot{fill:#5eead4}
.btn{display:inline-block;padding:11px 22px;border-radius:10px;background:var(--btn);color:var(--btnink);font-weight:650;text-decoration:none;border:1px solid var(--btn);line-height:1.3;text-align:center}
.btn:hover{background:var(--btnhover);border-color:var(--btnhover)}
.btn.alt{background:transparent;color:var(--ink);border-color:var(--muted)}
.btn.alt:hover{background:var(--bg2)}
.btn.cta{order:2;padding:9px 16px;font-size:15px}
.nav-toggle{order:3;appearance:none;-webkit-appearance:none;width:44px;height:44px;margin:0;border:1px solid var(--line);border-radius:10px;background:var(--card) no-repeat center/20px 14px;cursor:pointer;background-image:linear-gradient(var(--ink),var(--ink)),linear-gradient(var(--ink),var(--ink)),linear-gradient(var(--ink),var(--ink));background-size:20px 2px;background-position:center 14px,center 21px,center 28px}
.nav-toggle:checked{background-image:linear-gradient(45deg,transparent 45%,var(--ink) 45% 55%,transparent 55%),linear-gradient(-45deg,transparent 45%,var(--ink) 45% 55%,transparent 55%);background-size:20px 20px;background-position:center}
header nav{order:4;flex-basis:100%;display:none}
.nav-toggle:checked~nav{display:block}
header nav ul{list-style:none;margin:0;padding:6px 0 10px;display:grid}
header nav a{display:block;padding:11px 8px;color:var(--ink);text-decoration:none;font-weight:550;border-bottom:1px solid var(--line)}
header nav a[aria-current="page"]{color:var(--accent);font-weight:700}
@media (min-width:1060px){
.nav-toggle{display:none}
header nav,.nav-toggle:checked~nav{display:block;order:2;flex-basis:auto;margin:0 auto 0 16px}
header nav ul{display:flex;gap:2px;padding:0}
header nav a{border:0;padding:8px 10px;border-radius:8px;font-size:15.5px;color:var(--muted)}
header nav a:hover{color:var(--ink);background:var(--bg2)}
header nav a[aria-current="page"]{color:var(--ink);box-shadow:inset 0 -3px 0 var(--accent);border-radius:0}
.brand{margin-right:0}
.btn.cta{order:3;padding:10px 20px;font-size:16px}}
/* type */
h1,h2,h3,h4{line-height:1.2;margin:0 0 .5em;letter-spacing:-.015em;color:var(--ink)}
h1{font-size:clamp(33px,5.6vw,56px);letter-spacing:-.03em;line-height:1.08;font-weight:750}
h2{font-size:clamp(25px,3.6vw,34px);font-weight:720}
h3{font-size:19px;font-weight:680}
h4{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);font-weight:720;margin-bottom:6px}
p{margin:0 0 1em}
.eyebrow{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:720;margin-bottom:14px}
.lead{font-size:clamp(18px,2.2vw,21px);color:var(--muted);max-width:660px;margin:0 0 28px;line-height:1.55}
.muted,.sub{color:var(--muted)}
.small{font-size:14.5px;color:var(--muted)}
.mail{word-break:break-all}
.crumbs{font-size:14px;color:var(--muted);padding:18px 20px 0;max-width:1160px;margin:0 auto}
.crumbs a{color:var(--muted)}
/* hero */
.hero{padding:56px 0 64px;background:linear-gradient(180deg,var(--bg2),var(--bg))}
.hgrid{display:grid;gap:40px;align-items:center}
@media (min-width:920px){.hgrid{grid-template-columns:1.1fr .9fr}}
.hero .lead{margin-bottom:30px}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:10px 24px;margin:36px 0 0;padding:0;list-style:none;color:var(--muted);font-size:15px}
.facts li{padding-left:18px;position:relative}
.facts li:before{content:"";position:absolute;left:0;top:.6em;width:8px;height:8px;border-radius:2px;background:var(--accent)}
figure.illus{margin:0}
figure.illus svg{display:block;width:100%;height:auto;border-radius:16px;border:1px solid var(--line);box-shadow:var(--shadow)}
figure.illus figcaption{font-size:13.5px;color:var(--muted);margin-top:8px}
.il-bg{fill:var(--card)}.il-grid{stroke:var(--line);fill:none}.il-person{fill:var(--muted);opacity:.55}
.il-box{fill:none;stroke:var(--brand);stroke-width:2}.il-tag{fill:var(--brand)}.il-tagt{fill:var(--btnink);font:600 13px "Segoe UI",system-ui,sans-serif}
.il-zone{fill:var(--accent);fill-opacity:.12;stroke:var(--accent);stroke-width:2;stroke-dasharray:7 5}.il-line{stroke:var(--accent);stroke-width:3}
.il-zt{fill:var(--accent);font:700 13px "Segoe UI",system-ui,sans-serif}
/* page hero */
.phero{padding:40px 0 44px;background:var(--bg2);border-bottom:1px solid var(--line)}
.crumbs+.phero{margin-top:12px}
.phero h1{font-size:clamp(31px,4.8vw,46px);max-width:820px}
.phero .lead{margin-bottom:0}
.phero .btns{margin-top:26px}
/* sections */
section{padding:60px 0}
section.alt{background:var(--bg2);border-block:1px solid var(--line)}
.shead{max-width:720px;margin-bottom:34px}
.shead p{color:var(--muted);margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:18px}
.grid.c3{grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px;display:flex;flex-direction:column;box-shadow:var(--shadow)}
.card h3{margin-bottom:8px}
.card p{color:var(--muted);margin:0 0 12px}
.card ul{margin:0 0 12px;padding-left:20px;color:var(--muted)}
.card .more{margin-top:auto;font-weight:650;text-decoration:none}
.card .more:hover{text-decoration:underline}
.card .kicker{font-size:13px;font-weight:720;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);margin-bottom:8px}
.chips{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:0;padding:0}
.chips li{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:7px 16px;font-weight:600;font-size:15.5px}
.chips a{text-decoration:none;color:var(--ink)}
.row{display:grid;gap:12px 48px;padding:34px 0;border-top:1px solid var(--line)}
.row:first-of-type{border-top:0;padding-top:0}
@media (min-width:860px){.row{grid-template-columns:260px 1fr}.row>h2{font-size:24px}}
.row h2{margin:0}
.row p,.row li{color:var(--muted)}
.row ul{margin:0 0 1em;padding-left:20px}
.row li{margin:5px 0}
.row .btns{margin-top:6px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px 32px;margin-top:16px}
.cols ul{margin:0;padding-left:19px;color:var(--muted)}
.cols li{margin:4px 0}
.cols p{color:var(--muted);margin:0}
.svc{padding:36px 0;border-top:1px solid var(--line);scroll-margin-top:84px}
.svc:first-of-type{border-top:0}
.svc>p{color:var(--muted);max-width:720px}
.time{display:inline-block;background:var(--bg2);border:1px solid var(--line);border-radius:8px;padding:2px 12px;font-size:15px;color:var(--ink)}
.steps{counter-reset:s;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:20px}
.steps li{border-top:3px solid var(--accent);padding-top:14px}
.steps li:before{counter-increment:s;content:"0" counter(s);color:var(--accent);font-weight:720}
.steps h3{margin:2px 0 6px}
.steps p{margin:0;color:var(--muted);font-size:16px}
.notice{border-left:4px solid var(--accent);background:var(--bg2);padding:16px 20px;border-radius:0 10px 10px 0;margin:0 0 28px;max-width:780px}
.notice p{margin:0 0 .6em;color:var(--ink)}.notice p:last-child{margin:0}
.prose{max-width:760px}
.prose h2{margin-top:2em;font-size:26px}.prose h2:first-child{margin-top:0}
.prose p,.prose li{color:var(--muted)}
.prose ul{padding-left:22px}.prose li{margin:5px 0}
.prose strong{color:var(--ink)}
.band{background:var(--band);color:var(--bandink);border-radius:18px;padding:40px 32px}
.band h2{color:var(--bandink)}
.band p{color:var(--bandmuted)}
.band a:not(.btn){color:var(--bandlink)}
.band .btn{background:#5eead4;border-color:#5eead4;color:#06201c}
.band .btn:hover{background:#9ff3e6;border-color:#9ff3e6}
.band .btn.alt{background:transparent;color:var(--bandink);border-color:#587383}
.cta-band{text-align:center}
.cta-band p{margin:0 auto 22px;max-width:580px}
.cta-band .btns{justify-content:center}
.posts{list-style:none;margin:0;padding:0}
.posts li{padding:12px 0;border-bottom:1px solid var(--line)}
.posts a{font-weight:600}
.posts span{display:block;color:var(--muted);font-size:15px}
details{border-bottom:1px solid var(--line);padding:16px 0}
summary{cursor:pointer;font-weight:650;font-size:18px}
details p{margin:10px 0 0;color:var(--muted);max-width:740px}
/* footer */
footer.site{background:var(--bg2);border-top:1px solid var(--line);padding:48px 0 24px;margin-top:0}
.fgrid{display:grid;gap:32px 28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr))}
.fabout{grid-column:1/-1}
@media (min-width:900px){.fgrid{grid-template-columns:1.6fr repeat(4,1fr)}.fabout{grid-column:auto}}
footer.site h2{font-size:13px;letter-spacing:.09em;text-transform:uppercase;color:var(--muted);margin-bottom:12px;font-weight:720}
footer.site ul{list-style:none;margin:0;padding:0}
footer.site li{margin:0}
footer.site li a{display:inline-block;padding:5px 0;color:var(--ink);text-decoration:none}
footer.site li a:hover{color:var(--brand);text-decoration:underline}
footer.site .fabout p{color:var(--muted);font-size:15.5px;max-width:340px;margin:12px 0 0}
.fbase{margin-top:34px;padding-top:18px;border-top:1px solid var(--line)}
.fbase p{margin:0;font-size:14px;color:var(--muted)}
table{border-collapse:collapse;width:100%}
"""

# ---------------------------------------------------------------- images
def make_images():
    from PIL import Image, ImageDraw, ImageFont
    fonts = Path("C:/Windows/Fonts")
    def F(name, size):
        try: return ImageFont.truetype(str(fonts / name), size)
        except Exception: return ImageFont.load_default()
    BLUE = (29, 78, 216); TEAL = (94, 234, 212); NAVY = (10, 20, 28)

    def mark(size, pad=0, bg=None):
        S = 4; n = size * S
        im = Image.new("RGBA", (n, n), bg or (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = (n - 2 * pad * S) / 32.0; o = pad * S
        def P(x, y): return (o + x * u, o + y * u)
        d.rounded_rectangle([o, o, o + 32 * u, o + 32 * u], radius=8 * u, fill=BLUE)
        w = max(1, int(2.3 * u))
        def arc_corner(pts, r=2):
            # pts: start, corner, end; draw two segments with a round join
            (x0, y0), (xc, yc), (x1, y1) = pts
            d.line([P(x0, y0), P(xc, yc), P(x1, y1)], fill="white", width=w, joint="curve")
            for q in (P(x0, y0), P(x1, y1)):
                d.ellipse([q[0] - w / 2, q[1] - w / 2, q[0] + w / 2, q[1] + w / 2], fill="white")
        arc_corner([(8.5, 13.5), (8.5, 8.5), (13.5, 8.5)])
        arc_corner([(18.5, 8.5), (23.5, 8.5), (23.5, 13.5)])
        arc_corner([(8.5, 18.5), (8.5, 23.5), (13.5, 23.5)])
        arc_corner([(18.5, 23.5), (23.5, 23.5), (23.5, 18.5)])
        r = 3.3 * u; c = P(16, 16)
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=TEAL)
        return im.resize((size, size), Image.LANCZOS)

    mark(512).save(ROOT / "logo-512.png")
    ico_src = mark(256); ico_src.save(ROOT / "favicon.ico", sizes=[(32, 32), (48, 48)])
    # apple touch icon: opaque, mark fills with a margin on a blue field
    a = Image.new("RGB", (180, 180), BLUE)
    m = mark(132); a.paste(m, (24, 24), m)
    # blend: the tile colour equals the background, so only brackets and dot read
    a.save(ROOT / "apple-touch-icon.png")

    # social card
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    for i in range(H):  # subtle vertical gradient
        t = i / H; d.line([(0, i), (W, i)], fill=(int(10 + 8 * t), int(20 + 18 * t), int(28 + 26 * t)))
    # viewfinder illustration on the right
    ox, oy = 700, 90
    d.rounded_rectangle([ox, oy, ox + 440, oy + 450], radius=22, fill=(18, 35, 47), outline=(34, 56, 70), width=2)
    for k in range(1, 6):
        d.line([(ox, oy + 450 - k * 62), (ox + 440, oy + 450 - k * 62)], fill=(28, 48, 62), width=1)
    zone = [(ox + 40, oy + 250), (ox + 400, oy + 250), (ox + 420, oy + 420), (ox + 20, oy + 420)]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.polygon(zone, fill=(63, 216, 198, 40)); im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"))
    d = ImageDraw.Draw(im)
    for i in range(len(zone)):
        a0, b0 = zone[i], zone[(i + 1) % 4]
        for s in range(0, 100, 2):
            if (s // 1) % 4 < 2:
                t0 = s / 100; t1 = min(1, (s + 1) / 100)
                d.line([(a0[0] + (b0[0] - a0[0]) * t0, a0[1] + (b0[1] - a0[1]) * t0), (a0[0] + (b0[0] - a0[0]) * t1, a0[1] + (b0[1] - a0[1]) * t1)], fill=(63, 216, 198), width=3)
    for (px, py, hh, lab) in [(ox + 110, oy + 170, 150, "ID 1"), (ox + 250, oy + 210, 140, "ID 2"), (ox + 340, oy + 150, 120, "ID 3")]:
        d.ellipse([px - 16, py - hh + 12, px + 16, py - hh + 44], fill=(110, 130, 142))
        d.rounded_rectangle([px - 22, py - hh + 48, px + 22, py + 20], radius=14, fill=(110, 130, 142))
        d.rectangle([px - 40, py - hh, px + 40, py + 30], outline=(138, 184, 255), width=3)
        d.rectangle([px - 40, py - hh - 26, px + 22, py - hh], fill=(138, 184, 255))
        d.text((px - 34, py - hh - 24), lab, font=F("segoeuib.ttf", 18), fill=(8, 18, 26))
    # brand block
    m = mark(104); im.paste(m, (70, 78), m)
    d.text((196, 92), "Easiest", font=F("segoeuib.ttf", 58), fill=(234, 241, 245))
    wl = d.textlength("Easiest ", font=F("segoeuib.ttf", 58))
    d.text((196 + wl, 92), "Tech", font=F("segoeuib.ttf", 58), fill=(63, 216, 198))
    f1 = F("segoeuib.ttf", 54)
    lines = ["Computer vision and", "edge AI that runs on", "your own hardware."]
    for i, t in enumerate(lines): d.text((70, 235 + i * 68), t, font=f1, fill=(234, 241, 245))
    d.text((70, 470), "Fixed scope. Measured on your footage.", font=F("segoeui.ttf", 30), fill=(161, 179, 189))
    d.text((70, 548), "easiesttech.tech", font=F("segoeuib.ttf", 30), fill=(138, 184, 255))
    im.save(ROOT / "social-card.png", optimize=True)

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1d4ed8"/>'
           '<path d="M8.5 13.5v-3a2 2 0 0 1 2-2h3M18.5 8.5h3a2 2 0 0 1 2 2v3M8.5 18.5v3a2 2 0 0 0 2 2h3M18.5 23.5h3a2 2 0 0 0 2-2v-3" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'
           '<circle cx="16" cy="16" r="3.3" fill="#5eead4"/></svg>\n')
