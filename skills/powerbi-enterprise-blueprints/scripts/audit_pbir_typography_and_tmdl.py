#!/usr/bin/env python3
"""
Auditor Automático de PBIP: Tipografía PBIR (>= 11 pt) y TMDL UTF-8 sin BOM
---------------------------------------------------------------------------
Autor: Rubén David Barrios Bello - Data Analyst & BI Developer
Propósito: Ejecutar el Pre-Check de Etapa 7 verificando:
  1. Que ningún archivo .tmdl contenga encabezado UTF-8 BOM (0xEF 0xBB 0xBF).
  2. Que ningún archivo JSON de Theme o PBIR (.Report/definition/) contenga
     fontSize menor al piso mandatorio (11 pt) para canvas 1920x1080.
"""

import json
import sys
from pathlib import Path
from typing import List, Tuple, Any

MIN_FONT_SIZE = 11


def check_tmdl_bom(root: Path) -> List[str]:
    errors = []
    for tmdl_file in root.rglob("*.tmdl"):
        raw = tmdl_file.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"[BOM ERROR] {tmdl_file} contiene UTF-8 BOM (fatal en Analysis Services).")
    return errors


def _walk_json_fonts(obj: Any, path_str: str, file_path: Path, findings: List[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("fontSize", "titleFontSize", "calloutFontSize") and isinstance(v, (int, float)):
                if v < MIN_FONT_SIZE:
                    findings.append(
                        f"[FONT < {MIN_FONT_SIZE}pt] {file_path.name} -> {path_str}.{k} = {v} pt"
                    )
            else:
                _walk_json_fonts(v, f"{path_str}.{k}" if path_str else k, file_path, findings)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _walk_json_fonts(item, f"{path_str}[{idx}]", file_path, findings)


def check_pbir_and_themes(root: Path) -> Tuple[int, List[str]]:
    findings: List[str] = []
    checked = 0
    for json_file in root.rglob("*.json"):
        try:
            data = json.loads(json_file.read_text(encoding="utf-8"))
            checked += 1
            _walk_json_fonts(data, "", json_file, findings)
        except Exception as exc:
            findings.append(f"[JSON INVALIDO] {json_file}: {exc}")
    return checked, findings


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "examples"
    print(f"=== Auditor PBIP (TMDL UTF-8 sin BOM + Tipografía >= {MIN_FONT_SIZE}pt) ===")
    print(f"Directorio auditado: {target}")

    bom_errors = check_tmdl_bom(target)
    checked_json, font_errors = check_pbir_and_themes(target)

    print(f"Archivos JSON analizados: {checked_json}")
    all_errors = bom_errors + font_errors
    if not all_errors:
        print(f"[EXITO] 0 archivos TMDL con BOM | 0 fuentes menores a {MIN_FONT_SIZE} pt.")
        return 0

    for err in all_errors:
        print(err)
    print(f"[FALLA] Se detectaron {len(all_errors)} incumplimientos.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
