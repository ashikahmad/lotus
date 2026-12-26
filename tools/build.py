#!/usr/bin/env python3
"""Builds the static site from tools/laws.py.  Run from the repo root:  python3 tools/build.py"""
import hashlib, html, json, os, sys
from urllib.parse import quote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from laws import LAWS, CATEGORIES
from illustrations import CA

SITE_NAME = "LOTUS"
SUBTITLE = "Laws of the Universe"
REPO_URL = "https://github.com/ashikahmad/lotus"         # source, stars and contribution issues
BASE_URL = "https://ashikahmad.github.io/lotus"      # where the site is published (used for share links and previews)
BASE_PATH = "/lotus/"                                # same, as a path (used by the 404 page)
e = html.escape

def _v(rel):
    """Short content hash, appended to asset URLs so a new deploy is never served from a stale cache."""
    return hashlib.sha1(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]
V = {k: _v(f"assets/{k}") for k in ("style.css", "app.js", "transitions.js")}

ICON = {
    "time":   '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "think":  '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
    "people": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M15 14c3 0 6 2 6 5"/>',
    "luck":   '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M9 9h.01M15 15h.01M15 9h.01M9 15h.01"/>',
    "lotus":  '<path d="M12 20c-3-3-3-8 0-13 3 5 3 10 0 13zM12 20c-4 0-8-3-9-8 4 0 7 2 9 8zM12 20c4 0 8-3 9-8-4 0-7 2-9 8z"/>',
    "star":   '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    "bulb":   '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "check":  '<path d="M4 12.5l5 5L20 6.5"/>',
    "github": '<path class="fill" d="M10.226 17.284c-2.965-.36-5.054-2.493-5.054-5.256 0-1.123.404-2.336 1.078-3.144-.292-.741-.247-2.314.09-2.965.898-.112 2.111.36 2.83 1.01.853-.269 1.752-.404 2.853-.404 1.1 0 1.999.135 2.807.382.696-.629 1.932-1.1 2.83-.988.315.606.36 2.179.067 2.942.72.854 1.101 2 1.101 3.167 0 2.763-2.089 4.852-5.098 5.234.763.494 1.28 1.572 1.28 2.807v2.336c0 .674.561 1.056 1.235.786 4.066-1.55 7.255-5.615 7.255-10.646C23.5 6.188 18.334 1 11.978 1 5.62 1 .5 6.188.5 12.545c0 4.986 3.167 9.12 7.435 10.669.606.225 1.19-.18 1.19-.786V20.63a2.9 2.9 0 0 1-1.078.224c-1.483 0-2.359-.808-2.987-2.313-.247-.607-.517-.966-1.034-1.033-.27-.023-.359-.135-.359-.27 0-.27.45-.471.898-.471.652 0 1.213.404 1.797 1.235.45.651.921.943 1.483.943.561 0 .92-.202 1.437-.719.382-.381.674-.718.944-.943"/>',  # mark-github-24 from GitHub's Octicons (@primer/octicons, MIT)
    "share":  '<path d="M12 3v12M7.5 7.5L12 3l4.5 4.5M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/>',
}
def icon(k, cls="ci", label=None):
    a = f'role="img" aria-label="{e(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 24 24" {a}>{ICON[k]}</svg>'

