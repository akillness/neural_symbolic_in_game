"""Write reproducible author-source ZIPs to the supplied directory (no IEEE template)."""

import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

VENUE = Path(__file__).resolve().parent
LATEX = VENUE.parents[1]


def _extract_cited_keys(tex_sources: list[str]) -> set[str]:
    """Return all citation and IEEEtran BST-control keys used across TeX inputs."""
    cited: set[str] = set()
    cite_re = re.compile(r"\\(?:cite[a-zA-Z]*\*?(?:\[[^\]]*\])*|bstctlcite)\{([^}]+)\}")
    for source in tex_sources:
        uncommented = re.sub(r"(?<!\\)%.*", "", source)
        for match in cite_re.finditer(uncommented):
            for key in match.group(1).split(","):
                stripped = key.strip()
                if stripped:
                    cited.add(stripped)
    return cited


def _filter_bib(bib_text: str, cited_keys: set[str]) -> tuple[bytes, set[str]]:
    """Keep only cited BibTeX entries (and leading comment block) using balanced braces."""
    entry_start = re.compile(r"(?m)^@(\w+)\s*\{\s*([^,\s]+)\s*,")
    matches = list(entry_start.finditer(bib_text))
    kept_chunks: list[str] = []
    kept_keys: set[str] = set()
    if matches:
        header = bib_text[: matches[0].start()].strip()
        if header:
            kept_chunks.append(header)
    for idx, match in enumerate(matches):
        key = match.group(2)
        brace_open = bib_text.find("{", match.start())
        depth = 0
        pos = brace_open
        while pos < len(bib_text):
            ch = bib_text[pos]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    pos += 1
                    break
            pos += 1
        next_start = matches[idx + 1].start() if idx + 1 < len(matches) else len(bib_text)
        end = min(pos, next_start)
        if key in cited_keys:
            kept_chunks.append(bib_text[match.start() : end].strip())
            kept_keys.add(key)
    rendered = ("\n\n".join(kept_chunks) + "\n") if kept_chunks else ""
    return rendered.encode("utf-8"), kept_keys


def build(language: str, destination: Path) -> Path:
    entry = "main.tex" if language == "en" else "main_ko.tex"
    main = (VENUE / entry).read_text(encoding="utf-8")
    for old, new in [
        (r"\graphicspath{{./}{./figures/}{../../figures/}}", r"\graphicspath{{./}{./figures/}}"),
        (
            r"\bibliography{../../references,../_shared/venue_extra}",
            r"\bibliography{references,venue_extra}",
        ),
    ]:
        if main.count(old) != 1:
            raise ValueError(f"{entry}: expected exactly one {old}")
        main = main.replace(old, new)
    section_texts: dict[str, str] = {}
    for stem in re.findall(r"\\input\{(sections/" + language + r"/[\w-]+)\}", main):
        name = f"{stem}.tex"
        section_texts[name] = (VENUE / name).read_text(encoding="utf-8")
    cited_keys = _extract_cited_keys([main, *section_texts.values()])
    refs_bytes, refs_keys = _filter_bib(
        (LATEX / "references.bib").read_text(encoding="utf-8"),
        cited_keys,
    )
    extra_bytes, extra_keys = _filter_bib(
        (VENUE.parent / "_shared/venue_extra.bib").read_text(encoding="utf-8"),
        cited_keys,
    )
    missing_keys = cited_keys - (refs_keys | extra_keys)
    if missing_keys:
        raise ValueError(f"{entry}: missing BibTeX entries for {sorted(missing_keys)}")
    latexmkrc = (
        b"$pdf_mode = 1;\n"
        b"$bibtex_use = 1;\n"
        b"$max_repeat = 4;\n"
        b"my $pass_count = 0;\n"
        b"$pdflatex = 'internal fast_pdflatex %B %O %S';\n"
        b"sub fast_pdflatex {\n"
        b"    my ($base, @args) = @_;\n"
        b"    $pass_count++;\n"
        b"    my $ad = $aux_dir1 || '.';\n"
        b"    my $od = $out_dir1 || '.';\n"
        b'    my $has_bbl = (-e "$base.bbl" || -e "$ad/$base.bbl");\n'
        b'    my $has_pdf = (-e "$base.pdf" || -e "$od/$base.pdf");\n'
        b"    my @cmd = ('pdflatex');\n"
        b"    if (!$has_bbl || ($pass_count == 2 && !$has_pdf)) {\n"
        b"        push @cmd, '-draftmode';\n"
        b"    }\n"
        b"    push @cmd, @args;\n"
        b"    my $rc = system(@cmd);\n"
        b"    return $rc >> 8;\n"
        b"}\n"
    )
    files = {
        "main.tex": main.encode("utf-8"),
        "references.bib": refs_bytes,
        "venue_extra.bib": extra_bytes,
        "latexmkrc": latexmkrc,
        "README.md": (VENUE / "SOURCE-ZIP.md").read_bytes(),
    }
    for name, text in section_texts.items():
        files[name] = text.encode("utf-8")
    # Ship manuscript inputs only. Never glob a local IEEE template or build directory.
    for name in ("photo_jeong.jpg", "photo_seo.jpg", "photo_choi.jpg", "photo_kang.jpg"):
        files[name] = (VENUE / name).read_bytes()
    for fig in (
        "fig_teaser_boundary.pdf",
        "fig_kr_scaling_cliff.pdf",
        "fig_p15_safety_tradeoff.pdf",
    ):
        name = f"figures/{fig}"
        files[name] = (VENUE / name).read_bytes()
    for stem in (
        "fig_architecture",
        "fig_e1_boundary_design",
        "fig_engine_cutscenes",
        "fig_ontology_graph",
    ):
        name = f"figures/{stem}.pdf"
        files[name] = (LATEX / name).read_bytes()

    destination.mkdir(parents=True, exist_ok=True)
    output = destination / f"TRACE-RPG-IEEE-Access-{language.upper()}.zip"
    with ZipFile(output, "w") as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    for language in ("en", "ko"):
        print(build(language, args.destination))
