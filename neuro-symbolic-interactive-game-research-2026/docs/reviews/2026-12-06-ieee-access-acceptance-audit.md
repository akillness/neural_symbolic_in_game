# IEEE Access Manuscript Revision & Acceptance-Readiness Audit (2026-12-06)

- **Target Venue:** *IEEE Access* (Multidisciplinary, Rapid Review, Open Access Journal — `ACCESS_latex_template_20260513` format)
- **Manuscripts Audited:**
  - EN: [main.tex](../../paper/latex/venues/ieee-access/main.tex) · [main.pdf](../../paper/latex/venues/ieee-access/main.pdf) (**15 pages**, `2,224,653 B`)
  - KO: [main_ko.tex](../../paper/latex/venues/ieee-access/main_ko.tex) · [main_ko.pdf](../../paper/latex/venues/ieee-access/main_ko.pdf) (**14 pages**, `8,396,685 B`)
- **Reference Benchmark Used for Structural Review:** Weir et al., *Ontologically Faithful Generation of Non-Player Character Dialogues* (**KNUDGE**, EMNLP 2024, [02-ontologically-faithful-npc.pdf](../../research/abstract-comparison/02-ontologically-faithful-npc.pdf))

---

## 1. Summary of Improvements Applied (Round 1 + Round 2 Polish)

| Area | Before Revision | After Revision | Files Updated |
|---|---|---|---|
| **Abstract (EN & KO)** | 195 EN words / 12 short sentences opening with a scenario duplicating Intro ¶1, focused mainly on E1 (`416`) and ending without stating Godot replay results. | **226 EN words** (KO 984 chars / 208 words) using KNUDGE-style structure: immediate system declaration → **3 numbered runtime requirements `(1)(2)(3)`** → 7-predicate/8-role architecture → strongest non-pooled results (`416` E1 `260→0`, `1,080` cross-solver `0` mismatch $\le 0.354$ ms, `105` Claude 5.5 `15/15` zero-leak, `21/21` Godot & `5,000` soak `0` unsafe, `1,200` EN/KO `97.17%`) → explicit declared-action & $N{=}0$ human-eval scope boundary. | [main.tex](../../paper/latex/venues/ieee-access/main.tex), [main_ko.tex](../../paper/latex/venues/ieee-access/main_ko.tex) |
| **Page-1/2 Visual Hook** | No figure on Pages 1–3; first figure (`fig_architecture`) landed on Page 4. | Added deterministic 1-column vector teaser **`Fig. 1`** (`fig_teaser_boundary.{svg,pdf}`, `0` Type 3 fonts via Ghostscript outlining) right in Section I illustrating `DISCLOSE(vault_code)` under 2-hop closure before ($q_t{=}1$) and after ($q_t{=}2$) a milestone. Updated `package_sources.py` to bundle `figures/fig_teaser_boundary.pdf`. | [make_teaser_figure.py](../../paper/latex/venues/ieee-access/make_teaser_figure.py), [package_sources.py](../../paper/latex/venues/ieee-access/package_sources.py), `sec_01_intro_related*.tex` |
| **Broken Cross-Refs & Intro Flow** | `C2` pointed to `Table I` (`tab:prior-comparison`); `C5` pointed to `Sec. VII` (`sec:discussion`); Organization ended with a forced acronym-expansion sentence. | Fixed `C2` → `Tables~\ref{tab:p18a}--\ref{tab:p18b}`, `C5` → `Sec.~\ref{sec:eval_live_escape}`, `C1` → `Secs.~\ref{sec:method}--\ref{sec:runtime}`, `Figs.~\ref{fig:architecture}--\ref{fig:ontology-graph}`, `C4` → `Fig.~\ref{fig:engine-cutscenes}`. Moved every acronym expansion (`JSON`, `BFS`, `DAG`, `CLI`, `API`, `MAS`, `IRB`, `CI`) to natural first use. Sharpened KNUDGE contrast (*authoring-time* tree generation vs. *runtime* state authority) in Sec. II-A and clarified all columns in Table I. | `sec_01_intro_related*.tex` |
| **Section III / IV Split** | One overloaded Section III mixed state definition, 8-role ontology, 7-predicate verifier, $\rho$, Theorems 1–4, and ASP/Z3/OWL 2 RL. | Split cleanly into **Sec. III (`sec:method`): Problem Formulation and Eight-Role Game Ontology** (with explicit task mapping $(c_t,a_t)\mapsto(\mathrm{ok},E,c_{t+1},\ell_t)$ and full Table II column definitions) and **Sec. IV (`sec:runtime`): Verifiable Runtime Architecture, Guided Repair, and Formal KR**. | `sec_02_method_formal*.tex` |
| **RQ1–RQ5 Framing, Table Legends, & Qualitative Analysis** | Non-contiguous study codes (`E1`, `A1--A4`, `P1--P5`, `P9`, `P11--P20`) without top-level RQ mapping; abbreviated columns in P15/P16A/P17 tables; no qualitative trace walkthrough section. | Added **RQ1–RQ5** taxonomy in Sec. V (`sec:methodology`) and subsection headers; added artifact-continuity note to Table V (`tab:eval-ladder`); added explicit column legends to `tab:p15-mas`, `tab:p16a-factorial`, `tab:p17-escape`; added **Sec. VII-E (`sec:qualitative`)** analyzing three source-grounded trace patterns (multi-hop leak interception, $\rho$ vs. Theorem 2 hold, Stage-1/Stage-2 complementarity). | `sec_03_eval_det_kr*.tex`, `sec_04_eval_live_engine_escape*.tex`, `sec_05_discussion_conclusion*.tex` |

---

