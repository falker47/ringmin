# Global Bounds and Asymptotics

This thematic ledger owns stable global lower and upper bounds, induced-subset
limits, heuristic larger-`n` observations, disproved asymptotic claims, and
open global questions. Linked proof notes remain authoritative for
mathematical detail.

## Exact post-arXiv-v1 global and asymptotic results

### Global normalized limit and effective variational characterization

**Status:** exact theorem with matching variational upper/lower theory,
after arXiv v1; separately internally adversarially validated, external
acceptance pending. This entry solely owns the global theorem.

For marks a_i in [0,1], let b(a) be the minimum span of a line placement
with every pair separated by at least sqrt(a_i*a_j), allowing zero marks
to coincide. Let b_n=b(1/n,...,1). Then

```text
C_* = lim_(n->infinity) R*(n)/n^2 = (1/pi)*lim b_n/n,
C_* = (1/pi)*inf_(n>=2) (b_n+1)/n,
b_n/(pi*n)-1/n <= R*(n)/n^2 <= (b_n+1)/(pi*n), n>=3.
```

The proof uses exact angular inequalities, a unit closing gap, genuine-label
concatenation and sorted quantile reassignment. It covers arbitrary orders,
all pairs, both arcs, every large integer size and both parities.

An effective finite variational characterization is as follows. For all
words w of length r over {1/k,...,1}, compute their exact minimum line span
ell(w) by the all-predecessor longest-path recurrence. Minimize
lambda_(k,r)=(1/r)*sum_w p_w*ell(w) over p_w>=0 with total mass one and
expected count r/k of each type. For every k>=1 and r>=2,

```text
(lambda_(k,r)-1/k)/pi <= C_* <= (lambda_(k,r)+1/r)/pi.
```

The type-quantization error is at most 1/k; the omitted block-boundary cost
is at most 1/r. Rational mixtures recover actual feasible placements, so
there is no unquantified cyclic relaxation or continuum transfer debt.
Directed radical costs and rational primal/dual LP certificates yield
arbitrarily small certified intervals in principle. There are k^r words;
efficient high-precision evaluation, an elementary closed form and a unique
microscopic extremizer are not asserted. Current explicit endpoint bounds
remain useful and are owned by their respective entries below.

**Source:** `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md`, Sections 1-6;
independent bounded line/quantile and rational word-LP checkers, corrections
and internal review in `ops/TASK-20260911__global_variational_limit/`.

### Optimized induced-terminal-subset global lower bound

**Status:** exact theorem / proved corollary, after arXiv v1.

Deleting circles from an actual feasible configuration preserves central
tangency and all surviving pairwise constraints. Thus for every
`k>=1,n>=k+2`, with the original radii retained,

```text
R*(n) >= R*({k,...,n})
      = min_sigma R_full(sigma)
      >= min_sigma R_chain(sigma) = R_{k,n}.
```

This uses the published Supnick theorem for arbitrary distinct positive
radii; it requires no full feasibility of the minimizing chain. Deletion
also proves that `R*(n)` is nondecreasing. More generally, for any integer
sequences with `k->infinity` and `n/k->lambda>1`, both Supnick parities and
uniform angular errors give

```text
R_{k,n}/k^2 -> rho(lambda)
  = (2/pi) integral_1^((lambda+1)/2) sqrt(x(lambda+1-x)) dx.
```

Writing `tau` for the unique root of `tau=cos(tau)` in `(0,pi/2)`, exact
optimization over `lambda>1` has the unique solution

```text
lambda_*=(1+sin(tau))/(1-sin(tau)),
C_term=tau/(pi(1+sin(tau))),
liminf_{n->infinity} R*(n)/n^2 >= C_term,
lambda_*=5.12767681049949...,
C_term=0.1405690808452567....
```

The decimals are independently bracketed diagnostics, not proof premises.
This is the exact best coefficient in the proportional terminal-subset
deletion family. Boundary coefficients are `0` as `lambda` decreases to
`1` and `1/8` as `lambda` tends to infinity. The earlier `lambda=4`
coefficient `rho/16` is strictly smaller than `C_term` but still exceeds
`3/22>1/8` exactly.

Both `R*(n)=n^2/8 (1+o(1))` and `n^2/8-R*(n)=O(sqrt(n))` remain
**disproved claims**. This single-subset theorem supplies no explicit
threshold, matching upper bound, true liminf/limsup, existence of a normalized
limit, or floating-set conclusion. The fixed finite-union theorem below closes the fixed-shape
nonterminal optimization, and the later exact finite theorem closes every
arbitrary `n`-dependent choice of one induced subset. For the first coupled
case see the two-terminal-subset entries below; one-level coupling has
subquadratic gain, and the macroscopic-discriminator entry identifies a
restricted-order excess. The later common-chain-stability entry supplies
the uniform argument and its global corollary for one fixed macroscopic
pair. More general coupling and the true global coefficient remain open.
The arXiv-v1 record
and finite certification scope remain unchanged.

**Source:** `research/INDUCED_SUBSET_ASYMPTOTIC_LOWER_BOUND.md`;
exact/symbolic audits in
`ops/TASK-20260904__optimized_terminal_subset_bound/`. The earlier special
`lambda=4` dossier remains historical evidence.

### Terminal dominance for every fixed finite-union induced subset

**Status:** exact continuum theorem / exact terminal-dominance theorem /
proved single-subset optimization corollary, after arXiv v1.

For every fixed positive-measure finite union of normalized intervals
`A subset [0,1]`, with length `L` and increasing quantile `Q_A`, the Supnick
chain coefficient is

```text
C(A)=(2/pi) integral_0^(L/2) sqrt(Q_A(t)Q_A(L-t)) dt.
```

The earlier uniform angular/root proof extends to sets touching zero because
for `R=rn^2`, `r>=r_0`, and all retained `1<=a,b<=n`, denominator
rationalization is uniformly `O(n^-2)` per edge and the arcsine remainder is
`O(n^-3)`; no positive normalized lower endpoint is needed.

The exact tail-capacity inequality

```text
|A intersect [0,x]| >= L-(1-x)
```

at `x=1-L+t` gives the pointwise quantile dominance

```text
Q_A(t)<=1-L+t,                     0<t<L.
```

Applying it at `t` and `L-t` in the functional proves

```text
C(A)<=C([1-L,1])<=C_term.
```

The first equality holds exactly when `A=[1-L,1]` modulo a Lebesgue-null
set: equality of the nonnegative integrand difference forces the terminal
quantile almost everywhere on both halves, and the generalized-inverse
distribution identity reconstructs the set measure. The accepted terminal
optimization makes the second equality unique at

```text
L=L_*=1-1/lambda_*=2 sin(tau)/(1+sin(tau)).
```

Consequently `C(A)=C_term` exactly for `A=[1/lambda_*,1]` modulo null sets.
This optimizes one fixed normalized finite-union induced subset, including
any fixed finite number of gaps. This continuum theorem itself does not cover
`A=A_n`, moving endpoints, a growing number of components, or diagonal
limits; the exact finite theorem below separately closes all of those cases
for one selected subset. Neither theorem covers genuinely coupled
information from several induced subsets, geometric upper bounds, or the
true Ringmin leading coefficient.

**Source:** `research/ONE_GAP_TERMINAL_SUBSET_VARIATION.md`; exact finite-grid
quantile/equality audit and dependency checks in
`ops/TASK-20260904__finite_union_terminal_dominance/`.

### Exact finite dominance for every induced subset

**Status:** exact finite theorem / exact asymptotic corollary, after arXiv v1.

For every `n`, every `3<=N<=n`, and every

```text
S={r_1<...<r_N} subset {1,...,n},
T={n-N+1,...,n},
```

the common Supnick rank-edge multiset and the order-statistic inequalities
`r_i<=n-N+i` give, at every fixed `R>0`, coordinatewise dominance of the
terminal closure sum. Strict angular monotonicity and decreasing-root
transfer prove

```text
R_chain(Supnick(S))<=R_chain(Supnick(T)),
```

with equality exactly when `S=T`.

For `0<=L<=1`, define

```text
G(L)=(2/pi) integral_0^(L/2) sqrt((1-L+t)(1-t)) dt.
```

A parity-uniform triangular-array argument for every moving terminal lower
endpoint proves that if arbitrary subsets `S_n` have `|S_n|/n->L`, then

```text
limsup R_chain(Supnick(S_n))/n^2<=G(L).
```

The boundary regimes are exact: the right side is `0` at `L=0` and `1/8`
at `L=1`. It has the unique maximum `C_term` at
`L_*=1-1/lambda_*`. With no cardinality limit or shape assumption at all,

```text
limsup R_chain(Supnick(S_n))/n^2<=C_term.
```

Every subsequence attaining `C_term` must have
`|S_n|/n->L_*=1-1/lambda_*`; no asymptotic subset-shape uniqueness follows.

This is sharp: the finite maximum over every subset and cardinality is the
maximum over terminal subsets, and its normalization tends to `C_term`.
Thus no arbitrary choice of one induced-subset chain bound improves that
leading coefficient. A pointwise maximum of individual subset bounds is
also inside the same envelope, but no conclusion is made for a genuinely
coupled-subset method, `R_full`, geometric upper bounds, or the true Ringmin
coefficient.

**Source:** `research/FINITE_INDUCED_SUBSET_DOMINANCE.md`; independent finite
enumeration and task evidence in
`ops/TASK-20260904__finite_induced_subset_dominance/`.

### Two coupled terminal subsets: exact finite separation

**Status:** exact counterexample / exact minimal-ambient-size theorem /
disproved universal equality, after arXiv v1.

For integers `3<=N<M<=n`, retain the original radii in
`T_j={n-j+1,...,n}`, and define

```text
A_j=R_chain(Supnick(T_j)),
B_{M,N}=min_{sigma on T_M}
             max{R_chain(sigma),R_chain(sigma|T_N)}.
```

Deletion from actual feasible configurations gives
`R*(n)>=B_{M,N}>=max{A_M,A_N}`. At `n=M=8,N=7`, with
`r_0=R_chain((1,7,3,5,4,6,2,8))`, the exact result is

```text
A_7<23/4<r_0=A_8<144/25,
B_{8,7}>max{A_8,A_7}+1/6000.
```

