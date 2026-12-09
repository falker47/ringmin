"""Compare the JOGO typesetting with the reviewed integrated Paper I."""

import hashlib
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

ASSETS = Path(__file__).resolve().parents[1] / "paper_assets"
REVIEWED = ASSETS / "journal_p1_v5"
JOGO = ASSETS / "journal_p1_jogo"
FIGURES = ("01_kernel", "02_necklace", "03_seam", "04_witness", "05_ratios", "06_deficits")
BUILD = runpy.run_path(str(JOGO / "build.py"))
RELEASE_TAG = "paper-i-jogo-r3"


def tex(folder, name="main.tex"):
    return (folder / name).read_text(encoding="utf-8")


def normalize_figure(match):
    # Keep every caption, label and graphic in order. Discard only the float
    # placement, two-column panel layout and image sizing from these six figures.
    block = re.sub(r"\\begin\{figure\}\[[!htbp]+\]|\\end\{figure\}", " ", match[0])
    block = block.replace(r"\begin{minipage}[t]{.48\linewidth}", " ")
    block = block.replace(r"\end{minipage}", " ").replace(r"\hfill", " ")
    block = block.replace(r"\centering", " ")
    for index, name in enumerate(FIGURES, 1):
        block = block.replace(f"figures/{name}.pdf", f"Fig{index}.pdf")
    return re.sub(r"\\includegraphics\[width=(?:\.80)?\\linewidth\]", r"\\includegraphics", block)


def scientific_text(folder):
    source = tex(folder)
    start = source.index(r"\section{The packing problem")
    end = source.index(r"\section{Data and code availability}")
    appendices = source.split("\\appendix\n", 1)[1].split(r"\end{document}", 1)[0]
    body = source[start:end] + "\n" + appendices
    body = re.sub(r"\\input\{([\w.-]+\.tex)\}", lambda m: tex(folder, m[1]).rstrip(), body)
    body = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", normalize_figure, body, flags=re.S)
    body = re.sub(r"^\\clearpage\s*$", "", body, flags=re.M)
    return " ".join(body.split())


# Editorial changes to the reviewed scientific text, in whitespace-collapsed
# form. Each reviewed phrase must occur exactly once. The radii 1^2,...,n^2
# are called square radii, as in the revised Paper II.
EDITORIAL = (
    ("For the quadratic family it gives", "For square radii it gives"),
    ("For quadratic radii it proves", "For square radii it proves"),
    (r"\section{Quadratic radii}", r"\section{Square radii}"),
    ("At quadratic $n=14$", "For square radii and $n=14$"),
    ("Certified global brackets for quadratic radii.", "Certified global brackets for square radii."),
    ("Normalized linear and quadratic brackets.", "Normalized brackets for linear and square radii."),
    # Cite the lower bound on C_2 from revised Paper II. Figure 5 still draws
    # only the upper bound, so the sentence about the figure names both.
    (
        r"constant $C_2<\CtwoUpper$. Figure~\ref{fig:ratios} places these bounds on the "
        r"limiting constants alongside the finite brackets.",
        r"constant $C_2$ with $\CtwoLower\le C_2<\CtwoUpper$. Figure~\ref{fig:ratios} places "
        r"the bounds on $C_*$ and the upper bound on $C_2$ alongside the finite brackets.",
    ),
    # Wording changes after the November 2026 proof check
    # (docs/referee/proofcheck-2026-11.md). Lemma A.2 bounds the triangle
    # defects; the fan identity (A.10) then sums them along a path.
    (
        r"A fan decomposition bounds every triangle defect below by "
        r"$\delta_R=\theta_R(n,k)+\theta_R(k,n-1)-\theta_R(n,n-1)$.",
        r"Every triangle defect is bounded below by "
        r"$\delta_R=\theta_R(n,k)+\theta_R(k,n-1)-\theta_R(n,n-1)$, and a fan "
        r"decomposition writes each path slack as a sum of such defects.",
    ),
    # Theorem 3.2 covers arbitrary radii: state N >= 3, and derive its lower
    # bound from the general remark instead of the linear-family display (4).
    (
        r"$0<r_1<\cdots<r_N$, the order obtained by",
        r"$0<r_1<\cdots<r_N$ with $N\ge3$, the order obtained by",
    ),
    (
        r"Now use \eqref{eq:hierarchy}.",
        r"For any prescribed radii, a feasible placement in order $\sigma$ has central "
        r"radius at least $\Rfull(\sigma)\ge\Rchain(\sigma)$, by the remark before "
        r"\eqref{eq:hierarchy}. This gives the lower bound.",
    ),
    # Supnick's hypothesis includes Monge inequalities on the diagonal; say
    # which matrix is meant and why it satisfies them.
    (
        r"Apply it to the Monge matrix $-\theta_R$.",
        r"Apply it to the matrix $-\theta_R$ on the ranked radii, with diagonal entries "
        r"given by the same formula~\eqref{eq:kernel}. By~\eqref{eq:antimonge}, which holds "
        r"for all positive arguments, this matrix is Monge, including the inequalities that "
        r"involve its diagonal.",
    ),
)


