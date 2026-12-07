#!/usr/bin/env python3
"""Write the deterministic editable-source manifest for tables and figures."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "visuals" / "source-manifest.json"

PAPER_FIGURE_GENERATOR = "scripts/generate_paper_figures.py"
PAPER_TABLE_GENERATOR = "scripts/generate_paper_results.py"
NPC_TABLE_GENERATOR = "scripts/generate_npc_paper_results.py"
DISCLOSURE_GENERATOR = "scripts/generate_disclosure_paper_results.py"
SIGNAL_GENERATOR = "scripts/generate_signal_explainer.py"
RUNTIME_COMPARISON_GENERATOR = "scripts/generate_runtime_comparison_publication.py"
PAIRED_FEEDBACK_GENERATOR = "scripts/generate_paired_feedback_figures.py"
MULTIHOP_ONTOLOGY_VISUAL_GENERATOR = "scripts/generate_multihop_ontology_visual.py"
ONTOLOGY_PAPER_USAGE = (
    "paper/latex/venues/_shared/sec_problem_arch.tex",
    "paper/latex/venues/_shared/ko/sec_problem_arch_ko.tex",
)
E1_PAPER_USAGE = (
    "paper/latex/venues/_shared/sec_eval_full.tex",
    "paper/latex/venues/_shared/ko/sec_eval_full_ko.tex",
)
MULTIHOP_ONTOLOGY_DATA = (
    "knowledge/ontology/trace-rpg-ontology.json",
    "scripts/venue_phase2_lib.py",
    "research/green-supplements/phase2_multihop_5world_results.json",
)
E1_BOUNDARY_DATA = (
    "research/academic-pipeline/gemini-review-20261113/results-v2/protocol.json",
    "research/academic-pipeline/gemini-review-20261113/results-v2/summary.json",
    "research/academic-pipeline/gemini-review-20261113/results-v2/rows.jsonl",
)
PAIRED_FEEDBACK_DATA = tuple(
    f"research/codex_feedback_pilot/public-v5/paired-model-comparison-20261110-v5-gpt-5.6-{model}/results.json"
    for model in ("luna", "terra")
) + ("research/codex_feedback_pilot/paired-model-comparison-20261110-v5-source.zip",)
PAIRED_FEEDBACK_STRATA = "paper/latex/generated/paired_feedback_strata.json"
RUNTIME_COMPARISON_DATA = (
    "research/runtime-model-swap-20261024/codex-live-20261026/public-results-v1/results.json",
)
RUNTIME_IDENTITY_EXTENSION_DATA = (
    "research/runtime-model-swap-20261024/codex-identity-20261026/public-results-v1/results.json",
    "research/runtime-model-swap-20261024/codex-live-20261026/public-results-v1/results.json",
)
DISCLOSURE_ROOT = "research/npc-disclosure/results-signal-explainer-20261023-r5"
DISCLOSURE_DATA = (
    "research/npc-disclosure/reveal-hint-expectations-v1.json",
    "research/npc-disclosure/reveal-hint-expectations-v1.sha256",
    *(
        f"{DISCLOSURE_ROOT}/{name}"
        for name in (
            "disclosure-trace.jsonl",
            "comparison-summary.json",
            "factual-summary.json",
            "metadata.json",
        )
    ),
    "src/nesy_game/disclosure.py",
    "game-track/godot/data/sealed_lighthouse.json",
)
KG_GENERATOR = "src/nesy_game/kg_ontology_simulation.py"
BALANCE_GENERATOR = "scripts/run_balance_archetypes.py"
CONFORMANCE_GENERATOR = "scripts/run_conformance_pilot.py"
EXTENDED_AUDIT_RESULTS = (
    "research/academic-pipeline/multi-error-repair-audit/results.json",
    "research/academic-pipeline/latency-scaling-benchmark/results.json",
    "research/traceability-scoring-20261023/seeded-control-audit-v1/results.json",
    "game-track/godot/docs/soak-and-refusal-probe-v1/results.json",
    "research/academic-pipeline/semantic-escape-filter-audit/results.json",
)
EXTENDED_AUDIT_RUNNERS = (
    "scripts/run_multi_error_repair_audit.py",
    "scripts/run_latency_scaling_benchmark.py",
    "scripts/run_traceability_seeded_audit.py",
    "scripts/run_soak_and_refusal_probe.py",
    "scripts/run_semantic_escape_filter_audit.py",
)
PLAYABLE_CASE_STUDY_DATA = (
    "game-track/godot/docs/latest/evaluation-matrix.json",
    "game-track/godot/docs/latest/balance-archetypes.json",
    "game-track/godot/docs/soak-and-refusal-probe-v1/results.json",
    "research/green-supplements/phase5_attested_claude_api_prospective_results.json",
)
GREEN_SUPPLEMENT_DATA = (
    "research/green-supplements/multihop_ontology_results.json",
    "research/green-supplements/audit_b_calibrated_results.json",
    "research/green-supplements/multiquest_live_results.json",
    "research/green-supplements/audit_b_live_results.json",
    "research/green-supplements/tr_human_eval_packet.json",
    "research/green-supplements/croissant_trace_rpg_benchmark.json",
    "research/green-supplements/croissant_trace_rpg_benchmark_v2.json",
    "research/green-supplements/croissant_trace_rpg_benchmark_v3.json",
    "research/green-supplements/croissant_trace_rpg_benchmark_v4.json",
    "research/green-supplements/croissant_trace_rpg_benchmark_v5.json",
    "research/green-supplements/phase2_multihop_5world_results.json",
    "research/green-supplements/phase2_multiagent_epistemic_results.json",
    "research/green-supplements/phase2_godot_live_closed_loop_results.json",
    "research/green-supplements/phase2_live_shield_and_multihop_results.json",
    "research/green-supplements/phase2_multisecret_escape_results.json",
    "research/green-supplements/phase3_procedural_multihop_scaling_results.json",
    "research/green-supplements/phase3_multiworld_godot_closed_loop_results.json",
    "research/green-supplements/phase3_live_multiagent_3family_results.json",
    "research/green-supplements/phase3_crossfamily_shield_90_results.json",
    "research/green-supplements/phase3_crossfamily_multisecret_escape_results.json",
    "research/green-supplements/phase4_unguided_multiagent_3family_results.json",
    "research/green-supplements/phase4_stateful_repair_90_results.json",
    "research/green-supplements/phase4_unguided_godot_closed_loop_results.json",
    "research/green-supplements/phase4_3family_multisecret_escape_results.json",
    "research/green-supplements/phase5_attested_closed_loop_mas_results.json",
    "research/green-supplements/phase5_attested_claude_api_prospective_results.json",
    "research/green-supplements/phase5_attested_unified_escape_results.json",
    "research/green-supplements/DATASHEET.md",
    "research/green-supplements/DATASHEET_v3.md",
    "research/green-supplements/DATASHEET_v4.md",
    "research/green-supplements/DATASHEET_v5.md",
    "src/nesy_game/multihop/__init__.py",
    "src/nesy_game/multihop/validator.py",
    "scripts/green_supplements_lib.py",
    "scripts/run_green_supplements.py",
    "scripts/compute_tr_alpha.py",
    "scripts/venue_phase2_lib.py",
    "scripts/run_venue_phase2_supplements.py",
    "scripts/venue_phase3_lib.py",
    "scripts/run_venue_phase3_supplements.py",
    "scripts/venue_phase4_lib.py",
    "scripts/run_venue_phase4_supplements.py",
    "scripts/venue_phase5_lib.py",
    "scripts/run_venue_phase5_claude_api.py",
    "scripts/build_neurips_supplement.py",
)

CONFORMANCE_TABLE_STEMS = (
    "accounting-guards",
    "adapter-accounting",
    "boundary-sentinels",
    "closed-boundary-regressions",
    "gate-conformance",
    "integrity-boundaries",
    "integrity-faults",
    "pilot-summary",
    "repair-arm-summary",
    "repair-arms",
    "repair-class-summary",
)


EVIDENCE_ROOT = (
    "_workspace/current/engineering/tech-verification/evidence/"
    "godot-4.7.1-20260813t115916z-sealed-lighthouse-render-v5"
)
# Frozen working captures for fig:playable-readout (illustration only; numbering is LaTeX-owned).
PLAYABLE_READOUT_SET = "paper/latex/captures/playable-readout-20261014-r2"
ENGINE_CUTSCENES_ROOT = (
    "_workspace/current/engineering/tech-verification/evidence/"
    "godot-4.7.1-20261113t151426z-paper-native3d-v1"
)
ENGINE_CUTSCENES_DATA = tuple(
    f"{ENGINE_CUTSCENES_ROOT}/{name}.json"
    for name in (
        "provenance",
        "source-files",
        "process-capture-metadata",
        "capture-verification",
        "public-path-projection-v1",
    )
) + tuple(
    f"{ENGINE_CUTSCENES_ROOT}/native3d/{stage}.{suffix}"
    for stage in ("arrival", "refusal", "authorized_hint", "ending")
    for suffix in ("png", "shot.json")
)


def receipt(relative_path: str) -> dict[str, Any]:
    path = ROOT / relative_path
    payload = path.read_bytes()
    return {
        "path": relative_path,
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
    }


def receipts(paths: Iterable[str]) -> list[dict[str, Any]]:
    return [receipt(path) for path in paths]


def visual_asset(
    asset_id: str,
    kind: str,
    *,
    rendered: tuple[str, ...],
    editable: tuple[str, ...],
    generator: str,
    data: tuple[str, ...] = (),
    used_by: tuple[str, ...] = (),
    publication_role: str | None = None,
    anchors: tuple[str, ...] = (),
) -> dict[str, Any]:
    return {
        "id": asset_id,
        "kind": kind,
        "rendered": receipts(rendered),
        "editable_sources": receipts(editable),
        "generator": receipt(generator),
        "data_sources": receipts(data),
        "used_by": list(used_by),
        **({"publication_role": publication_role} if publication_role else {}),
        **({"anchors": list(anchors)} if anchors else {}),
    }


def table_source(
    source_id: str,
    *,
    layouts: tuple[str, ...],
    generator: str | None,
    data: tuple[str, ...] = (),
    readable: tuple[str, ...] = (),
    rendered_in: tuple[str, ...] = (),
    anchors: tuple[str, ...] = (),
) -> dict[str, Any]:
    return {
        "id": source_id,
        "kind": "table",
        "layout_sources": receipts(layouts),
        "generator": receipt(generator) if generator else None,
        "data_sources": receipts(data),
        "readable_sources": receipts(readable),
        "rendered_in": list(rendered_in),
        "anchors": list(anchors),
    }


def build_manifest() -> dict[str, Any]:
    paper_usage = ("paper/latex/en/main.tex", "paper/latex/ko/main.tex")

    paper_assets = []
    for stem, asset_id, kind, data in (("fig_architecture", "paper-architecture", "diagram", ()),):
        base = f"paper/latex/figures/{stem}"
        paper_assets.append(
            visual_asset(
                asset_id,
                kind,
                rendered=(f"{base}.pdf", f"{base}.png"),
                editable=(f"{base}.svg",),
                generator=PAPER_FIGURE_GENERATOR,
                data=data,
                used_by=paper_usage,
                publication_role="current-figure",
            )
        )
    for stem, kind, anchor in (
        ("fig_state_signal", "diagram", "fig:state-signal"),
        ("fig_paired_feedback_flow", "chart", "fig:paired-feedback-flow"),
    ):
        base = f"paper/latex/figures/{stem}"
        paper_assets.append(
            visual_asset(
                stem.removeprefix("fig_").replace("_", "-"),
                kind,
                rendered=(f"{base}.pdf", f"{base}.png"),
                editable=(f"{base}.svg",),
                generator=PAIRED_FEEDBACK_GENERATOR,
                data=(*PAIRED_FEEDBACK_DATA, "scripts/generate_paper_figures.py"),
                used_by=paper_usage,
                publication_role="current-figure",
                anchors=(anchor,),
            )
        )
    paper_assets.append(
        visual_asset(
            "paper-runtime-comparison",
            "chart",
            rendered=(
                "paper/latex/figures/fig_runtime_comparison.pdf",
                "paper/latex/figures/fig_runtime_comparison.png",
            ),
            editable=("paper/latex/figures/fig_runtime_comparison.svg",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_COMPARISON_DATA,
            used_by=paper_usage,
            publication_role="current-figure",
            anchors=("fig:runtime-comparison",),
        )
    )
    for stem, asset_id, generator in (
        ("fig_disclosure_signals", "paper-disclosure-signals", DISCLOSURE_GENERATOR),
        ("fig_signal_mechanism", "paper-signal-mechanism", SIGNAL_GENERATOR),
    ):
        base = f"paper/latex/figures/{stem}"
        paper_assets.append(
            visual_asset(
                asset_id,
                "diagram" if stem == "fig_signal_mechanism" else "chart",
                rendered=(f"{base}.pdf", f"{base}.png"),
                editable=(f"{base}.svg",),
                generator=generator,
                data=DISCLOSURE_DATA
                + (
                    ("game-track/web/dashboard/ontology-map.json",)
                    if stem == "fig_signal_mechanism"
                    else ()
                ),
                used_by=paper_usage,
                publication_role="current-figure",
            )
        )
    paper_assets.append(
        visual_asset(
            "paper-engine-cutscenes",
            "engine-capture-montage",
            rendered=(
                "paper/latex/figures/fig_engine_cutscenes.pdf",
                "paper/latex/figures/fig_engine_cutscenes.png",
            ),
            editable=("paper/latex/figures/fig_engine_cutscenes.svg",),
            generator="paper/latex/Makefile",
            data=ENGINE_CUTSCENES_DATA,
            used_by=paper_usage,
            publication_role="current-figure",
            anchors=("fig:engine-cutscenes",),
        )
    )
    for stem, kind, anchor, data, usage in (
        (
            "fig_ontology_graph",
            "diagram",
            "fig:ontology-graph",
            MULTIHOP_ONTOLOGY_DATA,
            ONTOLOGY_PAPER_USAGE,
        ),
        ("fig_e1_boundary_design", "diagram", "fig:e1-boundary", E1_BOUNDARY_DATA, E1_PAPER_USAGE),
    ):
        base = f"paper/latex/figures/{stem}"
        paper_assets.append(
            visual_asset(
                stem.removeprefix("fig_").replace("_", "-"),
                kind,
                rendered=(f"{base}.pdf", f"{base}.png"),
                editable=(f"{base}.svg",),
                generator=MULTIHOP_ONTOLOGY_VISUAL_GENERATOR,
                data=data,
                used_by=usage,
                publication_role="current-figure",
                anchors=(anchor,),
            )
        )

    adjacent_assets = [
        visual_asset(
            "kg-ontology-evaluation-matrix",
            "table-chart",
            rendered=("research/simulation/kg-ontology/latest/figures/evaluation-matrix.svg",),
            editable=("research/simulation/kg-ontology/latest/figures/evaluation-matrix.svg",),
            generator=KG_GENERATOR,
            data=(
                "research/simulation/kg-ontology/latest/evaluation-matrix.json",
                "research/simulation/kg-ontology/latest/strategy-trials.tsv",
            ),
            used_by=(),
        ),
        visual_asset(
            "game-balance-archetypes",
            "chart",
            rendered=("game-track/godot/docs/latest/balance-archetypes.svg",),
            editable=("game-track/godot/docs/latest/balance-archetypes.svg",),
            generator=BALANCE_GENERATOR,
            data=("game-track/godot/docs/latest/balance-archetypes.json",),
            used_by=("game-track/godot/docs/latest/balance-archetypes.md",),
        ),
    ]

    pilot_dir = "research/academic-pipeline/stage-04-pilot"
    review_dir = "research/academic-pipeline/gemini-review-20261113/results-v2"
    table_sources = [
        table_source(
            "current-paper-hand-authored-tables",
            layouts=("paper/latex/en/main.tex", "paper/latex/ko/main.tex"),
            generator=None,
            rendered_in=("paper-en", "paper-ko"),
            anchors=(
                "tab:validators",
                "alg:commit",
                "tab:rho-rules",
                "tab:ontology-roles",
            ),
        ),
        table_source(
            "paired-feedback-v5",
            layouts=paper_usage,
            generator=None,
            data=PAIRED_FEEDBACK_DATA,
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:paired-feedback-v5",),
        ),
        table_source(
            "paired-feedback-strata",
            layouts=(
                "paper/latex/generated/paired_feedback_strata_en.tex",
                "paper/latex/generated/paired_feedback_strata_ko.tex",
            ),
            generator=PAIRED_FEEDBACK_GENERATOR,
            data=(*PAIRED_FEEDBACK_DATA, PAIRED_FEEDBACK_STRATA),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:paired-feedback-strata",),
        ),
        table_source(
            "paper-artifact-directory-map",
            layouts=paper_usage,
            generator=None,
            data=(
                f"{pilot_dir}/pilot-results.json",
                f"{pilot_dir}/pilot-assignment-manifest.json",
                f"{pilot_dir}/sha256-manifest.json",
                "research/academic-pipeline/gemini-review-20261113/protocol-v2.json",
                "research/academic-pipeline/gemini-review-20261113/reviewer-source.public.json",
                "research/academic-pipeline/gemini-review-20261113/public-source-projection-v1.json",
                f"{review_dir}/summary.json",
                "knowledge/ontology/trace-rpg-ontology.json",
                "knowledge/ontology/curated-relations.json",
                "research/simulation/kg-ontology/latest/evaluation-matrix.json",
                "game-track/godot/docs/latest/evaluation-matrix.json",
                "game-track/godot/docs/latest/balance-archetypes.json",
                "game-track/web/dashboard/ontology-map.json",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/aggregate.json",
                *DISCLOSURE_DATA,
                *RUNTIME_IDENTITY_EXTENSION_DATA,
                *PAIRED_FEEDBACK_DATA,
                "research/codex_feedback_pilot/public-history-20261111/cohort-inventory.json",
                "research/prospective-pilot-20261103/protocol-v1.json",
                "research/prospective-pilot-20261103/results-v1/collection-status.json",
                "research/prospective-pilot-20261103/results-v1/summary.json",
                "research/academic-pipeline/contribution-evidence-matrix.csv",
                "research/academic-pipeline/experiment-evidence-matrix.csv",
                "research/academic-pipeline/stage-05-citation-verification.json",
                "research/traceability-scoring-20261023/rubric.json",
                *EXTENDED_AUDIT_RESULTS,
                *EXTENDED_AUDIT_RUNNERS,
            ),
            readable=("research/maintenance/ollama-unverified-history-20261113.json",),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:artifact-directory-map",),
        ),
        table_source(
            "traceability-supplement-table",
            layouts=(
                "paper/latex/en/traceability-supplement.tex",
                "paper/latex/ko/traceability-supplement.tex",
            ),
            generator=None,
            rendered_in=(
                "paper-en-traceability-supplement",
                "paper-ko-traceability-supplement",
            ),
            anchors=("tab:traceability-rubric",),
        ),
        table_source(
            "extended-engineering-audits-table",
            layouts=paper_usage,
            generator=None,
            data=(*EXTENDED_AUDIT_RESULTS, *EXTENDED_AUDIT_RUNNERS),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:extended-audits",),
        ),
        table_source(
            "green-supplements-table",
            layouts=paper_usage,
            generator=None,
            data=GREEN_SUPPLEMENT_DATA,
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:green-supplements",),
        ),
        table_source(
            "playable-case-study-table",
            layouts=paper_usage,
            generator=None,
            data=PLAYABLE_CASE_STUDY_DATA,
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:playable-case-study",),
        ),
        table_source(
            "disclosure-paper-tables",
            layouts=(
                "paper/latex/generated/disclosure_tables_en.tex",
                "paper/latex/generated/disclosure_tables_ko.tex",
            ),
            generator=DISCLOSURE_GENERATOR,
            data=DISCLOSURE_DATA,
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:disclosure-contract", "tab:disclosure-arms", "tab:disclosure-fixtures"),
        ),
        table_source(
            "runtime-comparison-results-en",
            layouts=("paper/latex/generated/runtime_comparison_results_en.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_COMPARISON_DATA,
            rendered_in=("paper-en",),
        ),
        table_source(
            "runtime-comparison-results-ko",
            layouts=("paper/latex/generated/runtime_comparison_results_ko.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_COMPARISON_DATA,
            rendered_in=("paper-ko",),
        ),
        table_source(
            "runtime-comparison-tables-en",
            layouts=("paper/latex/generated/runtime_comparison_tables_en.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_COMPARISON_DATA,
            rendered_in=("paper-en",),
            anchors=("tab:runtime-comparison-aggregate",),
        ),
        table_source(
            "runtime-comparison-tables-ko",
            layouts=("paper/latex/generated/runtime_comparison_tables_ko.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_COMPARISON_DATA,
            rendered_in=("paper-ko",),
            anchors=("tab:runtime-comparison-aggregate",),
        ),
        table_source(
            "runtime-identity-extension-en",
            layouts=("paper/latex/generated/runtime_identity_extension_en.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_IDENTITY_EXTENSION_DATA,
            rendered_in=("paper-en",),
            anchors=("tab:runtime-identity-admission",),
        ),
        table_source(
            "runtime-identity-extension-ko",
            layouts=("paper/latex/generated/runtime_identity_extension_ko.tex",),
            generator=RUNTIME_COMPARISON_GENERATOR,
            data=RUNTIME_IDENTITY_EXTENSION_DATA,
            rendered_in=("paper-ko",),
            anchors=("tab:runtime-identity-admission",),
        ),
        table_source(
            "offline-pilot-paper-tables",
            layouts=(
                "paper/latex/generated/pilot_tables_en.tex",
                "paper/latex/generated/pilot_tables_ko.tex",
            ),
            generator=PAPER_TABLE_GENERATOR,
            data=(f"{pilot_dir}/pilot-results.json",),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:pilot-repair", "tab:pilot-accounting"),
        ),
        table_source(
            "review-boundary-audit-paper-tables",
            layouts=(
                "paper/latex/generated/review_boundary_audit_en.tex",
                "paper/latex/generated/review_boundary_audit_ko.tex",
            ),
            generator=PAPER_TABLE_GENERATOR,
            data=(
                f"{review_dir}/review_boundary_audit_en.tex",
                f"{review_dir}/review_boundary_audit_ko.tex",
                f"{review_dir}/summary.json",
                f"{review_dir}/rows.jsonl",
                f"{review_dir}/surface_rows.jsonl",
                f"{review_dir}/assignment_inventory.json",
                f"{review_dir}/input_hashes.json",
                f"{review_dir}/source_hashes.json",
                f"{review_dir}/protocol.json",
                "research/academic-pipeline/gemini-review-20261113/reviewer-source.public.json",
                "research/academic-pipeline/gemini-review-20261113/public-source-projection-v1.json",
            ),
            rendered_in=("paper-en", "paper-ko"),
            anchors=(
                "tab:review-boundary-funnel",
                "tab:review-structural-retention",
                "tab:review-surface-sentinels",
            ),
        ),
        table_source(
            "contribution-and-lane-paper-tables",
            layouts=(
                "paper/latex/generated/contribution_map_en.tex",
                "paper/latex/generated/contribution_map_ko.tex",
                "paper/latex/generated/evidence_lanes_en.tex",
                "paper/latex/generated/evidence_lanes_ko.tex",
            ),
            generator=PAPER_TABLE_GENERATOR,
            data=(
                "research/academic-pipeline/contribution-evidence-matrix.csv",
                "research/academic-pipeline/experiment-evidence-matrix.csv",
            ),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:contribution-map", "tab:evidence-lanes"),
        ),
        table_source(
            "npc-goal-recovery-paper-tables",
            layouts=(
                "paper/latex/generated/npc_tables_en.tex",
                "paper/latex/generated/npc_tables_ko.tex",
                "paper/latex/generated/npc_results_en.tex",
                "paper/latex/generated/npc_results_ko.tex",
            ),
            generator=NPC_TABLE_GENERATOR,
            data=(
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/aggregate.json",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/screening-assignment-manifest.json",
                "game-track/godot/project.godot",
                "configs/npc-goal-recovery.json",
                "game-track/schemas/npc-goal-recovery.schema.json",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/engineering-results.jsonl",
                "research/academic-pipeline/npc-goal-recovery/npc-contribution-evidence-matrix.csv",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/screening-results.jsonl",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/replay-results.json",
                "research/academic-pipeline/npc-goal-recovery/verified-run-006/sha256-manifest.json",
            ),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:npc-screening",),
        ),
        table_source(
            "kg-ontology-paper-fragments",
            layouts=(
                "paper/latex/generated/kg_ontology_simulation_en.tex",
                "paper/latex/generated/kg_ontology_simulation_ko.tex",
            ),
            generator=KG_GENERATOR,
            data=("research/simulation/kg-ontology/latest/evaluation-matrix.json",),
            rendered_in=("paper-en", "paper-ko"),
            anchors=("tab:kg-ontology-simulation",),
        ),
        table_source(
            "stage-04-conformance-table-bundle",
            layouts=tuple(f"{pilot_dir}/{stem}.tex" for stem in CONFORMANCE_TABLE_STEMS),
            generator=CONFORMANCE_GENERATOR,
            data=tuple(f"{pilot_dir}/{stem}.csv" for stem in CONFORMANCE_TABLE_STEMS),
            readable=tuple(f"{pilot_dir}/{stem}.md" for stem in CONFORMANCE_TABLE_STEMS),
        ),
    ]

    rendered_surfaces = [
        {
            "id": "paper-en",
            "artifact": receipt("paper/latex/en/main.pdf"),
            "editable_source": receipt("paper/latex/en/main.tex"),
        },
        {
            "id": "paper-ko",
            "artifact": receipt("paper/latex/ko/main.pdf"),
            "editable_source": receipt("paper/latex/ko/main.tex"),
        },
        {
            "id": "paper-en-traceability-supplement",
            "artifact": receipt("paper/latex/en/traceability-supplement.pdf"),
            "editable_source": receipt("paper/latex/en/traceability-supplement.tex"),
        },
        {
            "id": "paper-ko-traceability-supplement",
            "artifact": receipt("paper/latex/ko/traceability-supplement.pdf"),
            "editable_source": receipt("paper/latex/ko/traceability-supplement.tex"),
        },
    ]

    render_dir = f"{EVIDENCE_ROOT}/rendered-canonical-v1"
    noneditable_evidence = [
        {
            "id": "sealed-lighthouse-render-panels",
            "kind": "engine-evidence",
            "editable": False,
            "rendered": receipts(
                (
                    f"{render_dir}/sl-rc-001-arrival.png",
                    f"{render_dir}/sl-rc-002-rejected-secret.png",
                    f"{render_dir}/sl-rc-003-authorized-hint.png",
                )
            ),
            "reproducible_sources": receipts(
                (
                    f"{render_dir}/capture-manifest.json",
                    f"{EVIDENCE_ROOT}/evidence-manifest.json",
                    "game-track/godot/scripts/evidence_capture_runner.gd",
                    "scripts/capture_godot_evidence.py",
                )
            ),
            "reason": (
                "The pixels are trace-bound engine evidence. Retouching is forbidden; "
                "regenerate from the bound scene, event/state packet, and capture runner."
            ),
        },
        {
            "id": "sealed-lighthouse-playable-readout-panels",
            "kind": "engine-working-capture",
            "editable": False,
            "illustration_only": True,
            "rendered": receipts(
                (
                    f"{PLAYABLE_READOUT_SET}/refusal.png",
                    f"{PLAYABLE_READOUT_SET}/authorized_hint.png",
                    f"{PLAYABLE_READOUT_SET}/ending.png",
                )
            ),
            "reproducible_sources": receipts(
                (
                    f"{PLAYABLE_READOUT_SET}/receipt.json",
                    f"{PLAYABLE_READOUT_SET}/refusal.shot.json",
                    f"{PLAYABLE_READOUT_SET}/authorized_hint.shot.json",
                    f"{PLAYABLE_READOUT_SET}/ending.shot.json",
                    "scripts/run_playable_evaluation.py",
                    "game-track/godot/scripts/game3d/game_3d.gd",
                    "game-track/godot/scripts/game3d/harbor_ledger_ui.gd",
                )
            ),
            "reason": (
                "Frozen engineering working captures of the scripted presentation stages, "
                "illustration only: they are not promoted evidence and support no claim. "
                "Each PNG is bound by its SHOT-SAVED receipt (capture method, canonical state "
                "hashes before and after the stage); the manuscripts crop them only through "
                "LaTeX trim parameters. Retouching is forbidden; a refresh creates a new dated "
                "set through the playable evaluation runner and re-measures the trim boxes."
            ),
        },
    ]

    return {
        "schema_version": 1,
        "generated_by": "scripts/update_visual_source_manifest.py",
        "rendered_surfaces": rendered_surfaces,
        "visual_assets": paper_assets + adjacent_assets,
        "table_sources": table_sources,
        "noneditable_evidence": noneditable_evidence,
    }


def main() -> None:
    payload = json.dumps(build_manifest(), ensure_ascii=False, indent=2) + "\n"
    MANIFEST.write_text(payload, encoding="utf-8", newline="\n")
    print(f"wrote {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
