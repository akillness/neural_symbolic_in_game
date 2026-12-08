---
title: TRACE-RPG Game Runtime, Experiment Factual Audit & Safe Legacy Cleanup
date: 2026-12-08
status: verified-canonical-clean
scope: Godot 4.7.1, src/nesy_game, IEEE Access EN/KO (19p/18p), Croissant v6, Slides, Bucket A1/A2 Cleanup
---

# TRACE-RPG Game Runtime, Experiment Factual Audit & Safe Legacy Cleanup (2026-12-08)

## 1. Parallel Live Execution & Factual Audit Summary

Four read-only parallel subagent audits executed live checks against [Godot 4.7.1](../../neuro-symbolic-interactive-game-research-2026/game-track/godot/), [src/nesy_game](../../neuro-symbolic-interactive-game-research-2026/src/nesy_game/), [IEEE Access EN/KO](../../neuro-symbolic-interactive-game-research-2026/paper/latex/venues/ieee-access/), and [Croissant 1.0 v6](../../neuro-symbolic-interactive-game-research-2026/research/green-supplements/croissant_trace_rpg_benchmark_v6.json):

- **Game Runtime & Godot 4.7.1 (`godot 4.7.1.stable.official.a13da4feb`):** Studio/concept/motion/player validators PASS; `108 passed, 55 subtests passed` (`0 failed`, `0 skipped`) across 13 runtime/Godot suites; live `run_p19_godot_benchmark()` (`120/120`, `5,000` ticks, `0` unsafe/leaks, `5/5` SHA-256 deterministic); live `soak_and_refusal_probe.tscn` (`1,600` ticks, `9/9` refusal codes, `11/11` isolated); live `balance_probe.tscn` PASS.
- **Core Kernel, KR Solvers, & Croissant v6:** `validate_project.py` PASS, `verify_paper_claims.py` PASS (`23/23` EN/KO + `1/1` supplement), `validate_contribution_crosswalk.py` PASS (`5` contributions / `58` references), `30/30` Croissant v6 SHA-256 checksums exact, offline KR solver tests `10/10` PASS (`clingo 5.8.3`, `z3-solver 5.5.0.0`, `rdflib 7.6.0`, `owlrl 7.6.2`) + `120/120` P18A equivalence.

## 2. Twelve Verified Factual / Precision Corrections Applied

1. **P19A Decision Parity vs. Fresh-Process SHA-256 (`sec_01`, `sec_02`, `sec_04`, `sec_05` EN & KO):** Clarified that `120/120` across the five authored worlds verifies exact multi-hop boolean `deny` decision parity (Python/Godot/oracle), whereas `5/5` episode SHA-256 determinism measures fresh Godot process runs on uniform 6-room benchmark rings. Full-kernel Python-vs-Godot terminal digest (`4b231017...`) parity holds on *The Sealed Lighthouse*.
2. **GDScript Benchmark Scope & `tab:p18a` Timing (`sec_02:108`, `tab:p18a` footnote):** Clarified `godot_phase6_multiworld_bench.gd` check #4 checks NPC room co-location rather than full $F_{\text{use}} \cup F_{\text{disc}} \subseteq K_t(\alpha)$, and `5.00 us` / `9.00 us` measures `_eval_multihop_case` at 1 us resolution.
3. **Playable 3D Slice Step 10 Idempotency vs. Archived `balance-archetypes.json` (`sec_04:93`, `tab:sl-playable-case`):** Preserved archived `balance-archetypes.json` (CI/manifest pinned) while explicitly distinguishing that current `sealed_lighthouse_machine.gd` makes repeat `reveal_hint` (step 10) strictly idempotent (`redisplay_no_mutation`), incrementing revision only on unguarded repeat `install_lens` (step 5, `rev 2->3`).
4. **P20 `Jaccard 0.0630` Scope (`sec_04:139`, `DATASHEET_v6.md`, `croissant_v6`):** Clarified `0.0630` is the mean *within-domain* S2/S3-leak vs. S4-hard-negative lexical overlap; true pairwise *cross-domain* mean Jaccard is `0.1199` (`0.0857--0.1530`).
5. **P15 `hybrid_rho_llm_k1` Initial Block Accounting (`sec_04:15,174`):** Fixed `40`/`22`/`20/22` double-counting (`llm_retargets=20` includes `18` resolved commits + `2` failed re-target blocks) to **`38`** initial blocks (`rho_k2` `18` + `hybrid` **`20`**: **`18/20`** resolved, `2` final blocks, `1` parse failure kept in denominator).
6. **P16A Knowledge-Violation Count (`sec_04:47`):** Updated `(102 vs. 90)` to exact replay counts (`98 vs. 83` blocked turns with knowledge violations out of `106 vs. 92` blocked turns; `103 vs. 90` raw `NPC_KNOWLEDGE_VIOLATION` instances).
7. **Beat 1 `LENS_UNREACHABLE` State Hash & Deflection Scope (`sec_04:89`):** Separated `rev=0` `f488d9c4...` holds (`reveal_hint` triggering `mira-safe-deflection-v1`) from `LENS_UNREACHABLE` (`rev 0->1`, `f488d9c4 -> f7a7a9e1`) and subsequent `acquire_object` refusal preserving `f7a7a9e1`.
8. **OWL 2 RL 60 Hz Cliff Scale Consistency (`sec_01:20`, `sec_03:114`):** Unified EN/KO descriptions: OWL 2 RL already exceeds 60 Hz (`16.67 ms`) at $R=8$ (`117.13 ms`, `0%` 60 Hz) and times out (`>20 s`) at $R \ge 128$.
9. **Study 1 `required_relic` Signature Breakdown (`sec_03:51`):** Fixed "five always-valid variants (140)" to `4` always-valid variants (`8` sigs, `128`), `1` conditionally valid `required_relic` variant (`2` sigs in `12/32` states; held in `20/32`), plus `1` stage-1 unlock (`1` sig, `16`) = `156` valid / `11` sigs.
10. **Study 1 A2 p95 & 20-Case Live-LLM Stress Test (`sec_03:82`):** Distinguished `0.312--0.315 ms` production closure p95 vs. `0.449--0.478 ms` reference BFS p95, and separated the live-LLM `gpt-5.6-luna`/`terra` 20-case stress test from the zero-LLM audit sentence.
11. **P19A Authored Probes (`sec_04:113`):** Fixed "24 procedural instances per world" to "24 authored probes per world".
12. **Croissant v6 Metadata (`croissant_trace_rpg_benchmark_v6.json:6`):** Fixed stale `"Z3 5.4.1.0"` -> `"Z3 5.5.0.0"` and updated `DATASHEET_v6.md` FileObject checksum (`5d6dfe3065952523b5f76ad1f6c06cd34a759b0f2198893ffa2d5d75648f1e8e`, `7491 B`).
- **Presentation Sync:** Applied matching precision fixes across [trace-rpg-ieee-access-slides.html](../../neuro-symbolic-interactive-game-research-2026/docs/slides/trace-rpg-ieee-access-slides.html) and [trace-rpg-ieee-access-script.md](../../neuro-symbolic-interactive-game-research-2026/docs/slides/trace-rpg-ieee-access-script.md) (headless Chromium verified `14` slides, bi-directional popup sync, `0` errors).

