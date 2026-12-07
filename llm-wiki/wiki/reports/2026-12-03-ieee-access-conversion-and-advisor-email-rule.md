# IEEE Access Conversion, Verified Author Profiles, Overleaf Release, and Advisor Email Rule (2026-12-03 / Updated 2026-12-04)

## Status Classification

- **IEEE Access LaTeX build, EN↔KO structural parity, standalone Overleaf ZIP cold compiles (`14p`/`13p`), Overleaf cloud compile (`Errors0`, EN `14p` / KO `13p`), and Gmail draft persistence:** `verified-primary`
- **Author profile metadata & photos (`photo_jeong.jpg`, `photo_seo.jpg`, `photo_choi.jpg`, `photo_kang.jpg`):** `verified-primary` (Prof. Shinjin Kang & Prof. Beom-Joo Seo grounded against official `husg.net`, `myeglab.com`, IEEE Xplore Author Profiles, IEEE published portraits, and Crossref/ORCID records; Prof. Jongin Choi grounded against official SWU Faculty `swu.ac.kr/swu/898/subview.do`, FunTech Lab `funtechlab.netlify.app`, KSII TIIS 2019/2023 bios, IASC 2022, IEEE CSCI 2021, and JMIR Pediatrics 2025 Crossref/ORCID `0000-0001-5273-6421`; first author Jangyoung Jeong grounded against primary local CV/health-insurance/employment records, prior IEEE papers `RAAI 2024`/`AegisQA 2026`, ORCID registry `0009-0005-8700-282X`, and portrait `정장영-1.jpg` -> `896x1120` 300 DPI JPEG)
- **Human-rater cohorts (`TR01--TR06`, $N=0$) and prospective pilot (`prospective-pilot-20261103`, `0/180`):** `TODO-RESULT` / explicitly quarantined (never promoted or pooled)
- **Jev local advisory checks (`qev-0.8b-text-Q8_0`, profile `jeopi`):** non-scientific operational advisory only

## Summary

Following advisor feedback from Prof. Shinjin Kang on the 2026-12-02 FDG review email, the TRACE-RPG manuscript was converted into the official May 2026 **IEEE Access** format (`neuro-symbolic-interactive-game-research-2026/paper/latex/venues/ieee-access/`), updated with primary-source-verified profiles, ORCIDs, and uncropped `IEEEbiography` portraits for all four authors (Jangyoung Jeong, Prof. Beom-Joo Seo, Prof. Jongin Choi, and Prof. Shinjin Kang), synced as standalone EN/KO projects on Overleaf (preserving historical FDG and unified `TRACE-RPG-2026` projects), and mirrored in an unsent concise Gmail draft (`tiakillness38@gmail.com`).

## Durable Communication Rule: Concise Advisor Emails

Recorded per advisor feedback on `neuro-symbolic-interactive-game-research-2026/docs/reviews/2026-12-02-fdg-prof-kang-review-email.md`:

- Keep advisor and co-author emails strictly concise (~10–15 lines): greeting, 1-sentence update summary, direct non-login Overleaf share links, 2–3 core change bullets, and a brief review request.
- Omit exhaustive metric dumps, internal QA checklists, and long disclaimers from email bodies; keep those in the manuscript and repository review records (`neuro-symbolic-interactive-game-research-2026/docs/reviews/`).

## Quest-secret revision: IEEE Access review copies

- **Verified scope:** the two existing IEEE Access Overleaf projects and their local review bundles. Each project’s saved `main.tex` and five section files matched the standalone ZIP after reopening. Text extracted from both downloaded Overleaf PDFs contained the revised abstract, including the declared-action limitation.
- **Reading the result:** the same quest-secret question before and after a milestone is a design example, not a pair of logged turns. E1 compared the same 416 proposals per condition: schema validation allowed 260 rule-violating state changes; semantic validation allowed none and retained all 156 valid proposals. This does not imply that free dialogue cannot reveal the secret. The 128 repairs are reported in the body. P16B separately replayed 21 recorded episodes in Godot without querying the model again.
- **Current artifacts:** EN: 14 pages, 2,556,809 B ZIP, 2,049,796 B local PDF; KO: 13 pages, 2,560,642 B ZIP, 7,521,796 B local PDF. The original project and viewer links below are unchanged.
- **Open outside this review copy:** the repository-wide table/source check still fails on the separate `paper/latex/en` and `paper/latex/ko` manuscripts and their supplements. The Access sync is not journal submission or a project-wide release sign-off.

## Verified Deliverables & Grounding — profile-conversion baseline

- **Manuscript sources:** `neuro-symbolic-interactive-game-research-2026/paper/latex/venues/ieee-access/main.tex` (EN, 14 pages, `2,050,222` B PDF) and `main_ko.tex` (KO, 13 pages, `\DeclareRobustCommand{\textbf}[1]{{\bfseries #1}}` compatibility with `kotex`, `7,509,538` B PDF), registered in `paper/latex/venues/Makefile`.
- **Standalone Overleaf release bundles (`neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-12-03-ieee-access-overleaf/`):**
  - `TRACE-RPG-IEEE-Access-EN.zip` (`2,556,785` B) & `TRACE-RPG-IEEE-Access-EN.pdf` (`2,050,222` B): isolated `/tmp` cold `latexmk` compile passed (`14` pages, `type3=0`, all 4 uncropped author JPEG portraits embedded across pp.13–14).
  - `TRACE-RPG-IEEE-Access-KO.zip` (`2,560,506` B) & `TRACE-RPG-IEEE-Access-KO.pdf` (`7,509,538` B): isolated `/tmp` cold `latexmk` compile passed (`13` pages, `type3=0`, all 4 uncropped author JPEG portraits embedded across pp.12–13).
