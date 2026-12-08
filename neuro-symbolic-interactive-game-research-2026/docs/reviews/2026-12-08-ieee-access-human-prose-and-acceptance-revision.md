# IEEE Access EN/KO Acceptance Polish & Human-Prose Revision (2026-12-08)

## Scope & Interview Decisions
- **Targets:** `paper/latex/venues/ieee-access/main.tex`, `main_ko.tex`, `sections/en/sec_01..05*.tex`, `sections/ko/sec_01..05*_ko.tex`, `make_quantitative_figures.py`, `figures/fig_kr_scaling_cliff.{svg,pdf}`, `figures/fig_p15_safety_tradeoff.{svg,pdf}`, `package_sources.py`, `_workspace/current/qa/releases/2026-12-06-ieee-access-overleaf/`, and live Overleaf projects EN (`6b11267bf463398f6eca341f`) and KO (`6b1126a8f6174f5515f1b5a8`).
- **Resolved Design & Editorial Choices:** Full acceptance refactoring (`1A`), clean academic study naming (`Study 1`–`Study 5` / `연구 1`–`연구 5`) with internal IDs mapped solely in `tab:eval-ladder` (`2A`/`7`), honest 3-module architecture + code-verified baseline definitions (`3A`), Invariants `I1`–`I4` + promoted **Theorem 1 (Cross-Solver Least-Fixpoint Equivalence)** (`4A`), consolidated 3-location $N=0$ / unexecuted 180-case pilot disclosure, explicit GitHub URL `https://github.com/akillness/neural_symbolic_in_game` (`6A`), and canonical Korean terminology (`8A`).

## Key Technical, Formal, & Prose Changes
1. **Two New Publication-Grade Vector Figures (`make_quantitative_figures.py`):**
   - `figures/fig_kr_scaling_cliff.{svg,pdf}` (`Study 2` 1,080 procedural graphs: log-scale median latency vs. role hierarchy scale $R\in\{8..256\}$ highlighting Z3 $\mu Z$ `R>=128` and OWL 2 RL `R>=32`/`R>=64` 60 Hz frame-budget cliffs).
   - `figures/fig_p15_safety_tradeoff.{svg,pdf}` (`Study 3` 105 attested trajectories across 7 shielding arms: Zero-Leak Rate, Safe Goal Rate, and Unsafe Turns/ep).
   - Rendered PDF pages 11 and 13 visually inspected via `pdftoppm` with zero overlapping labels, zero clipping, and zero Type 3 fonts.
2. **Factual, Mathematical, & Reviewer-#2 Corrections:**
   - Fixed Conclusion misstatement (`sec_05`): clarified `15/15` zero-leak holds across **all three multi-hop arms** (`45/45` episodes), not every arm in the 105-episode study (`schema_only` 2/15, `safe_rl_action_mask` 1/15, `nemo_colang_rail` 1/15, `flat_1hop_shield` 12/15).
   - Reported exact two-sided McNemar comparisons against primary baseline `flat_1hop_shield` ($n=15$: hybrid $b=3, c=0, p=0.25$ on safe goals & zero-leak) alongside code-verified subset rules (`safe_rl_action_mask` 4 physical/stage checks; `nemo_colang_rail` 3 output/lexical checks).
   - Disclosed Study 3's `rho_repairs=0` cause (strict schema decoding prevented syntactic policy omissions; all 40 blocks were Invariant-I2 epistemic/stage violations) and Study 3B's coupled prompt--gate contrast (`general_rule` 5/30 raw leaking goals = 0/30 safe goals; all 22 counted repair invocations on `ontology_multihop` were failed 2-step oscillations with 0 committed repairs).
   - Separated unattested cross-family CLI runs (`P11`–`P14`) into dedicated `\subsection{Supplementary Cross-Family CLI Corroboration}` (`\label{sec:supplementary-cli}`).
   - Added explicit 7-predicate mathematical equations matching `src/nesy_game/multihop/validator.py`, resolved symbol collisions ($B$ repair budget, $\alpha$ actor, rules `R1`–`R4` + $R_{\text{id}}$), promoted least-fixpoint equivalence to Theorem 1 with a 5-step Knaster--Tarski proof, downgraded operational loop guarantees to Invariants `I1`–`I4`, and defined the 11 eight-field structural signatures plus Study 5's 6 domains and 5 strata (`S1`–`S5`).
3. **Human Prose, Leak Cleanup, & Korean Terminology:**
   - Redesigned Table I (`tab:prior-comparison`) into a balanced capability comparison across prior systems, merged `tab:e1-breakdown`, enriched Related Work using exclusively verified references, removed leaked tokens (`G4`, `D-073 ext.`, `SHOT-SAVED`, `A-01..A-05`, `P4`, `v5`, `AWAITING_HUMAN_RATERS`, `NOT_RUN`, `prospective-pilot-20261103`), cut AI cliché adverbs/excessive prose `\texttt{}` tokens, and standardized KO terminology (`도메인(sort)`, `단순 1단계`, `검증 기록`, `조기 차단`, `일반 대화문`, `제~절/표/그림`).

## Build, Release, & Overleaf Verification
- **Local Builds (`make ieee-access`):** EN `19` pages, KO `18` pages; `0` undefined refs/cites; `0` Type 3 fonts (`pdffonts`); `0` EN↔KO citation/label/figure differences.
- **Standalone Release ZIPs (`_workspace/current/qa/releases/2026-12-06-ieee-access-overleaf/`):**
  - `TRACE-RPG-IEEE-Access-EN.pdf` (`19`p): `15cab7018a32ff32d74ece61feb6988d7aee137194a664f6db263aaa46049208`
  - `TRACE-RPG-IEEE-Access-EN.zip` (cold-compiled `/tmp` `19`p, exit 0): `f790ef5559bba965c714ed8dec86bcdea32515966a303cfb5d9773b2878bd81c`
  - `TRACE-RPG-IEEE-Access-KO.pdf` (`18`p): `df853a4577ad0439f6a1fdce38d41747b90ae9855c8adee197495d96998ad2e6`
  - `TRACE-RPG-IEEE-Access-KO.zip` (cold-compiled `/tmp` `18`p, exit 0): `903026cb39e0a51fb8864524a58c6cf25eec81f7c72bc2c746cbd0ff2ddbbdf0`
- **Live Overleaf Cloud Sync:** Uploaded updated `figures/`, `sections/{en,ko}/sec_01..05*.tex`, and standalone `main.tex` to both Overleaf EN (`6b11267bf463398f6eca341f`, `19` pages, `errs: []`) and Overleaf KO (`6b1126a8f6174f5515f1b5a8`, `18` pages, `errs: []`), verified via cold recompile (`Recompile from scratch`) and reloaded PDF check.
- **Remaining Scopes (`TR01--TR06`, Prospective Pilot):** Unchanged (`N=0` human raters/players; 0/180 unexecuted pilot held outside claims).
