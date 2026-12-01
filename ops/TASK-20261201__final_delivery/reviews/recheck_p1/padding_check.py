"""Arb check that every directed/wrap angular inequality of the 47 angular witnesses
holds with the recorded padding ceil(2^128/10^16) (manuscript Section 6.5, second check).
Usage: python -I padding_check.py <repo_root>"""
import json, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_common as rc
rc.set_prec(512)
ROOT = sys.argv[1]
S = 2 ** 128
c = json.load(open(os.path.join(ROOT, "reproducibility", "global_brackets", "originals", "source",
                                "ringmin_global_interval_candidate.json"), encoding="utf-8"))["certificate"]
pad = int(c["placement_padding_scaled"])
assert pad == -(-S // 10 ** 16)
tau = rc.two_pi()
cnt = 0
worst = None
ok = True
for case in c["cases"]:
    U = rc.parse_dec(case["U"])
    for w in case["upper_witnesses"]:
        o = w["order"]
        p = [int(x) for x in w["positions_scaled_integers"]]
        for i in range(len(o)):
            for j in range(i + 1, len(o)):
                th = rc.theta(U, o[i], o[j]) * S
                for s in ((p[j] - p[i]) - th - pad, tau * S - (p[j] - p[i]) - th - pad):
                    cnt += 1
                    ok = ok and rc.cert_pos(s)
                    v = rc.lo_float(s)
                    worst = v if worst is None else min(worst, v)
print("directed inequalities:", cnt, "all hold with padding", pad, ":", ok,
      "| least excess over the padding (units of 2^-128 rad):", worst)