- **Live Overleaf projects (cloud `pdfLaTeX` verified after 4-author `IEEEbiography` portrait, ORCID, email, bio, and section sync + reload):**
  - `TRACE-RPG: IEEE Access (EN)` (`6b11267bf463398f6eca341f`): `Errors0`, `14` pages, `photo_jeong.jpg` (`896x1120`), `photo_seo.jpg` (`300x375`), `photo_choi.jpg` (`300x375`), `photo_kang.jpg` (`896x1120`) verified in editor and rendered across pp.13–14 with both affiliations (`Hongik University`, `Seoul Women's University`) and all 4 ORCIDs; read-only share link `https://www.overleaf.com/project/6b11267bf463398f6eca341f/share#cceb40037e913e93d5cf7b5bb8e1317f7829587acc99429f`.
  - `TRACE-RPG: IEEE Access (KO)` (`6b1126a8f6174f5515f1b5a8`): `Errors0`, `13` pages, all 4 author photos, both affiliations, ORCIDs, and bios persisted after reload and rendered across pp.12–13; read-only share link `https://www.overleaf.com/project/6b1126a8f6174f5515f1b5a8/share#70aaafe0742b37e6cd3e443ec61d5902db59f81b1ccce058`.
- **Verified Author Sources:**
  - First author Jangyoung Jeong (`photo_jeong.jpg`, `221,214` B, `896x1120` 300 DPI JPEG cropped 4:5 from `정장영-1.jpg`): B.S. (2014) and M.S. (2016) in Game Engineering, Hongik University; Ph.D. student, School of Games, Hongik University, Sejong; Com2uS (2016–2018); NCSOFT (2018–2024); SK Intelix (2025, AI Manager, SmartHome Tech); Supercent (2025–2026, AI Product Developer, verified against `건강보험자격득실확인서_정장영_2026-11-23.pdf`, `슈퍼센트_재직증명서_정장영_2026-09-07.pdf`, and `resume_en_2026.html`); public email `akillness38@gmail.com` and ORCID `0009-0005-8700-282X` (verified via ORCID registry + prior IEEE papers `RAAI 2024`, `AegisQA 2026` `Access-SSP-2026-09986`/`ToG-2026-0114`, and user `akillness38@gmail.com` inbox).
  - `https://www.husg.net/people/professor/` and `https://www.husg.net/husg/graduate-school/` (School of Games, Hongik University, Sejong 30016, Republic of Korea)
  - `https://ieeexplore.ieee.org/author/37066088300` (Prof. Beom-Joo Seo, ORCID `0000-0003-1398-8516`: B.S. 1994 & M.S. 1996 Computer Engineering, Seoul National University; Ph.D. 2008 CS, University of Southern California; former Senior Research Fellow, School of Computing, NUS; Professor, School of Games, Hongik University; mmlab). Portrait `photo_seo.jpg` (`72,037` B, `300x375` 300 DPI RGB JPEG) sourced from official *IEEE Transactions on Games* 2024 (`10.1109/tg.2024.3368017`) portrait (`seo-3368017-small.gif`).
  - `https://www.swu.ac.kr/swu/898/subview.do` and `https://funtechlab.netlify.app/` (Prof. Jongin Choi, ORCID `0000-0001-5273-6421` verified via Crossref/JMIR `10.2196/66617`: B.S. and M.S. degrees and Ph.D. 2016 in Computer Science, Korea University; Lead Client Programmer at Nexon Korea; Lead Animation Programmer at NCSOFT; former Professor of Game Contents at Youngsan University; Associate Professor, Department of Digital Media, Seoul Women's University, Seoul 01797; `funtech@swu.ac.kr`, verified via KSII TIIS 2019/2023 bios and IASC 2022). Portrait `photo_choi.jpg` (`31,496` B, `300x375` 300 DPI RGB JPEG) cropped cleanly (`y=0..225`) from SWU official faculty photo (`getPrsnImage&imgName=215038.jpg`, `180x240`).
  - `https://www.myeglab.com/?page_id=1319` and `https://ieeexplore.ieee.org/author/37085779542` (Prof. Shinjin Kang, ORCID `0000-0002-3839-5947`: B.S. Life Sciences 2001, M.S. 2003 & Ph.D. 2011 CS, Korea University; SCEK 2003–2006; NCSoft 2006–2008; Visiting Prof. MSU 2017–2018; Professor, School of Games, Hongik University 2008–present; EGLAB). Portrait `photo_kang.jpg` (`325,651` B, `896x1120` 300 DPI RGB JPEG) cropped cleanly (`y=100..1380`) from EGLAB master (`myeglab.com/wp-content/uploads/2025/10/sj2.png`, `1024x1536`, high-res master of IEEE Access 2026 `kang-3712365-small.gif`).
- **Gmail Draft & Review Record:** Synchronized unsent draft in `tiakillness38@gmail.com` (`#drafts`, recipient `directx@hongik.ac.kr`, reflecting EN `14p` / KO `13p`, 4-author bios/affiliations, ORCIDs, and uncropped portraits) and mirrored in `neuro-symbolic-interactive-game-research-2026/docs/reviews/2026-12-03-ieee-access-prof-kang-followup-email.md`.

## Linked Project Ledgers

- Source ledger & claim ledger: `neuro-symbolic-interactive-game-research-2026/research/` (`DATASHEET_v6.md`, `research/green-supplements/*.json`, `research/claim-ledger*`, `research/source-ledger*`)
- Prior venue sync baseline: [[wiki/reports/2026-11-22-final-venue-review-and-overleaf-sync]]