Every admissible triple with `n<=7` has equality, so 8 is the smallest
ambient counterexample size. A matrix-level strict anti-Monge perturbation
proves a positive cost gap for every other larger tour without enumeration;
the unchanged tour incurs the positive induced seam defect.

If the outer inclusion must be proper (`M<n`), the exact counterexample
is `n=13,M=12,N=11`, with

```text
B_{12,11}>max{A_12,A_11}+1/5000.
```

Every proper-outer-set triple with `n<=12` has equality, so 13 is minimal
under that convention. Both interpretations of the nested-set notation
therefore have a negative answer.

The same proof establishes uniqueness of the chain-optimal undirected
Supnick cycle for distinct positive radii. The top-four restriction of the
five-rank optimum is already nonoptimal, giving the smallest-cardinality
compatibility obstruction `M=5,N=4`. Yet the minimax equality holds at
`n=5`: simultaneous optimality is sufficient, not necessary for it.

The finite strict gain does not compute either minimax or geometric
optimum, improve `C_term`, establish asymptotic gain, classify all strict
triples, or expand global certification. This entry solely owns the finite
coupled result and its strictness/compatibility consequences; the next entry
resolves the one-level asymptotic scale. Prior one-subset results are unchanged.

**Source:** `research/COUPLED_TERMINAL_SUBSETS.md`; eight rational closure
gates corroborated by two independent angular formulas in
`ops/TASK-20260908__coupled_terminal_subsets/check_exact.py`.

### One-level terminal coupling: uniform linear gain and eventual equality

**Status:** exact theorem / proved asymptotic corollaries, after arXiv v1.

With precisely the preceding definitions, set M=n-k+1,N=n-k, so that
T_M={k,...,n} and T_N={k+1,...,n}. For all integers k>=1,n>=k+3,

```text
0<=G_{k,n}:=B_{M,N}-max{A_M,A_N}<=n/2.
n>=48k(k+1)^2 implies A_M<A_N, B_{M,N}=A_N, G_{k,n}=0.
```

Deleting k from the larger Supnick tour adds at most one pair angle;
the global closure derivative inequality -F'(R)>=F(R)/(R+n) converts
that seam defect to the uniform n/2 radius bound. For eventual equality,
insert k into the smaller Supnick tour's (k+1,n) edge. A degree-count
lower bound on its root and an analytic endpoint derivative estimate
make this insertion strictly decrease the closure sum at A_N.
Neither proof enumerates tours or assumes their full geometric feasibility.

Thus every fixed k has G_{k,n}=o(n^2), indeed eventual zero. Explicit
sufficient cutoffs are n>=192 for k=1 and n>=864 for k=2; these do not
contradict the preceding strict finite gaps at n=8 and n=13 and are not
claimed minimal. Both parities and the smallest admissible N=3 are covered.
The imported terminal-array theorem gives B_{n-k+1,n-k}/n^2->1/8 for
fixed k. Uniformity of n/2 also rules out a leading quadratic gain for
any moving one-level k(n); its limsup remains at most C_term by the
existing single-subset envelope.

This result rules out the one-level mechanism as a route to a stronger
leading coefficient. It does not classify all finite equality cases,
give a sharp transient gain bound, settle simultaneous multilevel or
widely separated coupling, prove any full feasibility or global optimum,
or change the existing global coefficients or finite certification scope.
This entry solely owns the one-level gain result; the earlier finite
counterexamples and single-subset theorems keep their own entries.

**Source:** `research/COUPLED_TERMINAL_ONE_LEVEL_ASYMPTOTICS.md`;
bounded exact checks, separate symbolic identities and optional prescribed
numerical diagnostics in `ops/TASK-20260909__coupled_terminal_scale/`.

### Macroscopic terminal deletion: exact prescribed-order discriminator

**Status:** exact chain-limit theorem / exact strict-comparison theorem,
after arXiv v1.

For fixed 0<q<beta<1, let S_q(n) be the Supnick cycle on
{floor(q*n),...,n} and I_{q,beta}(n) its cyclic restriction to
{floor(beta*n),...,n}, retaining the original radii. Put s=1+q,c=s/2.
The exact restricted edges, including the new step-two high chords and
the closing seam, give in both cardinality parities

```text
R_chain(I_{q,beta}(n))/n^2=Psi(q,beta)+O_{q,beta}(1/n),
pi*Psi(q,beta)
 =2 integral_beta^c sqrt(x*(s-x)) dx+[1-(s-beta)^2]/2,  beta<=c,
 =(1-beta^2)/2,                                       beta>=c.
```

The two branches agree at the midpoint; the proof covers floors and
brackets the root before substituting uniform angular errors. The
continuous extension Psi(q,q) is the outer terminal coefficient C(q).
For beta<c the derivative has the exact sign of 1+q-5*beta.

At the terminal optimizer q_*=1/lambda_* defined in this ledger's terminal
entry, rational Taylor inequalities prove 3/17<q_*<1/5 and hence

```text
Psi(q_*,beta)>C_term       for every beta in [1/5,23/100].
```

Strictness actually holds throughout q_*<beta<=(1+q_*)/5. This refutes
the proposed universal comparison for this prescribed common order and
identifies only a candidate of quadratic incompatibility. It is not a
positive lower bound on the minimax over common tours: controlling competing
outer tours requires the additional stability theorem below. This
prescribed-order result supplies no minimax optimization, new global
coefficient, R_full conclusion, upper construction or certification. Stable
ownership of this discriminator is solely this entry; independent external
mathematical acceptance remains separate.

**Source:** `research/MACROSCOPIC_TERMINAL_DISCRIMINATOR.md`, Sections 1-7;
bounded integer/Fraction checks, symbolic identities and optional numerical
corroboration in `ops/TASK-20260909__macroscopic_terminal_discriminator/`.

### Quantitative stability for the fixed macroscopic common-chain pair

**Status:** exact theorem / quantitative asymptotic stability / asymptotic
minimax lower bound / proved global corollary, after arXiv v1.

Fix the terminal optimizer q_*=1/lambda_* and beta=23/100, retaining the
original radii in T_q(n)={floor(q*n),...,n}. For every integer n>=10^14
and every cyclic order sigma of T_q_*(n),

```text
R_chain(sigma) <= (C_term+10^-12)*n^2
    implies
R_chain(sigma|T_beta(n)) >= (C_term+10^-5)*n^2.
```

An exact order-uniform sandwich places R_chain between
sum_edges sqrt(a*b)/pi-n and sum_edges sqrt(a*b)/pi. For normalized
sqrt-product weights, an anti-Monge dual potential bounds the mean squared
deviation from reflected endpoints by eight times the outer cost excess
over the reflected assignment reference. Explicit maximal-run accounting
controls the induced cost even when deleted vertices are consecutive.
Rational inequalities give an ideal deletion margin greater than 1/5000
in edge-cost units; explicit floor errors finish the implication for both
outer and inner parities. The reference is a relaxation, not a tour.

This resolves the proposed uniform stability question positively, beyond
the earlier prescribed-order discriminator.

Deleting from any full feasible order omega at radius R retains the
original radii and all surviving pair constraints. The directed gaps,
including the wrap, give both induced chain roots at most R. The two
restrictions share sigma=omega|T_q_*(n); taking fixed-order infima gives
their maximum at most R_full(omega). The implication above and
10^-5>10^-12 force R_full(omega)>(C_term+10^-12)*n^2 for every omega.
The finite minimum over cyclic orders then proves

```text
R*(n) > (C_term+10^-12)*n^2              for every integer n>=10^14,
liminf R*(n)/n^2 >= C_term+10^-12.
```

This finite theorem and its original corollary retain their constants and
cutoff. The Section 9 minimax extension preserves the outer excess e
on both branches of the stated deletion inequality. With the same q, beta,
original radii and ambient normalization, define

```text
B_n=min_{sigma cyclic on T_q(n)}
          max{R_chain(sigma),R_chain(sigma|T_beta(n))},
D=integral_q^(23/100) [1+q-x-2*sqrt(x*(1+q-x))] dx,
eta_60=D^2/(3600*pi).
```

The exact scalar minimum of max{e,e+D-60*sqrt(e)} is D^2/3600. The
uniform finite estimates, followed by full-feasible deletion, prove

```text
R*(n)>=B_n,
B_n/n^2 >= C_term+eta_60-3/n                    (n>=102),
liminf B_n/n^2 >= C_term+eta_60,
liminf R*(n)/n^2 >= C_term+eta_60,
R*(n)>=B_n>(C_term+5.152e-10)*n^2               (n>=10^14).
```

Exact rational Taylor/integral enclosures give

```text
0.00241410289623904895465331017 < D
  < 0.00241410289623904895465331018,
5.1529885884211781970537738e-10 < eta_60
  < 5.1529885884211781970537739e-10.
```

This is more than 515 times the old 10^-12 gap. It is the sharp scalar
consequence of the stated 60*sqrt(e) estimate, not a ceiling on sharpened
deletion estimates or the broader two-level method, and not a tour or
geometric upper bound. Both liminf inequalities at C_term+eta_60 are
non-strict; strict liminf comparisons hold at smaller rational endpoints.
No minimizing common tour, sharp geometric coefficient, normalized limit,
upper construction, finite optimum certificate or paper revision is
supplied. External independent mathematical acceptance remains separate.
The square-root loss in the deletion estimate is now **proved not sharp
for actual cyclic orders**. With exactly e=W(sigma)-J_n and
Delta=W(sigma|T_beta(n))-W(sigma)-D_n, every n>=102 and every outer tour
satisfy the exact theorem

```text
|Delta|<=24*e^(2/3)+432*e,
sup_{n>=102, sigma: 0<e<=epsilon} |Delta|/sqrt(e)
 <=24*epsilon^(1/6)+432*sqrt(epsilon) -> 0.
```

The proof retains signed first variations through an exact reflected-edge
measure with equal grid marginals. Maximal nonisolated deleted runs cost
O(e); only crossings of a midpoint deletion cutoff remain after primitive
cancellation. Exact strip counts cover arbitrarily small excess, floors,
wrap and both parities without an additive mesh error. Thus no actual-tour
family realizes a positive square-root lower scale. Section 11.6 now proves
exponent 2/3 sharp for the signed Delta, as recorded below. Section 11
supplies the improved information used by the refinement below; its
deletion estimates alone do not compute a global coefficient.
The eta_60 statement retains its original scalar information scope.