COVER_ART = '<circle class="halo" cx="80" cy="80" r="76"></circle><g class="ca"><path d="M83.1 72.6L77.0 50.6L89.9 30.0L100.7 30.1Z" style="fill:#E9785A;stroke:none"></path><path d="M83.1 72.6L102.9 61.3L108.4 37.6L100.7 30.1Z" style="fill:#CF5C3C;stroke:none"></path><path d="M83.1 72.6L77.0 50.6L89.9 30.0L100.7 30.1L108.4 37.6L102.9 61.3Z" style="fill:none"></path><path d="M87.4 76.9L98.7 57.1L122.4 51.6L129.9 59.3Z" style="fill:#E9785A;stroke:none"></path><path d="M87.4 76.9L109.4 83.0L130.0 70.1L129.9 59.3Z" style="fill:#CF5C3C;stroke:none"></path><path d="M87.4 76.9L98.7 57.1L122.4 51.6L129.9 59.3L130.0 70.1L109.4 83.0Z" style="fill:none"></path><path d="M87.4 83.1L109.4 77.0L130.0 89.9L129.9 100.7Z" style="fill:#E9785A;stroke:none"></path><path d="M87.4 83.1L98.7 102.9L122.4 108.4L129.9 100.7Z" style="fill:#CF5C3C;stroke:none"></path><path d="M87.4 83.1L109.4 77.0L130.0 89.9L129.9 100.7L122.4 108.4L98.7 102.9Z" style="fill:none"></path><path d="M83.1 87.4L102.9 98.7L108.4 122.4L100.7 129.9Z" style="fill:#E9785A;stroke:none"></path><path d="M83.1 87.4L77.0 109.4L89.9 130.0L100.7 129.9Z" style="fill:#CF5C3C;stroke:none"></path><path d="M83.1 87.4L102.9 98.7L108.4 122.4L100.7 129.9L89.9 130.0L77.0 109.4Z" style="fill:none"></path><path d="M76.9 87.4L83.0 109.4L70.1 130.0L59.3 129.9Z" style="fill:#E9785A;stroke:none"></path><path d="M76.9 87.4L57.1 98.7L51.6 122.4L59.3 129.9Z" style="fill:#CF5C3C;stroke:none"></path><path d="M76.9 87.4L83.0 109.4L70.1 130.0L59.3 129.9L51.6 122.4L57.1 98.7Z" style="fill:none"></path><path d="M72.6 83.1L61.3 102.9L37.6 108.4L30.1 100.7Z" style="fill:#E9785A;stroke:none"></path><path d="M72.6 83.1L50.6 77.0L30.0 89.9L30.1 100.7Z" style="fill:#CF5C3C;stroke:none"></path><path d="M72.6 83.1L61.3 102.9L37.6 108.4L30.1 100.7L30.0 89.9L50.6 77.0Z" style="fill:none"></path><path d="M72.6 76.9L50.6 83.0L30.0 70.1L30.1 59.3Z" style="fill:#E9785A;stroke:none"></path><path d="M72.6 76.9L61.3 57.1L37.6 51.6L30.1 59.3Z" style="fill:#CF5C3C;stroke:none"></path><path d="M72.6 76.9L50.6 83.0L30.0 70.1L30.1 59.3L37.6 51.6L61.3 57.1Z" style="fill:none"></path><path d="M76.9 72.6L57.1 61.3L51.6 37.6L59.3 30.1Z" style="fill:#E9785A;stroke:none"></path><path d="M76.9 72.6L83.0 50.6L70.1 30.0L59.3 30.1Z" style="fill:#CF5C3C;stroke:none"></path><path d="M76.9 72.6L57.1 61.3L51.6 37.6L59.3 30.1L70.1 30.0L83.0 50.6Z" style="fill:none"></path><path d="M80.0 66.0L68.0 44.0L80.0 16.0Z" style="fill:#F4C542;stroke:none"></path><path d="M80.0 66.0L92.0 44.0L80.0 16.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M80.0 66.0L68.0 44.0L80.0 16.0L92.0 44.0Z" style="fill:none"></path><path d="M80.0 64.0L80.0 20.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M89.9 70.1L97.0 46.1L125.3 34.7Z" style="fill:#F4C542;stroke:none"></path><path d="M89.9 70.1L113.9 63.0L125.3 34.7Z" style="fill:#DDA22B;stroke:none"></path><path d="M89.9 70.1L97.0 46.1L125.3 34.7L113.9 63.0Z" style="fill:none"></path><path d="M91.3 68.7L122.4 37.6" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M94.0 80.0L116.0 68.0L144.0 80.0Z" style="fill:#F4C542;stroke:none"></path><path d="M94.0 80.0L116.0 92.0L144.0 80.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M94.0 80.0L116.0 68.0L144.0 80.0L116.0 92.0Z" style="fill:none"></path><path d="M96.0 80.0L140.0 80.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M89.9 89.9L113.9 97.0L125.3 125.3Z" style="fill:#F4C542;stroke:none"></path><path d="M89.9 89.9L97.0 113.9L125.3 125.3Z" style="fill:#DDA22B;stroke:none"></path><path d="M89.9 89.9L113.9 97.0L125.3 125.3L97.0 113.9Z" style="fill:none"></path><path d="M91.3 91.3L122.4 122.4" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M80.0 94.0L92.0 116.0L80.0 144.0Z" style="fill:#F4C542;stroke:none"></path><path d="M80.0 94.0L68.0 116.0L80.0 144.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M80.0 94.0L92.0 116.0L80.0 144.0L68.0 116.0Z" style="fill:none"></path><path d="M80.0 96.0L80.0 140.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M70.1 89.9L63.0 113.9L34.7 125.3Z" style="fill:#F4C542;stroke:none"></path><path d="M70.1 89.9L46.1 97.0L34.7 125.3Z" style="fill:#DDA22B;stroke:none"></path><path d="M70.1 89.9L63.0 113.9L34.7 125.3L46.1 97.0Z" style="fill:none"></path><path d="M68.7 91.3L37.6 122.4" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M66.0 80.0L44.0 92.0L16.0 80.0Z" style="fill:#F4C542;stroke:none"></path><path d="M66.0 80.0L44.0 68.0L16.0 80.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M66.0 80.0L44.0 92.0L16.0 80.0L44.0 68.0Z" style="fill:none"></path><path d="M64.0 80.0L20.0 80.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M70.1 70.1L46.1 63.0L34.7 34.7Z" style="fill:#F4C542;stroke:none"></path><path d="M70.1 70.1L63.0 46.1L34.7 34.7Z" style="fill:#DDA22B;stroke:none"></path><path d="M70.1 70.1L46.1 63.0L34.7 34.7L63.0 46.1Z" style="fill:none"></path><path d="M68.7 68.7L37.6 37.6" style="stroke-width:1.2;stroke-opacity:.5"></path><path class="w" d="M95.7 86.5L86.5 95.7L73.5 95.7L64.3 86.5L64.3 73.5L73.5 64.3L86.5 64.3L95.7 73.5Z"></path><path class="co" d="M88.0 80.0L85.7 85.7L80.0 88.0L74.3 85.7L72.0 80.0L74.3 74.3L80.0 72.0L85.7 74.3Z"></path></g>'

