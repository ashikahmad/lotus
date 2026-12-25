#!/usr/bin/env python3
"""Makes the print downloads in assets/print/:
  lotus-a4.pdf, lotus-letter.pdf   home-printable sheets (rendered from print/index.html)
  lotus-print-shop.zip             every card face as a 300 dpi PNG with 3 mm bleed

Needs Playwright with Chromium and a local web server for the PDFs:
    pip install playwright qrcode && playwright install chromium
    python3 tools/build.py && python3 tools/make_print.py && python3 tools/build.py   # (rebuild shows file sizes)

Offline (no Google Fonts), point LOTUS_LITERATA at a local Literata variable .woff2
(e.g. @fontsource-variable/literata, files/literata-latin-opsz-normal.woff2).
"""
import asyncio, os, sys, threading, zipfile, io, functools, http.server
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build
from build import print_faces

OUT = os.path.join(ROOT, "assets", "print")
PX_PER_MM = 96 / 25.4
DPI = 300

BLEED_PAGE = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<style>
html,body{margin:0;background:#fff}
.bleed{position:relative;width:69mm;height:94mm;background:var(--c);display:grid;place-items:center;overflow:hidden}
.bleed::before{content:"";position:absolute;inset:0;background:url("/assets/pattern.svg") center/11.97mm 11.97mm}
.bleed .cell{position:relative}
</style></head><body><div class="bleed" id="b" style="--c:{color}"><div class="cell">{card}</div></div></body></html>"""

LOCAL_FONT = os.environ.get("LOTUS_LITERATA")
FONT_CSS = "@font-face{font-family:Literata;font-weight:200 900;font-style:normal;src:url(/_fonts/literata.woff2) format('woff2')}"
FONT_JS = "document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%r;document.head.appendChild(s)})" % FONT_CSS

def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    if LOCAL_FONT:
        import shutil
        os.makedirs(os.path.join(ROOT, "_fonts"), exist_ok=True)
        shutil.copy(LOCAL_FONT, os.path.join(ROOT, "_fonts", "literata.woff2"))
    httpd = serve(); base = f"http://127.0.0.1:{httpd.server_address[1]}"
    exe = os.environ.get("CHROME")
    async with async_playwright() as p:
        b = await p.chromium.launch(**({"executable_path": exe} if exe else {}), args=["--no-sandbox"])
        # 1) PDFs
        pg = await b.new_page()
        if LOCAL_FONT: await pg.add_init_script(FONT_JS)
        for paper, fmt in (("a4", "A4"), ("letter", "Letter")):
            await pg.goto(f"{base}/print/index.html?paper={paper}")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            await pg.emulate_media(media="print")
            await pg.pdf(path=os.path.join(OUT, f"lotus-{paper}.pdf"), format=fmt, print_background=True, prefer_css_page_size=True,
                         margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
            await pg.emulate_media(media="screen")
            print("wrote", f"lotus-{paper}.pdf")
        # 2) print-shop images, 69 × 94 mm at 300 dpi
        scale = DPI / 25.4 / PX_PER_MM
        shop = await b.new_page(viewport={"width": 400, "height": 500}, device_scale_factor=scale)
        if LOCAL_FONT: await shop.add_init_script(FONT_JS)
        tmp = os.path.join(ROOT, "_bleed.html")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for name, front, back in print_faces():
                for side, card in (("front", front), ("back", back)):
                    color = card.split("--c:", 1)[1].split('"', 1)[0]
                    open(tmp, "w", encoding="utf-8").write(BLEED_PAGE.replace("{color}", color).replace("{card}", card))
                    await shop.goto(f"{base}/_bleed.html?face={name}-{side}")  # unique URL: never reuse a cached render
                    await shop.evaluate("document.fonts.ready"); await shop.wait_for_timeout(150)
                    png = await shop.locator("#b").screenshot(type="png")
                    z.writestr(f"lotus-print-shop/{name}-{side}.png", png)
            z.writestr("lotus-print-shop/README.txt",
                "LOTUS — Laws of the Universe · print-shop files\n\n"
                "32 images: the front and back of 16 cards (00 is the cover, 01–15 are the laws).\n"
                "Each image is 69 x 94 mm at 300 dpi (815 x 1110 px), which is a 63 x 88 mm poker card plus 3 mm bleed on every side.\n"
                "Text stays at least 4 mm inside the trim. Rounded corners: ask the printer for standard 3 mm corners.\n"
                "Pair files by number: NN-name-front.png with NN-name-back.png.\n"
                f"QR codes on the fronts open {build.BASE_URL}/1/ ... /15/.\n")
        os.remove(tmp)
        if LOCAL_FONT:
            import shutil; shutil.rmtree(os.path.join(ROOT, "_fonts"), ignore_errors=True)
        open(os.path.join(OUT, "lotus-print-shop.zip"), "wb").write(buf.getvalue())
        print("wrote lotus-print-shop.zip")
        await b.close()
    httpd.shutdown()

if __name__ == "__main__":
    asyncio.run(main())