**Midpoint crossing sharpness (Section 11.5; exact counterexample family /
proved sharp exponent for K).** Retain exactly the reflected-edge measure
mu, its energy E and midpoint B from Section 11. For every multiple m of
10 with m>=40, take n=m^2, k=floor(q*n), ell=23*n/100 and relabel the
canonical Supnick cycle by swapping the adjacent label blocks
{ell-m,...,ell-1} and {ell,...,ell+m-1}. This remains a single genuine
cyclic tour with exact degree two and both grid marginals. For N=n-k+1
and c_N=1 for odd N, c_N=2 for even N, its crossing term is exactly

```text
E=(4*m^3+N-c_N)/n^3,
K=(2*m^2-m+1)/n^2,
E -> 0,  K/E^(2/3) -> 2^(-1/3).
```

Consequently no uniform K=O(E^alpha) for alpha>2/3, no K=O(E), and no
uniform K=o(E^(2/3)) hold over genuine tours. The optimized uniform
K<=3*E^(2/3) gives the matching exponent. The exact formulas include
the actual floor, both parities, the cyclic wrap and the oriented-atom
factor 1/(2*n). This obstruction also holds with e in place of E since
E/8<=e<=E/(8*a). It does not by itself prove sharpness for signed Delta,
optimize a multiplicative constant or change a global coefficient.

**Signed discrepancy sharpness (Section 11.6; exact formula / rigorous
asymptotic theorem / disproved stronger uniform bounds).** For precisely
the same sigma_m, let t_beta=1+q-beta, A_q=1-sqrt(beta/t_beta)>0 and
C_q=1/(4*sqrt(beta*t_beta)). Exact isolated-deletion accounting gives

```text
Delta<0                       for every m in 10N, m>=40,
Delta=-A_q/m^2-C_q/m^3+O(m^-4),
|Delta|/E^(2/3) -> A_q/4^(2/3)>0.
```

The exact finite radical formula (39f) retains k=floor(q*n), the seam,
both outer parities and every induced replacement edge. The unshifted
interior first variations cancel; newly deleted block labels have two
negative defects and produce the leading signed term. Uniform Taylor
remainders include the one-sided endpoint grid and floor error. Thus no
uniform |Delta|=O(E^alpha) for alpha>2/3, nor little-o(E^(2/3)), is possible
even near E=0. With the existing upper envelope, exponent 2/3 is sharp.
The comparison E/8<=e<=E/(8*a) proves the same stronger-exponent and
little-o obstructions in e, without asserting a limit for |Delta|/e^(2/3).
No optimal multiplicative constant, minimax tour, geometric feasibility,
new global coefficient or expanded finite certification follows.

**Optimized midpoint split (Sections 11.3-12; exact scalar theorem /
proved corollary).** For E>0, h=E^(1/3)/2 uniquely minimizes the already
proved 4*h^2+E/h, giving K<=3*E^(2/3). At E=0 the infimum is zero and
is not attained for h>0; the exact measure gives K=Delta=0 directly.
The previous remainders and E<=8*e give the 24-envelope above. The
constant 3 is sharp only for this split objective; no tour saturation or
optimal tour-deletion constant follows.

For d>0, define t(d)>0 by 432*t(d)^3+24*t(d)^2=d and m(d)=t(d)^3;
set m(d)=0 for d<=0. The exact scalar minimum over e>=0 of
max{e,e+d-24*e^(2/3)-432*e} is m(d), uniquely attained at e=m(d).
With t_*=t(D), eta_split=m(D)/pi and
A=1+[5+(19/2)*3*t_* /(48+1296*t_*)]/pi<2.592953, the strongest
finite formula and its propagated consequences are

```text
R*(n)>=B_n,
B_n/n^2 >= [J_n+m(D_n)]/pi-1/n                         (n>=102),
B_n/n^2 >= C_term+[m((D-19/(2*n))_+)-5/n]/pi-1/n        (n>=102),
B_n/n^2 >= C_term+eta_split-A/n                        (n>=102),
liminf B_n/n^2 >= C_term+eta_split,
liminf R*(n)/n^2 >= C_term+eta_split,
R*(n)>=B_n>(C_term+2.5468e-7)*n^2                      (n>=10^12),
2.546841764900829732093748e-7 < eta_split
  < 2.546841764900829732093749e-7,
0.1405693355294332566284894404 < C_term+eta_split
  < 0.1405693355294332566284894405.
```

Here x_+=max{x,0}. Fresh rational Taylor/integral/cubic gates prove these
enclosures and 1.917<eta_split/eta_new<1.918, where eta_new=t_40^3/pi,
432*t_40^3+40*t_40^2=D denotes the preceding 40-envelope coefficient.
That prior bound remains valid, with its original dossier unchanged.
The strict improvement of m(d) holds for every d>0. Monotonicity and
convexity of the new m propagate the same 5/n and 19/(2*n) errors,
including when the lower D estimate is nonpositive. Each lower bound
transfers to R*(n) only by deletion from a full feasible configuration,
with nested common orders and original radii.

The old 60*sqrt(e) inequality and 40-envelope are nonbinding at the new
scalar crossing for 0<d<2. Scalar sharpness concerns only the stated
aggregate inequalities; no tour realizing the scalar minimum, sharp
geometric coefficient or normalized global limit is proved. Signed-exponent
sharpness is the separate Section 11.6 result above. Liminf comparisons
at C_term+eta_split remain non-strict. No new finite certificate or
publication change is supplied.

This entry alone owns the stability theorem, deletion-exponent improvement,
crossing-term and signed-discrepancy sharpness, minimax extension and
global corollaries.

**Source:** `research/COMMON_CHAIN_QUANTITATIVE_STABILITY.md`, Sections 1-12;
bounded exact and numerical corroboration in
`ops/TASK-20260910__common_chain_stability/check_stability.py` and its dossier.
The analytic global transfer and exact checks are recorded separately in
`ops/TASK-20260910__common_chain_global_corollary/`.
The minimax extension and its exact enclosures are supported by
`ops/TASK-20260910__two_level_minimax_bound/check_minimax.py` and its dossier.
The uniform exponent improvement is proved in Section 11, with bounded
deterministic exact/symbolic/numerical support in
`ops/TASK-20260910__deletion_exponent_sharpness/check_sharpness.py`
and its dossier; external independent review remains separate.
The exact crossing obstruction is proved in Section 11.5 and has bounded
integer/rational corroboration in
`ops/TASK-20260911__midpoint_crossing_sharpness/check_crossing.py` and its
dossier; no general-tour enumeration or production imports are used.
The signed discrepancy is proved analytically in Section 11.6, with
bounded exact radical identities and rational numerical enclosures in
`ops/TASK-20260911__signed_discrepancy_family/check_signed_discrepancy.py`
and its dossier; no production or previous-checker imports are used.
The optimized split, updated Section 12 minimax, rational enclosures
and finite/global consequences are supported by
`ops/TASK-20260911__optimized_midpoint_split/check_split.py` and its dossier,
without production, saved-result or previous-checker imports. The prior
`ops/TASK-20260910__refined_two_level_minimax/check_refined_minimax.py`
and its dossier retain the historical 40-envelope coefficient checks.

### Three-level common-chain bound from a shared crossing budget

**Status:** exact theorem / rigorous continuum relaxation / order-uniform
finite minimax bound / proved global corollary, after arXiv v1.

Fix q=q_*, beta_1=1/5, beta_2=23/100, and original radii in
T_b(n)={floor(b*n),...,n}. For the SAME cyclic order sigma on T_q(n),
put sigma_i=sigma|T_beta_i(n) and

```text
B_n^(3)=min_sigma max{R_chain(sigma),R_chain(sigma_1),R_chain(sigma_2)},
D_i=integral_q^beta_i [1+q-x-2*sqrt(x*(1+q-x))] dx,
h_1=3/1000, h_2=9/1000, H=h_1+h_2, Q_3=h_1^3+h_2^3,
L=16+432*H,
eta_3=(h_1*D_1+h_2*D_2-8*Q_3)/(pi*L),
A_3=1+[5+19*H/(2*L)]/pi<2.593263.
```

The outer reflected-edge measure has one energy E shared by both cutoff
crossings K_i. The new exact joint inequality
h_1*K_1+h_2*K_2<=4*Q_3+E holds whenever the two strip widths sum to at
most the cutoff separation. Pairs crossing both cutoffs spend E only once.
The existing anti-Monge and run estimates apply at each cutoff after their
finite domain hypotheses are checked; their constants remain unchanged.
A continuum relaxation retains both deletion discrepancies against this
same outer measure and follows rigorously from simultaneous weak limits.
No recovery of arbitrary relaxed measures as tours is asserted.

Writing J_n and D_(i,n) for the reflected grid reference and deletion
sums in the proof, and F_n=h_1*D_(1,n)+h_2*D_(2,n)-8*Q_3, the theorem is

```text
R*(n)>=B_n^(3),
B_n^(3)/n^2 >= [J_n+(F_n)_+/L]/pi-1/n                 (n>=1000),
B_n^(3)/n^2 >= C_term+eta_3-A_3/n                     (n>=1000),
liminf B_n^(3)/n^2 >= C_term+eta_3,
liminf R*(n)/n^2 >= C_term+eta_3,
2.6023553183e-7 < eta_3 < 2.6023553184e-7,
5.5513553e-9 < eta_3-eta_split < 5.5513554e-9,
R*(n)>=B_n^(3)>(C_term+eta_split+11/2000000000)*n^2    (n>=10^12).
```

Full-feasible deletion proves the global transfer for all orders, with
nested restrictions, original radii, both parities and cyclic wrap.
Liminf at C_term+eta_3 is non-strict; the comparison with the old bound is
strict. The fixed witnesses establish a positive improvement without
optimizing strip widths or tuning the old two-level constants. They do not
identify the three-level minimax or any sharp geometric coefficient, imply
a normalized global limit, expand finite certification or revise arXiv v1.
The preceding entry retains ownership of eta_split and the two-level theory;
this entry alone owns the new three-level theorem and its global corollary.

