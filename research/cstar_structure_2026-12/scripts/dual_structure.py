"""Reading the lower certificate (float analysis, NOTE.md Section 4).

Usage:  python -B dual_structure.py

Reads research/cstar_bracket_2026-12/lower/m2_s0_19over50_k192_d6.json, the
pair (phi, h) certified for inequality (D) of the December 18 note,

    (D)  max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u),

and prints
  1. phi against the charge phi_1 of Model 1 (common.phi_model);
  2. the node triples (t, s, u) at which (D) is tight, by branch of the max;
  3. for a list of signs u, the signs s that precede u in a tight triple,
     against the pairs of Model 1;
  4. the slack of (D) along the certified cyclic words: where the stored pair
     pays less than the word.

Float arithmetic on the stored integers.  The certified statement about this
file is the one of its exact verifier; nothing here adds to it.
"""
import json
import math

import numpy as np

from common import (C_LOWER, E1, F_0, LOWER_CERT, S_M, load_cyclic_word,
                    phi_model)


def load_certificate():
    with open(LOWER_CERT, encoding="utf-8") as handle:
        data = json.load(handle)
    D = data["D"]
    sigma = np.array(data["nodes"], dtype=float) / data["Q"]
    phi = np.array(data["phi"], dtype=float) / D
    h = np.array(data["h"], dtype=float) / D
    return sigma, phi, h


def integral_2s(sigma, values):
    """int 2 s g(s) ds for a piecewise-linear g given at the nodes."""
    left, right = sigma[:-1], sigma[1:]
    step = right - left
    return float(np.sum(step * ((2 * left + right) / 3 * values[:-1]
                                + (left + 2 * right) / 3 * values[1:])))


def ranges(indices):
    """Consecutive runs of a sorted list of integers."""
    out = []
    for i in indices:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out


