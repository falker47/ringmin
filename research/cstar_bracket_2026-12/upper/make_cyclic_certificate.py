"""Packaging (untrusted) of a cyclic word as an upper certificate for C_*.

Reads a cyclic word {"n": n, "order": [...], "power": p} (for instance the
output of cyc_search.cjs; when "power" is absent, the option recorded by the
search, else 1), computes a circumference for
it with its own copy of the integer recursion

    X_k = max_{p < k} ( X_p + W ),   W = ceil(scale * sqrt(i_p i_k))   (p = 1)
                                     W = ceil(scale * i_p i_k / n)     (p = 2),

and writes the file read by verify_cyclic_certificate.py: schema, n, scale,
the word and a 12-digit claim.  The verifier shares no code with this file,
rebuilds the placement and proves every pair inequality; nothing printed
here is evidence.

Usage:
    python make_cyclic_certificate.py WORD.json OUT.json [NOTE]
NOTE is free text stored under provenance.
"""
import json
import math
import sys

SCHEMA = "ringmin-cstar-cyclic-v1"
SCALE = 10 ** 9
PI_LOW = 3141592653589793238462643383279502884      # floor(pi * 10^36)


def circumference(order, scale, power):
    """Growth per period of the integer recursion, second to third period."""
    n = len(order)
    D = n * scale
    X = [0] * (3 * n)
    for k in range(1, 3 * n):
        label = order[k % n]
        best = 0
        p = k - 1
        while p >= 0:
            if X[p] + D <= best:
                break                      # every weight is at most D
            product = label * order[p % n]
            if power == 1:
                gap = math.isqrt(product * scale * scale - 1) + 1
            else:
                gap = (product * scale + n - 1) // n
            best = max(best, X[p] + gap)
            p -= 1
        X[k] = best
    growth = [X[2 * n + k] - X[n + k] for k in range(n)]
    return D, max(growth), min(growth)


def main(argv):
    if len(argv) not in (3, 4):
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as handle:
        source = json.load(handle)
    order = source["order"]
    n = len(order)
    if sorted(order) != list(range(1, n + 1)):
        raise ValueError("the word is not a permutation of 1..n")
    options = (source.get("search") or {}).get("options") or {}
    power = source.get("power", options.get("power", 1))
    if power not in (1, 2):
        raise ValueError("power must be 1 or 2")
    D, L, low = circumference(order, SCALE, power)
    digits = 12
    # a 12-digit decimal above L / (pi_low * n * D), with one spare unit
    claim_num = L * 10 ** digits * 10 ** 36 // (PI_LOW * n * D) + 2
    provenance = {"packager": "make_cyclic_certificate.py",
                  "search": source.get("search")}
    if len(argv) == 4:
        provenance["note"] = argv[3]
    data = {"schema": SCHEMA, "n": n, "power": power, "scale": SCALE, "order": order,
            "claim": [claim_num, 10 ** digits], "provenance": provenance}
    with open(argv[2], "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, separators=(",", ":"))
        handle.write("\n")
    print(json.dumps({"out": argv[2], "n": n, "power": power, "L_over_D": L / D,
                      "periodic": low == L, "claim": claim_num / 10 ** digits}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