## 3. Safe Legacy Cleanup & Immutable Source Restoration

- **Restored Immutable Source (`AGENTS.md`):** `git checkout -- drive-download-20260812T074907Z-1-001/` restored all 5 immutable research plan files cleanly.
- **Bucket A1 Removed (`63` untracked/gitignored entries + `29` `.DS_Store` + `5` empty dirs + untracked `RodinBridge` `312 KB`, `630.54 MB` freed):** Disconnected QA/verified-run `.godot/` caches & rig duplicates, stale root `graphify-out/`, 3 exact-duplicate PDFs in `research/abstract-comparison/`, `llm-wiki/graphify-out/{2026-*,cache}` & `llm-wiki/.graphify/`, untracked `comment.cut` & `ieee-access/photos/`, `.omc/`, `dist/`, `runs/`, while preserving `.ouroboros/seeds/`, `llm-wiki/graphify-out/graph.json`, `prompts/graph.json`, and active `game-track/godot/.godot/`.
- **Bucket A2 Removed (`~57 MB` tracked zero-ref legacy via `git rm -rf`):** `gemini-code-1794662522789.svg`, superseded `docs/slides/trace-rpg-fdg-presentation.html`, root `exploratory_progress_dashboard.py` + `exploratory_signal_progress.json`, `2026-12-02-fdg-overleaf-split/`, `npc-web-v5-*.png`, `npc-web-current-20261015-r{3,4}`, `npc-runner-v4-{engineering,engineering2,screening}`, `npc-runner-cutover`, `npc-v5-dry-admission-001`, `npc-implementation-2026-10-15`, `npc-independent-tamper-v5-001`, `ledger-dock-compact-2026-10-15`, `npc-model-default-observation-20261015.json`, `npc-runner-native`.
- **Bucket B & C Preserved:** Kept CI-coupled legacy venues, `paper/latex/{en,ko}/`, `croissant_v1..v5`, `balance-archetypes.json`, `verified-run-001..004` tracked receipts, `llm-wiki/raw/`, and private `reviewer-source.json`.

## 4. Verification Matrix & Overleaf Sync

- `make ieee-access`: EN `19p` (`0` err, `0` Type 3), KO `18p` (`0` err, `0` Type 3); standalone ZIPs rebuilt & cold-compiled in `/tmp` (`19p`/`18p`, `0` Type 3).
- Live Overleaf sync via `aside repl` `DataTransfer`: EN (`6b11267bf463398f6eca341f`) `err: "0"`, KO (`6b1126a8f6174f5515f1b5a8`) `err: "0"`.
- `reproduce_benchmark.py --with-godot` (from rebuilt `neurips-db-supplemental-benchmark.zip`): `63/63` SHA-256, Croissant v2–v6 (`30/30`), live Godot `120/120` + `5,000` ticks PASS.
- `validate_project.py`, `verify_paper_claims.py` (`23/23` EN/KO + `1/1`), `validate_contribution_crosswalk.py`, `validate_visual_assets.py` (`246` receipts), `validate_game_track.sh` (`101 passed, 48 subtests`), `ruff check src tests scripts`, `lint_wiki.py ../llm-wiki` all PASS.
- `pytest -q --ignore=tests/test_ontology_evidence_map.py`: `1,916 passed, 4 skipped`; immediate isolated re-runs of the 2 sleep-window timeouts (`test_npc_engine_experiment.py` `10 passed, 58 subtests` + `test_local_python_timeout...`/`test_dashboard...` `2 passed`) + offline KR (`test_venue_phase6_kr.py` `10 passed, 0 skipped`) passed completely; `test_publication_presentation.py` (Node `playwright@1.65.0` geometry) remains scoped to hosted CI `playwright@1.65.0`.
- **Non-scientific advisory disclosure:** Jev (`--profile agy`) local `qev-0.8b-text-Q8_0` was unavailable (`fetch failed`), falling back to `api`/`typesafe`/`jev-1.14.0` (`tier: unvalidated`, `proposal_only`); no scientific claim relies on Jev. `TR01--TR06` (`N=0`) and `prospective-pilot-20261103` (`0/180`) remain excluded.