# Changes of the final delivery (ops/TASK-20261201__final_delivery). They are
# applied after EDITORIAL, in whitespace-collapsed form. None changes a
# theorem, a proof step, a table body or a number.
SEAM_REMARK = (
    r"\begin{remark}[Onsets for every $k$]\label{rem:allk} The following law is not used "
    r"in this paper and is not proved here: $s_1=8$, $s_k=4k+5$ for $2\le k\le5$ and "
    r"$s_k=4k+6$ for every $k\ge6$, with no integer equality case. Its proof uses exact "
    r"rational bridges for $k=4,5,6$ of the kind given in Appendix~\ref{app:seam}, followed "
    r"by an induction on $k\ge6$. It is recorded in the notes "
    r"\path{research/SUPNICK_SEAM_SEQUENCES.md} and \path{research/RADIUS4_SEAM_ONSET.md} to "
    r"\path{research/RADIUS6_SEAM_ONSET.md} of the repository of Section~\ref{sec:repro} at "
    r"tag \GeneralRadiiCommit. An independent interval-arithmetic certificate in "
    r"\path{research/fable_sprint_2026-11/seam} at the same tag confirms these values "
    r"for all $k\le5000$. \end{remark}"
)
DELIVERY = (
    # Tables and figures are cited in numerical order (journal guideline).
    (r"Table~\ref{tab:brackets} gives these endpoints.", r"Section~\ref{sec:results} gives these endpoints."),
    (r"(Table~\ref{tab:quadratic}). We use", r"(Section~\ref{sec:quadratic}). We use"),
    (
        r"$C_2$ with $\CtwoLower\le C_2<\CtwoUpper$. Figure~\ref{fig:ratios} places "
        r"the bounds on $C_*$ and the upper bound on $C_2$ alongside the finite brackets.",
        r"$C_2$ with $\CtwoLower\le C_2<\CtwoUpper$.",
    ),
    (
        r"checks every pair of disks in its rational upper witness.",
        r"checks every pair of disks in its rational upper witness. Figure~\ref{fig:ratios} "
        r"places the bounds on $C_*$ and the upper bound on $C_2$ from the companion "
        r"paper~\cite{paper-ii} alongside the finite brackets.",
    ),
    (
        r"(\cos\phi_a,\sin\phi_a)$. For $R,a,b>0$ put",
        r"(\cos\phi_a,\sin\phi_a)$ (Figure~\ref{fig:kernel}). For $R,a,b>0$ put",
    ),
    (
        r"$\sigma^*_7=(1,6,3,4,5,2,7)$.",
        r"$\sigma^*_7=(1,6,3,4,5,2,7)$; Figure~\ref{fig:seven} shows the latter for radii $1,\ldots,7$.",
    ),
    # The all-k seam law enters as a remark only. Its proof for k >= 4 is in the
    # repository notes, accepted by the independent review of 2026-12-01
    # (reviews/REVIEW_SEAM.md); Theorem 5.1 keeps k = 1, 2, 3.
    (
        r"Its first failures for $k=1,2,3$ occur at $8,13,17$, respectively. \item At each",
        r"Its first failures for $k=1,2,3$ occur at $8,13,17$, respectively; "
        r"Remark~\ref{rem:allk} records the pattern for every $k$. \item At each",
    ),
    (
        r"Six rational bridges settle the three strict onsets. Figures \ref{fig:eight} "
        r"and~\ref{fig:deficits} illustrate the obstruction.",
        r"Six rational bridges settle the three strict onsets. Figure~\ref{fig:eight} "
        r"illustrates the obstruction.",
    ),
    # The remark follows Corollary 5.2, so that no earlier statement is renumbered.
    (
        r"Apply Theorems~\ref{thm:chain} and~\ref{thm:seam}. \end{proof}",
        r"Apply Theorems~\ref{thm:chain} and~\ref{thm:seam}. \end{proof} " + SEAM_REMARK,
    ),
    (
        r"The proof does not assert the absence of equality for every $k\ge4$, nor give an "
        r"explicit formula for their onsets. It establishes the weak criterion in part 1 even "
        r"when equality is not excluded.",
        r"The proof given here does not assert the absence of equality for every $k\ge4$, nor "
        r"give an explicit formula for their onsets; see Remark~\ref{rem:allk}. It establishes "
        r"the weak criterion in part 1 even when equality is not excluded. "
        r"Figure~\ref{fig:deficits} plots computed deficits.",
    ),
    # Version talk and internal vocabulary.
    (r"The revised companion paper~\cite{paper-ii} proves", r"The companion paper~\cite{paper-ii} proves"),
    (
        r"bound on $C_2$ from revised Paper~II~\cite{paper-ii}.}",
        r"bound on $C_2$ from the companion paper~\cite{paper-ii}.}",
    ),
    (
        r"the published endpoint pairs and one witness order",
        r"the endpoint pairs of Table~\ref{tab:brackets} and one witness order",
    ),
    (
        r"records the numerical reconstructions in the finite preprint. For",
        r"records the numerical reconstructions reported in the preprint version of this paper "
        r"(arXiv:2607.28654v2). For",
    ),
    (
        r"\caption{Finite geometric interpretation of the historical reconstructed solutions "
        r"(public finite preprint, arXiv:2607.28654v2).",
        r"\caption{Geometric interpretation of the numerically reconstructed placements "
        r"reported in the preprint version of this paper (arXiv:2607.28654v2).",
    ),
    (r"% Transposed from accepted baseline 6c16af4; proof is included in full. ", ""),
    # Tucker's book is a textbook presentation (bibliography check, P1_BIBCHECK.md).
    (r"and developed by Tucker~\cite{tucker}.", r"and presented by Tucker~\cite{tucker}."),
    # Name the algorithm class of Section 6.3.
    (
        r"visited without a candidate cap. The dynamic program (DP) has",
        r"visited without a candidate cap, so the traversal is a depth-first branch-and-bound "
        r"over skeleton orders with an exact integer bound. The dynamic program (DP) has",
    ),
    (
        r"Compute the forward dynamic program \begin{align}",
        r"Compute the forward dynamic program over subsets and endpoints~\cite{held-karp,bellman} \begin{align}",
    ),
    # Positioning for readers of the Journal of Global Optimization. Every clause
    # about a cited work was checked against the source (reviews/P1_NEWREFS.md);
    # every clause about this paper restates Section 6.
    (
        r"For radii $1,\ldots,n$, Dan posed the problem and proposed a pyramid order on "
        r"\href{https://math.stackexchange.com/q/4619480}{Mathematics Stack Exchange} in January 2023. Write",
        r"This is a nonconvex global optimization problem: the non-overlap conditions are reverse "
        r"convex in the center coordinates~\cite{wang-gounaris}, and the cyclic order is a "
        r"combinatorial choice among $(n-1)!/2$ classes. For radii $1,\ldots,n$, Dan posed the "
        r"problem and proposed a pyramid order on Mathematics Stack Exchange in January "
        r"2023~\cite{mse-question}. Packing disks of radii $1,\ldots,n$ into a smallest containing "
        r"circle is a known test problem in global optimization~\cite{addis,packomania}. Write",
    ),
    (
        r"into angular inequalities indexed by a cyclic permutation.",
        r"into angular inequalities indexed by a cyclic permutation. Circle packing problems are "
        r"nonconvex and are widely studied in global optimization~\cite{castillo,hifi}. For unequal "
        r"circles in a smallest containing circle, heuristic searches~\cite{addis,grosso} and tables "
        r"of best-known packings~\cite{packomania} coexist with spatial branch-and-bound methods "
        r"that prove optimality within a numerical tolerance, using tailored "
        r"relaxations~\cite{wang-gounaris} and symmetry-breaking constraints~\cite{fischer-symmetry}. "
        r"Interval-based global optimization gives computer-assisted proofs for equal "
        r"circles~\cite{markot05,markot21} and for a covering problem~\cite{cafieri-messine}. Our "
        r"lower bound is instead a combinatorial branch-and-bound over cyclic orders, pruned by a "
        r"dynamic program over subsets and endpoints~\cite{held-karp,bellman}. Its certificate is "
        r"replayed in integer and rational arithmetic, in the spirit of exact rational mixed-integer "
        r"programming~\cite{cook-exact} and of independently verifiable certificates for integer "
        r"programming~\cite{vipr}.",
    ),
)
# Revision 3 (ops/TASK-20261209__paper_i_jogo_r3), applied after DELIVERY in
# whitespace-collapsed form. No theorem statement, hypothesis, table body or
# constant changes. The groups are: the tour theorem is proved in a new
# Appendix D and Section 3 states the hypothesis it needs; the remark on the
# onset law says what a reader can rerun; two expository passages approved by
# the author; Appendix A uses environments and labels.
SEAM_REMARK_R3 = (
    r"\begin{remark}[Onsets for every $k$]\label{rem:allk} The following law is not used "
    r"in this paper and is not proved here: $s_1=8$, $s_k=4k+5$ for $2\le k\le5$ and "
    r"$s_k=4k+6$ for every $k\ge6$, with no integer equality case. For every $k\le5000$ the "
    r"law is certified by a computation that a reader can rerun: for the stated value $m$ of "
    r"$s_k$, interval arithmetic proves $\Delta_{k,m-1}>0>\Delta_{k,m}$, and "
    r"Theorem~\ref{thm:seam} then gives $s_k=m$ with no equality case. The certificate and "
    r"its verifier are in \path{research/seam_onset_certificate} of the repository of "
    r"Section~\ref{sec:repro} at tag \GeneralRadiiCommit. A proof for every $k$ is written in "
    r"the notes \path{research/SUPNICK_SEAM_SEQUENCES.md} and "
    r"\path{research/RADIUS4_SEAM_ONSET.md} to \path{research/RADIUS6_SEAM_ONSET.md} at the "
    r"same tag. It uses exact rational bridges for $k=4,5,6$ of the kind given in "
    r"Appendix~\ref{app:seam}, followed by an induction on $k\ge6$. These notes are not part "
    r"of this paper. \end{remark}"
)
SEARCH_AND_EFFORT = (
    r"\subsection{Search and computational effort}\label{sec:effort} The verifiers do not "
    r"depend on how their inputs were found. For radii $1,\ldots,n$, $L_n$ and $U_n$ are the "
    r"two consecutive multiples of $10^{-11}$ that enclose the numerical value of the optimum "
    r"reported in the preprint version of this paper (arXiv:2607.28654v2), and the orders "
    r"tried at $U_n$ come from the floating-point search behind that preprint. Each of them "
    r"yields a rational placement at $U_n$ that passes the exact checks of "
    r"Section~\ref{sec:witness}. For square radii the generator takes only $n$. It bisects "
    r"the grid of multiples of $10^{-11}$: at a grid radius it looks, among the insertions "
    r"into the core orders that survive the pruning~\eqref{eq:prune}, for an order whose "
    r"integer difference constraints~\cite{stn} are satisfiable. The bisection ends at two "
    r"consecutive grid radii, $L_n^{(2)}$ with no such order and $U_n^{(2)}$ with one. The "
    r"search is deterministic. Recorded runs under Windows~11 and CPython~3.14.3 generated "
    r"the original certificate for the twelve linear rows in about 7~s and each of the 24 "
    r"general-radii certificates in at most 4~s; the two verifiers of Section~\ref{sec:repro} "
    r"ran in about 4~s and 7~s. The tables stop at $n=14$, and no certificate was computed "
    r"for $n=15$. The dynamic program is not the obstacle, since it has $O(n2^n)$ states. "
    r"What grows is the number of skeletons that survive~\eqref{eq:prune}, each of which "
    r"needs all its insertions: for radii $1,\ldots,n$ it is zero for $n=10,11,12$, then 246 "
    r"at $n=13$ and 18,660 at $n=14$ (Table~\ref{tab:coverage}). How it continues has not "
    r"been measured."
)
# The statement of the new Proposition D.1. Its proof is pinned by the digest
# of the whole appendix in the first test.
SUPNICK_STATEMENT = (
    r"\begin{proposition}[Maximum tour]\label{prop:supnick} Let $N\ge3$ and let "
    r"$c_{ij}=c_{ji}$, for $1\le i,j\le N$ with $i\ne j$, be real numbers such that \[ "
    r"c_{ij}+c_{kl}\le c_{ik}+c_{jl}\le c_{il}+c_{jk} \qquad(1\le i<j<k<l\le N). "
    r"\tag{D.1}\label{eq:sup1} \] Then the rank cycle $\sigma^*_N$ of "
    r"Section~\ref{sec:chain} has maximum cost among all tours. \end{proposition}"
)
SUPNICK_APPENDIX_SHA256 = "34400ceabd2c86816c97d0e5684597b0d9c7899c5b48b73f6e6dab9989969c0c"
LAST_REVIEWED_SENTENCE = "This proves the closed upper endpoint."
REVISION3 = (
    # Section 1: what kind of result the paper proves (approved by the author).
    (
        r"combinatorial choice among $(n-1)!/2$ classes. For radii $1,\ldots,n$, Dan posed",
        r"combinatorial choice among $(n-1)!/2$ classes. Tangency leaves one angle per disk, "
        r"and for a fixed cyclic order the feasible angles at a given radius form a system of "
        r"difference constraints (Section~\ref{sec:fixed}), so the nonconvexity is "
        r"concentrated in the choice of the order. We ask for bounds on the global "
        r"optimum that hold as theorems: a radius at which no cyclic order admits a placement, "
        r"and a slightly larger one at which a placement exists. For radii $1,\ldots,n$, Dan posed",
    ),
    # 3,113,510,400 is the n = 14 row of Table 3.
    (
        r"Section~\ref{sec:results} gives these endpoints. The same method",
        r"Section~\ref{sec:results} gives these endpoints. At $n=14$ the lower endpoint "
        r"excludes all 3,113,510,400 classes of cyclic orders. The same method",
    ),
    # Supnick's maximum tour: Section 3 states the four-point condition on
    # distinct indices and derives it from (5); Appendix D proves the theorem.
    (
        r"supply the tour ordering used below. Dechter",
        r"supply the tour ordering used below; Appendix~\ref{app:supnick} proves it in the "
        r"form we need. Dechter",
    ),
    (
        r"\begin{lemma} The kernel \eqref{eq:kernel} satisfies \eqref{eq:antimonge}",
        r"\begin{lemma}\label{lem:antimonge} The kernel \eqref{eq:kernel} satisfies \eqref{eq:antimonge}",
    ),
    # Proof of Lemma 3.1: the kernel is defined on the diagonal, so nothing is
    # extended. The statement of the lemma is unchanged (approved by the author).
    (
        r"The analytic extension to the diagonal permits this integration.",
        r"Formula~\eqref{eq:mixed} holds on all of $(0,\infty)^2$, the diagonal $a=b$ included, "
        r"so the rectangle may meet the diagonal.",
    ),
    (
        r"For a symmetric Monge cost matrix, Supnick's extreme-tour theorem identifies this "
        r"rank cycle as a maximum-cost tour; see the maximum-tour discussion in~\cite{survey}. "
        r"Apply it to the matrix $-\theta_R$ on the ranked radii, with diagonal entries given "
        r"by the same formula~\eqref{eq:kernel}. By~\eqref{eq:antimonge}, which holds for all "
        r"positive arguments, this matrix is Monge, including the inequalities that involve "
        r"its diagonal. The sign reversal makes $\sigma^*_N$ a minimum-angle tour. The "
        r"classical tour theorem is the only imported ordering theorem.",
        r"Let $N\ge3$. A tour is a Hamiltonian cycle on the vertices $1,\ldots,N$. "
        r"Its cost is the sum of the entries $c_{ij}$ of a symmetric matrix over its "
        r"edges, and involves no diagonal entry. The ordering theorem we use needs only the "
        r"four-point condition on distinct indices, $c_{ij}+c_{kl}\le c_{ik}+c_{jl}\le "
        r"c_{il}+c_{jk}$ for all $i<j<k<l$: under it, the rank cycle $\sigma^*_N$ is a "
        r"maximum-cost tour. This is the maximum-tour part of Supnick's extreme-tour "
        r"theorem~\cite{supnick}; see also~\cite{survey}. Proposition~\ref{prop:supnick} in "
        r"Appendix~\ref{app:supnick} proves it for the rank cycle exactly as defined above, by "
        r"counting tour edges across cuts, so that the result below does not depend on the "
        r"notation in which a source prints the extremal tour. Apply it to "
        r"$c_{ij}=-\theta_R(r_i,r_j)$ for ranked radii $0<r_1<\cdots<r_N$. "
        r"Inequality~\eqref{eq:antimonge} with $(a,a',b,b')=(r_i,r_l,r_j,r_k)$ gives the first "
        r"inequality of the four-point condition, and with $(a,a',b,b')=(r_i,r_j,r_k,r_l)$ the "
        r"second, both strictly. The first of these rectangles crosses the diagonal, where "
        r"Lemma~\ref{lem:antimonge} still applies. The sign reversal makes $\sigma^*_N$ a "
        r"minimum-angle tour.",
    ),
    (
        r"follows from \eqref{eq:antimonge} and Supnick's theorem.",
        r"follows from \eqref{eq:antimonge} and Proposition~\ref{prop:supnick}, as just shown.",
    ),
    # Remark 5.3: the certificate for k <= 5000 first, then the notes, which
    # are not part of the paper. The certificate folder has a neutral name.
    (SEAM_REMARK, SEAM_REMARK_R3),
    # Section 6.6: how the inputs were found and what the computation costs.
    (
        r"\subsection{Exact rational existence witnesses} Each row",
        r"\subsection{Exact rational existence witnesses}\label{sec:witness} Each row",
    ),
    (
        r"there are 47 Cartesian witnesses. \section{Certified results",
        r"there are 47 Cartesian witnesses. " + SEARCH_AND_EFFORT + r" \section{Certified results",
    ),
    # Appendix A: the restated theorem carries the number of Theorem 5.1, the
    # lemmas keep the numbers A.1 and A.2, and every hand-written
    # cross-reference becomes a \ref that prints the same number.
    (
        r"\textbf{Theorem (fixed-order seam criterion and persistence).} For every pair",
        r"\begingroup \renewcommand{\thetheorem}{\ref{thm:seam}} \def\theHtheorem{seam.restated} "
        r"\begin{theorem}[Fixed-order seam criterion and persistence] For every pair",
    ),
    (r"\item The positive chain root exists uniquely.", r"\item\label{seam:part1} The positive chain root exists uniquely."),
    (r"\item For each fixed $k$, there is", r"\item\label{seam:part2} For each fixed $k$, there is"),
    (
        r"\item For $k=1,2,3$, the complete classifications",
        r"\item\label{seam:part3} For $k=1,2,3$, the complete classifications",
    ),
    (
        r"these three values of $k$. \end{enumerate} The proof given here",
        r"these three values of $k$. \end{enumerate} \end{theorem} \addtocounter{theorem}{-1} "
        r"\endgroup The proof given here",
    ),
    (r"the weak criterion in part 1 even when", r"the weak criterion in part~\ref{seam:part1} even when"),
    (r"growth of the chain root} Put $L=k+n$.", r"growth of the chain root}\label{app:seam-edges} Put $L=k+n$."),
    (
        r"\textbf{Lemma A.1 (growth without an ordering-optimality premise).} For fixed $k$, "
        r"$R_{k,n+1}>R_{k,n}$, and $R_{k,n}\to\infty$. \emph{Proof.}",
        r"\begin{lemma}[Growth without an ordering-optimality premise]\label{lem:growth} For "
        r"fixed $k$, $R_{k,n+1}>R_{k,n}$, and $R_{k,n}\to\infty$. \end{lemma} \begin{proof}",
    ),
    (
        r"This completes the proof. \hfill$\square$ \subsection{The least",
        r"This completes the proof. \end{proof} \subsection{The least",
    ),
    (
        r"\textbf{Lemma A.2 (triangle defect, including equality).} For any three",
        r"\begin{lemma}[Triangle defect, including equality]\label{lem:defect} For any three",
    ),
    (
        r"$\{a,c\}=\{n-1,n\}$. \emph{Proof.} Suppress",
        r"$\{a,c\}=\{n-1,n\}$. \end{lemma} \begin{proof} Suppress",
    ),
    (
        r"ordering of the three distinct radii. \hfill$\square$ For a simple path",
        r"ordering of the three distinct radii. \end{proof} For a simple path",
    ),
    (r"so Lemma A.2 applies term by term", r"so Lemma~\ref{lem:defect} applies term by term"),
    (
        r"closing gap and small cycles} Work at",
        r"closing gap and small cycles}\label{app:seam-feasible} Work at",
    ),
    (r"which exists by Appendix~A.2, consequently", r"which exists by Appendix~\ref{app:seam-edges}, consequently"),
    (r"all three equivalences in part 1.", r"all three equivalences in part~\ref{seam:part1}."),
    (r"constraints. Lemma A.2 bounds all four", r"constraints. Lemma~\ref{lem:defect} bounds all four"),
    (
        r"already computed. Appendix~A.5 also gives",
        r"already computed. Appendix~\ref{app:seam-threshold} also gives",
    ),
    (
        r"strictly larger defects by Lemma A.2. \subsection{Algebraic threshold and eventual "
        r"persistence} We derive",
        r"strictly larger defects by Lemma~\ref{lem:defect}. \subsection{Algebraic threshold "
        r"and eventual persistence}\label{app:seam-threshold} We derive",
    ),
    (r"Lemma A.1 now implies", r"Lemma~\ref{lem:growth} now implies"),
    (r"This proves part 2, including", r"This proves part~\ref{seam:part2}, including"),
    (
        r"signs checked before squaring} For each row",
        r"signs checked before squaring}\label{app:seam-threshold-sides} For each row",
    ),
    (
        r"every closing and central edge} For each edge",
        r"every closing and central edge}\label{app:seam-chain-sides} For each edge",
    ),
    (
        r"Appendices~A.6.1 and A.6.2 therefore",
        r"Appendices~\ref{app:seam-threshold-sides} and~\ref{app:seam-chain-sides} therefore",
    ),
    (
        r"On $k+2\le n\le4k$, Appendix~A.5 already",
        r"On $k+2\le n\le4k$, Appendix~\ref{app:seam-threshold} already",
    ),
    (r"the equivalence in Appendix~A.4 now prove", r"the equivalence in Appendix~\ref{app:seam-feasible} now prove"),
    (r"the entire table in part 3.", r"the entire table in part~\ref{seam:part3}."),
)
NEW_REFERENCES = {
    "wang-gounaris": "10.1007/s10898-020-00976-y",
    "fischer-symmetry": "10.1007/s10898-025-01584-4",
    "cafieri-messine": "10.1007/s10898-025-01557-7",
    "grosso": "10.1007/s10898-009-9458-3",
    "addis": "10.1016/j.orl.2007.03.001",
    "castillo": "10.1016/j.ejor.2007.01.054",
    "hifi": "10.1155/2009/150624",
    "held-karp": "10.1137/0110015",
    "bellman": "10.1145/321105.321111",
    "cook-exact": "10.1007/s12532-013-0055-6",
    "vipr": "10.1007/978-3-319-59250-3_13",
}
WEB_REFERENCES = ("mse-question", "packomania")


