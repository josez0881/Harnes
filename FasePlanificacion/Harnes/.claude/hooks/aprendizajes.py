#!/usr/bin/env python3
"""Registra fallos y peticiones, y recuerda las reglas de aprendizajes.md. Python 3.8+.

Como hook (sin argumentos, recibe el evento por la entrada estándar):
    PostToolUseFailure   anota el fallo y recuerda convertirlo en aprendizaje
    UserPromptSubmit     anota la petición, para detectar las que se repiten en el día
    SessionStart         muestra las reglas vigentes y cuántos pendientes hay

A mano:
    python .claude/hooks/aprendizajes.py pendientes   fallos sin revisar y peticiones de hoy
    python .claude/hooks/aprendizajes.py revisado     quita los fallos ya tratados

El registro (progress/.registro-dia.jsonl) es local y no se versiona. Como hook nunca
bloquea: ante un error interno avisa por la salida de errores y termina con 0.
"""
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REGISTRO = RAIZ / "progress" / ".registro-dia.jsonl"
APRENDIZAJES = RAIZ / "aprendizajes.md"
# Buscar o leer algo que no existe es exploración, no un fallo.
EXPLORACION = {"Read", "Glob", "Grep"}
MAX_TEXTO = 300
MAX_REGLAS = 8000  # caracteres; la salida de un hook tiene un tamaño limitado

OCULTAR = (
    (re.compile(r"(?i)(authorization\"?\s*[=:]\s*\"?(?:bearer|basic)\s+)[^\s\"']+"), r"\1***"),
    (re.compile(r"(?i)([\w-]*(?:password|passwd|pwd|contrase[ñn]a|clave|token|secret|api[_-]?key)[\w-]*"
                r"[\"']?\s*[=:]\s*)(\"[^\"]*\"|'[^']*'|[^\s\"',;&]+)"), r"\1***"),
    (re.compile(r"(?i)(--(?:password|token|secret|api-key)\s+)\S+"), r"\1***"),
    (re.compile(r"(://[^/\s:@]*:)[^/\s@]+@"), r"\1***@"),
    (re.compile(r"\b(?:gh[pousr]_|github_pat_|glpat-|sk-|AKIA|eyJ)[\w.-]{8,}"), "***"),
)


def limpiar(texto):
    """Oculta secretos evidentes (antes de recortar) y deja una sola línea."""
    texto = str(texto or "")
    for patron, reemplazo in OCULTAR:
        texto = patron.sub(reemplazo, texto)
    texto = " ".join(texto.split())
    return texto if len(texto) <= MAX_TEXTO else texto[:MAX_TEXTO] + "…"


def leer():
    if not REGISTRO.is_file():
        return []
    entradas = []
    for linea in REGISTRO.read_text(encoding="utf-8").splitlines():
        try:
            entrada = json.loads(linea)
        except ValueError:
            continue  # línea a medias: no invalida el resto
        if isinstance(entrada, dict):
            entradas.append(entrada)
    return entradas


def anotar(tipo, **datos):
    REGISTRO.parent.mkdir(exist_ok=True)
    entrada = {"fecha": datetime.now().isoformat(timespec="seconds"), "tipo": tipo, **datos}
    with open(REGISTRO, "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(entrada, ensure_ascii=False) + "\n")


def guardar(entradas):
    temporal = REGISTRO.with_suffix(".tmp")
    temporal.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entradas),
                        encoding="utf-8")
    os.replace(temporal, REGISTRO)


def separar(entradas):
    hoy = datetime.now().date().isoformat()
    fallos = [e for e in entradas if e.get("tipo") == "fallo"]
    peticiones = [e for e in entradas
                  if e.get("tipo") == "peticion" and str(e.get("fecha", "")).startswith(hoy)]
    return fallos, peticiones


