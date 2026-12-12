#!/usr/bin/env python3
"""Consulta y verifica backlog.json. Solo biblioteca estándar, Python 3.8+.

    python scripts/backlog.py resumen      dónde vamos, qué bloquea y qué falta
    python scripts/backlog.py ver US-003   un ítem y todo lo que lo referencia
    python scripts/backlog.py verificar    compara el backlog con los archivos

Salida: 0 correcto · 1 hay inconsistencias · 2 no se pudo leer el backlog o el comando.
No modifica ningún archivo.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LISTAS = ("epicas", "historias", "entregas", "observaciones", "tareas")
PREFIJOS = {"epicas": "EPIC", "historias": "US", "entregas": "ENT",
            "observaciones": "OBS", "tareas": "FUT"}
ESTADOS = {"epicas": "estado_epica", "historias": "estado_historia",
           "entregas": "estado_entrega", "observaciones": "estado_observacion",
           "tareas": "estado_tarea"}
# Archivos que deben figurar en el backlog, y en qué lista.
EN_DISCO = (("epicas", "docs/epics/EPIC-*/00-EPIC-*.md"),
            ("historias", "docs/epics/EPIC-*/01-US-*.md"),
            ("entregas", "entregas/ENT-*.md"))
FORMATO_ANTERIOR = ("docs/98_*.md", "docs/99_*.md",
                    "docs/epics/EPIC-*/98-FUT-*.md", "docs/epics/EPIC-*/99-OBS-*.md")


def cargar():
    with open(RAIZ / "backlog.json", encoding="utf-8-sig") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, dict):
        raise ValueError("la raíz no es un objeto")
    for lista in LISTAS:
        items = datos.get(lista)
        if not isinstance(items, list) or not all(isinstance(i, dict) for i in items):
            raise ValueError(f"'{lista}' debe ser una lista de objetos")
    return datos


def estado_en_archivo(lista, texto):
    """Estado escrito en el documento, o None si no se encuentra."""
    if lista == "epicas":
        patron = r"^\s*-\s*\*\*Estado:\*\*\s*(.+?)\s*$"
    else:
        patron = r"^\|\s*Estado\s*\|\s*(.+?)\s*\|\s*$"
    hallado = re.search(patron, texto, re.MULTILINE)
    if not hallado:
        return None
    # «Retornada (parcial)» cuenta como «Retornada».
    return re.sub(r"\s*\(.*\)$", "", hallado.group(1).strip("`* "))


def verificar(datos):
    errores, avisos = [], []
    validos = datos.get("valores_validos", {})
    ids = {}

    def comprobar(donde, campo, valor, grupo):
        if valor not in validos.get(grupo, []):
            errores.append(f"{donde}: valor no válido en {campo}: {valor!r}")

    for lista in LISTAS:
        for item in datos[lista]:
            clave = item.get("id")
            if not re.fullmatch(PREFIJOS[lista] + r"-\d{3,}", str(clave)):
                errores.append(f"{lista}: id no válido: {clave!r}")
                continue
            if clave in ids:
                errores.append(f"{clave}: id repetido")
            ids[clave] = item
            comprobar(clave, "estado", item.get("estado"), ESTADOS[lista])
            if "prioridad" in item:
                comprobar(clave, "prioridad", item["prioridad"], "prioridad")
            if lista == "observaciones":
                comprobar(clave, "tipo", item.get("tipo"), "tipo_observacion")

    posicion = datos.get("posicion", {})
    comprobar("posicion", "fase", posicion.get("fase"), "fase")
    comprobar("posicion", "esperando_a", posicion.get("esperando_a"), "esperando_a")
    if not posicion.get("paso_siguiente"):
        errores.append("posicion: paso_siguiente vacío")

    def referencia(origen, campo, destino):
        if destino not in ids:
            errores.append(f"{origen}: {campo} apunta a {destino!r}, que no está en el backlog")

    for item in datos["historias"]:
        referencia(item.get("id"), "epica", item.get("epica"))
        for previa in item.get("depende_de") or []:
            referencia(item.get("id"), "depende_de", previa)
        if item.get("entrega"):
            referencia(item.get("id"), "entrega", item["entrega"])
    for item in datos["entregas"]:
        referencia(item.get("id"), "epica", item.get("epica"))
        for historia in item.get("historias") or []:
            referencia(item.get("id"), "historias", historia)
    for lista in ("observaciones", "tareas"):
        for item in datos[lista]:
            if item.get("epica") != "Transversal":
                referencia(item.get("id"), "epica", item.get("epica"))
    for obs in datos["observaciones"]:
        for destino in obs.get("bloquea") or []:
            referencia(obs.get("id"), "bloquea", destino)
            bloqueado = ids.get(destino, {})
            if obs.get("estado") == "Abierta" and bloqueado.get("estado") == "Lista para desarrollo":
                errores.append(f"{destino}: está 'Lista para desarrollo' con {obs.get('id')} abierta que la bloquea")

    for lista, patron in EN_DISCO:
        registrados = set()
        for item in datos[lista]:
            clave, ruta = item.get("id"), item.get("archivo")
            if not ruta or not (RAIZ / ruta).is_file():
                errores.append(f"{clave}: no existe el archivo {ruta!r}")
                continue
            registrados.add((RAIZ / ruta).resolve())
            if not Path(ruta).name.count(str(clave)):
                errores.append(f"{clave}: el nombre del archivo no corresponde al id: {ruta}")
            estado = estado_en_archivo(lista, (RAIZ / ruta).read_text(encoding="utf-8-sig"))
            if estado is None:
                errores.append(f"{clave}: no se encontró el Estado en {ruta}")
            elif estado != item.get("estado"):
                errores.append(f"{clave}: el archivo dice {estado!r} y el backlog {item.get('estado')!r}")
        for archivo in sorted(RAIZ.glob(patron)):
            if archivo.resolve() not in registrados:
                errores.append(f"{archivo.relative_to(RAIZ).as_posix()}: falta en backlog.json → {lista}")

    for patron in FORMATO_ANTERIOR:
        for archivo in sorted(RAIZ.glob(patron)):
            avisos.append(f"{archivo.relative_to(RAIZ).as_posix()}: formato anterior, pendiente de migrar")
    return errores, avisos


def resumen(datos):
    posicion = datos.get("posicion", {})
    print(f"Actualizado: {datos.get('actualizado', '—')}")
    for campo in ("fase", "foco", "paso_siguiente", "esperando_a"):
        print(f"{campo}: {posicion.get(campo, '—')}")

    abiertas = [o for o in datos["observaciones"] if o.get("estado") == "Abierta"]
    abiertas.sort(key=lambda o: not o.get("bloquea"))
    print(f"\nOBS abiertas ({len(abiertas)})")
    for obs in abiertas:
        bloquea = ", ".join(obs.get("bloquea") or []) or "nada"
        print(f"  {obs.get('id')} [bloquea: {bloquea}] {obs.get('texto', '')}")

    grupos = {}
    for historia in datos["historias"]:
        if historia.get("estado") not in ("Validada", "Descartada"):
            grupos.setdefault(historia.get("estado"), []).append(str(historia.get("id")))
    print("\nHistorias sin terminar")
    for estado, claves in grupos.items():
        print(f"  {estado}: {', '.join(claves)}")

    sin_retorno = [str(e.get("id")) for e in datos["entregas"] if e.get("estado") == "Generada"]
    print(f"\nEntregas sin retorno: {', '.join(sin_retorno) or 'ninguna'}")

    tareas = [t for t in datos["tareas"] if t.get("estado") in ("Pendiente", "Planificada")]
    print(f"\nTareas y deuda sin hacer ({len(tareas)})")
    for tarea in tareas:
        print(f"  {tarea.get('id')} [{tarea.get('prioridad')}] {tarea.get('tema', '')}")


def ver(datos, clave):
    todos = [item for lista in LISTAS for item in datos[lista]]
    propios = [i for i in todos if i.get("id") == clave]
    if not propios:
        print(f"{clave} no está en el backlog")
        return 1
    relacionados = [i for i in todos if i.get("id") != clave and any(
        v == clave or (isinstance(v, list) and clave in v) for v in i.values())]
    print(json.dumps(propios[0], ensure_ascii=False, indent=2))
    if relacionados:
        print(f"\nReferencian a {clave}:")
        for item in relacionados:
            print(f"  {item.get('id')} ({item.get('estado')})")
    return 0


def main(argumentos):
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8")
    orden = argumentos[0] if argumentos else "resumen"
    if orden not in ("resumen", "ver", "verificar") or (orden == "ver" and len(argumentos) != 2):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        datos = cargar()
    except (OSError, ValueError) as error:
        print(f"No se pudo leer backlog.json: {error}", file=sys.stderr)
        return 2
    if orden == "resumen":
        resumen(datos)
        return 0
    if orden == "ver":
        return ver(datos, argumentos[1].upper())
    errores, avisos = verificar(datos)
    for aviso in avisos:
        print(f"AVISO  {aviso}")
    for error in errores:
        print(f"ERROR  {error}")
    print(f"{len(errores)} errores, {len(avisos)} avisos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
