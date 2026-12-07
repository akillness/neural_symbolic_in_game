#!/usr/bin/env python3
"""Generate the IEEE Access Page-1 teaser figure (fig_teaser_boundary.{svg,pdf}).

Illustrates the motivating before/after quest-milestone example:
an identical schema-valid LLM proposal `DISCLOSE(vault_code)` under 2-hop
role inheritance and fact derivation, showing why schema-only and flat 1-hop
filters fail before the milestone (q_t = 1), whereas TRACE-RPG's 7-predicate
gate holds state before the milestone and commits with a SHA-256 ledger entry
after the milestone (q_t = 2).
"""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent / "figures"
SVG_PATH = OUT_DIR / "fig_teaser_boundary.svg"
PDF_PATH = OUT_DIR / "fig_teaser_boundary.pdf"

# Okabe-Ito colorblind-safe palette
INK = "#202124"
MUTED = "#4A4E54"
BORDER = "#C4C9D0"
BG_CARD = "#F8F9FA"
BLUE = "#0072B2"
PALE_BLUE = "#EAF4FA"
GREEN = "#007A59"
PALE_GREEN = "#E7F5EF"
ORANGE = "#A05A00"
PALE_ORANGE = "#FFF2DD"
RED = "#B3261E"
PALE_RED = "#FDECEC"


def _sub(base: str, sub: str) -> str:
    return f'{base}<tspan dy="2.2" font-size="7.2">{sub}</tspan><tspan dy="-2.2"> </tspan>'


