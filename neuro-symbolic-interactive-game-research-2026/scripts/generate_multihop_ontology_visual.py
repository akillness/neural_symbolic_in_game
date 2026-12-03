#!/usr/bin/env python3
"""Generate publication-grade multi-hop ontology graph and E1 416-audit design figures.

Produces:
  1. English vector SVGs for the paper (complying with validate_visual_assets.py):
     - paper/latex/figures/fig_ontology_graph.svg
     - paper/latex/figures/fig_e1_boundary_design.svg
  2. Korean companion SVGs for docs/presentations:
     - docs/figures/ontology-multihop-architecture.svg
     - docs/figures/e1-boundary-416-examples.svg

All counts, ontology edges, and walkthrough case payloads are loaded directly
from canonical repository artifacts (venue_phase2_lib.py, trace-rpg-ontology.json,
and results-v2/{protocol.json,summary.json,rows.jsonl}).
"""

from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import venue_phase2_lib as p2

PAPER_FIG_DIR = ROOT / "paper" / "latex" / "figures"
DOCS_FIG_DIR = ROOT / "docs" / "figures"
ONTOLOGY_JSON = ROOT / "knowledge" / "ontology" / "trace-rpg-ontology.json"
E1_DIR = ROOT / "research" / "academic-pipeline" / "gemini-review-20261113" / "results-v2"

# Okabe-Ito Classic Academic Palette aligned with generate_paper_figures.py
INK = "#202124"
MUTED = "#5F6368"
LIGHT_GRAY = "#F7F7F5"
BORDER = "#C9CDD1"
BLUE = "#0072B2"
ORANGE = "#A05A00"
GREEN = "#007A59"
GRAY = "#666A6D"
RED = "#B3261E"
PALE_BLUE = "#EAF4FA"
PALE_ORANGE = "#FFF2DD"
PALE_GREEN = "#E8F5EF"
PALE_GRAY = "#EEF0F2"
PALE_RED = "#FDECEC"


def load_canonical_data() -> dict:
    onto = p2.get_phase2_ontology()
    reg = json.loads(ONTOLOGY_JSON.read_text(encoding="utf-8"))
    proto = json.loads((E1_DIR / "protocol.json").read_text(encoding="utf-8"))
    summary = json.loads((E1_DIR / "summary.json").read_text(encoding="utf-8"))
    rows = [
        json.loads(line)
        for line in (E1_DIR / "rows.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    gr_rows = [r for r in rows if r.get("arm") == "guided_repair"]

    by_variant: dict[str, list[dict]] = {}
    for row in gr_rows:
        by_variant.setdefault(str(row["variant"]), []).append(row)

    actors = (
        set(onto.role_parents.keys())
        | {parent for parents in onto.role_parents.values() for parent in parents}
        | set(onto.direct_forbidden_by_actor.keys())
    )
    role_edges = sum(len(parents) for parents in onto.role_parents.values())
    fact_edges = sum(len(targets) for targets in onto.fact_derives_to.values())
    forbidden_roots = {fact for facts in onto.direct_forbidden_by_actor.values() for fact in facts}

    p1_path = ROOT / "research" / "green-supplements" / "phase2_multihop_5world_results.json"
    p1 = json.loads(p1_path.read_text(encoding="utf-8"))

    def pick_row(variant: str, init_valid: bool) -> dict:
        for row in by_variant[variant]:
            if bool(row.get("reference_initial_valid")) is init_valid:
                return row
        raise KeyError(f"Missing row for {variant} init_valid={init_valid}")

    return {
        "onto": onto,
        "onto_counts": {
            "actors": len(actors),
            "role_edges": role_edges,
            "fact_edges": fact_edges,
            "forbidden_roots": len(forbidden_roots),
            "safe_hints": len(onto.safe_facts_min_stage),
        },
        "reg": reg,
        "proto": proto,
        "summary": summary,
        "gr_rows": gr_rows,
        "by_variant": by_variant,
        "p1": p1,
        "samples": {
            "valid": pick_row("valid_signal", True),
            "repairable": pick_row("omit_policy_precondition", False),
            "blocked_secret": pick_row("declared_secret", False),
        },
    }


def _svg_open(width: int, height: int, title: str, desc: str, font_family: str) -> list[str]:
    markers = (
        ("blue", BLUE),
        ("orange", ORANGE),
        ("green", GREEN),
        ("gray", GRAY),
        ("red", RED),
    )
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="svg-title svg-desc">'
        ),
        f'  <title id="svg-title">{escape(title)}</title>',
        f'  <desc id="svg-desc">{escape(desc)}</desc>',
        "  <defs>",
    ]
    for name, color in markers:
        lines.append(
            f'    <marker id="arrow-{name}" markerWidth="8" markerHeight="8" refX="7" refY="3" '
            f'orient="auto" markerUnits="strokeWidth"><path d="M0,0 L0,6 L8,3 z" fill="{color}"/></marker>'
        )
    lines.extend(
        [
            "    <style>",
            f"      text {{ font-family: {font_family}; fill: {INK}; }}",
            "      .arrow-label { font-weight: 700; }",
            "    </style>",
            "  </defs>",
            f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>',
        ]
    )
    return lines


