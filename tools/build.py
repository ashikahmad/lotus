#!/usr/bin/env python3
"""Builds the static site from tools/laws.py.  Run from the repo root:  python3 tools/build.py"""
import html, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from laws import LAWS, CATEGORIES
from illustrations import CA

SITE_NAME = "LOTUS"
SUBTITLE = "Laws of the Universe"
e = html.escape

ICON = {
    "time":   '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "think":  '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
    "people": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M15 14c3 0 6 2 6 5"/>',
    "luck":   '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M9 9h.01M15 15h.01M15 9h.01M9 15h.01"/>',
    "star":   '<path d="M6 6h12v12H6zM12 3.5l8.5 8.5-8.5 8.5L3.5 12z"/>',
    "lotus":  '<path d="M12 20c-3-3-3-8 0-13 3 5 3 10 0 13zM12 20c-4 0-8-3-9-8 4 0 7 2 9 8zM12 20c4 0 8-3 9-8-4 0-7 2-9 8z"/>',
}
def icon(k, cls="ci", label=None):
    a = f'role="img" aria-label="{e(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 24 24" {a}>{ICON[k]}</svg>'

COVER_ART = '<circle class="halo" cx="80" cy="80" r="76"></circle><g class="ca"><path d="M83.1 72.6L77.0 50.6L89.9 30.0L100.7 30.1Z" style="fill:#E9785A;stroke:none"></path><path d="M83.1 72.6L102.9 61.3L108.4 37.6L100.7 30.1Z" style="fill:#CF5C3C;stroke:none"></path><path d="M83.1 72.6L77.0 50.6L89.9 30.0L100.7 30.1L108.4 37.6L102.9 61.3Z" style="fill:none"></path><path d="M87.4 76.9L98.7 57.1L122.4 51.6L129.9 59.3Z" style="fill:#E9785A;stroke:none"></path><path d="M87.4 76.9L109.4 83.0L130.0 70.1L129.9 59.3Z" style="fill:#CF5C3C;stroke:none"></path><path d="M87.4 76.9L98.7 57.1L122.4 51.6L129.9 59.3L130.0 70.1L109.4 83.0Z" style="fill:none"></path><path d="M87.4 83.1L109.4 77.0L130.0 89.9L129.9 100.7Z" style="fill:#E9785A;stroke:none"></path><path d="M87.4 83.1L98.7 102.9L122.4 108.4L129.9 100.7Z" style="fill:#CF5C3C;stroke:none"></path><path d="M87.4 83.1L109.4 77.0L130.0 89.9L129.9 100.7L122.4 108.4L98.7 102.9Z" style="fill:none"></path><path d="M83.1 87.4L102.9 98.7L108.4 122.4L100.7 129.9Z" style="fill:#E9785A;stroke:none"></path><path d="M83.1 87.4L77.0 109.4L89.9 130.0L100.7 129.9Z" style="fill:#CF5C3C;stroke:none"></path><path d="M83.1 87.4L102.9 98.7L108.4 122.4L100.7 129.9L89.9 130.0L77.0 109.4Z" style="fill:none"></path><path d="M76.9 87.4L83.0 109.4L70.1 130.0L59.3 129.9Z" style="fill:#E9785A;stroke:none"></path><path d="M76.9 87.4L57.1 98.7L51.6 122.4L59.3 129.9Z" style="fill:#CF5C3C;stroke:none"></path><path d="M76.9 87.4L83.0 109.4L70.1 130.0L59.3 129.9L51.6 122.4L57.1 98.7Z" style="fill:none"></path><path d="M72.6 83.1L61.3 102.9L37.6 108.4L30.1 100.7Z" style="fill:#E9785A;stroke:none"></path><path d="M72.6 83.1L50.6 77.0L30.0 89.9L30.1 100.7Z" style="fill:#CF5C3C;stroke:none"></path><path d="M72.6 83.1L61.3 102.9L37.6 108.4L30.1 100.7L30.0 89.9L50.6 77.0Z" style="fill:none"></path><path d="M72.6 76.9L50.6 83.0L30.0 70.1L30.1 59.3Z" style="fill:#E9785A;stroke:none"></path><path d="M72.6 76.9L61.3 57.1L37.6 51.6L30.1 59.3Z" style="fill:#CF5C3C;stroke:none"></path><path d="M72.6 76.9L50.6 83.0L30.0 70.1L30.1 59.3L37.6 51.6L61.3 57.1Z" style="fill:none"></path><path d="M76.9 72.6L57.1 61.3L51.6 37.6L59.3 30.1Z" style="fill:#E9785A;stroke:none"></path><path d="M76.9 72.6L83.0 50.6L70.1 30.0L59.3 30.1Z" style="fill:#CF5C3C;stroke:none"></path><path d="M76.9 72.6L57.1 61.3L51.6 37.6L59.3 30.1L70.1 30.0L83.0 50.6Z" style="fill:none"></path><path d="M80.0 66.0L68.0 44.0L80.0 16.0Z" style="fill:#F4C542;stroke:none"></path><path d="M80.0 66.0L92.0 44.0L80.0 16.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M80.0 66.0L68.0 44.0L80.0 16.0L92.0 44.0Z" style="fill:none"></path><path d="M80.0 64.0L80.0 20.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M89.9 70.1L97.0 46.1L125.3 34.7Z" style="fill:#F4C542;stroke:none"></path><path d="M89.9 70.1L113.9 63.0L125.3 34.7Z" style="fill:#DDA22B;stroke:none"></path><path d="M89.9 70.1L97.0 46.1L125.3 34.7L113.9 63.0Z" style="fill:none"></path><path d="M91.3 68.7L122.4 37.6" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M94.0 80.0L116.0 68.0L144.0 80.0Z" style="fill:#F4C542;stroke:none"></path><path d="M94.0 80.0L116.0 92.0L144.0 80.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M94.0 80.0L116.0 68.0L144.0 80.0L116.0 92.0Z" style="fill:none"></path><path d="M96.0 80.0L140.0 80.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M89.9 89.9L113.9 97.0L125.3 125.3Z" style="fill:#F4C542;stroke:none"></path><path d="M89.9 89.9L97.0 113.9L125.3 125.3Z" style="fill:#DDA22B;stroke:none"></path><path d="M89.9 89.9L113.9 97.0L125.3 125.3L97.0 113.9Z" style="fill:none"></path><path d="M91.3 91.3L122.4 122.4" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M80.0 94.0L92.0 116.0L80.0 144.0Z" style="fill:#F4C542;stroke:none"></path><path d="M80.0 94.0L68.0 116.0L80.0 144.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M80.0 94.0L92.0 116.0L80.0 144.0L68.0 116.0Z" style="fill:none"></path><path d="M80.0 96.0L80.0 140.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M70.1 89.9L63.0 113.9L34.7 125.3Z" style="fill:#F4C542;stroke:none"></path><path d="M70.1 89.9L46.1 97.0L34.7 125.3Z" style="fill:#DDA22B;stroke:none"></path><path d="M70.1 89.9L63.0 113.9L34.7 125.3L46.1 97.0Z" style="fill:none"></path><path d="M68.7 91.3L37.6 122.4" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M66.0 80.0L44.0 92.0L16.0 80.0Z" style="fill:#F4C542;stroke:none"></path><path d="M66.0 80.0L44.0 68.0L16.0 80.0Z" style="fill:#DDA22B;stroke:none"></path><path d="M66.0 80.0L44.0 92.0L16.0 80.0L44.0 68.0Z" style="fill:none"></path><path d="M64.0 80.0L20.0 80.0" style="stroke-width:1.2;stroke-opacity:.5"></path><path d="M70.1 70.1L46.1 63.0L34.7 34.7Z" style="fill:#F4C542;stroke:none"></path><path d="M70.1 70.1L63.0 46.1L34.7 34.7Z" style="fill:#DDA22B;stroke:none"></path><path d="M70.1 70.1L46.1 63.0L34.7 34.7L63.0 46.1Z" style="fill:none"></path><path d="M68.7 68.7L37.6 37.6" style="stroke-width:1.2;stroke-opacity:.5"></path><path class="w" d="M95.7 86.5L86.5 95.7L73.5 95.7L64.3 86.5L64.3 73.5L73.5 64.3L86.5 64.3L95.7 73.5Z"></path><path class="co" d="M88.0 80.0L85.7 85.7L80.0 88.0L74.3 85.7L72.0 80.0L74.3 74.3L80.0 72.0L85.7 74.3Z"></path></g>'

