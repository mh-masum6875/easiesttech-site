"""Checks: JSON-LD parses, internal links/anchors resolve, external links return 200, contrast ratios.
Usage: python tools/check_site.py [--external]"""
import re, sys, json, urllib.request, urllib.parse
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parent.parent

def files():
    return sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts and "tools" not in p.parts)

class P(HTMLParser):
    def __init__(s): super().__init__(); s.links = []; s.ids = set(); s.ld = []; s._ld = False; s.dup = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if "id" in a:
            if a["id"] in s.ids: s.dup.append(a["id"])
            s.ids.add(a["id"])
        if t == "a" and a.get("href"): s.links.append(a["href"])
        if t == "script" and a.get("type") == "application/ld+json": s._ld = True; s.ld.append("")
    def handle_data(s, d):
        if s._ld: s.ld[-1] += d
    def handle_endtag(s, t):
        if t == "script": s._ld = False

def target(path):
    p = ROOT / path.strip("/")
    if path == "/" or path == "": return ROOT / "index.html"
    if p.is_dir(): return p / "index.html"
    return p

def main():
    bad = 0; ext = {}; info = {}
    for f in files():
        p = P(); p.feed(f.read_text(encoding="utf-8")); info[f] = p
    for f, p in info.items():
        rel = f.relative_to(ROOT).as_posix()
        for j in p.ld:
            try: json.loads(j)
            except Exception as ex: print("BAD JSON-LD", rel, ex); bad += 1
        if p.dup: print("DUP IDS", rel, p.dup); bad += 1
        for h in p.links:
            if h.startswith(("mailto:", "tel:")): continue
            if h.startswith("http"): ext.setdefault(h, []).append(rel); continue
            u = urllib.parse.urlparse(h); t = target(u.path or "/")
            if not t.exists(): print("BROKEN", rel, h); bad += 1; continue
            if u.fragment and t.suffix == ".html":
                ids = info.get(t) and info[t].ids
                if ids is not None and u.fragment not in ids: print("MISSING ANCHOR", rel, h); bad += 1
    print("pages:", len(info), "external urls:", len(ext), "problems:", bad)
    if "--external" in sys.argv:
        for u in sorted(ext):
            try:
                r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 link-check"}), timeout=25)
                code = r.status
            except urllib.error.HTTPError as ex: code = ex.code
            except Exception as ex: code = str(ex)
            if code != 200: print("EXT", code, u, ext[u][:2])
        print("external done")

def lum(h):
    h = h.lstrip("#"); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)

def contrast():
    L = dict(bg="#ffffff", bg2="#f3f6f9", ink="#0e1c27", muted="#44555f", brand="#1d4ed8", accent="#0b6b63", btn="#1d4ed8", btnink="#ffffff", band="#0b1f2e", bandink="#eef4f8", bandmuted="#b4c5d0", bandlink="#7fe3d6", card="#ffffff")
    D = dict(bg="#0a141c", bg2="#0e1c27", ink="#eaf1f5", muted="#a1b3bd", brand="#8ab8ff", accent="#3fd8c6", btn="#8ab8ff", btnink="#08121a", band="#060d13", bandink="#eef4f8", bandmuted="#b4c5d0", bandlink="#7fe3d6", card="#12232f")
    pairs = [("ink", "bg"), ("ink", "bg2"), ("muted", "bg"), ("muted", "bg2"), ("muted", "card"), ("brand", "bg"), ("brand", "bg2"), ("brand", "card"), ("accent", "bg"), ("accent", "bg2"), ("accent", "card"), ("btnink", "btn"), ("bandink", "band"), ("bandmuted", "band"), ("bandlink", "band")]
    worst = 99
    for name, T in (("light", L), ("dark", D)):
        for a, b in pairs:
            c = cr(T[a], T[b]); worst = min(worst, c)
            print("%-5s %-9s on %-5s %.2f %s" % (name, a, b, c, "" if c >= 4.5 else "  <-- below 4.5"))
    print("worst", round(worst, 2))
    print("button on band: #06201c on #5eead4 = %.2f" % cr("#06201c", "#5eead4"))

if __name__ == "__main__":
    contrast() if "--contrast" in sys.argv else main()
