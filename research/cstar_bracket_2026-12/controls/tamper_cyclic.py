"""Negative controls for upper/verify_cyclic_certificate.py.

Usage:  python -I controls/tamper_cyclic.py CERTIFICATE.json [--fuzz N]

The verifier builds a placement (P, L) from the word and then proves the
premise (C) of Theorem U for it with check_placement.  A placement built by
the verifier always satisfies (C), so the proving step is exercised here by
handing check_placement false placements directly.

Part 1 (file level, through verify): the certificate is altered so that it
is malformed or claims too much; each altered copy must be rejected.  The
unaltered file must be accepted.

Part 2 (placement level, through check_placement): the placement that the
verifier builds for the certificate is altered so that (C) fails; each
altered placement must be rejected in the default mode and, when the
instance is small enough, with all_pairs=True.

Part 3: two hand-made placements of six marks: one valid (accepted), one
that respects every pair of neighbours but not a pair at lag 2 (rejected).

Part 4 (fuzz): random small placements are judged by check_placement in both
modes and by a separate dense oracle that evaluates (C) with rationals on
every pair.  check_placement must never accept a placement that the oracle
rejects, must accept every well-formed placement that the oracle accepts,
and its two modes must agree.

Parts 1 and 2 use the power (1 or 2) of the certificate; Parts 3 and 4 do
not depend on the certificate and are run for both powers.
"""
import copy
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "upper"))
import verify_cyclic_certificate as V  # noqa: E402

ALL_PAIRS_LIMIT = 4000        # largest n for which Part 2 also runs all_pairs


def file_verdict(data):
    try:
        V.verify(data)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        return False, str(error)
    return True, ""


OLD_LOWER = {1: [140839831359, 10**12], 2: [881834, 10**7]}


def placement_verdict(n, D, L, order, P, all_pairs, power):
    try:
        V.check_placement(n, D, L, order, P, all_pairs=all_pairs, power=power)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        return False, str(error)
    return True, ""