def edited(text):
    for old, new in EDITORIAL + DELIVERY + REVISION3:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


def test_every_scientific_section_and_appendix_matches_the_reviewed_source():
    reviewed = scientific_text(REVIEWED)
    assert hashlib.sha256(reviewed.encode()).hexdigest() == "2d6c96dd7319ea76b820c9968746c4a3a60284c343761631fd6eb2829569cd7a"
    # Revision 3 appends Appendix D after the last reviewed sentence. Everything
    # before it is the reviewed text with the listed replacements. The new
    # appendix is pinned by its statement, word for word, and by its digest.
    current = scientific_text(JOGO)
    assert edited(reviewed).endswith(LAST_REVIEWED_SENTENCE)
    assert current.count(LAST_REVIEWED_SENTENCE + " ") == 1
    body, appendix = current.split(LAST_REVIEWED_SENTENCE + " ")
    assert body + LAST_REVIEWED_SENTENCE == edited(reviewed)
    assert appendix.startswith(r"\section{Supnick's maximum tour by cut counting}\label{app:supnick} ")
    assert appendix.count(SUPNICK_STATEMENT) == 1 and appendix.endswith(r"\end{proof}")
    assert hashlib.sha256(appendix.encode()).hexdigest() == SUPNICK_APPENDIX_SHA256
    # The theorem-like environments are those the reviewed source defines.
    theorem = r"\\newtheorem[^\n]+"
    assert re.findall(theorem, tex(JOGO)) == re.findall(theorem, tex(REVIEWED))
    macros = r"\\newcommand\{\\(?:Rchain|Rfull|Rstar|snapshot)\}[^\n]+"
    assert re.findall(macros, tex(JOGO)) == re.findall(macros, tex(REVIEWED))


