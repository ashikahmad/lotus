#!/usr/bin/env python3
"""Make one QR code per card that opens its detail page.

Usage (from the repo root):
    pip install qrcode
    python3 tools/make_qr.py https://YOUR-USERNAME.github.io/YOUR-REPO

Writes qr/<number>-<slug>.svg, ready to drop onto the printed cards.
"""
import os, sys
import qrcode, qrcode.image.svg
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from laws import LAWS

if len(sys.argv) != 2:
    sys.exit(__doc__)
base = sys.argv[1].rstrip("/")
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "qr")
os.makedirs(out, exist_ok=True)
for law in LAWS:
    url = f"{base}/{law['n']}/"
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=2,
                      error_correction=qrcode.constants.ERROR_CORRECT_M)
    path = os.path.join(out, f"{law['n']:02d}-{law['slug']}.svg")
    img.save(path)
    print(f"{path}  →  {url}")
