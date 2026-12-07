# 2026-12-07 Citation Fact-Check, Bibliography Upgrade & Cross-Manuscript Remediation

## Scope and Workflow Provenance
- **Scope:** Full primary-source bibliographic audit across all `65` BibTeX entries (`58` keys `S01`–`S59` excluding `S09` in `neuro-symbolic-interactive-game-research-2026/paper/latex/references.bib` + `7` entries in `paper/latex/venues/_shared/venue_extra.bib`) and passage-level citation-context audit across all `9` EN/KO manuscripts (`Core en/main.tex` & `ko/main.tex`, `ieee-access`, `aiide`, `ieee-cog`, `fdg`, `aamas`, `elsevier-kbs-ec`, `ieee-tog`, `neurips-db`, and `_shared/` sections).
- **Workflow routing (`jeo-workflows` & Jev):** Executed `openspace`, `rtk` (`1.2.1`), `semble`, `jev` (`--profile agy`), and `mex-agent logging --json` (`significant`). On host `agy`, `local` (`qev-0.8b-text-Q8_0`) was unavailable (`fetch failed`); API fallback (`typesafe`, `jev-1.14.0`, `configuredModel: jev-latest`, `tier: unvalidated`, `proposal_only`) selected `academic-research` (`0.9183`), `research-paper-writing`, and `debugging`. Jev output is advisory only and is not scientific evidence or execution authorization.
- **Fact-check delegation:** Completed via four parallel read-only `self` subagents covering live bibliographic resolution (`S01`–`S26`, `S27`–`S59` + `venue_extra.bib`) and full-text citation-context auditing (`IEEE Access + Core`, `7 venues + _shared/`), followed by direct primary-source verification, synchronized fixes, full PDF rebuilds, and repository verification gates.

---

## 1. Live Primary-Source BibTeX Audit (`65/65` Valid; `0` Hallucinated)

- **Existence check:** All `65/65` entries resolved cleanly in Crossref, OpenAlex, Semantic Scholar, ACL Anthology, PMLR, IEEE Xplore, ACM DL, or publisher proceedings (`0` fabricated papers, `0` broken DOIs/URLs). Previously rate-limited keys (`S23`, `S39`, `S53`) verified cleanly.
- **Six preprints upgraded to archival proceedings (`48 → 54 VERIFIED`, `10 → 4 PREPRINT`):**
  1. `S26` (`wang2026tales`) → *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)*, pp. `37184--37201`, DOI `10.18653/2026.emnlp-main.1636` (also fixed 3rd author `Singh, Rishitosh Kumar`).
  2. `S44` (`buongiorno2026pangea`) → *Proceedings of the 17th International Conference on Computational Creativity (ICCC'26)*, pp. `425--434`, ISBN `978-989-54160-8-0`.
  3. `S52` (`feng2026agentrr`) → *Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE 2026)*, DOI `10.1145/3744916.3764538`.
  4. `S55` (`lin2026cotfaithful`) → *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)*, pp. `4597--4617`, DOI `10.18653/2026.emnlp-main.233`.
  5. `S58` (`schafer2026seldon`) → *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*, PMLR `306`, pp. `27915--27932`.
  6. `S59` (`zhou2025wall`) → *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR `267`, pp. `79092--79112`.
- **Remaining `4` preprints (`S02`, `S54`, `S56`, `S57`):** Checked live; no peer-reviewed archival proceedings publication found as of `2026-12-07`.
- **Additional BibTeX upgrades & additions:**
  - `S46` (`ren2024robots`): Updated to official ICLR 2024 OpenReview URL (`https://openreview.net/forum?id=m4dO5L6e5P`) and CoRL 2023 PMLR `229`, pp. `8746--8825` record consistency.
  - `akhtar2024croissant` (`venue_extra.bib`): Upgraded from DEEM'24 to *Advances in Neural Information Processing Systems (NeurIPS) 37: Datasets and Benchmarks Track* (`2024`), 31 authors (`33229--33252`, DOI `10.52202/079017-2610`).
  - Added `hoder2011muz` (`venue_extra.bib`, CAV 2011, DOI `10.1007/978-3-642-22110-1_36`) as the primary citation for Z3's $\mu Z$ Fixedpoint Datalog engine (previously attributed solely to `demoura2008z3`).
  - Minor metadata cleanups in `venue_extra.bib`: `alshiekh2018shield` (vol. 32, no. 1), `rebedea2023nemo` (publisher ACL), `gebru2021datasheets` (`Daum{\'e}, III, Hal`).
