"""Compare the public arXiv metadata of 2609.13630 with the package files.

Usage: python -I compare_public_metadata.py API.xml ABS.html PACKAGE_DIR

API.xml is the Atom answer of the arXiv API for id_list=2609.13630; ABS.html
is the abstract page of the version under test. PACKAGE_DIR holds
ABSTRACT.txt and COMMENTS.txt. Title, authors, categories, MSC classes and
license are the constants below, copied from SUBMIT_HERE.md of the package.

Every field is compared as an exact string after collapsing runs of
whitespace to one space and stripping the ends; the SHA-256 prefix of each
side is printed. The abstract page shows a URL of the comments as a link
with the text "this https URL": the link target is put back in its place
before the comparison. The API gives the abstract with the macros \\mu and
\\pi written as the characters they name, and without the space that ends
the macro; the package abstract is put in that form for the API row only.
The abstract page is compared with the package abstract as it is.

Adapted from ../../TASK-20261211__paper_i_arxiv_v5_public/checks/, which
holds the constants of Paper I.
"""

import hashlib
import html
import re
import sys
import xml.etree.ElementTree as ET

TITLE = "The minimum central circle for prescribed radius profiles"
AUTHORS = ["Maurizio Falconi"]
PRIMARY = "math.MG"
CATEGORIES = ["math.MG", "cs.CG"]
LICENSE = "http://arxiv.org/licenses/nonexclusive-distrib/1.0/"
MSC = "52C15, 52C26, 90C05, 05B40, 90C27"
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}


def ws(text):
    return re.sub(r"\s+", " ", text).strip()


def h(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def row(name, got, want):
    ok = got == want
    print(f"{name}: {'EQUAL' if ok else 'DIFFERENT'} len {len(got)}/{len(want)} sha {h(got)}/{h(want)}")
    if not ok:
        print(f"  got : {got!r}")
        print(f"  want: {want!r}")
    return ok


def strip_tags(fragment):
    return ws(html.unescape(re.sub(r"<[^>]+>", " ", fragment)))


GREEK = {"mu": "μ", "pi": "π"}


def api_form(text):
    return re.sub(r"\\(mu|pi)\b ?", lambda m: GREEK[m[1]], text)


def unlink(fragment):
    def target(m):
        return m.group(1) if re.fullmatch(r"this https? URL", m.group(2)) else m.group(2)
    return ws(html.unescape(re.sub(r'<a href="([^"]*)"[^>]*>(.*?)</a>', target, fragment, flags=re.S)))


def main(api_path, abs_path, pkg):
    abstract = ws(open(f"{pkg}/ABSTRACT.txt", encoding="utf-8").read())
    comments = ws(open(f"{pkg}/COMMENTS.txt", encoding="utf-8").read())
    ok = True

    entry = ET.parse(api_path).getroot().find("a:entry", NS)
    print("== arXiv API")
    api_id = entry.find("a:id", NS).text
    print("id:", api_id)
    print("published:", entry.find("a:published", NS).text)
    print("updated:", entry.find("a:updated", NS).text)
    ok &= row("id ends with v5", api_id.rsplit("/", 1)[-1], "2609.13630v5")
    ok &= row("title", ws(entry.find("a:title", NS).text), TITLE)
    api_abstract = ws(entry.find("a:summary", NS).text)
    print("abstract as stored in the package:", "EQUAL" if api_abstract == abstract else "DIFFERENT", f"len {len(api_abstract)}/{len(abstract)}")
    ok &= row("abstract, macros \\mu and \\pi as characters", api_abstract, api_form(abstract))
    ok &= row("comments", ws(entry.find("x:comment", NS).text), comments)
    ok &= row("authors", "; ".join(ws(a.find("a:name", NS).text) for a in entry.findall("a:author", NS)), "; ".join(AUTHORS))
    ok &= row("primary category", entry.find("x:primary_category", NS).attrib["term"], PRIMARY)
    cats = [c.attrib["term"] for c in entry.findall("a:category", NS)]
    ok &= row("categories", "; ".join(cats), "; ".join(CATEGORIES))
    for tag in ("journal_ref", "doi"):
        node = entry.find(f"x:{tag}", NS)
        print(f"{tag}:", None if node is None else node.text)

    page = open(abs_path, encoding="utf-8").read()
    print("== abstract page")
    for name in ("citation_title", "citation_author", "citation_arxiv_id", "citation_date", "citation_online_date", "citation_pdf_url"):
        for m in re.finditer(rf'<meta name="{name}" content="([^"]*)"', page):
            print(f"meta {name}:", html.unescape(m.group(1)))
    m = re.search(r'<h1 class="title mathjax">(.*?)</h1>', page, re.S)
    ok &= row("page title", strip_tags(m.group(1)).removeprefix("Title:").strip(), TITLE)
    m = re.search(r'<blockquote class="abstract mathjax">(.*?)</blockquote>', page, re.S)
    ok &= row("page abstract", strip_tags(m.group(1)).removeprefix("Abstract:").strip(), abstract)
    m = re.search(r'<td class="tablecell comments mathjax">(.*?)</td>', page, re.S)
    ok &= row("page comments", unlink(m.group(1)), comments)
    m = re.search(r'<td class="tablecell subjects">(.*?)</td>', page, re.S)
    print("page subjects:", strip_tags(m.group(1)))
    m = re.search(r'<td class="tablecell msc-classes">(.*?)</td>', page, re.S)
    ok &= row("page MSC classes", strip_tags(m.group(1)) if m else "<absent>", MSC)
    m = re.search(r'<td class="tablecell arxivid">(.*?)</td>', page, re.S)
    print("page arXiv id cell:", strip_tags(m.group(1)) if m else None)
    for cls in ("jref", "report-number", "acm-classes", "doi"):
        m = re.search(rf'<td class="tablecell {cls}">(.*?)</td>', page, re.S)
        print(f"page {cls}:", strip_tags(m.group(1)) if m else None)
    m = re.search(r'<div class="submission-history">(.*?)</div>', page, re.S)
    print("page submission history:", strip_tags(m.group(1)) if m else None)
    licenses = sorted(set(re.findall(r'href="(https?://(?:arxiv\.org/licenses|creativecommons\.org)[^"]*)"', page)))
    ok &= row("page license links", "; ".join(licenses), LICENSE)
    print("page dateline:", strip_tags(re.search(r'<div class="dateline">(.*?)</div>', page, re.S).group(1)))
    print("RESULT:", "ALL EQUAL" if ok else "DIFFERENCES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