COVER = {"slug": "about", "name": "About LOTUS", "color": "#1E2A36"}

def art(law):
    return CA[law["n"]].replace("occ-yarn", f"occ-{law['slug']}")

# Header ornament: both lines and the diamond in one drawing with one stroke, so they share a weight and scale with the card.
# Ornament separator: line, open diamond, and two dots fading each end (same colour and weight as the line).
# One drawn arrow for every control (Details, All cards, Previous/Next, links), so they all match.
ARROW_R = '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9.5M8.5 4 12.5 8l-4 4"/></svg>'
ARROW_L = '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3.5M7.5 4 3.5 8l4 4"/></svg>'

THEME_SVG = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg><svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'

ORN = ('<svg class="c-orn" viewBox="0 0 200 8" aria-hidden="true">'
       '<path d="M10 4H93M107 4H190M100 1L103 4L100 7L97 4Z"/>'
       '<circle cx="1.5" cy="4" r=".8"/><circle cx="5.5" cy="4" r=".8"/>'
       '<circle cx="194.5" cy="4" r=".8"/><circle cx="198.5" cy="4" r=".8"/></svg>')

def TURN(law):
    """06, 08 and 09 read as other numbers upside down (the back's lower corner is turned), so they're underlined."""
    return " u" if law["n"] in (6, 8, 9) else ""

def num(n): return f"{n:02d}"
def law_url(law): return f"{BASE_URL}/laws/{law['slug']}/"

def share_button(title, text, url, label="Share", cls="btn btn--ghost btn--sm", icon_only=False):
    named = f' aria-label="{e(label)}" title="{e(label)}"' if icon_only else ""
    return (f'<button class="{cls}" type="button" data-share data-share-title="{e(title)}" '
            f'data-share-text="{e(text)}" data-share-url="{e(url)}"{named}>{icon("share")}'
            f'{"" if icon_only else f"<span>{e(label)}</span>"}</button>')

# ---------- card faces ----------
def card_front(law, href=None, flip_back=False):
    c = CATEGORIES[law["cat"]]
    more = (f'<a class="c-more" href="{href}" data-vt-card>Details{ARROW_R}</a>' if href else "")
    back_btn = (f'<button class="c-turn" type="button" data-turn aria-label="Turn {e(law["name"])} face down">'
                '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg></button>' if flip_back else "")
    return f'''<div class="card card--front" style="--c:{c['color']}">
  <div class="c-box c-head">
  <div class="c-top"><span class="c-num{TURN(law)}">{num(law['n'])}</span><span class="c-ttl">{e(law['name'])}</span>{icon(law['cat'], label=c['name'])}</div>{ORN}
  <p class="c-law">{e(law['card_law'])}</p>
  </div>
  <svg class="c-art" viewBox="0 0 160 160" aria-hidden="true">{art(law)}</svg>
  <div class="c-box c-foot"><p>{e(law['short'])}</p>{more}</div>{back_btn}
</div>'''

def card_back(law):
    c = CATEGORIES[law["cat"]]
    return f'''<div class="card card--back" style="--c:{c['color']}">
  <div class="c-corner"><span{' class="u"' if TURN(law) else ''}>{num(law['n'])}</span>{icon(law['cat'])}</div>
  <svg class="c-icon" viewBox="0 0 160 160" aria-hidden="true">{art(law)}</svg>
  <span class="c-name">{e(law['name'])}</span>
  <div class="c-corner c-corner--b"><span{' class="u"' if TURN(law) else ''}>{num(law['n'])}</span>{icon(law['cat'])}</div>
</div>'''

def cover_card(href=None, flip_back=False):
    chips = "".join(f'<span class="c-chip" style="--c:{CATEGORIES[k]["color"]}">{icon(k)}</span>' for k in CATEGORIES)
    more = (f'<a class="c-more" href="{href}" data-vt-card>About{ARROW_R}</a>' if href else "")
    back_btn = ('<button class="c-turn" type="button" data-turn aria-label="Turn the cover face down">'
                '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg></button>' if flip_back else "")
    foot = (f'<div class="c-box c-foot"><p>Fifteen laws in four suits, and the story behind each.</p>{more}</div>' if href else
            f'<div class="c-box c-foot c-foot--stack"><p>15 laws · 4 suits</p><div class="c-chips">{chips}</div></div>')
    return f'''<div class="card card--front card--cover" style="--c:{COVER['color']}">
  <div class="c-box c-head">
  <div class="c-top"><span class="c-num"></span><span class="c-ttl">Laws of the Universe</span>{icon('lotus')}</div>{ORN}
  <p class="c-law c-law--lotus">LOTUS</p>
  </div>
  <svg class="c-art" viewBox="0 0 160 160" aria-hidden="true">{COVER_ART}</svg>
  {foot}{back_btn}
</div>'''

