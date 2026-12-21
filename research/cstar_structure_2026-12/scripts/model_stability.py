"""Why Model 1 is not exactly optimal (float checks, NOTE.md Section 6.3).

Usage:  python -B model_stability.py

Three facts about the potentials (a_1, R_1) of Model 1 and its pairing:

  1. the capacity of the pairs (h, 1 - 3h/4) of the model exceeds 1/7 on a
     whole interval of h: marks just above 1/7 fit there without contact;
  2. along the equal pairs (h, h), which in the model host the mark h/4,

         K_1(x, y) = x y - a_1(x) - a_1(y) - R_1(x y/(x + y))

     vanishes, and across them it behaves as c2(t) d^2 at the signs
     (t - d, t + d), with  c2(t) = 1 - s_B'(t) - 2 s_B(t)/t,
     s_B(t) = sqrt(1 - 3 t^2/4).  c2 < 0 for marks h = t^2 < 8/(10 + sqrt 7);
  3. the smallest value of K_1 on a grid of pairs of signs: the potentials
     of Model 1 violate condition (G) of Proposition G.

Binary64, no random numbers.
"""
import math

import numpy as np

from common import E1, F_0, R_model, S_M, a_model, capacity


def c2(t):
    sb = math.sqrt(1.0 - 0.75 * t * t)
    return 1.0 + 0.75 * t / sb - 2.0 * sb / t


def main():
    # 1. capacity of the pairs (h, 1 - 3h/4)
    hs = np.linspace(4.0 / 7.0, 1.0, 300001)
    caps = np.array([capacity(h, 1.0 - 0.75 * h) for h in hs])
    k = int(np.argmax(caps))
    above = hs[caps > 1.0 / 7.0]
    print("1. capacity of the pairs (h, 1 - 3h/4), h in [4/7, 1]")
    print("   at h = 4/7: %.9f (1/7 = %.9f)" % (caps[0], 1.0 / 7.0))
    print("   largest: %.6f at h = %.5f (smaller mark %.5f)" % (caps[k], hs[k], 1 - 0.75 * hs[k]))
    print("   above 1/7 for h in (%.5f, %.5f)" % (above.min(), above.max()))
    for level in (0.1430, 0.1433, 0.1436):
        sel = hs[caps >= level]
        print("   capacity >= %.4f for h in [%.5f, %.5f]: length %.5f, against %.5f marks in [1/7, %.4f)"
              % (level, sel.min(), sel.max(), sel.max() - sel.min(), level - 1.0 / 7.0, level))

    # 2. second-order coefficient across the equal pairs
    h_star = 8.0 / (10.0 + math.sqrt(7.0))
    print("\n2. K_1 across the equal pairs: K_1(t - d, t + d) = c2(t) d^2 + O(d^4)")
    print("   c2 changes sign at the mark 8/(10 + sqrt 7) = %.6f" % h_star)
    print("   mark h    c2(sqrt h)    K_1(t - d, t + d)/d^2 at d = 1e-3")
    for h in (4.0 / 7.0 + 1e-9, 0.59, 0.61, 0.63, h_star, 0.64, 0.70, 0.80, 0.90):
        t = math.sqrt(h)
        d = 1e-3
        x, y = t - d, t + d
        if x < S_M:
            ratio = float("nan")
        else:
            K = x * y - a_model(x) - a_model(y) - R_model(x * y / (x + y))
            ratio = K / (d * d)
        print("   %.6f  %+.6f     %+.6f" % (h, c2(t), ratio))

    # 3. smallest K_1 on a grid
    N = 2000
    xs = 0.5 + 0.5 * np.arange(N + 1) / N
    av = np.array([a_model(v) for v in xs])
    fs = np.linspace(F_0, 0.5, 20001)
    Rv = np.array([R_model(v) for v in fs])
    worst, where, negative = 0.0, None, 0
    for i in range(N + 1):
        y = xs[i:]
        theta = xs[i] * y / (xs[i] + y)
        K = xs[i] * y - av[i] - av[i:] - np.where(theta > F_0, np.interp(theta, fs, Rv), 0.0)
        negative += int((K < -1e-12).sum())
        j = int(np.argmin(K))
        if K[j] < worst:
            worst, where = float(K[j]), (float(xs[i]), float(y[j]))
    total = (N + 1) * (N + 2) // 2
    print("\n3. K_1 on the %d pairs of a grid of %d signs in [1/2, 1]" % (total, N + 1))
    print("   smallest K_1 = %.3e at signs (%.5f, %.5f), marks (%.5f, %.5f), capacity %.5f"
          % (worst, where[0], where[1], where[0] ** 2, where[1] ** 2,
             (where[0] * where[1] / (where[0] + where[1])) ** 2))
    print("   pairs with K_1 < -1e-12: %d (%.4f of the grid)" % (negative, negative / total))
    print("   shifting a_1 by half of that value restores K >= 0 on this grid and")
    print("   lowers the dual value by 3/4 of it: E_1 %+.3e" % (0.75 * worst))
    print("   (E_1 = %.12f)" % E1)


if __name__ == "__main__":
    main()
