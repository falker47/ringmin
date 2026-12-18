"""Negative controls for verify_m2_certificate.py.

Each control alters a copy of a passing certificate in memory and expects the
verifier to reject it.  A control that is accepted is a failure of this
script.  The unaltered certificate must pass (positive control).

Usage:  python -I controls/tamper_controls.py cert/CERTIFICATE.json
"""
import copy
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "verify_m2_certificate", HERE.parent / "cert" / "verify_m2_certificate.py")
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)


def rejected(data):
    try:
        verifier.verify(data)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        return str(error)
    return None


def node_slack(cert, i, j, l):
    """max(P0, P1) at the grid node (t_i, s_j, u_l), in units 1/(D Q^2)."""
    nodes, phi, h, D = cert["nodes"], cert["phi"], cert["h"], cert["D"]
    common = cert["Q"] ** 2 * (h[j][l] - h[i][j] - phi[l])
    return max(nodes[j] * nodes[l] * D + common,
               nodes[i] * (nodes[l] - nodes[j]) * D + common)


def controls(base):
    k, D, Q = base["k"], base["D"], base["Q"]
    m = k + 1
    phi, h = base["phi"], base["h"]
    hi = max(range(m), key=lambda j: max(h[i][j] for i in range(m)) - min(h[i][j] for i in range(m)))
    hrow = max(range(m), key=lambda i: h[i][hi])

    # Tightest node among the pairs where h depends on t: the node (i,j,l)
    # with the smallest max(P0, P1).  Raising h[i][j] by more than that slack
    # makes both P0 and P1 negative at a grid node, so no box containing it
    # can pass: rejection is then forced, not merely likely.
    tight = min(((node_slack(base, i, j, l), i, j)
                 for i in range(m) for j in range(m) if h[i][j] != h[0][j]
                 for l in range(m)), default=None)
    if tight is None:
        raise SystemExit("these controls need a certificate whose h depends on t")
    tslack, ti, tj = tight
    tight_raise = -(-max(tslack, 0) // (Q * Q)) + D // 10 ** 6

    def edit(fn):
        data = copy.deepcopy(base)
        fn(data)
        return data

    def set_(path, value):
        def fn(data):
            obj = data
            for key in path[:-1]:
                obj = obj[key]
            obj[path[-1]] = value
        return fn

    def lift_all(amount):
        def fn(data):
            data["phi"] = [v + amount for v in data["phi"]]
        return fn

    def scale_phi(num, den):
        def fn(data):
            data["phi"] = [v * num // den for v in data["phi"]]
        return fn

    def chain_only(data):
        # forget the second-neighbour information: h(t,s) := h(t_0, s)
        data["h"] = [list(data["h"][0]) for _ in range(m)]

    def swap_nodes(data):
        data["nodes"][3], data["nodes"][4] = data["nodes"][4], data["nodes"][3]

    def drop_top(data):
        data["nodes"][-1] = data["nodes"][-1] - 1

    def lower_cutoff(data):
        data["nodes"][0] = data["nodes"][0] - (data["nodes"][1] - data["nodes"][0]) // 2

    def transpose(data):
        data["h"] = [list(col) for col in zip(*data["h"])]

    def bump_claim(data):
        data["claim"] = [data["claim"][0] + data["claim"][1] // 10 ** 6, data["claim"][1]]

    # Hand-built one-cell certificate, s0 = 2/5: at each of the 8 corners
    # P0 >= 0 or P1 >= 0, yet (D) is false inside the cell.  With kappa = 1/5,
    # h = kappa at (t,s) = (1, 2/5) and 0 at the other nodes,
    # phi(2/5) = 4/25 - kappa, phi(1) = 2/5:  at (t,s,u) = (1, 1/2, 1), on the
    # surface tu = s(t+u), P0 = P1 = 1/10 - (5/6) kappa = -1/15.
    # Only the subdivision can see it.
    interior = {"schema": base["schema"], "k": 1, "Q": 5, "nodes": [2, 5],
                "D": 1000, "max_depth": 6, "phi": [-40, 400],
                "h": [[0, 0], [200, 0]], "claim": [1, 100]}
    assert all(node_slack(interior, i, j, l) >= 0
               for i in (0, 1) for j in (0, 1) for l in (0, 1)), \
        "the interior-only control must be fine at all corners"

    return [
        ("one cell, corners fine, (D) false in the interior", interior),
        ("phi raised everywhere by 1e-9", edit(lift_all(D // 10 ** 9))),
        ("phi raised everywhere by 1e-6", edit(lift_all(D // 10 ** 6))),
        ("phi raised at the top node by 1e-6", edit(set_(["phi", k], phi[k] + D // 10 ** 6))),
        ("phi raised at a middle node by 1e-6", edit(set_(["phi", k // 2], phi[k // 2] + D // 10 ** 6))),
        ("phi multiplied by 1.0001", edit(scale_phi(10001, 10000))),
        ("phi replaced by the constant 1", edit(set_(["phi"], [D] * m))),
        ("tightest t-dependent entry of h raised past its slack", edit(set_(["h", ti, tj], h[ti][tj] + tight_raise))),
        ("largest t-dependent entry of h raised by 1e-2", edit(set_(["h", hrow, hi], h[hrow][hi] + D // 100))),
        ("one active entry of h lowered by 1e-3", edit(set_(["h", hrow, hi], h[hrow][hi] - D // 10 ** 3))),
        ("one generic entry of h raised by 1e-6", edit(set_(["h", k // 3, (2 * k) // 3], h[k // 3][(2 * k) // 3] + D // 10 ** 6))),
        ("h made independent of t (chain-only potential)", edit(chain_only)),
        ("h transposed", edit(transpose)),
        ("max_depth forced to 0", edit(set_(["max_depth"], 0))),
        ("max_depth above the allowed cap", edit(set_(["max_depth"], 40))),
        ("two grid nodes swapped", edit(swap_nodes)),
        ("last node below 1", edit(drop_top)),
        ("cutoff node s0 lowered", edit(lower_cutoff)),
        ("cutoff node set to 0", edit(set_(["nodes", 0], 0))),
        ("claim raised by 1e-6", edit(bump_claim)),
        ("claim replaced by the old upper endpoint", edit(set_(["claim"], [140958576058, 10 ** 12]))),
        ("claim lowered to the old lower endpoint", edit(set_(["claim"], [1405694688, 10 ** 10]))),
        ("denominator D doubled", edit(set_(["D"], 2 * D))),
        ("denominator D halved", edit(set_(["D"], D // 2))),
        ("grid denominator Q changed", edit(set_(["Q"], Q + 1))),
        ("k inconsistent with the arrays", edit(set_(["k"], k - 1))),
        ("phi truncated", edit(set_(["phi"], phi[:-1]))),
        ("a row of h truncated", edit(set_(["h", 0], h[0][:-1]))),
        ("float entry in phi", edit(set_(["phi", 0], float(phi[0])))),
        ("boolean entry in h", edit(set_(["h", 0, 0], True))),
        ("unknown schema", edit(set_(["schema"], "ringmin-line-v1"))),
    ]


def main(argv):
    if len(argv) != 2:
        print("usage: tamper_controls.py CERTIFICATE.json")
        return 2
    base = verifier.load(argv[1])
    failures = 0
    reason = rejected(base)
    print("%-55s %s" % ("positive control (unaltered)", "accepted" if reason is None else "REJECTED: " + reason))
    failures += reason is not None
    cases = controls(base)
    for name, data in cases:
        reason = rejected(data)
        if reason is None:
            print("%-55s ACCEPTED  <-- control failed" % name)
            failures += 1
        else:
            print("%-55s rejected: %s" % (name, reason))
    print("%d negative controls, %d failures" % (len(cases), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
