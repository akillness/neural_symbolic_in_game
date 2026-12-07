# Building the TRACE-RPG author manuscript

This is an author review copy in IEEE Access format, **not** an accepted or published IEEE article. The date and DOI in the template are placeholders; do not cite them as publication metadata.

1. Get the official LaTeX template from the [IEEE Access submission guidelines](https://ieeeaccess.ieee.org/authors/submission-guidelines/). The build used the May 13, 2026 template. Its class, logos, support files and font programs are not redistributed in this source ZIP.
2. Extract the official template. Unzip **one** language source ZIP into the directory that contains `ieeeaccess.cls` (not its parent). Keep the support files next to `main.tex`. Use separate directories for English and Korean; both ZIPs use `main.tex` as their entry point.
3. Build with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` (pdfLaTeX and BibTeX; the Korean manuscript also requires ko.TeX). On Overleaf use the assembled directory as a project, select `main.tex` as the main document and pdfLaTeX as the compiler. Do not use the template's sample `access.tex`.

The ZIP includes all five manuscript sections, both bibliographies, five figures and the author portraits. The released PDFs can be read without installing any template files. Sources, evidence review, and checksums: [GitHub release](https://github.com/akillness/neural_symbolic_in_game/releases/tag/ieee-access-evidence-2026-12-04).
