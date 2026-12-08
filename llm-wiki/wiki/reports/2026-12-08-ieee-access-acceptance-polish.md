# IEEE Access EN/KO Acceptance Polish & Overleaf Sync (2026-12-08)

## Summary
Completed a full IEEE Access reviewer-acceptance and natural-prose revision across both the English and Korean manuscripts (`paper/latex/venues/ieee-access/`) alongside standalone Overleaf ZIP packaging and live cloud synchronization.

## Structural & Technical Improvements
- **New Quantitative Figures (`make_quantitative_figures.py`):** Added `fig_kr_scaling_cliff.pdf` (1,080-graph Z3 $\mu Z$ / OWL 2 RL 60 Hz cliffs) and `fig_p15_safety_tradeoff.pdf` (Study 3 seven-arm safety vs. goal completion tradeoff); updated `package_sources.py` and visually verified rendered pages 11 and 13.
- **Formalization & Attribution Fixes:** Replaced ad hoc predicate sketches with the 7 code-verified predicates from `validator.py`, resolved symbol collisions (`B` repair budget, `\alpha` actor, `R1`--`R4` + $R_{\text{id}}$), organized loop properties as Invariants `I1`--`I4`, proved Theorem 1 (cross-solver least-fixpoint equivalence), and corrected Sec. VIII Conclusion so `15/15` zero-leak is scoped strictly to the three multi-hop arms (`45/45` episodes).
- **Baselines, Forensic Explanations, & Clean Naming:** Added code-grounded Study 3 proxy rules (`safe_rl_action_mask`, `nemo_colang_rail`) and exact two-sided McNemar vs. `flat_1hop_shield` ($b=3,c=0,p=0.25$ at $n=15$), disclosed `rho_repairs=0` in Study 3 and the 22 non-committed precondition-vs-policy oscillations in Study 3B alongside `general_rule`'s 5/30 leaking goals, isolated unattested CLI baselines (`P11`--`P14`) into `sec:supplementary-cli`, and standardized prose naming (`Study 1`--`Study 5` / `연구 1`--`연구 5`) with internal IDs mapped solely in `tab:eval-ladder`.
- **EN/KO Prose Hygiene & Consolidated Non-Claims:** Removed leaked IDs (`G4`, `D-073 ext.`, `SHOT-SAVED`, `A-01..A-05`, `P4`, `v5`, `AWAITING_HUMAN_RATERS`, `NOT_RUN`, `prospective-pilot-20261103`), consolidated `N=0` human-cohort and 0/180 unexecuted-pilot boundaries into three places, enforced 100% EN↔KO parity, and applied canonical KO terminology (`도메인(sort)`, `단순 1단계`, `검증 기록`, `조기 차단`, `일반 대화문`).

## Verification Record
- **Local Builds (`make ieee-access`):** EN `19` pages, KO `18` pages, `0` undefined refs/cites, `0` Type 3 fonts, `0` EN↔KO diffs.
- **Overleaf Standalone ZIPs (`_workspace/current/qa/releases/2026-12-06-ieee-access-overleaf/`):**
  - EN PDF `15cab7018a32ff32d74ece61feb6988d7aee137194a664f6db263aaa46049208`, EN ZIP `f790ef5559bba965c714ed8dec86bcdea32515966a303cfb5d9773b2878bd81c` (cold compile `19`p PASS)
  - KO PDF `df853a4577ad0439f6a1fdce38d41747b90ae9855c8adee197495d96998ad2e6`, KO ZIP `903026cb39e0a51fb8864524a58c6cf25eec81f7c72bc2c746cbd0ff2ddbbdf0` (cold compile `18`p PASS)
- **Live Overleaf Cloud Projects:** Synced and verified via `Recompile from scratch`: EN (`6b11267bf463398f6eca341f`, `19` pages, `errs: []`) and KO (`6b1126a8f6174f5515f1b5a8`, `18` pages, `errs: []`).
- **Source & Quarantine Guarantees:** Core/immutable raw directories untouched; human cohorts remain `N=0` and the 180-case multi-provider pilot remains unexecuted (`0/180`). See [Detailed revision audit](../../neuro-symbolic-interactive-game-research-2026/docs/reviews/2026-12-08-ieee-access-human-prose-and-acceptance-revision.md).