def test_six_original_artworks_and_two_official_style_files():
    source = tex(JOGO)
    paths = re.findall(r"\\includegraphics\[[^\]]+\]\{([^{}]+)\}", source)
    assert paths == [f"Fig{i}.pdf" for i in range(1, 7)]
    for path, original in zip(paths, FIGURES, strict=True):
        assert (JOGO / path).read_bytes() == (REVIEWED / "figures" / f"{original}.pdf").read_bytes()
    for name, digest in {
        "sn-jnl.cls": "36d0c3273a59d48dc6a9c7b080dfa1ec50dc10229d8751568d1f2e490ffa5ecc",
        "sn-mathphys-num.bst": "b3a7c7fbcc1e7f9619de634fcea2f5bb7a245818a5942bc576e40ea001633332",
    }.items():
        assert hashlib.sha256((JOGO / name).read_bytes()).hexdigest() == digest
    assert r"\documentclass[pdflatex,sn-mathphys-num]{sn-jnl}" in source


def test_exported_table_bodies_match_every_printed_table(tmp_path):
    exporter = runpy.run_path(str(JOGO / "export_tables.py"))
    exporter["export"](tmp_path)
    blocks = re.findall(r"\\begin\{table\}.*?\\end\{table\}", tex(JOGO), re.S)
    assert len(blocks) == len(list(tmp_path.glob("*.tex"))) == 8
    for block in blocks:
        name = re.search(r"\\label\{tab:(\w+)\}", block)[1]
        body = re.search(r"\\begin\{tabularx?\}.*?\\end\{tabularx?\}", block, re.S)[0]
        assert tex(tmp_path, f"{name}.tex").strip() == body


