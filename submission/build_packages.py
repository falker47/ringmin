"""Build the four delivery packages from the manuscripts in this checkout.

Run from the repository root of a checkout of the release tag:

    python submission/build_packages.py --output-dir <empty directory>

The script writes four folders under the output directory:

    p2_sidma/      SIDMA upload: review PDFs, supplementary files, LaTeX source
    arxiv_p2_v5/   arXiv replacement of 2609.13630: source tarball and preview
    p1_jogo/       JOGO upload: PDF and the flat LaTeX source archive
    arxiv_p1_v5/   arXiv replacement of 2607.28654: source tarball and preview

It needs pdflatex, bibtex and pdfinfo on the PATH. It reads only tracked
files of the two manuscript folders and writes nothing inside the
repository. The text files of each package (cover letter, form fields,
declarations) are tracked under submission/ and are not produced here.

The arXiv source of Paper II differs from the SIDMA source in three places,
all outside the mathematics: the class option `review` (line numbers) is
dropped; the external-document link to the supplement is removed; and the
two references to supplement theorems are printed with the numbers that the
linked build produces. The script checks that the standalone arXiv build
and the linked build without line numbers give the same extracted text.

submission/arxiv_p2_v4/ is the public version 4 of arXiv:2609.13630, built
at tag paper-ii-sidma-r2, and stays as uploaded; nothing here writes it.
At tag paper-ii-sidma-r3 only the SIDMA package was rebuilt, with
`--only p2-sidma`. From tag paper-ii-sidma-r4 on, p2_sidma/ and
arxiv_p2_v5/ are built together (`--only p2`) and carry the same article.
"""
import argparse
import gzip
import io
import json
import os
import re
import runpy
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SIDMA = ROOT / "paper_assets" / "journal_p2_sidma"
JOGO = ROOT / "paper_assets" / "journal_p1_jogo"
EPOCH = "1796083200"  # 2026-12-01T00:00:00Z, fixed for reproducible PDFs
LATEX = ["pdflatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
         "-file-line-error"]
BAD_LOG = re.compile(
    r"undefined (?:references|citations)|(?:Citation|Reference) [^\n]*undefined"
    r"|multiply[- ]defined|Rerun to get|may have changed|No file [^\n]*\.(?:aux|bbl)"
    r"|Missing character|Overfull \\[hv]box \((?:[2-9]|\d{2,})",
    re.IGNORECASE,
)
ARXIV_README = {
    "spec_version": 1,
    "texlive_version": "2025",
    "process": {"compiler": "pdflatex"},
}