def cover_back():
    return f'''<div class="card card--back card--cover" style="--c:{COVER['color']}">
  <div class="c-corner"><span></span>{icon('lotus')}</div>
  <svg class="c-icon" viewBox="0 0 160 160" aria-hidden="true">{COVER_ART}</svg>
  <span class="c-name">LOTUS</span>
  <div class="c-corner c-corner--b"><span></span>{icon('lotus')}</div>
</div>'''

# ---------- print versions ----------
def qr_svg(url, label):
    try:
        import qrcode
    except ImportError:
        sys.exit("The print page needs the qrcode package:  pip install qrcode")
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg class="c-qr" viewBox="-1 -1 {n+2} {n+2}" role="img" aria-label="QR code: {e(label)} page">'
            f'<rect x="-1" y="-1" width="{n+2}" height="{n+2}" fill="#fff"/><path fill="#1B1B1B" d="{d}"/></svg>')

def card_front_print(law):
    c = CATEGORIES[law["cat"]]
    return f'''<div class="card card--front card--print" style="--c:{c['color']}">
  <div class="c-box c-head">
  <div class="c-top"><span class="c-num{TURN(law)}">{num(law['n'])}</span><span class="c-ttl">{e(law['name'])}</span>{icon(law['cat'])}</div>{ORN}
  <p class="c-law">{e(law['card_law'])}</p>
  </div>
  <svg class="c-art" viewBox="0 0 160 160" aria-hidden="true">{art(law)}</svg>
  <div class="c-box c-foot"><p>{e(law['short'])}</p>{qr_svg(f"{BASE_URL}/{law['n']}/", law['name'])}</div>
</div>'''

def print_faces():
    """Front and back of every card, in deck order: the cover first, then the 15 laws."""
    faces = [("00-cover", cover_card().replace('class="card ', 'class="card card--print ', 1), cover_back().replace('class="card ', 'class="card card--print ', 1))]
    for l in LAWS:
        faces.append((f"{l['n']:02d}-{l['slug']}", card_front_print(l), card_back(l).replace('class="card ', 'class="card card--print ', 1)))
    return faces

def print_sheets():
    """Sheets of 3×3 cards: front sheet, then its back sheet with each row mirrored (flip on the long edge)."""
    faces = print_faces(); out = []
    for start in range(0, len(faces), 9):
        chunk = faces[start:start + 9] + [None] * (9 - len(faces[start:start + 9]))
        fronts = [f[1] if f else "" for f in chunk]
        backs = []
        for r in range(3):
            row = chunk[r * 3:r * 3 + 3]
            backs += [f[2] if f else "" for f in reversed(row)]
        out.append(("Fronts", fronts)); out.append(("Backs", backs))
    marks = "".join(f'<i class="mk mk-v" style="--i:{i}"></i>' for i in range(4)) + "".join(f'<i class="mk mk-h" style="--i:{i}"></i>' for i in range(4))
    html_out = []
    for k, (side, cells) in enumerate(out, 1):
        cells_html = "".join(f'<div class="cell">{c}</div>' for c in cells)
        html_out.append(f'<section class="sheet" aria-label="Sheet {k} of {len(out)}: {side.lower()}"><div class="sheet-grid">{cells_html}</div>{marks}'
                        f'<p class="sheet-label">LOTUS · sheet {k} of {len(out)} · {side.lower()}{" · flip on the long edge" if side == "Backs" else ""}</p></section>')
    return "".join(html_out)

# ---------- page shell ----------
def page(title, desc, body, depth, body_class="", path="", og_image="og/home.jpg", share=None, absolute=False):
    up = BASE_PATH if absolute else "../" * depth
    url = f"{BASE_URL}/{path}"
    img = f"{BASE_URL}/assets/{og_image}"
    share = share or (title, desc, url)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#F4F1EA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121A23" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME} · {SUBTITLE}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/fonts/literata.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css?v={V["style.css"]}">
