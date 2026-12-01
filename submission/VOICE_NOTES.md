# Sentences the author may want to rewrite

Nothing here is an error. The first two tables list prose that this
delivery added in your name; the others list existing sentences that two
editor-facing reads flagged and that were left as you wrote them. Any
change needs a rebuild of the PDF and of the packages, and a new tag
revision.

## Added in this delivery: Paper I (JOGO)

| Where | Text | Note |
|---|---|---|
| §1, first paragraph | “This is a nonconvex global optimization problem: the non-overlap conditions are reverse convex in the center coordinates [wang-gounaris], and the cyclic order is a combinatorial choice among $(n-1)!/2$ classes.” | New framing sentence for the journal. |
| §1, first paragraph | “Packing disks of radii $1,\ldots,n$ into a smallest containing circle is a known test problem in global optimization [addis, packomania].” | A different problem with the same radii; the sentence says so. |
| §1, related work | the paragraph from “Circle packing problems are nonconvex and are widely studied…” to “…independently verifiable certificates for integer programming [vipr].” | Eight lines, all new. Each clause about a cited work was checked against the source. |
| Remark 5.3 | “The following law is not used in this paper and is not proved here: …” | Direct on purpose. You may prefer a softer opening. |
| §6.3 | “so the traversal is a depth-first branch-and-bound over skeleton orders with an exact integer bound” | Names the algorithm in the journal's vocabulary. |
| Declarations | the statement on artificial intelligence | Draft; see `p1_jogo/AI_USE_STATEMENT_DRAFT.md`. |

## Added in this delivery: Paper II (SIDMA)

| Where | Text | Note |
|---|---|---|
| Abstract | “For the quantile sample of $\mu$ the minimum span of $n$ points differs from $nE(\mu)$ by at least $-M$ and at most $\frac52M\sqrt{n\log_2 n}$, uniformly in $\mu$.” | New result in the abstract. |
| §1 | the paragraph from “For the quantile sample of a law the limit comes with a rate…” to “…bin packing with random item sizes [rheetalagrand].” | New. |
| §1, related problems | from “The closest combinatorial analogue is bin packing…” to “…a widely studied test problem of global optimization [addis, castillo].” | New. |
| §3 | “The integral is the Kantorovich (Wasserstein) distance between the laws of the square roots of the marks [vallender].” | New. |
| Section 5 | the whole section | Written from the research note; the review's changes are applied. Read it as you would a coauthor's draft. |
| Acknowledgment | “AI tools (OpenAI ChatGPT and Codex; Anthropic Claude) were used for…” | Draft; see `p2_sidma/AI_USE_STATEMENT_DRAFT.md`. |

## Left as written: Paper I

| Where | Sentence or item | Why it was flagged |
|---|---|---|
| Title | “Exact global bounds for minimum central circles with prescribed integer radii” | “Minimum central circles” is opaque to a reader who has not seen the problem. |
| §1 heading | “The packing problem and its global bounds” | Most papers of the journal open with “Introduction”. |
| End of paper | no concluding section | Near-universal in the journal. Five or six sentences on what is certified, what limits $n=14$ and what stays open would do; the “Scope” paragraph of §8 has the material. |
| Related work | “Szabó and coauthors study bounds for the densest…” as the opening sentence | After the new paragraph, the order could be optimization, verified packing, geometry. |
| Related work | “Hales and coauthors give a formal proof…” | A different kind of certification; invites a comparison the paper does not make. |
| Related work | “Mathews and Zymaris study the Descartes circle theorem” | Understated: they extend it to $n$ circles around a central circle, which is close to this paper's configuration. |
| §6 | “the original certificate excludes every order” | “original” reads as project history. |
| §8, Table 4 | “(paid placement)”, “(free placement)” | Private vocabulary, explained only in the caption. §8 is uncertified numerics inside an exact paper. |
| Appendix A | title “Self-contained seam theorem and proof”; hand-set theorem headings; “Appendix A.5” typed by hand | Reads as transplanted text. |
| Notation | `L`, `N`, `T`, `D`, `S`, `q` each carry several meanings | A referee will list them. |
| Captions | every caption ends with a full stop | The guidelines ask for none; production fixes it. |
| Title page | e-mail address | For unaffiliated authors the journal records city and country only, unless asked. An ORCID helps. |

## Left as written: Paper II

| Where | Sentence or item | Why it was flagged |
|---|---|---|
| Title | “The minimum central circle for prescribed radius profiles” | Says neither packing nor ordering nor limit. |
| Abstract | “$0.1405694688<C_\ast<0.140958576058$”, “$C_2<0.088581212993$” | Ten to twelve digits read as numerics. Five digits, rounded outward, would be exact too. |
| Abstract | “Coupled terminal subsets give the lower bound” | Undefined outside the supplement. |
| §1 | “Search produced the two line orders.” | True and short; one could add that the certificate does not depend on the search. |
| §6 | “approximately $0.09093052$” for $857/(3000\pi)$ | A truncation of $0.0909305241\ldots$. It is labelled approximate; as an upper endpoint one would round up. |
| §6, square radii | “the Ringmin-squared project” | The repository's own name for itself is “Power-Ringmin: Quadratic Radii”; the bibliography entry now says so. |
| §7 | the cutoffs $(2091/10000, 10907/50000, 23/100)$ | No word on where they come from or that other admissible choices also give valid bounds. |
| §7, proof outline | from “An explicit assignment dual bounds…” to “Uniform finite errors vanish…” | Six sentences in the supplement's vocabulary. |
| §4 | “Even the sole type at $k=1$ for $\delta_c$ requires access to the atom location $c$.” | Correct, cryptic. |
| §4 | “At $k=r=16$, even one byte per word would require $2^{64}$ bytes…” | Concedes that the program is not usable as stated. |
| §8, last sentence | “Bounds on the limiting coefficient alone place no contact requirements on an individual finite optimizer.” | Hard to parse cold. |
| Acknowledgment | “adversarial checks” | House term. |
| MSC | 52C26 | Its official text is “Circle packings and discrete conformal geometry”. Kept because the arXiv record has it. |
| Supplement | “immutable scientific snapshot”, “the older finite-paper v2 source is not used as the target”, the four uncited note entries of the bibliography | Internal vocabulary. The entries now carry URLs; the paragraph is unchanged. |
| Supplement, title block | “Proposition 7.1 of the article concerns the integer radii.” | Reads as a correction slip. |

## Recorded, not done: needs new mathematics, computation or a deposit

- Paper I: running times and hardware for the certificates; a comparison
  with a general-purpose global solver; a new Zenodo version that contains
  the general-radii certificates; the proof for $k\ge4$ inside the paper.
- Paper II: a word program whose bracket beats the elementary bounds;
  sharpness or boundedness of $b_n^Q-nE$; a corollary for random marks; the
  line certificates and the rate check inside the supplementary archive, so
  that no claim depends on a live repository link; the proof of the
  square-radius lower bound in the main text.

Sources: [JOGO read](../ops/TASK-20261201__final_delivery/reviews/EDITOR_P1.md),
[SIDMA read](../ops/TASK-20261201__final_delivery/reviews/EDITOR_P2.md).
