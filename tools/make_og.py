#!/usr/bin/env python3
"""Renders the 1200×630 link-preview images in assets/og/.  Needs Playwright with Chromium:
    pip install playwright && playwright install chromium
    python3 tools/make_og.py
"""
import asyncio, html, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build
from build import LAWS, CATEGORIES, card_front, card_back, cover_card, icon, e

CSS = os.path.join(ROOT, "assets", "style.css")
OUT = os.path.join(ROOT, "assets", "og")

SHELL = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap">
<link rel="stylesheet" href="file://{css}">
<style>
{fontface}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
.og{{position:relative;width:1200px;height:630px;background:var(--c);color:#fff;display:flex;align-items:center;gap:64px;padding:0 80px;box-sizing:border-box;overflow:hidden}}
.og::before{{content:"";position:absolute;inset:0;background:url("file://{pattern}") center/72px 72px}}
.og>*{{position:relative}}
.og .holder{{flex:none;width:330px;container-type:inline-size;transform:rotate(-3deg);filter:drop-shadow(0 24px 40px rgba(0,0,0,.35))}}
.og .holder .card{{aspect-ratio:63/88;height:auto;box-shadow:0 0 0 4px rgba(255,255,255,.9)}}
.og .txt{{flex:1;min-width:0}}
.og .kick{{font:600 22px/1 var(--body);letter-spacing:.14em;text-transform:uppercase;opacity:.9;display:flex;align-items:center;gap:10px}}
.og .kick .ci{{width:26px;height:26px;stroke:#fff}}
.og h1{{font:700 76px/1 var(--head);margin:22px 0 0}}
.og blockquote{{margin:28px 0 0;padding-left:24px;border-left:6px solid var(--gold);font:500 34px/1.25 var(--head)}}
.og .brand{{position:absolute;right:48px;bottom:36px;display:flex;align-items:center;gap:10px;font:700 24px/1 var(--head);letter-spacing:.16em}}
.og .brand .bm{{width:30px;height:30px;fill:var(--gold);stroke:#1E2A36;stroke-width:1.4}}
.og.home h1{{font-size:150px;letter-spacing:.06em}}
.og.home .fan{{position:relative;width:500px;height:520px;flex:none;margin-left:-20px}}
.og.home .fan .holder{{position:absolute;top:30px;left:60px}}
.og.home .fan .h2{{transform:rotate(-14deg) translateX(-60px)}}
.og.home .fan .h3{{transform:rotate(12deg) translateX(70px)}}
</style></head><body>{body}</body></html>"""

def brand():
    return f'<div class="brand"><svg class="bm" viewBox="0 0 24 24">{build.ICON["lotus"]}</svg>LOTUS</div>'

def law_html(law):
    c = CATEGORIES[law["cat"]]
    q = law["law"] if len(law["law"]) < 90 else law["card_law"]
    return (f'<div class="og" style="--c:{c["color"]}"><div class="holder">{card_front(law)}</div>'
            f'<div class="txt"><p class="kick">{icon(law["cat"])}{e(c["name"])} · No. {law["n"]:02d}</p>'
            f'<h1>{e(law["name"])}</h1><blockquote>“{e(q)}”</blockquote></div>{brand()}</div>')

def home_html():
    return (f'<div class="og home" style="--c:#1E2A36"><div class="fan">'
            f'<div class="holder h3">{card_back(LAWS[8])}</div><div class="holder h2">{card_back(LAWS[4])}</div>'
            f'<div class="holder">{cover_card()}</div></div>'
            f'<div class="txt"><p class="kick">A field deck · 15 laws · 4 suits</p><h1>LOTUS</h1>'
            f'<blockquote>Laws of the Universe: the rules that quietly run your life.</blockquote></div></div>')

# offline (no Google Fonts): LOTUS_LITERATA=/path/to/literata-latin-opsz-normal.woff2
_lf = os.environ.get("LOTUS_LITERATA")
FONTFACE = ("@font-face{font-family:Literata;font-weight:200 900;src:url(file://%s) format('woff2')}" % _lf) if _lf else ""

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    pattern = os.path.join(ROOT, "assets", "pattern.svg")
    jobs = [("home", home_html())] + [(l["slug"], law_html(l)) for l in LAWS]
    async with async_playwright() as p:
        exe = os.environ.get("CHROME")
        b = await p.chromium.launch(**({"executable_path": exe} if exe else {}), args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        for name, body in jobs:
            tmp = os.path.join(OUT, "_tmp.html")
            open(tmp, "w", encoding="utf-8").write(SHELL.format(css=CSS, pattern=pattern, body=body, fontface=FONTFACE))
            await pg.goto("file://" + tmp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(OUT, f"{name}.jpg"), type="jpeg", quality=86)
            print("wrote", name)
        os.remove(tmp)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
