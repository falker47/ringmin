"""Compare the PDF built by Editorial Manager with the package PDF.

Usage: python -I -X utf8 compare_em_pdf.py EM.pdf PACKAGE.pdf

Editorial Manager puts its own pages around the manuscript it compiles: a
cover page with the metadata of the form before it, and one page for each
other item after it. On the first page of the manuscript it prints the item
type and the file name. This script finds the run of pages of EM.pdf that
carries the pages of PACKAGE.pdf, compares each pair of pages, and prints
the text of every page outside that run.

A page is read with pypdf as its lines of text with the whitespace removed
(the two builds differ in the spaces an extractor puts around formulas),
its page size, and the number of form XObjects among its resources, which
is how pdfTeX embeds a figure given as a PDF file. Equal pages therefore
have the same characters, line breaks, hyphenation points, page breaks,
size and number of figures. What a figure draws is not compared.

Exit status 0: every page of PACKAGE.pdf is found, in order, and no page of
EM.pdf carries the notice that a file could not be processed. Otherwise 1.
"""

import hashlib
import re
import sys

from pypdf import PdfReader

EM_ITEM_LINE = re.compile(r"Manuscript\s*Click here to access/download;Manuscript;\S+")
EM_FAILURE = "cannot be opened and processed"


def read(path):
    """Return the text of each page and, for each page, the triple that is compared."""
    with open(path, "rb") as handle:
        print(f"{path}: SHA-256 {hashlib.file_digest(handle, 'sha256').hexdigest()}")
    texts, keys = [], []
    for page in PdfReader(path).pages:
        text = EM_ITEM_LINE.sub("", page.extract_text())
        lines = [re.sub(r"\s+", "", line) for line in text.splitlines() if line.strip()]
        xobjects = page["/Resources"].get("/XObject", {})
        forms = sum(x.get_object().get("/Subtype") == "/Form" for x in xobjects.values())
        size = tuple(round(float(x), 2) for x in page.mediabox)
        texts.append(text)
        keys.append((lines, size, forms))
    return texts, keys


def main(em_path, pkg_path):
    texts, em = read(em_path)
    _, pkg = read(pkg_path)
    print(f"pages: {len(em)} and {len(pkg)}")

    if pkg[0] not in em:
        print("RESULT: FAIL, page 1 of the package PDF is not in the Editorial Manager PDF")
        return 1
    start = em.index(pkg[0])
    stop = min(start + len(pkg), len(em))
    different = [i + 1 for i, key in enumerate(pkg) if start + i >= stop or em[start + i] != key]
    figures = sum(forms for _, _, forms in pkg)
    print(f"manuscript: pages {start + 1} to {stop}; page size {pkg[0][1]}; figures {figures}")
    print(f"equal pages: {len(pkg) - len(different)} of {len(pkg)}; different: {different or 'none'}")

    failures = [i + 1 for i, text in enumerate(texts) if EM_FAILURE in text]
    print(f"pages with the notice that a file could not be processed: {failures or 'none'}")
    for i, text in enumerate(texts):
        if not start <= i < stop:
            print(f"---- page {i + 1}, outside the manuscript ----")
            print(text.strip())

    ok = not different and not failures
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