- **Metadata & validator synchronization:** Updated `research/academic-pipeline/stage-05-citation-verification.json`, `stage-05-citation-verification.md`, `reference-topic-crosswalk.csv`, `research/source-ledger.yaml` (`as_of: 2026-12-07`), `scripts/validate_contribution_crosswalk.py`, and `tests/test_citation_metadata.py` (`54 VERIFIED / 4 PREPRINT`). Updated `tab:artifact-directory-map` in `paper/latex/en/main.tex` and `paper/latex/ko/main.tex` accordingly.

---

## 2. Citation-Context Fixes & Padding Pruning Across All 9 EN/KO Manuscripts

### IEEE Access (`paper/latex/venues/ieee-access/sections/{en,ko}/sec_01..05*.tex`)
- **Result:** `47` unique keys / `107` instances in both EN and KO (`100%` bilingual key-set and instance parity; `9` padding citations removed: `S12, S13, S15, S24, S25, S26, S27, S28, S34`).
- **Critical/moderate attribution fixes:**
  - `S55` (adversarial chain-of-thought faithfulness attacks) moved off "structural state changes" (`sec_01`) onto prose-vs-execution divergence in `sec_05`.
  - Removed `S28` (affect recognition in interactive storytelling) from the LLM-judge critique claim (`sec_05`).
  - Table 1 (`sec_01`): Corrected `S03` Multi-Hop Closure to `--` (single-step reachability/reachability checks), corrected `alshiekh2018shield` and `S52` State-Blind Repair to `--` with explicit Table 1 footnote distinguishing reactive shields / trace replay-and-repair (`AgentRR`) from per-turn commit-boundary state-blind deterministic repair.
  - Separated `S38` (narrative planning in Dwarf Fortress) and `S41` (PANGeA LLM-driven turnkey RPG generation) out of "classical drama management".
  - Separated `S56` hash integrity guarantees from rule-based / KG / symbolic guardrails in both Table 2 and prose.
  - Added `hoder2011muz` alongside `demoura2008z3` whenever citing Z3 $\mu Z$ Fixedpoint Datalog.
  - Distinguished `S45` (pre-execution constraint refinement) from `S46`/`S48` (human/verbal conformal or failure-explanation feedback), regrouped `S20/S21/S53/S42/S54` accurately, scoped `S39` to STRIPS operator synthesis rather than commit-time repair, clarified `S51` SayCan affordance grounding vs external verifiers, moved `[S31, S33]` off Fleiss' $\kappa$/Krippendorff's $\alpha$ onto Wilson score CI / evaluation grounding, and added explicit `(proxy)` labels + Table 5 footnote in `sec_04`.

### Core EN/KO (`paper/latex/{en,ko}/main.tex`)
- **Result:** Retained all `58` unique keys (`69` instances in both EN and KO; `100%` parity) per Core `validate_contribution_crosswalk.py` pin.
- **Fixes:** Corrected `ko/main.tex` false 8-paper admissibility framing; scoped `S32`/`S35` strictly to future confirmatory player-trial metrics (`TR01--TR06`, `N=0`); split `S56`/`S59` cleanly and removed ungrounded Korean phrasing; separated `S38`/`S41`/`S45` comparators from adapted mechanisms; removed asymmetric `[S33, S34]` citation in KO; added explicit contrast wording separating `S45`/`S46`/`S48` from `S47` in Discussion opening paragraph while preserving `test_publication_semantics.py` parity checks.

### 7 Venues & `_shared/` (`aiide`, `ieee-cog`, `fdg`, `aamas`, `elsevier-kbs-ec`, `ieee-tog`, `neurips-db`)
- **Result:** `100%` EN/KO unique key-set parity across all manuscripts (`aiide` `30/30`, `ieee-cog` `30/30`, `fdg` `32/32`, `aamas` `33/33`, `elsevier-kbs-ec` `37/37`, `ieee-tog` `37/37`, `neurips-db` `37/37`, `0` unknown keys).
- **Fixes:** Created `_shared/sec_intro_gap_phase6.tex` & `_shared/ko/sec_intro_gap_phase6_ko.tex` and switched `elsevier-kbs-ec`, `ieee-tog`, and `neurips-db` onto them, resolving internal `DATASHEET_v5`/`v6` contradictions and removing phantom Phase-6 claims (`P18`–`P20`) from `aamas` (`sec_intro_gap_phase5*`). Updated `sec_eval_phase2_venue*` (`akhtar2024croissant`), `sec_neurips_db_body_phase6*` (`multi-hop reachability` → `multi-hop disclosure closure`), `sec_eval_kbs_phase6*` / `sec_eval_tog_phase6*` (`hoder2011muz` + Z3 $\mu Z$, `(proxy)` labels), removed `\cite` from `neurips-db` abstracts, and aligned EN/KO NeurIPS Checklist #1 and #12 citations.