<link rel="expect" href="#main" blocking="render">
<script src="{up}assets/transitions.js?v={V["transitions.js"]}"></script>
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <a class="brand" href="{up}index.html">{icon('lotus', 'brand-mark')}<span class="brand-name">{SITE_NAME}</span><span class="brand-sub">{SUBTITLE}</span></a>
  <nav class="site-nav" aria-label="Site">
    <div class="nav-links" id="nav-links"><a href="{up}index.html#deck">The deck</a><a href="{up}about/index.html">About</a><a href="{up}print/index.html">Print</a>
      <span class="nav-sep" role="separator"></span>
      <button class="nav-act theme-toggle" type="button" data-theme-toggle>{THEME_SVG}<span data-theme-label>Dark theme</span></button>
      <a class="nav-act" href="{REPO_URL}">{icon("github")}<span>GitHub</span></a>
      {share_button(share[0], share[1], share[2], "Share", "nav-act")}</div>
    <button class="icon-btn theme-toggle" type="button" data-theme-toggle aria-label="Switch to dark theme" title="Switch to dark theme">{THEME_SVG}</button>
    <a class="icon-btn nav-gh" href="{REPO_URL}" aria-label="LOTUS on GitHub" title="LOTUS on GitHub">{icon("github")}</a>
    {share_button(share[0], share[1], share[2], "Share", "icon-btn nav-share", icon_only=True)}
    <button class="icon-btn nav-menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-links" data-nav-menu><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-bars" d="M4 7h16M4 12h16M4 17h16"/><path class="i-x" d="M6 6l12 12M18 6L6 18"/></svg></button></nav>
</header>
{body}
<footer class="site-foot">
  <p><strong>{SITE_NAME}</strong> · {SUBTITLE}. A field deck of 15 laws, razors and principles in 4 suits.</p>
  <p>Illustrations and text made for this deck. Sources are listed on each card’s page. <a href="{up}print/index.html">Print the deck</a>.</p>
  <p>The deck is open source. <a href="{REPO_URL}">Star it on GitHub</a>, <a href="{REPO_URL}/issues/new?template=suggest-a-law.yml">suggest a law</a> or <a href="{REPO_URL}/issues/new?template=fix-a-fact.yml">fix a fact</a>.</p>
</footer>
<div class="share-menu" id="share-menu" role="dialog" aria-modal="false" aria-labelledby="share-title" hidden>
  <p class="share-title" id="share-title">Share</p>
  <div class="share-list">
    <button type="button" data-share-copy><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h8"/></svg><span>Copy link</span></button>
    <a data-share-to="whatsapp" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/></svg><span>WhatsApp</span></a>
    <a data-share-to="x" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4l16 16M20 4L4 20"/></svg><span>X</span></a>
    <a data-share-to="facebook" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3h-2a4 4 0 0 0-4 4v3H7v4h2v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/></svg><span>Facebook</span></a>
    <a data-share-to="linkedin" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 11v6M8 7.5v.01M12 17v-6M12 13.5c0-1.5 1-2.5 2.5-2.5S17 12 17 13.5V17"/></svg><span>LinkedIn</span></a>
    <a data-share-to="email"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg><span>Email</span></a>
  </div>
  <p class="share-url" data-share-url-text></p>
</div>
<p class="toast" role="status" aria-live="polite" data-toast hidden></p>
<script src="{up}assets/app.js?v={V["app.js"]}" defer></script>
</body>
</html>
'''

# ---------- index ----------
def build_index():
    counts = {k: sum(1 for l in LAWS if l["cat"] == k) for k in CATEGORIES}
    chips = ['<button class="chip is-on" type="button" data-filter="all" aria-pressed="true">All <span>16</span></button>']
    for k, c in CATEGORIES.items():
        chips.append(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false" style="--c:{c["color"]}">{icon(k)}{e(c["name"])} <span>{counts[k]}</span></button>')
    items = []
    for law in LAWS:
        href = f'laws/{law["slug"]}/index.html'
        items.append(f'''<li class="deck-item" id="card-{law['slug']}" data-slug="{law['slug']}" data-cat="{law['cat']}" data-name="{e(law['name'])}">
  <div class="flip">
    <div class="flip-inner">
      <button class="face face--back flip-btn" type="button" aria-label="Turn over card {law['n']}: {e(law['name'])}">{card_back(law)}</button>
      <div class="face face--front" inert>{card_front(law, href=href, flip_back=True)}</div>
    </div>
  </div>
</li>''')
    items.append(f'''<li class="deck-item deck-item--cover" id="card-about" data-slug="about" data-cat="cover" data-name="The cover card">
  <div class="flip">
    <div class="flip-inner">
      <button class="face face--back flip-btn" type="button" aria-label="Turn over the cover card">{cover_back()}</button>
      <div class="face face--front" inert>{cover_card(href="about/index.html", flip_back=True)}</div>
    </div>
  </div>
</li>''')
    site_text = "LOTUS — 15 laws that quietly run your life, as an illustrated card deck."
    body = f'''<main id="main">
