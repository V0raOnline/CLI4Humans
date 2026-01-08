#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de vista inversa (REVERSE_VAULT) a partir de un MERGED_VAULT canónico.

Responsabilidad única:
- NO toca RAW
- NO modifica MERGED
- Solo genera una vista derivada invertida

Configuración:
- Por defecto lee rutas desde memoria_config.yaml
- Permite override explícito por CLI

Uso:
    python vault_reverse_view.py [--config memoria_config.yaml]
                                 [--by-year] [--by-month] [--verbose]

    python vault_reverse_view.py MERGED_VAULT REVERSE_VAULT [--by-year] [--by-month]
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")
import argparse
from pathlib import Path
import subprocess
import yaml


def load_config(path: Path) -> dict:
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception as e:
        print(f"❌ Error leyendo config {path}: {e}")
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description="Genera REVERSE_VAULT desde MERGED_VAULT limpio")

    # Modo config-first
    ap.add_argument("--config", default="memoria_config.yaml", help="Ruta a memoria_config.yaml")

    # Overrides manuales (opcionales)
    ap.add_argument("merged", nargs="?", help="Ruta a MERGED_VAULT (override)")
    ap.add_argument("reverse", nargs="?", help="Ruta destino REVERSE_VAULT (override)")

    ap.add_argument("--by-year", action="store_true", help="Organizar por año")
    ap.add_argument("--by-month", action="store_true", help="Organizar por mes")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    # Cargar config
    config_path = Path(args.config).expanduser().resolve()
    if not config_path.exists():
        print(f"❌ No se encuentra memoria_config.yaml: {config_path}")
        sys.exit(2)

    cfg = load_config(config_path)

    try:
        base_vault = Path(cfg["paths"]["base_vault"]).expanduser().resolve()
    except KeyError:
        print("❌ memoria_config.yaml debe definir paths.base_vault")
        sys.exit(2)

    merged = Path(args.merged).resolve() if args.merged else base_vault / "MERGED_VAULT"
    reverse = Path(args.reverse).resolve() if args.reverse else base_vault / "REVERSE_VAULT"

    if not merged.exists() or not merged.is_dir():
        print(f"❌ MERGED_VAULT no válido: {merged}")
        sys.exit(2)

    here = Path(__file__).resolve().parent
    cleaner = here / "vault_cleaner.py"

    if not cleaner.exists():
        print(f"❌ No se encuentra vault_cleaner.py en {here}")
        sys.exit(2)

    reverse.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable, str(cleaner),
        str(merged), str(reverse),
        "--merge", "--reverse-blocks"
    ]

    if args.by_year:
        cmd.append("--by-year")
    if args.by_month:
        cmd.append("--by-month")
    if args.verbose:
        cmd.append("--verbose")

    print("▶ Generando REVERSE_VAULT desde MERGED_VAULT canónico…")
    subprocess.check_call(cmd)

    print("✅ REVERSE_VAULT generado correctamente")
    print(f"MERGED  → {merged}")
    print(f"REVERSE → {reverse}")


if __name__ == "__main__":
    main()
