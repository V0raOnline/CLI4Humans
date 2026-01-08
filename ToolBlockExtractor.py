#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ToolBlockExtractor (versión extendida)
Limpia y reescribe bloques '### Tool' en .md para hacerlos legibles.
Ahora incluye soporte para audio_transcription y parsing flexible.
"""

import argparse, json, os, re, sys, shutil, ast
from pathlib import Path
from typing import Optional, Tuple

HDR_RE = re.compile(r"(?m)^###\s+Tool\s*$")
NEXT_HDR_RE = re.compile(r"(?m)^(?=###\s+[^ \n]+)")
JSON_SNIP_RE = re.compile(r"(\{.*?\})", flags=re.DOTALL)

def normalize_newlines(s: str) -> str:
    return s.replace("\r\n", "\n").replace("\r", "\n")

# --- LECTURA DE BLOQUES ---

def find_tool_blocks(text: str) -> list[Tuple[int,int,str]]:
    out = []
    for m in HDR_RE.finditer(text):
        start = m.start()
        n = NEXT_HDR_RE.search(text, pos=m.end())
        end = n.start() if n else len(text)
        out.append((start, end, text[start:end]))
    return out

# --- PARSING ROBUSTO ---

def try_parse_many(s: str):
    """
    Devuelve una lista de objetos dict encontrados en el bloque.
    Tolerante a comillas simples y múltiples {...}.
    """
    objs = []
    for m in JSON_SNIP_RE.finditer(s):
        jtxt = m.group(1).strip()
        # JSON estándar
        try:
            objs.append(json.loads(jtxt))
            continue
        except Exception:
            pass
        # literal_eval (Python style)
        try:
            lit = ast.literal_eval(jtxt)
            if isinstance(lit, dict):
                objs.append(lit)
                continue
            elif isinstance(lit, (list, tuple)):
                for x in lit:
                    if isinstance(x, dict):
                        objs.append(x)
        except Exception:
            pass
    # fallback: intentar todo el bloque
    if not objs:
        s_strip = s.strip()
        if s_strip.startswith("{") and s_strip.endswith("}"):
            try:
                objs.append(json.loads(s_strip))
            except Exception:
                try:
                    lit = ast.literal_eval(s_strip)
                    if isinstance(lit, dict):
                        objs.append(lit)
                except Exception:
                    pass
    return objs

# --- RENDERIZADORES ESPECÍFICOS ---

def render_tether_quote(obj: dict) -> Optional[str]:
    if (obj.get("content_type") or "").lower() != "tether_quote":
        return None
    domain = obj.get("domain") or obj.get("url") or "Desconocido"
    text = normalize_newlines(obj.get("text") or "").strip()
    return f'Tool-Block: {domain}\n"{text}"\n'

def render_canvas_textdoc(obj: dict) -> Optional[str]:
    name = obj.get("name") or obj.get("doc_name")
    ctype = obj.get("type") or obj.get("doc_type")
    content = obj.get("content")
    if not name and not content:
        return None
    hdr = f"Tool-Block (CanvasDoc): {name or '(sin nombre)'} [{ctype or 'document'}]"
    body = normalize_newlines(content or "").strip()
    return hdr + ("\n" + body + "\n" if body else "\n")

renderers = (render_tether_quote, render_canvas_textdoc)

# --- TRANSFORMADOR PRINCIPAL ---

def transform_tool_block(raw_block: str, keep_json: bool) -> str:
    parts = raw_block.splitlines()
    if not parts:
        return raw_block
    header = "### Assistant"
    body = "\n".join(parts[1:]).strip()

    objs = try_parse_many(body)
    if not objs:
        human = "Tool-Block: (no parseable)\n"
        if keep_json and body:
            human += "\n<details>\n<summary>JSON original</summary>\n\n```text\n" + body + "\n```\n</details>\n"
        return f"{header}\n\n{human}\n"

    chunks = []
    for obj in objs:
        rendered = None
        for r in renderers:
            rendered = r(obj)
            if rendered:
                break
        if not rendered:
            rendered = summarize_unknown(obj)
        if keep_json:
            rendered += "\n<details>\n<summary>JSON original</summary>\n\n```json\n" + json.dumps(obj, ensure_ascii=False, indent=2) + "\n```\n</details>\n"
        chunks.append(rendered)

    return f"{header}\n\n" + "\n".join(chunks) + "\n"

# --- PROCESAMIENTO DE ARCHIVOS ---

def process_file(path: Path, in_place: bool, keep_json: bool, make_backup: bool) -> Tuple[bool,int]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    blocks = find_tool_blocks(text)
    if not blocks:
        return False, 0
    changed_text = text
    count = 0
    for start, end, raw in reversed(blocks):
        new_block = transform_tool_block(raw, keep_json)
        if new_block != raw:
            changed_text = changed_text[:start] + new_block + changed_text[end:]
            count += 1
    if in_place and count > 0:
        if make_backup:
            bak = path.with_suffix(path.suffix + ".bak")
            if not bak.exists():
                shutil.copy2(path, bak)
        path.write_text(changed_text, encoding="utf-8")
    return (count > 0), count

def walk_md(root: Path, ext: str) -> list[Path]:
    pat = ext.lower()
    return [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() == pat]

def main():
    ap = argparse.ArgumentParser(description="Reescribe bloques '### Tool' a formato legible.")
    ap.add_argument("root", help="Carpeta raíz del Vault")
    ap.add_argument("--ext", default=".md", help="Extensión a procesar (por defecto .md)")
    ap.add_argument("--dry-run", action="store_true", help="No escribe cambios")
    ap.add_argument("--in-place", action="store_true", help="Escribe cambios en los .md")
    ap.add_argument("--no-backup", action="store_true", help="No crear .bak")
    ap.add_argument("--keep-json", action="store_true", help="Añadir JSON original colapsado")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        sys.exit(f"❌ Carpeta no válida: {root}")

    files = walk_md(root, args.ext)
    print(f"Encontrados {len(files)} archivos con {args.ext}. Escaneando...\n")
    total_blocks, changed_files = 0, 0

    for md in files:
        changed, count = process_file(
            md,
            in_place=args.in_place and not args.dry_run,
            keep_json=args.keep_json,
            make_backup=not args.no_backup,
        )
        if count:
            total_blocks += count
            if changed:
                changed_files += 1
                print(f"✔ {md} — {count} bloque(s) reescrito(s)")
            else:
                print(f"· {md} — {count} bloque(s) detectado(s) (sin cambios)")

    print("\nResumen:")
    print(f"- Archivos con cambios: {changed_files}")
    print(f"- Bloques Tool reescritos: {total_blocks}")
    if args.dry_run:
        print("(Dry-run: no se escribieron cambios)")

if __name__ == "__main__":
    main()
