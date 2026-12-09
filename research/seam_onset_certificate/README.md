# Interval certificate for the seam onsets, `k <= 5000`

Remark 5.3 of the Paper I manuscript names this folder from revision 3 on.
For integers `k >= 1` and `n >= k+2`, `Delta_{k,n}` is the seam deficit of
the rank cycle on the radii `k,...,n` at its chain root (Sections 3 and 5
of the paper). The certificate proves, for every `k <= 5000`,

```text
Delta_{k,m-1} > 0 > Delta_{k,m},   m = 8 (k = 1),  4k+5 (2 <= k <= 5),  4k+6 (k >= 6).
```

Theorem 5.1 of the paper then gives `s_k = m`, with no equality case. This
is a computer-certified finite result. It says nothing about `k > 5000`.

| File | Role |
|---|---|
| `seam_certificate.json` | 18,910 records `(k, n, lo, hi, sign)`: a rational interval `(lo, hi)` for the chain root and the sign of the deficit on it |
| `seam_verify.py` | verifier in ball arithmetic (python-flint 0.9.0, Arb at 128 bits). It rebuilds each cycle, proves that the root lies in `(lo, hi)` and recomputes every sign; the recorded signs are not trusted |
| `seam_verify_stdlib.py` | second verifier for `k <= 100`, in exact rationals with the standard library only |
| `seam_generate.py` | float64 generator of the intervals (numpy, scipy). Neither verifier trusts it |

Run from this folder, with Python 3.11 or later:

```console
python -m pip install python-flint==0.9.0
python -I seam_verify.py seam_certificate.json --jobs 12
python -I -S seam_verify_stdlib.py seam_certificate.json 100
```

Each command ends with a line that begins with `ALL PASS` and exits with a
nonzero status on any failure. Recorded times on a desktop with 16 logical
cores, Windows 11 and Python 3.14.3: 52 s to 57 s for the first verifier
with 12 jobs (about 6 min on one core) and 45 s for the second. The
docstring of each verifier states what it proves.

SHA-256 of `seam_certificate.json` with LF line endings, as committed:
`3ee15c515038d437ba3ef67f1efc74f7936c83eb2d82683be3369dd27572ac84`.
