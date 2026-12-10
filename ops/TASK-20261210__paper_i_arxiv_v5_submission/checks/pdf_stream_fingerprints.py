"""Fingerprint every stream of a PDF after FlateDecode.

Usage: python pdf_stream_fingerprints.py FILE.pdf

For each `stream ... endstream` block the bytes are inflated with zlib when
possible (raw bytes otherwise). The fingerprint is the first six bytes of
the SHA-256 digest of those bytes, as a decimal integer. The output is a
JSON list of [length, fingerprint] pairs in file order, mirrored exactly by
the in-browser JavaScript used on the arXiv preview.
"""

import hashlib
import json
import re
import sys
import zlib

STREAM = re.compile(rb">>\s*stream(\r\n|\n)")


def streams(data):
    pos = 0
    while True:
        m = STREAM.search(data, pos)
        if not m:
            return
        start = m.end()
        end = data.find(b"endstream", start)
        if end < 0:
            return
        body = data[start:end]
        if body.endswith(b"\r\n"):
            body = body[:-2]
        elif body.endswith(b"\n") or body.endswith(b"\r"):
            body = body[:-1]
        yield body
        pos = end + 9


def decoded(body):
    try:
        return zlib.decompressobj().decompress(body)
    except zlib.error:
        return body


def fp(raw):
    return int.from_bytes(hashlib.sha256(raw).digest()[:6], "big")


def main(path):
    data = open(path, "rb").read()
    out = []
    for body in streams(data):
        raw = decoded(body)
        out.append([len(raw), fp(raw)])
    print(json.dumps(out, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1])