<section class="hero">
  <div class="hero-copy">
    <h1>LOTUS<span>Laws of the <em>Universe</em></span></h1>
    <p class="lede">Fifteen rules that quietly run your life, from Murphy’s toast to Brooks’s overcrowded pot. Turn a card over to meet the law, then open it for the story behind it.</p>
    <div class="hero-cta">
      <a class="btn btn--dark" href="#deck">Browse the deck</a>
      {share_button(f"{SITE_NAME} — {SUBTITLE}", site_text, BASE_URL + "/", "Share the deck", "btn btn--ghost")}
    </div>
    <ul class="legend" aria-label="Suits">
      {''.join(f'<li style="--c:{c["color"]}">{icon(k)}<span>{e(c["name"])}</span></li>' for k, c in CATEGORIES.items())}
    </ul>
  </div>
  <a class="hero-fan" href="about/index.html" data-vt-card aria-label="About LOTUS">
    <div class="fan-card fan-card--3" aria-hidden="true">{card_back(LAWS[8])}</div>
    <div class="fan-card fan-card--2" aria-hidden="true">{card_back(LAWS[4])}</div>
    <div class="fan-card fan-card--1" data-vt-source aria-hidden="true">{cover_card()}</div>
  </a>
</section>

<section class="deck" id="deck" aria-labelledby="deck-title">
  <div class="deck-head">
    <div>
      <h2 id="deck-title">The deck</h2>
      <p>Tap a card to turn it over. Tap <strong>Details</strong> for the full story.</p>
    </div>
    <div class="deck-tools">
      <button class="btn btn--ghost btn--sm" type="button" data-flip-all aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg><span>Flip all</span></button>
      <button class="btn btn--ghost btn--sm" type="button" data-shuffle><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h3c5 0 5 10 10 10h3M4 17h3c2 0 3-1.5 4-3.5M14 9.5c1-2 2-2.5 3-2.5h3M18 4l3 3-3 3M18 14l3 3-3 3"/></svg><span>Shuffle</span></button>
    </div>
  </div>
  <div class="chips" role="group" aria-label="Filter by suit">{''.join(chips)}</div>
  <p class="sr-only" aria-live="polite" data-status></p>
  <ol class="deck-grid">
{chr(10).join(items)}
  </ol>
</section>

<section class="play" id="play" aria-labelledby="play-title">
  <h2 id="play-title">Ways to play</h2>
  <div class="play-grid">
{PLAY_HTML}
  </div>
</section>
</main>
<div class="stage" data-stage hidden>
  <button class="stage-dim" type="button" data-stage-close tabindex="-1" aria-label="Close the card"></button>
  <div class="stage-card" role="dialog" aria-modal="true" aria-label="Card"></div>
  <button class="stage-close" type="button" data-stage-close aria-label="Close the card"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>'''
    return page(f"{SITE_NAME} — {SUBTITLE}", "Fifteen laws, razors and principles that quietly run your life, as an illustrated card deck.",
                body, 0, "home", path="", og_image="og/home.jpg", share=(f"{SITE_NAME} — {SUBTITLE}", site_text, BASE_URL + "/"))

PLAY = [("Daily draw", "Pull one card each morning and watch for that law during the day. You’ll be surprised how often it shows up."),
        ("Decision deck", "Stuck on a choice? Draw three cards and ask what each law says about it."),
        ("Name the law", "One person describes a situation from real life; everyone races to name the law behind it.")]
PLAY_HTML = "\n".join(f'    <article><span class="play-n">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for i, (t, d) in enumerate(PLAY, 1))

# ---------- shared layout for law pages and the About page ----------
def pager(prev, nxt, up="../../"):
    """Previous/next links; `up` is the path from the page back to the site root."""
    def link(item, label, cls):
        if item is COVER:
            return (f'<a class="pager-link {cls}" href="{up}about/index.html" style="--c:{COVER["color"]}">'
                    f'<span class="pager-dir">{label}</span><span class="pager-name">{icon("lotus")} About LOTUS</span></a>')
        return (f'<a class="pager-link {cls}" href="{up}laws/{item["slug"]}/index.html" style="--c:{CATEGORIES[item["cat"]]["color"]}">'
                f'<span class="pager-dir">{label}</span><span class="pager-name"><b>{num(item["n"])}</b> {e(item["name"])}</span></a>')
    return f'<nav class="pager" aria-label="Other cards">{link(prev, ARROW_L + "Previous", "pager-prev")}{link(nxt, "Next" + ARROW_R, "pager-next")}</nav>'

def build_detail(i):
    law = LAWS[i]; c = CATEGORIES[law["cat"]]
    prev = LAWS[i - 1] if i > 0 else COVER
    nxt = LAWS[i + 1] if i < len(LAWS) - 1 else COVER
    related = [l for l in LAWS if l["cat"] == law["cat"] and l is not law]
    paras = lambda ps: "".join(f"<p>{e(p)}</p>" for p in ps)
    sources = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for t, u in law["sources"])
    rel = "".join(f'<li><a href="../{l["slug"]}/index.html" style="--c:{c["color"]}"><span>{num(l["n"])}</span>{e(l["name"])}</a></li>' for l in related)
    share_text = f"{law['name']}: “{law['law']}” — from LOTUS, Laws of the Universe"
    body = f'''<main id="main" class="law" style="--c:{c['color']}">
