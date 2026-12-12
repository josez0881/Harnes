#!/usr/bin/env python3
"""PreToolUse (Edit|Write|NotebookEdit): solo se escribe dentro de este proyecto de documentación.

Bloquea cualquier escritura en el proyecto fuente (ruta de `fuente.json`) y, en general,
fuera de la carpeta del proyecto. Permite la memoria y temporales de Claude (~/.claude).
Regla completa: regla dura 1 de CLAUDE.md. No cubre escrituras hechas por Bash.
"""
import json
import os
import sys


def dentro(ruta, carpeta):
    try:
        return os.path.commonpath([ruta, carpeta]) == carpeta
    except ValueError:  # unidades distintas en Windows
        return False


def main():
    datos = json.load(sys.stdin)
    entrada = datos.get("tool_input", {})
    ruta = entrada.get("file_path") or entrada.get("notebook_path")
    proyecto = os.environ.get("CLAUDE_PROJECT_DIR") or datos.get("cwd")
    if not ruta or not proyecto:
        return 0

    proyecto = os.path.realpath(proyecto)
    ruta = os.path.realpath(os.path.join(datos.get("cwd") or proyecto, ruta))

    fuente = None
    try:
        with open(os.path.join(proyecto, "fuente.json"), encoding="utf-8") as f:
            valor = json.load(f).get("proyecto_fuente")
        if valor:
            fuente = os.path.realpath(os.path.join(proyecto, valor))
    except (OSError, ValueError):
        pass

    if fuente and dentro(ruta, fuente):
        print(
            f"Solo lectura: '{ruta}' está en el proyecto fuente ({fuente}). "
            "Regla dura 1 de CLAUDE.md: el harness de documentación no escribe allí.",
            file=sys.stderr,
        )
        return 2

    if dentro(ruta, proyecto) or dentro(ruta, os.path.realpath(os.path.expanduser("~/.claude"))):
        return 0

    print(
        f"Fuera del proyecto: '{ruta}'. El harness de documentación solo escribe en {proyecto}.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
