"""Compare the source archive arXiv serves with the package tarball.

Usage: python -I compare_source_archive.py PACKAGE.tar.gz PUBLIC.tar.gz [FILE ...]

Both archives are read in memory; nothing is extracted. Every regular
member is compared by name and SHA-256. A member named *.json whose bytes
differ is parsed on both sides and reported as SAME JSON when the two
values are equal: arXiv writes 00README.json again with its own spacing.
Each extra FILE is an ancillary file downloaded on its own from arXiv; it
must have the digest of a member of PACKAGE under anc/.

Exit code 0 when the two archives hold the same files, each EQUAL or SAME
JSON, and every extra FILE is matched.
"""

import hashlib
import json
import sys
import tarfile


def members(path):
    out = {}
    with tarfile.open(path, "r:*") as tar:
        for m in tar.getmembers():
            if m.isfile():
                out[m.name.removeprefix("./")] = tar.extractfile(m).read()
    return out


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main(pkg_path, pub_path, *extra):
    pkg, pub = members(pkg_path), members(pub_path)
    print(f"package: {len(pkg)} files; public: {len(pub)} files")
    ok = True
    for name in sorted(set(pkg) | set(pub)):
        a, b = pkg.get(name), pub.get(name)
        if a is None or b is None:
            state = "ONLY PUBLIC" if a is None else "ONLY PACKAGE"
        elif a == b:
            state = "EQUAL"
        elif name.endswith(".json") and json.loads(a) == json.loads(b):
            state = "SAME JSON"
        else:
            state = "DIFFERENT"
        ok &= state in ("EQUAL", "SAME JSON")
        digests = "/".join(dict.fromkeys(sha(x)[:12] for x in (a, b) if x is not None))
        print(f"  {state:12} {name} {digests}")
    anc = {sha(v): k for k, v in pkg.items() if k.startswith("anc/")}
    for path in extra:
        digest = sha(open(path, "rb").read())
        ok &= digest in anc
        print(f"ancillary {path}: {digest[:12]} -> {anc.get(digest, 'NO MATCH')}")
    print("RESULT:", "ALL EQUAL" if ok else "DIFFERENCES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