**Source:** `research/THREE_LEVEL_COMMON_CHAIN.md`, Sections 1-6; standalone
exact arithmetic, prescribed grid-coupling checks and negative controls in
`ops/TASK-20260911__three_level_common_chain/check_three_level.py` and its
dossier. No tour enumeration or production imports. Analytic arguments
supply the universal quantifiers; independent acceptance remains separate.

### Arbitrarily many finite cutoffs with one shared crossing energy

**Status:** exact theorem / sharp unrestricted pointwise width condition /
proved finite common-chain and global corollary / universal ceiling for
its scalar gain, after arXiv v1. The new ceiling awaits independent review.

For any fixed finite m>=1, ordered cutoffs B_1<...<B_m and positive
widths satisfying h_i+h_(i+1)<=B_(i+1)-B_i, one common measure with the
midpoint strip bound nu(|x-B_i|<=h_i)<=4*h_i satisfies

```text
sum_i h_i*K_i <= 4*sum_i h_i^3+E.
```

Crossed cutoffs form one consecutive block; summing adjacent separations
bounds the whole block's long contribution by |x-z|^2. The widths are
necessary and sufficient for that pointwise charging rule on the entire
real line. They are only sufficient on a fixed grid or for the integrated
bound; no optimal strip constant or tour saturation is asserted. An exact
four-cutoff equal-grid-marginal coupling, also obtained by reflection from
a symmetric edge measure, violates the unseparated integrated claim by
1/1250. It is not asserted to be a single cyclic tour.

With q=q_* and any fixed q<beta_1<...<beta_m<=23/100, retain original
radii and let M_(n,m+1) minimize the largest chain root of one outer order
on T_q(n) and all its nested restrictions. There are m+1 levels. Set

```text
H=sum_i h_i, Q_3=sum_i h_i^3, L=16+432*H,
F_n=sum_i h_i*D_(i,n)-8*Q_3, F=sum_i h_i*D_i-8*Q_3,
eta(h)=F_+/(pi*L), A(h)=1+[5+19*H/(2*L)]/pi.
```

Here the reflected reference J_n and deletion sums/integrals are defined
in the source. For every n satisfying its explicit finite stability and
midpoint separation gates, with the SAME outer energy at each cutoff,

```text
R*(n)>=M_(n,m+1),
M_(n,m+1)/n^2 >= [J_n+(F_n)_+/L]/pi-1/n,
M_(n,m+1)/n^2 >= C_term+eta(h)-A(h)/n.
```

Strict macroscopic separation supplies an explicit eventual finite gate;
weak macroscopic separation gives both liminf bounds at C_term+eta(h)
by a limiting scaling of widths. Weak separation alone does not discharge
the finite floor loss. The constants 8 and 54 and the errors 5/n and
19/(2n) come from the existing stability proof with its domain checked
at every cutoff. The geometric transfer uses deletion from full feasible
configurations, nested common orders, original radii and closing gaps.

This entry owns the arbitrary-finite-cutoff extension and its corollary.
The preceding entry retains the fixed three-level numerical theorem; the
following entry owns the new fixed four-level application. The general
corollary itself selects no numerical lower endpoint.

The method-ceiling question for this ENTIRE family is now resolved. For
every finite m>=1, q<beta_1<...<beta_m<=23/100 and nonnegative widths
with weak adjacent macroscopic separation, the unchanged functional obeys

```text
0 <= eta(h) < U=8444510567073/5026544000000000000
             < 21/12500000 = 1.68e-6.
```

The proof sums adjacent separations to bound H<23/100-q for m>=2.
For m=1 there is no separation condition: F>0 implies
h<3/100<23/100-q; F<=0 gives eta=0, and does NOT bound h.
Positivity of the deletion integrand makes D(beta) increasing on this
domain. Exact Taylor/binomial-tail enclosures of q, D(23/100) and pi,
and pi*(16+432*H)>=16*pi, give the displayed strict rational ceiling.
Zero widths, weak equality and all finite cutoff counts are included.

This bounds only Section 9's gain with q=q_*, the specified cutoff domain,
shared penalty 8*sum h_i^3 and denominator pi*(16+432*H). It does not
identify its sharp supremum, bound the actual common-chain minimax or
full geometry from above, limit other coupled bounds or sharper estimates,
discharge finite floor gates, or prove growing-m/infinite-cutoff transfer.
The best lower endpoint is unchanged. No width/cutoff optimization,
minimax recovery, geometric upper bound or finite certificate follows.

**Source:** `research/THREE_LEVEL_COMMON_CHAIN.md`, Sections 7-10 and 13; standalone
exact checks in `ops/TASK-20260911__finite_shared_crossing/check_finite_crossing.py`
and its dossier, plus
`ops/TASK-20260911__shared_crossing_method_ceiling/check_method_ceiling.py`
and its dossier. The latter independently reproduces the ceiling's rational
gates and one-cutoff sign controls, without production, prior-checker or
saved-result imports. Universal quantifiers are analytic; bounded checks
and external independent acceptance remain separate.

### Four-level improvement at a fixed rational witness

**Status:** exact theorem / order-uniform finite bound / proved asymptotic
global corollary / unique fixed-cutoff width optimum, after arXiv v1.
The user identifies the Section 11 witness HEAD as accepted. The new
Section 12 width optimum awaits independent review; the accepted finite
shared-crossing corollary is its premise.

Fix the three cutoffs and widths, retaining q=q_* and original radii:

```text
beta=(2091/10000,10907/50000,23/100),
h=(451/100000,451/100000,367/50000),
B_n^(4)=min_sigma max_(0<=i<=3) R_chain(sigma_i),
sigma_0=sigma on T_q(n), sigma_i=sigma|T_beta_i(n),
D_i=integral_q^beta_i [1+q-x-2*sqrt(x*(1+q-x))] dx,
H=409/25000, Q_3=sum_i h_i^3=289457303/500000000000000,
L=16+432*H=72086/3125,
F=sum_i h_i*D_i-8*Q_3>0, eta_4=F/(pi*L),
A_4=1+[5+19*H/(2*L)]/pi<2.594.
```

The adjacent separation margins are exactly 1/50000 and 1/100000.
The proof discharges actual midpoint/floor separation, the nonempty deleted
sets, surviving cycle sizes and every existing stability gate for ALL
n>=100000. With J_n,D_(i,n) as in the source and
F_n=sum_i h_i*D_(i,n)-8*Q_3, the conclusions are

```text
R*(n)>=B_n^(4),
B_n^(4)/n^2 >= [J_n+(F_n)_+/L]/pi-1/n
             >= C_term+eta_4-A_4/n                    (n>=100000),
liminf B_n^(4)/n^2 >= C_term+eta_4,
liminf R*(n)/n^2 >= C_term+eta_4,
3.8785322987835e-7 < eta_4 < 3.8785322987838e-7,
1.2761769804449e-7 < eta_4-eta_3 < 1.2761769804452e-7,
0.14056946869848664490 < C_term+eta_4 < 0.14056946869848664493,
R*(n)>=B_n^(4)>(C_term+eta_3+1/10000000)*n^2          (n>=10^8).
```

The requested eta_4>eta_3+1e-7 is therefore proved with strict residual
greater than 2.761769804449e-8. The source encloses all three D_i by
80-term rational binomial integrals and explicit tails and moving-q
errors; Taylor bounds enclose tau, q and pi. The old eta_3 is recomputed
from its original definition, not from copied floating values. Analytic
shared-energy minimax and full-feasible deletion supply the universal
quantifiers, with common nested restrictions and both parities.

This entry alone owns this fixed four-level improvement; eta_3 and its
earlier theorem retain their meanings. The old 1/5 cutoff is absent here,
so no pointwise B_n^(4)>=B_n^(3) follows. The unaltered witness fails the
first floor separation at n=1000; it succeeds at the proved eventual
threshold. That fixed-witness theorem does not itself optimize widths.

At these SAME cutoffs the closed width-only problem is now resolved.
Let a=113/12500, b=593/50000 and retain the functional eta(h) from the
general corollary. On h_i>=0, h_1+h_2<=a and h_2+h_3<=b, its unique
global maximizer is

```text
h^opt=(a-x_*,x_*,b-x_*),
0.00451910758124826 < x_* < 0.00451910758124827,
eta_width=eta(h^opt),
0.00000038803240421408705 < eta_width < 0.00000038803240421408841,
0.00000000017917433572119 < eta_width-eta_4
                        < 0.00000000017917433572254,
0.14056946887766098063257 < C_term+eta_width
                        < 0.14056946887766098063392,
liminf B_n^(4)/n^2 >= C_term+eta_width,
liminf R*(n)/n^2 >= C_term+eta_width.
```

The proof characterizes x_* as the unique root of an explicit cubic
G=N'L+432N with G'<0 on [0,a]. Rational enclosures of the existing exact
D_i certify its endpoint signs and strictly positive constraint
multipliers. An exact cubic remainder identity proves global uniqueness
on the ENTIRE closed region, including zero widths and F<=0. This is
not a numerical parameter search. The maximum gain is about 0.0461964
percent of eta_4; it is an exact ceiling only on this fixed-cutoff
variational expression, not on the geometric or common-chain optimum.

The accepted rational widths are not even locally maximizing: their
first-coordinate derivative is positive with feasible slack. The concrete
rational w^+=(452/100000,451/100000,367/50000) has both strict margins
1/100000, improves eta by more than 4.864271653624e-11, and satisfies
the finite corollary for every n>=100000. It does not redefine eta_4.

Both constraints are active at h^opt. The same value is the unattained
supremum with strict separation, giving the displayed liminf bounds by
fixed scaling and continuity. Unchanged h^opt fails BOTH finite floor
separations at every n=50000k+1, k>=1. For 0<t<1, widths t*h^opt
have the sufficient all-n gate N(t)=ceil(1/((1-t)*a)) and
0<eta_width-eta(t*h^opt)<(1-t)/2000000. A weak-boundary optimum is
therefore not an eventual finite gate at the unchanged widths.

This entry alone owns the fixed four-level witness and its width-only
extension. No new cutoffs, geometrically sharp coefficient, normalized
global limit, tour recovery, expanded finite certification or arXiv-v1
change is asserted.

