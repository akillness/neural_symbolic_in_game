# Final Publication-Acceptance Venue Review & Unified Overleaf Sync (2026-11-22)

- **Date:** 2026-11-22
- **Evidence level:** `verified-primary` (source-checked against ground-truth JSON/scripts, local LaTeX/PDF audits, pytest/ruff, and live Overleaf cloud compilation)
- **Authoritative sources:** `neuro-symbolic-interactive-game-research-2026/paper/latex/venues/`, `neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-22-overleaf-unified-venues/`, `neuro-symbolic-interactive-game-research-2026/research/`
- **Overleaf project:** `TRACE-RPG-2026` (`https://www.overleaf.com/project/6af855f44236f200e4801bd3`, account `akillness38@gmail.com`, Free Plan, compiler `pdfLaTeX`, `58` project entities)

## 1. Venue Acceptance Gate (Zero-Inflation Verdict)

| Venue | Decision | Local Builds (`main` / `main_anon` / `main_ko`) | Live Overleaf Cloud (`pdflatex`) | Key Scope / Hold Rationale |
|---|---|---|---|---|
| `aiide` | **GREEN (INCLUDE)** | `8p` / `8p` / `7p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `4.94s`, `main_ko` `4.42s`, `main_anon` `2.36s` (`success`) | AAAI 2026 format (`\small` caption-below tables); compact systems/verification scope |
| `ieee-cog` | **GREEN (INCLUDE)** | `7p` / `7p` / `6p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `6.61s`, `main_ko` `5.01s` (`success`) | IEEE conference format (`\footnotesize` caption-above tables); compact systems scope |
| `fdg` | **GREEN (INCLUDE)** | `9p` / `9p` / `8p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `7.43s`, `main_ko` `7.04s` (`success`) | ACM SIGCONF review format; Phase-2 Godot 4.7.1 & multihop shielding scope |
| `aamas` | **GREEN (INCLUDE)** | `7p` / `7p` / `6p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `7.47s`, `main_ko` `7.00s` (`success`) | ACM SIGCONF MAS scope; Phase-5 attested Claude 5.5 closed-loop MAS (`P15`–`P17`) |
| `elsevier-kbs-ec` | **GREEN (INCLUDE)** | `12p` / `12p` / `11p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `6.57s`, `main_ko` `6.01s` (`success`) | Elsevier 5p journal; Formal KR (`P18`: Clingo/Z3/OWL 2 RL), Godot (`P19`), P20; EN Highlights all `<=67/85` chars; blinded CRediT/backmatter |
| `ieee-tog` | **GREEN (INCLUDE)** | `9p` / `9p` / `8p` (`0` err, `0` t3, `0` ovf, `0` PII) | `main_en` `5.44s`, `main_ko` `5.71s` (`success`) | IEEE Transactions journal; Game-Engine Systems (`P18`–`P20`) + dedicated Phase-6 conclusion |
| `neurips-db` | **YELLOW (HOLD — EXCLUDED)** | `15p` / `15p` / `12p` (`0` err, `0` t3, `0` ovf) | Intentionally held out of Overleaf upload | `YELLOW_TECHNICAL_READY_HUMAN_GOLD_OPEN`: `TR01--TR06` human gold labels remain `N=0` (`AWAITING_HUMAN_RATERS`) and `P15`–`P17` direct-API traces are single-vendor Anthropic |

## 2. Factual & Bilingual Parity Defects Repaired Before Overleaf Sync

1. **`aiide` & `ieee-cog`** (verified against `multiquest_live_results.json`):
   - Corrected `aiide/main.tex` abstract inversion to `0/129 unsafe commits occurred (70 schema-valid-but-unsafe turns blocked)`.
   - Separated AAAI 2026 table convention (`\def\AAAITABLEFORMAT{1}` -> caption below, `\small`) from IEEE CoG (`\footnotesize`, caption above).
   - Clarified `70` blocked turns vs. `71` violation codes (`69/71` `NPC_KNOWLEDGE_VIOLATION`, `1` `UNSATISFIED_PRECONDITION`, `1` `QUEST_STAGE_VIOLATION`, `0` state-blind $\rho$-repairs per Theorem 2).
   - Clarified Audit B `88`-case split (`16` explicit + `36` paraphrase + `36` benign), replaced `0 pf` with `0 parse fail`, introduced `Antigravity CLI` and `FRR`, and fixed Korean defects (`0/416건만 커밋` -> `무효 제안 0/416건(위험 커밋 0건)`, restored `mixed_partial_clear 28/160 (K=1), 132/160 보류`, removed hardcoded `\anonymoussubmissionfalse`).
2. **`fdg`** (verified against `phase2_live_shield_and_multihop_results.json`):
   - Corrected P4 McNemar attribution: `$p=0.000488$` ($b=12, c=0$) compares `12/12` ($\rho_{K=2}$) vs. `0/12` (`multihop_shield_k0`), whereas `$p=0.00195$` ($b=10, c=0$) compares `12/12` vs. `2/12` (`llm_self_repair_k1`).
   - Disclosed P4 breakdown (`10` Hydrogen + `2` Flash parsed noisy tasks; `10/12` failed LLM self-repairs = `2` Flash timeouts + `8` Hydrogen post-parse `NPC_KNOWLEDGE_VIOLATION`), `702,293` tokens / `1,147.9 s` across `25` initially blocked proposals, and $K=2$ deterministic projection vs. $K=1$ LLM attempt-budget asymmetry.
   - Replaced placeholder `\acmConference` city with `TBA` and restored full Wilson 95% CIs and exact counts in Korean.
3. **`aamas` & Phase-5 Conclusion** (verified against `phase5_attested_closed_loop_mas_results.json`):
   - Resolved P15 rejection-count contradiction: `multihop_shield_k0` `22` blocked / `0` repairs, `trace_rpg_multihop_rho_k2` `18` blocked / `0` $\rho$-repairs, `trace_rpg_hybrid_rho_llm_k1` `22` initial rejections (`20` LLM re-targeted + `2` blocked) / `0` $\rho$-repairs -> `40` state-dependent rejections across both $\rho$-enabled arms (`18 + 22`, `0` $\rho$-repairs).
   - Fixed Table 3 column spec (`6` cols), conference city `TBA`, broadened single-vendor Anthropic caveat to `P15--P17`, renamed `60 prospective factorial episodes` -> `60 attested factorial episodes`, and aligned KO parity (`27/27 대 26/27`, P9 `Q=1100.19`).
4. **`elsevier-kbs-ec` & `ieee-tog`** (verified against `scripts/venue_phase6_kr_lib.py`, `scripts/godot_phase6_multiworld_bench.gd`):
   - Corrected KR formalizations: Z3 uses Z3 Fixedpoint ($\mu Z$ Datalog over 12-bit bitvectors with `has_role`/`derived`/`deny()` queried via `fp.query(deny()) == sat`), and OWL 2 RL uses RDFLib + `owlrl` (`OWLRL_Semantics`) with `TransitiveObjectProperty(:roleParent)` and `TransitiveObjectProperty(:factImplies)`.
   - Reconciled P19B `5,000`-tick accounting across KBS & ToG: `3,750` commits (`2,500` clean direct + `1,250` $\rho$-repaired) + `1,250` hard-blocked unrepairable ticks = `5,000` ticks; `1,875` leak-bearing proposals intercepted (`1,250` blocked + `625` mixed-fact stripped by $\rho$; `0` unsafe commits/leaks).
   - Updated KBS Highlights Bullet 1 (`<=0.36 ms`), decoupled Bullet 5 from P17 (all 5 EN bullets `<=67/85` chars), added blinded Elsevier backmatter (`\ifanonymoussubmission`), fixed ToG `tab:tog-datalog` `tabularx` column spec, added `$\dagger$` pre-timeout note (`45/45` P18B + `120/120` P18A = `165/165` pre-timeout, `0` divergences; `>20s` timeout for $R \ge 128$), fixed KO mistranslations, and created dedicated `_shared/sec_conclusion_phase6.tex` & `_shared/ko/sec_conclusion_phase6_ko.tex`.

## 3. Overleaf Architecture, Live Verification & Engineering Notes

- Replaced legacy single-paper root files on `TRACE-RPG-2026` with a unified `58`-entity multi-venue bundle staged at `neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-22-overleaf-unified-venues/`:
  - Root folders: `aiide/`, `ieee-cog/`, `fdg/`, `aamas/`, `elsevier-kbs-ec/`, `ieee-tog/`, `_shared/` (incl. `_shared/ko/`), `figures/`, plus `latexmkrc`.
- **Single-compiler `pdfLaTeX` engineering:**
  - Removing `TEXINPUTS` overrides from `latexmkrc` (using `\input@path{{aiide/}}` locally inside `aiide/main_*.tex` and keeping only `BIBINPUTS`/`BSTINPUTS`) eliminated `kpathsea` rescan overhead across `koTeX`'s Type-1 subfonts.
  - Guarding redundant `acmart` `cmap.sty`/`microtype.sty` hooks under `pdfLaTeX` in `fdg/main_ko.tex` and `aamas/main_ko.tex` (`\ifx\pdftexversion\undefined\else ... \fi`) cut cold compile times under Overleaf Free Plan's 10s cap from `>10.5s (timedout)` down to **`7.04s`** (`fdg/main_ko.tex`) and **`7.00s`** (`aamas/main_ko.tex`) while preserving `0` Type 3 fonts, `0` errors, `0` overfull hboxes, and full searchable Korean Unicode text (`pdftotext` verified).
- **Live Overleaf cloud compile verification (`incrementalCompilesEnabled: false`, cold compiles):** `13/13` targets (`aiide/{main_en,main_ko,main_anon}`, `ieee-cog/{main_en,main_ko}`, `fdg/{main_en,main_ko}`, `aamas/{main_en,main_ko}`, `elsevier-kbs-ec/{main_en,main_ko}`, `ieee-tog/{main_en,main_ko}`) returned `status: "success"`, `hasPdf: true`, `errs: []` in `2.36s–7.47s`. Default Main Document left on `elsevier-kbs-ec/main_en.tex` (`success`).
- **Verification checks:**
  - `make aiide ieee-cog fdg aamas elsevier-kbs-ec ieee-tog anonymous && make check`: all `7` venues × EN/KO + `6` GREEN anonymous PDFs pass (`0` Type 3, `0` errors, `0` overfull, `0` PII leaks).
  - Structural EN↔KO parity across all `6` GREEN venues: `0` table/figure/citation/label diffs (`aiide` 5/3/38, `ieee-cog` 5/3/38, `fdg` 9/5/39, `aamas` 5/2/42, `elsevier-kbs-ec` 9/4/45, `ieee-tog` 8/3/45).
  - Repo test checks: `uv run ruff check src tests scripts examples` PASS; `63 passed, 3 skipped, 2 subtests passed` across `test_venue_phase2..6*`, `test_green_supplements`, `test_citation_metadata`, and `test_latex_makefile`.
  - Pre-existing unrelated working-tree changes in `paper/latex/en/{main.tex,main.pdf,main.log}` and `paper/latex/ko/main.tex` were left untouched and excluded from commit.

## 4. Non-Negotiable Boundaries Retained

- `TR01--TR06` human evaluation remains `N=0` (`AWAITING_HUMAN_RATERS`) across all venues.
- Frozen `prospective-pilot-20261103` (`0/180`, `NOT_RUN/BLOCKED`) remains explicitly disclosed and unpooled.
- `TODO-RESULT` is never promoted to a factual result; `neurips-db` remains `YELLOW_TECHNICAL_READY_HUMAN_GOLD_OPEN`.
