"""Part 2: independent re-check of the square-radius brackets (radii 1^2..n^2).

Usage: python -I part2_square.py <repo_root> <out_json> [--family quadratic|linear]
                                  [--nmax 14] [--brute-max 11] [--alt-depth]

Nothing is imported from the repository.  For every n:

 (a) upper bound: exact rational check of the stored stereographic witness at U
     plus Arb angular / Cartesian checks (same code as Part 1);
 (b) lower bound, re-derived from scratch at R = L:
     * own integer weights  w_ab = floor(2^128 * theta_L(a,b))  from Arb balls
       (unique-integer floor), own threshold T = floor(2^128 * 2 pi) + 1;
     * the certificate's weights/threshold are checked to be VALID
       (0 <= w_cert <= w_own, T_cert >= T_own) and are then used in a second
       run only to reproduce the certificate's coverage counts;
     * exclusion run "core": delete the d smallest radii, enumerate ALL
       (k-1)!/2 cyclic orders of the k = n-d retained radii by brute force (no
       pruning), keep those with cycle weight <= T, lift every survivor to all
       k(k+1)...(n-1) full orders by sequential insertion, and require for each
       lift an induced cycle (after deleting the j smallest radii, j = 0..n-3)
       of weight > T;
     * exclusion run "brute" (n <= brute-max): d = 0, every one of the
       (n-1)!/2 full cyclic orders is tested directly;
     * optional run with a different deletion depth (d-1);
     * negative control: the same exclusion at R = U must FAIL (the witness
       order must survive every induced-cycle test);
 (c) endpoints against Table 5 of main.tex, quadratic_brackets.tex and the
     general_radii README table; strict buffer formula of Appendix C.
"""
import itertools
import json
import math
import os
import re
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_common as rc
from rc_common import Reject

rc.set_prec(512)
ROOT = sys.argv[1]
OUT = sys.argv[2]
ARGS = sys.argv[3:]
FAMILY = ARGS[ARGS.index("--family") + 1] if "--family" in ARGS else "quadratic"
NMAX = int(ARGS[ARGS.index("--nmax") + 1]) if "--nmax" in ARGS else 14
NMIN = int(ARGS[ARGS.index("--nmin") + 1]) if "--nmin" in ARGS else 3
BRUTE_MAX = int(ARGS[ARGS.index("--brute-max") + 1]) if "--brute-max" in ARGS else 11
ALT = "--alt-depth" in ARGS
ALT_OFFSETS = [int(x) for x in ARGS[ARGS.index("--alt-offsets") + 1].split(",")] if "--alt-offsets" in ARGS else [1]
ALT_KMAX = int(ARGS[ARGS.index("--alt-kmax") + 1]) if "--alt-kmax" in ARGS else 12
S = 2 ** 128


def table_from_tex(path, label=None):
    tex = open(path, encoding="utf-8").read()
    i = tex.index("\\label{" + label + "}") if label else 0
    j = tex.index("\\end{tabular}", i)
    rows = {}
    for m in re.finditer(r"^\s*(\d+)\s*&\s*([0-9.]+)\s*&\s*([0-9.]+)\s*&\s*(\d+)\s*\\\\", tex[i:j], re.M):
        rows[int(m.group(1))] = (m.group(2), m.group(3), int(m.group(4)))
    return rows


def readme_table(path, family):
    rows = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([0-9.]+)\s*\|\s*([0-9.]+)\s*\|\s*([0-9.]+)\s*\|\s*([0-9.]+)\s*\|", line)
        if m:
            g = m.groups()
            rows[int(g[0])] = (g[1], g[2]) if family == "linear" else (g[3], g[4])
    return rows


def own_weights(radii, R):
    """Integer lower bounds floor(S*theta_R(a,b)) (matrix by rank index) from Arb."""
    n = len(radii)
    W = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            x = rc.theta(R, radii[i], radii[j]) * S
            z = x.floor().unique_fmpz()
            if z is None:
                raise Reject("floor of S*theta not unique at this precision")
            z = int(z)
            # explicit re-certification  z <= S*theta < z+1
            if not (bool(x >= z) and bool(x < z + 1)):
                raise Reject("weight enclosure not certified")
            W[i][j] = W[j][i] = z
    return W


def own_T():
    x = rc.two_pi() * S
    z = x.floor().unique_fmpz()
    if z is None:
        raise Reject("floor of S*2pi not unique")
    z = int(z)
    if not (bool(x > z) and bool(x < z + 1)):
        raise Reject("2 pi enclosure not certified")
    return z + 1  # T/S > 2 pi, and T is the least such integer


