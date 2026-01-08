#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
human_cli_phases.py — Orquestador por fases del ecosistema MemorIA.
Añade submenú para Extras con logging detallado.
"""

import subprocess, sys, time, datetime
from pathlib import Path
from config_loader import load_config, get_path
from rich.console import Console
from rich.table import Table

console = Console()

# -----------------------------------------------------------
# 🔧 Definición de fases principales y extras
# -----------------------------------------------------------

PHASES = {
    "1": {
        "name": "🪄 Comando de Extracción",
        "scripts": [
            ("Importar exports", "batch_sequencer.py"),
            ("Limpiar y fusionar", "vault_cleaner.py"),
            ("Extracción de imágenes", "extract_images_from_zips_dedup.py"),
            ("Inyección de imágenes", "ImageLinkInjector.py"),
        ],
    },
    "2": {
        "name": "🧽 Escuadrón de Limpieza",
        "scripts": [
            ("Humanización de bloques", "RoleBlockExtractor.py"),
            ("Renderización de archivos cargados", "RenderTetherQuotes.py"),
            ("Limpieza cosmética", "CleanImageToolBlocks.py"),
            ("Limpieza final", "TidyBlankLines.py"),
        ],
    },
    "3": {
        "name": "🗺️ Cartógrafos de Élite",
        "scripts": [
            ("Índice de andamiaje", "scaffolding_index.py"),
            ("Índice por proyecto", "tree_index.py"),
        ],
    },
    "4": {
        "name": "🔁 Generar vista inversa (REVERSE)",
        "scripts": [
            ("Vista inversa desde MERGED canónico", "vault_reverse_view.py"),
        ],
    },
}

# EXTRAS (WiP) — reservadas para versiones futuras
# EXTRAS = {
#     "1": ("Vault navegable por proyecto", "project_organizer.py"),
#     "2": ("Definición de rutas", "config_writer.py"),
#     "3": ("Etiquetado inteligente", "retag_launcher.py"),
#     "4": ("Sincronía de tags", "sync_tag_index.py"),
#     "5": ("Generar vista inversa (REVERSE)", "vault_reverse_view.py"),
# }


# -----------------------------------------------------------
# 🧾 Logging
# -----------------------------------------------------------

def init_logger():
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    log_path = logs_dir / f"memoria_{ts}.log"
    log_path.touch(exist_ok=True)
    return log_path

def log(log_path: Path, msg: str):
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {msg}\n")

# -----------------------------------------------------------
# 🧠 Ejecución de scripts
# -----------------------------------------------------------

def run_script(script_path: Path, log_path: Path, args: list[str] = None):
    args = args or []
    if not script_path.exists():
        msg = f"❌ Script   no encontrado: {script_path.name}"
        console.print(f"[red]{msg}[/red]")
        log(log_path, msg)
        return False

    cmd = [sys.executable, str(script_path)] + args
    msg = f"▶ Ejecutando: {' '.join(cmd)}"
    console.print(f"[cyan]{msg}[/cyan]")
    log(log_path, msg)

    start = time.time()

    # 🔥 Scripts interactivos (ceden stdin/stdout)
    if script_path.name in INTERACTIVE_SCRIPTS:
        console.print("[yellow]↪ Modo interactivo (control cedido al script)[/yellow]")
        log(log_path, f"{script_path.name}: ejecución interactiva")

        result = subprocess.run(
            cmd,
            stdin=sys.stdin,
            stdout=sys.stdout,
            stderr=sys.stderr,
        )

        elapsed = round(time.time() - start, 2)
        msg = f"✓ {script_path.name} finalizado (interactivo) en {elapsed}s"
        console.print(f"[green]{msg}[/green]")
        log(log_path, msg)
        return result.returncode == 0

    # 🔧 Scripts no interactivos
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    elapsed = round(time.time() - start, 2)

    if result.returncode == 0:
        msg = f"✓ {script_path.name} completado en {elapsed}s"
        console.print(f"[green]{msg}[/green]")
        log(log_path, msg)
    else:
        msg = (
        f"✗ Error en {script_path.name} (Código {result.returncode}) — {elapsed}s\n"
        f"STDERR:\n{result.stderr.strip()}\n"
        f"STDOUT:\n{result.stdout.strip()}"
    )
    console.print(f"[red]{msg}[/red]")
    log(log_path, msg)

    return result.returncode == 0

# -----------------------------------------------------------
# 🧩 Ejecución de fases
# -----------------------------------------------------------

INTERACTIVE_SCRIPTS = {
    "batch_sequencer.py",
}

def run_phase(phase_id: str, base_dir: Path, cfg, log_path: Path):
    phase = PHASES.get(phase_id)
    if not phase:
        console.print("[red]⚠ No se de qué me hablas...[/red]")
        return

    title = f"=== {phase['name']} ==="
    console.rule(f"[bold magenta]{title}[/bold magenta]")
    log(log_path, f"\n{title}")

    exports_dir = get_path(cfg, "exports_dir")
    base_vault = get_path(cfg, "base_vault")
    gizmo_map = get_path(cfg, "gizmo_map")
    tag_map = get_path(cfg, "tag_map")

    raw_vault = base_vault / "RAW_VAULT" / "Conversaciones"
    merged_vault = base_vault / "MERGED_VAULT"
    reverse_vault = base_vault / "REVERSE_VAULT"

    for desc, script_name in phase["scripts"]:
        script_path = base_dir / script_name
        console.print(f"[bold yellow]→ {desc}[/bold yellow]")
        log(log_path, f"→ {desc}")

        args = []
        # --- Parámetros según script ---
        if script_name == "batch_sequencer.py":
            args = []  # batch_sequencer es interactivo, no recibe args

        elif script_name == "vault_cleaner.py":
            args = [str(base_vault / "RAW_VAULT"), str(merged_vault),
                    "--merge", "--by-year", "--by-month"]

        elif script_name == "extract_images_from_zips_dedup.py":
            # non-fatal: extracción de imágenes no debe abortar la fase
            args = [str(exports_dir), str(base_vault / "IMAGE_BANK")]

        elif script_name == "ImageLinkInjector.py":
            # vault + image_bank son obligatorios según argparse
            args = [
                str(base_vault / "MERGED_VAULT"),
                str(base_vault / "IMAGE_BANK"),
                "--in-place",
            ]

        elif script_name == "RoleBlockExtractor.py":
            # Humanización de bloques sobre el vault canónico
            args = [
                str(merged_vault),
                "--in-place",
            ]

        elif script_name == "RenderTetherQuotes.py":
            # Renderizado de tether_quotes sobre el vault canónico
            args = [
                str(merged_vault),
                "--in-place",
            ]

        elif script_name == "CleanImageToolBlocks.py":
            # Limpieza de bloques tool de imágenes sobre el vault canónico
            args = [
                str(merged_vault),
                "--in-place",
            ]

        elif script_name == "TidyBlankLines.py":
            # Limpieza final de líneas en blanco sobre el vault canónico
            args = [
                str(merged_vault),
                "--in-place",
            ]

        elif script_name == "scaffolding_index.py":
            # Índice de andamiaje sobre el vault canónico
            args = [
                str(merged_vault),
            ]

        elif script_name == "tree_index.py":
            # Índice por proyecto / árbol sobre el vault canónico
            args = [
                str(merged_vault),
            ]

        ok = run_script(script_path, log_path, args=args)
        if not ok:
            # Non-fatal hardening para extracción / inyección de imágenes
            if script_name in {"extract_images_from_zips_dedup.py", "ImageLinkInjector.py"}:
                console.print("[yellow]⚠ Fallo en paso no crítico de imágenes (continuando)[/yellow]")
                log(log_path, f"Fallo no crítico en {script_name}, se continúa")
                continue
            resp = input("¿Continuar con el siguiente script? (s/n): ").strip().lower()
            log(log_path, f"Error: {script_name}, continuar: {resp}")
            if resp != "s":
                console.print("[red]Abortado por el usuario.[/red]")
                log(log_path, "Ejecución abortada por el usuario.")
                return
    console.print(f"[green bold]Fase '{phase['name']}' completada correctamente.[/green bold]\n")
    log(log_path, f"Fase '{phase['name']}' completada correctamente.\n")

# -----------------------------------------------------------
# 🧩 Submenú de Extras
# -----------------------------------------------------------

# def extras_menu(...):
#     Extras deshabilitados en la versión 1.0 (WiP)
#     Se reactivarán en versiones futuras
#     pass
#else:
    console.print("[red]Opción no válida.[/red]")

# -----------------------------------------------------------
# 🚀 CLI Principal
# -----------------------------------------------------------

def main():
    cfg = load_config()
    base_vault = get_path(cfg, "base_vault")
    here = Path(__file__).resolve().parent
    log_path = init_logger()

    console.rule("[bold cyan]M3M0Ri.AI — Orquestador por Fases[/bold cyan]")
    console.print(f"[white]Base vault:[/white] {base_vault}")
    console.print(f"[white]Log activo:[/white] {log_path}\n")

    while True:
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("ID", style="cyan", justify="right")
        table.add_column("Fase", style="bold white")
        for k, v in PHASES.items():
            table.add_row(k, v["name"])
        table.add_row("5", "🧩 Extras (WiP)")
        table.add_row("Q", "Salir")
        console.print(table)

        choice = input("\nElige fase (o Q para salir): ").strip().upper()
        if choice in PHASES:
            run_phase(choice, here, cfg, log_path)
        elif choice == "5":
            console.print("[yellow]🧩 Extras en desarrollo (WiP). No disponibles en esta versión.[/yellow]")
        elif choice == "Q":
            console.print("[grey]Hasta pronto, semihumano.[/grey]")
            log(log_path, "Sesión finalizada por el usuario.")
            break
        else:
            console.print("[red]Opción no válida.[/red]")

if __name__ == "__main__":
    main()