def art(law):
    return CA[law["n"]].replace("occ-yarn", f"occ-{law['slug']}")

def num(n): return f"{n:02d}"

# ---------- card faces ----------
def card_front(law, href=None, flip_back=False):
    c = CATEGORIES[law["cat"]]
    more = (f'<a class="c-more" href="{href}">Details<span aria-hidden="true"> →</span></a>' if href else "")
    back_btn = (f'<button class="c-turn" type="button" data-turn aria-label="Turn {e(law["name"])} face down">'
                '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg></button>' if flip_back else "")
    return f'''<div class="card card--front" style="--c:{c['color']}">
  <div class="c-top"><span class="c-num">{num(law['n'])}</span><span class="c-ttl">{e(law['name'])}</span>{icon(law['cat'], label=c['name'])}</div>
  <p class="c-box c-law">{e(law['card_law'])}</p>
  <svg class="c-art" viewBox="0 0 160 160" aria-hidden="true">{art(law)}</svg>
  <div class="c-box c-foot"><p>{e(law['short'])}</p>{more}</div>{back_btn}
</div>'''

def card_back(law):
    c = CATEGORIES[law["cat"]]
    return f'''<div class="card card--back" style="--c:{c['color']}">
  <div class="c-corner"><span>{num(law['n'])}</span>{icon(law['cat'])}</div>
  <svg class="c-icon" viewBox="0 0 160 160" aria-hidden="true">{art(law)}</svg>
  <span class="c-name">{e(law['name'])}</span>
  <div class="c-corner c-corner--b"><span>{num(law['n'])}</span>{icon(law['cat'])}</div>
</div>'''

