# Index

## Project
- **Cross-manuscript sync to IEEE Access EN/KO SSOT (`Core 27p/26p`, `7` venues / `21` PDFs, `143` pytest PASS) — 2026-12-09:** [[wiki/reports/2026-12-09-all-papers-ieee-access-ssot-sync]]. Synchronized Core EN/KO (`27p`/`26p`), both traceability supplements, `32` active `_shared/` files, `14` venue wrappers, and `build_phase6_overleaf_bundles.py` to the audited IEEE Access SSOT (`I1--I4` + `Theorem 1`, Study 1 `4+1+1=156` / `12/32`, `P15` `38` initial blocks `18+20` & `flat_1hop` `p=0.25`, `P16A` `22` non-committed oscillation invocations / `98 vs 83` knowledge blocks, `P19A` `24 authored probes/world` & `5/5` 6-room SHA-256, Beat 1 `f488d9c4 -> f7a7a9e1`, step-10 live idempotency, OWL 2 RL `R=8`/`R>=128` cliffs, `P20` cross-domain `0.1199` vs. within-domain `0.0630`). Rebuilt all `21` venue PDFs (`type3=0, errs=0, overfull=0, pii_hits=[]`; `fdg` `10/9p`, `elsevier-kbs-ec` `12/11p`, `ieee-tog` `9/8p`, `neurips-db` `14/12p`, `aamas` `7/6p`, `aiide` `7/7p`, `ieee-cog` `7/6p`; `ieee-access` preserved `19/18p`), rebuilt Phase-6 Overleaf bundles, refreshed `visuals/source-manifest.json`, git-ignored `comment.cut`, and passed `verify_paper_claims.py` (`23/23` EN/KO), `validate_{project,contribution_crosswalk,visual_assets}.py`, `lint_wiki.py`, and `143` pytest cases. Overleaf `TRACE-RPG-2026` not yet re-uploaded; `TR01--TR06` (`N=0`) & `0/180` pilot excluded.
- **Game runtime, experiment fact audit, 12 precision fixes & safe legacy cleanup (`EN 19p / KO 18p`, `~688 MB` freed) — 2026-12-08:** [[wiki/reports/2026-12-08-fact-audit-and-legacy-cleanup]]. Four parallel subagent audits verified live Godot 4.7.1 runtime (`108 passed`, `120/120` P19A, `5,000`-tick soak, `1,600`-tick 3D soak), core/KR solvers (`10/10` offline KR, `30/30` Croissant v6), and paper-vs-code alignment. Applied 12 factual precision fixes across IEEE Access EN/KO TeX, `DATASHEET_v6.md`, `croissant_trace_rpg_benchmark_v6.json` (`Z3 5.5.0.0`), `neurips-db-supplemental-benchmark.zip` (cold `reproduce_benchmark.py --with-godot` PASS), and `docs/slides/trace-rpg-ieee-access-{slides.html,script.md}` (`14` slides, Chromium `0` errors). Restored immutable `drive-download-20260812T074907Z-1-001/`, purged Bucket A1 (`630.54 MB` untracked caches/duplicates) + Bucket A2 (`~57 MB` tracked zero-ref legacy) while preserving CI-coupled Bucket B/C, rebuilt/cold-compiled ZIPs (`0` err, `0` Type 3), synced Overleaf EN (`6b11267bf463398f6eca341f`) & KO (`6b1126a8f6174f5515f1b5a8`) (`err: "0"`), and passed project/claims/crosswalk/visual/game/wiki gates + non-Playwright `pytest` (`test_publication_presentation.py`/`test_ontology_evidence_map.py` scoped to pinned CI `playwright@1.65.0`).
- **IEEE Access EN/KO acceptance polish, 2 quantitative plots, human-prose rewrite & Overleaf sync (`EN 19p / KO 18p`) — 2026-12-08:** [[wiki/reports/2026-12-08-ieee-access-acceptance-polish]] · [Revision audit](../neuro-symbolic-interactive-game-research-2026/docs/reviews/2026-12-08-ieee-access-human-prose-and-acceptance-revision.md). Added `fig_kr_scaling_cliff.{svg,pdf}` & `fig_p15_safety_tradeoff.{svg,pdf}`, redesigned `tab:prior-comparison` and `tab:eval-ladder` (`Study 1`–`Study 5` crosswalk), added exact 7-predicate math & proved Theorem 1 alongside Invariants `I1`–`I4`, fixed Conclusion multi-hop scope (`45/45` across 3 multihop arms), added `flat_1hop_shield` exact McNemar ($p=0.25$) and Study 3B oscillation / `general_rule` forensics, moved `P11`–`P14` to `sec:supplementary-cli`, removed leaked tokens & AI prose clichés across EN/KO with canonical Korean terminology (`100%` EN↔KO parity, `0` Type 3 fonts), rebuilt `TRACE-RPG-IEEE-Access-{EN,KO}.{pdf,zip}` + `SHA256SUMS` (cold-compiled `/tmp` `19p`/`18p`), and verified live Overleaf cold compiles EN (`6b11267bf463398f6eca341f`, `19p`, `errs: []`) & KO (`6b1126a8f6174f5515f1b5a8`, `18p`, `errs: []`); `TR01--TR06` (`N=0`) and 180-case prospective pilot remain excluded.
- **65-reference citation fact-check, 6 archival BibTeX upgrades (`54 VERIFIED / 4 PREPRINT`) & bilingual cross-manuscript remediation — 2026-12-07:** [[wiki/reports/2026-12-07-citation-factcheck-and-remediation]]. Live primary-source audit of all `65` references (`58` `references.bib` + `7` `venue_extra.bib`; `0` hallucinated), archival promotions (`S26`, `S44`, `S52`, `S55`, `S58`, `S59`), `S46` ICLR 2024 & `akhtar2024croissant` NeurIPS 2024 D&B upgrades, new `hoder2011muz` (Z3 $\mu Z$), Critical/Moderate citation-context fixes & padding pruning across all `9` EN/KO manuscripts (`100%` bilingual parity; IEEE Access `47` keys / `107` instances with `9` pruned; Core `58/58`; 7 venues `30`–`37` keys + `sec_intro_gap_phase6{,_ko}` split), full rebuild of all Core/Venue/Anonymous PDFs (`type3=0`, `errs=0`) + IEEE Access Overleaf ZIPs (`errs=0`), `verify_paper_claims.py` PASS (`23/23` EN/KO), `11/12` local CI steps & `1,954` non-browser tests PASS (two unchanged Playwright/Aside browser modules deferred to pinned hosted CI `playwright@1.65.0`). Jev (`host=agy`, `api`/`jev-1.14.0`, `tier=unvalidated`, `proposal_only`) advisory only; `TR01--TR06` (`N=0`) & `prospective-pilot-20261103` (`0/180`) remain quarantined.
- **IEEE Access 2026-12-06 manuscript revision, similar-paper restructuring & Overleaf release (`EN 16p / KO 15p`):** [Acceptance audit](../neuro-symbolic-interactive-game-research-2026/docs/reviews/2026-12-06-ieee-access-acceptance-audit.md) · [Similar papers archive](../neuro-symbolic-interactive-game-research-2026/research/similar-papers/README.ko.md) · [Updated release directory](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-12-06-ieee-access-overleaf/) (`TRACE-RPG-IEEE-Access-{EN,KO}.{pdf,zip}`, `SHA256SUMS` verified, cold compiles PASS with `0` errors / `0` Type 3 fonts / `0` body overfulls). Revised EN/KO abstracts, added Page-1/2 `fig_teaser_boundary`, rebuilt `fig_architecture`, added Sec. III-C playable Godot 4.7.1 vertical slice (`SealedLighthouseMachine`) vs. headless 5-world verifier (`godot_phase6_multiworld_bench.gd`), separated P19B soak redaction from strict Theorem-2 identity hold, scoped Stage-2 escape screening as offline, and synced live Overleaf EN (`6b11267bf463398f6eca341f`, 16p) and KO (`6b1126a8f6174f5515f1b5a8`, 15p); `TR01--TR06` (`N=0`) and `prospective-pilot-20261103` (`0/180`) remain quarantined.
- **IEEE Access author manuscripts, evidence diagram and distribution files:** [[wiki/reports/2026-12-04-ieee-access-evidence-release]].
- **TRACE-RPG vs. prior literature abstract comparison:** [[wiki/queries/2026-12-04-trace-rpg-abstract-comparison]].
- **Current IEEE Access review copies (EN 14p / KO 13p):** [[wiki/reports/2026-12-03-ieee-access-conversion-and-advisor-email-rule#Quest-secret revision: IEEE Access review copies|Bilingual quest-secret revision and Overleaf verification]].
- **IEEE Access Conversion, Verified 4-Author Profiles, Overleaf Release & Concise Advisor Email Rule — 2026-12-03 (Updated 2026-12-04):** [[wiki/reports/2026-12-03-ieee-access-conversion-and-advisor-email-rule]]. Converted TRACE-RPG to the official May-2026 IEEE Access template (`paper/latex/venues/ieee-access/`, EN `14p` / KO `13p`, `0` errors, `0` Type 3 fonts, `0` `IEEEbiography` overfulls), added Seoul Women's University co-author Prof. Jongin Choi (`Department of Digital Media, Seoul Women's University`, `funtech@swu.ac.kr`, ORCID `0000-0001-5273-6421`, official SWU portrait `photo_choi.jpg` `300x375` 300 DPI) alongside Jangyoung Jeong (`akillness38@gmail.com`, ORCID `0009-0005-8700-282X`, `SK Intelix` 2025, `Supercent` 2025–2026, `photo_jeong.jpg`), Prof. Beom-Joo Seo (`0000-0003-1398-8516`, `photo_seo.jpg`), and corresponding author Prof. Shinjin Kang (`0000-0002-3839-5947`, `photo_kang.jpg`), verified standalone release ZIP cold compiles (`TRACE-RPG-IEEE-Access-{EN,KO}.zip`, `14p`/`13p`) and live Overleaf cloud compiles (`Errors0`, `14p`/`13p` on EN `6b11267bf463398f6eca341f` and KO `6b1126a8f6174f5515f1b5a8` after full reload) with non-login read-only links while preserving historical FDG/`TRACE-RPG-2026` projects, recorded the concise advisor-email rule, and synchronized the unsent Gmail draft in `tiakillness38@gmail.com` (`directx@hongik.ac.kr`). `TR01--TR06` (`N=0`) and `prospective-pilot-20261103` (`0/180`) remain quarantined.

- **Final Publication-Acceptance Venue Review & Unified Overleaf Sync (`6 GREEN` uploaded, `neurips-db` `YELLOW` held) — 2026-11-22:** [[wiki/reports/2026-11-22-final-venue-review-and-overleaf-sync]]. Completed final zero-inflation acceptance review across all 7 venues (`paper/latex/venues/`), repairing factual/accounting/KR/parity defects across `aiide`, `ieee-cog`, `fdg`, `aamas`, `elsevier-kbs-ec`, and `ieee-tog` (with dedicated `sec_conclusion_phase6*`), verified `make check` + `6` anonymous PDFs (`0` err, `0` Type 3, `0` overfull, `0` PII leaks, exact EN↔KO table/figure/citation/label parity, KBS EN Highlights `<=67/85` chars, `63/63` venue/latex/citation `pytest` + `ruff` PASS), and replaced Overleaf project `TRACE-RPG-2026` (`6af855f44236f200e4801bd3`) with the `58`-entity unified multi-venue bundle (`_workspace/current/qa/releases/2026-11-22-overleaf-unified-venues/`): **`13/13` live Overleaf `pdfLaTeX` cold compiles `success` (`2.36s–7.47s`, `0` errors)**; `neurips-db` honestly held out as `YELLOW_TECHNICAL_READY_HUMAN_GOLD_OPEN` (`TR01--TR06` `N=0`, `0/180` prospective pilot `NOT_RUN/BLOCKED` retained).
- **Phase-6 External KR Solvers (`P18`), Authentic Large-Scale Godot 4.7.1 (`P19`), 1,200-Case Bilingual Escape (`P20`), & Overleaf Release — 2026-11-19:** [[wiki/reports/2026-11-19-phase6-venue-upgrade-and-overleaf-release]]. Upgraded the three held venues (`elsevier-kbs-ec`, `ieee-tog`, `neurips-db`) without modifying `src/nesy_game/*.py`, `game-track/godot/`, `pyproject.toml`, `uv.lock`, or `references.bib`: **`P18`** (`Clingo 5.8.3` ASP, `Z3 5.4.1.0` SMT, `RDFLib 7.6.0 + OWLRL 7.6.2` OWL 2 RL across `120` 5-world cases [`0/120` mismatches] + `1,080` scaling instances [$R \le 256, d \le 10$]; `1,080/1,080` Clingo/Z3 exact equivalence, `165/165` OWL 2 RL certified, empirical Z3 $R{\ge}128$ 60 Hz cliff and OWL 2 RL cubic cliff, Cochran's $Q=1948.24$), **`P19`** (headless `Godot 4.7.1` `120/120` 5-world parity, GDScript p50 `5.0 us`, `5,000`-tick 5-tier soak up to $R{=}128, A{=}16, d{=}8$ with `0` unsafe/leaks and max tick `0.074 ms`), **`P20`** (`1,200`-case 6-domain EN/KO bilingual escape benchmark, Jaccard `0.0630`, 5 LODO baselines up to `97.17%` acc / `1.25%` S4 FRR, Cochran's $Q=871.39$), **`DATASHEET_v6.md`**, Croissant v6 **`30/30`**, and 64-file `neurips-db-supplemental-benchmark.zip` (`368,528` B, 4 executable Godot scripts verified in `/tmp` via `reproduce_benchmark.py --with-godot`, `0` PII leaks). Built and `/tmp`-compiled Overleaf bundles (`_workspace/current/qa/releases/2026-11-19-phase6-venue-bundles/`, `errs=0, type3=0, overfull=0, anon_leaks=0`): **`elsevier-kbs-ec` -> `🟢 GREEN`** (`12p`, Systems & Formal-KR scope), **`ieee-tog` -> `🟢 GREEN`** (`9p`, Game-Engine Systems scope), and **`neurips-db` -> `🟡 YELLOW_TECHNICAL_READY_HUMAN_GOLD_OPEN`** (`7p` body $\le 9$p cap; `TR01–TR06` `N=0` & `0/180` pilot honestly retained). Jev local advisory (`qev-0.8b-text-Q8_0`): `excellent` (`0.958`, `NON_SCIENTIFIC_ADVISORY_ONLY`).
- **GREEN supplements Phase 1–5 (`nesy_game.multihop`, Attested Anthropic Claude 5.5 API `P15`–`P17`, `P11`–`P14`), 7-venue re-grading & Overleaf gate — 2026-11-19:** [[wiki/reports/2026-11-19-green-supplements-and-venue-branching]]. Completed Phase 1–4 (`nesy_game.multihop`, `20/20` frozen `source_hashes.json`, `P11`–`P14` confound-free CLI tracks, `DATASHEET_v4.md`, Croissant v4 `22/22`) and **Phase 5 Attested Claude 5.5 API Suites** (`output_config.json_schema`, `temperature` omitted per Claude 5.5 deprecation, `2.25M` tok across Haiku/Sonnet/Opus 5.5): **`P15`** (`105` truly independent 5-turn closed-loop MAS trajectories, `105/105` 0-LLM replays exact, `15/15` zero-leak & `0` unsafe across all multihop arms with `rho_repairs=0` confirming Theorem-2 no-op on 28 state-dependent rejections + `15/15` hybrid safe goals via `20` re-targets vs Safe-RL proxy `0/15` & NeMo proxy `1/15`, $Q_{\mathrm{goal}}=68.71$), **`P16`** (`60` factorial + `21` Godot 4.7.1, `ontology_multihop` `30/30` zero-leak & `22` live $\rho$ repairs vs `general_rule` `22/30` & `9` unsafe; `21/21` Godot replays + `6/6` `SealedLighthouseMachine` terminal hashes, non-pooled with frozen `0/180` `20261103`), **`P17`** (`540` fresh unified-prompt EN/KO escape evals, $\kappa=0.8813$, `0/72` FRR), **`DATASHEET_v5.md`**, Croissant v5 **`26/26`**, and hardened 55-file `neurips-db-supplemental-benchmark.zip` (`318,348` B, `54/54` CHECKSUMS, `0` raw/split-literal leaks). All `21/21` PDFs `t3=0, errs=0, ov_h=0, 0 leaks`; strict zero-inflation Subagent A+B audits retain **`aiide`**, **`ieee-cog`**, **`fdg`** at `🟢 GREEN`, **promote `aamas` to `🟢 GREEN` (`aamas-overleaf.zip` verified in `/tmp`)**, and hold `neurips-db`, `elsevier-kbs-ec`, `ieee-tog` at `🟡 YELLOW (HOLD)`.


- **Extended 0-LLM-call engineering audits (A1–A4, B) — 2026-11-16:** [[wiki/reports/2026-11-16-extended-zero-llm-engineering-audits]]. Executed and Layer-A-bound five independent-denominator 0-LLM-call audits (multi-error $K\in\{0..3\}$ convergence + 128 unit guards, $N\le 2000$ [arity $\le 100$ above $N=500$] / $R\le 256$ dual-topology scaling, automated `TR01–TR04` seeded faults + `TR05` direct-file audit [human/prospective `TR01–TR06` still `PROPOSED_NOT_VALIDATED`], headless Godot `9/9` declared refusal + 1,600-tick soak, and leakage-free LOO 88-case EN/KO `keeper_secret` escape filtering) across `en/main.tex`, `ko/main.tex`, `scripts/verify_paper_claims.py`, and `visuals/source-manifest.json`.
- **Overleaf upload & academic-value visual review — 2026-11-14:** [[wiki/reports/2026-11-14-paper-academic-value-and-evidence-review]]. Created Overleaf project `TRACE-RPG-2026` with bilingual LaTeX sources (`main_ko.tex` 25p XeLaTeX verified; `main_en.tex` included; Editor share link `<REDACTED-OVERLEAF-EDITOR-SHARE-LINK>`); synthesized paper claims, empirical evidence across independent denominators, contributions C1–C5, and explicit limits against the public Gemini review record (`research/academic-pipeline/gemini-review-20261113/reviewer-source.public.json`) and commits `b24e703`/`d3e68a0`.
- **Reviewer reproducibility and paper-only retirement — 2026-11-13:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Reviewer reproducibility and paper-only retirement — 2026-11-13]]. Current EN24/KO24 manuscripts include source-bound Godot captures and descriptive v5 strata. The dedicated Layer-A verifier inventories reached tables and checks their retained sources; it does not recollect models or certify fresh engine/browser behavior. Unverifiable Ollama quantitative claims are withdrawn, with their prior text preserved separately. Publication and hosted-CI evidence must be checked separately from these source-level observations.

- **Review revisions and bounded two-stage decomposition — 2026-11-13:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Review revisions and bounded two-stage decomposition — 2026-11-13]]. **Pre-delivery checkpoint:** bilingual C3/v5 revisions, requested192 tests and EN19/KO18 PDF/source/visual checks passed. Two native Aside full-gate failures remain recorded. The existing explicit Playwright1.65.0 CI mode passed both affected modules (122 tests); whole-hook delivery and hosted CI are separate, not implied. Unsupported TR scores were not inserted.

- **Paper delivery and Korean float-page fix — 2026-11-13:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Paper delivery and Korean float-page fix — 2026-11-13]]. `c7e4c4d..d7d5666` published after an unmodified local pre-push gate (12/12, from a detached worktree) and a green hosted run on the pinned runtime; a local follow-up `07870a0` (Korean Overfull fix) is verified but not recorded as delivered. Working-tree wiki lint still reports 3 pre-existing broken links, untouched. No new model call or claim.

- **Aside citation-support check — 2026-11-12:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Aside citation-support check and attribution corrections — 2026-11-12]] and the [public record](../neuro-symbolic-interactive-game-research-2026/research/academic-pipeline/citation-support-verification-20261112.json). All 58 references were checked for support at abstract level with an Aside reader that requested Claude Sonnet 5.5 (selector recorded, not attested), independent abstracts, quote matching and four negative controls; Jev routing was advisory only (`proposal_only`, tier `unvalidated`). Four manuscript attributions and 32 reference-topic rows were narrowed or corrected; no count or evidence status changed. S23, S39 and S53 content is not independently verified and every judgment is by a language model.

- **Existing-evidence manuscript review — 2026-11-11:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Existing-evidence manuscript review — 2026-11-11]] records the bilingual revision, separate 19-cohort inventory checks, bounded v5 counts and unresolved scientific limits. Four isolated LaTeX builds and final log/font/page checks passed with existing generated inputs; full regeneration and release gates are separate.

> **Current CI repair pointer — 2026-11-11:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Final source-bound CI repair evidence — 2026-11-11]] and the [public derivative receipt](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/ci-repair-local-verification.json): final nine repair sources, **local13/13 PASS, exit0**, 11:28:09.614808–11:31:45.448703UTC. Unit1626pass/41skip/1170subtests; separate game95pass/6skip/43subtests; affected two modules151pass/0skip/327subtests. Canonical `-q` supplied skip counts only, not individual reasons. Debian12arm64 with proper init, task-owned subreaper and Playwright1.65 contract facade is **not hosted Ubuntu CI or native Aside SDK certification**. Metadata followed the run: no finalized18-file CI claim; hosted CI after commit and deployment remain **PENDING/NOT_RUN**, new commit SHA unknown. Production, all19scientific cohorts/counts/unknown identities/costs, G4/G6 and manuscript claims are unchanged. All earlier “latest/current” checkpoints below retain their dated outcomes, including frozen84/85/nativeQA1656 and120-case FIX115/5; they are not current-source approval.

- **Latest 2026-11-11 checkpoint:** [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Dedicated QA full local CI proof and metadata finalization — 2026-11-11]] — **PASS on frozen84: one-shot12-stage local CI, exit0,1386.473s**, observed09:02:41–09:25:47UTC. [Allowlisted proof](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/dedicated-qa-full-ci-verification.json): unit1656pass/1optional paid-service skip+1179subtests; separate game101pass+48subtests;54closed driver receipts. Selected84/original84/runtime48/frozen7 stayed unchanged during CI. This metadata-only finalization is **not a full CI rerun on finalized metadata**; commit/push pending. Earlier115/120 FIX and failed CI remain history; no timing/SDK-root-cause, native callback or scientific claim.
  - **Final85 selection boundary:** owner-supported selection is exactly prior84 paths plus `dedicated-qa-full-ci-verification.json`, with metadata-only finalization. This is selection proof, **not fullCI85; full CI on final85 was NOT_RERUN**. The proof's `metadata_finalization.final85_selection` records the pre-correction selection observation; the12-stage PASS remains bound to frozen84.

- [[wiki/projects/trace-rpg-paper-2026]] — SCI/SCIE-oriented paper; current proof is the passing frozen84 local CI above, followed only by metadata finalization, not a rerun. EN17/KO17, supplements1each, citations58pairs/labels36pairs,19separate scientific cohorts and unknown served identities/costs remain unchanged. Hide remains blocked: native jeopi `registrationId=null`, `native_identity_required`, no mission or documented auto-repair. Latest Jev route fits are empty; jeopi/API/jev-1.14.0/unvalidated review `proposal_only` has no authority or scientific value. [Earlier120-case FIX](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/aside-current-120-case-verification.json) and [earlier failed CI](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/ci-attempt-2.json) are preserved, not relabeled PASS.

## Concepts

- [[wiki/concepts/trace-rpg-controller]] — event-sourced proposal, validation, repair, and commit boundary
- [[wiki/concepts/hard-validity-soft-adaptation]] — hard safety precedence and affect uncertainty boundary
- [[wiki/concepts/evidence-and-claim-status]] — provenance and result-promotion states
- [[wiki/concepts/journal-grade-experimental-design]] — two-stage model panel, statistics, human evaluation, reproducibility

## Sources and reports

- [TRACE-RPG FDG 초록과 유사 논문 3편 비교](wiki/queries/2026-12-04-trace-rpg-abstract-comparison.md) — IVIE, KNUDGE, PANGeA의 첫 페이지와 E1 대표 수치.

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Dedicated QA full local CI proof and metadata finalization — 2026-11-11]] — **동결84 단회 전체 local CI12/12 PASS·exit0·1386.473s**. [공개 가림 영수증](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/dedicated-qa-full-ci-verification.json)은09:02:41–09:25:47UTC 관측과 unit1656/optional skip1/subtest1179, 별도 game101/subtest48, closed driver54를 결속한다. 이후 metadata-only finalization은 전체 CI 재실행이 아니며 commit/push는 아직 없다. 공식 전용 QA 생성의 `Do not share`, defaults불변, 자동 active-view변경 고지를 기록하되 비공개 profile정보는 공개하지 않는다. 이전120/115통과/5실패 FIX·unknown 원인 및 실패 CI는 보존한다.
  - **Earlier diagnostic/nonbrowser checkpoint, preserved; superseded only for the current integration pointer:**
  - **후속 완료 관측:** static-loopback·matched `about:blank` 진단 각각1회·6단계·unknown0·exit0·정확한 owned 정리/baseline 보존. 과거5실패 원인·timing/code 변경 근거가 아니다. NonbrowserCIGates7통과 뒤 agent제한 NOT_RUN2건을 Main이 실제 exit0으로 완료하고 Ruff check/format-check도 exit0: **별도10논리 nonbrowser gate 통과**, visual147/12SVG/24재생성·game101tests/48subtests는 browser120과 비합산. uv-sync/전체 unit CI script 미재실행, full CI NOT_RUN/BLOCKED·commit/push 없음. target creator 미확인; 전용 승인 QA 또는 quiescent 현 profile 선택은 operator의 controlled next validation 전제이며 사용자 원인 증거가 아니다.

**Earlier 2026-11-11 checkpoint, retained unchanged:**

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Session continuation and evidence review — 2026-11-11]] — **현재 출판 체크포인트: 전체 선택 트리 CI FIX** ([ci-attempt-2.json](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/ci-attempt-2.json)): exit1·12단계 중10통과. Unit 1실패·1636통과·명시적 opt-in 유료 실서비스 skip1·subtest1179통과, 별도 game-track101통과/subtest48통과이며 중복 집합은 합산하지 않는다. 두 실패 gate는 unit/publication 회귀와 Ruff lint/format이다. concurrent-error 음성 대조는 최종 guard 전에 `popupControls` `newTabs===0`에서1을 관측해 `aside_browser_backend.cjs:174:187`에서 실패했고 원인은 조사 중이다(오류 누적 손실·사용자 활동으로 단정하지 않음). Ruff F841은 `test_publication_presentation.py:655`의 미사용 `as failure`다. Main이 테스트7파일·profile을 AsideFinalCiRepair에 독점 위임했으며 **수리·전달 대기, commit/push 없음**. 한영17쪽·supplement1쪽·citation58쌍·label36개, [Aside 포맷 전70통과](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-11-session-continuation/aside-browser-verification.json)와 AST 동일성 근거는 보존하되 전체 CI PASS가 아니다. native request/pageerror callback 미복구·과거 실패·비공개 원본·과학적 미입증 경계는 유지한다.

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#State-signal publication and public projections — 2026-11-10]] — **시그널·수집 흐름 보강 및 f347295 전달 확인**: 한영 각 17쪽, 그림 5/6은 두 언어 모두 10/11쪽이다. import 출처를 고정한 396 tests·345 subtests와 격리 출판 커밋의 기존 pre-push 12개 gate가 통과했다. 실제 원격 main 포인터를 재조회했으며 보고서에서 커밋 전 영수증과 별도 post-delivery 영수증을 연결한다. 원본 4개와 별도 runtime 작업은 보존했고 추가 실모델 실험·효능·미스테이징 runtime 전체 CI·배포 주장은 없다.

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Completed v5 paired-selector collection — 2026-11-10]] — **별도 v5 개발 비교 수집 완료**: Luna/Terra 요청 selector 각 10개, terminal 응답 20개·pending 0. 목표 Luna 6/10·Terra 1/10, schema 실패 10/20을 유지했다. 한·영 본문 PDF 각 15쪽, 관련 282 tests·Ruff·142 출처 영수증/10 SVG 검사 PASS. serving 신원·실제 비용 unknown; 독립 gold/holdout·인과·우월성·확증 A/C 근거가 아니다. 과거 cohort 보존, 구매·설정 변경·commit/push 없음.

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Offline boundary and feedback checks / 오프라인 경계·피드백 검사 — 2026-11-10]] — **오프라인 한정 검사**: 99개 테스트 및 두 스크립트 exit 0. 5개 개발·6개 설계자 동작성 사례는 독립 gold/holdout이 아니며 동일 수리기 결과는 직렬화 재현성이다. 실제 모델 비교·표현 소비 실험은 미완료; 성공 응답 원문 보존의 비밀 노출 위험과 원인·신원·비용 unknown을 유지한다.
  - **후속 중립 agent 판정·표현 소비기**: 기존 공동 설계 11건 중 8 일치·3 unknown·0 불일치, 인간 gold/신규 holdout 아님. 합성 11건의 별도 결정론 소비와 회귀 9건만 확인했으며 실모델·사람 효과, 안전·오거부는 미입증이다.
  - **후속 별도 agent 작성 사례**: 사전 동결 합성 6건을 두 검사기가 각각 6/6 기대 일치; predicate 이름·논문 표 한 행이 노출되어 완전 블라인드가 아니고 인간 gold·인과·일반화 근거도 아니다. 소비기 회귀 12건 통과; NaN 수정 후 독립 리뷰 PASS는 미확인이다.
  - **2026-11-10 UTF-8 수정 후속**: Main의 소비기 회귀 13개 통과와 같은 v2 사례 01 valid·02–06 invalid 재실행을 기록했다. 별도 reviewer는 정적 검토만 했고 독립 실행은 권한 부족으로 수행되지 않았다. 소수 합성·공유 규칙 사례는 독립 인간 gold나 실모델 성능·인과·일반화의 증거가 아니다. 논문 본문 변경 없음.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Blind reassessment and single-dispatch boundary / 블라인드 재평가와 단일 진단 경계 — 2026-11-10]] — **별개 오프라인 공학 검증**: 기존 v2 합성 6건 재평가 도구 7 tests OK, 단일 로컬 dispatcher 진입 경계 54 passed. 정적 검토와 테스트를 구분하며 인간 gold·신규 holdout·원격 호출수 보장은 없다. 소스 해시 변경으로 이전 승인자료는 새 실행을 허가하지 않으며 추후 단일 진단은 미실행이다. 모델 신원·청구·잔여량·오류 원인 미상; 기존 동결 및 논문 원고 유지.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Aside 문서 조사와 제한된 오프라인 재실행 — 2026-11-10]] — Aside·Codex 공개 문서와 세 스크립트 exit 0을 기록했다. 재실행은 기존 합성·비독립 사례의 반복이며 안전·오거부는 unknown; 실모델 진단, 신원·비용 확인 또는 새 실행 승인이 아니다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#기존 크레딧 사용 선택과 공개 연구 근거 — 2026-11-10]] — Aside·Codex 각 탐색 최대 1회 기존 크레딧 사용과 별도 읽기 전용 과금 확인을 허용했으나 새 구매·충전·결제 및 민감정보 노출은 금지. 실제 진단 미실행·상세 확인 진행 중, 신원·비용 unknown. 세 공식 원문은 일반 연구 근거이며 우리 시스템의 효과를 입증하지 않는다.
    - **후속 읽기 전용 점검:** Codex CLI는 ChatGPT 로그인 상태를 보고했고 Aside 기본 selector가 확인됐다. ChatGPT 웹 미로그인으로 자동충전·잔액은 unknown, Aside 자체 계정도 unknown이다. 자동충전 OFF 미확인과 새 구매 금지에 따라 새 진단은 미실행이다.

- [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan]] — **검증·Git 전달·순차 실험 준비**: `c08ed75` 원격 전달과 전체 pre-push 통과를 확인했다. 기존 사례는 `n=1`, CLI 6회, 독립 반복 0회이며 논문은 각 10쪽이다. 출판 테스트 97개·subtest 23개와 시각자료 검사가 통과했고, 이전 푸시 2회 차단은 보존했다. 후속 검토는 승인하되 공개 경로·할당량 메타데이터 문제 1건을 발견했다. 작업본 가림과 19개 검사는 완료했으나 후속 전달·과거 Git 노출은 별개다. Jev는 미검증 `proposal_only`; 이 체크포인트의 새 비교 36셀은 호출 0회다. 실험은 단일 큐로 수행하며 과거 Argon 관측·제안 채점표를 새 완료 결과로 쓰지 않는다.
  - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Ontology consistency interview / 온톨로지 일관성 인터뷰 — 2026-10-24]] — **새 인터뷰 진행 중**: 매 질의 Jev 라우팅 규칙 반영·실제 API 라우팅 확인. 형식 일관성/실행 안전/개발 편익을 분리하고, 동일 정보의 일반규칙 대조군과 새 Sol 기준선 필요성을 제안했다. 이번 후보명은 기존 패널로 자동 대체하지 않으며 새 비교 실험·동결계약 변경은 없다.
    - 사용자 선택: **A 실행 일관성 + C 비최상위 후보의 실용성**. B 중심 권고는 미채택이다. 다음 인터뷰는 고정 게임 내부의 실행 모델 비교와 게임 제작 에이전트 비교를 구분한다. 기존 동결 계약 변경·실험 실행은 없다.
    - **실행 비교·지표 개정 승인:** 같은 게임 내부의 모델 교체와 A+C가 주 목표다. 새 런타임 연구의 **1차는 예산 내 목표 달성률(사전 한도 내 수정 허용)**로 확정했고, 최초 제안 위반율·수정 횟수·완료 시간·비용은 2차, 커밋 안전은 별도 필수 게이트다. 내러티브→온톨로지→워크플로우는 별도 산출물 검증이며 모델별 게임 제작은 탐색 제안이다. **C 허용차·예산·전체 프로토콜은 아직 미확정**이며 기존 동결계약 변경·실험 실행은 없다.
    - **지표 개정 JSON 동결 완료 / 전체 프로토콜 미동결:** [새 런타임 연구의 지표 원본](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/endpoint-amendment-v1.json)과 SHA-256을 생성·검증했다. [일괄 결정안](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/pre-run-decision-proposal-v1.json)은 `PENDING_USER_APPROVAL`; 하니스 감사는 `IMPLEMENTATION_REQUIRED`다. 파일럿 조건당24회·최대288회는 미승인 탐색 제안이며 C 비열등성 결과가 아니다. 검토 최초FIX→교정후APPROVE·JSON4개 파싱·해시2개 일치만 검증했고 모델 실험 실행은 없다.
    - **오프라인 구현·실제 엔진 검증 완료:** [최종 영수증](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-24-runtime-model-swap-offline/verification-final.json). 일반규칙/온톨로지 표현 각각 실제 Godot 4판단·3커밋·목표 달성·안전 PASS·새 프로세스 재실행 PASS, 회귀53개와 subtest32개·Ruff·형식 검사 통과, 보호46파일 바이트 불변. 전용 Python 검토기429는 실패로 남기고 독립 Python 기준 대체 검토로 결함을 닫았다. **주입 응답을 쓴 QA이며 실모델 비교0·A/C 미입증·전체 프로토콜/실행 승인 미완료**다. 앞선 정적 감사와 실패 영수증은 이력으로 보존한다.
      - **전체 위키 구조 검사는 FIX:** 이번 인계 추가 영역 밖의 자동수집 이력 링크180개가 끊어져 exit1이었다. 이 실패를 보존했으며 원본·과거 링크를 삭제해 통과시키지 않았다. 런타임 검증 PASS와 전체 위키 건강 상태는 별개다.
    - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Independent manuscript review / 독립 논문 검토 — 2026-10-24]] — **논거·임팩트·구성 독립 검토 3개 완료**: [원문 대조 통합판](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-24-paper-review/meta-review.json). 중심 기여는 source-bound 제안→승인→변경의 감사 경계로 정리하며, A/C·온톨로지 인과 효과는 미입증 그대로다. NPC 한영 한계 누락 지적은 원문 전체 대조로 비채택했다. native preflight 현재 부재와 과거 언급의 충돌은 `[uncertain]`으로 보존한다. 논문 개정·실험·Git 전달을 완료했다는 뜻이 아니다.
    - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Revised publication checkpoint / 개정 출판 체크포인트 — 2026-10-24]] — **개정 소스 `13b5c77` 원격 전달·read-back 완료**: 한영 각10쪽·F1--F6 한정 과학 검토 승인, 기여5·참조58 교차검증 PASS. 전체 pre-push의 unittest412개·game78개/subtest48개 및 위키 구조 검사 PASS, 공개 집합 링크116개 확인. 원본 미확보 표시는 source recovery가 아니고 개인 경로 원본은 수정하지 않았다. 실모델 비교는0회·A/C 미입증이며 전체 연구/실행 승인과 재배포는 별개다.
    - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Native model metadata preflight / 무생성 모델 목록 사전점검 — 2026-10-24]] — **로컬 전용 무생성 사전점검 완료**: Codex10/Claude5/Antigravity13개 목록 관측. GPT-5.6은 sol/terra/luna, Claude alias는 Opus/Sonnet5.5, Flash3.8은 native effort별 selector다. 원래 명칭을 자동 치환하지 않았으며 추론·비용·revision·비최상위 분류·실행 승인은 미확인이다. 새 결과/인계는 미커밋·미푸시이며 연구 prompt/후보 추론은0회다.
    - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Observed panel amendment draft / 관측 후보 패널 개정안 — 2026-10-25]] — **별도 초안 v2와 한정 설계 선택 검증**: 최초FIX와 후속APPROVE_DRAFT의 IRC 출처를 구분한다. 출처11개·JSON12개·산식2개·effort매핑4개 검사, 기존 원본9개 불변. [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#GPT-5.6 variant decision / GPT-5.6 variant 선택 — 2026-10-25]]에서 GPT-5.6-SOL 한 종, [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Codex SOL effort decision / Codex SOL effort 선택 — 2026-10-25]]에서 두 SOL medium, [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Claude Code host decision / Claude Code 호스트 선택 — 2026-10-25]]에서 두 Claude의 Claude Code 호스트, [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Gemini Flash effort decision / Gemini Flash effort 선택 — 2026-10-25]]과 후속 Claude effort까지 제안5모델군 모두 명목상 medium을 선택했다. [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Study stage decision / 연구 단계 선택 — 2026-10-25]]은 파일럿 후 독립 확증, 후속20회 결정은1퀘스트×5모델×2표현×2새실행 범위를 승인했다. [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Pilot resource budget / 파일럿 자원 예산 — 2026-10-25]]에서180초/60초/12호스트호출/판단당수정2회/동시실행1의 설계 한도도 선택했다. 과제 군집1개이며 API20호출·다중과제 일반화·C 비열등성 근거가 아니다. 현재CLI의live거부(exit2·provider실행0)를 확인했으나 native한도강제·실제설정·전체 계약/실행 승인은 미확정, 배정/실행/새후보생성0회·미커밋·미푸시다.
      - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Public input and subscription policy / 공개 입력·구독 정책 — 2026-10-25]] — **입력·비용 설계 선택**: 공개 최소입력·기존 native구독 한도만 허용 대상으로 정했다. 추가청구 가능성·구독한도·공개성을 검증하지 못하면 중단한다. 실제0원이나 새전송/생성/launch 승인이 아니며 원본3개/hash 확인, 새실험0회다.
      - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Native preparation verification — 2026-10-25 UTC]] — **승인된 로컬 준비 구현·검증 완료 / 실제 native 활성화는 미승인**: [준비도 원본](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/native-preparation/readiness-v1.json). 소스 결속·권한 차단·호출 집계·실제 Godot 재생 검증과 두 한정 코드 검토를 마쳤다. 20행은 계획이며 실제 연구 배정0·실모델 실험0, 실제 공개성·모델/설정·격리·구독/청구 증거는 미확인이다. 공학 fixture 통과를 A/C·다중모델 비교 결과나 live launch 승인으로 쓰지 않는다.
      - [[wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan#Codex public-source reconstruction and strict credit stop — 2026-10-26]] — **공개 소스 기반 입력 재구성·검증 완료 / 비교 실험은 미실행**: 소스9개에서 새 입력5개를 구성했고 Godot 정규 상태기계2회와 독립 기준 계산이 일치했다. 보완 후 계약 테스트7개·한정 정적 대체 검토 PASS이며 초기 FIX2회와 전용 검토기429는 보존한다. 새 exact bytes의 공개·실제 native 전송 허가는 별개이고 재배포 license는 미확인이다. 후보8행은 조건부·미배정이며 구독 전용 크레딧 금지 집행점도 미검증이므로 [최신 gate21](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/codex-first-20261026/21-activation-gate-v2.json)은 native 차단이다. 실제 연구 배정/실행/후보 생성0회·A/C 미입증을 유지한다. [이전 사전점검](wiki/reports/2026-10-23-current-model-contribution-and-comparison-plan.md#codex-first-read-only-preflight--2026-10-26)과 gate04는 이력으로 보존한다.

- [[wiki/reports/2026-10-23-signal-notation-review]] — **새 표기·시각화 감사 / 추가 live QA 전체 NOT_PASS**: 관련 테스트104개 통과, 검토한 한영 PDF 영역의 잘림·겹침 없음. E/R은 사례 수, C는 검사 기록 수, NR은 미보고 사례 수이며 재생 일치는 안전성이 아니다. Python 검사 ID·퀘스트 조건 연결에 보완점이 남는다. 새 Jev API는 미검증 `proposal_only`; headed yaw guard와 headless pointer-lock 오류4건을 보존한다. 후자는 행동·맵7개 항목이 통과했지만 전체 승인이 아니다. 아래 과거 배포 PASS·동결 실험 수치와 구분하며 새 개발 표본·논문/게임 수정·재배포는 없다.
  - 인터뷰 지표 추가: **검증 완료 시간(1차) + 판단·수정 추적 가능성(핵심 2차)**. 근거·규칙·검사·결정 및 오류·수정·재검증 연결을 별도로 평가한다. 실패한 수정도 추적 가능할 수 있으며, 기록 누락은 통과가 아니다. 세부 측정법은 제안 단계이고 새 결과·실험·논문/게임 수정은 아니다.

- [[wiki/reports/2026-10-23-ontology-map-development-case]] — **현재 온톨로지·실제 개발 사례·표현 개선 검증 (2026-10-23)**: 8역할과 Python7/Godot6/DISC7은 별개다. Codex `gpt-6.1-sol` 사례는 `n=1`·CLI6·독립 반복0 그대로이며, 검사171개 = 동결 사례62 + 출판 소스43 + 표현 회귀44 + 시각 검증기22, 별도 subtest23개 통과다([049](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-ontology-map/presentation-evidence/049-frozen-affected-regressions.json), [한·영 논문050](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-ontology-map/presentation-evidence/050-frozen-paired-papers.json)). 제공자 정체성·리비전·비용은 `null`; Jev는 부정적·미검증 `proposal_only` 조언이다.
  - 배포 `dpl_75HRZ3UGnVtADdvZnFUJaG9espYY` READY: [HTTP 근거](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-ontology-map/presentation-http-assets.json) 자산18/18 HTTP200·바이트/해시 일치·루트307 → `/dashboard/`; [실제 입력 근거](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-ontology-map/presentation-browser/actual-game-acceptance.json) 8게이트 PASS·모든 진단 오류0. Headed Chromium DPR2의 390 px는 데스크톱 줄바꿈·키보드 검사이지 물리 모바일 gameplay가 아니다.
  - 한영 PDF는 각각10쪽·EN675846/KO631282바이트·Type3 각각0개다. SVG4개·표 여백과 정식 LaTeX 수식을 개선했으며 표 패딩4 pt·`arraystretch=1.20`·표준 IEEE10 pt를 유지한다. 최종 선택 소스 CI 상태는 [표현 개선 영수증](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-ontology-map/presentation-final-verification.json)에서 확인한다. Git 전달은 별도 저장소 커밋·원격 이력으로 확인하며 배포에서 추론하지 않는다. **G4/full G6는 `FIX`; 효능·우월성·인간 편익은 미입증**이며 동결 실험과 아래 과거 기록은 보존한다.

- [[wiki/queries/2026-10-23-signal-data-types-interview#2026-10-23 승인된 한정 release 종료]] — **과거 R3: 승인된 signal-explainer 구현·빌드·배포 PASS** (`2026-10-23T07:34:34.105503+00:00`), [당시 최종 receipt](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-10-23-signal-explainer/production-r3-final-verification.json) · [승인 Seed](../.ouroboros/seeds/seed-20261023-signal-explainer-b35b22f4227d.yaml). 당시 배포 `dpl_BvpyBPiSouiyoyzN3wG9WQN16YNM` READY; EN/KO 각10쪽·Type3 없음, 배포9/9 byte 일치. 390px은 dashboard reflow만 검증했으며 G4/full G6는 FIX였다. 현재 프로덕션은 위 표현 개선 기록을 따른다; 효능·우월성 주장은 없다.
  - [[wiki/queries/2026-10-23-signal-data-types-interview#2026-10-23 온톨로지 구조별 증거 배치와 실제 개발 실측 방향]] — 사용자 후속 방향: 온톨로지 구성·관계에 해당 근거 패킷을 부착하고, 실제 Codex 게임 개발 과정과 게임 환경을 전향적으로 실측한다. 구조별 대응·측정 설계 제안 기록; 새 개발/수집/한영 PDF 재편집/재배포 완료가 아니다.

- [[wiki/reports/2026-10-22-ontology-signals-interview]] — **동결 이력: 2026-10-23T01:24:31.965Z 한정 구현·여섯 산출물 PASS / 투고 페이지 gate FIX.** [당시 receipt](../neuro-symbolic-interactive-game-research-2026/research/npc-disclosure/final-verification-20261023.json): focused36/7.26s, authentic Godot7 semantic cases PASS, 일반/온톨로지60/60 일치·unsafe0, 무검사 unsafe51=무권한44+재공개변경7. 정상48/경계4/malformed8 및 규칙변경2/짝비교4를 분리한다. 당시 EN/KO는 각12쪽으로 ≤10쪽 기준 미충족이며 배포 미검증이었다. 이 실패와 source-bound §11은 그대로 보존하며, 현재 각10쪽·배포 완료 상태는 위 signal-explainer 최종 receipt가 갱신한다. 인간 효능은 여전히 미검증이다.

- [[wiki/reports/2026-10-15-npc-goal-operation-implementation]] — **historical strict-admitted006; READY_FOR_SELECTED_COMMIT, 2026-10-17**: composed actual source/artifact reviews closed with all 82 final byte identities matching; actual guide/2-JPEG review APPROVE, 4/4. Selected-tree full CI exited0: 333 unit tests plus78 game tests/48 subtests. Selected006 strict validation admitted16 ENG +72 SCR with zero missing/errors/replay model calls; ENG remained engineering-only and SCR bounded descriptive. EN/KO PDFs were each10 pages. The earlier176/178 exit-1 and two lost-original unit RED receipts remain dated history; experiment packets were not corrupted by those QA losses. At this dated baseline, commit/push, clean Godot release build and production/browser verification were not done; it is not the current signal-explainer release receipt. G4/full G6 and efficacy/model-family/independent-gold/human-benefit/superiority/generalization/`C-RESULT` ceilings are not promoted by the new bounded release.
- [[wiki/reports/2026-10-14-npc-goal-recovery-design]] — **독립 검토 완료된 NPC 운영 시스템 설계**: PASS_FOR_USER_REVIEW; 게임 고정 목표, 자연어 의도 해석 + 기호 재계획, 실제 Godot 이벤트 폐루프, 권한·상태 신선도·claim/fact 분리, 대조군/지표/발언 출처 동결 기준; 프로토콜·구현·새 효능 결과는 미완료
- [[wiki/reports/2026-10-15-npc-goal-operation-implementation]] — **historical D-082 unpublished follow-up**: corrected bilingual claim/authority/navigation scope; its EN/KO 10-page make, strict NPC002, focused tests and visual passes are dated history, not current006 release approval. Actual OpenCode review did not execute; the later user-required actual Codex review replaces that route, with current selected-commit readiness recorded above. Jev remains advisory `proposal_only`; no efficacy/independent-gold/human-benefit promotion.
  - 설명용 단일 HTML: `neuro-symbolic-interactive-game-research-2026/_workspace/current/ui/npc-operating-system-brief/index.html` — 기존/제안 구조, 단계 예시, Codex 그림 2장 내장; 새 NPC 구현·효능 결과 아님
- [[wiki/reports/2026-10-14-paper-experiment-optimization]] — **current paper/game revision (D-075)**: bounded 2025–2026 primary-source refresh (58 records), EN/KO evidence-scoped methods paper, frozen E1 reproduction (121 = 85 + 36; 11/11 CSVs), non-pooled regime SVG, fresh r2 game crops, opt-in bounded local receipts, and explicit remaining author/submission boundaries
- [[wiki/reports/2026-09-18-d073-detective-loop-trace-mirror-and-release]] — **current game track (D-073)**: Aside deep research ×2 filed as intake; hash-bound `EvaluationTrace` mirror + per-node commit-gate dashboard (explicit pass/fail/skipped/out-of-scope, no default state); case-file board, hint ladder, coach cards, slot-assembly deduction, paged end card, four-zone HUD; world stations/VFX/gesture clips; Higgsfield case-v1 pack + evidence-desk GLB; `SL-PLAY-EVAL-001` 52/52 core + 4/4 extension; production `dpl_BkguPJPErtawmhjxU5cvg97PBsiq`
- [[wiki/reports/2026-09-06-paper-game-factcheck-and-release]] — bounded primary-source fact-check, bilingual claim-scope corrections, dashboard predicate accounting, and combined paper/game release

- [[wiki/sources/original-drive-research-plans]] — synthesis of all five supplied Markdown sources
- [[wiki/sources/2026-model-and-method-evidence]] — Scrapling and primary-source model/method snapshot
- [[wiki/reports/2026-08-12-research-synthesis]] — unified research direction and remaining risks
- [[wiki/reports/2026-08-12-trace-rpg-academic-stage-02]] — journal target, 36-source shortlist, and empirical claim boundary
- [[wiki/reports/2026-08-12-trace-rpg-academic-stage-03]] — fail-closed claim audit and IEEE ToG IMRaD outline
- [[wiki/reports/2026-08-12-trace-rpg-academic-stage-04]] — bilingual IEEE draft, deterministic pilot, and evidence boundary
- [[wiki/reports/2026-08-13-trace-rpg-academic-stage-04.5-and-05]] — superseded Stage 4.5 pass/correction trail and still-valid Stage 5 citation-identity gate
- [[wiki/reports/2026-08-13-trace-rpg-academic-stage-06]] — ToG peer-review simulation; user accepted the Full Paper revise-and-resubmit game-track direction
- [[wiki/reports/2026-08-13-trace-rpg-sealed-lighthouse-game-track]] — game track baseline: Godot 4.7.1 authored fixtures, immutable v5 render evidence, Cycle-3 public-safe presentation/Web release, and bounded G4/G6 status
- [[wiki/reports/2026-08-21-sealed-lighthouse-feel-and-higgsfield-ui]] — feel/연출 deepening baseline: D-034/D-035 Higgsfield curated UI art lane, narrow-tutorial fix, first 2026-08-21 Vercel redeploy
- [[wiki/reports/2026-08-21-guided-repair-and-diegetic-ritual]] — guided repair operator ρ(a,E) with per-arm×class designed-fixture results, diegetic verdict ritual/ledger voice, D-036 texture lane, L1–L9 limitations, 45 verified references, second 2026-08-21 deploy + clean tagged re-lock
- [[wiki/reports/2026-08-28-balance-probe-input-telemetry-and-motion-lane]] — **current game + academic track**: D-037 input→visible telemetry + 9-check contract (49/49), D-038 archetype balance probe `SL-BALANCE-PROBE-001` (5 rotations, G2 replacement measurements, structural guard findings), D-039 Mixamo/Blender motion intake lane with raw-source guard; QA hash-drift corrections; G2–G8 remain FIX
- [[wiki/reports/2026-09-02-aside-feedback-fun-contribution-legibility-and-page-recomposition]] — **current game + academic track (D-061/D-062/D-063)**: Aside search-grounded feedback filed as intake; presentation-only contribution readout (CASE CHAIN, `CONTRIBUTION #N`, `RULE LEARNED`, two-part receipt) with fail-closed fact-label allowlist, `SL-PLAY-EVAL-001` 12/12 → 52/52, and refreshed captures; threshold-free `SL-HYP-001` study-owner protocol + GDD §11 (B-014–B-017); contribution-first paper recomposition (EN/KO 8pp, deterministic single-column Fig. 1 + ledger band, causal Godot sequence, S52–S56); concurrent-session collisions resolved
- [[wiki/reports/2026-08-13-trace-rpg-academic-stage-06-to-10]] — academic stage history: bilingual revision, 42-source identity gate, 42/42 claim re-audit, and 2026-08-14 clean tagged recapture
- [[wiki/reports/2026-09-03-paper-game-readout-figure-readme-and-reference-recheck]] — **current game + academic track (D-066–D-069)**: Fig. 3 playable-readout panels with frozen shot receipts, corrected KO spacing, presentation-flow prose, 55-entry reference cross-check (48 VERIFIED / 7 PREPRINT / 22 rate-limited) with entry-derived fail-closed totals and the S53 source conflict preserved, the image-first root README, and the production dashboard at the site root
 insert after
- [[wiki/reports/2026-09-18-aside-evidence-review-game-paper]] — Aside 기반 근거 리뷰: engineering conformance와 player/model efficacy를 분리하고, trace semantics·human study·confirmatory repair의 두 사이클 개선안 제시
- [[maintenance-log]] — wiki and Graphify maintenance decisions

## Prompt/output ingest

- [[wiki/sources/2026-08-12-075859-drive-download-20260812t074907z-1-001-ai-researc]] - drive-download-20260812T074907Z-1-001 의 파일내용을 모두 파악하고 $ai-research-skills 이용해서…

- [[wiki/queries/2026-08-12-075859-drive-download-20260812t074907z-1-001-ai-researc]] - drive-download-20260812T074907Z-1-001 의 파일내용을 모두 파악하고 $ai-research-skills 이용해서…

- [[wiki/sources/2026-08-12-081137-sci-sci-e]] - 중요한점은 논문의 타깃은 sci, sci-e 급 저널을 타깃으로할꺼야

- [[wiki/queries/2026-08-12-081137-sci-sci-e]] - 중요한점은 논문의 타깃은 sci, sci-e 급 저널을 타깃으로할꺼야

- [[wiki/sources/2026-08-12-093240-prompt]] - 깃로그확인하고 오류없도록 푸시. 그리고 개선작업 두번 진행해서 푸시해

- [[wiki/queries/2026-08-12-093240-prompt]] - 깃로그확인하고 오류없도록 푸시. 그리고 개선작업 두번 진행해서 푸시해

- [[wiki/sources/2026-08-12-112804-academic-research-pdf]] - 논문내용 강화하고 포맷도 개선하자. 연구내용을 $academic-research 작성하고 pdf 생성까지 실험결과 포함해서 작성해 결론까지

- [[wiki/queries/2026-08-12-112804-academic-research-pdf]] - 논문내용 강화하고 포맷도 개선하자. 연구내용을 $academic-research 작성하고 pdf 생성까지 실험결과 포함해서 작성해 결론까지

- [[wiki/sources/2026-08-12-113016-prompt]] - 확정

- [[wiki/queries/2026-08-12-113016-prompt]] - 확정

- [[wiki/sources/2026-08-12-114820-prompt]] - 승인

- [[wiki/queries/2026-08-12-114820-prompt]] - 승인

- [[wiki/sources/2026-08-12-151131-prompt]] - ㄱㄱ

- [[wiki/queries/2026-08-12-151131-prompt]] - ㄱㄱ

- [[wiki/sources/2026-08-13-024518-continue]] - continue

- [[wiki/queries/2026-08-13-024518-continue]] - continue

- [[wiki/sources/2026-08-13-081610-interview-game-studio-harness]] - interview 게임트랙에 실험용 게임을 $game-studio-harness 기반으로 구성하고, 규칙파일에 워스프세이스 최신화하도록 추가하…

- [[wiki/queries/2026-08-13-081610-interview-game-studio-harness]] - interview 게임트랙에 실험용 게임을 $game-studio-harness 기반으로 구성하고, 규칙파일에 워스프세이스 최신화하도록 추가하…

- [[wiki/sources/2026-08-13-081911-god-tibo-imagen]] - 컨셉과 리소스도 $god-tibo-imagen 이용해서 컨셉등을 다 설정할수있도록해

- [[wiki/queries/2026-08-13-081911-god-tibo-imagen]] - 컨셉과 리소스도 $god-tibo-imagen 이용해서 컨셉등을 다 설정할수있도록해

- [[wiki/sources/2026-08-13-085617-prompt]] - 비 플랜

- [[wiki/queries/2026-08-13-085617-prompt]] - 비 플랜

- [[wiki/sources/2026-08-13-085724-prompt]] - 권장대로 진행하자

- [[wiki/queries/2026-08-13-085724-prompt]] - 권장대로 진행하자

- [[wiki/sources/2026-08-13-085828-prompt]] - 이중 트랙으로 진행

- [[wiki/queries/2026-08-13-085828-prompt]] - 이중 트랙으로 진행

- [[wiki/sources/2026-08-13-093342-prompt]] - 비 권장대로 진행

- [[wiki/queries/2026-08-13-093342-prompt]] - 비 권장대로 진행

- [[wiki/sources/2026-08-13-113058-prompt]] - 실험 동작하고 캡쳐이미지 추가

- [[wiki/queries/2026-08-13-113058-prompt]] - 실험 동작하고 캡쳐이미지 추가

- [[wiki/sources/2026-08-13-125906-godot]] - godot 게임과 클로드세션으로 완료한 게임을 리소스와 몰입 연출중심으로 디밸롭하고 리소스를 풍요롭고 집중할수있는 형태로 가공해. 웹으로 빌드…

- [[wiki/queries/2026-08-13-125906-godot]] - godot 게임과 클로드세션으로 완료한 게임을 리소스와 몰입 연출중심으로 디밸롭하고 리소스를 풍요롭고 집중할수있는 형태로 가공해. 웹으로 빌드…

- [[wiki/sources/2026-08-13-130053-prompt]] - 게임 플레이 씬의 주요 실험내용과 평가매트릭도 수행하고, 리드미에 업데이트후 깃푸시까지. 이미지와 표도 모두 첨부해서 푸시하자. 최신버전으로만…

- [[wiki/queries/2026-08-13-130053-prompt]] - 게임 플레이 씬의 주요 실험내용과 평가매트릭도 수행하고, 리드미에 업데이트후 깃푸시까지. 이미지와 표도 모두 첨부해서 푸시하자. 최신버전으로만…

- [[wiki/sources/2026-08-13-131159-finally-you-must-try-to-research-for-research-pa]] - finally you must try to research for $research-paper-writing both english and k…

- [[wiki/queries/2026-08-13-131159-finally-you-must-try-to-research-for-research-pa]] - finally you must try to research for $research-paper-writing both english and k…

- [[wiki/sources/2026-08-13-141311-oauth-llm-codex]] - oauth 로 llm 사용가능하게 codex 디바이스 코드 입력으로 로그인할수있도록 기능도 추가

- [[wiki/queries/2026-08-13-141311-oauth-llm-codex]] - oauth 로 llm 사용가능하게 codex 디바이스 코드 입력으로 로그인할수있도록 기능도 추가

- [[wiki/sources/2026-09-05-142539-yolo]] - —yolo

- [[wiki/queries/2026-09-05-142539-yolo]] - —yolo

- [[wiki/sources/2026-09-05-144752-prompt]] - 논문과 게임의 근서와 페이퍼내용에 대해 팩트체크와 개선사항 개선해서 업데이트 적용후 배포까지

- [[wiki/queries/2026-09-05-144752-prompt]] - 논문과 게임의 근서와 페이퍼내용에 대해 팩트체크와 개선사항 개선해서 업데이트 적용후 배포까지

- [[wiki/sources/2026-09-05-145340-prompt]] - 진행해

- [[wiki/queries/2026-09-05-145340-prompt]] - 진행해

- [[wiki/sources/2026-09-06-003827-prompt]] - 이어서 진행해

- [[wiki/queries/2026-09-06-003827-prompt]] - 이어서 진행해

- (capture unavailable in checkout: `wiki/sources/2026-10-22-222444-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-222444-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-224103-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-224103-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-224434-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-224434-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-225244-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-225244-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-225321-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-225321-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-230028-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-230028-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-232633-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-232633-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-233038-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-233038-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-22-235602-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-22-235602-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-000436-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-000436-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-000538-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-000538-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-000623-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-000623-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-000638-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-000638-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-001018-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-001018-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-001141-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-001141-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-004316-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-004316-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-004444-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-004444-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-004445-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-004445-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-004449-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-004449-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-050222-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-050222-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-051127-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-051127-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085003-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085003-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085044-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085044-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085129-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085129-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085204-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085204-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085238-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085238-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085323-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085323-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085407-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085407-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-085644-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-085644-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-223131-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-223131-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-224506-model-deasdfas`) - /model deasdfas

- (capture unavailable in checkout: `wiki/queries/2026-10-23-224506-model-deasdfas`) - /model deasdfas

- (capture unavailable in checkout: `wiki/sources/2026-10-23-225314-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-225314-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-225428-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-225428-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-225538-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-225538-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-225623-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-225623-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-23-225814-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-23-225814-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/sources/2026-10-24-154756-system-instructions`) - ## System Instructions

- (capture unavailable in checkout: `wiki/queries/2026-10-24-154756-system-instructions`) - ## System Instructions

## Native runtime comparison — 2026-10-26

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison]] — **현재 작업본: 한영 각14쪽 / GPT 신원 검증 확장 STOPPED**. 별도20행 계획은 배정1·native 프로세스1·신원 검증0·미실행19로 중단됐고, 차단된 repair2회·커밋0·fresh replay NOT_RUN을 보존했다. 원래8행의 목표5/8·host23·unsafe0/16과 데이터 해시는 불변·비합산이다. 요청명은 실제 모델 신원이 아니며 비용·실제 credit/현금은 unknown이다. 새 GPT 비교·온톨로지 효과·A/C는 미입증이다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Subscription continuation preflight / 구독 재개 사전점검 — 2026-10-28]] — Codex OAuth 로그인과 자동 충전 OFF는 읽기 전용으로 확인했지만, 응답별 제공자 신원과 구독 한도 초과 시 크레딧 차단은 미확인이다. 신규 비교 실행·구매·설정 변경은 없고 과학 목표는 여전히 NOT_MET이다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#One authorized OAuth diagnostic / 승인된 OAuth 단일 진단 — 2026-10-28]] — 사용자 승인 후 OAuth 진단 1회, 응답 도착·제공자 모델 신원 미확인으로 중단. 실제 비용·크레딧 소모는 unknown, 게임 비교 0회다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Strict identity-first investigation / 신원 우선 원인 조사 — 2026-10-28]] — 사용자 A 선택: 신원 검증 우선. 로컬 가짜 헤더 양성·누락 음성 대조는 기대대로이나 실제 OAuth 제공자 신원·revision은 여전히 미확인이다. 무리스너 음성 대조의 재연결은 별도 강제 시간 제한이 필요함을 보였다. 신규 실모델 호출·게임 비교는 없다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Header-presence design and synthetic classifier / 헤더 존재 관측 설계 — 2026-10-28]] — HTTP·SSE 관측 지점을 구분해 개인정보 최소화 설계를 기록했다. 독립 가짜 분류기 검증은 통과했지만 수정된 Codex나 실제 OAuth 응답은 시험하지 않았고 신원·revision은 미확인이다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Fresh user-requested real diagnostic / 사용자 요청 실제 진단 — 2026-10-28]] — 새 OAuth 진단 1회, 응답 성공이나 제공자 모델 신원 미확인. 실제 비용 unknown, 게임 실행 0회이며 기존 cohort와 합산하지 않는다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Experiment recovery route assessment / 실험 재개 경로 평가 — 2026-10-28]] — Codex app-server는 응답별 긍정 신원 확인을 제공하지 않는다. 소스 계측 빌드와 별도 Ollama 탐색 코호트의 전제·한계를 기록했으며 신규 실험은 없다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Real local fixed-game feasibility / 실제 로컬 고정 게임 실행 — 2026-10-28]] — 사용자 승인 후 로컬 모델 2종·표현 2종의 실제 고정 게임 4회 실행; 목표 0/4, 응답 적격 1/4. 탐색 관찰만 한영 부록에 반영했고 GPT 비교·온톨로지 효과는 미입증이다. 원본 패킷의 개인 경로는 외부 공개 전 정제가 필요하다.
  - 2026-10-29 재개: 모의 헤더·오류 노출을 수정하고 한정 회귀 테스트 및 요청 상관관계 모의 테스트 5개를 통과했으나, 최종 소스 전체 빌드와 실제 전송 1회 강제·엄격한 입장 판정·전 과정 개인정보 보호는 미검증이다. 독립 검토는 실제 제공자 진단 NO-GO; 추가 실제 모델·게임 실행은 없다. 현재 여유 16 GiB, 빌드 하한 10 GiB.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Offline core check and CLI build / 오프라인 코어 검사와 CLI 빌드]] — **현재 오프라인 재개:** 네트워크 차단 환경의 수정 소스 `codex-core` 라이브러리 검사는 exit0(경고5); 실제 CLI 빌드는 600초 제한으로 미완료다. 선택 소스 해시와 실패 이력을 기록했다. 신원·단일 전송·개인정보·엄격 admission은 NO-GO이며 새 GPT 실험은 없다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Codex MCP static review / Codex MCP 정적 검토]] — 실제 Codex MCP 읽기 전용 정적 검토 **NO-GO**: 신원 불일치·미확인에도 완료 이벤트가 전달될 수 있으며 fixture는 해당 경우 성공을 기대한다. 요청 상관관계·단일 전송·전체 개인정보 보호는 미검증이다. 검토 추론 비용은 unknown, 새 게임 실험은 없다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Three requested GPT variants / 요청된 GPT 모델 세 종]] — 요청 세 모델의 동일 조건 계획은 12회, **실제 실행 0회**다. 오프라인 계측 CLI 빌드와 한정 헤더 누출 회귀는 통과했으나 전체 fixture는 실패했다. `response.model`의 실제 OAuth 제공 여부·요청 결속·단일 전송·전체 개인정보 보호가 미검증이어서 실험 NO-GO다.
  - [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Response identity retry / 응답 신원 재시도]] — 모의 `response.model` 출력 비노출 검사 1개·2 subcases PASS. 기존 Python 판정은 전체 stderr와 자체 복사한 요청 해시를 사용하므로 실제 요청·응답 결속 증거가 아니다. 중복 JSON 키·응답 ID·실제 OAuth 신원은 미해결; 새 모델 실험 0회·NO-GO다.
  - [이전 13쪽 작업본 감사](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/codex-identity-20261026/public-results-v1/verification-final.json): 영향220 tests+591 subtests·Ruff·당시 PDF13/13쪽과 보충1/1쪽, 참고문헌10–11쪽/기존그림12쪽/신원표13쪽 분리, Type3·glyph 누락·overfull·미정의 참조0. 최초FIX2건과 RED118 실패 항목을 보존하고 중첩 metadata/삭제 회귀로 닫았다. 한정 standards closure 및 Python/spec fallback은 PASS지만 전용 Python 검토429는 UNAVAILABLE, 과학 목표는 NOT_MET다. 이 감사는 새 14쪽 작업본의 전체 릴리스 검증이 아니다.
- [공개 출판 검증](../neuro-symbolic-interactive-game-research-2026/research/runtime-model-swap-20261024/codex-live-20261026/public-results-v1/publication-verification.json)은 working-tree185 tests+326 subtests·한영 본문 각10쪽/보충 각1쪽·visual134 receipts/10 SVG/22 double-regeneration·crosswalk5 contributions/58 references/9 topics/3 experiment+1 engineering·PDF/AUX label/인용번호 일치를 기록한다. 공개66파일 선택본의 격리 CI도 전 항목 PASS: 단위528 tests·game-track83 tests+48 subtests, source commit `b4a4abd`/tree `820833702716ca57cc3b1d0684de6a568b75d59a`. 원격 전송은 Git ref로 별도 확인하며 hosted CI 통과를 뜻하지 않는다. 초기 보충 FIX4건은 한정 fallback PASS로 닫았고 실패 gate·증거·글자 크기를 보존했다. 현재 실측과 과거 native=0 계획·단일 개발 사례·E1/E2/E3/NPC·주입 QA·미실행 whole-game 패널은 합산하지 않는다. 동결 prelaunch pending은 현재 admission 판정이 아니며 일반 재배포 license는 미확인이다. A/C 확증·효능·모델 순위·player benefit은 미입증이다. 새 보고서에 공개 근거와 그림·표·본문/보충 PDF·TeX 경로를 연결했다.
## Prospective two-track pilot — 2026-11-03

- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Post-review correctness checks / 검토 후 정확성 검사]] — **180개 계획·180개 차단·새 추론 0개, NOT_RUN/BLOCKED·NOT_MET.** 네 실제 검토 결함을 회귀 23실패에서 수정했으며 prospective 193검사, 기존 결정적 fixture76개+32subtest, 실제 task/corpus 5개·9,346파일 검사는 통과했다. 생성기와 독립적인 한영 manuscript/README 수치 검사도 통과했다. 현재 source still/PDF14·14쪽은 갱신했지만 browser pointer-lock 오류5개, 기존 출판 계약4실패, visual-manifest 실패와 전용 reviewer429 UNAVAILABLE을 보존한다. 모델 신원·no-credit·격리·activation과 과학적 비교는 미입증이며 최종 전체 gate는 별도 영수증으로만 판정한다.
- 최종 단회 전체 gate는 **exit1/FAIL**: unit578개에서5failure·2error·1skip, 전체Ruff31오류, identity-extension 입력의 visual-manifest 누락이다. Project integrity/crosswalk/game-track/wiki 등 나머지 gate의 통과와 구분한다. 전체 실행 후 원본12624·canonical352·환경1611파일과 기존 media의 byte 보존은 PASS다. [최종 증거 원장](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-03-prospective-pilot/final-verification.json)은 AC1/AC7 MET와 나머지 partial/unresolved/FAIL을 분리하며 과학적 비교 완료를 주장하지 않는다.
- [[wiki/reports/2026-10-26-fixed-game-native-runtime-comparison#Post-gate engineering and publication remediation / 전체 검사 잔여 결함 보완 — 2026-11-05]] — [2026-11-05 보완 검증 원장](../neuro-symbolic-interactive-game-research-2026/_workspace/current/qa/releases/2026-11-03-prospective-pilot/remediation-plan-and-verification-20261105.json)은 이전 `final-verification.json`을 보존한 채 Unit gate 실패·오류, 전체 Ruff 31건, 신원 확장 TeX의 visual-manifest 등록 및 booktabs 계약, 한영 출판 의미·프레젠테이션 계약 4건과 한글 표 bbox 충돌을 모두 해결해 엔지니어링·출판·CI 게이트 전체 PASS를 기록한다(한영 본문 각14쪽/보충 각1쪽, visual 137 receipts/22 double-regeneration, 보호 파일 12,548개 무변경). 전향 180개 단위의 실제 모델 실행은 여전히 0건(180 차단, 과학적 목표 NOT_MET)으로 유지한다.

