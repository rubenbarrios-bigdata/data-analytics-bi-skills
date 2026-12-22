# -*- coding: utf-8 -*-
"""
Power BI Data App Chassis Engine (1920x1080 SVG -> HD PNG + layout_grid.json)
Genera fondos arquitectónicos tipo Data App para los 6 Arquetipos Oficiales
y exporta las coordenadas exactas (x, y, width, height) para visuales PBIR sin colisiones.

Uso:
  python generate_data_app_chassis.py --archetype 01_atlas_dark --title "ATLAS Operaciones" --output-dir ".\assets"
  python generate_data_app_chassis.py --all --output-dir ".\previews"
"""

import argparse
import html
import json
import subprocess
from pathlib import Path

W, H = 1920, 1080

ARCHETYPES = {
    "01_atlas_dark": {
        "name": "ATLAS Dark SaaS",
        "theme_file": "01_Theme_ATLAS_Dark_SaaS.json",
        "canvas_bg": "#0B1120",
        "rail_bg": "#080D1A",
        "card_bg": "#131C31",
        "card_border": "#1F2E4D",
        "text_primary": "#F8FAFC",
        "text_muted": "#94A3B8",
        "accent": "#3B82F6",
        "kpi_accents": ["#3B82F6", "#22C55E", "#F59E0B", "#8B5CF6", "#06B6D4", "#EC4899"],
    },
    "02_tabsales_light": {
        "name": "TABSALES Clean Light SaaS",
        "theme_file": "02_Theme_TABSALES_Clean_Light.json",
        "canvas_bg": "#F3F4F6",
        "surface_bg": "#FFFFFF",
        "kpi_bg": "#F8FAF9",
        "card_border": "#E2E8F0",
        "text_primary": "#0F172A",
        "text_muted": "#475569",
        "accent": "#0D9488",
        "pill_active_bg": "#ECFDF5",
        "pill_active_border": "#0D9488",
    },
    "03_planning_ibcs_navy": {
        "name": "PLANNING IBCS Navy Enterprise",
        "theme_file": "03_Theme_PLANNING_IBCS_Navy.json",
        "canvas_bg": "#F1F5F9",
        "banner_top": "#0B1D46",
        "banner_bot": "#14326E",
        "banner_tile": "#1B3F85",
        "card_bg": "#FFFFFF",
        "card_border": "#CBD5E1",
        "text_primary": "#0F172A",
        "text_muted": "#475569",
        "accent": "#2563EB",
    },
    "04_teal_sidebar": {
        "name": "TEAL Executive Sidebar",
        "theme_file": "04_Theme_TEAL_Executive_Sidebar.json",
        "canvas_bg": "#F4F6F8",
        "sidebar_bg": "#0F172A",
        "sidebar_btn": "#1E293B",
        "card_bg": "#FFFFFF",
        "card_border": "#E2E8F0",
        "text_primary": "#0F172A",
        "text_muted": "#475569",
        "accent": "#0F766E",
    },
    "05_hero_split": {
        "name": "HERO Split Thematic",
        "theme_file": "05_Theme_HERO_Split_Thematic.json",
        "canvas_bg": "#EEF2F6",
        "rail_bg": "#0E5A7A",
        "hero_bg": "#0B1B34",
        "card_bg": "#FFFFFF",
        "card_border": "#CBD5E1",
        "text_primary": "#0F172A",
        "text_muted": "#475569",
        "accent": "#0284C7",
    },
    "06_obsidian_telemetry": {
        "name": "OBSIDIAN High-Contrast Telemetry",
        "theme_file": "06_Theme_OBSIDIAN_Telemetry.json",
        "canvas_bg": "#07090F",
        "card_bg": "#0E131F",
        "card_border": "#263043",
        "text_primary": "#F8FAFC",
        "text_muted": "#94A3B8",
        "accent": "#F43F5E",
    },
}


