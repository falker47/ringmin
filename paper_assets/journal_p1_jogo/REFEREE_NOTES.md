# Referee notes for the JOGO draft

| Question | Evidence and editorial action |
| --- | --- |
| Does the lower bound cover every cyclic order, including ties at the proposed endpoint? | Section 6 and Appendix C use a strict rational buffer at the lower endpoint. The isolated verifier replays all 24 cases with linear and square radii. At the upper endpoint, it checks explicit rational placements. The tables display intervals of width $10^{-11}$. |
| Does choosing a Supnick tour already solve the packing problem? | Section 3 attributes the classical tour result to Supnick and applies it to the adjacent-chain relaxation. Appendix D proves it in the form used, for the rank cycle as Section 3 defines it, so the paper does not depend on how a source prints the extremal tour. The full geometric claim through seven linear radii uses a separate all-pairs feasibility argument. Appendix A proves the first three seam onsets with six exact bridges. |
| Does the reported floating set describe every optimizer? | Table 4 and its scope paragraph identify the reported configurations as individual numerical reconstructions for $n \ge 8$. The strict separation of a witness at the upper endpoint establishes feasibility there. Contact structure at the actual optimum remains open. |
| Can a reader regenerate the published certificates in a fresh checkout? | The linear command formerly tried to read a local arXiv download. It now uses the endpoints and witness order in the tracked original certificate. This is a regression with supplied endpoints. The square-radius search starts from the radius family. Both routes feed the independent rational checker. |
| Which companion result can be checked in the cited public version? | The bibliography cites arXiv:2609.13630v5 under its title “The minimum central circle for prescribed radius profiles”. That version contains the linear limit and both bounds on $C_*$, the square-radius limit and both bounds on $C_2$. It was the version on the arXiv page on 2026-12-09. [Public preprint](https://arxiv.org/abs/2609.13630) |
| How far is the onset law of Remark 5.3 established? | The remark says that the paper does not prove the law. For $k\le5000$ it names an interval certificate that a reader can rerun (`research/seam_onset_certificate`, python-flint, about one minute on twelve cores) and states the inference from Theorem 5.1. It names the repository notes that prove the law for every $k$ and says that they are not part of the paper. Theorem 5.1 keeps $k=1,2,3$. |
| Which snapshot remains retrievable? | The availability section supplies the original certificate digest and the archived release DOI. The general-radii implementation, the interval certificate and the notes named in Remark 5.3 are located by path and by the release tag `paper-i-jogo-r3`. The Zenodo record predates the general-radii files, and Section 10 says that the tag, not the archived release, identifies them; a new archive version is the author's decision. The author approves the statement on artificial intelligence before submission. [Data and declarations](main.tex) |

## Reproducing the tables, figures and checks

From the repository root, supply writable output directories to the exporters.

~~~console
python paper_assets/journal_p1_jogo/export_tables.py --output-dir build/jogo-tables
python paper_assets/journal_p1_v5/make_figures.py --output-dir build/jogo-figures
python -I -S paper_assets/general_radii/verify_radii_certificate.py --all
python -I -S verify_global_brackets.py
python -I research/seam_onset_certificate/seam_verify.py research/seam_onset_certificate/seam_certificate.json --jobs 12
python -m pytest tests/test_general_radii.py tests/test_journal_p1_v5.py tests/test_journal_p1_jogo.py
python paper_assets/journal_p1_jogo/build.py --output build/jogo.pdf --submission-zip build/jogo.zip
~~~

The table exporter computes the two endpoint tables and the coverage table from the original certificate records. It typesets the five theorem, proof and interpretation tables from the reviewed integrated manuscript. The regression compares all eight bodies with the journal source. The figure generator reconstructs all six plots from its tracked inputs. The [general-radii commands](../general_radii/README.md) regenerate the certificate JSON files for individual cases.
