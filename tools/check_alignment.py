#!/usr/bin/env python3
"""Alignment check for the LOTUS site. Run before every push that touches the UI.

Serve the repo's parent folder so the site is at /lotus/, then run:
    (cd .. && python3 -m http.server 8000) &
    python3 tools/check_alignment.py
It reports (1) controls whose content isn't vertically centred in its box (>1.5 px) and
(2) rows of controls whose centres don't line up (>1.5 px), at 1280 px and 390 px wide.
Rows on deliberately tilted cards (hero fan, law-page card) are reported too; ignore those.
"""
import asyncio, json, sys
from playwright.async_api import async_playwright
import os
B=os.environ.get("LOTUS_URL","http://localhost:8000/lotus/")
JS=r"""
() => {
  const out = [];
  const sel = 'a, button, .chip, .seg button, .c-chip, .play-n, .related span, .dl-ico, .legend li, .eyebrow';
  for (const el of document.querySelectorAll(sel)) {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    if (!r.width || !r.height || cs.visibility === 'hidden' || r.bottom < 0 || r.top > innerHeight * 6) continue;
    const boxed = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(cs.borderTopWidth) > 0 || el.matches(':hover');
    // content box = union of text + svg children
    const rng = document.createRange(); rng.selectNodeContents(el);
    const rects = [...rng.getClientRects()].filter(x => x.width && x.height);
    el.querySelectorAll('svg').forEach(s => { const q = s.getBoundingClientRect(); if (q.width) rects.push(q); });
    if (!rects.length) continue;
    const top = Math.min(...rects.map(x => x.top)), bot = Math.max(...rects.map(x => x.bottom));
    const padT = parseFloat(cs.paddingTop), padB = parseFloat(cs.paddingBottom);
    const innerMid = r.top + parseFloat(cs.borderTopWidth) + padT + (r.height - padT - padB - parseFloat(cs.borderTopWidth) - parseFloat(cs.borderBottomWidth)) / 2;
    const off = (top + bot) / 2 - (r.top + r.height / 2);
    out.push({ el: (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : el.tagName.toLowerCase()) + ' "' + (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 24) + '"',
               off: +off.toFixed(1), h: Math.round(r.height), boxed, multi: rects.length > 2 && (bot - top) > 30 });
  }
  return out;
}
"""
ROWS=r"""
() => {
  // rows of controls that should share a centre line
  const groups = ['.site-nav', '.hero-cta', '.deck-tools', '.chips', '.pv-tools', '.law-actions', '.c-foot', '.c-top', '.legend', '.share-list'];
  const res = [];
  for (const g of groups) for (const row of document.querySelectorAll(g)) {
    const kids = [...row.children].filter(k => k.getBoundingClientRect().width);
    if (kids.length < 2) continue;
    const byLine = {};
    for (const k of kids) { const r = k.getBoundingClientRect(); const key = Math.round(r.top / 30); (byLine[key] ||= []).push(r.top + r.height / 2); }
    for (const mids of Object.values(byLine)) if (mids.length > 1) {
      const spread = Math.max(...mids) - Math.min(...mids);
      if (spread > 1.5) res.push({ row: g, spread: +spread.toFixed(1) });
    }
  }
  return res;
}
"""
async def main():
    async with async_playwright() as p:
        exe=os.environ.get("CHROME"); b=await p.chromium.launch(**({"executable_path": exe} if exe else {}), args=["--no-sandbox"])
        bad=[]; rowbad=[]
        for w in (1280, 390):
            c=await b.new_context(viewport={"width":w,"height":900})
            pg=await c.new_page()
            for path in ("index.html","laws/hicks-law/index.html","about/index.html","print/index.html","404.html"):
                await pg.goto(B+path); await pg.wait_for_timeout(500)
                if path=="index.html":
                    await pg.evaluate("document.querySelector('#deck').scrollIntoView()")
                    await pg.locator('.flip').first.click(); await pg.wait_for_timeout(900)
                    # a face-up card (on phones: lifted onto the centred stage, with its close button)
                    for it in await pg.evaluate(JS):
                        if it["boxed"] and not it["multi"] and abs(it["off"])>1.5: bad.append((w,path,it))
                    for it in await pg.evaluate(ROWS): rowbad.append((w,path,it))
                    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700)
                    if await pg.locator('.nav-share').is_visible():
                        await pg.click('.nav-share'); await pg.wait_for_timeout(200)
                    else:  # phones: the actions live in the hamburger menu; check its rows, then open Share from it
                        await pg.click('[data-nav-menu]'); await pg.wait_for_timeout(200)
                        for it in await pg.evaluate(JS):
                            if it["boxed"] and not it["multi"] and abs(it["off"])>1.5: bad.append((w,path,it))
                        await pg.click('.nav-act[data-share]'); await pg.wait_for_timeout(200)
                for it in await pg.evaluate(JS):
                    if it["boxed"] and not it["multi"] and abs(it["off"])>1.5: bad.append((w,path,it))
                for it in await pg.evaluate(ROWS): rowbad.append((w,path,it))
                await pg.keyboard.press("Escape")
        seen=set()
        print("OFF-CENTRE CONTENT (>1.5px):")
        for w,path,it in bad:
            k=(w,it["el"].split('"')[0],it["off"])
            if k in seen: continue
            seen.add(k); print(f"  {w}px {path:28} {it['el']:42} off {it['off']}px  h {it['h']}")
        print("ROWS NOT ON ONE CENTRE LINE (>1.5px):")
        seen=set()
        for w,path,it in rowbad:
            k=(w,path,it["row"])
            if k in seen: continue
            seen.add(k); print(f"  {w}px {path:28} {it['row']:14} spread {it['spread']}px")
        await b.close()
asyncio.run(main())
