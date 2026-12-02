"""Guard the SIDMA revision, its protected source material, and the frozen supplement."""
from hashlib import sha256
from pathlib import Path
import re
import runpy
from zipfile import ZipFile

import pytest


ASSETS = Path(__file__).resolve().parents[1] / "paper_assets"
V4 = ASSETS / "journal_p2_v4"
SIDMA = ASSETS / "journal_p2_sidma"
FROZEN = ASSETS / "paper_ii_journal" / "source_bundle.zip"
S1 = "lower_supplement/supplement.tex"
AUTHOR_NOTE = "% author: add Claude (Anthropic) to this statement"


def read(path):
    return path.read_text(encoding="utf-8")


def reviewed(name):
    if name == "main":
        return read(V4 / "main.tex")
    with ZipFile(FROZEN) as archive:
        return archive.read(S1).decode("utf-8")


def abstract(tex):
    return tex.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0].strip()


def scientific_body(tex):
    # Include every section, both figures and captions, both data tables and all
    # material following the last proof. Only front matter and bibliography differ.
    body = tex[tex.index(r"\section{"):]
    return re.split(r"\\(?:begin\{thebibliography\}|bibliographystyle\{|nocite\{)", body, maxsplit=1)[0].strip()


def test_protected_article_text():
    old = reviewed("main")
    new = read(SIDMA / "main.tex")
    assert sha256(old.encode()).hexdigest() == "18f810d43aecb651c9c529583d9aabba796d093cac0e73be050dfef587d42c40"

    # SIAM front matter uses the expanded form of the reviewed decimal macros.
    expected = abstract(old)
    for macro, value in re.findall(r"\\newcommand\{(\\\w+)\}\{([^{}]+)\}", read(V4 / "numbers.tex")):
        expected = expected.replace(macro, value)
    expected = expected.replace(r"\CC", r"C_\ast").replace(
        "with leading coefficient less than\n$0.088581212993$",
        "with leading coefficient\n" + r"$(434+4\sqrt2)/(1587\pi)\le C_2<0.088581212993$",
    )
    # Final delivery (2026-12-01): the abstract also states the rate theorem.
    # Every reviewed sentence stays; one sentence is added and one is extended.
    expected = " ".join(expected.split())
    for before, after in (
        ("where $M$ is the common mark bound. For consecutive",
         "where $M$ is the common mark bound. For the quantile sample of $\\mu$ the minimum span "
         "of $n$ points differs from $nE(\\mu)$ by at least $-M$ and at most "
         "$\\frac52M\\sqrt{n\\log_2 n}$, uniformly in $\\mu$. For consecutive"),
        ("applies to every fixed positive power of the labels.",
         "applies to every fixed positive power $p$ of the labels, with error term "
         "$O(n^{p+1/2}\\sqrt{\\log n})$."),
    ):
        assert expected.count(before) == 1, before
        expected = expected.replace(before, after)
    assert " ".join(abstract(new).split()) == expected

    commands = r"^\\(?:newcommand|DeclareMathOperator)\{.*$"
    assert re.findall(commands, new, re.M) == re.findall(commands, old, re.M)
    assert r"\ref{s1-thm:square-lower}" in new
    assert r"\frac{434+4\sqrt2}{1587\pi}\ \le\ C_2\ <\ \CtwoUpper" in new

    for label in ("prop:cert-upper", "prop:lower"):
        pattern = rf"\\label\{{{label}\}}(.*?)\\end\{{proposition\}}"
        assert re.search(pattern, new, re.S)[1] == re.search(pattern, old, re.S)[1]

    # The acknowledgment names the AI tools and closes with the statement that
    # SIAM's policy on artificial intelligence (version 2.0, May 2026) asks for,
    # in the singular. The author approves this wording before submission.
    old_note = old.split(r"\section*{Acknowledgment}", 1)[1].split(r"\begin{thebibliography}", 1)[0]
    new_note = new.split(r"\section*{Acknowledgment}", 1)[1].split(r"\bibliographystyle{", 1)[0]
    old_note, new_note = " ".join(old_note.split()), " ".join(new_note.split())
    opening = "AI assistance was used for proof exploration"
    assert old_note.count(opening) == 1
    closing = "Responsibility for the mathematical statements and presentation rests with the author."
    assert old_note.count(closing) == 1 and old_note.endswith(closing)
    assert new_note == old_note.replace(
        opening, "AI tools (OpenAI ChatGPT and Codex; Anthropic Claude) were used for proof exploration"
    ).replace(closing, "The author assumes responsibility for all content.")
    assert AUTHOR_NOTE not in new


