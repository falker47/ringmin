"""Compare the extracted text of two PDFs, page by page, after normalisation.

Usage: python compare_pdf_text.py REFERENCE.pdf CANDIDATE.pdf

Normalisation removes all whitespace and bullet glyphs, so that differences
in kerning, line breaking and glyph mapping between TeX distributions do not
count. What remains is compared per page; any page whose normalised text
differs is reported with a short context.
"""

import difflib
import re
import subprocess
import sys

DROP = re.compile(r"[\s•∙●�\x88]+")


def pages(path):
    out = subprocess.run(["pdftotext", path, "-"], check=True, capture_output=True).stdout
    return out.decode("utf-8").split("\f")


def norm(text):
    return DROP.sub("", text)


def main(ref_path, cand_path):
    ref, cand = pages(ref_path), pages(cand_path)
    # pdftotext ends with a trailing form feed: drop empty tail pages.
    while ref and not ref[-1].strip():
        ref.pop()
    while cand and not cand[-1].strip():
        cand.pop()
    print(f"pages: reference {len(ref)}, candidate {len(cand)}")
    differing = 0
    for i, (a, b) in enumerate(zip(ref, cand), start=1):
        na, nb = norm(a), norm(b)
        if na == nb:
            continue
        if sorted(na) == sorted(nb):
            print(f"page {i}: same characters, different extraction order")
            continue
        differing += 1
        sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                print(f"page {i}: {tag} ref[{na[max(0, i1 - 20):i2 + 20]!r}] cand[{nb[max(0, j1 - 20):j2 + 20]!r}]")
    total_ref = len(norm("".join(ref)))
    total_cand = len(norm("".join(cand)))
    print(f"normalised characters: reference {total_ref}, candidate {total_cand}")
    print(f"pages with differing normalised text: {differing}")
    same = differing == 0 and len(ref) == len(cand)
    print("RESULT:", "EQUAL" if same else "DIFFERENT")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
