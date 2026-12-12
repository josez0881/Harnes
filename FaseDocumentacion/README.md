# Harness de documentación

Genera la documentación de un proyecto que usa el harness de desarrollo, en otro proyecto, visible en Obsidian y en Docusaurus.

```
FasePlanificacion ──ENT──▶ proyectoEnDesarrollo ──(solo lectura, commit fijo)──▶ proyectoDocumentacion
                           ├── entregas/ENT-*.md     negocio                    ├── docs-tecnica/
                           ├── backlog.json          qué está done              ├── docs-usuario/
                           ├── progress/review_*.md  APPROVED                   ├── trazabilidad.md
                           ├── progress/impl_*.md    archivos y pruebas         └── progress/
                           └── código                textos reales de pantalla
```

## Puesta en marcha (una vez)
1. Copia el contenido de `Harnes/` en la carpeta nueva `proyectoDocumentacion` (al lado de `proyectoEnDesarrollo`) y haz `git init`.
2. Abre Claude Code en `proyectoDocumentacion` y di «configura la fuente»: completa `fuente.json` (ruta, rama, nombre del sistema) contigo.
3. Requisito en `proyectoEnDesarrollo`: que guarde las entregas en `entregas/` (regla 12 del harness de desarrollo, añadida en esta versión). Los proyectos ya adaptados con una versión anterior necesitan esa regla y que copies allí las ENT que ya implementaron.

## Ciclo de cada generación
«Genera la documentación» (o «actualiza la documentación»):

| Fase | Quién | Qué ocurre | Sale con | Tu intervención |
|---|---|---|---|---|
| 1. Inventario | Coordinador | Fija el commit de `rama_fuente`. Cruza backlog, revisiones y ENT. En modo actualización, solo lo que cambió desde el último commit documentado | `progress/inventario.md` | Confirmas el alcance |
| 2. Extracción | Extractor | Copia hechos con su fuente: negocio de la ENT y literales de pantalla del código (`archivo:línea @ sha`). Detecta discrepancias | `progress/extract_*.md` | Ninguna |
| 3. Redacción | Redactor | Escribe las páginas solo desde los extractos y `entradas/` | `docs-tecnica/`, `docs-usuario/`, `trazabilidad.md` | Ninguna |
| 4. Revisión | Revisor | Coteja contra la fuente, el formato Obsidian/Docusaurus y `CHECKPOINTS.md`. Máximo 2 rondas de cambios | `progress/review_doc_<fecha>.md` | Decides discrepancias |
| Cierre | Coordinador | Guarda el commit documentado, la bitácora y propone el commit | Commit `docs(...) [IA change]` | Confirmas el commit |

**Qué se documenta:** solo las historias con todas sus unidades `done`, revisión `APPROVED` y texto en una ENT. Lo demás aparece en el inventario como excluido, con el motivo.

## Qué decides tú
- Configurar la fuente y la rama a documentar.
- Confirmar el alcance de cada generación.
- Resolver cada discrepancia entre la ENT y el código (`progress/discrepancias.md`).
- Aportar lo que no está en ninguna fuente: visión general, RACI, FAQs generales y capturas (`entradas/`, `docs-usuario/capturas/`).
- Confirmar el commit.

## Cambios respecto de la plantilla anterior
- IDs de planificación: `EPIC-NNN`, `US-NNN` y `ROL-NNN` en lugar de `MOD-NN`, `FUNC-MODNN-NN` y `ACT-NN`. Ver `ejemplo-salida/`.
- Una carpeta por épica (`epicas/EPIC-NNN-<slug>/`) en lugar de `modulos/`, `especificaciones/` y `raci/` separados.
- Sin comentarios HTML ni imágenes vacías: los pendientes son citas `> **Pendiente:** …`.
- La RACI solo se genera si la aportas en `entradas/raci/`.
- Original intacto en `plantilla-docs.zip`.

## Críticas
1. **La ENT no trae el objetivo de la épica ni las pre y postcondiciones.** Lo verifiqué en la plantilla §11 de planificación. El objetivo queda `Pendiente` salvo que esté en un `CTX` o en `entradas/epicas/`, y las pre y postcondiciones se derivan de los `CA`. Conviene que planificación incluya el objetivo de la épica en la ENT.
2. **La RACI no tiene fuente en ningún harness.** Hoy depende de que la escribas a mano. Si es importante, debería nacer en planificación (capabilities o épica).
3. **Las capturas son manuales.** Generarlas requiere levantar la app, y eso entra en el gate de aislamiento del harness de desarrollo. [Inferencia] Es el punto que más va a quedar en `Pendiente`.
4. **Las barreras son en parte instrucciones.** El hook bloquea Edit/Write fuera de `proyectoDocumentacion`, pero no las escrituras por Bash en el proyecto fuente. Leer por `git show <sha>:` reduce el riesgo, porque no necesita tocar el árbol de trabajo. CHECKPOINTS D7 compara el `git status` de la fuente antes y después.
5. **Extraer literales de la interfaz depende del stack.** Con textos en traducciones, constantes o generados dinámicamente, el extractor puede no encontrarlos. Quedarán como `Pendiente`, no inventados, pero conviene probar primero con una épica pequeña.
6. **Qué está verificado:** `ejemplo-salida/` compila con Docusaurus 3.10.2 y esta configuración (`npm run build` correcto con `onBrokenLinks: 'throw'`, el 2026-12-01). Hizo falta añadir `@mermaid-js/layout-elk`, que es un *peer* opcional de `theme-mermaid`, porque sin él la compilación fallaba. **No verificado:** cómo se ve en Obsidian. No abrí la bóveda; me baso en que se usa solo Markdown estándar y Mermaid.
