"""Compare a public arXiv PDF with the package PDF it was compiled from.

Usage: python -I compare_public_pdf.py REFERENCE.pdf PUBLIC.pdf [STAMP]

STAMP is the text arXiv prints on the first page, for instance
"arXiv:2607.28654v5 [cs.CG] 10 Dec 2026"; it is only used by part 3.

1. Raw scan. The algorithm of
   ../../TASK-20261210__paper_i_arxiv_v5_submission/checks/pdf_stream_fingerprints.py
   with the whole SHA-256 digest in place of its first six bytes: every
   `stream ... endstream` block, inflated with zlib when possible. Reported:
   the number of streams of each file, the number in common as multisets,
   and the unmatched ones by the /Type and /Subtype of their dictionary.

2. Object model, through pypdf, page by page:
   - MediaBox;
   - decoded content streams: those of the reference must occur in the
     public page in the same order; the others are printed;
   - font dictionaries of the page and of its form XObjects, resolved to
     plain values with every stream replaced by its digest, /ToUnicode
     left out: equal for each resource name of the reference;
   - /ToUnicode maps, parsed into code -> text tables: the public table
     must give the same text as the reference one for every code, except
     where the reference gives only Private Use Area characters; codes
     that only the public table maps are counted;
   - XObjects by subtype and digest;
   - every other entry of the page resources (graphics states, colour
     spaces, patterns, ...) and of the page dictionary, except /Parent:
     equal for each key of the reference;
   - link annotations by rectangle and target: those of the reference
     must all be in the public page; the others are printed.
   The titles of the document outline are compared as one list.

3. Text, through `pdftotext -enc UTF-8`, per page after removing all
   whitespace and bullet glyphs (the normalisation of
   ../../TASK-20261210__paper_i_arxiv_v5_submission/checks/compare_pdf_text.py).
   On page 1 the stamp is removed from the public text first. A page
   passes when its characters, counted with multiplicity, are those of the
   reference page plus, at most, characters that part 2 found only in the
   public /ToUnicode maps. The order in which the extractor emits the
   characters is reported and not required to be the same.

Exit code 0 when both files have the same number of pages and the same
outline, and every page passes every comparison of parts 2 and 3.
"""

import hashlib
import re
import subprocess
import sys
import zlib
from collections import Counter

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject, StreamObject

STREAM = re.compile(rb">>\s*stream(\r\n|\n)")
DROP = re.compile(r"[\s•∙●�\x88]+")
SKIP = {"/Length", "/Filter", "/DecodeParms", "/Length1", "/Length2", "/Length3"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def raw_streams(path):
    data = open(path, "rb").read()
    out, pos = [], 0
    while True:
        m = STREAM.search(data, pos)
        if not m:
            return out
        start = m.end()
        end = data.find(b"endstream", start)
        if end < 0:
            return out
        body = data[start:end]
        if body.endswith(b"\r\n"):
            body = body[:-2]
        elif body.endswith(b"\n") or body.endswith(b"\r"):
            body = body[:-1]
        try:
            raw = zlib.decompressobj().decompress(body)
        except zlib.error:
            raw = body
        head = data[data.rfind(b" obj", 0, m.start()):m.end()]
        names = [re.search(rb"/%s\s*/(\w+)" % key, head) for key in (b"Type", b"Subtype")]
        label = "/".join(n.group(1).decode() for n in names if n)
        if not label:
            label = "ToUnicode CMap" if b"begincmap" in raw else "untyped"
        out.append((len(raw), sha(raw), label))
        pos = end + 9


def plain(obj, depth=0):
    """Resolve a PDF object to plain values; a stream becomes its digest."""
    if isinstance(obj, IndirectObject):
        obj = obj.get_object()
    if depth > 12:
        return "<depth>"
    if isinstance(obj, StreamObject):
        rest = {str(k): plain(v, depth + 1) for k, v in obj.items() if k not in SKIP}
        return ("stream", sha(obj.get_data()), tuple(sorted(rest.items(), key=repr)))
    if isinstance(obj, DictionaryObject):
        return tuple(sorted(((str(k), plain(v, depth + 1)) for k, v in obj.items() if k != "/ToUnicode"), key=repr))
    if isinstance(obj, ArrayObject):
        return tuple(plain(x, depth + 1) for x in obj)
    if isinstance(obj, bool) or obj is None:
        return obj
    if isinstance(obj, (int, float)):
        return round(float(obj), 4)
    if isinstance(obj, bytes):
        return obj
    return str(obj)


def text_of(hexs):
    return bytes.fromhex(hexs).decode("utf-16-be", "replace")


def private_use(hexs):
    return bool(hexs) and all(0xE000 <= ord(c) <= 0xF8FF for c in text_of(hexs))


def cmap_table(raw):
    text = raw.decode("latin-1")
    table = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", text, re.S):
        for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]*)>", block):
            table[int(src, 16)] = dst.upper()
    for block in re.findall(r"beginbfrange(.*?)endbfrange", text, re.S):
        for lo, hi, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(<[0-9A-Fa-f]*>|\[[^\]]*\])", block):
            lo, hi = int(lo, 16), int(hi, 16)
            if dst.startswith("["):
                for i, d in enumerate(re.findall(r"<([0-9A-Fa-f]*)>", dst)):
                    table[lo + i] = d.upper()
            else:
                d = dst.strip("<>")
                width = len(d)
                for i in range(hi - lo + 1):
                    table[lo + i] = format(int(d, 16) + i, f"0{width}X")
    return table


