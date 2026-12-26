# LOTUS — Laws of the Universe

A static site for the LOTUS card deck: 15 laws in 4 suits.

- **Home page** (`index.html`): every card face down. Tap a card to turn it over; tap **Details** to open its page. Includes Flip all, Shuffle and a filter by suit.
- **Card pages** (`laws/<slug>/`): the law, a plain-language explanation, where it comes from, when to use it, the original source and further reading.
- **About page** (`about/`): opened from the 16th card, the cover. Explains the deck, its four suits and ways to play.
- **Print page** (`print/`): preview of the print sheets, a Print button, and downloads: A4 and US Letter PDFs (double-sided, crop marks, QR codes) and a print-shop ZIP of 300 dpi card faces with 3 mm bleed.
- **Sharing**: every page has a Share button (the phone's share sheet where available, otherwise a menu with Copy link, WhatsApp, X, Facebook, LinkedIn and Email). Each page has its own link-preview image in `assets/og/`.

No build tools are needed to host it. It's plain HTML, CSS and a small script.

## Put it on GitHub Pages

1. Create a new repository on GitHub (for example `lotus`).
2. Upload everything in this folder to the repository, keeping the folder structure, including the empty `.nojekyll` file.
3. In the repository, go to **Settings → Pages**. Under *Build and deployment*, choose **Deploy from a branch**, pick `main` and `/ (root)`, and save.
4. After a minute the site is live at `https://ashikahmad.github.io/lotus/`.

## QR codes for the printed cards

Each card page has a stable address, plus a short link that redirects to it (shorter links make QR codes with bigger, easier-to-scan dots):

```
https://ashikahmad.github.io/lotus/laws/murphys-law/   ← card page
https://ashikahmad.github.io/lotus/1/                  ← short link used on the printed card
```

The QR codes are drawn into the print page and the downloads by `tools/build.py` (it needs `pip install qrcode`), so there's nothing extra to generate. Test-scan a printed proof: the codes are about 14 mm wide.

If you might move the site later (say, to your own domain), use your own domain from the start. GitHub Pages supports custom domains under **Settings → Pages → Custom domain**, so printed cards keep working.

## Editing the content

All text lives in `tools/laws.py`, and the illustrations in `tools/illustrations.py`. After editing, rebuild the pages and run the checks:

```
pip install qrcode            # once
python3 tools/build.py
python3 tools/test_build.py   # fronts and backs line up, QR codes and short links match
```

If you changed a card's text or picture, also refresh its link-preview image (needs Playwright with Chromium):

```
pip install playwright && playwright install chromium
python3 tools/make_og.py
```

If you changed a card, also refresh the print downloads (Playwright with Chromium, plus `qrcode`):

```
python3 tools/make_print.py && python3 tools/build.py
```

Then commit the changed files.

## Card pages

| # | Card | Page |
|---|------|------|
| 01 | Murphy’s Law | `laws/murphys-law/` |
| 02 | Parkinson’s Law | `laws/parkinsons-law/` |
| 03 | Hofstadter’s Law | `laws/hofstadters-law/` |
| 04 | Hanlon’s Razor | `laws/hanlons-razor/` |
| 05 | The Pareto Principle | `laws/pareto-principle/` |
| 06 | Hick’s Law | `laws/hicks-law/` |
| 07 | The Peter Principle | `laws/peter-principle/` |
| 08 | Dunning-Kruger Effect | `laws/dunning-kruger-effect/` |
| 09 | Goodhart’s Law | `laws/goodharts-law/` |
| 10 | Occam’s Razor | `laws/occams-razor/` |
| 11 | Chesterton’s Fence | `laws/chestertons-fence/` |
| 12 | Brooks’s Law | `laws/brooks-law/` |
| 13 | Kidlin’s Law | `laws/kidlins-law/` |
| 14 | Falkland’s Law | `laws/falklands-law/` |
| 15 | Segal’s Law | `laws/segals-law/` |

## Contributing

Fact fixes and law suggestions are welcome; the deck stays at 16 cards. See [CONTRIBUTING.md](CONTRIBUTING.md).