## 2. Ten-Point IEEE Access Acceptance-Readiness Scorecard

IEEE Access evaluates submissions primarily on **technical soundness, methodological rigor, completeness of validation, reproducibility, and clear presentation** (without requiring subjective novelty hype over solid engineering/scientific merit).

| # | IEEE Access Acceptance Criterion | Status | Observed Evidence & Assessment |
|---|---|---|---|
| 1 | **Scope Fit (Multidisciplinary Engineering & CS)** | **PASS** | Explicitly integrates LLM action generation, formal verification (`Clingo`, `Z3`, `OWL 2 RL`), runtime security shielding, and real-time 60/120 Hz Godot 4.7.1 engine testing. |
| 2 | **Abstract & Title Compliance** | **PASS** | EN abstract = **226 words** (within 150–250 guideline), 0 citations, 0 undefined acronyms, non-pooled headline numbers, explicit boundaries. Index terms strictly alphabetical. |
| 3 | **Problem Formulation & Formal Rigor** | **PASS** | Explicit $(c_t,a_t)\mapsto(\mathrm{ok},E,c_{t+1},\ell_t)$ formulation, multi-hop closure Eq. (4), Theorems 1–4 (I1–I4), Horn encodings Eqs. (6)–(14), Proposition 1 semantic equivalence. |
| 4 | **Experimental Completeness & Non-Pooled Rigor** | **PASS** | Six-phase ladder (`RQ1–RQ5`) across independent denominators (`416`, `120`, `1,080`, `105`, `60`, `21`, `540`, `1,200`, `5,000` ticks) with Wilson 95% CIs, exact McNemar, Cochran's $Q$, Fleiss' $\kappa$ / Krippendorff's $\alpha$, and qualitative case walkthrough (`Sec. VII-E`). |
| 5 | **Honest Limitations & Threats to Validity** | **PASS WITH SCOPE NOTE** | `Sec. VIII-B` enumerates internal/external/construct/conclusion validity and five explicit non-claims. Quarantined `TR01--TR06` ($N{=}0$) and `prospective-pilot-20261103` (`0/180`) are never pooled or overclaimed. |
| 6 | **Human Evaluation Risk ($N{=}0$)** | **DEFENSIBLE FOR IEEE ACCESS** | Because the paper strictly frames its claims as **formal commit safety, multi-hop closure accuracy, and deterministic engine replayability** (explicitly disclaiming narrative quality, enjoyment, and UX in Abstract, Sec. VII-C, Sec. VIII-B, and Sec. IX), $N{=}0$ human evaluation is scientifically honest and acceptable for a formal-verification/systems submission—provided no UX benefit is claimed during peer review. |
| 7 | **Single-Vendor Attested API Risk** | **DEFENSIBLE WITH CORROBORATION** | Direct HTTPS API suites (`P15--P17`) cover Anthropic Claude 5.5 (Haiku/Sonnet/Opus); cross-family baselines (`GPT-OSS 120B`, `Gemini 4 Hydrogen`) are separated cleanly as unattested CLI tracks (`P11--P14`), and deterministic kernel/solver/Godot results (`E1`, `P18`, `P19`) are vendor-independent. |
| 8 | **LaTeX Typography, Fonts, & Parity** | **PASS** | EN **15p** / KO **14p**: `errors=0`, `Type3=0`, `body_overfull=0` (only `ieeeaccess.cls` template running-head lines `505.12177pt` / `9.2679pt`). Exact EN↔KO parity across 10 sections, 19 subsections, 3 subsubsections, 13 tables, 6 figures, 5 equations, 2 aligns, 55 citations, and all cross-references. |
| 9 | **Reproducibility & Standalone Build** | **PASS** | `package_sources.py` generated `TRACE-RPG-IEEE-Access-{EN,KO}.zip`; both passed isolated cold `latexmk -pdf` builds on top of the official IEEE Access template (`15p` EN / `14p` KO, `0` errors). `DATASHEET_v6.md` + Croissant 1.0 v6 (30/30 SHA-256) referenced. |
| 10 | **Pre-Submission Administrative Items** | **ACTION BEFORE PORTAL UPLOAD** | Outside LaTeX text: (a) confirm funding statement with Prof. Shinjin Kang (`\tfootnote`, currently no specific grant), (b) confirm 4-author order/ORCIDs/bios/photos with all co-authors, (c) confirm IEEE Access APC and Overleaf re-sync before Author Portal upload. |

---

## 3. Verification Receipts & Jev Advisory Record

- **Local LaTeX Build (`make -C neuro-symbolic-interactive-game-research-2026/paper/latex/venues ieee-access`):**
  - `main.pdf`: 15 pages, `2,224,653 B`, `Type3=0`, `errors=0`, `body_overfull=0`
  - `main_ko.pdf`: 14 pages, `8,396,685 B`, `Type3=0`, `errors=0`, `body_overfull=0`
- **Cold ZIP Verification (`/tmp/ieee-access-cold-{en,ko}`):** `COLD_EN_FINAL_OK` (15p), `COLD_KO_FINAL_OK` (14p).
- **Jev Advisory Review (non-scientific operational check):**
  - Profile: `agy` (`local` / `driver: qev` / `model: qev-0.8b-text-Q8_0` / `tier: local_calibrated`)
  - Verdict: `proposal_only` (`"would permit: All 4 questions met favorable directions above threshold"`, `addresses_task: yes 0.933`, `evidence_supports: yes 0.895`, `unrelated_changes: no 0.804`, `needs_clarification: no 0.954`)
  - Receipt v2: `178b633570f1969c45bbac939ffb5ee30a94ef0b31ea1444e03699fdde003779`