def cyc_cost(W, cyc):
    c = W[cyc[-1]][cyc[0]]
    for u in range(len(cyc) - 1):
        c += W[cyc[u]][cyc[u + 1]]
    return c


def induced_violation(W, T, cyc, n):
    """Return (j, margin) for the first j in 0..n-3 such that the cycle induced on
    the labels of rank >= j has weight > T; None if there is none."""
    for j in range(0, n - 2):
        sub = cyc if j == 0 else [x for x in cyc if x >= j]
        c = cyc_cost(W, sub)
        if c > T:
            return j, c - T
    return None


def lifts(core, deleted):
    """All cyclic words obtained by inserting the deleted labels (in the given
    sequence) into every gap, closing gap included."""
    if not deleted:
        yield core
        return
    x, rest = deleted[0], deleted[1:]
    for p in range(len(core)):
        yield from lifts(core[:p + 1] + [x] + core[p + 1:], rest)


def canon(cyc, n):
    i = cyc.index(n - 1)
    c = cyc[i:] + cyc[:i]
    if c[1] > c[-1]:
        c = [c[0]] + c[1:][::-1]
    return tuple(c)


def exclusion(W, T, n, d, check_distinct=True):
    """Complete lower-coverage run with deletion depth d (brute-force core enumeration,
    streaming: nothing is stored except counters and, optionally, the set of canonical
    forms of the explicit lifts).

    Returns dict with counts; 'complete' is True iff every full cyclic order is excluded.
    """
    k = n - d
    assert k >= 3
    anchor = n - 1
    others = list(range(d, n - 1))
    K = 0
    cores_total = 0
    min_prune_margin = None
    I = math.factorial(n - 1) // math.factorial(k - 1)
    deleted = list(range(d - 1, -1, -1))
    explicit = 0
    unexcluded = 0
    first_unexcluded = None
    hist = {}
    min_explicit_margin = None
    seen = set()
    Wa = W[anchor]
    for perm in itertools.permutations(others):
        if perm[0] > perm[-1]:
            continue
        cores_total += 1
        c = Wa[perm[0]] + Wa[perm[-1]]
        for u in range(k - 2):
            c += W[perm[u]][perm[u + 1]]
        if c > T:
            m = c - T
            if min_prune_margin is None or m < min_prune_margin:
                min_prune_margin = m
            continue
        K += 1
        core = [anchor] + list(perm)
        for full in lifts(core, deleted):
            explicit += 1
            if check_distinct:
                seen.add(canon(full, n))
            v = induced_violation(W, T, full, n)
            if v is None:
                unexcluded += 1
                if first_unexcluded is None:
                    first_unexcluded = list(full)
            else:
                hist[v[0]] = hist.get(v[0], 0) + 1
                if min_explicit_margin is None or v[1] < min_explicit_margin:
                    min_explicit_margin = v[1]
    assert cores_total == math.factorial(k - 1) // 2
    P = math.factorial(k - 1) - 2 * K
    res = {
        "d": d, "k": k, "cores_enumerated": cores_total, "retained_cores": K,
        "pruned_oriented": P, "lift_multiplicity": I, "explicit": explicit,
        "explicit_distinct": len(seen) if check_distinct else None,
        "unexcluded": unexcluded, "first_unexcluded": first_unexcluded,
        "exclusion_depth_histogram": hist,
        "min_prune_margin": min_prune_margin, "min_explicit_margin": min_explicit_margin,
        "full_classes": math.factorial(n - 1) // 2,
        "identity_P_2K": P + 2 * K == math.factorial(k - 1),
        "identity_E": explicit == K * I,
        "identity_total": (P // 2) * I + explicit == math.factorial(n - 1) // 2 and P % 2 == 0,
    }
    res["complete"] = (unexcluded == 0 and res["identity_P_2K"] and res["identity_E"]
                       and res["identity_total"] and (not check_distinct or len(seen) == explicit))
    return res


def main():
    cert_dir = os.path.join(ROOT, "paper_assets", "general_radii", "certificates")
    jogo = os.path.join(ROOT, "paper_assets", "journal_p1_jogo", "main.tex")
    table = table_from_tex(jogo, "tab:quadratic" if FAMILY == "quadratic" else "tab:brackets")
    tex2 = table_from_tex(os.path.join(ROOT, "paper_assets", "general_radii", "quadratic_brackets.tex")) \
        if FAMILY == "quadratic" else {}
    readme = readme_table(os.path.join(ROOT, "paper_assets", "general_radii", "README.md"), FAMILY)
    T_own = own_T()
    print("own T =", T_own, flush=True)
    report = {"family": FAMILY, "prec_bits": rc.PREC, "T_own": str(T_own), "rows": []}
    all_ok = True
    for n in range(NMIN, NMAX + 1):
        t0 = time.time()
        g = json.load(open(os.path.join(cert_dir, f"{FAMILY}_{n:02d}.json"), encoding="utf-8"))
        radii = [i * i for i in range(1, n + 1)] if FAMILY == "quadratic" else list(range(1, n + 1))
        row = {"n": n}
        try:
            if g["radii"] != radii:
                raise Reject("radii list is not the prescribed family")
            L, U = rc.parse_dec(g["lower"]), rc.parse_dec(g["upper"])
            row.update(L=str(L), U=str(U), L_dec=f"{float(L):.11f}", U_dec=f"{float(U):.11f}",
                       width=str(U - L), width_is_1e_11=(U - L == Fr(1, 10 ** 11)))
            # ---------- (c) printed numbers
            tl, tu, tw = table[n]
            row["table_matches"] = (rc.parse_dec(tl) == L and rc.parse_dec(tu) == U)
            row["table_strings"] = [tl, tu, tw]
            row["table_witness_count_is_1"] = (tw == 1) if FAMILY == "quadratic" else None
            if tex2:
                row["quadratic_brackets_tex_matches"] = (rc.parse_dec(tex2[n][0]) == L and rc.parse_dec(tex2[n][1]) == U)
            row["readme_table_matches"] = (rc.parse_dec(readme[n][0]) == L and rc.parse_dec(readme[n][1]) == U)
            # ---------- (a) upper witness
            order = g["order"]
            ts = [Fr(t) for t in g["stereographic"]]
            ce = rc.cartesian_exact(order, ts, U, radii)
            ang = rc.stereo_angles(ts)
            idx = sorted(range(n), key=lambda i: float(ang[i].mid()))
            o2, p2 = [order[i] for i in idx], [ang[i] for i in idx]
            an = rc.angular_check(o2, p2, U, radii)
            ca = rc.cartesian_arb(o2, p2, U, radii)
            row["upper"] = {"verified": True, "order": order, "strict": ce["strict"],
                            "orientation": ce["orientation"],
                            "min_sq_gap": float(ce["min_sq_gap"]), "min_sq_gap_pair": ce["min_sq_gap_pair"],
                            "min_length_margin": ce["min_length_margin"],
                            "min_ang_slack_rad": an["min_slack_rad"], "min_ang_slack_at": an["min_slack_at"],
                            "two_pi_minus_chain_sum": an["two_pi_minus_chain_sum"],
                            "min_dist_margin_arb": ca["min_dist_margin"],
                            "directed_inequalities": an["directed_inequalities"], "pairs": ce["pairs"]}
            # ---------- (b) lower bound
            W = own_weights(radii, L)
            # pair order of the stored list: (i<j) sorted by larger rank j, then by i.
            # (Determined from the data: the lexicographic reading makes the stored numbers
            #  exceed S*theta_L, the present reading puts every one within a few units below it;
            #  either way validity is CHECKED below, never assumed.)
            pairs = [(i, j) for j in range(n) for i in range(j)]
            al = g["angle_lower"]
            if len(al) != len(pairs):
                raise Reject("angle_lower length")
            Wc = [[0] * n for _ in range(n)]
            diffs = {}
            for (i, j), w in zip(pairs, al):
                if not isinstance(w, int) or w < 0:
                    raise Reject("certificate weight is not a non-negative integer")
                if w > W[i][j]:
                    raise Reject(f"certificate weight for radii {radii[i]},{radii[j]} exceeds S*theta_L (INVALID lower bound)")
                diffs[W[i][j] - w] = diffs.get(W[i][j] - w, 0) + 1
                Wc[i][j] = Wc[j][i] = w
            Tc = g["tau_upper"]
            if not isinstance(Tc, int) or Tc < T_own:
                raise Reject("certificate tau_upper is not > S*2pi")
            if g["bits"] != 128:
                raise Reject("bits != 128")
            d = g["deleted"]
            lower = {"cert_weights_valid": True, "own_minus_cert_weight_hist": diffs,
                     "cert_T_minus_own_T": Tc - T_own}
            # run 1: own weights, own T, certificate's deletion depth
            r1 = exclusion(W, T_own, n, d)
            lower["own_weights_core_run"] = r1
            # run 2: certificate's weights and T (already proven valid) -> compare counts
            r2 = exclusion(Wc, Tc, n, d)
            cov = g["coverage"]
            lower["cert_weights_core_run"] = r2
            lower["counts_match_certificate"] = (
                r2["pruned_oriented"] == cov["pruned_oriented"] and r2["retained_cores"] == cov["retained_cores"]
                and r2["explicit"] == cov["explicit"] and r2["full_classes"] == cov["full_classes"]
                and cov["reverse_leaves"] == r2["retained_cores"]
                and cov["prefix_exclusions"] == r2["explicit"] and cov["graph_exclusions"] == 0)
            # run 3: brute force d = 0
            if n <= BRUTE_MAX:
                r3 = exclusion(W, T_own, n, 0, check_distinct=False)
                # with d = 0 the "core" is the full order: survivors of the j=0 test are re-tested for j>=1
                lower["brute_force_d0"] = r3
            # run 4: alternative deletion depth
            alt_ok = True
            if ALT:
                lower["alt_depth_runs"] = []
                for off in ALT_OFFSETS:
                    d2 = d - off
                    if d2 < 0 or d2 == d or n - d2 > ALT_KMAX or n - d2 < 3:
                        continue
                    r4 = exclusion(W, T_own, n, d2, check_distinct=False)
                    lower["alt_depth_runs"].append(r4)
                    alt_ok = alt_ok and r4["complete"]
                    print(f"      alt depth d={d2} k={n - d2}: cores={r4['cores_enumerated']} K={r4['retained_cores']} "
                          f"E={r4['explicit']} unexcl={r4['unexcluded']} complete={r4['complete']}", flush=True)
            # strict buffer of Appendix C
            D = Fr(2 * n * radii[-1]) / (L * L)
            eps = min((U - L) / 2, 1 / (2 * S * D))
            lower["strict_buffer_matches_formula"] = (rc.parse_dec(g["strict_buffer"]) == eps and eps > 0)
            lower["strict_buffer"] = float(eps)
            # negative control: same exclusion at R = U must fail, and the witness order must survive
            WU = own_weights(radii, U)
            rU = exclusion(WU, T_own, n, d)
            rank = {r: i for i, r in enumerate(radii)}
            wit = [rank[r] for r in order]
            lower["control_at_U"] = {"complete": rU["complete"], "unexcluded": rU["unexcluded"],
                                     "retained_cores": rU["retained_cores"],
                                     "witness_order_survives": induced_violation(WU, T_own, wit, n) is None}
            # and at L the witness order itself must be excluded
            lower["witness_order_excluded_at_L"] = induced_violation(W, T_own, wit, n) is not None
            lower["verified"] = bool(
                r1["complete"] and r2["complete"] and lower["counts_match_certificate"]
                and lower["strict_buffer_matches_formula"]
                and (n > BRUTE_MAX or lower["brute_force_d0"]["complete"])
                and alt_ok
                and (not lower["control_at_U"]["complete"]) and lower["control_at_U"]["witness_order_survives"]
                and lower["witness_order_excluded_at_L"])
            row["lower"] = lower
            row["verified"] = bool(row["upper"]["verified"] and lower["verified"] and row["table_matches"]
                                   and row["width_is_1e_11"] and row["readme_table_matches"])
        except Reject as e:
            row["verified"] = False
            row["error"] = str(e)
        row["seconds"] = round(time.time() - t0, 2)
        all_ok = all_ok and row["verified"]
        report["rows"].append(row)
        if "error" in row:
            print(f"n={n} REJECTED: {row['error']}", flush=True)
            continue
        lo = row["lower"]
        r1 = lo["own_weights_core_run"]
        mm = [x for x in (r1["min_prune_margin"], r1["min_explicit_margin"]) if x is not None]
        print(f"n={n:2d} L={row['L_dec']} U={row['U_dec']} table={row['table_matches']} "
              f"UP ok strict={row['upper']['strict']} min d-(a+b)={row['upper']['min_length_margin']:.2e} "
              f"| LOW d={r1['d']} k={r1['k']} cores={r1['cores_enumerated']} K={r1['retained_cores']} "
              f"P={r1['pruned_oriented']} E={r1['explicit']} unexcl={r1['unexcluded']} "
              f"min margin={min(mm) / S:.3e} rad complete={r1['complete']} "
              f"cert-counts={lo['counts_match_certificate']} "
              f"brute={lo.get('brute_force_d0', {}).get('complete', '-')} "
              f"alt={[r['complete'] for r in lo.get('alt_depth_runs', [])]} "
              f"ctrl@U fails={not lo['control_at_U']['complete']} VERIFIED={row['verified']} "
              f"[{row['seconds']}s]", flush=True)
    report["all_ok"] = all_ok
    print("ALL_OK", all_ok)
    json.dump(report, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
