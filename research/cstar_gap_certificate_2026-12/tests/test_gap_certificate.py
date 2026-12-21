"""Tests of the gap certificate, its verifier, its controls and its checks.

Run from the repository root (the folder is outside `testpaths`):

    python -B -m pytest -p no:cacheprovider -o addopts="" -q \
        research/cstar_gap_certificate_2026-12/tests
"""
import copy
import importlib.util
import random
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "cert" / "verify_gap_certificate.py"
C_1 = Fraction(140861936783, 10 ** 12)              # Proposition S (unreviewed), rounded up
UPPER = Fraction(140862974434, 10 ** 12)            # certified upper endpoint of the ledger
CLAIM_N1600 = Fraction(140861865114, 10 ** 12)      # the claim of cert/gap_n1600.json
ULP = Fraction(1, 10 ** 12)                         # the claim is rounded down to 12 decimals


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


controls = load_module("tamper_gap", ROOT / "controls" / "tamper_gap.py")
gaps = load_module("random_gap_checks", ROOT / "checks" / "random_gap_checks.py")
verifier = controls.verifier


@pytest.fixture(scope="module")
def small():
    return verifier.load(ROOT / "cert" / "gap_n200.json")


@pytest.fixture(scope="module")
def full():
    return verifier.load(ROOT / "cert" / "gap_n1600.json")


def accepted(data):
    """The output of the verifier, with the properties of every accepted file."""
    out = verifier.verify(data)
    assert out["stats"]["cells"] == out["N"] * (out["N"] + 1) // 2
    assert 0 <= out["bound"] - out["claim"]
    assert out["S_int"] >= 2 * out["D_end"] and out["S_int"] >= 0
    assert verifier.OLD_LOWER < out["claim"] <= out["bound"] < C_1 < UPPER
    return out


def test_small_certificate_is_accepted(small):
    out = accepted(small)
    assert out["N"] == 200 and out["bound"] - out["claim"] < ULP


def test_full_certificate_is_accepted(full):
    out = accepted(full)
    assert out["N"] == 1600 and out["bound"] - out["claim"] < ULP
    assert out["claim"] == CLAIM_N1600


def test_verifier_runs_isolated():
    done = subprocess.run(
        [sys.executable, "-I", "-S", str(VERIFIER), "--quiet", str(ROOT / "cert" / "gap_n200.json")],
        capture_output=True, text=True, check=False)
    assert done.returncode == 0 and done.stdout.startswith("PASS"), done.stdout + done.stderr


def test_pi_upper_is_an_upper_bound():
    up = verifier.pi_upper()
    assert Fraction(314159265358979323846, 10 ** 20) < up < Fraction(314159265358979323847, 10 ** 20)


def test_value_agrees_with_simpson(small):
    """D(a, R) again, by Simpson's rule, exact for the quadratic integrand of each cell."""
    D = small["D"]
    total = Fraction(0)
    for nodes, values, scale, weight in ((small["x_nodes"], small["a"], small["QX"], 2),
                                         (small["f_nodes"], small["R"], small["QF"], 1)):
        for e in range(len(nodes) - 1):
            lo, hi = Fraction(nodes[e], scale), Fraction(nodes[e + 1], scale)
            v0, v1 = Fraction(values[e], D), Fraction(values[e + 1], D)
            mid = (lo + hi) / 2
            total += weight * (hi - lo) / 6 * (v0 * 2 * lo + 4 * (v0 + v1) / 2 * 2 * mid + v1 * 2 * hi)
    assert total == verifier.verify(small)["D"]


def test_negative_controls_are_rejected(small):
    assert controls.rejected(small) is None and controls.witness(small) is None
    for name, data, expected in controls.controls(small):
        reason = controls.rejected(data)
        assert reason is not None, name
        assert reason.startswith(expected), (name, reason)


def test_raising_a_past_the_slack_is_rejected(small):
    rng = random.Random(20261224)
    pot = controls.Potentials(small)
    for _ in range(12):
        i = rng.randrange(len(small["a"]))
        data = copy.deepcopy(small)
        data["a"][i] += pot.past_slack(i, Fraction(rng.randint(101, 300), 100))
        assert controls.witness(data) is not None
        assert controls.rejected(data).startswith(controls.K_FAILS)


def test_lowered_potentials_stay_accepted(small):
    """Lowering a, or scaling R down, keeps (G); only the claim has to follow."""
    rng = random.Random(20261225)
    unit = small["D"] // 10 ** 9
    just_above = verifier.OLD_LOWER + ULP
    for _ in range(4):
        data = copy.deepcopy(small)
        data["claim"] = [just_above.numerator, just_above.denominator]
        for _ in range(5):
            data["a"][rng.randrange(len(data["a"]))] -= rng.randint(1, 1000) * unit
        data["R"] = [v * 999999 // 10 ** 6 for v in data["R"]]
        assert controls.rejected(data) is None


def test_exact_gaps_on_the_small_certificate(small):
    families, _ = gaps.run(gaps.Potentials(small), 20261226, with_word=False)
    assert len(families) == 5 and all(fam.negative == 0 and fam.count > 0 for fam in families)
    # Teeth: a raised by just over half the smallest K found by G3 makes that K negative.
    smallest = families[2].worst
    raised = gaps.Potentials(small, smallest / 2 + Fraction(1, small["D"]))
    assert gaps.g3_half_lattice(raised)[0].negative > 0
