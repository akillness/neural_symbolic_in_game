# TRACE-RPG-2026 — Multi-Venue Overleaf Submission Workspace (6 GREEN Venues)

All **6 acceptance-ready (`GREEN`)** venue manuscripts are organized by venue folder with aligned English (`main_en.tex`), Double-Blind Anonymous English (`main_anon.tex`), and Korean Companion (`main_ko.tex`) sources.

## Compiler Setting (Overleaf Menu -> Settings)
- **Compiler**: **`pdfLaTeX`** (single compiler builds all 18 targets — EN, Anon, and KO via `kotex` — cleanly with 0 errors, 0 Type3 fonts, and 0 overfull hboxes; `XeLaTeX` also works for non-`acmart` venues).
- **Main document**: select any `<venue>/main_en.tex`, `<venue>/main_anon.tex`, or `<venue>/main_ko.tex`.

## Included Acceptable (`GREEN`) Venue Folders
| Folder | Venue | EN (`main_en.tex`) | Anon (`main_anon.tex`) | KO (`main_ko.tex`) | Status |
|---|---|---|---|---|---|
| `aiide/` | AAAI AIIDE (`aaai2026`, 7p body + refs) | `aiide/main_en.tex` | `aiide/main_anon.tex` | `aiide/main_ko.tex` | GREEN |
| `ieee-cog/` | IEEE CoG (`IEEEtran` conf, <=8p) | `ieee-cog/main_en.tex` | `ieee-cog/main_anon.tex` | `ieee-cog/main_ko.tex` | GREEN |
| `fdg/` | ACM FDG (`acmart sigconf`, 7-10p) | `fdg/main_en.tex` | `fdg/main_anon.tex` | `fdg/main_ko.tex` | GREEN |
| `aamas/` | AAMAS (`acmart sigconf`, <=8p body + refs) | `aamas/main_en.tex` | `aamas/main_anon.tex` | `aamas/main_ko.tex` | GREEN |
| `elsevier-kbs-ec/` | Elsevier Knowledge-Based Systems (`elsarticle` 5p) | `elsevier-kbs-ec/main_en.tex` | `elsevier-kbs-ec/main_anon.tex` | `elsevier-kbs-ec/main_ko.tex` | GREEN |
| `ieee-tog/` | IEEE Transactions on Games (`IEEEtran` journal) | `ieee-tog/main_en.tex` | `ieee-tog/main_anon.tex` | `ieee-tog/main_ko.tex` | GREEN |

## Excluded Venue (`YELLOW` Hold)
- `neurips-db` (NeurIPS Datasets & Benchmarks) is intentionally **excluded** (`YELLOW_TECHNICAL_READY_HUMAN_GOLD_OPEN`): while technically compiled and packaged, human gold labels (`TR01--TR06`, `N=0`, `AWAITING_HUMAN_RATERS`) and multi-vendor API traces remain open.

## Shared Directories
- `_shared/`: venue-shared EN/KO section modules, macros, and `venue_extra.bib`
- `figures/`: shared vector PDF figures
- `references.bib`: shared primary bibliography
- `latexmkrc`: root search-path configuration (`TEXINPUTS`/`BIBINPUTS`/`BSTINPUTS`)