def run(command, cwd):
    env = {**os.environ, "SOURCE_DATE_EPOCH": EPOCH, "FORCE_SOURCE_DATE": "1", "TZ": "UTC"}
    result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = result.stdout.decode("utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"{' '.join(command)} exited {result.returncode}\n{output[-4000:]}")
    return output


def latex(name, cwd, passes=3):
    for _ in range(passes):
        run([*LATEX, f"{name}.tex"], cwd)
    log = (cwd / f"{name}.log").read_text(encoding="latin1")
    problems = [line for line in log.splitlines() if BAD_LOG.search(line)]
    if problems:
        raise RuntimeError(f"{name}.log:\n" + "\n".join(problems))
    pages = re.search(rf"Output written on {name}\.pdf \((\d+) pages?", log)
    return int(pages[1])


def pdf_text(path):
    text = run(["pdftotext", "-layout", str(path), "-"], path.parent)
    return "".join(text.split())


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


TEXT_SUFFIXES = (".tex", ".bib", ".bbl", ".json", ".txt", ".html")


def lf(name, data):
    """Text members get LF line endings on every platform; binaries are untouched."""
    return data.replace(b"\r\n", b"\n") if name.endswith(TEXT_SUFFIXES) else data


def deterministic_tar_gz(target, members):
    """members: list of (archive name, bytes). Sorted, fixed metadata."""
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for name, data in sorted(members):
            data = lf(name, data)
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode = len(data), int(EPOCH), 0o644
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            archive.addfile(info, io.BytesIO(data))
    with open(target, "wb") as handle:
        with gzip.GzipFile(filename="", fileobj=handle, mode="wb", mtime=int(EPOCH)) as packed:
            packed.write(raw.getvalue())


def deterministic_zip(target, members):
    with ZipFile(target, "w") as archive:
        for name, data in sorted(members):
            archive.writestr(ZipInfo(name, (1980, 1, 1, 0, 0, 0)), lf(name, data), compress_type=ZIP_DEFLATED)


def stage_sidma(stage, review):
    """Copy the SIDMA sources and the SIAM class into `stage`."""
    build = runpy.run_path(str(SIDMA / "build.py"))
    with ZipFile(SIDMA / build["MACROS"]) as distribution:
        for name in ("siamart251216.cls", "siamplain.bst"):
            (stage / name).write_bytes(distribution.read(name))
    for name in ("main.tex", "supplement.tex", "shared.tex", "numbers.tex",
                 "references.bib", "supplement-references.bib"):
        text = (SIDMA / name).read_text(encoding="utf-8")
        if not review and name in ("main.tex", "supplement.tex"):
            assert text.count(r"\documentclass[review,") == 1, name
            text = text.replace(r"\documentclass[review,", r"\documentclass[", 1)
        write_text(stage / name, text)
    shutil.copytree(SIDMA / "sections", stage / "sections")
    (stage / "figures").mkdir()
    for name in build["FIGURES"]:
        shutil.copyfile(SIDMA / "figures" / name, stage / "figures" / name)


def build_sidma_pair(stage):
    """Three rounds over both documents, BibTeX after the first round."""
    pages = {}
    for round_number in range(1, 4):
        for name in ("main", "supplement"):
            run([*LATEX, f"{name}.tex"], stage)
        if round_number == 1:
            for name in ("main", "supplement"):
                run(["bibtex", name], stage)
    for name in ("main", "supplement"):
        pages[name] = latex(name, stage, passes=1)
    return pages


def source_members(stage, names):
    return [(name, (stage / name).read_bytes()) for name in names]


def package_p2(out, arxiv=True):
    report = {}
    # SIDMA: review PDFs (line numbers), supplementary files, LaTeX source.
    with tempfile.TemporaryDirectory(prefix="ringmin-p2-review-") as folder:
        stage = Path(folder)
        stage_sidma(stage, review=True)
        report["p2_sidma_pages"] = build_sidma_pair(stage)
        target = out / "p2_sidma"
        target.mkdir(parents=True)
        for name in ("main.pdf", "supplement.pdf"):
            shutil.copyfile(stage / name, target / name)
        for name in ("s1_support.zip", "SMindex.html"):
            (target / name).write_bytes(lf(name, (SIDMA / name).read_bytes()))
        names = ["main.tex", "supplement.tex", "shared.tex", "numbers.tex", "references.bib",
                 "supplement-references.bib", "main.bbl", "supplement.bbl",
                 "siamart251216.cls", "siamplain.bst"]
        names += sorted(f"sections/{p.name}" for p in (stage / "sections").iterdir())
        names += sorted(f"figures/{p.name}" for p in (stage / "figures").iterdir())
        deterministic_zip(target / "latex_source.zip", source_members(stage, names))
        shutil.copytree(stage / "figures", target / "figures")
    if not arxiv:
        return report

    # arXiv: no line numbers; main.tex compiles alone; supplement as ancillary PDF.
    with tempfile.TemporaryDirectory(prefix="ringmin-p2-arxiv-") as folder:
        stage = Path(folder)
        stage_sidma(stage, review=False)
        report["arxiv_p2_pages"] = build_sidma_pair(stage)
        linked_text = pdf_text(stage / "main.pdf")
        aux = (stage / "supplement.aux").read_text(encoding="latin1")
        main = (stage / "main.tex").read_text(encoding="utf-8")
        link = r"\externaldocument[s1-][nocite]{supplement}" + "\n"
        assert main.count(link) == 1
        main = main.replace(link, "")
        labels = sorted(set(re.findall(r"\\ref\{s1-([^}]+)\}", main)))
        assert labels == ["thm:main", "thm:square-lower"], labels
        for label in labels:
            number = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{([^}]*)\}", aux)[1]
            main = main.replace(r"\ref{s1-" + label + "}", number)
            report[f"arxiv_p2_{label}"] = number
        assert "s1-" not in main
        target = out / "arxiv_p2_v5"
        with tempfile.TemporaryDirectory(prefix="ringmin-p2-arxiv-src-") as source_folder:
            src = Path(source_folder)
            write_text(src / "main.tex", main)
            # arXiv compiles from main.bbl and does not run BibTeX: no .bib, no .bst.
            for name in ("shared.tex", "numbers.tex", "main.bbl", "siamart251216.cls"):
                shutil.copyfile(stage / name, src / name)
            shutil.copytree(stage / "sections", src / "sections")
            # Only the supplement inputs this file; its PDF is an ancillary file.
            (src / "sections" / "square_lower.tex").unlink()
            assert "square_lower" not in main
            shutil.copytree(stage / "figures", src / "figures")
            (src / "anc").mkdir()
            shutil.copyfile(stage / "supplement.pdf", src / "anc" / "supplement.pdf")
            shutil.copyfile(SIDMA / "s1_support.zip", src / "anc" / "s1_support.zip")
            write_text(src / "anc" / "README.txt", ANC_README_P2)
            listing = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())
            sources = [{"usage": "toplevel", "filename": "main.tex"}]
            sources += [{"usage": "ignore", "filename": name} for name in listing if name.startswith("anc/")]
            write_text(src / "00README.json", json.dumps({"sources": sources, **ARXIV_README}, indent=3) + "\n")
            listing = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())
            target.mkdir(parents=True)
            deterministic_tar_gz(target / "arxiv_p2_v5_source.tar.gz", source_members(src, listing))
        # Compile exactly what the tarball holds, in an empty directory.
        with tempfile.TemporaryDirectory(prefix="ringmin-p2-arxiv-check-") as check_folder:
            check = Path(check_folder)
            with tarfile.open(target / "arxiv_p2_v5_source.tar.gz") as archive:
                archive.extractall(check, filter="data")
            report["arxiv_p2_standalone_pages"] = latex("main", check)
            assert pdf_text(check / "main.pdf") == linked_text, "arXiv build differs from the linked build"
            shutil.copyfile(check / "main.pdf", target / "main.pdf")
        shutil.copyfile(stage / "supplement.pdf", target / "supplement.pdf")
    return report


