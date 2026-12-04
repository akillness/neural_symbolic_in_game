#!/usr/bin/env python3
"""Export evidence-tables-anatomy.drawio to SVG and PNG previews."""

import html
import pathlib
import re
import subprocess
import xml.etree.ElementTree as ET


def parse_style(style_str: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in style_str.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def strip_html_lines(val: str) -> list[tuple[str, bool]]:
    """Split Draw.io HTML value into (text, is_bold) lines."""
    if not val:
        return []
    parts = re.split(r"<br\s*/?>", val, flags=re.IGNORECASE)
    lines: list[tuple[str, bool]] = []
    for p in parts:
        is_bold = bool(re.search(r"<b>.*?</b>", p, flags=re.IGNORECASE))
        clean = re.sub(r"<[^>]+>", "", p)
        clean = html.unescape(clean).strip()
        if clean:
            lines.append((clean, is_bold))
    return lines


def main() -> None:
    repo = pathlib.Path(__file__).resolve().parent.parent
    fig_dir = repo / "docs" / "figures"
    drawio_path = fig_dir / "evidence-tables-anatomy.drawio"
    svg_path = fig_dir / "evidence-tables-anatomy.svg"
    png_path = fig_dir / "evidence-tables-anatomy.png"

    tree = ET.parse(drawio_path)
    root = tree.getroot()
    model = root.find(".//mxGraphModel")
    width = int(model.attrib.get("pageWidth", "1400"))
    height = int(model.attrib.get("pageHeight", "920"))

    vertices: dict[str, dict] = {}
    edges: list[dict] = []

    for cell in root.findall(".//mxCell"):
        cid = cell.attrib.get("id", "")
        if cell.attrib.get("vertex") == "1":
            geom = cell.find("mxGeometry")
            if geom is None:
                continue
            vertices[cid] = {
                "id": cid,
                "value": cell.attrib.get("value", ""),
                "style": parse_style(cell.attrib.get("style", "")),
                "x": float(geom.attrib.get("x", 0)),
                "y": float(geom.attrib.get("y", 0)),
                "w": float(geom.attrib.get("width", 0)),
                "h": float(geom.attrib.get("height", 0)),
            }
        elif cell.attrib.get("edge") == "1":
            edges.append(
                {
                    "id": cid,
                    "value": cell.attrib.get("value", ""),
                    "style": parse_style(cell.attrib.get("style", "")),
                    "source": cell.attrib.get("source", ""),
                    "target": cell.attrib.get("target", ""),
                }
            )

    svg_lines: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="svg-title svg-desc">',
        '  <title id="svg-title">TRACE-RPG 연구 질문과 근거: 비밀 공개를 언제 허용하는가?</title>',
        '  <desc id="svg-desc">E1은 선언된 행동의 상태 변경과 수정을, P1과 P2는 간접 공개 규칙을, P16B는 별도 기록의 Godot 재생을 검증한다. 점선은 한계를 뜻한다. 자유 대사는 행동 검사를 우회할 수 있으며 플레이 경험은 측정하지 않았다.</desc>',
        "  <defs>",
        "    <style>",
        "      text { font-family: 'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }",
        "    </style>",
    ]

    # Collect unique stroke colors for arrow markers
    marker_colors = sorted({e["style"].get("strokeColor", "#334155") for e in edges})
    for idx, col in enumerate(marker_colors):
        mid = f"arr-{idx}"
        svg_lines.append(
            f'    <marker id="{mid}" markerWidth="10" markerHeight="10" refX="8" refY="3.5" orient="auto" markerUnits="strokeWidth">'
            f'<path d="M0,0.5 L0,6.5 L9,3.5 z" fill="{col}"/></marker>'
        )
    color_to_marker = {col: f"arr-{idx}" for idx, col in enumerate(marker_colors)}
    svg_lines.append("  </defs>")

    # Render vertices in document order
    for v in vertices.values():
        st = v["style"]
        fill = st.get("fillColor", "#FFFFFF")
        stroke = st.get("strokeColor", "none")
        sw = st.get("strokeWidth", "1.5") if stroke != "none" else "0"
        rx = "10" if st.get("rounded", "0") == "1" else "0"
        x, y, w, h = v["x"], v["y"], v["w"], v["h"]
        svg_lines.append(
            f'  <rect id="{v["id"]}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )

        lines = strip_html_lines(v["value"])
        if not lines:
            continue
        font_size = float(st.get("fontSize", "14"))
        font_color = st.get("fontColor", "#0F172A")
        align = st.get("align", "center")
        line_h = font_size * 1.55
        total_h = len(lines) * line_h
        start_y = y + (h - total_h) / 2.0 + font_size * 0.85

        if align == "center":
            tx = x + w / 2.0
            anchor = "middle"
        else:
            tx = x + float(st.get("spacingLeft", "18"))
            anchor = "start"

        for i, (text, is_bold) in enumerate(lines):
            ty = start_y + i * line_h
            weight = "700" if is_bold else "400"
            svg_lines.append(
                f'  <text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{font_size:.0f}" font-weight="{weight}" fill="{font_color}">{html.escape(text)}</text>'
            )

    # Render orthogonal edges
    for e in edges:
        src = vertices.get(e["source"])
        tgt = vertices.get(e["target"])
        if not src or not tgt:
            raise ValueError(f"Edge {e['id']} has a missing endpoint")
        st = e["style"]
        sx = src["x"] + src["w"] * float(st.get("exitX", "0.5"))
        sy = src["y"] + src["h"] * float(st.get("exitY", "1.0"))
        tx = tgt["x"] + tgt["w"] * float(st.get("entryX", "0.5"))
        ty = tgt["y"] + tgt["h"] * float(st.get("entryY", "0.0"))
        mid_y = (sy + ty) / 2.0

        col = st.get("strokeColor", "#334155")
        sw = st.get("strokeWidth", "2")
        dash = ' stroke-dasharray="6 4"' if st.get("dashed") == "1" else ""
        mid = color_to_marker[col]
        d = f"M {sx:.1f} {sy:.1f} L {sx:.1f} {mid_y:.1f} L {tx:.1f} {mid_y:.1f} L {tx:.1f} {ty:.1f}"
        svg_lines.append(
            f'  <path id="{e["id"]}" d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{dash} marker-end="url(#{mid})"/>'
        )
        if e["value"]:
            lx = (sx + tx) / 2.0
            ly = mid_y - 8.0
            fsize = st.get("fontSize", "12")
            fcol = st.get("fontColor", col)
            label_width = (len(e["value"]) + 1) * float(fsize)
            svg_lines.append(
                f'  <rect x="{lx - label_width / 2:.1f}" y="{ly - 13:.1f}" width="{label_width:.1f}" height="18" rx="4" fill="#F8FAFC" stroke="none"/>'
            )
            svg_lines.append(
                f'  <text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="{fsize}" font-weight="700" fill="{fcol}">{html.escape(e["value"])}</text>'
            )

    svg_lines.append("</svg>")
    svg_path.write_text("\n".join(svg_lines) + "\n", encoding="utf-8")

    subprocess.run(
        ["rsvg-convert", "-o", str(png_path), str(svg_path)],
        check=True,
    )
    print(f"Exported {svg_path.name} and {png_path.name} from {drawio_path.name}")


if __name__ == "__main__":
    main()