def test_supplement_mathematical_text():
    old = reviewed("supplement")
    new = read(SIDMA / "supplement.tex")
    assert sha256(old.encode()).hexdigest() == "ce376ae3521b172379c2a37f7a0905f8eff8b9591d44f423192c54acd56616b4"
    commands = r"^\\(?:newcommand|DeclareMathOperator)\{.*$"
    assert re.findall(commands, new, re.M) == re.findall(commands, old, re.M)
    # Final delivery (2026-12-01): the project name and a disclaimer addressed
    # to no reader of the journal leave the abstract and the first sentence.
    # No formula, statement or proof step changes.
    old_abstract = abstract(old)
    for before, after in (
        ("central-circle constant of\nRingmin. Three", "central-circle constant of\nconsecutive integer radii. Three"),
        ("This supplement reconstructs Proposition 7 of arXiv:2609.13630 and does\n"
         "not revise that manuscript or assert external scientific acceptance.",
         "The bound first appeared as Proposition 7 of the preprint arXiv:2609.13630."),
    ):
        assert old_abstract.count(before) == 1, before
        old_abstract = old_abstract.replace(before, after)
    assert abstract(new) == old_abstract + (
        "\nAn additional argument for square radii gives the lower bound\n"
        + r"$(434+4\sqrt2)/(1587\pi)$ for their cubic growth coefficient."
    )
    expected = scientific_body(old).replace(r"\texttt{check\_width\_optimum.py}", r"\path{check_width_optimum.py}", 1)
    opening = "The Ringmin problem places circles"
    assert expected.count(opening) == 1
    expected = expected.replace(opening, "The problem places circles")
    expected = expected.replace("These supporting files are included alongside\nthis source and PDF;",
                                "The companion " + r"\href{s1_support.zip}{\texttt{s1\_support.zip}}"
                                + " contains these\nsupporting files with the original source and PDF;")
    # Proof of Lemma SM5.1, reworded after the November 2026 proof check: the two
    # nearest grid points lie at distance exactly 1/(2n) from B. The frozen S1
    # source keeps the original sentence.
    strip = "No grid point is within $1/(2n)$ of $B$. Below this radius the set is\nempty."
    assert expected.count(strip) == 1
    expected = expected.replace(strip, "No grid point is at distance less than $1/(2n)$ from $B$. "
                                "Below this\nradius the set is empty.")
    assert scientific_body(new) == expected + "\n\n" + r"\input{sections/square_lower}"
    square = read(SIDMA / "sections/square_lower.tex")
    assert r"\begin{theorem}\label{thm:square-lower}" in square
    assert r"\ \ge\ \frac{434+4\sqrt2}{1587\pi}" in square
    assert r"\cite[(22)--(23)]{squared}" in square


def test_law_and_specializations_are_included():
    main = read(SIDMA / "main.tex")
    law = read(SIDMA / "sections/law.tex")
    words = read(SIDMA / "sections/words.tex")
    section_inputs = r"^\\input\{sections/([^}]+)\}\s*$"
    assert re.findall(section_inputs, main, re.M) == ["law", "words", "rate"]
    assert re.findall(section_inputs, words, re.M) == ["worked_lp_example"]
    assert (SIDMA / "sections/worked_lp_example.tex").is_file()
    assert law.index(r"\label{thm:profile-law}") < law.index(r"\label{eq:limit}")
    assert words.index(r"\label{thm:profile-words}") < words.index(r"\label{thm:lp}")