**Source:** `research/THREE_LEVEL_COMMON_CHAIN.md`, Sections 11-12, applying
Sections 7 and 9; standalone exact checker
`ops/TASK-20260911__four_level_rational_witness/check_four_level.py` and its
dossier, plus `ops/TASK-20260911__four_level_width_optimum/check_width_optimum.py`
and its dossier. No production, result, third-party or prior-checker imports.

### Increasing-order full asymptotic upper bound

**Status:** exact asymptotic theorem / explicit feasible construction /
proved global corollary, after arXiv v1.

For the increasing cyclic order `inc_n=(1,2,...,n)`, including the seam
`(n,1)`, let `A_n=R_chain(inc_n)` and `F_n=R_full(inc_n)`. A uniform angular
linearization over all `1<=a,b<=n` and the exact increasing edge-weight sum
give

```text
A_n = n^2/(2*pi)+O(n).
```

Closure at the chain root does not imply full feasibility: its forced tight
gaps violate the `(n,2)` constraint eventually, with scaled seam deficit

```text
n^(3/2)[theta(n,1)+theta(1,2)-theta(n,2)]
    -> 4*pi*(1-sqrt(2))<0.
```

At the explicit radius

```text
Rhat_n=n^2/(2*pi)+n^(3/2),
```

the unused closure angle `E_n` satisfies
`sqrt(n)E_n->4*pi^2`, while every pair angle is `O(1/n)` uniformly. Keep
every internal gap `(k,k+1)` tight and add all `E_n` to the seam gap.
Ordered-radius triangle inequalities make each non-seam path long enough;
every complementary path contains the enlarged seam and is guarded by
`E_n>max theta`. Hence all pairwise constraints hold for every sufficiently
large `n`, including pairs with a fixed or `o(n)` endpoint. Consequently

```text
F_n/n^2 -> 1/(2*pi),
limsup R*(n)/n^2 <= 1/(2*pi),
C_term <= liminf R*(n)/n^2 <= limsup R*(n)/n^2 <= 1/(2*pi),
R*(n)=Theta(n^2).
```

The theorem does not prove that the normalized global sequence converges,
that either endpoint is sharp, that the increasing order is asymptotically
optimal, or that the displayed `n^(3/2)` additive term is subleading-sharp.

**Source:** `research/INCREASING_ORDER_FULL_ASYMPTOTICS.md`; independent
high-precision all-pairs and Cartesian diagnostics in
`ops/TASK-20260904__increasing_order_full_asymptotics/`.

### Alternating-halves improved full asymptotic upper bound

**Status:** proved global limsup corollary of an exact fixed-order asymptotic
theorem, after arXiv v1.

For even `n=2m`, the fixed-order theorem owned by
`knowledge/FIXED_ORDER_THEORY.md` proves that

```text
sigma_{2m}=(1,m+1,2,m+2,...,m,2m),

R_full(sigma_{2m})/(2m)^2 -> C_alt,

C_alt=K/(2*pi),
K=3sqrt(2)/4-1/12
    +(log(3)-log(3+2sqrt(2)))/8
  =0.14233385361931275491....
```

The decimal is diagnostic only. Exact inequalities give `K<1`, hence
`C_alt<1/(2*pi)`. Minimization over orders gives the same upper coefficient
on even sizes. For odd `n=2m-1`, delete radius `2m` from the explicit even
configuration; the surviving radii are exactly `1,...,2m-1`, and the
normalization ratio `(2m/(2m-1))^2` tends to one. Therefore

```text
limsup R*(n)/n^2<=C_alt<1/(2*pi).
```

This strictly improves the increasing-order upper bound. It does not prove
that `C_alt` is globally sharp, give a matching global lower bound, establish
a normalized global limit, or optimize any broader order family.

**Source:** `research/ALTERNATING_HALVES_FULL_ASYMPTOTICS.md`; fixed-order
claim detail remains canonically owned by `knowledge/FIXED_ORDER_THEORY.md`.

### Optimized shifted alternating-halves global upper bound

**Status:** proved global limsup corollary, after arXiv v1.

Let alpha_* be the unique minimizer of the shifted-family full functional K,
as defined and proved in `knowledge/FIXED_ORDER_THEORY.md` and its source.
Choosing integer shifts floor(alpha_* m) gives an explicit even-size
construction. For odd n=2m-1, delete radius 2m from that same even
configuration; every retained central tangency and pairwise constraint
persists, and (2m/(2m-1))^2->1. Therefore

```text
limsup R*(n)/n^2 <= C_shift=K(alpha_*)/(2*pi)<C_alt,
C_shift=0.1419959781277142849792181240... .
```

The decimal is diagnostic. An explicit rational shift alpha=107/1000 and
directed rational sqrt/log/pi enclosures also give the weaker exact bound
limsup R*(n)/n^2<0.14199597951. This improves the unshifted construction;
it neither proves global sharpness nor a normalized global limit. The
existing lower coefficient C_term and finite certification scope are
unchanged. Optimization within the shift family remains canonically owned
by the fixed-order ledger.

**Source:** `research/SHIFTED_ALTERNATING_HALVES.md`, Sections 6-8;
arithmetic and diagnostic evidence in
`ops/TASK-20260905__shifted_alternating_halves/`.

### Reflected-coupling recovery: improved global upper bound

**Status:** proved global limsup corollary of an explicit feasible
construction, after arXiv v1.

Let C_ref be the exact full-radius coefficient of the deterministic
mu_ref recovery sequence defined in `knowledge/FIXED_ORDER_THEORY.md`.
At even size 2m, the exact full criterion supplies a feasible placement
at its full radius rho_m. Deleting radius 2m supplies an odd-size
placement at the same radius, and (2m/(2m-1))^2->1. Hence

```text
limsup R*(n)/n^2 <= C_ref < C_shift-1/(9984*pi) < C_shift.
```

Together with the existing terminal lower bound, this gives
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_ref. No equality,
normalized global limit, endpoint sharpness or finite global optimum
is asserted. The construction recovers only the prescribed coupling;
neither permutations nor the relaxation are optimized.

**Source:** `research/PERMUTED_HALVES_MU_REF_RECOVERY.md`, Section 6.
The recovery and fixed-order coefficient are owned by the fixed-order
ledger; the earlier shift upper bound remains valid but is weaker.

### Longer reflected prefix: improved global upper bound

**Status:** proved global limsup corollary of an explicit feasible
construction, after arXiv v1.

Use C_30=C_ref(3/10) from the fixed-order ledger's longer reflected prefix
theorem, with alpha=alpha_* unchanged. The exact full criterion supplies
feasible even configurations; deletion of radius 2m supplies odd ones.
Thus this construction supplies the valid upper bound

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_30<C_ref.
```

The strict comparison and the definition of C_30 have their sole owner in
`knowledge/FIXED_ORDER_THEORY.md`; C_ref keeps its original 1/4-prefix
meaning. The preceding bound remains valid but is weaker. No normalized
global limit, sharp endpoint, finite global optimum or stronger lower
bound is established.

**Source:** `research/PERMUTED_HALVES_REFLECTED_PREFIX.md`, Section 6;
task-local evidence in `ops/TASK-20260905__reflected_prefix/`.

### Optimized reflected prefix: improved global upper bound

**Status:** proved global limsup corollary of the explicit feasible
fixed-alpha construction, after arXiv v1.

Use C_rp and the exact lambda_* defined solely in the fixed-order
ledger's lambda-optimization entry. Its all-integer recovery and full
radius theorem supply feasible placements at even sizes 2m. Deleting
only radius 2m gives the required odd sizes; the normalization ratio
(2m/(2m-1))^2 tends to one. Hence this construction gives the upper bound

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_rp<C_30.
```

The coefficient comparison and rational enclosure belong to
`knowledge/FIXED_ORDER_THEORY.md`; they also give the explicit global
corollaries limsup R*(n)/n^2<C_30-1/100000 and
limsup R*(n)/n^2<14191369/100000000. Uniqueness of the family minimizer
does not imply geometric global optimality, endpoint sharpness, a
normalized global limit, a new lower bound or a finite certificate.

**Source:** `research/PERMUTED_HALVES_REFLECTED_PREFIX_LAMBDA.md`,
Section 8; task-local evidence in
`ops/TASK-20260905__reflected_prefix_lambda/`.

### Alpha-improved reflected prefix: improved global upper bound

**Status:** proved global limsup corollary of the explicit feasible
construction at alpha=107/1000 and fixed x_*, after arXiv v1.

Use C_107 as defined only in the fixed-order ledger's alpha-improvement
entry. Its recovery and full-root theorem give feasible placements for
every even size 2m. Deleting only radius 2m gives exactly {1,...,2m-1},
preserving all remaining central tangencies and pairwise non-overlaps.
The normalization ratio tends to one, giving the upper bound

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_107<C_rp.
```

The coefficient comparisons owned by `knowledge/FIXED_ORDER_THEORY.md`
also yield the separate global corollaries
limsup R*(n)/n^2<C_rp-1/60000000 and
limsup R*(n)/n^2<14191368/100000000. The lower bound and finite certified
scope are unchanged. No joint parameter optimum, general permutation
optimum, global sharpness or normalized global limit is established.

**Source:** `research/PERMUTED_HALVES_REFLECTED_PREFIX_ALPHA.md`,
Section 6; task-local evidence in `ops/TASK-20260905__reflected_prefix_alpha/`.

### Fixed-x_* alpha minimum: improved global upper bound

**Status:** proved global limsup corollary of the explicit feasible
construction at the exact family minimizer, after arXiv v1.

Use alpha_hat and C_hat as defined only in the fixed-order ledger's exact
alpha-minimum entry. Its full-root theorem provides actual feasible
placements for every even size. Deleting just radius 2m preserves all
central tangencies and non-overlaps for {1,...,2m-1}; the normalization
ratio tends to one. That construction gives the valid upper bound

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_hat<C_107.
```