---

## 3. Build & Verification Results (`2026-12-07`)

- **Core PDFs + Supplements (`latexmk`, `SOURCE_DATE_EPOCH`):**
  - `paper/latex/en/main.pdf` (`28p`), `en/traceability-supplement.pdf` (`1p`), `paper/latex/ko/main.pdf` (`26p`), `ko/traceability-supplement.pdf` (`1p`): all `type3=0`, `errs=0`, `overfull=0`.
- **IEEE Access + Standalone Overleaf Release (`_workspace/current/qa/releases/2026-12-06-ieee-access-overleaf/`):**
  - `ieee-access/main.pdf` (`17p`) and `ieee-access/main_ko.pdf` (`16p`): `type3=0`, `errs=0`, `0` body/table overfulls.
  - Rebuilt `TRACE-RPG-IEEE-Access-{EN,KO}.{pdf,zip}` + `SHA256SUMS`; verified cold compile of both ZIPs in isolated temp directories (`errs=0`).
- **7 Venue PDFs + Anonymous PDFs (`make check && make anonymous`):**
  - All `14` EN/KO PDFs and all `7` `main_anon.pdf` PDFs compiled with `type3=0`, `errs=0`, `overfull=0` (`ieee-tog` 9p/8p, `aiide` 7p/7p, `fdg` 10p/9p, `ieee-cog` 7p/6p, `aamas` 7p/6p, `neurips-db` 14p/12p, `elsevier-kbs-ec` 12p/11p).
  - `neurips-db` body page limit check: `References` / `참고문헌` starts at p.8 (`main.pdf`, `main_anon.pdf`) and p.7 (`main_ko.pdf`), within the `<=9`-page limit.
- **Claim & CI Gates:**
  - Restored `research/academic-pipeline/npc-goal-recovery/verified-run-006/validation-report.json` (previously dirtied by `make generated` against commit `06e991f` on `npc_agent_client.gd`) and refreshed `research/simulation/kg-ontology/latest/{evaluation-matrix.json,sha256-manifest.json}` (`input_receipts.source_ledger` hash only; metrics/SVGs/TeX tables unchanged).
  - `uv run python scripts/verify_paper_claims.py`: **`paper claims Layer A: PASS (exit 0)`** (`paper-en` 23/23, `paper-ko` 23/23, supplements 1/1 each).
  - `./scripts/verify_like_ci.sh`: `11/12` CI steps **PASS** (`Install locked environment`, `Ruff lint and format` [194 files], `Project integrity`, `Contribution and reference crosswalk` [5 contributions, 58 refs, 9 topics], `Editable visual and table sources` [246 receipts, 11 SVGs, 26 double-regenerated], `Offline experiment smoke`, `Harness structure` [15 agents, 3 skills], `Experimental game-track contracts` [101 passed, 48 subtests], `Deep-research result contracts` [14/14], `Survey artifact contract` [3/3], `Wiki lint` [0 issues]).
  - Within `pytest tests -q`: **`1,954 passed, 4 skipped, 1,605 subtests passed`** across all non-browser unit/publication suites. Only the two Playwright/Aside browser contract modules (`tests/test_ontology_evidence_map.py`, `tests/test_publication_presentation.py`, unchanged) failed locally due to host runtime mismatch (`which playwright` resolves to Python CLI instead of Node `playwright@1.65.0`; `NSG_BROWSER_BACKEND=aside` exited before observation locally). Hosted GitHub Actions CI provisions pinned `playwright@1.65.0` + Chromium on Ubuntu to execute those two browser contract modules.

- **Quarantine preserved:** `TR01--TR06` (`N=0`) and `prospective-pilot-20261103` (`0/180`) remain non-pooled and unpromoted; pre-existing working-tree deletions in `drive-download-20260812T074907Z-1-001/` remain untouched/unstaged.
