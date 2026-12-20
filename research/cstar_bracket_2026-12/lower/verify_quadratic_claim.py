"""Exact verifier for a second-neighbour lower certificate of C_2.

Standard library only; run as  python -I -S verify_quadratic_claim.py FILE.

What is proved when this program prints PASS (NOTE.md, Theorem Q):

    C_2 >= (1/pi) * int_{s0}^{1} phi(s) ds  >=  claim_quadratic,

for the continuous piecewise-linear phi stored in the file.  The premise is
the same inequality (D) as for C_*,

    (D)  max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u)
         for all t, s, u in [s0, 1];

only the integral changes: the marks (i/n)^2 have signs i/n, uniform on
[0,1], instead of signs sqrt(i/n) with density 2 s ds.

Checks
  V1-V3  types, grid and inequality (D) on every cell, by the verifier of
         research/fable_cstar_2026-12/cert/verify_m2_certificate.py, which
         is loaded from its file and not modified.  Its checks V1 to V3 do
         not read the key `claim`.  Its V4 and V5 concern C_* (the integral
         against 2 s ds and a threshold for it) and are made vacuous here:
         it is called on a copy of the data whose `claim` is PROBE, with its
         module constant THRESHOLD set to 0.  It then only requires
         int 2 s phi ds >= PROBE * pi, which is not used below.
  V4q    J2 = int_{s0}^{1} phi(s) ds exactly (trapezoid rule on each cell,
         exact for a piecewise-linear function) and
         claim_quadratic * pi_upper <= J2.
"""
from fractions import Fraction
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "verify_m2_certificate",
    HERE.parent.parent / "fable_cstar_2026-12" / "cert" / "verify_m2_certificate.py")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)
base.THRESHOLD = Fraction(0)          # see V1-V3 above; this copy of the module is private

PROBE = [1, 10 ** 12]


def require(cond, reason):
    if not cond:
        raise ValueError(reason)


def is_int(x):
    return type(x) is int


def verify(data, paranoid=False):
    require(type(data) is dict, "the certificate must be an object")
    claim = data.get("claim_quadratic")
    require(type(claim) is list and len(claim) == 2 and all(is_int(v) for v in claim)
            and claim[0] > 0 and claim[1] > 0,
            "claim_quadratic must be [numerator, denominator]")
    claim = Fraction(claim[0], claim[1])
    # V1-V3: inequality (D) for (phi, h) on [s0, 1]^3
    probe = dict(data)
    probe["claim"] = list(PROBE)
    out = base.verify(probe, paranoid=paranoid)
    # V4q (types and sizes of nodes, phi, Q, D were checked by V1 and V2)
    N, PHI, Q, D, k = data["nodes"], data["phi"], data["Q"], data["D"], data["k"]
    total = Fraction(0)
    for e in range(k):
        total += Fraction(N[e + 1] - N[e], Q) * Fraction(PHI[e] + PHI[e + 1], 2 * D)
    up = base.pi_upper()
    require(claim * up <= total, "claim_quadratic exceeds the certified value")
    return {"k": k, "s0": out["s0"], "depth": out["depth"], "stats": out["stats"],
            "J2": total, "bound": total / up, "claim": claim}


def main(argv):
    paranoid = "--paranoid" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        print("usage: verify_quadratic_claim.py [--paranoid] FILE...")
        return 2
    failed = False
    for path in files:
        try:
            out = verify(base.load(path), paranoid=paranoid)
        except (ValueError, OSError, KeyError, TypeError, IndexError) as error:
            print("FAIL %s: %s" % (path, error))
            failed = True
            continue
        st = out["stats"]
        print("PASS %s" % path)
        print("  s0 = %s, k = %d, max_depth = %d" % (out["s0"], out["k"], out["depth"]))
        print("  cells %d = fast-P0 %d + P0 %d + P1 %d + subdivided %d; "
              "boxes %d, deepest level %d"
              % (st["cells"], st["fast"], st["p0"], st["p1"], st["split"],
                 st["boxes"], st["deepest"]))
        print("  J2 = int phi ds             >= %s" % base.decimal_floor(out["J2"], 15))
        print("  J2 / pi_upper               >= %s" % base.decimal_floor(out["bound"], 15))
        print("  claim (lower bound on C_2)   = %s" % base.decimal_floor(out["claim"], 15))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