def test_editorial_fixes_declarations_and_front_matter():
    old, new = tex(REVIEWED), tex(JOGO)
    abstract = new.split(r"\abstract{", 1)[1].split("}\n\n" + r"\keywords", 1)[0]
    assert 150 <= len(abstract.split()) <= 250
    assert "any finite list of at least three distinct positive integer radii" in " ".join(abstract.split())
    # The abstract names the problem class and the algorithm class of Section 6.3.
    # Its opening is the text the author approved for revision 3. Everything
    # from the first result sentence on is the reviewed abstract with one
    # clause added.
    flat = " ".join(abstract.split())
    assert flat.startswith(
        "How small can a central circle be if a prescribed collection of disks must touch it "
        "externally and have pairwise disjoint interiors? This is a nonconvex global optimization "
        "problem: the minimum is over all cyclic orders and all placements. We give a method that "
        "encloses the optimal value between two rational bounds and records the proof as a "
        "certificate, which a standalone verifier checks in integer and rational arithmetic. The "
        "method applies to any finite list of at least three distinct positive integer radii. "
        r"For radii $1,\ldots,n$ and"
    )
    start = r"For radii $1,\ldots,n$"
    reviewed_tail = " ".join(old.split(start, 1)[1].split(r"\end{abstract}", 1)[0].split())
    clause = "enclosed angles and integer dynamic programming on induced cycles exclude every cyclic order."
    assert reviewed_tail.count(clause) == 1
    assert " ".join(abstract.split(start)[1].split()) == reviewed_tail.replace(
        clause,
        "enclosed angles and a branch-and-bound over cyclic orders, pruned by integer "
        "dynamic programming on induced cycles, exclude every cyclic order.",
    )
    assert r"\date{December 9, 2026}" in new
    assert r"\pacs[Mathematics Subject Classification (2020)]{90C26,90C57,52C15,52C26,65G30,68V05}" in new
    assert r"\keywords{global optimization, circle packing, computer-assisted proof, " in new
    # numbers.tex: the reviewed constants, the lower bound on C_2, and the release
    # tag in place of the merge placeholder. The reminder comment is gone because
    # build.py inlines this file into the submitted source.
    upper = "\\newcommand{\\CtwoUpper}"
    lower = "\\newcommand{\\CtwoLower}{(434+4\\sqrt{2})/(1587\\pi)}\n"
    reminder = "% requires the revised Paper II on arXiv before submission\n"
    reviewed_numbers = tex(REVIEWED, "numbers.tex")
    assert reviewed_numbers.count(upper) == 1 and reviewed_numbers.startswith(reminder)
    assert tex(JOGO, "numbers.tex") == reviewed_numbers[len(reminder):].replace(upper, lower + upper) + (
        "\\newcommand{\\GeneralRadiiCommit}{\\texttt{" + RELEASE_TAG + "}}\n"
    )
    # Data and code availability: the reviewed text with the repository URL in
    # print, without the name of an earlier release, and with the general-radii
    # files located by path and release tag instead of a branch commit. Revision 3
    # says that the archived release does not contain those files.
    marker = r"\section{Data and code availability}"
    expected = old.split(marker)[1].split(r"\section*{Statements and Declarations}")[0]
    for before, after in (
        (r"The \href{https://github.com/falker47/ringmin}{Ringmin repository} contains",
         r"The Ringmin repository (\url{https://github.com/falker47/ringmin}) contains"),
        ("The manifest lists the original files. Zenodo~\\cite{ringmin-archive}\n"
         "archives release \\texttt{v1.1.0-dcg-}\\allowbreak\\texttt{presubmission}\n",
         "The manifest lists the certificate files. Zenodo~\\cite{ringmin-archive}\n"
         "archives the release that contains this certificate\n"),
        ("The \\href{https://github.com/falker47/ringmin/tree/d93fca92714fc9e59e69ed036fab734c9c5edb2d/"
         "paper_assets/general_radii}{general-radii implementation}\n",
         "The general-radii implementation, in \\path{paper_assets/general_radii} of\n"
         "the same repository at tag \\GeneralRadiiCommit,\n"),
        ("and the 24 certificates.\nFrom the root of the linked revision, run",
         "and the 24 certificates.\nThe tag, not the archived release above, identifies these files.\n"
         "From the root of that revision, run"),
    ):
        assert expected.count(before) == 1, before
        expected = expected.replace(before, after)
    assert new.split(marker)[1].split(r"\backmatter")[0] == expected
    assert (ASSETS / "general_radii" / "verify_radii_certificate.py").is_file()
    assert len(list((ASSETS / "general_radii" / "certificates").glob("*.json"))) == 24
    # Declarations use the journal's headings. The statement on AI names every
    # tool family used and says how the results are validated; the author
    # approves its wording before submission.
    heading = r"\section*{Statements and Declarations}"
    declarations = " ".join(new.split(heading)[1].split(r"\bibliography{references}")[0].split())
    for paragraph in ("Funding.", "Competing interests.", "Author contributions.", "Data availability.",
                      "Code availability.", "Ethics approval.", "Use of artificial intelligence."):
        assert declarations.count(r"\paragraph{" + paragraph + "}") == 1, paragraph
    assert "OpenAI ChatGPT and Codex and Anthropic Claude assisted with" in declarations
    assert "These tools are not authors." in declarations
    assert declarations.endswith("The author takes responsibility for the research, text, proofs and code.")
    assert "% author:" not in new and "[commit after merge]" not in new + tex(JOGO, "numbers.tex")
    assert "dcg" not in new and "Transposed from accepted baseline" not in new
    # The notes and the certificate named in the seam remark exist in this tree.
    root = ASSETS.parent
    for path in ("research/SUPNICK_SEAM_SEQUENCES.md", "research/RADIUS4_SEAM_ONSET.md",
                 "research/RADIUS5_SEAM_ONSET.md", "research/RADIUS6_SEAM_ONSET.md",
                 "research/seam_onset_certificate/seam_certificate.json",
                 "research/seam_onset_certificate/seam_verify.py"):
        assert (root / path).is_file(), path


