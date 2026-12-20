"""Negative controls for lower/verify_quadratic_claim.py.

Usage:  python -I controls/tamper_quadratic.py CERTIFICATE.json

Part 1.  The alterations of
research/fable_cstar_2026-12/controls/tamper_controls.py (function
`controls`) are applied to the certificate and judged by the quadratic
verifier.  They break inequality (D) or the format.  Three of them alter
only the key `claim`, which the quadratic verifier does not read; they are
skipped here and replaced in Part 2.  The hand-built one-cell certificate of
that list is given a `claim_quadratic` of 1e-12, so that only (D) can reject
it.

Part 2.  Alterations of `claim_quadratic`, and alterations of phi that keep
(D) true and lower the integral.  Two altered copies must be ACCEPTED: they
show that the rejections next to them come from the integral.
"""
import copy
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


verifier = load_module("verify_quadratic_claim",
                       HERE.parent / "lower" / "verify_quadratic_claim.py")
older = load_module("tamper_controls",
                    HERE.parent.parent / "fable_cstar_2026-12" / "controls" / "tamper_controls.py")

SKIPPED = ("claim raised by 1e-6",
           "claim replaced by the old upper endpoint",
           "claim lowered to the old lower endpoint")


def rejected(data):
    try:
        verifier.verify(data)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        return str(error)
    return None


def inherited(base):
    probe = copy.deepcopy(base)
    probe["claim"] = [1, 10 ** 12]            # the older list edits this key
    out = []
    names = set()
    for name, data in older.controls(probe):
        names.add(name)
        if name in SKIPPED:
            continue
        if "claim_quadratic" not in data:     # the hand-built one-cell certificate
            data["claim_quadratic"] = [1, 10 ** 12]
        out.append((name, data))
    missing = [name for name in SKIPPED if name not in names]
    if missing:
        raise SystemExit("the older list changed: %s" % missing)
    return out


def own(base):
    D, k = base["D"], base["k"]
    cn, cd = base["claim_quadratic"]
    negative, positive = [], []

    def edit(target, name, fn):
        data = copy.deepcopy(base)
        fn(data)
        target.append((name, data))

    def set_claim(value):
        return lambda d: d.__setitem__("claim_quadratic", value)

    def lower_phi(amount):
        def fn(d):
            d["phi"] = [v - amount for v in d["phi"]]
        return fn

    def lower_phi_and_claim(d):
        lower_phi(D // 10 ** 9)(d)
        d["claim_quadratic"] = [cn * 10 ** 9 - cd, cd * 10 ** 9]

    def lower_top(d):
        d["phi"][k] -= D // 10 ** 3

    def lower_top_and_claim(d):
        lower_top(d)
        d["claim_quadratic"] = [cn * 10 ** 3 - cd, cd * 10 ** 3]

    edit(negative, "claim_quadratic raised by one unit of its last digit", set_claim([cn + 1, cd]))
    edit(negative, "claim_quadratic raised by 1e-6", set_claim([cn * 10 ** 6 + cd, cd * 10 ** 6]))
    edit(negative, "claim_quadratic replaced by the ledger upper endpoint of C_2",
         set_claim([88581212993, 10 ** 12]))
    edit(negative, "claim_quadratic missing", lambda d: d.pop("claim_quadratic"))
    edit(negative, "claim_quadratic with zero denominator", set_claim([cn, 0]))
    edit(negative, "claim_quadratic negative", set_claim([-cn, cd]))
    edit(negative, "claim_quadratic given as a float", set_claim(cn / cd))
    edit(negative, "claim_quadratic with a boolean", set_claim([True, 10]))
    edit(negative, "claim_quadratic with three entries", set_claim([cn, cd, 1]))
    edit(negative, "phi lowered everywhere by 1e-9, claim kept", lower_phi(D // 10 ** 9))
    edit(negative, "phi lowered at the top node by 1e-3, claim kept", lower_top)
    edit(positive, "phi lowered everywhere by 1e-9, claim lowered by 1e-9", lower_phi_and_claim)
    edit(positive, "phi lowered at the top node by 1e-3, claim lowered by 1e-3",
         lower_top_and_claim)
    return negative, positive


def main(argv):
    if len(argv) != 2:
        print("usage: tamper_quadratic.py CERTIFICATE.json")
        return 2
    base = verifier.base.load(argv[1])
    failures = 0
    width = 62

    def expect_accept(name, data):
        reason = rejected(data)
        print("%-*s %s" % (width, name, "accepted" if reason is None else "REJECTED: " + reason))
        return int(reason is not None)

    def expect_reject(name, data):
        reason = rejected(data)
        print("%-*s %s" % (width, name, "ACCEPTED  <-- control failed" if reason is None
                           else "rejected: " + reason))
        return int(reason is None)

    failures += expect_accept("positive control (unaltered)", base)
    first = inherited(base)
    for name, data in first:
        failures += expect_reject(name, data)
    negative, positive = own(base)
    for name, data in negative:
        failures += expect_reject(name, data)
    for name, data in positive:
        failures += expect_accept("positive control: " + name, data)
    print("%d inherited and %d new negative controls, %d positive controls, %d failures"
          % (len(first), len(negative), len(positive) + 1, failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