def file_controls(original):
    n, power = original["n"], original["power"]
    out = []

    def add(name, mutate):
        data = copy.deepcopy(original)
        mutate(data)
        out.append((name, data))

    def set_key(key, value):
        return lambda d: d.__setitem__(key, value)

    cn, cd = original["claim"]
    add("claim lowered by 1e-6", set_key("claim", [cn * 10**6 - cd, cd * 10**6]))
    add("claim lowered by 1e-9", set_key("claim", [cn * 10**9 - cd, cd * 10**9]))
    add("claim replaced by a known lower endpoint of the constant",
        set_key("claim", OLD_LOWER[power]))
    add("claim with zero denominator", set_key("claim", [cn, 0]))
    add("claim given as a float", set_key("claim", cn / cd))

    def duplicate_label(d):
        d["order"][0] = d["order"][1]
    add("a label repeated", duplicate_label)
    add("label 0 present", lambda d: d["order"].__setitem__(d["order"].index(1), 0))
    add("label n+1 present", lambda d: d["order"].__setitem__(d["order"].index(1), n + 1))
    add("boolean label", lambda d: d["order"].__setitem__(d["order"].index(1), True))
    add("float label", lambda d: d["order"].__setitem__(d["order"].index(2), 2.0))
    add("order truncated", lambda d: d["order"].pop())
    add("n lowered by one without changing the word", set_key("n", n - 1))
    add("n raised by one without changing the word", set_key("n", n + 1))

    def drop_largest(d):
        d["n"] = n - 1
        d["order"].remove(n)
    add("largest label removed and n lowered (marks rescale upwards)", drop_largest)

    def reverse_block(d):
        # sort a block of the word: a different word with the same claim
        d["order"][:n // 2] = sorted(d["order"][:n // 2])
    add("first half of the word sorted, claim kept", reverse_block)

    def swap_far(d):
        i, j = d["order"].index(1), d["order"].index(n)
        d["order"][i], d["order"][j] = d["order"][j], d["order"][i]
    add("labels 1 and n exchanged, claim kept", swap_far)
    add("scale 0", set_key("scale", 0))
    add("scale given as a float", set_key("scale", 1e9))
    add("scale above the cap", set_key("scale", V.MAX_SCALE + 1))
    add("unknown schema", set_key("schema", "ringmin-line-v1"))
    add("power missing", lambda d: d.pop("power"))
    add("power 3", set_key("power", 3))
    add("power given as a boolean", set_key("power", True))
    add("power given as a float", set_key("power", float(power)))
    if power == 2:
        # the marks i/n need more room than the marks (i/n)^2
        add("power changed from 2 to 1, claim kept", set_key("power", 1))
    return out


def short(n, D, i, j, arc, power):
    """True when an arc of `arc` units is too short for the labels i and j."""
    if power == 1:
        return n * n * arc * arc < i * j * D * D
    return n * n * arc < i * j * D


def tight_forward_index(n, D, order, P, power):
    """An index k whose forward arc to k+1 is within 2 units of the bound."""
    for k in range(n - 1):
        if short(n, D, order[k], order[k + 1], P[k + 1] - P[k] - 2, power):
            return k
    raise RuntimeError("no tight neighbouring pair found")


def placement_controls(n, D, L, order, P, power):
    out = []

    def add(name, new_L=None, new_order=None, new_P=None, new_D=None):
        out.append((name, D if new_D is None else new_D, L if new_L is None else new_L,
                    order if new_order is None else new_order, P if new_P is None else new_P))

    add("circumference lowered by one part in a thousand", new_L=L - L // 1000)
    add("circumference lowered by 1/10", new_L=L - D // 10)
    add("circumference lowered by 1/1000", new_L=L - D // 1000)
    add("circumference lowered below 1", new_L=D - 1)
    k = tight_forward_index(n, D, order, P, power)
    Q = list(P)
    Q[k + 1] -= 2
    add("a point moved 2 units towards a tight predecessor", new_P=Q)
    Q = list(P)
    Q[k] += 2
    add("a point moved 2 units towards a tight successor", new_P=Q)
    Q = list(P)
    Q[n - 1] = L - 1 + P[0]
    add("last point pushed against the seam (backward arc only)", new_P=Q)
    O = list(order)
    i, j = O.index(1), O.index(n)
    O[i], O[j] = O[j], O[i]
    add("labels 1 and n exchanged, coordinates kept", new_order=O)
    O = list(order)
    i, j = O.index(n // 7 + 1), O.index(n - n // 9)
    O[i], O[j] = O[j], O[i]
    add("a small and a large label exchanged, coordinates kept", new_order=O)
    Q = list(P)
    Q[3], Q[4] = Q[4], Q[3]
    add("two coordinates out of order", new_P=Q)
    Q = list(P)
    Q[4] = Q[3]
    add("two equal coordinates", new_P=Q)
    Q = list(P)
    Q[n - 1] = L
    add("last coordinate equal to L", new_P=Q)
    Q = list(P)
    Q[0] = -1
    add("negative first coordinate", new_P=Q)
    add("all coordinates and L scaled by 999/1000",
        new_P=[p * 999 // 1000 for p in P], new_L=L * 999 // 1000)
    add("denominator D doubled (all lengths halved)", new_D=2 * D)
    add("positions truncated", new_P=P[:-1])
    return out


def chain_placement(order, n, scale, respect_all_pairs, power):
    """Hand-made placement: neighbours at their bound (plus all pairs if asked)."""
    D = n * scale

    def weight(i, j):
        if power == 1:
            return 1 + isqrt(i * j * scale * scale - 1)    # ceil(scale*sqrt(ij))
        return -(-i * j * scale // n)                      # ceil(scale*ij/n)
    P = [0]
    for k in range(1, len(order)):
        best = P[k - 1] + weight(order[k - 1], order[k])
        if respect_all_pairs:
            for p in range(k - 1):
                best = max(best, P[p] + weight(order[p], order[k]))
        P.append(best)
    return D, P[-1] + D, P                                  # closing arc of length 1


def oracle(n, D, L, order, P, power):
    """Premise (C) of Theorem U, on every pair, with rationals."""
    B = Fraction(L, D)
    if B < 1:
        return False
    x = [Fraction(p, D) for p in P]
    for a in range(n):
        if not 0 <= x[a] < B:
            return False
        for b in range(a + 1, n):
            gap = abs(x[a] - x[b])
            need = Fraction(order[a] * order[b], n * n)    # the product of the marks if power = 2,
            if power == 1:                                 # its square root squared if power = 1
                if gap * gap < need or (B - gap) * (B - gap) < need:
                    return False
            elif gap < need or B - gap < need:
                return False
    return True


def fuzz(count, seed, power):
    rng = random.Random(seed)
    stats = {"instances": 0, "accepted": 0, "oracle_true": 0,
             "unsound": 0, "mode_mismatch": 0, "incomplete": 0}
    for _ in range(count):
        n = rng.randint(2, 7)
        scale = rng.choice([7, 50, 1000])
        order = list(range(1, n + 1))
        rng.shuffle(order)
        D, L, P = chain_placement(order, n, scale, True, power)
        # shrink or stretch a few things at random
        for _ in range(rng.randint(0, 3)):
            what = rng.random()
            k = rng.randrange(n)
            if what < 0.45:
                P[k] += rng.randint(-3, 3) * rng.choice([1, scale // 5 + 1])
            elif what < 0.75:
                L += rng.randint(-D, 3) * rng.choice([0, 1])
            elif what < 0.9:
                j = rng.randrange(n)
                order[k], order[j] = order[j], order[k]
            else:
                L = P[-1] + rng.randint(1, D)
        fast, _ = placement_verdict(n, D, L, order, P, False, power)
        full, _ = placement_verdict(n, D, L, order, P, True, power)
        well_formed = (P[0] >= 0 and all(P[i] < P[i + 1] for i in range(n - 1))
                       and P[-1] < L)
        truth = well_formed and oracle(n, D, L, order, P, power)
        stats["instances"] += 1
        stats["accepted"] += fast
        stats["oracle_true"] += truth
        stats["unsound"] += (fast and not truth) or (full and not truth)
        stats["mode_mismatch"] += fast != full
        stats["incomplete"] += truth and not fast
    return stats


def main(argv):
    path = argv[1]
    fuzz_count = int(argv[argv.index("--fuzz") + 1]) if "--fuzz" in argv else 4000
    original = V.load(path)
    failures = 0
    width = 62

    def report(name, bad, text):
        print("%-*s %s" % (width, name, text))
        return int(bad)

    # Part 1
    ok, why = file_verdict(original)
    failures += report("positive control (unaltered file)", not ok,
                       "accepted" if ok else "REJECTED: " + why)
    cases = file_controls(original)
    for name, data in cases:
        ok, why = file_verdict(data)
        failures += report(name, ok, "ACCEPTED (control failed)" if ok else "rejected: " + why)
    text = Path(path).read_text(encoding="utf-8")
    scratch = HERE / "_duplicate_key_scratch.json"
    scratch.write_text(text.replace('"n":', '"n":2,"n":', 1), encoding="utf-8")
    try:
        V.load(str(scratch))
        failures += report("duplicate key n", True, "ACCEPTED (control failed)")
    except ValueError as error:
        failures += report("duplicate key n", False, "rejected: " + str(error))
    finally:
        scratch.unlink()
    file_count = len(cases) + 1

    # Part 2
    n, order, power = original["n"], original["order"], original["power"]
    D, L, P = V.build_placement(n, original["scale"], order, power)
    modes = (False, True) if n <= ALL_PAIRS_LIMIT else (False,)
    for mode in modes:
        ok, why = placement_verdict(n, D, L, order, P, mode, power)
        failures += report("positive control (built placement), all_pairs=%s" % mode, not ok,
                           "accepted" if ok else "REJECTED: " + why)
    # a rotation of the circle is still a valid placement
    rotated = [p + (L - P[n - 1] - 1) for p in P]
    for mode in modes:
        ok, why = placement_verdict(n, D, L, order, rotated, mode, power)
        failures += report("positive control (placement rotated up to L-1), all_pairs=%s" % mode,
                           not ok, "accepted" if ok else "REJECTED: " + why)
    placements = placement_controls(n, D, L, order, P, power)
    for name, d2, l2, o2, p2 in placements:
        accepted = False
        why = ""
        for mode in modes:
            ok, reason = placement_verdict(n, d2, l2, o2, p2, mode, power)
            accepted = accepted or ok
            why = why or reason
        failures += report(name, accepted,
                           "ACCEPTED (control failed)" if accepted else "rejected: " + why)

    # Parts 3 and 4, for both powers
    word = [6, 1, 5, 2, 4, 3]
    fuzz_failures = 0
    fuzz_instances = 0
    for pw in (1, 2):
        good = chain_placement(word, 6, 10**6, True, pw)
        bad = chain_placement(word, 6, 10**6, False, pw)
        for mode in (False, True):
            ok, why = placement_verdict(6, good[0], good[1], word, good[2], mode, pw)
            failures += report("power %d, hand-made n=6, all pairs respected, all_pairs=%s"
                               % (pw, mode),
                               not ok or not oracle(6, good[0], good[1], word, good[2], pw),
                               "accepted" if ok else "REJECTED: " + why)
            ok, why = placement_verdict(6, bad[0], bad[1], word, bad[2], mode, pw)
            failures += report("power %d, hand-made n=6, neighbours only, all_pairs=%s"
                               % (pw, mode),
                               ok or oracle(6, bad[0], bad[1], word, bad[2], pw),
                               "ACCEPTED (control failed)" if ok else "rejected: " + why)
        stats = fuzz(fuzz_count, 20261219, pw)
        print("fuzz, power %d: %s" % (pw, json.dumps(stats)))
        fuzz_failures += stats["unsound"] + stats["mode_mismatch"] + stats["incomplete"]
        fuzz_instances += stats["instances"]
    failures += fuzz_failures
    print("%d file controls, %d placement controls, 4 hand-made placements, "
          "%d fuzz instances, %d failures"
          % (file_count, len(placements), fuzz_instances, failures))
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
