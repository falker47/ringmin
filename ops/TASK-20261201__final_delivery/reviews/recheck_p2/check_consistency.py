"""Consistency of every number printed for the re-checked claims (article vs supplement vs artifacts).
Read-only text comparison + exact/Arb relations.  usage: check_consistency.py <repo root>"""
import json
import re
import sys
from fractions import Fraction as Fr

import flint
from flint import arb

flint.ctx.prec = 256
root = sys.argv[1]
J = root + "/paper_assets/journal_p2_sidma/"
rd = lambda p: open(p, encoding="utf-8").read()
main, numbers, supp = rd(J + "main.tex"), rd(J + "numbers.tex"), rd(J + "supplement.tex")
law, words, lp, sq = (rd(J + "sections/" + f) for f in ("law.tex", "words.tex", "worked_lp_example.tex", "square_lower.tex"))
OK = True
BS = chr(92)  # backslash, to keep this file free of escape pitfalls


def T(s):
    """write TeX with '|' standing for a backslash"""
    return s.replace("|", BS)


def report(name, cond):
    global OK
    OK &= bool(cond)
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")


MAC = re.compile(re.escape(T("|newcommand{|")) + r"(\w+)" + re.escape("}{") + r"([0-9.]+)" + re.escape("}"))
mac = dict(MAC.findall(numbers))
print("macros:", mac)
report("numbers.tex defines exactly CstarLower, CstarUpper, CtwoUpper", set(mac) == {"CstarLower", "CstarUpper", "CtwoUpper"})
report("abstract spells out the same three decimals as the macros",
       T(f"${mac['CstarLower']}<C_|ast<{mac['CstarUpper']}$") in main and f"C_2<{mac['CtwoUpper']}$" in main)
report("main.tex has no other literal copy of the upper decimals outside the abstract (macros used elsewhere)",
       main.count(mac["CstarUpper"]) == 1 and main.count(mac["CtwoUpper"]) == 1)
