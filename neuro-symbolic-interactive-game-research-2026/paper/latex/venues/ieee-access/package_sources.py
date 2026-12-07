"""Write reproducible author-source ZIPs to the supplied directory (no IEEE template)."""

import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

VENUE = Path(__file__).resolve().parent
LATEX = VENUE.parents[1]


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
    files = {
        "main.tex": main.encode("utf-8"),
        "references.bib": (LATEX / "references.bib").read_bytes(),
        "venue_extra.bib": (VENUE.parent / "_shared/venue_extra.bib").read_bytes(),
        "latexmkrc": b"$pdf_mode = 1;\n$bibtex_use = 2;\n",
        "README.md": (VENUE / "SOURCE-ZIP.md").read_bytes(),
    }
    for stem in re.findall(r"\\input\{(sections/" + language + r"/[\w-]+)\}", main):
        name = f"{stem}.tex"
        files[name] = (VENUE / name).read_bytes()
    # Ship manuscript inputs only. Never glob a local IEEE template or build directory.
    for name in ("photo_jeong.jpg", "photo_seo.jpg", "photo_choi.jpg", "photo_kang.jpg"):
        files[name] = (VENUE / name).read_bytes()
    files["figures/fig_teaser_boundary.pdf"] = (VENUE / "figures/fig_teaser_boundary.pdf").read_bytes()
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