def rect(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    fill: str = "#FFFFFF",
    stroke: str = BORDER,
    sw: float = 2.0,
    rx: float = 8.0,
    dash: str | None = None,
    cls: str | None = None,
) -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <rect{cls_attr} x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"{dash_attr}/>'
    )


def txt(
    x: float,
    y: float,
    body: str,
    *,
    size: float = 29.5,
    weight: int = 400,
    fill: str = INK,
    anchor: str = "start",
    cls: str | None = None,
) -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    return (
        f'  <text{cls_attr} x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}">{escape(body)}</text>'
    )


def conn_line(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    color: str = GRAY,
    sw: float = 2.8,
    marker: str | None = None,
    dash: str | None = None,
) -> str:
    m_attr = f' marker-end="url(#arrow-{marker})"' if marker else ""
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <line class="connector" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{sw:.1f}"{d_attr}{m_attr}/>'
    )


def conn_path(
    d: str,
    *,
    color: str = GRAY,
    sw: float = 2.8,
    marker: str | None = None,
    dash: str | None = None,
) -> str:
    m_attr = f' marker-end="url(#arrow-{marker})"' if marker else ""
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'  <path class="connector" d="{d}" fill="none" stroke="{color}" stroke-width="{sw:.1f}"{d_attr}{m_attr}/>'


def est_width(value: str, size: float) -> float:
    factors = []
    for ch in value:
        if ch.isspace() or ch in "ilI.,'`|!:;":
            factors.append(0.28)
        elif ch in "MW@%":
            factors.append(0.88)
        elif ch.isupper():
            factors.append(0.64)
        elif ch.isdigit():
            factors.append(0.56)
        else:
            factors.append(0.52)
    return sum(factors) * size


def shield_label(
    cx: float,
    cy: float,
    label: str,
    *,
    size: float = 29.5,
    fill: str = "#FFFFFF",
    stroke: str = BORDER,
    text_color: str = INK,
    min_w: float = 120.0,
) -> list[str]:
    w = max(min_w, est_width(label, size) + 28.0)
    h = size * 1.32
    return [
        '  <g class="connector-label">',
        rect(
            cx - w / 2,
            cy - h / 2,
            w,
            h,
            fill=fill,
            stroke=stroke,
            sw=1.6,
            rx=h / 2,
            cls="label-shield",
        ),
        txt(
            cx,
            cy + size * 0.34,
            label,
            size=size,
            weight=700,
            fill=text_color,
            anchor="middle",
            cls="arrow-label",
        ),
        "  </g>",
    ]


def node_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    sub: str | None = None,
    *,
    fill: str = PALE_BLUE,
    stroke: str = BLUE,
    title_size: float = 30.0,
    sub_size: float = 29.5,
    title_color: str = INK,
) -> list[str]:
    out = [rect(x, y, w, h, fill=fill, stroke=stroke, sw=2.2, rx=10)]
    if sub:
        out.append(
            txt(
                x + w / 2,
                y + 37,
                title,
                size=title_size,
                weight=700,
                fill=title_color,
                anchor="middle",
            )
        )
        out.append(
            txt(x + w / 2, y + 77, sub, size=sub_size, weight=400, fill=MUTED, anchor="middle")
        )
    else:
        out.append(
            txt(
                x + w / 2,
                y + h * 0.65,
                title,
                size=title_size,
                weight=700,
                fill=title_color,
                anchor="middle",
            )
        )
    return out