def main():
    sigma, phi, h = load_certificate()
    k = len(sigma) - 1
    print("certificate: k = %d, s0 = %.6f (mark %.6f), nodes spaced %.6f"
          % (k, sigma[0], sigma[0] ** 2, sigma[1] - sigma[0]))
    J = integral_2s(sigma, phi)
    print("J = int 2 s phi ds = %.12f   J/pi = %.12f   (certified claim %.12f)"
          % (J, J / math.pi, C_LOWER))
    print("Model 1: E_1 = %.12f   E_1 - J = %.3e" % (E1, E1 - J))

    # 1. phi against Model 1
    model = np.array([phi_model(s) for s in sigma])
    print("\n1. phi (certificate) against phi_1 (Model 1)")
    print("   sign     mark     phi        phi_1      phi - phi_1")
    picks = sorted(set([0, 1, 2, 4, 8, 12, 16, 24, 32, 40] + list(range(48, k + 1, 16)) + [k]))
    for j in picks:
        print("   %.5f  %.5f  %.8f  %.8f  %+.2e"
              % (sigma[j], sigma[j] ** 2, phi[j], model[j], phi[j] - model[j]))
    diff = phi - model
    for name, mask in [("all nodes", sigma > 0),
                       ("marks below 0.17", sigma ** 2 < 0.17),
                       ("marks in [0.17, 0.25)", (sigma ** 2 >= 0.17) & (sigma < 0.5)),
                       ("marks in [0.25, 0.50)", (sigma >= 0.5) & (sigma ** 2 < 0.50)),
                       ("marks in [0.50, 0.68)", (sigma ** 2 >= 0.50) & (sigma ** 2 < 0.68)),
                       ("marks in [0.68, 1]", sigma ** 2 >= 0.68)]:
        print("   %-22s  max |phi - phi_1| = %.2e   mean (phi - phi_1) = %+.2e"
              % (name, np.abs(diff[mask]).max(), diff[mask].mean()))
    print("   phi(1)/2 = %.9f,  phi_1(1)/2 = %.9f = E_1" % (phi[k] / 2, model[k] / 2))
    print("   int 2 s (phi_1 - phi) ds on the grid = %.3e" % integral_2s(sigma, model - phi))

    # 2. tight node triples
    t = sigma[:, None, None]
    s = sigma[None, :, None]
    u = sigma[None, None, :]
    chain = s * u
    skip = t * u - s * t
    slack = np.maximum(chain, skip) + h[None, :, :] - h[:, :, None] - phi[None, None, :]
    print("\n2. slack of (D) at the %d^3 node triples: min %.3e" % (k + 1, slack.min()))
    for tol in (1e-11, 1e-9, 1e-7):
        print("   triples with slack < %.0e: %d" % (tol, int((slack < tol).sum())))
    tol = 1e-9
    tight = slack < tol
    gain = np.broadcast_to(skip - chain, slack.shape)[tight]
    step = sigma[1] - sigma[0]
    print("   of the %d tight triples (slack < %.0e):" % (int(tight.sum()), tol))
    print("     chain branch strictly larger (s u - (t u - s t) > 2 grid steps): %d"
          % int((gain < -2 * step).sum()))
    print("     skip branch strictly larger: %d" % int((gain > 2 * step).sum()))
    print("     within 2 grid steps of the kink t u = s (t + u): %d"
          % int((np.abs(gain) <= 2 * step).sum()))
    ti, si, ui = np.nonzero(tight)
    kink = np.abs(skip - chain)[ti, si, ui] <= 2 * step
    tk, sk, uk = sigma[ti[kink]], sigma[si[kink]], sigma[ui[kink]]
    print("   tight triples near the kink: |t - u| mean %.4f, max %.4f; s/(t u/(t+u)) mean %.4f"
          % (np.abs(tk - uk).mean(), np.abs(tk - uk).max(), (sk * (tk + uk) / (tk * uk)).mean()))
    print("     by mark of s:   s^2 interval    triples   mean t^2   mean u^2   4 s^2")
    for lo, hi in [(0.144, 0.15), (0.15, 0.16), (0.16, 0.18), (0.18, 0.20), (0.20, 0.22), (0.22, 0.2501)]:
        m = (sk ** 2 >= lo) & (sk ** 2 < hi)
        if m.sum():
            print("                     [%.3f,%.3f)  %7d    %.4f     %.4f     %.4f"
                  % (lo, hi, int(m.sum()), (tk[m] ** 2).mean(), (uk[m] ** 2).mean(),
                     4 * (sk[m] ** 2).mean()))

    # 3. predecessors of u in tight triples
    pair_slack = slack.min(axis=0)          # min over t, indexed [s, u]
    print("\n3. signs s that precede u in a tight triple (marks s^2), against Model 1")
    print("   Model 1: before a mark h >= 4/7 comes 1 - 3h/4 or h/4; before a mark l in")
    print("   [1/4, 4/7) comes 4(1 - l)/3; before a mark f in [1/7, 1/4) comes 4f.")
    for mark in [1.0, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.66, 0.62, 0.59, 0.57, 0.55, 0.5,
                 0.45, 0.4, 0.35, 0.3, 0.26, 0.24, 0.22, 0.2, 0.18, 0.16, 0.15, 0.1444]:
        j = int(np.argmin(np.abs(sigma ** 2 - mark)))
        found = ranges([int(i) for i in np.nonzero(pair_slack[:, j] < tol)[0]])
        text = ", ".join("%.4f" % (sigma[lo] ** 2) if lo == hi
                         else "%.4f-%.4f" % (sigma[lo] ** 2, sigma[hi] ** 2) for lo, hi in found)
        a = sigma[j] ** 2
        if a >= 4 / 7:
            pred = "%.4f, %.4f" % (1 - 0.75 * a, a / 4)
        elif a >= 0.25:
            pred = "%.4f" % (4 * (1 - a) / 3)
        else:
            pred = "%.4f" % (4 * a)
        print("   u^2 = %.4f   tight s^2: %-44s Model 1: %s" % (a, text or "none", pred))

    # 4. slack along the certified words
    print("\n4. slack of (D) along the certified cyclic words (kept marks: sign >= s0)")
    s0 = sigma[0]

    def interp_phi(v):
        return np.interp(v, sigma, phi)

    def interp_h(p, q):
        fp = (p - s0) / step
        fq = (q - s0) / step
        ip = np.clip(np.floor(fp).astype(int), 0, k - 1)
        iq = np.clip(np.floor(fq).astype(int), 0, k - 1)
        ap, aq = fp - ip, fq - iq
        return ((1 - ap) * (1 - aq) * h[ip, iq] + ap * (1 - aq) * h[ip + 1, iq]
                + (1 - ap) * aq * h[ip, iq + 1] + ap * aq * h[ip + 1, iq + 1])

    def kind(v):
        return np.where(v ** 2 >= 4 / 7, 0, np.where(v >= 0.5, 1, 2))

    names = ["H", "L", "f"]         # mark >= 4/7, mark in [1/4, 4/7), mark < 1/4
    for name in ["cyclic_n12800.json", "cyclic_n204800.json"]:
        n, order = load_cyclic_word(name)
        r = np.sqrt(np.array([i for i in order if i * 1.0 / n >= s0 * s0]) / n)
        tt, ss, uu = np.roll(r, 2), np.roll(r, 1), r
        psi = np.maximum(ss * uu, tt * uu - ss * tt)
        sl = psi + interp_h(ss, uu) - interp_h(tt, ss) - interp_phi(uu)
        print("   %s: kept marks %d, sum of psi = %.6f, sum of phi = %.6f"
              % (name, len(r), psi.sum(), interp_phi(r).sum()))
        print("     sum of slacks = %.6f = %.3e per kept mark; min slack %.2e"
              % (sl.sum(), sl.sum() / len(r), sl.min()))
        code = kind(tt) * 9 + kind(ss) * 3 + kind(uu)
        print("     triple (t,s,u)   count    share of triples   mean slack   share of the sum")
        rows = []
        for c in range(27):
            m = code == c
            if m.sum():
                rows.append((sl[m].sum(), c, int(m.sum()), sl[m].mean()))
        for total, c, count, avg in sorted(rows, reverse=True)[:10]:
            print("       %s %s %s       %8d      %.4f          %.3e     %.4f"
                  % (names[c // 9], names[(c // 3) % 3], names[c % 3], count,
                     count / len(r), avg, total / sl.sum()))
    print("\n   reference signs: 1/sqrt(7) = %.6f, 2/sqrt(7) = %.6f" % (F_0, S_M))


if __name__ == "__main__":
    main()
