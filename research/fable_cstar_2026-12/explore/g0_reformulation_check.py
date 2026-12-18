"""Goal 0: the envelope reformulation reproduces recursion (2).

Recursion (2) of research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md:
    x_1 = 0,  x_i = max_{j<i} [x_j + sqrt(w_i w_j)],  ell(w) = x_N.

Envelope form, with signs s = sqrt(w):
    state   G(u) = max_j (-d_j + s_j u)      (G = 0 initially)
    cost    G(s)
    update  T_s(G)(u) = max(G(u) - G(s), s u)

Checks
  A. exact (Fraction) equality on random words with rational signs;
  B. float agreement on random words with marks uniform in [0,1];
  C. the n = 3200 witness of paper_assets/line_upper;
  D. the increasing order: ell/n -> 1/2;
  E. size of the live envelope along the witness.

Standard library plus numpy. Nothing here is a certificate.
"""
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
EXACT_WORDS = 400
FLOAT_WORDS = 60


def load_witness():
    """The n = 3200 line witness of paper_assets/line_upper (parsed JSON)."""
    path = ROOT / "paper_assets/line_upper/certificates/p1_n03200.json"
    return json.loads(path.read_text(encoding="utf-8"))


def ell_recursion(signs):
    """Recursion (2), all pairs, exact for Fraction input."""
    xs = []
    for i, s in enumerate(signs):
        xs.append(max((xs[j] + signs[j] * s for j in range(i)), default=0))
    return xs[-1] if xs else 0


def ell_recursion_np(signs):
    """Recursion (2), all pairs, in float64."""
    signs = np.asarray(signs, dtype=np.float64)
    xs = np.zeros(len(signs))
    for i in range(1, len(signs)):
        xs[i] = np.max(xs[:i] + signs[:i] * signs[i])
    return float(xs[-1]) if len(signs) else 0.0


def envelope_steps(signs):
    """Envelope recursion: yields (cost, lines) after each step.

    A line (d, slope) means -d + slope*u.  The cost is never negative, since
    the newest line has d = 0.  A line is dropped once it lies below the
    newest line at u = 1 (it already does at u = 0).  Exact for Fraction
    input, plain float arithmetic otherwise.
    """
    lines = []
    for s in signs:
        cost = max((-d + sl * s for d, sl in lines), default=0)
        lines = [(d + cost, sl) for d, sl in lines if -(d + cost) + sl > s]
        lines.append((0, s))
        yield cost, lines


def ell_envelope(signs):
    """Sum of the step costs G(s), added in order."""
    total = 0
    for cost, _ in envelope_steps(signs):
        total += cost
    return total


def envelope_stats(signs):
    """Live lines, and lines on the upper envelope of [0,1], after each step."""
    us = np.linspace(0.0, 1.0, 2049)
    live, hull = [], []
    for _, lines in envelope_steps(signs):
        d, sl = (np.array(column, dtype=float) for column in zip(*lines))
        vals = -d[:, None] + sl[:, None] * us[None, :]
        live.append(len(lines))
        hull.append(len(set(np.argmax(vals, axis=0).tolist())))
    return live, hull


def main():
    rng = random.Random(20261218)
    out = {}

    # A. exact check, rational signs
    bad = 0
    for _ in range(EXACT_WORDS):
        n = rng.randint(1, 40)
        den = rng.choice([7, 60, 997])
        signs = [Fraction(rng.randint(0, den), den) for _ in range(n)]
        bad += ell_recursion(signs) != ell_envelope(signs)
    out["A_exact_words"] = EXACT_WORDS
    out["A_exact_mismatches"] = bad

    # B. float check, uniform marks
    worst = 0.0
    for _ in range(FLOAT_WORDS):
        n = rng.randint(50, 600)
        signs = [math.sqrt(rng.random()) for _ in range(n)]
        a = ell_recursion_np(signs)
        worst = max(worst, abs(a - ell_envelope(signs)) / max(1.0, a))
    out["B_float_words"] = FLOAT_WORDS
    out["B_worst_relative_gap"] = worst

    # C. the n = 3200 witness
    cert = load_witness()
    n = cert["n"]
    signs = [math.sqrt(k / n) for k in cert["order"]]
    a = ell_recursion_np(signs)
    b = ell_envelope(signs)
    live, hull = envelope_stats(signs)
    span_cert = cert["span_numerator"] / cert["D"]
    out["C_n"] = n
    out["C_ell_recursion"] = a
    out["C_ell_envelope"] = b
    out["C_span_certificate"] = span_cert
    out["C_abs_gap_recursion_envelope"] = abs(a - b)
    out["C_abs_gap_to_certificate"] = abs(a - span_cert)
    out["C_span_over_pi_n"] = a / (math.pi * n)
    out["E_live_lines_max"] = max(live)
    out["E_live_lines_mean"] = float(np.mean(live))
    out["E_hull_lines_max"] = max(hull)
    out["E_hull_lines_mean"] = float(np.mean(hull))

    # D. increasing order
    rows = []
    for m in (100, 1000, 4000):
        inc = ell_envelope([math.sqrt(k / m) for k in range(1, m + 1)])
        rows.append((m, inc / m))
    out["D_increasing_order_ell_over_n"] = rows

    json.dump(out, sys.stdout, indent=1)
    print()
    ok = (bad == 0 and worst < 1e-12 and abs(a - b) < 1e-9
          and abs(a - span_cert) < 1e-6
          and abs(rows[-1][1] - 0.5) < 1e-6)
    print("GOAL0", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