# proposition table
m = 3200
row1 = re.search(re.escape(T("1 & m|,10^{12} & ")) + r"([0-9,\\]+)" + re.escape(T(" & |CstarUpper")), main)
row2 = re.search(re.escape(T("2 & m^2 & ")) + r"([0-9,\\]+)" + re.escape(T(" & |CtwoUpper")), main)
H1 = int(row1.group(1).replace(T("|,"), ""))
H2 = int(row2.group(1).replace(T("|,"), ""))
c1 = json.load(open(root + "/paper_assets/line_upper/certificates/p1_n03200.json"))
c2 = json.load(open(root + "/paper_assets/line_upper/certificates/p2_n03200.json"))
report("'Take m=3200' and both artifacts have n = 3200", "Take $m=3200$" in main and c1["n"] == c2["n"] == m)
report(f"printed H (p=1) {H1} = artifact span = max-min of positions", H1 == c1["span_numerator"] == max(c1["positions"]) - min(c1["positions"]))
report(f"printed H (p=2) {H2} = artifact span = max-min of positions", H2 == c2["span_numerator"] == max(c2["positions"]) - min(c2["positions"]))
report("printed D: m*10^12 (p=1), m^2 (p=2) = artifact D", c1["D"] == m * 10**12 and c2["D"] == m * m)
dec = lambda s: Fr(int(s[2:]), 10 ** (len(s) - 2))
report("artifact B fields equal the printed ceilings", Fr(*c1["B"]) == dec(mac["CstarUpper"]) and Fr(*c2["B"]) == dec(mac["CtwoUpper"]))
report("'all 5,118,400 pairs' = C(3200,2)", T("5|,118|,400") in main and m * (m - 1) // 2 == 5118400)
# other number files in the repo that restate the endpoints
lu = dict(MAC.findall(rd(root + "/paper_assets/line_upper/numbers.tex")))
v4 = dict(MAC.findall(rd(root + "/paper_assets/journal_p2_v4/numbers.tex")))
report("line_upper/numbers.tex and journal_p2_v4/numbers.tex agree with journal_p2_sidma/numbers.tex",
       lu.get("CstarLineUpper") == mac["CstarUpper"] and lu.get("CstarLower") == mac["CstarLower"] and all(v4.get(k) == v for k, v in mac.items()))
report("Remark interval upper end = line_upper CstarBlockUpper",
       T("[0.14191330499527,|allowbreak 0.14191330499528]") in main and lu.get("CstarBlockUpper") == "0.14191330499528")
# lower enclosure for C_*: article vs supplement vs macro
report("article Proposition 'lower' enclosure digits", ".14056946887766098063257" in main and ".14056946887766098063392" in main)
report("supplement abstract enclosure has the same digits",
       T("0.14056946887766098063257<|Cterm+|etaw") in supp and "<0.14056946887766098063392." in supp)
report("CstarLower 0.1405694688 is a truncation of the enclosure's lower end (safe)", dec(mac["CstarLower"]) < Fr(14056946887766098063257, 10**23))
report("1/8 < CstarLower < CstarUpper < four-block lower end", Fr(1, 8) < dec(mac["CstarLower"]) < dec(mac["CstarUpper"]) < dec("0.14191330499527"))
# square radii
f_inline, f_frac = T("(434+4|sqrt2)/(1587|pi)"), T("|frac{434+4|sqrt2}{1587|pi}")
report("C_2 lower endpoint (434+4sqrt2)/(1587pi): abstract, section 'upper', supplement abstract, Theorem SM13.1 all agree",
       f_inline in main and f_frac in main and f_inline in supp and f_frac in sq and T("(434+4|sqrt2)/1587 .") in sq)
low = (434 + 4 * arb(2).sqrt()) / (1587 * arb.pi())
old = arb(857) / (3000 * arb.pi())
report("'approximately 0.08818344' and 'approximately 0.09093052' printed, correct to the printed digits",
       "approximately $0.08818344$" in main and "approximately $0.09093052$" in main
       and bool(abs(low - arb("0.08818344")) < arb("5e-9")) and bool(abs(old - arb("0.09093052")) < arb("5e-9")))
report("857/(3000 pi) printed twice in main.tex", main.count(T("857/(3000|pi)")) == 2)
report("lower endpoint < CtwoUpper < 857/(3000pi); 1/(6pi) < lower endpoint",
       bool(low < arb(mac["CtwoUpper"])) and bool(arb(mac["CtwoUpper"]) < old) and bool(1 / (6 * arb.pi()) < low))
report("supplement theorem concerns liminf R_2^*(n)/n^3", T("|liminf_{n|to|infty}|frac{R_2^*(n)}{n^3}") in sq)
report("article cites s1-thm:square-lower; label exists; supplement inputs the section",
       "s1-thm:square-lower" in main and T("|label{thm:square-lower}") in sq and T("|input{sections/square_lower}") in supp)
# LP example vs table vs theorem
report("worked example: 37/162 in text and table; bracket 5/(81pi), 32/(81pi) and table [5/81,32/81]",
       "equal $37/162$" in lp and "$37/162$ &" in lp and "$[5/81,32/81]$ & $1/3$" in lp
       and T("|frac{5}{81|pi}|le C_2|le|frac{32}{81|pi}") in lp)
report("37/162 -+ 1/6 = 5/81, 32/81 ; 7/32 -+ 1/4 = -1/32, 15/32 ; 41/216 - 1/6, + 1/4 = 5/216, 95/216",
       (Fr(37, 162) - Fr(1, 6), Fr(37, 162) + Fr(1, 6)) == (Fr(5, 81), Fr(32, 81))
       and (Fr(7, 32) - Fr(1, 4), Fr(7, 32) + Fr(1, 4)) == (Fr(-1, 32), Fr(15, 32))
       and (Fr(41, 216) - Fr(1, 6), Fr(41, 216) + Fr(1, 4)) == (Fr(5, 216), Fr(95, 216)))
report("words.tex: 'k=r=64 gives width 1/(32pi) < 0.01'", T("$1/(32|pi)<0.01$") in words and bool(1 / (32 * arb.pi()) < arb("0.01")))
report("C_2 >= 1/(6pi) printed in Corollary profile-powers and in section 'upper'",
       T("C_2|ge 1/(6|pi)") in words and T("$1/(6|pi)|le C_2<|CtwoUpper$") in main)
print("OVERALL:", "PASS" if OK else "FAIL")
sys.exit(0 if OK else 1)
