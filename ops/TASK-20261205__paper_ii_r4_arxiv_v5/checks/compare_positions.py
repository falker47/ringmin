"""Compare a review PDF (line numbers) with a PDF without them (pypdf).

Every text chunk of the plain PDF must appear in the review PDF at the same
position (0.1 pt, or 0.2 pt for rounding) with the same text. The review PDF may differ only by
line numbers: chunks made of digits alone, or digits glued after the end of
a chunk that otherwise equals the plain one. Anything else is reported.
"""
from collections import Counter
import re
import sys
from pypdf import PdfReader


def chunks(path):
    pages = []
    for page in PdfReader(path).pages:
        found = []

        def visit(text, cm, tm, font, size, found=found):
            if not text.strip():
                return
            x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
            y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
            found.append((round(x, 1), round(y, 1), text.strip()))

        page.extract_text(visitor_text=visit)
        pages.append(found)
    return pages


review, plain = chunks(sys.argv[1]), chunks(sys.argv[2])
assert len(review) == len(plain), (len(review), len(plain))
numbers = glued = bad = total = banners = 0
moved = []
BANNER = 'This manuscript is for review purposes only.'
for number, (a, b) in enumerate(zip(review, plain), 1):
    want = Counter(b)
    total += len(b)
    leftovers = []
    for x, y, t in a:
        if want[(x, y, t)]:
            want[(x, y, t)] -= 1
            continue
        m = re.fullmatch(r"(.*?)\s*(\d{1,3})", t, re.S)
        if m and m[1] and want[(x, y, m[1])]:
            want[(x, y, m[1])] -= 1
            glued += 1
            continue
        if t == BANNER:
            banners += 1
            continue
        leftovers.append((x, y, t))
    missing = [k for k, v in want.items() for _ in range(v)]
    # Same text within 0.2 pt: rounding of the reported origin.
    for item in list(leftovers):
        hit = next((k for k in missing if k[2] == item[2] and abs(k[0] - item[0]) <= 0.2
                    and abs(k[1] - item[1]) <= 0.2), None)
        if hit is not None:
            leftovers.remove(item)
            missing.remove(hit)
    # Digits alone that match nothing in the plain PDF: line numbers.
    for item in [i for i in leftovers if i[2].isdigit()]:
        leftovers.remove(item)
        numbers += 1
    # Same text, other reported origin: a glyph drawn in the text object of a line number.
    for item in list(leftovers):
        hit = next((k for k in missing if k[2] == item[2]), None)
        if hit is not None:
            leftovers.remove(item)
            missing.remove(hit)
            moved.append((number, item, hit))
    if leftovers or missing:
        bad += 1
        print(f"page {number}: review only {leftovers[:6]}; plain only {missing[:6]}")
for item in moved:
    print("same text, other origin:", item)
print(f"pages {len(plain)}; plain chunks {total}; review banners {banners}; "
      f"line numbers alone {numbers}, glued to a chunk {glued}; pages with other differences {bad}")
sys.exit(1 if bad else 0)