<section class="law-hero">
  <div class="law-hero-inner">
    <div class="law-card">
      <div class="flip flip--solo">
        <div class="flip-inner">
          <div class="face face--front">{card_front(law)}</div>
        </div>
      </div>
    </div>
    <div class="law-head">
      <a class="back" href="../../index.html#card-{law['slug']}" data-back>{ARROW_L}All cards</a>
      <h1>{e(law['name'])}</h1>
      <blockquote class="law-quote"><p>“{e(law['law'])}”</p></blockquote>
      <div class="law-actions">{share_button(law['name'], share_text, law_url(law), "Share this law", "btn btn--light")}</div>
    </div>
  </div>
</section>

<div class="law-body">
  <article class="law-article">
    <section><h2>In plain words</h2>{paras(law['explain'])}</section>
    <section><h2>Where it comes from</h2>{paras(law['history'])}</section>
    <section class="use"><h2>Use it when…</h2><ul>{"".join(f"<li>{e(u)}</li>" for u in law['use'])}</ul></section>
  </article>
  <aside class="law-aside">
    <div class="panel"><h2>Original source</h2><p class="original">{e(law['original'])}</p>
      <h2 class="panel-sub">Read more</h2><ul class="sources">{sources}</ul></div>
    <div class="panel"><h2>More from the {e(c['name'])} suit</h2><ul class="related">{rel}</ul></div>
  </aside>
</div>

{pager(prev, nxt)}
</main>'''
    return page(f"{law['name']} — {SITE_NAME}", f"{law['law']} {law['short']}", body, 2, "detail",
                path=f"laws/{law['slug']}/", og_image=f"og/{law['slug']}.jpg", share=(law['name'], share_text, law_url(law)))

def build_about():
    suits = []
    for k, c in CATEGORIES.items():
        ls = "".join(f'<li><a href="../laws/{l["slug"]}/index.html" style="--c:{c["color"]}"><span>{num(l["n"])}</span>{e(l["name"])}</a></li>'
                     for l in LAWS if l["cat"] == k)
        suits.append(f'<div class="suit" style="--c:{c["color"]}"><h3>{icon(k)}{e(c["name"])}</h3><ul class="related">{ls}</ul></div>')
    play = "".join(f"<li><strong>{e(t)}.</strong> {e(d)}</li>" for t, d in PLAY)
    share_text = "LOTUS — 15 laws that quietly run your life, as an illustrated card deck."
    body = f'''<main id="main" class="law about" style="--c:{COVER['color']}">
<section class="law-hero">
  <div class="law-hero-inner">
    <div class="law-card">
      <div class="flip flip--solo">
        <div class="flip-inner">
          <div class="face face--front">{cover_card()}</div>
        </div>
      </div>
    </div>
    <div class="law-head">
      <a class="back" href="../index.html#card-about" data-back>{ARROW_L}All cards</a>
      <h1>About LOTUS</h1>
      <blockquote class="law-quote"><p>Fifteen laws, razors and principles that quietly run your life, in four suits.</p></blockquote>
      <div class="law-actions">{share_button(f"{SITE_NAME} — {SUBTITLE}", share_text, BASE_URL + "/", "Share the deck", "btn btn--light")}</div>
    </div>
  </div>
</section>

<div class="law-body">
  <article class="law-article">
    <section><h2>What this is</h2>
      <p>LOTUS stands for <em>Laws of the Universe</em>. It’s a deck of fifteen short, well-known rules of thumb about time, thinking, people and luck: the kind you nod at in a meeting and then forget.</p>
      <p>Each card is meant to be held. The back shows only the law’s name and picture, so you can test whether you remember it. The front gives the law itself and a one-line takeaway, and its QR code opens the card’s page here for the full story.</p></section>
    <section><h2>The four suits</h2><div class="suits">{"".join(suits)}</div></section>
    <section class="use"><h2>Ways to play</h2><ul>{play}</ul></section>
  </article>
  <aside class="law-aside">
    <div class="panel"><h2>The printed deck</h2><p class="original">16 poker-size cards (63 × 88 mm): this cover plus 15 laws. Every QR code points to a short link such as <code>/lotus/1/</code>, which opens that card’s page.</p><p class="original" style="margin-top:12px"><a class="arrow-link" href="../print/index.html">Print it yourself{ARROW_R}</a></p></div>
    <div class="panel"><h2>Help improve the deck</h2><p class="original">The deck stays at sixteen cards, so a new law replaces an old one. Facts and sources can always get better.</p>
      <ul class="help-links">
        <li><a href="{REPO_URL}">{icon("star")}<span>Star on GitHub</span><b class="stars" data-stars hidden></b></a></li>
        <li><a href="{REPO_URL}/issues/new?template=suggest-a-law.yml">{icon("bulb")}<span>Suggest a law</span></a></li>
        <li><a href="{REPO_URL}/issues/new?template=fix-a-fact.yml">{icon("check")}<span>Fix a fact or source</span></a></li>
      </ul>
      <p class="original help-note"><a class="arrow-link" href="{REPO_URL}/blob/main/CONTRIBUTING.md">How suggestions are chosen{ARROW_R}</a></p></div>
    <div class="panel"><h2>Start reading</h2><ul class="related"><li><a href="../laws/murphys-law/index.html" style="--c:{CATEGORIES['luck']['color']}"><span>01</span>Murphy’s Law</a></li></ul></div>
  </aside>