def slot(slot_id: str, role: str, ox: int, oy: int, ow: int, oh: int, pad: int, bg: str, fg: str, muted: str) -> dict:
    return {
        "slot_id": slot_id,
        "role": role,
        "outer_card": {"x": ox, "y": oy, "width": ow, "height": oh},
        "visual_rect": {"x": ox + pad, "y": oy + pad, "width": ow - 2 * pad, "height": oh - 2 * pad},
        "recommended_bg_transparent": True,
        "card_bg": bg,
        "text_primary": fg,
        "text_muted": muted,
    }


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def build_01_atlas_dark(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["01_atlas_dark"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Left App Rail
        f'<rect x="0" y="0" width="248" height="{H}" fill="{t["rail_bg"]}"/>',
        f'<line x1="248" y1="0" x2="248" y2="{H}" stroke="#1E293B" stroke-width="1"/>',
        # Brand badge
        '<rect x="24" y="28" width="42" height="42" rx="10" fill="url(#atlasGrad)"/>',
        '<path d="M36 58 L45 38 L54 58 M39 52 L51 52" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<text x="78" y="48" font-family="Segoe UI, sans-serif" font-size="20" font-weight="800" fill="#F8FAFC">{esc(brand)}</text>',
        '<text x="78" y="66" font-family="Segoe UI, sans-serif" font-size="11" fill="#94A3B8">Data App Suite</text>',
    ]
    # Nav buttons
    for idx, p_name in enumerate(pages[:6]):
        ny = 120 + idx * 58
        is_act = idx == active_idx
        fill = "#1D4ED8" if is_act else "transparent"
        txt_col = "#FFFFFF" if is_act else "#94A3B8"
        parts.append(f'<rect x="18" y="{ny}" width="212" height="44" rx="10" fill="{fill}"/>')
        parts.append(f'<circle cx="42" cy="{ny + 22}" r="5" fill="{ "#93C5FD" if is_act else "#475569" }"/>')
        parts.append(f'<text x="60" y="{ny + 27}" font-family="Segoe UI, sans-serif" font-size="14" font-weight="{"700" if is_act else "500"}" fill="{txt_col}">{esc(p_name)}</text>')
        slots.append(slot(f"nav_btn_{idx+1}", "navigation_button", 18, ny, 212, 44, 0, fill if is_act else t["rail_bg"], txt_col, "#94A3B8"))

    # Status footer in rail
    parts.append('<circle cx="34" cy="1032" r="5" fill="#22C55E"/>')
    parts.append('<text x="48" y="1036" font-family="Segoe UI, sans-serif" font-size="12" fill="#94A3B8">Conectado · Modelo Activo</text>')

    # Header
    parts.append(f'<text x="276" y="54" font-family="Segoe UI, sans-serif" font-size="28" font-weight="800" fill="{t["text_primary"]}">{esc(title)}</text>')
    parts.append(f'<text x="276" y="80" font-family="Segoe UI, sans-serif" font-size="14" fill="{t["text_muted"]}">{esc(subtitle)}</text>')
    # Top-right date slicer pill container
    parts.append(f'<rect x="1552" y="28" width="340" height="48" rx="10" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("header_slicer_date", "slicer_header", 1552, 28, 340, 48, 4, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Row 1: Dynamic KPI Bento cards (3..6) with bottom colored bar
    n_kpi = max(3, min(6, kpi_count or 4))
    kpi_x0 = 276
    kpi_gap = 18
    kpi_w = (1892 - kpi_x0 - (n_kpi - 1) * kpi_gap) // n_kpi
    kpi_y, kpi_h = 108, 134
    for i in range(n_kpi):
        kx = kpi_x0 + i * (kpi_w + kpi_gap)
        ac = t["kpi_accents"][i % len(t["kpi_accents"])]
        parts.append(f'<rect x="{kx}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
        parts.append(f'<rect x="{kx + 20}" y="{kpi_y + kpi_h - 16}" width="{kpi_w - 40}" height="5" rx="2.5" fill="#1E293B"/>')
        parts.append(f'<rect x="{kx + 20}" y="{kpi_y + kpi_h - 16}" width="{int((kpi_w - 40)*0.62)}" height="5" rx="2.5" fill="{ac}"/>')
        parts.append(f'<rect x="{kx + 20}" y="{kpi_y + 22}" width="44" height="44" rx="10" fill="{ac}" fill-opacity="0.16" stroke="{ac}" stroke-opacity="0.4" stroke-width="1"/>')
        slots.append(slot(f"kpi_0{i+1}", "kpi_card", kx, kpi_y, kpi_w, kpi_h, 12, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Row 2: Main Trend (62%) + Donut (38%)
    r2_y, r2_h = 262, 396
    c1_w = 990
    c2_x = kpi_x0 + c1_w + 20
    c2_w = 1892 - c2_x
    parts.append(f'<rect x="{kpi_x0}" y="{r2_y}" width="{c1_w}" height="{r2_h}" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="{c2_x}" y="{r2_y}" width="{c2_w}" height="{r2_h}" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("chart_main_trend", "area_chart", kpi_x0, r2_y, c1_w, r2_h, 14, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_distribution_donut", "donut_chart", c2_x, r2_y, c2_w, r2_h, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Row 3: Detail Table (66%) + Alerts Panel (34%)
    r3_y, r3_h = 678, 378
    t1_w = 1056
    t2_x = kpi_x0 + t1_w + 20
    t2_w = 1892 - t2_x
    parts.append(f'<rect x="{kpi_x0}" y="{r3_y}" width="{t1_w}" height="{r3_h}" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="{t2_x}" y="{r3_y}" width="{t2_w}" height="{r3_h}" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("table_recent_detail", "table_microsvg", kpi_x0, r3_y, t1_w, r3_h, 14, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("panel_alerts_notifications", "alerts_card", t2_x, r3_y, t2_w, r3_h, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    defs = '<defs><linearGradient id="atlasGrad" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#3B82F6"/><stop offset="100%" stop-color="#1D4ED8"/></linearGradient></defs>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(parts)}</svg>'
    return svg, slots


def build_02_tabsales_light(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["02_tabsales_light"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Outer white SaaS frame
        f'<rect x="18" y="16" width="{W-36}" height="{H-32}" rx="20" fill="{t["surface_bg"]}" stroke="#E2E8F0" stroke-width="1"/>',
        # Brand top-left
        '<circle cx="64" cy="56" r="14" fill="#0D9488" fill-opacity="0.14"/>',
        '<circle cx="64" cy="56" r="6" fill="#0D9488"/>',
        f'<text x="88" y="63" font-family="Segoe UI, sans-serif" font-size="18" font-weight="800" fill="{t["text_primary"]}">{esc(brand)}</text>',
    ]
    # Center pill navbar
    nav_n = min(len(pages), 5)
    pill_w = 148
    bar_w = nav_n * pill_w + 16
    bar_x = (W - bar_w) // 2
    parts.append(f'<rect x="{bar_x}" y="32" width="{bar_w}" height="48" rx="24" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
    for idx, p_name in enumerate(pages[:nav_n]):
        px = bar_x + 8 + idx * pill_w
        is_act = idx == active_idx
        if is_act:
            parts.append(f'<rect x="{px}" y="38" width="{pill_w}" height="36" rx="18" fill="{t["pill_active_bg"]}" stroke="{t["pill_active_border"]}" stroke-width="1.5"/>')
        parts.append(f'<text x="{px + pill_w//2}" y="61" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13.5" font-weight="{"700" if is_act else "500"}" fill="{ "#0F766E" if is_act else "#475569" }">{esc(p_name)}</text>')
        slots.append(slot(f"nav_pill_{idx+1}", "navigation_button", px, 38, pill_w, 36, 0, t["pill_active_bg"] if is_act else "#F8FAFC", "#0F766E" if is_act else "#475569", "#475569"))

    # Top-right Filter + Reset pills
    parts.append('<rect x="1604" y="38" width="128" height="36" rx="18" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>')
    parts.append('<text x="1668" y="61" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="600" fill="#0F172A">Filtros</text>')
    parts.append('<rect x="1744" y="38" width="128" height="36" rx="18" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>')
    parts.append('<text x="1808" y="61" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="600" fill="#0F172A">Limpiar</text>')
    slots.append(slot("btn_filter_drawer", "action_button", 1604, 38, 128, 36, 0, "#FFFFFF", "#0F172A", "#475569"))
    slots.append(slot("btn_reset_filters", "action_button", 1744, 38, 128, 36, 0, "#FFFFFF", "#0F172A", "#475569"))

    # Title & subtitle
    parts.append(f'<text x="48" y="122" font-family="Segoe UI, sans-serif" font-size="26" font-weight="800" fill="{t["text_primary"]}">{esc(title)}</text>')
    parts.append(f'<text x="48" y="146" font-family="Segoe UI, sans-serif" font-size="13.5" fill="{t["text_muted"]}">{esc(subtitle)}</text>')

    # Row 1: Dynamic Soft-gray KPI cards (3..6) with sparkline room
    n_kpi = max(3, min(6, kpi_count or 4))
    x0, x1, gap = 48, 1872, 18
    kw = (x1 - x0 - (n_kpi - 1) * gap) // n_kpi
    ky, kh = 166, 146
    for i in range(n_kpi):
        kx = x0 + i * (kw + gap)
        parts.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="16" fill="{t["kpi_bg"]}" stroke="{t["card_border"]}" stroke-width="1.2"/>')
        slots.append(slot(f"kpi_0{i+1}", "kpi_card_sparkline", kx, ky, kw, kh, 12, t["kpi_bg"], t["text_primary"], t["text_muted"]))

    # Row 2: Area Trend (56%) + Category Breakdown (44%)
    r2y, r2h = 332, 344
    w_left = 1016
    x_right = x0 + w_left + gap
    w_right = x1 - x_right
    parts.append(f'<rect x="{x0}" y="{r2y}" width="{w_left}" height="{r2h}" rx="16" fill="#FFFFFF" stroke="{t["card_border"]}" stroke-width="1.2"/>')
    parts.append(f'<rect x="{x_right}" y="{r2y}" width="{w_right}" height="{r2h}" rx="16" fill="#FFFFFF" stroke="{t["card_border"]}" stroke-width="1.2"/>')
    slots.append(slot("chart_trend_area", "area_chart", x0, r2y, w_left, r2h, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_category_donut", "donut_chart", x_right, r2y, w_right, r2h, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))

    # Row 3: Top 5 Table with Inline Bars (56%) + Region/Status Breakdown (44%)
    r3y, r3h = 696, 340
    parts.append(f'<rect x="{x0}" y="{r3y}" width="{w_left}" height="{r3h}" rx="16" fill="#FFFFFF" stroke="{t["card_border"]}" stroke-width="1.2"/>')
    parts.append(f'<rect x="{x_right}" y="{r3y}" width="{w_right}" height="{r3h}" rx="16" fill="#FFFFFF" stroke="{t["card_border"]}" stroke-width="1.2"/>')
    slots.append(slot("table_top_customers_svg", "table_microsvg", x0, r3y, w_left, r3h, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_region_bars", "bar_chart", x_right, r3y, w_right, r3h, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))

    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(parts)}</svg>'
    return svg, slots


def build_03_planning_ibcs_navy(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["03_planning_ibcs_navy"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Top Enterprise Navy Header (2 rows)
        f'<rect x="0" y="0" width="{W}" height="148" fill="url(#navyGrad)"/>',
        f'<line x1="0" y1="48" x2="{W}" y2="48" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="1"/>',
        f'<text x="24" y="31" font-family="Segoe UI, sans-serif" font-size="16" font-weight="800" fill="#FFFFFF">{esc(brand)} · PLANNING SUITE</text>',
    ]
    # Top tabs
    for idx, p_name in enumerate(pages[:6]):
        tx = 320 + idx * 164
        is_act = idx == active_idx
        if is_act:
            parts.append(f'<rect x="{tx}" y="8" width="152" height="32" rx="6" fill="#2563EB"/>')
        parts.append(f'<text x="{tx + 76}" y="29" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="{"700" if is_act else "500"}" fill="{ "#FFFFFF" if is_act else "#CBD5E1" }">{esc(p_name)}</text>')
        slots.append(slot(f"nav_tab_{idx+1}", "navigation_button", tx, 8, 152, 32, 0, "#2563EB" if is_act else t["banner_top"], "#FFFFFF", "#CBD5E1"))

    # Page Title on Navy Banner
    parts.append(f'<text x="24" y="96" font-family="Segoe UI, sans-serif" font-size="26" font-weight="800" fill="#FFFFFF">{esc(title)}</text>')
    parts.append(f'<text x="24" y="122" font-family="Segoe UI, sans-serif" font-size="13" fill="#BAE6FD">{esc(subtitle)}</text>')

    # Embedded KPI tiles inside top-right Navy Banner (3..5)
    n_kpi = max(3, min(5, kpi_count or 4))
    bx0, bx1, bgap = 1044, 1898, 12
    bkw = (bx1 - bx0 - (n_kpi - 1) * bgap) // n_kpi
    for i in range(n_kpi):
        kx = bx0 + i * (bkw + bgap)
        parts.append(f'<rect x="{kx}" y="60" width="{bkw}" height="76" rx="8" fill="{t["banner_tile"]}" stroke="#60A5FA" stroke-opacity="0.35" stroke-width="1"/>')
        slots.append(slot(f"kpi_banner_0{i+1}", "kpi_card_dark", kx, 60, bkw, 76, 6, t["banner_tile"], "#FFFFFF", "#BAE6FD"))

    # Left Filter Sidebar
    parts.append(f'<rect x="18" y="164" width="256" height="898" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append('<text x="34" y="194" font-family="Segoe UI, sans-serif" font-size="13" font-weight="700" fill="#0F2557">PARÁMETROS &amp; FILTROS</text>')
    slots.append(slot("sidebar_filters_panel", "slicer_panel", 18, 204, 256, 858, 12, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Center Column: Heatmap Top + IBCS Variance Columns Bottom
    cx, cw = 290, 960
    parts.append(f'<rect x="{cx}" y="164" width="{cw}" height="430" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="{cx}" y="610" width="{cw}" height="452" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("matrix_heatmap_12m", "matrix_heatmap", cx, 164, cw, 430, 14, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_ibcs_variance", "column_ibcs", cx, 610, cw, 452, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Right Column: Small Multiples
    rx, rw = 1266, 636
    parts.append(f'<rect x="{rx}" y="164" width="{rw}" height="898" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("chart_small_multiples", "small_multiples", rx, 164, rw, 898, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    defs = f'<defs><linearGradient id="navyGrad" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{t["banner_top"]}"/><stop offset="100%" stop-color="{t["banner_bot"]}"/></linearGradient></defs>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(parts)}</svg>'
    return svg, slots


def build_04_teal_sidebar(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["04_teal_sidebar"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Left Dark Sidebar
        f'<rect x="0" y="0" width="276" height="{H}" fill="{t["sidebar_bg"]}"/>',
        '<circle cx="44" cy="48" r="18" fill="#0D9488"/>',
        f'<text x="74" y="46" font-family="Segoe UI, sans-serif" font-size="18" font-weight="800" fill="#FFFFFF">{esc(brand)}</text>',
        f'<text x="74" y="66" font-family="Segoe UI, sans-serif" font-size="12" fill="#94A3B8">{esc(title[:24])}</text>',
        '<text x="24" y="114" font-family="Segoe UI, sans-serif" font-size="11" font-weight="700" letter-spacing="1" fill="#94A3B8">NAVEGACIÓN</text>',
    ]
    for idx, p_name in enumerate(pages[:4]):
        ny = 128 + idx * 50
        is_act = idx == active_idx
        fill = "#FFFFFF" if is_act else t["sidebar_btn"]
        fg = "#0F172A" if is_act else "#CBD5E1"
        parts.append(f'<rect x="20" y="{ny}" width="236" height="40" rx="8" fill="{fill}"/>')
        parts.append(f'<text x="42" y="{ny + 25}" font-family="Segoe UI, sans-serif" font-size="13.5" font-weight="{"700" if is_act else "500"}" fill="{fg}">{esc(p_name)}</text>')
        slots.append(slot(f"nav_btn_{idx+1}", "navigation_button", 20, ny, 236, 40, 0, fill, fg, "#94A3B8"))

    # Sidebar Filters Zone
    parts.append('<text x="24" y="366" font-family="Segoe UI, sans-serif" font-size="11" font-weight="700" letter-spacing="1" fill="#94A3B8">FILTROS INTERACTIVOS</text>')
    slots.append(slot("sidebar_slicers", "slicer_dark_sidebar", 20, 380, 236, 460, 4, t["sidebar_bg"], "#F8FAFC", "#94A3B8"))

    # Color Legend at bottom of sidebar
    parts.append('<text x="24" y="882" font-family="Segoe UI, sans-serif" font-size="11" font-weight="700" letter-spacing="1" fill="#94A3B8">ESCALA DE INTENSIDAD</text>')
    parts.append('<rect x="24" y="896" width="228" height="18" rx="4" fill="url(#tealScale)"/>')
    parts.append('<text x="24" y="932" font-family="Segoe UI, sans-serif" font-size="11" fill="#CBD5E1">Bajo</text>')
    parts.append('<text x="252" y="932" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="11" fill="#CBD5E1">Alto</text>')

    # Row 1: Dynamic KPI Cards (3..6) with Sparkline
    n_kpi = max(3, min(6, kpi_count or 6))
    x0, x1, gap = 296, 1898, 16
    kw = (x1 - x0 - (n_kpi - 1) * gap) // n_kpi
    ky, kh = 20, 158
    for i in range(n_kpi):
        kx = x0 + i * (kw + gap)
        parts.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
        slots.append(slot(f"kpi_0{i+1}", "kpi_card_sparkline", kx, ky, kw, kh, 10, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Row 2: 3 Analytical Cards (Bars 36% | Donut 28% | Stacked 36%)
    r2y, r2h = 196, 412
    w1, w2 = 564, 444
    w3 = x1 - (x0 + w1 + w2 + 2 * gap)
    xs = [x0, x0 + w1 + gap, x0 + w1 + w2 + 2 * gap]
    ws = [w1, w2, w3]
    roles = ["bar_chart", "donut_chart", "stacked_bar_100"]
    names = ["chart_ranking_teal", "chart_split_donut", "chart_distribution_100"]
    for cx, cw, role, name in zip(xs, ws, roles, names):
        parts.append(f'<rect x="{cx}" y="{r2y}" width="{cw}" height="{r2h}" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
        slots.append(slot(name, role, cx, r2y, cw, r2h, 12, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Row 3: Heatmap Matrix (62%) + Column Histogram (38%)
    r3y, r3h = 626, 434
    hm_w = 980
    hist_x = x0 + hm_w + gap
    hist_w = x1 - hist_x
    parts.append(f'<rect x="{x0}" y="{r3y}" width="{hm_w}" height="{r3h}" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="{hist_x}" y="{r3y}" width="{hist_w}" height="{r3h}" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("matrix_heatmap_teal", "matrix_heatmap", x0, r3y, hm_w, r3h, 12, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_histogram_teal", "column_chart", hist_x, r3y, hist_w, r3h, 12, t["card_bg"], t["text_primary"], t["text_muted"]))

    defs = '<defs><linearGradient id="tealScale" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#CCFBF1"/><stop offset="50%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0F766E"/></linearGradient></defs>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(parts)}</svg>'
    return svg, slots


def build_05_hero_split(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["05_hero_split"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Left Teal Filter Rail
        f'<rect x="0" y="0" width="248" height="{H}" fill="{t["rail_bg"]}"/>',
        f'<text x="24" y="48" font-family="Segoe UI, sans-serif" font-size="18" font-weight="800" fill="#FFFFFF">{esc(brand)}</text>',
    ]
    for idx, p_name in enumerate(pages[:3]):
        ny = 76 + idx * 46
        is_act = idx == active_idx
        fill = "#0284C7" if is_act else "#0A4660"
        parts.append(f'<rect x="20" y="{ny}" width="208" height="38" rx="8" fill="{fill}" stroke="#38BDF8" stroke-opacity="{ "0.7" if is_act else "0.2" }" stroke-width="1"/>')
        parts.append(f'<text x="124" y="{ny + 24}" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13.5" font-weight="700" fill="#FFFFFF">{esc(p_name)}</text>')
        slots.append(slot(f"nav_btn_{idx+1}", "navigation_button", 20, ny, 208, 38, 0, fill, "#FFFFFF", "#BAE6FD"))

    slots.append(slot("rail_filter_pills", "slicer_pills", 20, 234, 208, 820, 4, t["rail_bg"], "#FFFFFF", "#BAE6FD"))

    # Top Dark Hero Banner (Center area)
    parts.append(f'<rect x="248" y="0" width="1264" height="236" fill="{t["hero_bg"]}"/>')
    # Subtle vector geometric route decoration inside Hero Banner
    parts.append('<path d="M900 180 Q 1040 40, 1200 110 T 1460 55" stroke="#38BDF8" stroke-opacity="0.28" stroke-width="2.5" stroke-dasharray="6 6" fill="none"/>')
    parts.append('<circle cx="900" cy="180" r="6" fill="#38BDF8" fill-opacity="0.5"/><circle cx="1200" cy="110" r="6" fill="#38BDF8" fill-opacity="0.6"/><circle cx="1460" cy="55" r="7" fill="#38BDF8" fill-opacity="0.8"/>')
    parts.append(f'<text x="276" y="64" font-family="Segoe UI, sans-serif" font-size="28" font-weight="800" fill="#FFFFFF">{esc(title)}</text>')
    parts.append(f'<text x="276" y="94" font-family="Segoe UI, sans-serif" font-size="14" fill="#BAE6FD">{esc(subtitle)}</text>')

    # Floating White KPI Cards (3..4) overlapping Hero/Canvas boundary
    n_kpi = max(3, min(4, kpi_count or 3))
    kx0, kgap = 276, 20
    kw = (1488 - kx0 - (n_kpi - 1) * kgap) // n_kpi
    ky, kh = 158, 148
    for i in range(n_kpi):
        kx = kx0 + i * (kw + kgap)
        parts.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1" filter="url(#softShadow)"/>')
        slots.append(slot(f"kpi_float_0{i+1}", "kpi_card", kx, ky, kw, kh, 12, "#FFFFFF", t["text_primary"], t["text_muted"]))

    # Main Center Charts (2x2 grid)
    m_w = (1488 - kx0 - kgap) // 2
    parts.append(f'<rect x="{kx0}" y="328" width="{m_w}" height="346" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<rect x="{kx0 + m_w + kgap}" y="328" width="{m_w}" height="346" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<rect x="{kx0}" y="694" width="{m_w}" height="360" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<rect x="{kx0 + m_w + kgap}" y="694" width="{m_w}" height="360" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    slots.append(slot("chart_monthly_col", "column_chart", kx0, 328, m_w, 346, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("table_costs_split", "table_microsvg", kx0 + m_w + kgap, 328, m_w, 346, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("kpi_secondary_strip", "kpi_strip", kx0, 694, m_w, 360, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_trend_line", "line_chart", kx0 + m_w + kgap, 694, m_w, 360, 14, "#FFFFFF", t["text_primary"], t["text_muted"]))

    # Right Detail Profile Column
    parts.append(f'<rect x="1512" y="0" width="408" height="{H}" fill="#FFFFFF"/>')
    parts.append(f'<line x1="1512" y1="0" x2="1512" y2="{H}" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append('<rect x="1536" y="24" width="360" height="196" rx="14" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append('<text x="1716" y="128" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="600" fill="#475569">Ficha / Imagen Temática de Entidad</text>')
    slots.append(slot("right_entity_header", "entity_card", 1536, 24, 360, 196, 10, "#F1F5F9", t["text_primary"], t["text_muted"]))
    slots.append(slot("right_donut_mix", "donut_chart", 1536, 240, 360, 270, 10, "#FFFFFF", t["text_primary"], t["text_muted"]))
    slots.append(slot("right_bars_detail", "bar_chart", 1536, 526, 360, 528, 10, "#FFFFFF", t["text_primary"], t["text_muted"]))

    defs = '<defs><filter id="softShadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#0F172A" flood-opacity="0.14"/></filter></defs>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(parts)}</svg>'
    return svg, slots


def build_06_obsidian_telemetry(title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, kpi_count: int | None = None) -> tuple[str, list[dict]]:
    t = ARCHETYPES["06_obsidian_telemetry"]
    slots = []
    parts = [
        f'<rect width="{W}" height="{H}" fill="{t["canvas_bg"]}"/>',
        # Header
        f'<text x="24" y="56" font-family="Segoe UI, sans-serif" font-size="28" font-weight="900" letter-spacing="1.5" fill="{t["text_primary"]}">{esc(title.upper())}</text>',
        f'<text x="24" y="80" font-family="Segoe UI, sans-serif" font-size="13" fill="{t["text_muted"]}">{esc(subtitle)}</text>',
        # Top center KPI ticker & top right nav icons
        f'<rect x="444" y="20" width="916" height="62" rx="10" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
    ]
    slots.append(slot("header_kpi_ticker", "kpi_ticker", 444, 20, 916, 62, 6, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Top-right nav icon buttons
    for idx, p_name in enumerate(pages[:4]):
        bx = 1400 + idx * 126
        is_act = idx == active_idx
        fill = t["accent"] if is_act else t["card_bg"]
        parts.append(f'<rect x="{bx}" y="24" width="114" height="52" rx="10" fill="{fill}" stroke="{ t["accent"] if is_act else t["card_border"] }" stroke-width="1"/>')
        parts.append(f'<text x="{bx + 57}" y="55" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">{esc(p_name)}</text>')
        slots.append(slot(f"nav_btn_{idx+1}", "navigation_button", bx, 24, 114, 52, 0, fill, "#FFFFFF", "#94A3B8"))

    # Left column: Year pills + Filter list + Donut
    parts.append(f'<rect x="24" y="102" width="400" height="58" rx="10" fill="{t["card_bg"]}" stroke="{t["accent"]}" stroke-width="1.2"/>')
    parts.append(f'<rect x="24" y="176" width="400" height="224" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="24" y="416" width="400" height="248" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("slicer_years_pills", "button_slicer", 24, 102, 400, 58, 4, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("slicer_region_list", "slicer_list", 24, 176, 400, 224, 10, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_segment_donut", "donut_chart", 24, 416, 400, 248, 12, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Center Hero Map / Focal Telemetry Canvas
    parts.append(f'<rect x="444" y="102" width="916" height="562" rx="14" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("chart_hero_map_center", "map_or_focal", 444, 102, 916, 562, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Bottom row (Left Trend + Right Top 5)
    parts.append(f'<rect x="24" y="684" width="760" height="374" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    parts.append(f'<rect x="804" y="684" width="556" height="374" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("chart_multiline_trend", "line_chart", 24, 684, 760, 374, 14, t["card_bg"], t["text_primary"], t["text_muted"]))
    slots.append(slot("chart_top5_columns", "column_chart", 804, 684, 556, 374, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    # Right Full-Height Leaderboard with Inline Bars
    parts.append(f'<rect x="1380" y="102" width="516" height="956" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>')
    slots.append(slot("table_leaderboard_svg", "table_microsvg", 1380, 102, 516, 956, 14, t["card_bg"], t["text_primary"], t["text_muted"]))

    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(parts)}</svg>'
    return svg, slots


BUILDERS = {
    "01_atlas_dark": build_01_atlas_dark,
    "02_tabsales_light": build_02_tabsales_light,
    "03_planning_ibcs_navy": build_03_planning_ibcs_navy,
    "04_teal_sidebar": build_04_teal_sidebar,
    "05_hero_split": build_05_hero_split,
    "06_obsidian_telemetry": build_06_obsidian_telemetry,
}


def render_svg_to_png(svg_path: Path, png_path: Path) -> str:
    """Renderiza SVG 1920x1080 a PNG HD vía Chrome/Edge headless o PyMuPDF fallback."""
    chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    browser = chrome if chrome.exists() else (edge if edge.exists() else None)

    if browser is not None:
        html_wrapper = svg_path.with_suffix(".tmp.html")
        html_wrapper.write_text(
            f'<!DOCTYPE html><html><body style="margin:0;padding:0;overflow:hidden;width:{W}px;height:{H}px;">'
            f'{svg_path.read_text(encoding="utf-8")}</body></html>',
            encoding="utf-8",
        )
        try:
            cmd = [
                str(browser),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size={W},{H}",
                f"--screenshot={png_path}",
                html_wrapper.as_uri(),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            if res.returncode == 0 and png_path.exists():
                return f"browser:{browser.name}"
        finally:
            if html_wrapper.exists():
                html_wrapper.unlink()

    # Fallback: PyMuPDF native SVG rasterizer
    import pymupdf
    doc = pymupdf.open(svg_path)
    page = doc[0]
    pix = page.get_pixmap(dpi=96, alpha=False)
    pix.save(png_path)
    doc.close()
    return "pymupdf"


def generate_one(archetype: str, title: str, subtitle: str, brand: str, pages: list[str], active_idx: int, out_dir: Path, kpi_count: int | None = None) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    svg_text, slots = BUILDERS[archetype](title, subtitle, brand, pages, active_idx, kpi_count)
    svg_path = out_dir / f"chassis_{archetype}.svg"
    png_path = out_dir / f"chassis_{archetype}.png"
    grid_path = out_dir / f"layout_grid_{archetype}.json"

    svg_path.write_text(svg_text, encoding="utf-8")
    engine = render_svg_to_png(svg_path, png_path)

    grid_payload = {
        "archetype": archetype,
        "archetype_name": ARCHETYPES[archetype]["name"],
        "theme_file": ARCHETYPES[archetype]["theme_file"],
        "canvas": {"width": W, "height": H},
        "chassis_png": png_path.name,
        "chassis_svg": svg_path.name,
        "slots": slots,
    }
    grid_path.write_text(json.dumps(grid_payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] {archetype} -> {png_path.name} ({engine}) | {len(slots)} slots -> {grid_path.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generador de Chasis Data App 1920x1080 + layout_grid.json")
    parser.add_argument("--archetype", choices=list(BUILDERS.keys()), default="01_atlas_dark")
    parser.add_argument("--all", action="store_true", help="Genera los 6 arquetipos de ejemplo")
    parser.add_argument("--title", default="Dashboard Ejecutivo Data App")
    parser.add_argument("--subtitle", default="Resumen de rendimiento operativo y estratégico en tiempo real")
    parser.add_argument("--brand", default="DATA APP")
    parser.add_argument("--pages", default="Inicio,Detalle,Insights,Reportes")
    parser.add_argument("--active-page", type=int, default=0)
    parser.add_argument("--kpi-count", type=int, default=None, help="Número dinámico de tarjetas KPI (3 a 6)")
    parser.add_argument("--output-dir", default="./chassis_out")
    args = parser.parse_args()

    out_dir = Path(args.output_dir).resolve()
    pages = [p.strip() for p in args.pages.split(",") if p.strip()]

    if args.all:
        defaults = {
            "01_atlas_dark": ("ATLAS Operaciones", "Resumen general de inventario y movimientos", "ATLAS", ["Inicio", "Productos", "Movimientos", "Alertas"]),
            "02_tabsales_light": ("Dashboard Overview", "Análisis comercial, rentabilidad y desempeño por cliente", "TABSALES", ["Home", "Customer", "Insights"]),
            "03_planning_ibcs_navy": ("Revenue & Rhythm Map", "Comparativa mensual AC vs PY con estándares IBCS", "IBCS", ["Plan Studio", "Revenue", "Rhythm Map", "Forecast"]),
            "04_teal_sidebar": ("Executive Summary", "Indicadores clave de talento, retención y satisfacción", "PEOPLE BI", ["Resumen", "Detalle", "Cohortes"]),
            "05_hero_split": ("Transportation Management", "Control de flota, rutas, costos operativos y entregas", "LOGISTICS", ["Dashboard", "Rutas", "Flota"]),
            "06_obsidian_telemetry": ("Global Sales Telemetry", "Rendimiento geográfico de alto contraste por mercado", "GLOBAL BI", ["Overview", "Países", "Top SKU", "Tendencia"]),
        }
        for arch, (ti, su, br, pg) in defaults.items():
            generate_one(arch, ti, su, br, pg, 0, out_dir, args.kpi_count)
    else:
        generate_one(args.archetype, args.title, args.subtitle, args.brand, pages, args.active_page, out_dir, args.kpi_count)


if __name__ == "__main__":
    main()
