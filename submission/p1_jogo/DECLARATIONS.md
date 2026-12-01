# Keywords, MSC 2020 and declarations: Paper I for JOGO

## Keywords

`global optimization, circle packing, computer-assisted proof, branch and bound, exact rational arithmetic, Monge matrices`

## MSC 2020

`90C26, 90C57, 52C15, 52C26, 65G30, 68V05`

| Code | Official text (zbMATH, 1 December 2026) |
|---|---|
| 90C26 | Nonconvex programming, global optimization |
| 90C57 | Polyhedral combinatorics, branch-and-bound, branch-and-cut |
| 52C15 | Packing and covering in 2 dimensions (aspects of discrete geometry) |
| 52C26 | Circle packings and discrete conformal geometry |
| 65G30 | Interval and finite arithmetic |
| 68V05 | Computer assisted proofs of proofs-by-exhaustion type |

## Declarations, as printed under “Statements and Declarations”

- **Funding.** No funding was received for conducting this study.
- **Competing interests.** The author has no relevant financial or
  non-financial interests to disclose.
- **Author contributions.** Maurizio Falconi is the sole author.
- **Data availability.** Section 10 identifies the certificate inputs and
  the archived release.
- **Code availability.** Section 10 identifies the generators and the
  standalone verifiers.
- **Ethics approval.** Not applicable.
- **Use of artificial intelligence.** See
  [`AI_USE_STATEMENT_DRAFT.md`](AI_USE_STATEMENT_DRAFT.md). Author to
  approve.

## Where the data and code are

Repository <https://github.com/falker47/ringmin>, tag `paper-i-jogo-r2`.

| Item | Location at the tag |
|---|---|
| Original linear certificate and its verifier | `verify_global_brackets.py`, `reproducibility/global_brackets/`; also commit `6c16af422d1cb38641c62d43b6e0e547921b9ba9` and the Zenodo record <https://doi.org/10.5281/zenodo.22849826> |
| General-radii generator, verifier and 24 certificates | `paper_assets/general_radii/` |
| Proof notes and interval certificate named in Remark 5.3 | `research/SUPNICK_SEAM_SEQUENCES.md`, `research/RADIUS4_SEAM_ONSET.md` to `research/RADIUS6_SEAM_ONSET.md`, `research/fable_sprint_2026-11/seam/` |

The Zenodo record was made before the general-radii files existed, so it
does not contain the 24 certificates behind the square-radius table. They
are reachable through the tag. A new Zenodo version made from the tag would
give them a DOI; that needs your Zenodo account and is your decision.