</div>

{pager(LAWS[-1], LAWS[0], up="../")}
</main>'''
    return page(f"About — {SITE_NAME}", "What LOTUS is, its four suits, and ways to play with the deck.", body, 1, "detail about-page",
                path="about/", og_image="og/home.jpg", share=(f"{SITE_NAME} — {SUBTITLE}", share_text, BASE_URL + "/"))

def build_print():
    def size(rel):
        p = os.path.join(ROOT, rel)
        return f" · {os.path.getsize(p) / 1048576:.1f} MB" if os.path.exists(p) else ""
    dl = [("assets/print/lotus-a4.pdf", "A4 PDF", "For home printing on A4 paper. 4 pages: fronts and backs of 16 cards, with crop marks."),
          ("assets/print/lotus-letter.pdf", "US Letter PDF", "The same sheets laid out for US Letter paper."),
          ("assets/print/lotus-print-shop.zip", "Print-shop pack (ZIP)", "All 32 card faces as 300 dpi PNG images with 3 mm bleed, for print-on-demand services.")]
    cards = "".join(f'<a class="dl" href="../{path}" download><span class="dl-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg></span>'
                    f'<span class="dl-txt"><strong>{e(t)}</strong><span>{e(d)}{size(path)}</span></span></a>' for path, t, d in dl)
    body = f'''<main id="main" class="print-page">
<section class="print-hero">
  <h1>Print the deck</h1>
  <p class="lede">All 16 cards, the cover and 15 laws, ready to print at home or order from a print shop. The QR codes on the fronts open each card’s page on this site.</p>
  <div class="dl-list">{cards}</div>
</section>

<section class="print-how" aria-labelledby="how-title">
  <div class="how-steps">
    <h2 id="how-title">Printing at home</h2>
    <ol>
      <li><strong>Use thick paper.</strong> 250–300 gsm card stock feels like a real deck. Ordinary paper works for a test run.</li>
      <li><strong>Print double-sided, flipping on the long edge,</strong> at <strong>100% / actual size</strong>. “Fit to page” shrinks the cards.</li>
      <li><strong>Check one sheet first.</strong> Hold it to the light: fronts and backs should line up. If your printer shifts them, print fronts and backs separately and feed the paper back in.</li>
      <li><strong>Cut along the crop marks.</strong> A paper trimmer gives the straightest edges; a corner rounder makes them feel finished.</li>
    </ol>
  </div>
  <aside class="panel how-spec">
    <h2>Card size</h2>
    <p class="original">63 × 88 mm (poker size). Nine cards per sheet; 16 cards fit on 2 sheets, front and back.</p>
    <h2 class="panel-sub">For print shops</h2>
    <p class="original">Each image is 69 × 94 mm including 3 mm bleed on every side. Keep text inside 4 mm of the trim. Name the files by card number to keep fronts and backs paired.</p>
  </aside>
</section>

<section class="print-preview" aria-labelledby="pv-title">
  <div class="pv-head">
    <h2 id="pv-title">Preview the sheets</h2>
    <div class="pv-tools">
      <div class="seg" role="group" aria-label="Paper size">
        <button type="button" data-paper="a4" aria-pressed="true">A4</button><button type="button" data-paper="letter" aria-pressed="false">US Letter</button>
      </div>
      <button class="btn btn--dark btn--sm" type="button" data-print><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z"/></svg><span>Print this page</span></button>
    </div>
  </div>
  <div class="sheets" data-sheets>{print_sheets()}</div>
</section>
</main>'''
    return page(f"Print the deck — {SITE_NAME}", "Download LOTUS as printable PDFs (A4 or US Letter) or 300 dpi images for print shops.",
                body, 1, "print-body", path="print/", og_image="og/home.jpg")

def write(rel, text):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)

if __name__ == "__main__":
    write("index.html", build_index())
    for i, law in enumerate(LAWS):
        write(f"laws/{law['slug']}/index.html", build_detail(i))
    write("about/index.html", build_about())
    write("print/index.html", build_print())
    for law in LAWS:  # short links used by the printed QR codes: /lotus/1/ → /lotus/laws/murphys-law/
        target = f"../laws/{law['slug']}/"
        write(f"{law['n']}/index.html", f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(law['name'])} — {SITE_NAME}</title>
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{law_url(law)}"><script>location.replace("{target}")</script></head>
<body><p><a href="{target}">{e(law['name'])}</a></p></body></html>''')
    write("404.html", page(f"Not found — {SITE_NAME}", "Page not found",
          f'<main id="main" class="nf"><h1>Murphy strikes again.</h1><p>This page doesn’t exist. <a href="{BASE_PATH}">Back to the deck</a>.</p></main>',
          0, "nf-page", path="404.html", absolute=True))
    print("built", 4 + len(LAWS), "pages")
