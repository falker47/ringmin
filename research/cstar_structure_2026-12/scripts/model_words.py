"""Words built from Model 1, and their float spans (NOTE.md Section 5.4).

Usage:  python -B model_words.py            (both parts, default sizes)
        python -B model_words.py line 50 100 ...     (values of m, n = 28 m)
        python -B model_words.py cyclic 1400 2800 ...  (values of n)

Part "line" builds the word of the proof of Proposition S for n = 28 m and
checks, in floats, the three facts the proof uses:
  - every hosted mark fits in its gap (exact integer test);
  - the span of the word is the sum over the backbone pairs of the products
    of their signs (plus 1/2 for the appended mark);
  - span - n E_1 stays bounded (criterion R3 of model_value.py).

Part "cyclic" builds a cyclic word with the same pair statistics for any n
and prints its float circumference.  At n = 204800 it is compared with the
float circumference of the certified word cyclic_n204800.json.

Nothing here is a certificate.  The words are not stored; the construction
is deterministic and uses no random numbers.
"""
import math
import sys

from common import E1, capacity, cyclic_span, line_span, load_cyclic_word


def fits(f, x, y):
    """Exact: sqrt(f) (sqrt(x) + sqrt(y)) <= sqrt(x y) for positive integers."""
    d = x * y - f * (x + y)
    return d >= 0 and 4 * f * f * x * y <= d * d


# ------------------------------------------------------------------- line
def proof_word(m):
    """The word of Proposition S for n = 28 m; returns (word, pairs, hosted).

    pairs: consecutive backbone marks (x, y); hosted: (f, x, y) for every
    mark below n/4 placed between the backbone marks x and y.
    """
    n = 28 * m
    high = lambda j: 16 * m + j                    # j = 1..12m
    word, pairs, hosted = [], [], []
    r = 0                                          # index of the B-gap
    floater = 0
    for g in range(1, 12 * m):
        x, y = high(g), high(g + 1)
        word.append(x)
        if g % 4 == 0:                             # hosting gap
            f = 4 * m + g // 4
            word.append(f)
            pairs.append((x, y))
            hosted.append((f, x, y))
        else:
            r += 1
            b = 16 * m + 1 - r
            if r <= 2 * m:                         # two floaters in the half-gaps
                floater += 1
                word.append(floater)
                hosted.append((floater, x, b))
            word.append(b)
            if r <= 2 * m:
                floater += 1
                word.append(floater)
                hosted.append((floater, b, y))
            pairs.append((x, b))
            pairs.append((b, y))
    word.append(high(12 * m))
    word.append(7 * m)                             # the mark 1/4, appended
    pairs.append((high(12 * m), 7 * m))
    assert r == 9 * m and floater == 4 * m
    assert sorted(word) == list(range(1, n + 1))
    return word, pairs, hosted


def run_line(ms):
    print("line words of Proposition S, n = 28 m")
    print("       n      float span      sum of backbone products   difference   span - n E_1   hosted marks not fitting")
    consts = []
    for m in ms:
        n = 28 * m
        word, pairs, hosted = proof_word(m)
        sig = [math.sqrt(i / n) for i in word]
        span, _ = line_span(sig)
        total = sum(math.sqrt(x * y) for x, y in pairs) / n
        bad = sum(1 for f, x, y in hosted if not fits(f, x, y))
        consts.append(span - n * E1)
        print("  %7d  %14.6f  %14.6f            %+.2e    %.6f       %d"
              % (n, span, total, span - total, span - n * E1, bad))
    spread = max(consts) - min(consts)
    print("  span - n E_1 over these sizes: min %.6f, max %.6f, spread %.2e"
          % (min(consts), max(consts), spread))
    print("  R3 %s (bounded excess over n E_1)" % ("passed" if spread < 0.05 else "FAILED"))


# ----------------------------------------------------------------- cyclic
def cyclic_word(n):
    """A cyclic word with the pair statistics of Model 1, for any n >= 56."""
    n_float = n // 7
    chain = n - n_float
    if chain % 2:
        n_float += 1
        chain -= 1
    n_high = chain // 2
    n_host = int(round(n_high / 4))
    n_low = n_high - n_host
    floaters = list(range(1, n_float + 1))
    hosts = list(range(n_float + 1, n_float + n_host + 1))
    lows = list(range(n_float + n_host + 1, n_float + n_high + 1))
    highs = list(range(n_float + n_high + 1, n + 1))
    ring = highs[0::2] + highs[1::2][::-1]         # neighbours differ by at most 2
    gaps = [(ring[g], ring[(g + 1) % n_high]) for g in range(n_high)]
    hosting = [False] * n_high
    for k in range(n_host):
        hosting[int(k * n_high / n_host)] = True
    middle = [0] * n_high
    a_gaps = sorted((g for g in range(n_high) if hosting[g]), key=lambda g: capacity(*gaps[g]))
    for k, g in enumerate(a_gaps):
        middle[g] = hosts[k]
    b_gaps = sorted((g for g in range(n_high) if not hosting[g]),
                    key=lambda g: math.sqrt(gaps[g][0]) + math.sqrt(gaps[g][1]))
    for k, g in enumerate(b_gaps):
        middle[g] = lows[n_low - 1 - k]
    half = []
    for g in b_gaps:
        x, y = gaps[g]
        half.append((capacity(x, middle[g]), g, 0))
        half.append((capacity(middle[g], y), g, 1))
    half.sort(reverse=True)
    inserted = {}
    unfit = 0
    for k, f in enumerate(sorted(floaters, reverse=True)):
        cap, g, side = half[k]
        if cap < f:
            unfit += 1
        inserted[(g, side)] = f
    word = []
    for g in range(n_high):
        word.append(ring[g])
        if (g, 0) in inserted:
            word.append(inserted[(g, 0)])
        word.append(middle[g])
        if (g, 1) in inserted:
            word.append(inserted[(g, 1)])
    assert sorted(word) == list(range(1, n + 1))
    return word, unfit


def run_cyclic(ns):
    print("cyclic words with the pair statistics of Model 1")
    print("        n   float circumference   /(pi n)           circumference - n E_1   floaters not fitting")
    for n in ns:
        word, unfit = cyclic_word(n)
        sig = [math.sqrt(i / n) for i in word]
        L, _, _ = cyclic_span(sig)
        print("  %8d   %16.6f   %.12f   %.6f                %d"
              % (n, L, L / (math.pi * n), L - n * E1, unfit))
        if n == 204800:
            n2, order = load_cyclic_word("cyclic_n204800.json")
            L2, _, _ = cyclic_span([math.sqrt(i / n2) for i in order])
            print("             certified word cyclic_n204800.json, same float evaluation:")
            print("  %8d   %16.6f   %.12f   %.6f" % (n2, L2, L2 / (math.pi * n2), L2 - n2 * E1))
            print("             built word minus certified word: %+.6f (float; no certificate was made)"
                  % (L - L2))


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "line":
        run_line([int(v) for v in args[1:]] or [25, 50, 100, 200, 400, 800, 1600, 3200])
    if not args:
        print()
    if not args or args[0] == "cyclic":
        run_cyclic([int(v) for v in args[1:]] or [1400, 2800, 5600, 11200, 22400, 44800, 204800])