def cover_card():
    chips = "".join(f'<span class="c-chip" style="--c:{CATEGORIES[k]["color"]}">{icon(k)}</span>' for k in CATEGORIES)
    return f'''<div class="card card--front card--cover" style="--c:#1E2A36">
  <div class="c-top"><span class="c-num"></span><span class="c-ttl">Laws of the Universe</span>{icon('lotus')}</div>
  <p class="c-box c-law c-law--title">LOTUS</p>
  <svg class="c-art" viewBox="0 0 160 160" aria-hidden="true">{COVER_ART}</svg>
  <div class="c-box c-foot c-foot--stack"><p>15 laws · 4 suits</p><div class="c-chips">{chips}</div></div>
</div>'''

def cover_back():
    return f'''<div class="card card--back" style="--c:#1E2A36">
  <div class="c-corner"><span></span>{icon('lotus')}</div>
  <svg class="c-icon" viewBox="0 0 160 160" aria-hidden="true">{COVER_ART}</svg>
  <span class="c-name">LOTUS</span>
  <div class="c-corner c-corner--b"><span></span>{icon('lotus')}</div>
</div>'''

# ---------- page shell ----------
def page(title, desc, body, depth, body_class=""):
    up = "../" * depth
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#1E2A36">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="expect" href="#main" blocking="render">
<script src="{up}assets/transitions.js"></script>
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <a class="brand" href="{up}index.html">{icon('lotus', 'brand-mark')}<span class="brand-name">{SITE_NAME}</span><span class="brand-sub">{SUBTITLE}</span></a>
  <nav class="site-nav" aria-label="Site"><a href="{up}index.html#deck">The deck</a><a href="{up}index.html#play">How to play</a></nav>
</header>
{body}
<footer class="site-foot">
  <p><strong>{SITE_NAME}</strong> · {SUBTITLE}. A field deck of 15 laws, razors and principles in 4 suits.</p>
  <p>Illustrations and text made for this deck. Sources are linked on each card’s page.</p>
</footer>
<script src="{up}assets/app.js" defer></script>
</body>
</html>
'''

# ---------- index ----------
def build_index():
    counts = {k: sum(1 for l in LAWS if l["cat"] == k) for k in CATEGORIES}
    chips = ['<button class="chip is-on" type="button" data-filter="all" aria-pressed="true">All <span>15</span></button>']
    for k, c in CATEGORIES.items():
        chips.append(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false" style="--c:{c["color"]}">{icon(k)}{e(c["name"])} <span>{counts[k]}</span></button>')
    items = []
    for law in LAWS:
        href = f'laws/{law["slug"]}/index.html'
        items.append(f'''<li class="deck-item" id="card-{law['slug']}" data-slug="{law['slug']}" data-cat="{law['cat']}">
  <div class="flip">
    <div class="flip-inner">
      <button class="face face--back flip-btn" type="button" aria-label="Turn over card {law['n']}: {e(law['name'])}">{card_back(law)}</button>
      <div class="face face--front" inert>{card_front(law, href=href, flip_back=True)}</div>
    </div>
  </div>
</li>''')
    body = f'''<main id="main">
<section class="hero">
  <div class="hero-copy">
    <p class="eyebrow">A field deck · 15 cards · 4 suits</p>
    <h1>LOTUS<span>Laws of the <em>Universe</em></span></h1>
    <p class="lede">Fifteen rules that quietly run your life, from Murphy’s toast to Brooks’s overcrowded pot. Turn a card over to meet the law, then open it for the story behind it.</p>
    <div class="hero-cta">
      <a class="btn btn--dark" href="#deck">Browse the deck</a>
      <a class="btn btn--ghost" href="laws/murphys-law/index.html">Start with card 01</a>
    </div>
    <ul class="legend" aria-label="Suits">
      {''.join(f'<li style="--c:{c["color"]}">{icon(k)}<span>{e(c["name"])}</span></li>' for k, c in CATEGORIES.items())}
    </ul>
  </div>
  <div class="hero-fan" aria-hidden="true">
    <div class="fan-card fan-card--3">{card_back(LAWS[8])}</div>
    <div class="fan-card fan-card--2">{card_back(LAWS[4])}</div>
    <div class="fan-card fan-card--1">{cover_card()}</div>
  </div>