def test_rate_theorem_statement_and_its_arithmetic():
    # The rate theorem was accepted by the independent review of 2026-12-01
    # (ops/TASK-20261201__final_delivery/reviews/REVIEW_RATE.md). Pin the
    # statement, the ranges named in the proof and the imported labels, and
    # replay the exact arithmetic that the proof delegates to the checker.
    rate = read(SIDMA / "sections/rate.tex")
    main = read(SIDMA / "main.tex")
    law = read(SIDMA / "sections/law.tex")
    words = read(SIDMA / "sections/words.tex")
    assert r"-M\ \le\ b_n^Q-nE\ \le\ \tfrac52M\sqrt{n\log_2 n}." in rate
    assert r"$T=\lceil\lceil n/k\rceil k/r\rceil$" in rate
    assert r"b_n^Q\ \le\ Tr\Bigl(E+\frac Mk\Bigr)+\bigl(T+(k-1)\rho-1\bigr)M ." in rate
    assert r"\sum_Jm_J\le\frac{|d|}{r}+(k-1)\rho," in rate
    assert r"so that $\Rstar(n)=\CC n^2+O(n^{3/2}\sqrt{\log n})$." in rate
    for claim in (r"For $2\le n\le33$", r"For $34\le n<2^{11}$", r"$0\le\kappa\le\rho\le13$",
                  r"$2^{4\mathcal B^2}\le n^{25n}$", r"suppose first that $L\ge11$",
                  "their sum is below $2.44$", "exceeds $nE$ by at most"):
        assert rate.count(claim) == 1, claim
    flat = " ".join(rate.split())
    assert "not claimed to be sharp" in flat and "not the quantile function of a law" in flat
    for label in ("lem:closing", "eq:profile-squeeze", "lem:profile-copy", "eq:profile-change",
                  "thm:profile-law"):
        assert rf"\label{{{label}}}" in law and rf"\ref{{{label}}}" in rate.replace(r"\eqref", r"\ref")
    assert r"\label{cor:profile-powers}" in words and r"\ref{cor:profile-powers}" in rate
    assert r"Theorem~\ref{thm:rate}" in main
    assert "prescribes no rate in $n$" in main and "Even for the quantile grid" not in main
    assert "subleading\nterms remain open" not in main

    check = runpy.run_path(str(ASSETS.parent / "independent_check" / "p2_rate" / "check.py"))
    assert (check["RHO_MAX"], check["N_TRIVIAL"], check["N_ANALYTIC"]) == (13, 33, 2 ** 11)
    b_of, at_most, witness = check["b_of"], check["at_most"], check["witness"]
    assert b_of(3200, 4, 7) == 329          # k = 16, r = 128, T = 25
    assert check["t_of"](3200, 4, 7) == 25
    for n in (34, 35, 41, 100, 513, 1024, 2047):
        kappa, rho = witness(n)
        assert 0 <= kappa <= rho <= 13 and at_most(b_of(n, kappa, rho), n)
    assert at_most(32, 33) and not at_most(33, 34)
    assert witness(41, 2, 1) is None        # the constant 2 fails
    upper11, lower10 = check["f_bounds"]()
    assert upper11 < 2.44 < 2.5 < lower10


def test_figures_decimal_inputs_and_companion():
    assert read(SIDMA / "numbers.tex") == read(V4 / "numbers.tex")
    figures = sorted(p.name for p in (V4 / "figures").glob("*.pdf"))
    assert figures == ["finite_brackets.pdf", "line_geometry.pdf"]
    assert sorted(p.name for p in (SIDMA / "figures").iterdir()) == figures
    for name in figures:
        assert (SIDMA / "figures" / name).read_bytes() == (V4 / "figures" / name).read_bytes()
    with ZipFile(FROZEN) as original, ZipFile(SIDMA / "s1_support.zip") as companion:
        members = [n for n in original.namelist() if n.startswith("lower_supplement/")]
        assert len(members) == 13
        assert sorted(companion.namelist()) == sorted(members)
        for name in members:
            assert companion.read(name) == original.read(name)


