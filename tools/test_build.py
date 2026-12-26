#!/usr/bin/env python3
"""Checks the things that ruin a printed deck if they break. Run after build.py:  python3 tools/test_build.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build
from laws import LAWS

def card_id(cell):
    """Card number in a sheet cell ('cover' for the cover, None for an empty cell)."""
    if not cell: return None
    if "card--cover" in cell: return "cover"
    m = re.search(r'class="c-num[^"]*">(\d+)<', cell) or re.search(r'class="c-corner"><span[^>]*>(\d+)<', cell)
    return m.group(1)

# 1) Each back sits behind its own front when the sheet is flipped on the long edge (rows mirrored).
sheets = re.findall(r'<section class="sheet".*?</section>', build.print_sheets(), re.S)
assert len(sheets) == 4, f"expected 4 sheets, got {len(sheets)}"
for k in range(0, len(sheets), 2):
    fronts = [card_id(c) for c in re.findall(r'<div class="cell">(.*?)</div>(?=<div class="cell">|</div>)', sheets[k], re.S)]
    backs = [card_id(c) for c in re.findall(r'<div class="cell">(.*?)</div>(?=<div class="cell">|</div>)', sheets[k + 1], re.S)]
    assert len(fronts) == len(backs) == 9, (len(fronts), len(backs))
    for r in range(3):
        for c in range(3):
            assert backs[r * 3 + (2 - c)] == fronts[r * 3 + c], f"sheet {k // 2 + 1}, row {r + 1}, col {c + 1}: front {fronts[r * 3 + c]} has back {backs[r * 3 + (2 - c)]}"
assert sorted(x for s in sheets[::2] for x in map(card_id, re.findall(r'<div class="cell">(.*?)</div>(?=<div class="cell">|</div>)', s, re.S)) if x) == sorted(["cover"] + [f"{l['n']:02d}" for l in LAWS])

# 2) Every printed QR code opens /N/, and /N/ redirects to that card's page.
for law in LAWS:
    short = f"{build.BASE_URL}/{law['n']}/"
    assert build.qr_svg(short, law["name"]) in build.card_front_print(law), f"QR on card {law['n']} doesn't point to {short}"
    page = os.path.join(ROOT, str(law["n"]), "index.html")
    assert os.path.exists(page), f"{page} missing: run tools/build.py first"
    assert f'url=../laws/{law["slug"]}/"' in open(page, encoding="utf-8").read(), f"/{law['n']}/ doesn't redirect to {law['slug']}"
    assert os.path.exists(os.path.join(ROOT, "laws", law["slug"], "index.html")), f"no page for {law['slug']}"

# 3) 06, 08 and 09 are underlined wherever they're printed (they read the same upside down).
for law in LAWS:
    if law["n"] in (6, 8, 9):
        assert 'class="c-num u"' in build.card_front_print(law) and 'class="u"' in build.card_back(law), f"{law['n']} not underlined"
# 4) The "Fix a fact" issue form lists every card, in deck order.
form = open(os.path.join(ROOT, ".github", "ISSUE_TEMPLATE", "fix-a-fact.yml"), encoding="utf-8").read()
listed = [ln.strip()[3:-1] for ln in form.splitlines() if ln.strip()[:4] == '- "0' or ln.strip()[:4] == '- "1']
assert listed == [f'{law["n"]:02d} {law["name"]}' for law in LAWS], "fix-a-fact.yml card list is out of date with tools/laws.py"
print("ok: 4 sheets line up front to back; 15 QR codes and short links match their cards; 06, 08 and 09 underlined; issue form lists every card")