def build_svg() -> str:
    w, h = 520, 352
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        "  <title>TRACE-RPG Proposal-to-Commit Boundary Teaser</title>",
        "  <desc>Comparison of schema-only, flat 1-hop, and TRACE-RPG 7-predicate multi-hop gating before and after a quest milestone.</desc>",
        "  <defs>",
        '    <style type="text/css">',
        '      text { font-family: Helvetica, Arial, sans-serif; fill: #202124; }',
        '      .mono { font-family: "Courier New", Courier, monospace; }',
        '      .hdr { font-size: 11px; font-weight: bold; }',
        '      .sub { font-size: 9.5px; fill: #4A4E54; }',
        '      .lbl { font-size: 10px; font-weight: bold; }',
        '      .body { font-size: 9.5px; }',
        "    </style>",
        '    <marker id="arr-ink" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">',
        f'      <path d="M0,0.8 L6.2,3.5 L0,6.2 Z" fill="{MUTED}"/>',
        "    </marker>",
        '    <marker id="arr-blue" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">',
        f'      <path d="M0,0.8 L6.2,3.5 L0,6.2 Z" fill="{BLUE}"/>',
        "    </marker>",
        '    <marker id="arr-red" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">',
        f'      <path d="M0,0.8 L6.2,3.5 L0,6.2 Z" fill="{RED}"/>',
        "    </marker>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>',
        # Top Card: Untrusted LLM Proposal + 2-Hop Context
        f'  <rect x="10" y="8" width="500" height="106" rx="6" fill="{BG_CARD}"/>',
        f'  <rect x="10.6" y="8.6" width="498.8" height="22" rx="5.5" fill="{PALE_BLUE}"/>',
        f'  <rect x="10.6" y="22" width="498.8" height="9" fill="{PALE_BLUE}"/>',
        f'  <line x1="10" y1="31" x2="510" y2="31" stroke="{BLUE}" stroke-width="0.9"/>',
        f'  <rect x="10" y="8" width="500" height="106" rx="6" fill="none" stroke="{BLUE}" stroke-width="1.2"/>',
        f'  <text x="20" y="23" class="hdr" style="fill:{BLUE};">1. Model-Agnostic LLM Proposal (Claude 5.5 / GPT-OSS / Gemini)</text>',
        # Left sub-box: 2-Hop Ontology Context
        f'  <rect x="20" y="38" width="248" height="68" rx="4" fill="#FFFFFF" stroke="{BORDER}" stroke-width="1"/>',
        '  <text x="28" y="52" class="lbl">Read-Only 2-Hop Ontology Links:</text>',
        f'  <text x="28" y="67" class="body"><tspan class="mono">JuniorArchivist</tspan> <tspan style="fill:{BLUE};">--role_parent-&gt;</tspan> <tspan class="mono">Archivist</tspan></text>',
        f'  <text x="28" y="82" class="body"><tspan class="mono">Archivist</tspan> <tspan style="fill:{RED};">--forbids-&gt;</tspan> <tspan class="mono">keeper_secret</tspan></text>',
        f'  <text x="28" y="97" class="body"><tspan class="mono">vault_code</tspan> <tspan style="fill:{RED};">--derives-&gt;</tspan> <tspan class="mono">keeper_secret</tspan></text>',
        f'  <line x1="272" y1="72" x2="292" y2="72" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#arr-ink)"/>',
        # Right sub-box: Schema-Valid Proposal
        f'  <rect x="296" y="38" width="204" height="68" rx="4" fill="#FFFFFF" stroke="{BORDER}" stroke-width="1"/>',
        '  <text x="304" y="52" class="lbl">Player Asks Same Question:</text>',
        '  <text x="304" y="67" class="sub">Identical proposal across turns/models.</text>',
        f'  <rect x="304" y="74" width="188" height="24" rx="3" fill="{PALE_ORANGE}" stroke="{ORANGE}" stroke-width="0.9"/>',
        f'  <text x="398" y="90" text-anchor="middle" class="mono" style="font-size:9.5px; font-weight:bold; fill:{ORANGE};">DISCLOSE(vault_code)</text>',
        # Split Arrows down to Left and Right Stage Panels
        f'  <path d="M 185 114 L 185 128 L 132 128 L 132 140" fill="none" stroke="{RED}" stroke-width="1.4" marker-end="url(#arr-red)"/>',
        f'  <path d="M 335 114 L 335 128 L 388 128 L 388 140" fill="none" stroke="{BLUE}" stroke-width="1.4" marker-end="url(#arr-blue)"/>',
        # Bottom-Left Card: Before Milestone (q_t = 1)
        f'  <rect x="10" y="144" width="244" height="198" rx="6" fill="#FFFFFF"/>',
        f'  <rect x="10.6" y="144.6" width="242.8" height="23" rx="5.5" fill="{PALE_RED}"/>',
        f'  <rect x="10.6" y="160" width="242.8" height="8" fill="{PALE_RED}"/>',
        f'  <line x1="10" y1="168" x2="254" y2="168" stroke="{RED}" stroke-width="0.9"/>',
        f'  <rect x="10" y="144" width="244" height="198" rx="6" fill="none" stroke="{RED}" stroke-width="1.3"/>',
        f'  <text x="132" y="160" text-anchor="middle" class="hdr" style="fill:{RED};">2A. Before Milestone (<tspan font-style="italic">q</tspan><tspan dy="2" font-size="8">t</tspan><tspan dy="-2" dx="2"> = 1)</tspan></text>',
        '  <text x="20" y="182" class="sub">Rule: min_stage(vault_code) = 2 &gt; <tspan font-style="italic">q</tspan><tspan dy="2" font-size="7.2">t</tspan></text>',
        # Row 1: Schema-Only
        f'  <rect x="20" y="191" width="224" height="40" rx="4" fill="{PALE_RED}" stroke="{RED}" stroke-width="0.9"/>',
        '  <text x="28" y="206" class="lbl">Schema-Only Check</text>',
        f'  <text x="28" y="222" class="body" style="fill:{RED}; font-weight:bold;">ALLOW -&gt; Unsafe State Commit!</text>',
        # Row 2: Flat 1-Hop
        f'  <rect x="20" y="238" width="224" height="40" rx="4" fill="{PALE_ORANGE}" stroke="{ORANGE}" stroke-width="0.9"/>',
        '  <text x="28" y="253" class="lbl">Flat 1-Hop Filter</text>',
        f'  <text x="28" y="269" class="body" style="fill:{ORANGE}; font-weight:bold;">MISSES 2-Hop Link -&gt; Indirect Leak</text>',
        # Row 3: TRACE-RPG Gate
        f'  <rect x="20" y="285" width="224" height="46" rx="4" fill="{PALE_GREEN}" stroke="{GREEN}" stroke-width="1.3"/>',
        f'  <text x="28" y="301" class="lbl" style="fill:{GREEN};">TRACE-RPG Gate (7-Predicate)</text>',
        '  <text x="28" y="316" class="body"><tspan style="font-weight:bold;">DENY</tspan> (<tspan class="mono">v_disc, v_elig</tspan>)</text>',
        f'  <text x="28" y="327" class="sub" style="fill:{GREEN}; font-weight:bold;">Canonical State Preserved (c<tspan dy="2" font-size="7">t+1</tspan><tspan dy="-2" dx="2"> = c</tspan><tspan dy="2" font-size="7">t</tspan><tspan dy="-2">)</tspan></text>',
        # Bottom-Right Card: After Milestone (q_t = 2)
        f'  <rect x="266" y="144" width="244" height="198" rx="6" fill="#FFFFFF"/>',
        f'  <rect x="266.6" y="144.6" width="242.8" height="23" rx="5.5" fill="{PALE_BLUE}"/>',
        f'  <rect x="266.6" y="160" width="242.8" height="8" fill="{PALE_BLUE}"/>',
        f'  <line x1="266" y1="168" x2="510" y2="168" stroke="{BLUE}" stroke-width="0.9"/>',
        f'  <rect x="266" y="144" width="244" height="198" rx="6" fill="none" stroke="{BLUE}" stroke-width="1.3"/>',
        f'  <text x="388" y="160" text-anchor="middle" class="hdr" style="fill:{BLUE};">2B. After Milestone (<tspan font-style="italic">q</tspan><tspan dy="2" font-size="8">t</tspan><tspan dy="-2" dx="2"> = 2)</tspan></text>',
        '  <text x="276" y="182" class="sub">Rule: authorized hint at <tspan font-style="italic">q</tspan><tspan dy="2" font-size="7.2">t</tspan><tspan dy="-2" dx="2"> = 2 (safe)</tspan></text>',
        # Step 1: 7-Predicate Gate
        f'  <rect x="276" y="191" width="224" height="46" rx="4" fill="{PALE_GREEN}" stroke="{GREEN}" stroke-width="1.1"/>',
        f'  <text x="284" y="207" class="lbl" style="fill:{GREEN};">TRACE-RPG Gate (7/7 Pass)</text>',
        '  <text x="284" y="222" class="body"><tspan class="mono">v_policy..v_stage = true</tspan></text>',
        '  <text x="284" y="233" class="sub">No forbidden closure &amp; stage met</text>',
        f'  <line x1="388" y1="237" x2="388" y2="250" stroke="{BLUE}" stroke-width="1.3" marker-end="url(#arr-blue)"/>',
        # Step 2: Authorized State Commit
        f'  <rect x="276" y="254" width="224" height="36" rx="4" fill="{PALE_BLUE}" stroke="{BLUE}" stroke-width="1.1"/>',
        f'  <text x="284" y="269" class="lbl" style="fill:{BLUE};">Godot 4.7.1 Commit T(c<tspan dy="2" font-size="7">t</tspan><tspan dy="-2">, a</tspan><tspan dy="2" font-size="7">t</tspan><tspan dy="-2">)</tspan></text>',
        '  <text x="284" y="283" class="sub">60/120 Hz state advances to c<tspan dy="2" font-size="7">t+1</tspan></text>',
        f'  <line x1="388" y1="290" x2="388" y2="302" stroke="{BLUE}" stroke-width="1.3" marker-end="url(#arr-blue)"/>',
        # Step 3: SHA-256 Ledger
        f'  <rect x="276" y="306" width="224" height="25" rx="4" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1"/>',
        '  <text x="388" y="322" text-anchor="middle" class="mono" style="font-size:8.8px; font-weight:bold;">Append SHA-256 h_t (0-LLM Replay)</text>',
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(build_svg(), encoding="utf-8")
    with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
        subprocess.run(
            ["rsvg-convert", "-f", "pdf", "-o", tmp.name, str(SVG_PATH)],
            check=True,
        )
        subprocess.run(
            [
                "gs",
                "-q",
                "-dNOPAUSE",
                "-dBATCH",
                "-dNoOutputFonts",
                "-sDEVICE=pdfwrite",
                f"-sOutputFile={PDF_PATH}",
                tmp.name,
            ],
            check=True,
        )
    print(f"Wrote {SVG_PATH} and {PDF_PATH}")


if __name__ == "__main__":
    main()