def test_submission_metadata_and_bibliographies():
    main = read(SIDMA / "main.tex")
    supplement = read(SIDMA / "supplement.tex")
    shared = read(SIDMA / "shared.tex")
    assert r"\externaldocument[s1-][nocite]{supplement}" in main
    assert r"\externaldocument[article-][nocite]{main}" in supplement
    assert r"\ref{article-prop:lower}" in supplement
    assert r"\newsiamremark{remark}{Remark}" in shared
    for text in (main, supplement):
        assert r"\input{shared}" in text
        assert r"\bibliographystyle{siamplain}" in text
    assert r"\begin{keywords}" in main and r"\begin{MSCcodes}" in main
    assert "52C15, 52C26, 90C05, 05B40, 90C27\n" in main
    assert "\n\n" not in abstract(main)
    assert len(abstract(main).split()) <= 250
    assert main.count(AUTHOR_NOTE) == 0
    assert r"\funding{The author received no funding for this work.}" in shared
    assert "restricted to consecutive integer radii" in shared
    # Bibliography check of 2026-12-01 (ops/TASK-20261201__final_delivery/reviews/
    # P2_BIBCHECK.md): the Walters DOI is registered but its publisher page returns
    # 404, so the entry gives series and volume instead; Remark 6.2 quotes an Arb
    # enclosure and now cites Arb.
    # Eight references position the paper for readers of discrete optimization;
    # every clause that cites them was checked against the source
    # (reviews/P2_NEWREFS.md), and two proposed entries were left out because
    # the clause about them could not be confirmed in the primary texts.
    walters_doi = "10.1007/978-1-4612-5775-2"
    added = {
        "arb": "10.1109/TC.2017.2690633",
        "gilmoregomory": "10.1287/opre.9.6.849",
        "rheetalagrand": "10.1137/0218009",
        "fekete": "10.1007/BF01504345",
        "steele1981": "10.1214/aop/1176994411",
        "yukich": "10.1007/BFb0093472",
        "addis": "10.1016/j.orl.2007.03.001",
        "castillo": "10.1016/j.ejor.2007.01.054",
        "vallender": "10.1137/1118101",
    }
    cited = set()
    for name in ("main.tex", "sections/law.tex", "sections/words.tex", "sections/rate.tex",
                 "sections/worked_lp_example.tex"):
        for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", read(SIDMA / name)):
            cited.update(key.strip() for key in group.split(","))
    for name, bib in (("main", "references.bib"), ("supplement", "supplement-references.bib")):
        source = reviewed(name)
        entries = read(SIDMA / bib)
        keys = re.findall(r"\\bibitem\{([^}]+)\}", source)
        keys.append("squared")
        dois = re.findall(r"\\href\{https://doi.org/([^}]+)\}", source)
        if name == "main":
            keys.extend(added)
            dois.remove(walters_doi)
            dois.extend(added.values())
            assert cited == set(keys)
        assert "1d0a5dea10cd09783a9c0e2d54ede79b790cce2b" in entries
        assert sorted(keys) == sorted(re.findall(r"@\w+\{([^,]+),", entries))
        assert sorted(dois) == sorted(re.findall(r"doi = \{([^}]+)\}", entries))
        # A printed reader must be able to locate every self-archived source.
        assert r"\href" not in entries
        for url in re.findall(r"\\url\{([^}]+)\}", entries):
            assert url.startswith(("https://github.com/falker47/", "https://arxiv.org/")), url
    supplement_entries = read(SIDMA / "supplement-references.bib")
    assert supplement_entries.count("/blob/3beb8d70c5b3748d370a92855847bdf574e5a14f/research/") == 4
    assert "Ringmin asymptotic sequel" not in supplement_entries
    assert r"an enclosure computed" in main and r"with Arb~\cite{arb}" in main
    assert r"\url{https://github.com/falker47/ringmin} at tag" in main


RELEASE_TAG = "paper-ii-sidma-r3"


def test_repository_links_use_the_release_tag():
    # Squash merges keep branch commits off main, so a link pinned to one of them
    # can stop resolving. Each repository link names the release tag that will be
    # created on the merged commit, and each linked path must exist in this tree.
    link = r"https://github\.com/falker47/ringmin/(?:raw|tree|blob)/([^/}]+)/([^}]+)\}"
    links = [found for name in ("main.tex", "supplement.tex") for found in re.findall(link, read(SIDMA / name))]
    assert len(links) == 4
    for ref, path in links:
        assert ref == RELEASE_TAG
        assert (ASSETS.parent / path).exists(), path


def test_final_log_gate():
    check = runpy.run_path(str(SIDMA / "build.py"))["check_log"]
    clean = "Output written on main.pdf (10 pages, 300000 bytes).\n"
    assert check("main", clean + r"Overfull \hbox (1.0pt too wide)") == 10
    for diagnostic in (r"Overfull \hbox (1.001pt too wide)", r"Overfull \vbox (1.01pt too high)",
                       "LaTeX Warning: Citation 'paper' undefined", "There were undefined references.",
                       "Label(s) may have changed.", "Package xr Warning: No file supplement.aux"):
        with pytest.raises(RuntimeError):
            check("main", clean + diagnostic)
