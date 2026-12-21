"""Value of Model 1 and its test against the certified enclosure of C_*.

Usage:  python -B model_value.py

WHAT COUNTS AS A REFUTATION (written before this script was first run)

  R1  Model 1 claims to describe an optimal structure.  The certified
      enclosure is 0.140859570128 <= C_* <= 0.140862974434.  If the value
      C_1 = E_1/pi of the model lies outside it, the model is excluded:
      below the lower endpoint it describes no placement at all, above the
      upper endpoint it describes a placement that is not optimal.
  R2  The closed form must agree with a direct quadrature of the cost
      density of the model to 1e-25, and the dual integral of the potentials
      of the model must give the same number.  A disagreement is an error in
      the derivation, not a property of C_*.
  R3  (checked by model_words.py)  Words built from the model must have a
      float span n E_1 + O(1).  A span that exceeds n E_1 by a term growing
      with n excludes the model as a description of a feasible structure.

The script evaluates with mpmath at 40 digits.  It needs no random numbers.
The decimal expansion printed here is a numerical evaluation of a closed
form; the enclosure it is compared with is the certified one.
"""
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 40

LOWER = Fraction(140859570128, 10 ** 12)
UPPER = Fraction(140862974434, 10 ** 12)


def E1_closed():
    return mp.mpf(1) / 4 + mp.sqrt(3) * mp.pi / 36 + mp.sqrt(3) / 6 * mp.asin(mp.mpf(1) / 7)


def cost_density(h):
    """Cost per unit of mark at a high mark h in [4/7, 1] (NOTE.md Section 5.3)."""
    return h / 4 + mp.mpf(3) / 2 * mp.sqrt(h * (1 - 3 * h / 4))


def a_pot(x):
    """Potential of a backbone mark of sign x in [1/2, 1]."""
    sm = 2 / mp.sqrt(7)
    if x >= sm:
        return mp.mpf(2) / 7 + mp.quad(lambda t: mp.sqrt(1 - 3 * t * t / 4), [sm, x])
    return mp.mpf(2) / 7 - mp.quad(lambda s: mp.sqrt(4 * (1 - s * s) / 3), [x, sm])


def R_pot(f):
    """Potential of a hosted mark of sign f in [1/sqrt 7, 1/2]."""
    return 4 * f * f - 2 * a_pot(2 * f)


def family(a0):
    """Cost of the variant with lowest hosted-in-contact mark a0 >= 1/7.

    Marks h >= 4 a0 keep the two branches of Model 1; the marks between
    (1 + a0)/2 and 4 a0 are paired as h <-> 1 + a0 - h.
    """
    am = (1 + a0) / 2
    top = mp.quad(cost_density, [4 * a0, 1])
    mid = mp.quad(lambda h: 2 * mp.sqrt(h * (1 + a0 - h)), [am, 4 * a0]) if 4 * a0 > am else 0
    return top + mid


def main():
    print(__doc__.split("Usage")[0].strip())
    print()
    print("criteria R1 and R2 are evaluated below; R3 is the job of model_words.py")
    print()
    E1 = E1_closed()
    C1 = E1 / mp.pi
    print("closed form   E_1 = 1/4 + sqrt(3) pi/36 + (sqrt(3)/6) asin(1/7)")
    print("              E_1 = %s" % mp.nstr(E1, 30))
    print("              C_1 = E_1/pi = 1/(4 pi) + sqrt(3)/36 + sqrt(3) asin(1/7)/(6 pi)")
    print("              C_1 = %s" % mp.nstr(C1, 30))
    print()

    # R2: quadrature of the primal cost density
    quad = mp.quad(cost_density, [mp.mpf(4) / 7, mp.mpf(13) / 20, mp.mpf(4) / 5, 1])
    print("R2  quadrature of the cost density on [4/7, 1]: %s" % mp.nstr(quad, 30))
    print("    closed form minus quadrature: %s" % mp.nstr(E1 - quad, 5))
    ok2a = abs(E1 - quad) < mp.mpf(10) ** -25
    # R2: dual integral  int_{1/4}^1 2 a(sqrt u) du + int_{1/7}^{1/4} R(sqrt u) du
    sm, f0 = 2 / mp.sqrt(7), 1 / mp.sqrt(7)
    dual = (mp.quad(lambda x: 2 * a_pot(x) * 2 * x, [mp.mpf(1) / 2, sm, 1])
            + mp.quad(lambda f: R_pot(f) * 2 * f, [f0, mp.mpf(1) / 2]))
    print("    dual integral of the potentials (a, R):     %s" % mp.nstr(dual, 30))
    print("    closed form minus dual integral: %s" % mp.nstr(E1 - dual, 5))
    ok2b = abs(E1 - dual) < mp.mpf(10) ** -25
    print("    a(1) = %s   (E_1 - a(1) = %s: the top mark is charged 2 E_1)"
          % (mp.nstr(a_pot(mp.mpf(1)), 30), mp.nstr(E1 - a_pot(mp.mpf(1)), 5)))
    print("    a(1/2) = %s, R(1/2) = %s, R(1/sqrt 7) = %s"
          % (mp.nstr(a_pot(mp.mpf(1) / 2), 20), mp.nstr(R_pot(mp.mpf(1) / 2), 20),
             mp.nstr(R_pot(f0), 5)))
    print("    R2 %s" % ("passed" if ok2a and ok2b else "FAILED"))
    print()

    # R1: the enclosure
    lower = mp.mpf(LOWER.numerator) / LOWER.denominator
    upper = mp.mpf(UPPER.numerator) / UPPER.denominator
    print("R1  certified enclosure   %s <= C_* <= %s" % (mp.nstr(lower, 12), mp.nstr(upper, 12)))
    print("    C_1 - lower endpoint = %s" % mp.nstr(C1 - lower, 6))
    print("    upper endpoint - C_1 = %s" % mp.nstr(upper - C1, 6))
    inside = lower <= C1 <= upper
    print("    R1 %s: C_1 is %s the enclosure" % ("passed" if inside else "FAILED",
                                              "inside" if inside else "OUTSIDE"))
    print("    position in the enclosure: %.4f of its width above the lower endpoint"
          % float((C1 - lower) / (upper - lower)))
    print("    error of the evaluation: below 1e-30 (40-digit arithmetic), against a width 3.40e-6")
    print()

    # the neighbouring variants
    print("variants: lowest mark in contact a0 (Model 1 is a0 = 1/7)")
    print("    a0          cost F(a0)                       F(a0) - E_1")
    for a0 in [mp.mpf(1) / 7, mp.mpf("0.1433"), mp.mpf("0.14378"), mp.mpf("0.1444"),
               mp.mpf("0.15"), mp.mpf("0.16"), mp.mpf("0.17"), mp.mpf("0.2"), mp.mpf("0.25")]:
        value = family(a0)
        print("    %s  %s  %s" % (mp.nstr(a0, 8).ljust(10), mp.nstr(value, 22), mp.nstr(value - E1, 4)))
    print("    (a0 = 1/4 is the terminal chain on [1/4, 1]; the certified lower value")
    print("     is E >= %s)" % mp.nstr(lower * mp.pi, 12))
    return 0 if (inside and ok2a and ok2b) else 1


if __name__ == "__main__":
    raise SystemExit(main())