def test_bibliography_keeps_all_cited_keys_and_dois():
    original = dict(re.findall(
        r"\\bibitem\{([^}]+)\}\s*\\href\{https://doi\.org/([^}]+)\}", tex(REVIEWED, "references.tex")
    ))
    records = dict(re.findall(r"^@\w+\{([^,]+),(.*?)^}", tex(JOGO, "references.bib"), re.M | re.S))
    assert len(original) == 16
    # The 16 reviewed entries keep their DOIs. The final delivery adds 11
    # entries with DOIs and two web sources, all verified on 2026-12-01.
    assert set(records) == set(original) | set(NEW_REFERENCES) | set(WEB_REFERENCES)
    actual = {key: re.search(r"\bdoi\s*=\s*\{([^}]+)\}", records[key])[1]
              for key in records if key not in WEB_REFERENCES}
    assert actual == {**original, **NEW_REFERENCES}
    for key in WEB_REFERENCES:
        assert "doi" not in records[key] and r"\url{https://" in records[key]
    cited = {key for group in re.findall(r"\\cite\{([^}]+)\}", tex(JOGO)) for key in group.split(",")}
    assert cited == set(records)
    # The companion is cited in the version that is public at submission time
    # (v5, dated 2026-12-05 on its arXiv page), under that version's title.
    assert r"\url{https://arxiv.org/abs/2609.13630v5}" in records["paper-ii"]
    assert "The minimum central circle for prescribed radius profiles" in records["paper-ii"]
    assert r"\href" not in tex(JOGO, "references.bib")


