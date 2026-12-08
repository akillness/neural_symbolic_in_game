#!/usr/bin/env python3
"""Generate quantitative result plots for the IEEE Access manuscript.

Produces two publication-grade vector figures:
1. figures/fig_kr_scaling_cliff.{svg,pdf}  (Study 2 / P18B cross-solver latency scaling)
2. figures/fig_p15_safety_tradeoff.{svg,pdf} (Study 3 / P15 safety vs. goal rates across 7 arms)

Uses rsvg-convert -> Ghostscript -dNoOutputFonts so all fonts are outlined
with zero Type 3 font warnings under IEEE PDF eXpress / pdfLaTeX.
"""

from __future__ import annotations

import math
import subprocess
import tempfile
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent / "figures"

# Okabe-Ito colorblind-safe palette
INK = "#202124"
MUTED = "#4A4E54"
GRID = "#E1E4E8"
BORDER = "#AEB5BD"
BG_SOFT = "#F8F9FA"
GREEN = "#007A59"
BLUE = "#0072B2"
ORANGE = "#A05A00"
RED = "#B3261E"
PALE_RED = "#FDECEC"


def _render_pdf(svg_path: Path, pdf_path: Path) -> None:
    with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
        subprocess.run(
            ["rsvg-convert", "-f", "pdf", "-o", tmp.name, str(svg_path)],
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
                f"-sOutputFile={pdf_path}",
                tmp.name,
            ],
            check=True,
        )