The coefficient comparisons owned by `knowledge/FIXED_ORDER_THEORY.md`
also imply limsup R*(n)/n^2<C_107-1/22000000 and
limsup R*(n)/n^2<14191364/100000000. The lower theorem and finite certified
scope are unchanged. The later joint-family result is owned separately by
`knowledge/FIXED_ORDER_THEORY.md`, under the exact joint reflected-prefix
minimum. It leaves this upper coefficient unchanged and supplies no
general permutation/coupling optimality, global sharpness or normalized
global limit.

**Source:** `research/PERMUTED_HALVES_REFLECTED_PREFIX_ALPHA_MINIMUM.md`,
Section 7; task-local evidence in
`ops/TASK-20260905__reflected_prefix_alpha_minimum/`.
For the separate family result and its feasibility/deletion relationship,
see `research/PERMUTED_HALVES_REFLECTED_PREFIX_JOINT_MINIMUM.md`, Sections 6-8.

### Fixed second-block transfer: improved global upper bound

**Status:** proved global limsup corollary of the fixed recovered
construction and separate all-pairs/deletion proof, after arXiv v1.

Use C_2 as defined only in the fixed-order ledger's fixed second-block
entry. Its even orders are fully feasible at their exact roots; deleting
only radius 2m gives feasible placements on {1,...,2m-1}. Their normalized
root limits, proved separately from feasibility, yield the global upper bound

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_2<C_hat.
```

The exact coefficient comparisons owned by `knowledge/FIXED_ORDER_THEORY.md`
also imply limsup R*(n)/n^2<C_hat-1/(144000000*pi) and
limsup R*(n)/n^2<141913638/10^9. This transfers the earlier strict
continuum saving only after the empirical/full-root hypotheses have been
verified. Neither feasibility nor balanced marginals substitute for weak
recovery. No parameter or further block is optimized. The lower theorem,
finite certified scope and public arXiv-v1 assets are unchanged; global
sharpness, equality of liminf/limsup and finite global optimality remain
unresolved. Independent external review remains separate.

**Source:** `research/PERMUTED_HALVES_SECOND_BLOCK_FULL_ROOT.md`, Section 9;
fixed-order dependencies in Sections 1-8; local exact evidence in
`ops/TASK-20260906__second_block_full_root/`.

### Boundary full-root transfer: improved global upper bound

**Status:** proved global limsup corollary of the exact recovered
construction and all-pairs/deletion theorem, after arXiv v1.

Use C_b, its exact definition and strict comparison with C_2 solely
from the fixed-order ledger's boundary full-root entry. Even orders
are fully feasible at their exact roots for every m>=2; deleting only
2m supplies odd feasible placements, with normalization ratio tending
to one. These give the following upper bound, improved by the three-block
corollary below:

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_b<C_2.
```

The separate odd fixed-order lower squeeze is stronger than what this
global upper corollary needs. The recovered second block retains its
mixed full cost; the older chord-only hypothesis is not imported.
No global optimality, sharp endpoint, global normalized limit or new
finite certificate is established. Lower bounds, published assets and
production code retain their scope; external review is separate.

**Source:** `research/PERMUTED_HALVES_BOUNDARY_FULL_ROOT.md`, Section 9;
fixed-order dependencies in Sections 1-8 and local exact/numerical
evidence in `ops/TASK-20260907__boundary_full_root/`.

### Three-block full-root transfer: improved global upper bound

**Status:** proved global limsup corollary of the exact three-block
recovery, all-pairs transfer and separate odd lower squeeze, after arXiv v1.

Use the definition of C_3 and strict comparison C_3<C_b solely from
the fixed-order ledger's third-block entries. The exact recovered even
orders and the odd orders deleting only 2m are fully feasible; their
normalized fixed-order radii both tend to C_3. In particular

```text
C_term<=liminf R*(n)/n^2<=limsup R*(n)/n^2<=C_3<C_b.
```

This bound retains C_3=C_3(1/1000); the next entry improves it. Every finite cell
retains the full maximum, including all actual seams. The odd order's
lower squeeze is proved from retained disjoint cells, with no use of the
alternating criterion after deletion. Parameters are unchanged and no
third width/start is optimized. No global normalized limit, sharp endpoint,
finite-n global optimum or expanded certificate is established. The lower
bound and public arXiv-v1 assets retain their scope; external review is separate.

**Source:** `research/PERMUTED_HALVES_THIRD_BLOCK_FULL_ROOT.md`, Section 7;
fixed-order hypotheses and quantitative even/odd limits in Sections 1-6,
local exact/numerical evidence in `ops/TASK-20260908__third_block_full_root/`.

### Fixed third width 1/250: improved global upper bound

**Status:** proved global limsup corollary of the exact recovered even
orders and odd deletion, after arXiv v1; external acceptance is separate.

Use C_3(1/250) and the fixed-order limits solely from the fixed-order
ledger's [fixed 1/250 transfer entry](FIXED_ORDER_THEORY.md#fixed-third-width-1250-integer-recovery-and-full-root-transfer).
The recovered full-feasible orders in both parities imply

```text
limsup R*(n)/n^2 <= C_3(1/250) < C_3(1/1000).
```

This bound remains valid. The strict comparison
is the existing continuous-width theorem, now connected to actual
geometric constructions. The lower endpoint is unchanged and retains its
own entry. No finite-n comparison between the two families, sharpness,
global normalized limit, global optimum, expanded certificate or optimized
third width is asserted. The continuous mixed-width minimum has no transfer
from this fixed-width result.

**Source:** `research/PERMUTED_HALVES_THIRD_BLOCK_250_TRANSFER.md`, Section 7;
fixed-order recovery, all-pairs proof and odd squeeze in Sections 1-6;
local exact finite evidence in `ops/TASK-20260911__third_block_250_transfer/`.

### Uniform third-width transfer: mixed-minimum global upper bound

**Status:** proved global limsup corollary, after arXiv v1; independent
mathematical acceptance remains separate.

The fixed-order ledger's [uniform transfer theorem](FIXED_ORDER_THEORY.md#uniform-third-width-recovery-and-full-feasibility-transfer)
supplies full-feasible even orders and odd deletion throughout [0,h],
including the already defined mixed minimum Delta_*. Therefore

```text
limsup_(n->infinity) R*(n)/n^2 <= C_3(Delta_*) < C_3(1/250).
```