def reglas():
    if not APRENDIZAJES.is_file():
        return []
    halladas = []
    for linea in APRENDIZAJES.read_text(encoding="utf-8-sig").splitlines():
        if not re.match(r"\|\s*APR-\d", linea):
            continue
        celdas = [c.strip() for c in re.split(r"(?<!\\)\|", linea.strip())[1:-1]]
        halladas.append(f"{celdas[0]} (veces: {celdas[6]}): {celdas[5]}" if len(celdas) == 7 else linea)
    return halladas


def al_fallar(datos):
    herramienta = datos.get("tool_name", "")
    if datos.get("is_interrupt") or herramienta in EXPLORACION:
        return
    entrada = datos.get("tool_input")
    entrada = entrada if isinstance(entrada, dict) else {}
    accion = (entrada.get("command") or entrada.get("file_path")
              or entrada.get("notebook_path") or json.dumps(entrada, ensure_ascii=False))
    anotar("fallo", herramienta=herramienta, accion=limpiar(accion), error=limpiar(datos.get("error")))
    if datos.get("agent_id"):
        que_hacer = ("Eres un subagente: no edites aprendizajes.md; incluye causa y regla en "
                     "«Aprendizajes propuestos», donde indique tu archivo de rol.")
    else:
        que_hacer = ("Cuando conozcas la causa, añade la regla a aprendizajes.md o suma 1 a Veces "
                     "si ya existe.")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUseFailure",
        "additionalContext": "Fallo registrado. Consulta aprendizajes.md por si ya tiene regla. "
                             + que_hacer + " Registrarlo no autoriza a rodear el fallo.",
    }}, ensure_ascii=False))


def al_pedir(datos):
    peticion = str(datos.get("prompt") or "").strip()
    if peticion and not peticion.startswith("/"):  # «/algo» ya es un comando
        anotar("peticion", texto=limpiar(peticion))


def al_iniciar():
    entradas = leer()
    fallos, peticiones = separar(entradas)
    if len(fallos) + len(peticiones) != len(entradas):
        guardar(fallos + peticiones)

    vigentes = reglas()
    if vigentes:
        print("Aprendizajes del proyecto (aprendizajes.md). Cúmplelos:")
        usados = 0
        for posicion, regla in enumerate(vigentes):
            usados += len(regla)
            if usados > MAX_REGLAS:
                print(f"… y {len(vigentes) - posicion} más: lee aprendizajes.md completo.")
                break
            print(f"- {regla}")
    # Solo cantidades: el detalle no debe condicionar una sesión de revisión independiente.
    if fallos or peticiones:
        print(f"Registro local: {len(fallos)} fallos sin revisar y {len(peticiones)} peticiones hoy. "
              "Detalle, solo para el leader: python .claude/hooks/aprendizajes.py pendientes")


def pendientes():
    fallos, peticiones = separar(leer())
    print(f"Fallos sin revisar ({len(fallos)})")
    for f in fallos:
        print(f"  {f.get('fecha')} [{f.get('herramienta')}] {f.get('accion')}\n      → {f.get('error')}")
    print(f"\nPeticiones de hoy ({len(peticiones)})")
    for p in peticiones:
        print(f"  {str(p.get('fecha'))[11:16]} {p.get('texto')}")


def revisado():
    entradas = leer()
    quedan = [e for e in entradas if e.get("tipo") != "fallo"]
    if len(quedan) != len(entradas):
        guardar(quedan)
    print(f"{len(entradas) - len(quedan)} fallos marcados como revisados")


def como_hook():
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        evento = datos.get("hook_event_name")
        if evento == "PostToolUseFailure":
            al_fallar(datos)
        elif evento == "UserPromptSubmit":
            al_pedir(datos)
        elif evento == "SessionStart":
            al_iniciar()
    except Exception as error:  # un fallo del registro no debe parar el trabajo
        print(f"aprendizajes.py: {error}", file=sys.stderr)
    return 0


def main(argumentos):
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    if not argumentos:
        return como_hook()
    if argumentos == ["pendientes"]:
        pendientes()
    elif argumentos == ["revisado"]:
        revisado()
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
