# TRACE-RPG · IEEE Access author manuscript

[English source](main.tex) · [English PDF](main.pdf) · [국문 원고](main_ko.tex) · [국문 PDF](main_ko.pdf) · [versioned release](https://github.com/akillness/neural_symbolic_in_game/releases/tag/ieee-access-evidence-2026-12-04)

These are venue-formatted **author review copies**, not an IEEE publication. The DOI and dates in the template are placeholders. The full working manuscripts are maintained separately in [English](../../en/main.tex) and [Korean](../../ko/main.tex). The question-to-evidence table is on p. 7 (EN) / p. 6 (KO); see the [evidence review](../../../../docs/reviews/ieee-access-research-direction-and-evidence.ko.md) and [editable diagram](../../../../docs/figures/evidence-tables-anatomy.drawio).

## Build and distribution

- **Read:** the [release directory](../../../../_workspace/current/qa/releases/2026-12-03-ieee-access-overleaf/) contains the two Overleaf-compiled PDFs, the per-language author-source ZIPs and `SHA256SUMS`. In that directory, run `shasum -a 256 -c SHA256SUMS` (or `sha256sum -c SHA256SUMS`).
- **Build from a ZIP:** follow [the instructions included with each ZIP](SOURCE-ZIP.md). Use the official IEEE Access LaTeX template; its third-party font programs and other template assets are **not** bundled. The template archive used for the verification build was `ACCESS_latex_template_20260513.zip`, SHA-256 `60c7efc9db8ac9e8bdb31c550ad4e03cb6f258a878ececc0bc690b6203e45a67`.
- **Build from the checkout:** place the official template support files alongside `main.tex`, retaining this repository’s manuscript files, then run `make -C .. ieee-access` from this directory. Both languages use pdfLaTeX + BibTeX; Korean needs ko.TeX. The other venues’ default builds do not require this template.
- **Recreate both author-source ZIPs:** run `python3 package_sources.py /path/to/output` here. Each archive has its own `main.tex`, with figure and bibliography paths made local to that archive. ZIP timestamps and member order are fixed. A local TeX build can differ in PDF metadata and font embedding; compare page count, citations and extracted text to the released review copies rather than expecting binary-identical rebuilds.