ANC_README_P2 = """Ancillary files for "The minimum central circle for prescribed radius profiles".

supplement.pdf   Supplementary materials: complete proofs of the lower bound for
                 consecutive integer radii (Theorem SM1.1) and of the lower bound
                 for square radii.
s1_support.zip   Arithmetic scripts, certificate and manifest for the lower bound.
                 Extract it and run `python -I -S verify.py` in lower_supplement/.

The line certificates, the word-LP example and the rate check named in the
section "Data and code availability" are in the repository
https://github.com/falker47/ringmin at tag paper-ii-sidma-r4.
"""


def package_p1(out):
    report = {}
    build = runpy.run_path(str(JOGO / "build.py"))
    target = out / "p1_jogo"
    target.mkdir(parents=True)
    build["build"](target / "main.pdf", target / "latex_source.zip")
    for index in range(1, 7):
        shutil.copyfile(JOGO / f"Fig{index}.pdf", target / f"Fig{index}.pdf")
    with ZipFile(target / "latex_source.zip") as archive:
        everything = [(name, archive.read(name)) for name in archive.namelist()]
    # Same members, LF line endings in the text files on every platform.
    deterministic_zip(target / "latex_source.zip", everything)
    # arXiv compiles the same flat source from main.bbl and does not run
    # BibTeX, so its tarball leaves out the PDF, the .bib and the .bst.
    unused = ("main.pdf", "references.bib", "sn-mathphys-num.bst")
    members = [(name, data) for name, data in everything if name not in unused]
    names = sorted(name for name, _ in members)
    sources = [{"usage": "toplevel", "filename": "main.tex"}]
    readme = json.dumps({"sources": sources, **ARXIV_README}, indent=3) + "\n"
    target = out / "arxiv_p1_v5"
    target.mkdir(parents=True)
    deterministic_tar_gz(target / "arxiv_p1_v5_source.tar.gz",
                         members + [("00README.json", readme.encode("utf-8"))])
    with tempfile.TemporaryDirectory(prefix="ringmin-p1-arxiv-check-") as check_folder:
        check = Path(check_folder)
        with tarfile.open(target / "arxiv_p1_v5_source.tar.gz") as archive:
            archive.extractall(check, filter="data")
        assert sorted(p.name for p in check.iterdir()) == sorted(names + ["00README.json"])
        report["arxiv_p1_standalone_pages"] = latex("main", check)
        assert pdf_text(check / "main.pdf") == pdf_text(out / "p1_jogo" / "main.pdf"), \
            "arXiv build differs from the JOGO build"
        shutil.copyfile(check / "main.pdf", target / "main.pdf")
    info = run(["pdfinfo", str(out / "p1_jogo" / "main.pdf")], out)
    report["p1_jogo_pages"] = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--only", choices=("p1", "p2", "p2-sidma"))
    arguments = parser.parse_args()
    destination = arguments.output_dir.resolve()
    if destination.exists() and any(destination.iterdir()):
        raise SystemExit(f"{destination} is not empty")
    destination.mkdir(parents=True, exist_ok=True)
    summary = {}
    if arguments.only != "p1":
        summary.update(package_p2(destination, arxiv=arguments.only != "p2-sidma"))
    if arguments.only not in ("p2", "p2-sidma"):
        summary.update(package_p1(destination))
    print(json.dumps(summary, indent=2, sort_keys=True))