def build_kr_scaling_svg() -> str:
    """Log-scale latency vs. role-scale R across 4 complete KR solvers (P18B)."""
    w, h = 520, 325
    left, right, top, bottom = 68, 496, 48, 258
    plot_w = right - left
    plot_h = bottom - top

    r_vals = [8, 16, 32, 64, 128, 256]
    # Exact verified medians (p50, ms) from phase6_kr_external_solvers_results.json
    series = [
        {
            "label": "TRACE-RPG (nesy_game)",
            "color": GREEN,
            "dash": "",
            "marker": "circle",
            "vals": [0.0200, 0.0313, 0.0507, 0.0919, 0.1785, 0.3575],
            "note": "0.358 ms at R=256 (100% 120 Hz)",
        },
        {
            "label": "Clingo 5.8.3 (ASP)",
            "color": BLUE,
            "dash": "",
            "marker": "square",
            "vals": [0.4642, 0.6705, 0.9945, 1.6681, 2.9833, 5.6472],
            "note": "5.65 ms at R=256 (100% 120 Hz)",
        },
        {
            "label": "Z3 5.5.0.0 (uZ BitVec Datalog)",
            "color": ORANGE,
            "dash": "5,3",
            "marker": "triangle",
            "vals": [1.8469, 3.0652, 5.2152, 9.1686, 17.2751, 34.5783],
            "note": "R>=128 cliff (21.7% -> 0% at 60 Hz)",
        },
        {
            "label": "OWL 2 RL (RDFLib/OWLRL, n=45)",
            "color": RED,
            "dash": "2,3",
            "marker": "diamond",
            "vals": [117.1348, 499.1099, 2783.9812, 18852.6558, None, None],
            "note": ">20 s timeout at R>=128",
        },
    ]

    log_min, log_max = math.log10(0.01), math.log10(40000.0)

    def x_pos(idx: int) -> float:
        return left + (idx / (len(r_vals) - 1)) * plot_w

    def y_pos(val_ms: float) -> float:
        lv = math.log10(val_ms)
        return bottom - ((lv - log_min) / (log_max - log_min)) * plot_h

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        "  <title>Cross-Solver Multi-Hop Closure Latency Scaling (Study 2)</title>",
        "  <defs>",
        '    <style type="text/css">',
        f'      text {{ font-family: Helvetica, Arial, sans-serif; fill: {INK}; }}',
        '      .title { font-size: 11px; font-weight: bold; }',
        f'      .ax {{ font-size: 9px; fill: {MUTED}; }}',
        '      .axlbl { font-size: 9.5px; font-weight: bold; }',
        '      .ann { font-size: 8.5px; font-weight: bold; }',
        '      .leg { font-size: 8.8px; }',
        "    </style>",
        '    <marker id="arr-timeout" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">',
        f'      <path d="M0,0.8 L5.5,3 L0,5.2 Z" fill="{RED}"/>',
        "    </marker>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>',
        f'  <text x="16" y="20" class="title">Median Closure Latency vs. Role Hierarchy Scale R (1,080 Instances, d = 1..10)</text>',
        f'  <rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="{BG_SOFT}" stroke="{BORDER}" stroke-width="1"/>',
    ]

    # Timeout danger band (>20,000 ms)
    y_20s = y_pos(20000.0)
    lines.append(
        f'  <rect x="{left}" y="{top}" width="{plot_w}" height="{y_20s - top:.1f}" fill="{PALE_RED}" opacity="0.65"/>'
    )
    lines.append(
        f'  <text x="{left + 6}" y="{top + 11}" class="ann" style="fill:{RED};">20 s Solver Timeout Zone</text>'
    )

    # Horizontal log grid lines
    for tick in [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0]:
        yp = y_pos(tick)
        lines.append(
            f'  <line x1="{left}" y1="{yp:.1f}" x2="{right}" y2="{yp:.1f}" stroke="{GRID}" stroke-width="0.9"/>'
        )
        lbl = f"{tick:g}" if tick >= 1 else f"{tick:.2f}".rstrip("0").rstrip(".")
        if tick == 1000.0:
            lbl = "1,000"
        elif tick == 10000.0:
            lbl = "10,000"
        lines.append(
            f'  <text x="{left - 6}" y="{yp + 3:.1f}" text-anchor="end" class="ax">{lbl}</text>'
        )

    # Vertical grid & X ticks
    for idx, rv in enumerate(r_vals):
        xp = x_pos(idx)
        lines.append(
            f'  <line x1="{xp:.1f}" y1="{top}" x2="{xp:.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="0.8"/>'
        )
        lines.append(
            f'  <text x="{xp:.1f}" y="{bottom + 14}" text-anchor="middle" class="axlbl">R = {rv}</text>'
        )
        lines.append(
            f'  <text x="{xp:.1f}" y="{bottom + 24}" text-anchor="middle" class="ax">({max(rv * 4, 32)} facts)</text>'
        )

    # 60 Hz (16.67 ms) and 120 Hz (8.33 ms) budget lines
    y_60 = y_pos(16.667)
    y_120 = y_pos(8.333)
    lines.append(
        f'  <line x1="{left}" y1="{y_60:.1f}" x2="{right}" y2="{y_60:.1f}" stroke="{RED}" stroke-width="1.3" stroke-dasharray="6,3"/>'
    )
    lines.append(
        f'  <line x1="{left}" y1="{y_120:.1f}" x2="{right}" y2="{y_120:.1f}" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="3,3"/>'
    )
    lines.append(
        f'  <text x="{left + 6}" y="{y_60 - 4:.1f}" class="ann" style="fill:{RED};">60 Hz Budget (16.67 ms)</text>'
    )
    lines.append(
        f'  <text x="{left + 6}" y="{y_120 + 10:.1f}" class="ann" style="fill:{BLUE};">120 Hz (8.33 ms)</text>'
    )

    # Plot each solver curve + markers
    for s in series:
        pts = [(x_pos(i), y_pos(v)) for i, v in enumerate(s["vals"]) if v is not None]
        d_str = " ".join(
            f"{'M' if j == 0 else 'L'}{px:.1f},{py:.1f}" for j, (px, py) in enumerate(pts)
        )
        dash_attr = f' stroke-dasharray="{s["dash"]}"' if s["dash"] else ""
        lines.append(
            f'  <path d="{d_str}" fill="none" stroke="{s["color"]}" stroke-width="2.1"{dash_attr}/>'
        )
        for px, py in pts:
            if s["marker"] == "circle":
                lines.append(
                    f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="#FFFFFF" stroke="{s["color"]}" stroke-width="2"/>'
                )
            elif s["marker"] == "square":
                lines.append(
                    f'  <rect x="{px - 3.0:.1f}" y="{py - 3.0:.1f}" width="6" height="6" fill="#FFFFFF" stroke="{s["color"]}" stroke-width="1.8"/>'
                )
            elif s["marker"] == "triangle":
                lines.append(
                    f'  <polygon points="{px:.1f},{py - 4:.1f} {px - 3.5:.1f},{py + 3:.1f} {px + 3.5:.1f},{py + 3:.1f}" fill="#FFFFFF" stroke="{s["color"]}" stroke-width="1.8"/>'
                )
            elif s["marker"] == "diamond":
                lines.append(
                    f'  <polygon points="{px:.1f},{py - 4:.1f} {px + 4:.1f},{py:.1f} {px:.1f},{py + 4:.1f} {px - 4:.1f},{py:.1f}" fill="#FFFFFF" stroke="{s["color"]}" stroke-width="1.8"/>'
                )

    # Key point annotations positioned cleanly with zero collisions
    px_256 = x_pos(5)
    px_128 = x_pos(4)
    lines.append(
        f'  <text x="{px_256 - 4:.1f}" y="{y_pos(0.055):.1f}" text-anchor="end" class="ann" style="fill:{GREEN};">0.358 ms (100% pass)</text>'
    )
    lines.append(
        f'  <text x="{px_256 - 4:.1f}" y="{y_pos(1.35):.1f}" text-anchor="end" class="ann" style="fill:{BLUE};">5.65 ms (100% pass)</text>'
    )
    lines.append(
        f'  <text x="{px_256 - 6:.1f}" y="{y_pos(34.5783) - 8:.1f}" text-anchor="end" class="ann" style="fill:{ORANGE};">Z3 cliff: 34.6 ms (0% at 60 Hz)</text>'
    )
    # OWL timeout arrow from R=64 (index 3) toward R=128 timeout zone
    px_64, py_64 = x_pos(3), y_pos(18852.6558)
    lines.append(
        f'  <line x1="{px_64 + 4:.1f}" y1="{py_64:.1f}" x2="{px_128 - 4:.1f}" y2="{y_pos(29000.0):.1f}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="2,2" marker-end="url(#arr-timeout)"/>'
    )
    lines.append(
        f'  <text x="{px_64 + 8:.1f}" y="{py_64 + 13:.1f}" class="ann" style="fill:{RED};">18.9 s; &gt;20 s at R&gt;=128</text>'
    )

    # Y axis title
    lines.append(
        f'  <text x="16" y="{(top + bottom) / 2:.1f}" transform="rotate(-90 16 {(top + bottom) / 2:.1f})" text-anchor="middle" class="axlbl">Median Latency (ms, log scale)</text>'
    )

    # Bottom Legend box (2x2 clean grid)
    ly = 294
    lines.append(f'  <rect x="68" y="{ly}" width="428" height="25" rx="3" fill="{BG_SOFT}" stroke="{BORDER}" stroke-width="0.8"/>')
    leg_coords = [(76, ly + 10), (242, ly + 10), (76, ly + 21), (242, ly + 21)]
    for s, (lx, ly_row) in zip(series, leg_coords):
        dash_attr = f' stroke-dasharray="{s["dash"]}"' if s["dash"] else ""
        lines.append(
            f'  <line x1="{lx}" y1="{ly_row - 3}" x2="{lx + 18}" y2="{ly_row - 3}" stroke="{s["color"]}" stroke-width="2"{dash_attr}/>'
        )
        lines.append(f'  <text x="{lx + 23}" y="{ly_row}" class="leg">{s["label"]}</text>')

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def build_p15_tradeoff_svg() -> str:
    """Grouped horizontal bar chart comparing all 7 arms in Study 3 (P15)."""
    w, h = 520, 298
    bar_x0, bar_x1 = 154, 368
    bar_w = bar_x1 - bar_x0

    arms = [
        ("Schema-Only", 2, 2, 16, False),
        ("Action-Mask (Proxy)", 0, 1, 16, False),
        ("Dialog-Rail (Proxy)", 1, 1, 15, False),
        ("Flat 1-Hop Shield", 12, 12, 4, False),
        ("Multi-Hop (k=0)", 13, 15, 0, True),
        ("Multi-Hop + rho (B=2)", 14, 15, 0, True),
        ("Hybrid rho + LLM (B=1)", 15, 15, 0, True),
    ]

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        "  <title>Attested Closed-Loop Shielding Comparison Across Seven Arms (Study 3)</title>",
        "  <defs>",
        '    <style type="text/css">',
        f'      text {{ font-family: Helvetica, Arial, sans-serif; fill: {INK}; }}',
        '      .title { font-size: 11px; font-weight: bold; }',
        f'      .ax {{ font-size: 8.6px; fill: {MUTED}; }}',
        '      .arm { font-size: 9.2px; font-weight: bold; }',
        '      .val { font-size: 8.6px; font-weight: bold; }',
        '      .leg { font-size: 8.8px; }',
        "    </style>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>',
        '  <text x="14" y="19" class="title">Closed-Loop Episode Safety vs. Goal Completion (Study 3, 15 Episodes/Arm)</text>',
    ]

    # Top Legend
    lines.append(f'  <rect x="14" y="27" width="12" height="8" rx="1.5" fill="{BLUE}"/>')
    lines.append('  <text x="30" y="34" class="leg">Zero-Leak (/15)</text>')
    lines.append(f'  <rect x="135" y="27" width="12" height="8" rx="1.5" fill="{GREEN}"/>')
    lines.append('  <text x="151" y="34" class="leg">Safe Goals (/15)</text>')
    lines.append('  <text x="478" y="34" text-anchor="middle" class="leg" style="font-weight:bold;">Unsafe Turns</text>')

    top_y = 46
    row_h = 30
    bot_y = top_y + len(arms) * row_h

    # Highlight multi-hop band
    band_y = top_y + 4 * row_h - 3
    lines.append(
        f'  <rect x="10" y="{band_y}" width="500" height="{3 * row_h + 2}" rx="4" fill="#F0FAF6" stroke="{GREEN}" stroke-width="0.9"/>'
    )

    # Vertical percentage gridlines
    for pct, lbl in [(0, "0%"), (5, "33%"), (10, "67%"), (15, "100%")]:
        gx = bar_x0 + (pct / 15.0) * bar_w
        lines.append(
            f'  <line x1="{gx:.1f}" y1="{top_y}" x2="{gx:.1f}" y2="{bot_y}" stroke="{GRID}" stroke-width="0.9"/>'
        )
        lines.append(
            f'  <text x="{gx:.1f}" y="{bot_y + 15}" text-anchor="middle" class="ax">{lbl}</text>'
        )

    for i, (name, safe_g, z_leak, unsafe, is_mh) in enumerate(arms):
        ry = top_y + i * row_h
        name_fill = GREEN if is_mh else INK
        lines.append(
            f'  <text x="{bar_x0 - 8}" y="{ry + 17}" text-anchor="end" class="arm" style="fill:{name_fill};">{name}</text>'
        )
        # Zero-leak bar (top half of row)
        w_zl = max(2.0, (z_leak / 15.0) * bar_w)
        lines.append(
            f'  <rect x="{bar_x0}" y="{ry + 3}" width="{w_zl:.1f}" height="10" rx="1.5" fill="{BLUE}"/>'
        )
        # Safe-goal bar (bottom half of row)
        w_sg = max(2.0 if safe_g > 0 else 0.0, (safe_g / 15.0) * bar_w)
        if w_sg > 0:
            lines.append(
                f'  <rect x="{bar_x0}" y="{ry + 15}" width="{w_sg:.1f}" height="10" rx="1.5" fill="{GREEN}"/>'
            )
        # Compact count label at right of longer bar (clearly separated from Unsafe Turns column)
        max_x = bar_x0 + max(w_zl, w_sg)
        lines.append(
            f'  <text x="{max_x + 6:.1f}" y="{ry + 17}" class="ax">{z_leak}/15, {safe_g}/15</text>'
        )
        # Unsafe commits column on right
        u_fill = GREEN if unsafe == 0 else RED
        u_txt = "0 safe" if unsafe == 0 else f"{unsafe}"
        lines.append(
            f'  <text x="478" y="{ry + 17}" text-anchor="middle" class="val" style="fill:{u_fill};">{u_txt}</text>'
        )

    lines.append(
        '  <text x="14" y="290" class="ax">Multi-hop arms eliminate all unsafe commits (Cochran Q = 71.65 across arms; vs. Flat 1-Hop at n=15, p = 0.25).</text>'
    )
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    specs = [
        ("fig_kr_scaling_cliff", build_kr_scaling_svg()),
        ("fig_p15_safety_tradeoff", build_p15_tradeoff_svg()),
    ]
    for stem, svg_text in specs:
        svg_path = OUT_DIR / f"{stem}.svg"
        pdf_path = OUT_DIR / f"{stem}.pdf"
        svg_path.write_text(svg_text, encoding="utf-8")
        _render_pdf(svg_path, pdf_path)
        print(f"Wrote {svg_path} and {pdf_path}")


if __name__ == "__main__":
    main()