def collect(resources, fonts, xobjs, depth=0):
    """Fonts and XObjects of a resource dictionary and of its form XObjects."""
    font_dict = resources.get("/Font")
    if font_dict is not None:
        for name, ref in font_dict.get_object().items():
            font = ref.get_object()
            tu = font.get("/ToUnicode")
            fonts[(depth, str(name))] = (plain(font), None if tu is None else tu.get_object().get_data(), font)
    xo = resources.get("/XObject")
    if xo is not None:
        for name, ref in xo.get_object().items():
            obj = ref.get_object()
            if isinstance(obj, StreamObject):
                xobjs[str(name)] = (str(obj.get("/Subtype")), sha(obj.get_data()), obj)
                inner = obj.get("/Resources")
                if inner is not None and depth < 4:
                    collect(inner.get_object(), fonts, xobjs, depth + 1)


def font_programs(font):
    out = set()
    descs = [font] + [d.get_object() for d in font.get("/DescendantFonts", [])]
    for holder in descs:
        desc = holder.get("/FontDescriptor")
        if desc is None:
            continue
        for key in ("/FontFile", "/FontFile2", "/FontFile3"):
            if key in desc.get_object():
                out.add(sha(desc.get_object()[key].get_object().get_data()))
    return out


def content_streams(page):
    contents = page.get("/Contents")
    if contents is None:
        return []
    contents = contents.get_object()
    items = contents if isinstance(contents, ArrayObject) else [contents]
    return [item.get_object().get_data() for item in items]


def links(page):
    out = []
    for ref in page.get("/Annots", []) or []:
        annot = ref.get_object()
        action = annot.get("/A")
        action = action.get_object() if action is not None else {}
        target = action.get("/URI") or action.get("/D") or annot.get("/Dest")
        if isinstance(target, (ArrayObject, IndirectObject)):
            target = "<explicit destination>"
        out.append((str(annot.get("/Subtype")), tuple(round(float(x), 2) for x in annot["/Rect"]), str(target)))
    return sorted(out)


def outline_titles(items, depth=0):
    out = []
    for item in items:
        if isinstance(item, list):
            out.extend(outline_titles(item, depth + 1))
        else:
            out.append((depth, str(item.title)))
    return out


def subsequence(needle, hay):
    it = iter(hay)
    return all(any(x == y for y in it) for x in needle)


def text_pages(path):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", path, "-"], check=True, capture_output=True).stdout
    pages = [DROP.sub("", p) for p in out.decode("utf-8").split("\f")]
    while pages and not pages[-1]:
        pages.pop()
    return pages


