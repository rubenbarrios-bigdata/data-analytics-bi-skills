# -*- coding: utf-8 -*-
"""
Auditor Integral Pre-Entrega Data App Power BI (PBIP / PBIR / TMDL / WCAG 2.1)
Valida automáticamente ANTES de entregar al usuario:
  1. Contraste matemático WCAG 2.1 (>= 4.5:1 texto normal, >= 3.0:1 títulos/callouts grandes) en Theme.json.
  2. Piso tipográfico mandatorio (>= 11 pt) en Theme.json y visuales PBIR.
  3. Cero archivos .tmdl con UTF-8 BOM (0xEF 0xBB 0xBF).
  4. Higiene visual PBIR (detecta títulos por defecto tipo "Sum of" / "Suma de" y doble-caja opaca sobre chasis).
  5. Geometría PBIR: detecta colisiones/solapamientos entre visuales y desbordes fuera de 1920x1080.
  6. Radiografía visual PNG (--preview-out) para que la IA verifique con sus ojos el layout real.

Uso:
  python audit_data_app_pbir.py "<CARPETA_PBIP_O_THEMES>" [--chassis "<chassis.png>"] [--preview-out "<wireframe.png>"] [--expect-transparent]
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

FONT_KEYS = {
    "fontsize", "titlefontsize", "textsize", "calloutfontsize",
    "labelfontsize", "headerfontsize", "subtitlefontsize",
}
DEFAULT_TITLE_PATTERNS = [
    r"\bsum of\b", r"\bsuma de\b", r"\bcount of\b", r"\brecuento de\b",
    r"\baverage of\b", r"\bpromedio de\b",
]
CANVAS_W, CANVAS_H = 1920, 1080


def hex_to_rgb(hex_str: str) -> tuple[int, int, int] | None:
    if not isinstance(hex_str, str):
        return None
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", s):
        return None
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def ch(v: int) -> float:
        x = v / 255.0
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def wcag_contrast(fg_hex: str, bg_hex: str) -> float | None:
    fg = hex_to_rgb(fg_hex)
    bg = hex_to_rgb(bg_hex)
    if not fg or not bg:
        return None
    l1, l2 = relative_luminance(fg), relative_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def parse_pbir_number(val: Any) -> float | None:
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, dict):
        lit = val.get("expr", {}).get("Literal", {}).get("Value")
        if isinstance(lit, str):
            m = re.match(r"^(-?\d+(?:\.\d+)?)[DL]?$", lit.strip())
            if m:
                return float(m.group(1))
    return None


def parse_pbir_str(val: Any) -> str | None:
    if isinstance(val, str):
        return val
    if isinstance(val, dict):
        lit = val.get("expr", {}).get("Literal", {}).get("Value")
        if isinstance(lit, str):
            return lit.strip().strip("'\"")
    return None


def scan_fonts(obj: Any, path: str, findings: list[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            cur = f"{path}.{k}" if path else k
            if k.lower() in FONT_KEYS:
                num = parse_pbir_number(v)
                if num is not None and num < 11:
                    findings.append(f"FONT < 11pt: {cur} = {num}pt")
            scan_fonts(v, cur, findings)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            scan_fonts(item, f"{path}[{i}]", findings)


def audit_theme_wcag(data: dict, file_label: str, errors: list[str], notes: list[str]) -> None:
    card_bg = data.get("background")
    if not hex_to_rgb(card_bg or ""):
        return
    checks = []
    if data.get("foreground"):
        checks.append(("foreground", data["foreground"], 4.5))
    tc = data.get("textClasses", {})
    for cls, min_ratio in [("callout", 3.0), ("title", 3.0), ("header", 4.5), ("label", 4.5)]:
        col = tc.get(cls, {}).get("color")
        if col:
            checks.append((f"textClasses.{cls}", col, min_ratio))

    vs_star = data.get("visualStyles", {}).get("*", {}).get("*", {})
    for prop, key, min_ratio in [
        ("title", "fontColor", 3.0),
        ("subTitle", "fontColor", 4.5),
        ("legend", "labelColor", 4.5),
        ("categoryAxis", "labelColor", 4.5),
        ("valueAxis", "labelColor", 4.5),
        ("labels", "color", 4.5),
    ]:
        arr = vs_star.get(prop, [])
        if arr and isinstance(arr, list):
            col = arr[0].get(key, {}).get("solid", {}).get("color")
            if col:
                checks.append((f"visualStyles.*.{prop}", col, min_ratio))

    min_seen = 21.0
    for label, fg, req in checks:
        ratio = wcag_contrast(fg, card_bg)
        if ratio is None:
            continue
        min_seen = min(min_seen, ratio)
        if ratio < req:
            errors.append(f"[WCAG FAIL] {file_label} -> {label} ({fg} sobre {card_bg}) = {ratio}:1 (requerido >= {req}:1)")
    notes.append(f"[WCAG OK] {file_label} (fondo tarjeta {card_bg}, contraste mínimo verificado = {min_seen}:1)")


def rect_overlap_area(a: dict, b: dict) -> float:
    x_ov = max(0.0, min(a["x"] + a["width"], b["x"] + b["width"]) - max(a["x"], b["x"]))
    y_ov = max(0.0, min(a["y"] + a["height"], b["y"] + b["height"]) - max(a["y"], b["y"]))
    return x_ov * y_ov


def render_wireframe(visuals: list[dict], bad_names: set[str], out_png: Path, chassis_png: Path | None) -> None:
    from PIL import Image, ImageDraw
    if chassis_png and chassis_png.exists():
        img = Image.open(chassis_png).convert("RGBA").resize((CANVAS_W, CANVAS_H))
    else:
        img = Image.new("RGBA", (CANVAS_W, CANVAS_H), (15, 23, 42, 255))

    overlay = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for v in visuals:
        r = v["rect"]
        x0, y0 = int(r["x"]), int(r["y"])
        x1, y1 = int(r["x"] + r["width"]), int(r["y"] + r["height"])
        is_bad = v["name"] in bad_names
        fill = (239, 68, 68, 70) if is_bad else (34, 197, 94, 48)
        stroke = (239, 68, 68, 230) if is_bad else (34, 197, 94, 210)
        draw.rectangle([x0, y0, x1, y1], fill=fill, outline=stroke, width=3)
        tag = f"{v['name']} ({v['type']})"
        draw.rectangle([x0 + 4, y0 + 4, min(x1 - 4, x0 + 10 + len(tag) * 7), y0 + 24], fill=(15, 23, 42, 215))
        draw.text((x0 + 8, y0 + 8), tag, fill=(255, 255, 255, 255))

    combined = Image.alpha_composite(img, overlay).convert("RGB")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    combined.save(out_png)


def audit_directory(target: Path, expect_transparent: bool, chassis_png: Path | None, preview_out: Path | None) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []
    tmdl_checked = 0
    json_checked = 0
    page_visuals: dict[str, list[dict]] = {}
    bad_visual_names: set[str] = set()

    # 1. TMDL UTF-8 sin BOM
    for f in target.rglob("*.tmdl"):
        tmdl_checked += 1
        if f.read_bytes().startswith(b"\xef\xbb\xbf"):
            errors.append(f"[TMDL BOM] {f.relative_to(target)} contiene UTF-8 BOM (prohibido).")

    # 2. JSON files (Themes + PBIR visuals)
    for f in target.rglob("*.json"):
        rel = str(f.relative_to(target))
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            errors.append(f"[JSON INVALIDO] {rel}: {exc}")
            continue
        json_checked += 1

        # Typography >= 11pt
        font_issues: list[str] = []
        scan_fonts(data, "", font_issues)
        for fi in font_issues:
            errors.append(f"[TIPOGRAFIA] {rel}: {fi}")

        # Theme WCAG check
        if isinstance(data, dict) and "dataColors" in data and "background" in data:
            audit_theme_wcag(data, rel, errors, notes)

        # PBIR visual.json checks
        if isinstance(data, dict) and "visual" in data and "position" in data:
            pos = data["position"]
            vis = data["visual"]
            vtype = vis.get("visualType", "unknown")
            vname = data.get("name", f.stem)
            rect = {
                "x": float(pos.get("x", 0)),
                "y": float(pos.get("y", 0)),
                "width": float(pos.get("width", 0)),
                "height": float(pos.get("height", 0)),
            }
            if "visuals" in f.parts:
                v_idx = f.parts.index("visuals")
                page_key = f.parts[v_idx - 1] if v_idx > 0 else "page"
            else:
                page_key = f.parent.name
            page_visuals.setdefault(page_key, []).append({"name": vname, "type": vtype, "rect": rect, "rel": rel})

            # Out of bounds
            if rect["x"] < 0 or rect["y"] < 0 or (rect["x"] + rect["width"]) > CANVAS_W + 2 or (rect["y"] + rect["height"]) > CANVAS_H + 2:
                errors.append(f"[DESBORDE] {rel} ({vname}) sale del canvas 1920x1080: {rect}")
                bad_visual_names.add(vname)
            if rect["width"] < 32 or rect["height"] < 24:
                warnings.append(f"[MUY PEQUENO] {rel} ({vname}) mide {rect['width']}x{rect['height']}px")

            # Visual Hygiene: default title & opaque double-box
            vco = vis.get("visualContainerObjects", {})
            titles = vco.get("title", [])
            if titles and isinstance(titles, list):
                t_txt = parse_pbir_str(titles[0].get("properties", {}).get("text"))
                if t_txt:
                    for pat in DEFAULT_TITLE_PATTERNS:
                        if re.search(pat, t_txt, flags=re.IGNORECASE):
                            errors.append(f"[TITULO GENERICO] {rel} ({vname}): '{t_txt}' — reemplaza por Action Title o pregunta.")
                            bad_visual_names.add(vname)

            if expect_transparent:
                bgs = vco.get("background", [])
                if bgs and isinstance(bgs, list):
                    show_bg = parse_pbir_str(bgs[0].get("properties", {}).get("show"))
                    if show_bg == "true":
                        warnings.append(f"[DOBLE CAJA] {rel} ({vname}) tiene background.show=true sobre chasis transparente.")

    # 3. Pairwise collision check per page
    all_visuals_flat: list[dict] = []
    for pg, vlist in page_visuals.items():
        all_visuals_flat.extend(vlist)
        for i in range(len(vlist)):
            for j in range(i + 1, len(vlist)):
                a, b = vlist[i], vlist[j]
                if "shape" in a["type"].lower() or "shape" in b["type"].lower():
                    continue
                ov = rect_overlap_area(a["rect"], b["rect"])
                if ov > 120:  # > ~11x11 px real overlap
                    errors.append(
                        f"[COLISION] Página '{pg}': '{a['name']}' ({a['type']}) se solapa con '{b['name']}' ({b['type']}) en {int(ov)} px²"
                    )
                    bad_visual_names.add(a["name"])
                    bad_visual_names.add(b["name"])

    if preview_out and all_visuals_flat:
        render_wireframe(all_visuals_flat, bad_visual_names, preview_out, chassis_png)
        notes.append(f"[WIREFRAME] Radiografía visual generada en: {preview_out}")

    print("=== Auditor Data App Power BI (WCAG 2.1 + Geometría PBIR + Tipografía >=11pt + TMDL) ===")
    print(f"Ruta auditada: {target}")
    print(f"Archivos TMDL: {tmdl_checked} | Archivos JSON: {json_checked} | Visuales PBIR: {len(all_visuals_flat)}")
    for n in notes:
        print(f"  {n}")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERROR] {e}")

    if errors:
        print(f"\n[FALLO] Se detectaron {len(errors)} error(es) bloqueantes. Corrígelos antes de entregar.")
        return 1
    print("\n[EXITO] 0 errores WCAG | 0 colisiones PBIR | 0 fuentes < 11pt | 0 BOM en TMDL.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Auditor Data App Power BI (WCAG + Geometría + Tipografía + TMDL)")
    parser.add_argument("target", help="Carpeta raíz del proyecto PBIP o carpeta de themes/visuals")
    parser.add_argument("--chassis", help="PNG del chasis 1920x1080 para superponer en la radiografía", default=None)
    parser.add_argument("--preview-out", help="Ruta PNG de salida para radiografía visual de bounding boxes", default=None)
    parser.add_argument("--expect-transparent", action="store_true", help="Advierte si un visual tiene background.show=true")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.exists():
        print(f"[ERROR] Ruta no encontrada: {target}")
        sys.exit(2)

    chassis = Path(args.chassis).resolve() if args.chassis else None
    preview = Path(args.preview_out).resolve() if args.preview_out else None
    sys.exit(audit_directory(target, args.expect_transparent, chassis, preview))


if __name__ == "__main__":
    main()