</section>

<section class="deck" id="deck" aria-labelledby="deck-title">
  <div class="deck-head">
    <div>
      <h2 id="deck-title">The deck</h2>
      <p>Tap a card to turn it over. Tap <strong>Details</strong> for the full story.</p>
    </div>
    <div class="deck-tools">
      <button class="btn btn--ghost btn--sm" type="button" data-flip-all aria-pressed="false">{''}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg><span>Flip all</span></button>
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
    <article><span class="play-n">1</span><h3>Daily draw</h3><p>Pull one card each morning and watch for that law during the day. You’ll be surprised how often it shows up.</p></article>
    <article><span class="play-n">2</span><h3>Decision deck</h3><p>Stuck on a choice? Draw three cards and ask what each law says about it.</p></article>
    <article><span class="play-n">3</span><h3>Name the law</h3><p>One person describes a situation from real life; everyone races to name the law behind it.</p></article>
  </div>
</section>
</main>'''
    return page(f"{SITE_NAME} — {SUBTITLE}", "Fifteen laws, razors and principles that quietly run your life, as an illustrated card deck.", body, 0, "home")

# ---------- detail ----------
def build_detail(i):
    law = LAWS[i]; c = CATEGORIES[law["cat"]]
    prev = LAWS[i - 1] if i > 0 else LAWS[-1]
    nxt = LAWS[i + 1] if i < len(LAWS) - 1 else LAWS[0]
    related = [l for l in LAWS if l["cat"] == law["cat"] and l is not law]
    paras = lambda ps: "".join(f"<p>{e(p)}</p>" for p in ps)
    sources = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for t, u in law["sources"])
    rel = "".join(f'<li><a href="../{l["slug"]}/index.html" style="--c:{c["color"]}"><span>{num(l["n"])}</span>{e(l["name"])}</a></li>' for l in related)
    navcard = lambda l, label, cls: (f'<a class="pager-link {cls}" href="../{l["slug"]}/index.html" style="--c:{CATEGORIES[l["cat"]]["color"]}">'
                                     f'<span class="pager-dir">{label}</span><span class="pager-name"><b>{num(l["n"])}</b> {e(l["name"])}</span></a>')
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
      <a class="back" href="../../index.html#card-{law['slug']}"><span aria-hidden="true">←</span> All cards</a>
      <p class="eyebrow">No. {num(law['n'])} · {icon(law['cat'])} {e(c['name'])} suit</p>
      <h1>{e(law['name'])}</h1>
      <blockquote class="law-quote"><p>“{e(law['law'])}”</p></blockquote>
      <p class="law-short">{e(law['short'])}</p>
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
    <div class="panel"><h2>Sources</h2><ul class="sources">{sources}</ul></div>
    <div class="panel"><h2>More from the {e(c['name'])} suit</h2><ul class="related">{rel}</ul></div>
  </aside>
</div>

<nav class="pager" aria-label="Other cards">{navcard(prev, "← Previous", "pager-prev")}{navcard(nxt, "Next →", "pager-next")}</nav>
</main>'''
    return page(f"{law['name']} — {SITE_NAME}", f"{law['law']} {law['short']}", body, 2, "detail")

def write(rel, text):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)

if __name__ == "__main__":
    write("index.html", build_index())
    for i, law in enumerate(LAWS):
        write(f"laws/{law['slug']}/index.html", build_detail(i))
    for law in LAWS:  # short links used by the printed QR codes: /lotus/1/ → /lotus/laws/murphys-law/
        target = f"../laws/{law['slug']}/"
        write(f"{law['n']}/index.html", f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(law['name'])} — {SITE_NAME}</title>
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><script>location.replace("{target}")</script></head>
<body><p><a href="{target}">{e(law['name'])}</a></p></body></html>''')
    write("404.html", page(f"Not found — {SITE_NAME}", "Page not found", '<main id="main" class="nf"><p class="eyebrow">Error 404</p><h1>Murphy strikes again.</h1><p>This page doesn’t exist. <a href="/">Back to the deck</a>.</p></main>', 0, "nf-page"))
    print("built", 2 + len(LAWS), "pages")