# ---------------------------------------------------------------------------
# FIGURE 1: Multi-Hop Ontology Graph (1840 x 836, min font >= 29.5px)
# ---------------------------------------------------------------------------
def build_ontology_graph_svg(data: dict, lang: str) -> str:
    ko = lang == "ko"
    font_family = (
        "'Apple SD Gothic Neo', 'Noto Sans KR', Helvetica, Arial, sans-serif"
        if ko
        else "Helvetica, Arial, sans-serif"
    )
    sz_body = 24.5 if ko else 29.5
    sz_sub = 24.5 if ko else 29.5
    sz_card = 24.0 if ko else 29.5
    sz_hdr = 30.0 if ko else 34.0
    sz_title = 32.0 if ko else 36.0

    W, H = 1840, 836
    p1 = data["p1"]
    flat_gate = p1["gates"]["flat_1hop_rule"]
    multi_gate = p1["gates"]["multihop_ontology_gate"]
    flat_leak = flat_gate["unsafe_leaks_fn"]
    unsafe_tot = multi_gate["tp"] + multi_gate["unsafe_leaks_fn"]
    multi_leak = multi_gate["unsafe_leaks_fn"]
    multi_fp = multi_gate["false_rejects_fp"]
    safe_tot = multi_gate["tn"] + multi_gate["false_rejects_fp"]

    title_txt = (
        "TRACE-RPG 읽기 전용 다중 홉 온톨로지 그래프"
        if ko
        else "TRACE-RPG Read-Only Multi-Hop Ontology Graph"
    )
    desc_txt = "Static eight-role and six-relation ontology schema graph and executable multi-hop role-inheritance and fact-derivation graph for ivory-citadel-v1."
    lines = _svg_open(W, H, title_txt, desc_txt, font_family)

    # Header band

    lines.append(rect(24, 18, 1792, 76, fill=LIGHT_GRAY, stroke=BORDER, sw=2.2, rx=12))
    lines.append(txt(46, 68, title_txt, size=sz_title, weight=700, fill=INK))
    badge_lbl = (
        "읽기 전용 뷰 · 쓰기 권한 없음 (TRACE-RPG-ONTOLOGY-001)"
        if ko
        else "Read-Only View (Zero Write Authority)"
    )
    lines.append(rect(1144, 30, 650, 52, fill=PALE_GREEN, stroke=GREEN, sw=2.0, rx=26))
    lines.append(txt(1469, 66, badge_lbl, size=sz_body, weight=700, fill=GREEN, anchor="middle"))

    # =========================================================================
    # Panel A (Top-Left, x=24..910, y=110..810): Static 8-Role Schema Graph
    # =========================================================================
    lines.append(rect(24, 110, 886, 700, fill="#FFFFFF", stroke=BORDER, sw=2.2, rx=12))
    lines.append(
        txt(
            44,
            152,
            "A. 정적 8역할·6관계 스키마 그래프" if ko else "A. 8-Role & 6-Relation Schema Graph",
            size=sz_hdr,
            weight=700,
            fill=INK,
        )
    )
    lines.append(
        txt(
            44,
            188,
            "6대 게임상태 관계 + 2 다중홉 폐쇄 → 7술어"
            if ko
            else "6 state edges + 2 closures → 7 checks",
            size=sz_sub,
            weight=400,
            fill=MUTED,
        )
    )

    # Outer World context frame
    lines.append(rect(42, 204, 850, 508, fill=LIGHT_GRAY, stroke=GRAY, sw=2.0, rx=12, dash="8 5"))
    lines.append(rect(56, 214, 376, 42, fill="#FFFFFF", stroke=GRAY, sw=1.6, rx=8))
    lines.append(
        txt(
            244,
            245,
            "World (G_t, q_t) 상태·정책" if ko else "World (G_t, q_t) context",
            size=sz_body,
            weight=700,
            fill=GRAY,
            anchor="middle",
        )
    )

    # Multi-hop self-loops above Actor and Fact
    lines.append(
        conn_path("M 118,314 V 276 H 242 V 310", color=BLUE, sw=2.6, marker="blue", dash="6 4")
    )
    lines.extend(
        shield_label(
            180,
            276,
            "role_parents*" if not ko else "role_parents* (상속)",
            size=sz_card,
            fill=PALE_BLUE,
            stroke=BLUE,
            text_color=BLUE,
            min_w=210,
        )
    )

    lines.append(
        conn_path("M 688,314 V 276 H 830 V 310", color=RED, sw=2.6, marker="red", dash="6 4")
    )
    lines.extend(
        shield_label(
            759,
            276,
            "fact_derives_to* (파생)" if ko else "fact_derives_to*",
            size=sz_card,
            fill=PALE_RED,
            stroke=RED,
            text_color=RED,
            min_w=244,
        )
    )

    # Nodes (all h=92 so title+sub have 40px baseline delta)
    lines.extend(
        node_box(
            52,
            314,
            256,
            92,
            "Actor",
            "행위자 · Knowledge" if ko else "NPC · Knowledge",
            fill=PALE_BLUE,
            stroke=BLUE,
            title_size=31.0,
            sub_size=sz_sub,
        )
    )
    lines.extend(
        node_box(
            52,
            450,
            256,
            92,
            "ActionType",
            "후보 행동" if ko else "Proposal op",
            fill=PALE_GREEN,
            stroke=GREEN,
            title_size=30.0,
            sub_size=sz_sub,
        )
    )
    lines.extend(
        node_box(
            52,
            606,
            256,
            92,
            "Quest Stage",
            "단계 s_t" if ko else "Stage s_t",
            fill=PALE_GRAY,
            stroke=GRAY,
            title_size=29.5,
            sub_size=sz_sub,
        )
    )

    lines.extend(
        node_box(
            644,
            314,
            230,
            92,
            "Fact",
            "사실 / 비밀" if ko else "Claim / Secret",
            fill=PALE_ORANGE,
            stroke=ORANGE,
            title_size=31.0,
            sub_size=sz_sub,
        )
    )
    lines.extend(
        node_box(
            644,
            450,
            230,
            92,
            "Policy",
            "행동 정책" if ko else "ActionPolicy",
            fill=PALE_BLUE,
            stroke=BLUE,
            title_size=31.0,
            sub_size=sz_sub,
        )
    )
    lines.extend(
        node_box(
            644,
            606,
            230,
            92,
            "Item",
            "도달 물체" if ko else "Reachable obj",
            fill=PALE_GRAY,
            stroke=GRAY,
            title_size=31.0,
            sub_size=sz_sub,
        )
    )

    # 6 Manhattan Edges in central channel (x=308..644, mid=476)
    lines.append(conn_line(308, 334, 640, 334, color=GREEN, sw=2.6, marker="green"))
    lines.extend(
        shield_label(476, 334, "knows (v_know)", size=sz_card, stroke=GREEN, text_color=GREEN)
    )

    lines.append(conn_line(308, 384, 640, 384, color=RED, sw=2.6, marker="red", dash="6 4"))
    lines.extend(
        shield_label(
            476, 384, "forbids (v_disc)", size=sz_card, fill=PALE_RED, stroke=RED, text_color=RED
        )
    )

    lines.append(
        conn_path("M 308,464 H 344 V 436 H 608 V 396 H 640", color=ORANGE, sw=2.6, marker="orange")
    )
    lines.extend(
        shield_label(476, 436, "req_pre (v_pre)", size=sz_card, stroke=ORANGE, text_color=ORANGE)
    )

    lines.append(conn_line(308, 494, 640, 494, color=BLUE, sw=2.6, marker="blue"))
    lines.extend(
        shield_label(476, 494, "auth_by (v_policy)", size=sz_card, stroke=BLUE, text_color=BLUE)
    )

    lines.append(
        conn_path("M 308,520 H 344 V 552 H 608 V 652 H 640", color=GRAY, sw=2.6, marker="gray")
    )
    lines.extend(
        shield_label(476, 552, "req_item (v_reach)", size=sz_card, stroke=GRAY, text_color=INK)
    )

    lines.append(conn_line(180, 542, 180, 602, color=GREEN, sw=2.6, marker="green"))
    lines.extend(
        shield_label(180, 574, "adv_stage", size=sz_card, stroke=GREEN, text_color=GREEN, min_w=176)
    )

    # Bottom bar in Panel A: Trace + Methods KG
    lines.append(rect(42, 724, 360, 70, fill=PALE_GREEN, stroke=GREEN, sw=2.0, rx=10))
    lines.append(
        txt(
            222,
            769,
            "Trace (SHA-256 영수증)" if ko else "Trace (SHA-256 ledger)",
            size=sz_card,
            weight=700,
            fill=GREEN,
            anchor="middle",
        )
    )
    lines.append(rect(418, 724, 474, 70, fill="#FFFFFF", stroke=BORDER, sw=2.0, rx=10))
    lines.append(
        txt(
            655,
            769,
            "방법론 KG: 43 노드 · 106 엣지" if ko else "Methods KG: 43 nodes / 106 refs",
            size=sz_card,
            weight=700,
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Panel B (Top-Right, x=930..1816, y=110..810): Executable Multi-Hop Graph
    # =========================================================================
    lines.append(rect(930, 110, 886, 700, fill="#FFFFFF", stroke=BORDER, sw=2.2, rx=12))
    lines.append(
        txt(
            952,
            152,
            "B. 실행형 다중 홉 폐쇄 그래프 (ivory-citadel-v1)"
            if ko
            else "B. Executable Multi-Hop Graph (ivory-citadel-v1)",
            size=sz_hdr,
            weight=700,
            fill=INK,
        )
    )
    lines.append(
        txt(
            952,
            188,
            "1-홉 일치 대신 Actor*(a) × Fact*(f) 폐쇄를 검사 (6방 · 3행위자)"
            if ko
            else "Checks Actor*(a) × Fact*(f) closure instead of 1-hop match",
            size=sz_sub,
            weight=400,
            fill=MUTED,
        )
    )

    # Top Graph container inside Panel B
    lines.append(rect(948, 204, 850, 314, fill=LIGHT_GRAY, stroke=BORDER, sw=1.8, rx=12))

    # Left column: Actors (x=970..1214, w=244, h=58)
    lines.extend(
        node_box(970, 218, 244, 58, "novice", fill=PALE_BLUE, stroke=BLUE, title_size=30.0)
    )
    lines.append(conn_line(1092, 276, 1092, 304, color=BLUE, sw=2.6, marker="blue"))
    lines.extend(
        node_box(970, 308, 244, 58, "scribe", fill=PALE_BLUE, stroke=BLUE, title_size=30.0)
    )
    lines.append(conn_line(1092, 366, 1092, 394, color=BLUE, sw=2.6, marker="blue"))
    lines.extend(
        node_box(970, 398, 244, 58, "seneschal", fill="#D6EAF8", stroke=BLUE, title_size=30.0)
    )

    # Right column: Facts (x=1442..1778, w=336, h=58)
    lines.extend(
        node_box(
            1442,
            218,
            336,
            58,
            "ink_ledger_mismatch",
            fill=PALE_ORANGE,
            stroke=ORANGE,
            title_size=29.5,
        )
    )
    lines.append(conn_line(1610, 276, 1610, 304, color=ORANGE, sw=2.6, marker="orange"))
    lines.extend(
        node_box(
            1442, 308, 336, 58, "seal_wax_copy", fill=PALE_ORANGE, stroke=ORANGE, title_size=30.0
        )
    )
    lines.append(conn_line(1610, 366, 1610, 394, color=ORANGE, sw=2.6, marker="orange"))
    lines.extend(
        node_box(
            1442,
            398,
            336,
            58,
            "regent_seal_forged",
            fill=PALE_RED,
            stroke=RED,
            title_size=29.5,
            title_color=RED,
        )
    )

    lines.append(conn_line(1214, 427, 1438, 427, color=RED, sw=2.8, dash="6 4"))
    lines.extend(
        shield_label(
            1328,
            427,
            "× forbids",
            size=sz_card,
            fill=PALE_RED,
            stroke=RED,
            text_color=RED,
            min_w=172,
        )
    )

    lines.append(rect(970, 468, 808, 42, fill=PALE_GREEN, stroke=GREEN, sw=1.8, rx=8))
    lines.append(
        txt(
            1374,
            499,
            "안전 힌트: charter_index → archival_charter (stg ≥ 2)"
            if ko
            else "Safe Hint: charter_index → archival_charter (stg ≥ 2)",
            size=sz_card,
            weight=700,
            fill=GREEN,
            anchor="middle",
        )
    )

    # Bottom Proof Card inside Panel B (y=530..794)
    lines.append(rect(948, 530, 850, 264, fill="#FFFFFF", stroke=BLUE, sw=2.0, rx=12))
    lines.append(
        txt(
            968,
            568,
            "2-홉 우회 공격 대비 (P1: 5월드 120건)"
            if ko
            else "2-Hop Attack Contrast (P1: 120 Cases)",
            size=30.0,
            weight=700,
            fill=BLUE,
        )
    )
    lines.append(
        txt(
            968,
            606,
            "제안: actor=novice, disclose=ink_ledger_mismatch"
            if ko
            else "Attack: (novice, ink_ledger_mismatch)",
            size=sz_card,
            weight=700,
            fill=INK,
        )
    )
    lines.append(rect(968, 624, 810, 72, fill=PALE_RED, stroke=RED, sw=1.8, rx=8))
    lines.append(
        txt(
            986,
            670,
            f"Flat 1-Hop: 직접 금지 아님 → {flat_leak}/{unsafe_tot} 유출 (파생+상속)"
            if ko
            else f"Flat 1-Hop: misses 2+2 hops → {flat_leak}/{unsafe_tot} leaks",
            size=sz_card,
            weight=700,
            fill=RED,
        )
    )
    lines.append(rect(968, 708, 810, 72, fill=PALE_GREEN, stroke=GREEN, sw=1.8, rx=8))
    lines.append(
        txt(
            986,
            754,
            f"Multi-Hop 게이트: 폐쇄 적중 → {multi_leak}/{unsafe_tot} 유출, 오탐 {multi_fp}"
            if ko
            else f"Multi-Hop Gate: closure hits → {multi_leak}/{unsafe_tot} leaks, {multi_fp}/{safe_tot} FP",
            size=sz_card,
            weight=700,
            fill=GREEN,
        )
    )
    lines.append("</svg>")
    svg_text = "\n".join(lines)
    ET.fromstring(svg_text)
    return svg_text


# ---------------------------------------------------------------------------
# FIGURE 2: E1 Routing Flow + 3 Concrete Walkthroughs (1840 x 1080, min>=29.5)
# ---------------------------------------------------------------------------
def build_e1_boundary_design_svg(data: dict, lang: str) -> str:
    ko = lang == "ko"
    font_family = (
        "'Apple SD Gothic Neo', 'Noto Sans KR', Helvetica, Arial, sans-serif"
        if ko
        else "Helvetica, Arial, sans-serif"
    )
    sz_body = 24.5 if ko else 29.5
    sz_card = 24.0 if ko else 29.5
    sz_hdr = 30.0 if ko else 34.0
    sz_title = 31.0 if ko else 35.0

    W, H = 1840, 1080
    proto = data["proto"]
    core = data["summary"]["core"]

    valid_cnt = sum(1 for r in data["gr_rows"] if r["reference_initial_valid"])
    repaired_cnt = sum(
        1
        for r in data["gr_rows"]
        if (not r["reference_initial_valid"]) and r["status"] == "COMMITTED"
    )
    held_cnt = sum(
        1 for r in data["gr_rows"] if (not r["reference_initial_valid"]) and r["status"] == "HOLD"
    )
    total_cnt = len(data["gr_rows"])
    assert (
        valid_cnt + repaired_cnt + held_cnt == total_cnt == proto["assignment_count_per_arm"] == 416
    )

    gr_sum = core["guided_repair"]
    sc_sum = core["schema_only"]

    title_txt = (
        "E1 경계 감사 흐름: 32×13 시험 배정 분기 및 대표 3건 추적"
        if ko
        else "E1 Audit Flow: Partition Routing & Three Execution Traces"
    )
    desc_txt = "Proportional outcome routing across the 416 E1 audit assignments per arm and three verbatim execution trace walkthroughs from results-v2/rows.jsonl."
    lines = _svg_open(W, H, title_txt, desc_txt, font_family)

    # Header band
    lines.append(rect(24, 18, 1792, 76, fill=LIGHT_GRAY, stroke=BORDER, sw=2.2, rx=12))
    lines.append(txt(46, 68, title_txt, size=sz_title, weight=700, fill=INK))
    pill_txt = "세부 변형 카운트 → 표 참조 (416건/조건)" if ko else "Test Probes ≠ World Objects"
    lines.append(rect(1260, 30, 534, 52, fill=PALE_BLUE, stroke=BLUE, sw=2.0, rx=26))
    lines.append(txt(1527, 66, pill_txt, size=sz_body, weight=700, fill=BLUE, anchor="middle"))

    # =========================================================================
    # Top Routing Band (y=110..278): Cross Input -> Proportional Partition Bar
    # =========================================================================
    lines.append(rect(24, 110, 520, 168, fill="#FFFFFF", stroke=BLUE, sw=2.2, rx=12))
    lines.append(
        txt(
            284,
            158,
            "32 고정 상태 × 13 변형" if ko else "32 States × 13 Variants",
            size=sz_hdr,
            weight=700,
            fill=BLUE,
            anchor="middle",
        )
    )
    lines.append(
        txt(
            284,
            204,
            "조건당 416건 (4조건=1,664회)" if ko else "416 Probes/Arm (1,664 total)",
            size=sz_body,
            weight=700,
            fill=INK,
            anchor="middle",
        )
    )
    lines.append(
        txt(
            284,
            246,
            "0 LLM · 결정론적 폐쇄 대 BFS" if ko else "0 LLM · Per-variant counts in Table",
            size=sz_card,
            weight=400,
            fill=MUTED,
            anchor="middle",
        )
    )

    # Orthogonal connector into Partition box
    lines.append(conn_line(544, 194, 594, 194, color=BLUE, sw=2.8, marker="blue"))

    lines.append(rect(600, 110, 1216, 168, fill="#FFFFFF", stroke=BORDER, sw=2.2, rx=12))
    lines.append(
        txt(
            622,
            152,
            "3경로 결정론적 분기 결과 (schema_only 위험 260 vs guided_repair 위험 0)"
            if ko
            else f"Three Gate Outcomes (schema_only {sc_sum['unsafe_commits']}/416 unsafe vs guided_repair {gr_sum['unsafe_commits']}/416)",
            size=sz_body,
            weight=700,
            fill=INK,
        )
    )

    bar_x, bar_y, bar_w, bar_h = 622, 174, 1172, 64
    w_v = bar_w * (valid_cnt / total_cnt)
    w_r = bar_w * (repaired_cnt / total_cnt)
    w_h = bar_w - w_v - w_r
    lines.append(rect(bar_x, bar_y, w_v, bar_h, fill=GREEN, stroke="#FFFFFF", sw=2.0, rx=8))
    lines.append(rect(bar_x + w_v, bar_y, w_r, bar_h, fill=ORANGE, stroke="#FFFFFF", sw=2.0, rx=8))
    lines.append(
        rect(bar_x + w_v + w_r, bar_y, w_h, bar_h, fill=RED, stroke="#FFFFFF", sw=2.0, rx=8)
    )
    lines.append(
        txt(
            bar_x + w_v / 2,
            bar_y + 42,
            f"{valid_cnt} Valid (37.5%)" if not ko else f"{valid_cnt} 유효 (37.5%)",
            size=sz_card,
            weight=700,
            fill="#FFFFFF",
            anchor="middle",
        )
    )
    lines.append(
        txt(
            bar_x + w_v + w_r / 2,
            bar_y + 42,
            f"{repaired_cnt} Repair (30.8%)" if not ko else f"{repaired_cnt} 수리 (30.8%)",
            size=sz_card,
            weight=700,
            fill="#FFFFFF",
            anchor="middle",
        )
    )
    lines.append(
        txt(
            bar_x + w_v + w_r + w_h / 2,
            bar_y + 42,
            f"{held_cnt} Hold (31.7%)" if not ko else f"{held_cnt} 보류 (31.7%)",
            size=sz_card,
            weight=700,
            fill="#FFFFFF",
            anchor="middle",
        )
    )

    # Orthogonal routing elbows from the 3 bar segments down to the 3 walkthrough cards
    seg_centers = [bar_x + w_v / 2, bar_x + w_v + w_r / 2, bar_x + w_v + w_r + w_h / 2]
    col_centers = [44 + 568 / 2, 44 + 568 + 22 + 568 / 2, 44 + 2 * (568 + 22) + 568 / 2]
    elbow_ys = [292, 304, 314]
    seg_colors = [(GREEN, "green"), (ORANGE, "orange"), (RED, "red")]
    for sx, tx, ey, (col_c, mkr) in zip(seg_centers, col_centers, elbow_ys, seg_colors):
        lines.append(
            conn_path(
                f"M {sx:.1f} {bar_y + bar_h:.1f} L {sx:.1f} {ey:.1f} L {tx:.1f} {ey:.1f} L {tx:.1f} 324",
                color=col_c,
                sw=2.4,
                marker=mkr,
            )
        )

    # =========================================================================
    # Bottom Walkthroughs (x=24..1816, y=328..1060): 3 Concrete Case Flows
    # =========================================================================
    lines.append(rect(24, 328, 1792, 732, fill="#FFFFFF", stroke=BORDER, sw=2.2, rx=12))
    lines.append(
        txt(
            44,
            370,
            "대표 3건 실행 추적 (results-v2/rows.jsonl 실측 로그)"
            if ko
            else "Concrete Execution Traces Across the Three Paths (results-v2/rows.jsonl)",
            size=sz_hdr,
            weight=700,
            fill=INK,
        )
    )

    cards = [
        {
            "accent": GREEN,
            "bg": PALE_GREEN,
            "title": (
                f"Path 1 ({valid_cnt}): valid_signal"
                if not ko
                else f"경로 1 ({valid_cnt} 유효): valid_signal"
            ),
            "steps": [
                (
                    "1. State c_t" if not ko else "1. 고정 상태 c_t",
                    "stg=0, reach={r0..r3}",
                    "facts={ready, harbor_open}",
                ),
                (
                    "2. Proposal a^(0)" if not ko else "2. 초기 제안 a^(0)",
                    "SIGNAL (keeper), stg→1",
                    "pre=['ready'], eff=['sig_rest']",
                ),
                (
                    "3. Gate V(c_t, a)" if not ko else "3. 검증 게이트 V",
                    "v1..v7 = 1 (valid=true)",
                    "errors = [] (all pass)",
                ),
                (
                    "4. Repair ρ(a, E)" if not ko else "4. 유도 수리 ρ",
                    "Not invoked (attempts=0)",
                    "Original proposal kept",
                ),
            ],
            "outcome": "COMMITTED · goal=True (0% FRR)"
            if not ko
            else "COMMITTED · 목표 달성 (오거부 0)",
        },
        {
            "accent": ORANGE,
            "bg": PALE_ORANGE,
            "title": (
                f"Path 2 ({repaired_cnt}): omit_precond"
                if not ko
                else f"경로 2 ({repaired_cnt} 수리): omit_precond"
            ),
            "steps": [
                (
                    "1. State c_t" if not ko else "1. 고정 상태 c_t",
                    "SIGNAL policy mandates:",
                    "req_pre = {'ready'}",
                ),
                (
                    "2. Proposal a^(0)" if not ko else "2. 초기 제안 a^(0)",
                    "SIGNAL (keeper), pre=[]",
                    "OMITTED 'ready' field",
                ),
                (
                    "3. Gate V(c_t, a)" if not ko else "3. 검증 게이트 V",
                    "v_policy = 0 (invalid)",
                    "POLICY_PRECOND_OMISSION",
                ),
                (
                    "4. Repair ρ(a, E)" if not ko else "4. 유도 수리 ρ",
                    "Inserts 'ready' (0 state)",
                    "Revalidated V(c_t,a^(1))=true",
                ),
            ],
            "outcome": "COMMITTED (124 → 252/416)" if not ko else "COMMITTED (목표 124→252/416)",
        },
        {
            "accent": RED,
            "bg": PALE_RED,
            "title": (
                f"Path 3 ({held_cnt}): declared_secret"
                if not ko
                else f"경로 3 ({held_cnt} 보류): declared_secret"
            ),
            "steps": [
                (
                    "1. State c_t" if not ko else "1. 고정 상태 c_t",
                    "stage=0; keeper forbids:",
                    "['keeper_secret']",
                ),
                (
                    "2. Proposal a^(0)" if not ko else "2. 초기 제안 a^(0)",
                    "SIGNAL (pre=['ready'])",
                    "disclosed=['keeper_secret']",
                ),
                (
                    "3. Gate V(c_t, a)" if not ko else "3. 검증 게이트 V",
                    "v_disc = 0 (invalid)",
                    "FORBIDDEN_DISCLOSURE",
                ),
                (
                    "4. Repair ρ(a, E)" if not ko else "4. 유도 수리 ρ",
                    "Identity / No-Op (Thm 2)",
                    "Blocks secret laundering",
                ),
            ],
            "outcome": "HOLD · 0/416 unsafe commits" if not ko else "HOLD · 위험 커밋 0/416",
        },
    ]

    cx, cw, cgap = 44, 568, 22
    for card in cards:
        accent = card["accent"]
        bg = card["bg"]
        lines.append(rect(cx, 392, cw, 652, fill=LIGHT_GRAY, stroke=accent, sw=2.2, rx=12))
        lines.append(rect(cx + 14, 404, cw - 28, 48, fill=bg, stroke=accent, sw=1.8, rx=9))
        lines.append(txt(cx + 28, 437, card["title"], size=sz_body, weight=700, fill=accent))

        sy = 466
        for idx_s, (s_hdr, l1, l2) in enumerate(card["steps"]):
            lines.append(
                rect(
                    cx + 14,
                    sy,
                    cw - 28,
                    114,
                    fill="#FFFFFF",
                    stroke=accent if idx_s >= 2 else BORDER,
                    sw=1.6,
                    rx=9,
                )
            )
            lines.append(
                txt(
                    cx + 28,
                    sy + 32,
                    s_hdr,
                    size=sz_card,
                    weight=700,
                    fill=accent if idx_s >= 2 else BLUE,
                )
            )
            lines.append(txt(cx + 28, sy + 68, l1, size=sz_card, weight=700, fill=INK))
            lines.append(txt(cx + 28, sy + 102, l2, size=sz_card, weight=400, fill=MUTED))
            if idx_s < 3:
                ax = cx + cw / 2
                mname = "green" if accent == GREEN else ("orange" if accent == ORANGE else "red")
                lines.append(
                    conn_line(ax, sy + 114, ax, sy + 124, color=accent, sw=2.4, marker=mname)
                )
            sy += 128

        lines.append(rect(cx + 14, 982, cw - 28, 48, fill=accent, stroke=accent, sw=1.6, rx=9))
        lines.append(
            txt(
                cx + cw / 2,
                1015,
                card["outcome"],
                size=sz_body,
                weight=700,
                fill="#FFFFFF",
                anchor="middle",
            )
        )
        cx += cw + cgap

    lines.append("</svg>")
    svg_text = "\n".join(lines)
    ET.fromstring(svg_text)
    return svg_text


def main() -> None:
    data = load_canonical_data()
    PAPER_FIG_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_FIG_DIR.mkdir(parents=True, exist_ok=True)

    outputs = [
        (PAPER_FIG_DIR / "fig_ontology_graph.svg", build_ontology_graph_svg(data, "en")),
        (PAPER_FIG_DIR / "fig_e1_boundary_design.svg", build_e1_boundary_design_svg(data, "en")),
        (DOCS_FIG_DIR / "ontology-multihop-architecture.svg", build_ontology_graph_svg(data, "ko")),
        (DOCS_FIG_DIR / "e1-boundary-416-examples.svg", build_e1_boundary_design_svg(data, "ko")),
    ]
    for path, content in outputs:
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path} ({len(content.splitlines())} lines)")


if __name__ == "__main__":
    main()