def main(ref_path, pub_path, stamp=""):
    for label, path in (("reference", ref_path), ("public", pub_path)):
        data = open(path, "rb").read()
        print(f"{label}: {len(data)} bytes, sha256 {sha(data)}")

    print("== 1. raw stream scan")
    a, b = raw_streams(ref_path), raw_streams(pub_path)
    ca, cb = Counter(x[1] for x in a), Counter(x[1] for x in b)
    print(f"streams: reference {len(a)}, public {len(b)}, common {sum((ca & cb).values())}")
    only_ref = [x for x in a if x[1] in (ca - cb)]
    only_pub = [x for x in b if x[1] in (cb - ca)]
    print(f"only in reference: {len(only_ref)}: {dict(Counter(x[2] for x in only_ref))}")
    print(f"only in public: {len(only_pub)}: {dict(Counter(x[2] for x in only_pub))}")
    print("only in public, not a CMap or object stream:", sorted((x[0], x[2]) for x in only_pub if x[2] not in ("ToUnicode CMap", "ObjStm")))

    print("== 2. object model (pypdf)")
    ref, pub = PdfReader(ref_path), PdfReader(pub_path)
    print(f"pages: reference {len(ref.pages)}, public {len(pub.pages)}")
    ok = len(ref.pages) == len(pub.pages)
    tally = Counter()
    programs = {"reference": set(), "public": set()}
    page_programs = {"reference": set(), "public": set()}
    cmaps, gained, other_keys = {}, set(), set()
    for i, (rp, pp) in enumerate(zip(ref.pages, pub.pages), start=1):
        rfonts, rxo, pfonts, pxo = {}, {}, {}, {}
        collect(rp.get("/Resources", DictionaryObject()).get_object(), rfonts, rxo)
        collect(pp.get("/Resources", DictionaryObject()).get_object(), pfonts, pxo)
        for side, fonts in (("reference", rfonts), ("public", pfonts)):
            for (depth, _), (_, _, font) in fonts.items():
                programs[side] |= font_programs(font)
                if depth == 0:
                    page_programs[side] |= font_programs(font)
        checks = {}
        checks["mediabox"] = [float(x) for x in rp.mediabox] == [float(x) for x in pp.mediabox]
        rcs, pcs = content_streams(rp), content_streams(pp)
        rd = [sha(c) for c in rcs]
        checks["content"] = subsequence(rd, [sha(c) for c in pcs])
        checks["font dictionaries"] = all(k in pfonts and pfonts[k][0] == v[0] for k, v in rfonts.items())
        cmap_ok = True
        for key, (_, rtu, font) in rfonts.items():
            ptu = pfonts.get(key, (None, None, None))[1]
            if rtu is None and ptu is None:
                continue
            if rtu is None or ptu is None:
                cmap_ok = False
                continue
            rt, pt = cmap_table(rtu), cmap_table(ptu)
            changed = [code for code, text in rt.items() if pt.get(code) != text]
            if rtu == ptu:
                state = "identical bytes"
            elif not changed:
                state = "same table" if rt == pt else "public superset"
            elif all(private_use(rt[code]) and pt.get(code) for code in changed):
                state = "public superset, private-use targets replaced"
            else:
                state = "conflict"
                cmap_ok = False
            for code, text in pt.items():
                if code not in rt or code in changed:
                    gained.update(text_of(text))
            cmaps[(str(font.get("/BaseFont")), sha(rtu), sha(ptu))] = (state, len(rt), len(pt), len(changed))
        checks["ToUnicode"] = cmap_ok
        checks["XObjects"] = {v[:2] for v in rxo.values()} <= {v[:2] for v in pxo.values()}
        rres, pres = rp.get("/Resources", DictionaryObject()).get_object(), pp.get("/Resources", DictionaryObject()).get_object()
        checks["other entries"] = all(
            k in pres and plain(pres[k]) == plain(v) for k, v in rres.items() if k not in ("/Font", "/XObject")
        ) and all(
            k in pp and plain(pp[k]) == plain(v) for k, v in rp.items() if k not in ("/Contents", "/Resources", "/Parent", "/Annots")
        )
        other_keys.update(str(k) for k in rres if k not in ("/Font", "/XObject"))
        other_keys.update(str(k) for k in rp if k not in ("/Contents", "/Resources", "/Parent", "/Annots"))
        rlinks, plinks = links(rp), links(pp)
        checks["links"] = not (Counter(rlinks) - Counter(plinks))
        extra_links = list((Counter(plinks) - Counter(rlinks)).elements())
        for name, good in checks.items():
            tally[name] += good
        page_ok = all(checks.values())
        ok &= page_ok
        extra_cs = [c for c in pcs if sha(c) not in rd]
        extra_fonts = sorted(k for k in pfonts if k not in rfonts)
        extra_xo = sorted(k for k, v in pxo.items() if v[:2] not in {w[:2] for w in rxo.values()})
        if not page_ok or extra_cs or extra_fonts or extra_xo or extra_links:
            print(f"page {i}: {'PASS' if page_ok else 'FAIL ' + str([n for n, g in checks.items() if not g])}")
            for c in extra_cs:
                print(f"  extra content stream, {len(c)} bytes: {c[:200]!r}")
            for k in extra_fonts:
                print(f"  extra font, form depth {k[0]}, name {k[1]}: {pfonts[k][2].get('/BaseFont')}")
            for link in extra_links:
                print(f"  extra link: {link}")
            for k in extra_xo:
                print(f"  extra XObject {k} {pxo[k][0]}, {len(pxo[k][2].get_data())} bytes: {pxo[k][2].get_data()[:320]!r}")
    n = len(ref.pages)
    for name in ("mediabox", "content", "font dictionaries", "ToUnicode", "XObjects", "other entries", "links"):
        print(f"{name}: {tally[name]} of {n} pages")
    print("other entries compared:", sorted(other_keys))
    for side in ("reference", "public"):
        print(f"font programs, {side}: {len(page_programs[side])} in page resources, {len(programs[side])} with those of the figures")
    print("reference font programs missing in public:", len(programs["reference"] - programs["public"]))
    print("public font programs not in reference:", len(programs["public"] - programs["reference"]))
    ok &= not (programs["reference"] - programs["public"])
    states = Counter(v[0] for v in cmaps.values())
    print(f"distinct ToUnicode maps of the reference: {len(cmaps)}: {dict(states)}")
    for (base, _, _), (state, nr, npub, nchanged) in sorted(cmaps.items()):
        if state != "identical bytes":
            print(f"  {base}: {nr} -> {npub} entries, {nchanged} with another target")
    print(f"characters that only the public maps give: {len(gained)}")
    ro, po = outline_titles(ref.outline), outline_titles(pub.outline)
    print(f"outline: {len(ro)} / {len(po)} titles, equal: {ro == po}")
    ok &= ro == po
    info_r, info_p = ref.metadata or {}, pub.metadata or {}
    for key in sorted(set(info_r) | set(info_p)):
        if info_r.get(key) != info_p.get(key):
            print(f"info {key}: {info_r.get(key)!r} / {info_p.get(key)!r}")

    print("== 3. text (pdftotext)")
    rt, pt = text_pages(ref_path), text_pages(pub_path)
    mark = DROP.sub("", stamp)
    same = len(rt) == len(pt)
    identical, reordered, more, differing, added = [], [], [], [], Counter()
    for i, (x, y) in enumerate(zip(rt, pt), start=1):
        if i == 1 and mark:
            print("stamp found on page 1:", mark in y)
            y = y.replace(mark, "", 1)
        missing, extra = Counter(x) - Counter(y), Counter(y) - Counter(x)
        if x == y:
            identical.append(i)
        elif not missing and not extra:
            reordered.append(i)
        elif not missing and set(extra) <= gained:
            more.append(i)
            added += extra
        else:
            differing.append(i)
    print(f"text pages: reference {len(rt)}, public {len(pt)}; characters {sum(map(len, rt))} / {sum(map(len, pt))}")
    print(f"identical text: {len(identical)} pages")
    print(f"same characters, another extraction order: {reordered}")
    print(f"reference characters plus ones only the public maps give: {more}")
    print(f"  {sum(added.values())} such characters: " + " ".join(f"U+{ord(c):04X}x{k}" for c, k in sorted(added.items())))
    print("pages failing:", differing)
    ok &= same and not differing
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
