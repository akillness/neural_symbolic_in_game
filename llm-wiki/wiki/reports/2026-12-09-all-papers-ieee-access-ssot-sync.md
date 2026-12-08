---
title: Cross-Manuscript Synchronization to Audited IEEE Access EN/KO SSOT
date: 2026-12-09
status: verified-canonical-clean
scope: Core EN/KO (27p/26p), 7 Venue Editions (21 PDFs), 32 Active _shared Files, Phase-6 Overleaf ZIPs
---

# Cross-Manuscript Synchronization to Audited IEEE Access EN/KO SSOT (2026-12-09)

## 1. Scope & SSOT Alignment

Aligned all non-IEEE-Access manuscripts across the repository to the audited [IEEE Access EN/KO SSOT](../../neuro-symbolic-interactive-game-research-2026/paper/latex/venues/ieee-access/) without modifying any IEEE Access TeX/PDF files (`EN 19p / KO 18p`), `src/nesy_game/*.py`, `game-track/godot/`, or immutable source directories:

- **Core Master Manuscripts (`27p EN / 26p KO`) + Supplements (`1p EN / 1p KO`):** [en/main.tex](../../neuro-symbolic-interactive-game-research-2026/paper/latex/en/main.tex) and [ko/main.tex](../../neuro-symbolic-interactive-game-research-2026/paper/latex/ko/main.tex) updated to relabel `sec:formal-proofs` as **Operational Safety Invariants `I1--I4`** (`운영 안전 불변식 I1--I4`, reserving Theorem numbering for Theorem 1 cross-solver least-fixpoint equivalence), add Study 1 `4+1+1=156` signature breakdown (`12/32` conditional `required_relic`) in `sec:review-boundary-audit`, distinguish Beat 1 `LENS_UNREACHABLE` (`rev 0->1`, `f488d9c4 -> f7a7a9e1`), distinguish live step-10 `reveal_hint` idempotency from archived `balance-archetypes.json`, and refine A2 closure vs. BFS p95 latency (`0.3121--0.3153` vs. `0.4493--0.4775 ms`) while preserving all 23/23 `verify_paper_claims.py` table/fraction locks.
- **32 Active `_shared` Section Files & 14 Venue Wrappers (`7` venues, `21` PDFs):** Synchronized `sec_intro_gap_*`, `sec_problem_arch*`, `sec_eval_*`, `sec_discussion_conclusion*`, `sec_conclusion_*`, and `sec_neurips_db_body_phase6*` (EN & KO) plus top-level wrappers (`aamas`, `aiide`, `elsevier-kbs-ec`, `fdg`, `ieee-cog`, `ieee-tog`, `neurips-db`) and [build_phase6_overleaf_bundles.py](../../neuro-symbolic-interactive-game-research-2026/scripts/build_phase6_overleaf_bundles.py):
  - Operational Safety Invariants **I1--I4** + **Theorem 1** (replacing stale `Theorems 1--4` / `정리 1--4`), and `deterministic semantic replay` replacing `bit-exact semantic replay` (preserving `4b231017...` exact digest parity where applicable).
  - **P15 (`105` episodes):** Reconciled `38` initial state-dependent rejections (`18` `rho_k2` + `20` `hybrid` [`18 resolved + 2 final blocks`], `rho_repairs=0`) and added exact McNemar `p=0.25` vs. `flat_1hop` (`12/15`).
  - **P16A (`60` factorial episodes):** Removed stale `"22 live rho repairs"`, specifying `22` non-committed 2-step oscillation invocations, `98 vs 83` knowledge-blocked turns (`106 vs 92` blocked turns), and `5/30` leaking `general_rule` goals (`11/30` safe in `ontology_multihop`).
  - **P19A / P19B (Godot 4.7.1):** Clarified `120/120` five-world boolean decision parity over `24 authored probes/world` (`_eval_multihop_case` at 1 us resolution, check #4 room co-location scope) vs. `5/5` 6-room benchmark-ring SHA-256 determinism, plus P19B soak redaction note vs. Invariant `I2` and live step-10 idempotency vs. archived `balance-archetypes.json`.
  - **OWL 2 RL (`P18B`):** Clarified `R=8` 60 Hz frame-budget exceedance (`117.13 ms`, `0%`) and `R>=128` `>20 s` timeouts.
  - **P20 (`1,200` cases):** Clarified within-domain S2/S3-vs-S4 `0.0630` Jaccard vs. true cross-domain mean Jaccard `0.1199` (`0.0857--0.1530`).
- **Git Hygiene:** Removed stray `comment.cut` files from `aamas/` and `fdg/` and added `comment.cut` / `**/comment.cut` to `.gitignore`.

## 2. Build, Bundle & Verification Results

- **Venue & Anonymous PDFs (`21/21`, `type3=0`, `errs=0`, `overfull=0`, `anon_leaks=0`):**
  - `ieee-tog`: `9p EN / 8p KO / 9p ANON`
  - `aiide`: `7p EN / 7p KO / 7p ANON`
  - `fdg`: `10p EN / 9p KO / 10p ANON` (exact FDG lock preserved)
  - `ieee-cog`: `7p EN / 6p KO / 6p ANON`
  - `aamas`: `7p EN / 6p KO / 7p ANON`
  - `neurips-db`: `14p EN / 12p KO / 14p ANON`
  - `elsevier-kbs-ec`: `12p EN / 11p KO / 12p ANON`
  - `ieee-access` preserved untouched at `19p EN / 18p KO`; Core preserved at `27p EN / 26p KO`.
- **Phase-6 Overleaf Bundles Rebuilt & Cold-Compiled:** [elsevier-kbs-ec-overleaf.zip](../../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-19-phase6-venue-bundles/elsevier-kbs-ec-overleaf.zip) (`12p/12p/11p`), [ieee-tog-overleaf.zip](../../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-19-phase6-venue-bundles/ieee-tog-overleaf.zip) (`9p/9p/8p`), [neurips-db-overleaf.zip](../../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-19-phase6-venue-bundles/neurips-db-overleaf.zip) (`14p/14p/12p`). Note: Overleaf cloud project `TRACE-RPG-2026` (`6af855f44236f200e4801bd3`) was not re-uploaded in this batch.
- **Validators & Tests:** `verify_paper_claims.py` PASS (`23/23` EN, `23/23` KO, `1/1` supplement), `validate_project.py` PASS, `validate_contribution_crosswalk.py` PASS (`5` contributions, `58` references, `9` topics), `validate_visual_assets.py` PASS (`246` receipts, `11` SVGs), stale-claim grep `0` hits across all `50` active non-IEEE-Access `.tex` files, and `pytest` (`test_verify_paper_claims.py`, `test_current_research_publication.py`, `test_npc_byok_and_fdg_alignment.py`, `test_venue_phase2_supplements.py`, `test_latex_makefile.py`) **`143 passed`** (`0 failed`). `TR01--TR06` (`N=0`) and `0/180` prospective pilot remain excluded/quarantined.