def test_build_rejects_unresolved_citations_and_boxes_over_one_point():
    check_log = BUILD["check_log"]
    assert check_log(r"Overfull \hbox (1.0pt too wide) in paragraph") == 1.0
    with pytest.raises(ValueError, match="above 1 pt"):
        check_log(r"Overfull \vbox (1.001pt too high) has occurred while output is active")
    with pytest.raises(ValueError, match="Unresolved"):
        check_log("Package natbib Warning: Citation 'example' on page 1 undefined.")


@pytest.mark.skipif(
    not all(shutil.which(name) for name in ("pdflatex", "bibtex", "pdfinfo")),
    reason="the JOGO PDF build needs pdflatex, bibtex and pdfinfo",
)
def test_three_pass_build_and_single_source_upload(tmp_path):
    output, package = tmp_path / "review.pdf", tmp_path / "upload.zip"
    result = subprocess.run(
        [sys.executable, str(JOGO / "build.py"), "--output", str(output), "--submission-zip", str(package)],
        check=True, stdin=subprocess.DEVNULL, capture_output=True, text=True,
    )
    assert "pdflatex_passes=3 bibtex_runs=1 unresolved=0" in result.stdout
    assert "overfull_above_1pt=0" in result.stdout
    with ZipFile(package) as archive:
        assert sorted(n for n in archive.namelist() if n.endswith(".tex")) == ["main.tex"]
        assert all("/" not in n for n in archive.namelist())
        assert archive.read("main.pdf") == output.read_bytes()
        assert archive.read("main.tex").decode() == tex(JOGO).replace(
            r"\input{numbers.tex}", tex(JOGO, "numbers.tex").rstrip()
        )
        for filename in BUILD["INPUTS"]:
            expected = (JOGO / filename).read_bytes()
            if filename == "references.bib":
                expected = expected.replace(b"\r\n", b"\n")
            assert archive.read(filename) == expected
        bibliography = archive.read("main.bbl")
        assert len(re.findall(rb"\\bibitem(?:\[|\{)", bibliography)) == 29
        assert b"???" not in bibliography
        assert b"arxiv.org/abs/2609.13630v5" in bibliography
        assert b"6157a64f7628e327b390d9ddd21dd3507d6035a2" not in bibliography