This was the strongest proved upper bound at its checkpoint; the general
block transfer below now improves it. The exact continuous
minimum and quantitative strict saving retain their sole owner in the
[mixed-width entry](FIXED_ORDER_THEORY.md#unique-continuous-mixed-width-minimum-of-the-third-reflection).
The new result transfers that existing improvement to actual geometry;
it does not optimize a new parameter. The lower endpoint is unchanged.
No global optimality, sharpness, normalized global limit, finite-n comparison
cutoff, wider-slab theorem or expanded finite certification follows.
Unqualified C_3 retains its historical meaning C_3(1/1000).

**Source:** `research/PERMUTED_HALVES_THIRD_BLOCK_UNIFORM_TRANSFER.md`,
Section 6; uniform fixed-order recovery and full-root limits in Sections 1-5;
local evidence in `ops/TASK-20260911__third_block_uniform_transfer/EVIDENCE.md`.

### General reflected-block transfer and the fourth-block global upper bound

**Status:** proved global upper constructions, after arXiv v1; internally
adversarially validated, external acceptance pending.

The [general recovery theorem](FIXED_ORDER_THEORY.md#general-finite-and-countable-reflected-block-recovery)
transfers every fixed finite or countably infinite adjacent reflected partition
of total length T<1-alpha, retaining the full max. In particular the exact
fourth-block witness gives

```text
U_4=C_4(1/20000),
C_* <= U_4 < C_3(Delta_*)-1/4608000000000000.
```

This is the strongest explicit construction coefficient currently established.
Its exact implicit baseline parameters retain their original definitions.
The lower endpoint remains C_term+eta_width. Combined with the global-limit
entry, the explicit enclosure is C_term+eta_width <= C_* <= U_4. Neither
explicit endpoint is proved sharp; the finite-word variational scheme gives
a separate arbitrarily refinable characterization of their common target.
No finite optimum beyond n=14 or optimal reflected partition is asserted.

As of 2026-12-20 the statements of this entry on the strongest
coefficient and on the lower endpoint hold among the explicit endpoints
only: a larger lower endpoint and a smaller upper endpoint for C_*,
decimal and resting on computer-certified checks, are owned and
classified by the
[December 2026 entry](#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes).

**Source:** `research/PERMUTED_HALVES_GENERAL_BLOCK_TRANSFER.md`, Section 5;
continuous strict saving in `research/PERMUTED_HALVES_FOURTH_ADJACENT_BLOCK.md`.

### First-order one-gap local optimality of the optimized terminal interval

**Status:** exact continuum theorem / proved first-order corollary, after
arXiv v1.

Let `alpha=1/lambda_*`, `s=1+alpha`, and delete a normalized band of total
width `epsilon` centered at a fixed `x in (alpha,1)` from `[alpha,1]`. For a
finite union `A` of normalized intervals, with increasing quantile `Q_A` and
length `L`, the arbitrary-radii Supnick edge formulas and the uniform angular
root bracket give the single-subset coefficient

```text
C(A)=(2/pi) integral_0^(L/2) sqrt(Q_A(t)Q_A(L-t)) dt.
```

Both exact Supnick parities, the seam, the even central edge, and the two
directions of rank reindexing are retained before the limit. For the one-gap
set, if `theta=asin sqrt(x/s)`, the iterated limit `n->infinity` first and
then `epsilon->0+` has first variation

```text
V(x)=(s/pi)[pi/4-theta-sin(theta)cos(theta)].
```

Writing `tau=cos(tau)` and using
`theta_alpha=pi/4-tau/2`, the bracket is zero at the non-interior endpoint
`alpha` and has derivative `-2cos(theta)^2<0`. Hence

```text
V(x)<0 for every fixed x in (alpha,1).
```

No fixed interior one-gap deletion therefore improves `C_term` to first
order; each gives a strictly smaller coefficient for all sufficiently small
positive fixed widths. The stronger terminal-dominance theorem above shows
strict loss for every admissible positive fixed width and covers every one
fixed finite-union multi-gap set. The variation itself remains pointwise in
`x`, not uniform for a center approaching `alpha`; the finite theorem above
separately closes moving and `n`-dependent single subsets. No result here
covers coupled-subset arguments, upper bounds, true asymptotics, floating
circles, or finite certification.

**Source:** `research/ONE_GAP_TERMINAL_SUBSET_VARIATION.md`; independent
symbolic rank/identity checks and finite diagnostics are recorded in
`ops/TASK-20260904__one_gap_terminal_subset_variation/`.

### Radius-profile limit, certified endpoints and explicit rate (Paper II journal draft)

**Recorded:** 2026-12-01. **Source of every statement below:**
`paper_assets/journal_p2_sidma/` (`main.tex`, `sections/`, `supplement.tex`)
at tag `paper-ii-sidma-r2`; Remark 5.5 and the proofs of Section 5 as
reworded at `paper-ii-sidma-r4`, with the same statements. Statement
numbers are those of that PDF. This entry indexes the results; the
manuscript holds the proofs.

| Claim | Class | Evidence |
|---|---|---|
| Theorem 3.2: for bounded marks whose empirical laws converge weakly to `mu`, `b(a_n)/n -> E(mu)` and `R_n/(N_n n) -> E(mu)/pi` | exact theorem | written proof, Sections 2–3 |
| Theorem 4.1: with `k` quantile types and words of length `r`, a finite LP encloses `E(mu)/pi` within `M(1/k+1/r)/pi` | exact theorem | written proof, Section 4; worked LP example replayed by `independent_check/p2_lp_example` |
| Theorem 5.1: for nondecreasing `Q:(0,1]->[0,M]` and `n>=2`, `-M <= b_n^Q - nE <= (5/2) M sqrt(n log2 n)` | exact theorem for `n>=2^11` and `n<=33`; computer-certified finite result for `34<=n<2^11` | written proof, Section 5; `independent_check/p2_rate/check.py`; independent review accepted on 2026-12-01 (`ops/TASK-20261201__final_delivery/reviews/REVIEW_RATE.md`) |
| Corollary 5.2: `R_p^*(n) = C_p n^(p+1) + O(n^(p+1/2) sqrt(log n))` for fixed `p>0`, with `-(1+1/pi) n^p <= R_p^*(n) - C_p n^(p+1) <= ((5/2) sqrt(n log2 n)+1) n^p/pi`, `n>=3` | proved corollary; inherits the computer-checked range | same |
| Remark 5.5: the lower bound `-M` is attained for `Q = M` (the law `delta_M`); for `mu = (49/100) delta_0 + (1/2) delta_{M/4} + (1/100) delta_M`, `E(mu) = 53M/400` and `b_10^{Q_mu} - 10 E(mu) = 7M/40 > 0`, so the difference can be positive for a law | exact (worked example) | written argument, Remark 5.5; least span of lists in `{0, M/4, M}` proved by hand and checked exhaustively on small lists, `independent_check/p2_rate/check.py` R5 (`ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md`) |
| Proposition 6.1: `C_* < 0.140958576058` and `C_2 < 0.088581212993` | computer-certified finite results turned into bounds on the limits by the infimum formula of Lemma 3.1 | `paper_assets/line_upper/` (all 5,118,400 pairs of each certificate in integers); re-verified from scratch on 2026-12-01 (`reviews/RECHECK_P2.md`) |
| Proposition 7.1: `C_* >= C_term + eta_width`, enclosed in `(0.14056946887766098063257, 0.14056946887766098063392)` | exact theorem with exact directed arithmetic | supplement, Theorem SM1.1; independent proof check of November 2026 (`docs/referee/proofcheck-2026-11.md`) |
| Supplement, Theorem SM13.1: `C_2 >= (434+4 sqrt 2)/(1587 pi)` | exact theorem | written proof; re-derived on 2026-12-01 (`reviews/RECHECK_P2.md`) |

Consequences: `0.1405694688 < C_* < 0.140958576058` and
`(434+4 sqrt 2)/(1587 pi) <= C_2 < 0.088581212993`. The upper endpoint for
`C_*` supersedes `U_4` of the reflected-block entries above as the best
proved upper bound; those entries stay true. As of 2026-12-20 narrower
endpoints for both constants, outside the manuscript, are owned and
classified by the
[next entry](#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes).

Not implied: sharpness of either endpoint; sharpness of the exponent or of
the logarithm in Theorem 5.1; boundedness of `b_n^Q - nE` from above, which
is open; any rate for arbitrary arrays, which is impossible in general; any
statement about optimizing orders or contact structure at finite `n`.

The proof of Theorem 5.1 has been checked by one independent agent review
and by exact finite tests of each step. It has not been read by a human
referee.

### Second-neighbour and cyclic-word certificates: narrower endpoints (December 2026 notes)

**Recorded:** 2026-12-20; the lower endpoint of `C_*` was replaced on
2026-12-22. **Sources:**
`research/fable_cstar_2026-12/NOTE.md` (below: note A) and
`research/cstar_bracket_2026-12/NOTE.md` (note B), on `main` since
`190436f`, and `research/cstar_gap_certificate_2026-12/NOTE.md` (note C),
on `main` since `55a60a7`. This entry indexes the results; the notes hold
the proofs, and their folders hold the certificates and the verifiers.
Nothing here is part of either submitted manuscript. The heading is the
one of 2026-12-20, kept because other documents link to it; since
2026-12-22 the entry also holds the gap-duality certificate of note C.

`C_2` in this entry is `C_p` of Corollary 5.2 of the entry above at
`p = 2`, the constant of the radii `i^2`. It is not the second-block
coefficient `C_2` of the reflected-block entries. `b_n^(2)` is the least
line span of the marks `(i/n)^2`, as in note B.

| Claim | Class | Evidence |
|---|---|---|
| Note A: Lemma 4, Theorem 5, Lemma 6. Note B: Theorem U, Lemma W, Theorem Q | exact theorems, author-internal | written proofs; adversarial review of 2026-12-20 (below) |
| Note C: Lemma S, its corollary on gaps, the gap spans and Proposition G (Section 2; first stated in `research/cstar_structure_2026-12/NOTE.md`, Sections 2 and 6.1); Lemmas D, M, V, K and Theorem C (Section 3) | exact theorems, author-internal | written proofs; independent review of 2026-12-22 (below) |
| Inequality (D) of Theorem 5 for three stored pairs `(phi, h)`: on all `128^3` cells for the cutoff `2/5`, on all `192^3` cells for each of the cutoffs `19/50` and `71/200` | computer-certified finite results (exact integers) | `research/fable_cstar_2026-12/cert/verify_m2_certificate.py`, and for the third pair `research/cstar_bracket_2026-12/lower/verify_quadratic_claim.py`, which calls it; by the author's report, (D) re-proved with independent code in the review of 2026-12-20 (see “Review status”) |
| Premise (C) of Theorem U for the placements built from six stored cyclic words: four for the marks `i/n`, two for the marks `(i/n)^2`, of up to `204800` labels | computer-certified finite results (exact integers) | `research/cstar_bracket_2026-12/upper/verify_cyclic_certificate.py`, on the arcs shorter than 1 for the two words of `204800` labels; by the author's report, (C) re-proved with independent code in the same review, on the same arcs for those two words |
| The hypotheses of Theorem C for the pair of potentials `(a, R)` stored in `cert/gap_n1600.json` of note C (checks V2 to V5: the conditions on the nodes and that `R` is nondecreasing from `0`, (K) on every pair of cells, (N) at every admissible triple of nodes, `S_int >= max(0, 2 D_end)`); and `D(a, R)/pi_upper >= 0.140861865114` for a rational upper bound `pi_upper` of `pi` (check V6) | computer-certified finite results (exact integers and rationals) | `research/cstar_gap_certificate_2026-12/cert/verify_gap_certificate.py`; by the report of the review of 2026-12-22, reproduced there with independent code, (K) also by a second method (see “Review status”) |
| `0.140861865114 <= C_* <= 0.140862974434` | proved corollary of Proposition G and Theorem C of note C (lower endpoint) and of Theorem U (upper endpoint), of the certified checks and of the [global-limit theorem](#global-normalized-limit-and-effective-variational-characterization); it depends on that theorem | note C, Corollary C (Section 4.3); note B, Section 2.3 |
| `C_* >= 0.140859570128`, the lower endpoint of this entry from 2026-12-20 to 2026-12-22 | proved corollary of Theorem 5, of its certified check and of the same theorem, on which it depends; still true, by a different method (second neighbours); weaker than the row above by `2.295e-6` | note B, Corollary L |
| `0.088410198598 <= C_2 <= 0.088425558243` | conditional claim. Theorems Q and U and the certified checks give the two inequalities for `(1/pi) liminf b_n^(2)/n`; reading them as bounds on `C_2` needs the radius-profile limit of the entry above (Theorem 3.2 and Corollary 5.2 of the Paper II journal draft) | note B, Section 5 |
| Finite-size law `B_n ~ nE + phi(1)/2`, the point estimates of `C_*` and `C_2`, the float LP tables and the search scores; in note C, the float linear program, its value and the margin of the stored potentials | numerical observations; the estimates are heuristic | note A, Section 6; note B, Sections 2.4, 3, 4 and 5; note C, Section 5 |

Consequences. The enclosure of `C_*` is `1.109e-6` wide and the
conditional one of `C_2` is `1.536e-5` wide. They are the narrowest
recorded enclosures: the entry above has
`0.1405694688 < C_* < 0.140958576058` and
`(434+4 sqrt 2)/(1587 pi) <= C_2 < 0.088581212993`. Those endpoints, the
endpoint `C_term+eta_width` and the constructions up to `U_4` stay true;
this entry changes none of them. From 2026-12-20 to 2026-12-22 the lower
endpoint of `C_*` in this entry was `0.140859570128` and the enclosure
was `3.40e-6` wide. That bound stays true: it comes from Theorem 5, a
different method, and the proof of the present lower endpoint does not
use it. Corollary 8 of note A, `C_* >= 0.140839831359`, is the same
statement as that bound for the first stored pair. Notes A and B also
state the bound `0.140859570128` and the upper endpoint for
`liminf R*(n)/n^2`; that form uses the two-sided finite inequality of the
global-limit entry and not the existence of the limit. Note C states its
bound for `C_*` only, through the existence of the limit.

Not implied: sharpness of either endpoint; an elementary expression for
`C_*` or `C_2`; any optimizing order or contact structure at finite `n`;
a bound from any float value or from the finite-size law. The verifiers
print the two endpoints of the quadratic profile as bounds on `C_2`; the
condition is stated in note B and here, not in their output. The
verifier of note C requires its claim to exceed `0.140859570128`, which
its text calls the certified lower endpoint of the ledger (check V7),
and prints the difference; that is the endpoint of this entry until
2026-12-22, and the verifier is not edited. Of
`research/cstar_structure_2026-12/NOTE.md` this entry records only
Lemma S, its corollary, the gap spans and Proposition G, as note C proves
them again. Its Proposition S, its closed-form value and its model are
not recorded in this ledger: they are author-internal, outside the review
of 2026-12-22, and the lower endpoint does not use them.

Review status of notes A and B (the upper endpoint of `C_*`, the bound
`0.140859570128`, both endpoints of `C_2`). By the author's report, an
adversarial review of 2026-12-20, made in a separate read-only session on
commit `190436f`, covered Lemma 4, Theorem 5, Lemma 6, Theorem U, Lemma W
and Theorem Q. It
found no gap and no counterexample, and it re-proved (D) for the three
pairs and (C) for the six placements with code of its own. Its report and
its code are not tracked in this repository. It does not cover:

- the global-limit theorem, on which both endpoints of `C_*` depend;
- the radius-profile limit of Paper II, on which the reading of both
  endpoints of `C_2` depends;
- the generators and the word search, which the notes treat as untrusted;
- the negative (tamper) controls of the verifiers.

The report names no independent check of the step from (D) and (C) to the
decimal endpoints (the exact integral, the circumference and the bounds
on `pi`); that step rests on the verifiers.

It is not the review of `RINGMIN_REVIEW_PROTOCOL.md`, and no review under
that protocol is recorded for these results in this repository; its
registry was not read. `--all-pairs` was not run on the
two certificates with `204800` labels: the verifier, and by the same
report the review, examined their arcs shorter than 1, which suffices by
Lemma W. The three verifiers were run again on the nine certificates on
2026-12-20, with the verdicts and the numbers of the notes
(`ops/TASK-20261220__cstar_bracket_integration/EVIDENCE.md`).

Review status of note C (the lower endpoint of `C_*`). An independent
read-only session reviewed note C on 2026-12-22, on commit `55a60a7`.
This record is taken from its report, which was read in the task that
wrote the record. The report and the code of the review are not tracked
in this repository, and that task ran none of that code again. By the
report, the review:

- wrote again, from the statements, the proofs of Lemma S, of its
  corollary, of the gap spans, of Proposition G, of Lemmas D, M, V, K and
  of Theorem C, and found no error and no counterexample;
- read the verifier line by line against the hypotheses of Theorem C,
  and derived by hand the integer formula of its check V3;
- reproduced on `cert/gap_n1600.json`, with an implementation of its own
  that shares no code with the verifier, the counts and the outcome of
  the checks V3, V4 and V5, and the values of `D(a, R)` and of
  `D(a, R)/pi`: (K) in exact rationals from the definitions, and again by
  a second method that does not use the tangent plane of Lemma K; (N) on
  all `3354059673` triples of nodes;
- found no negative slack of (G) in `244161` exact evaluations, and no
  accepted file that violates (G) among `700` small certificates at the
  edge of acceptance; the verifier rejected seven altered files of the
  review, each with an exact witness;
- ran again the verifier, the controls, the checks and the tests of the
  folder of note C, with the lines of the recorded logs, and found the
  sixteen hashes listed in note C equal to the files of the commit.

It does not cover:

- the global-limit theorem (the existence of the limit and
  `C_* = (1/pi) lim b_n/n`), on which both endpoints of `C_*` depend; of
  it the review checked again only the left inequality
  `b_n/(pi*n)-1/n <= R*(n)/n^2`;
- the upper endpoint `0.140862974434`, whose review record is the one of
  2026-12-20 above;
- the generator and the float linear program of note C, which were not
  run again, the search of the margin and the numbers of its Section 5;
  note C keeps them outside the proof;
- Proposition S, its closed-form value and the model of
  `research/cstar_structure_2026-12/NOTE.md`, and whether the stored
  potentials are optimal;
- the correctness of the Python interpreter (large integers, `json`,
  `fractions`).

The session that reviewed and the session that wrote note C are sessions
of the same AI model. Proofs written again, separate code and a second
method for (K) lower the risk of a common error and do not remove it. No
human or external referee has read the chain. It is not the review of
`RINGMIN_REVIEW_PROTOCOL.md`: the registry of that protocol was not read
or updated, and no review under it is recorded for this result in this
repository. The verifier of note C was run again on
`cert/gap_n1600.json` on 2026-12-22, with the verdict and the numbers of
the note (`ops/TASK-20261222__cstar_gap_lower_endpoint/EVIDENCE.md`).

## Heuristic, conjectural, and disproved global claims

### Larger-`n` arrangements

**Status:** heuristic upper bounds and empirical structure.

The paper reports non-exhaustive local-search candidates for `15 <= n <= 18`. Their feasibility makes each radius an upper bound on `R*(n)` if independently checked, but no global optimality follows.

Reported patterns include:

- circles `{1,2}` floating in best-known candidates for `n=15,16,17`;
- circles `{1,2,3}` floating in the best-known candidate for `n=18`;
- repeated paid/free and seam-failure behavior resembling the finite regimes.

### Asymptotics

**Status:** exact two-sided coefficient bounds and disproved older claims,
after arXiv v1.

The unchanged public arXiv-v1 paper conjectures

```text
R*(n) = n^2/8 * (1 + o(1))
```

and tentatively the stronger deficit bound

```text
n^2/8 - R*(n) = O(sqrt(n)).
```

Both statements are now disproved by the exact optimized terminal-subset
theorem: `liminf R*(n)/n^2>=C_term>rho/16>3/22>1/8`. In particular,
eventually `n^2/8-R*(n)<-n^2/88`. This is a post-v1 correction to active
knowledge, not a revision of the historical paper.

The general reflected-block transfer above gives the strongest explicit
construction upper bound

```text
C_*<=U_4<C_3(Delta_*)<C_3(1/250)<C_3<C_b<C_2<C_hat<C_107<C_rp<C_30<C_ref<C_shift<C_alt<1/(2*pi),
```

where unqualified C_3=C_3(1/1000), and hence `R*(n)=Theta(n^2)`.
The global-limit theorem above proves equality of the normalized liminf and
limsup and characterizes their value by a finite-word variational limit with
explicit error. Neither displayed construction/lower endpoint is proved sharp.
The strongest current lower endpoint is supplied by the
[four-level common-chain entry](#four-level-improvement-at-a-fixed-rational-witness)
above, which solely owns that improvement. As of 2026-12-20 this holds
among the explicit endpoints only: a larger lower endpoint and a smaller
upper endpoint for C_*, decimal and resting on computer-certified checks,
are owned and classified by the
[December 2026 entry](#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes).

**Sources:** `research/INDUCED_SUBSET_ASYMPTOTIC_LOWER_BOUND.md`,
`research/ONE_GAP_TERMINAL_SUBSET_VARIATION.md`, and
`research/FINITE_INDUCED_SUBSET_DOMINANCE.md` for the lower side, and
`research/PERMUTED_HALVES_GENERAL_BLOCK_TRANSFER.md` for the strongest explicit
upper side, and `research/GLOBAL_ASYMPTOTIC_VARIATIONAL_LIMIT.md` for the exact
effective limiting characterization. The earlier boundary, fixed second-block, one-prefix, reflected, shifted,
unshifted and increasing-order theorems remain valid but are weaker.
The single-subset envelope does not
settle the remaining coefficient gap.

## Primary open problems

1. Prove or refute the parts of the floating-cascade conjecture that concern global optima rather than formal Supnick seams.
2. Characterize the floating set `F(n)` asymptotically.
3. Evaluate the now-proved variational constant C_* efficiently, identify
   an elementary expression if one exists, and characterize optimal microscopic
   structure. Improve the explicit interval `[C_term+eta_width,U_4]` using
   tractable primal/dual certificates or better constructions. Existence and
   arbitrary-precision computability in principle are resolved; `1/8` is disproved.
   The narrowest recorded enclosure of C_*, decimal and not in closed
   form, is owned and classified by the
   [December 2026 entry](#second-neighbour-and-cyclic-word-certificates-narrower-endpoints-december-2026-notes).
4. Extend the structural analysis from radii `k` to `k^alpha` or general sequences without silently importing conclusions.

The sole ranked priority is maintained in `research/NEXT_RESEARCH_STEPS.md`.

## Non-implications owned by this module

- Finite induced-subset dominance optimizes the leading coefficient of every
  arbitrary one-subset chain-bound sequence; it does not cover genuinely
  coupled multiple-subset methods, `R_full`, or geometric upper bounds.
- The increasing-order theorem proves a feasible upper coefficient and the
  full asymptotic for that fixed order; it does not prove a global normalized
  limit, sharpness of `1/(2*pi)`, global optimality of that order, or a sharp
  subleading scale. Its chain root is eventually not fully feasible.
- The alternating-halves theorem improves the global limsup upper bound to
  `C_alt`; it does not prove equality, a normalized global limit, global
  optimality of that order, or a matching global lower bound.
- The shifted-family theorem improves that upper bound to `C_shift`; its
  unique family minimizer does not establish global optimality, global
  sharpness, a matching lower bound or a normalized global limit.
- Recovery of mu_ref and its longer prefix improve the upper bound to
  C_ref and C_30 respectively; neither result identifies
  the best high-permutation coefficient, a relaxation minimum,
  a global optimum or a normalized global limit.
- Optimizing lambda in the reflected-prefix family improves the upper
  bound to C_rp; its unique family minimum does not settle any of those
  broader optimization problems or optimize alpha.
- The rational alpha increase improves the upper bound to C_107; its
  strict directional improvement does not identify a joint parameter
  minimum or resolve those broader optimization problems.
- The exact fixed-x_* alpha minimum improves the upper bound to C_hat;
  its family uniqueness does not establish a general permutation/coupling
  optimum, global sharpness or a normalized global limit.
