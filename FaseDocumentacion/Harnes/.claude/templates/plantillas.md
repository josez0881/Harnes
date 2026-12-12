# Plantillas de la documentación generada

> Ningún marcador `<...>` puede quedar sin resolver: se reemplaza por contenido con fuente, por un bloque `Pendiente` o se borra la fila/sección si no aplica (y el apartado lo permite).

## 0. Reglas de formato (Obsidian + Docusaurus)

Lo que se escribe aquí tiene que verse igual en Obsidian (bóveda = esta carpeta) y en Docusaurus 3 (`docusaurus.config.js`, `markdown.format: 'detect'`).

| Sí | No | Motivo |
|---|---|---|
| Archivos `.md` | `.mdx` | MDX no se ve en Obsidian |
| Front matter YAML solo con `title`, `sidebar_label`, `sidebar_position`, `description` | Otras claves, `id`, `slug` | `id`/`slug` cambian URLs en Docusaurus; las demás no aportan |
| Enlaces relativos con extensión, dentro de la misma carpeta `docs-*`: `[US-001](US-001-crear-persona.md)` | `[[wikilinks]]`, enlaces absolutos `/docs/...`, anclas `#...` entre páginas, enlaces entre `docs-tecnica/` y `docs-usuario/` | Docusaurus no resuelve wikilinks; las anclas se generan distinto en cada herramienta |
| Pendientes como cita: `> **Pendiente:** <qué falta> (<quién lo aporta>)` | `<!-- -->`, `%% %%`, `:::note` | Comentarios y admonitions no son portables |
| Imagen solo si el archivo existe: `![Formulario de creación](../../capturas/US-001-01.png)` | `![texto]()` vacío | Imagen rota en ambos; puede romper el build |
| Diagramas en bloque ` ```mermaid ` | Imágenes de diagramas generadas, PlantUML | Mermaid es nativo en Obsidian y en Docusaurus con `@docusaurus/theme-mermaid` |
| Nombres de archivo y carpeta en minúsculas ASCII, con guiones; los IDs en mayúsculas: `US-001-crear-persona.md` | Espacios, tildes, `ñ` en nombres de archivo | Se convierten en URLs |
| Texto con `<` `>` `{` `}` dentro de `` `código` `` | Esos caracteres sueltos en el texto | Los rompe el parser si alguien cambia a MDX |

Orden en el sidebar: los IDs con tres dígitos (`EPIC-001`, `US-001`) ordenan solos; las páginas fijas usan `sidebar_position`; cada carpeta lleva `_category_.json`.

**Citas de fuente** (solo en `docs-tecnica/`): `ENT-001 · US-001 · CA-02`, `ENT-001 · REG-003`, `src/personas/form.php:42 @ a1b2c3d` (sha corto del commit documentado), `progress/review_u-12.md`.

## 1. Estructura de salida

```
docs-tecnica/
├── intro.md                         visión general + índice de épicas (pos. 1)
├── roles.md                         ROL-NNN (pos. 2)
├── reglas-globales.md               REG-NNN (pos. 3; solo si alguna ENT trae REG)
├── integraciones.md                 INT-NNN (pos. 4; solo si alguna ENT trae INT)
├── arquitectura.md                  desde docs/architecture-base.md (pos. 5)
└── epicas/
    ├── _category_.json              {"label": "Épicas", "position": 6}
    └── EPIC-NNN-<slug>/
        ├── _category_.json
        ├── index.md                 la épica
        ├── raci.md                  SOLO si existe entradas/raci/EPIC-NNN.md
        └── US-NNN-<slug>.md         especificación de la historia
docs-usuario/
├── intro.md                         (pos. 1)
├── faqs.md                          (pos. 2)
├── capturas/                        DEL HUMANO: US-NNN-NN.png (no se regenera)
└── guias/
    ├── _category_.json              {"label": "Guías", "position": 3}
    └── EPIC-NNN-<slug>/
        ├── _category_.json
        └── US-NNN-<slug>.md         guía paso a paso (solo historias con interacción de usuario)
```
`<slug>`: el de la ENT (`ENT-NNN-EPIC-NNN-<slug>.md`) para la épica; para la historia, el título en minúsculas ASCII con guiones.

## 2. `_category_.json` de una épica
```json
{
  "label": "EPIC-001 · Gestión de Contratos de Personas",
  "position": 1
}
```
(`position` = número de la épica; en `guias/` el mismo valor.)

## 3. `docs-tecnica/intro.md`
```markdown
---
title: Visión general del sistema
sidebar_position: 1
---

# <sistema de fuente.json>

<texto de entradas/vision-general.md, copia fiel; si no existe:>
> **Pendiente:** descripción general del sistema (la aporta el humano en `entradas/vision-general.md`).

## Capacidades
| ID | Capacidad | Descripción |
|---|---|---|
| CAP-001 | <...> | <...> |

## Épicas documentadas
| Épica | Historias documentadas | Commit |
|---|---|---|
| [EPIC-001 · <nombre>](epicas/EPIC-001-<slug>/index.md) | 2 | `a1b2c3d` |

## Fuentes
- <ENT-NNN · CAP-NNN> · `entradas/vision-general.md`
```

## 4. `docs-tecnica/roles.md`
```markdown
---
title: Roles del sistema
sidebar_position: 2
---

# Roles del sistema

| ID | Rol | Descripción | Épicas |
|---|---|---|---|
| ROL-001 | <nombre> | <texto de la ENT> | EPIC-001 |

## Fuentes
- ENT-001 · ROL-001, ROL-002
```
`reglas-globales.md` e `integraciones.md` siguen la misma forma con las columnas de la ENT (`ID | Regla | Descripción | Épicas`, `ID | Sistema externo | Descripción | Épicas`).

## 5. `docs-tecnica/arquitectura.md`
```markdown
---
title: Arquitectura
sidebar_position: 5
---

# Arquitectura

> Resumen de `docs/architecture-base.md` del proyecto fuente en el commit `a1b2c3d`. Sin credenciales ni datos de conexión.

## Stack
## Capas y estructura
## Módulos
## Componentes reutilizables

## Fuentes
- `docs/architecture-base.md @ a1b2c3d`
```
Solo secciones con contenido en la fuente; los `POR CONFIRMAR` de la fuente se copian como `> **Pendiente:**`.

## 6. `docs-tecnica/epicas/EPIC-NNN-<slug>/index.md`
````markdown
---
title: EPIC-001 · <nombre>
sidebar_label: Resumen de la épica
---

# EPIC-001 · <nombre>

<objetivo/definición: copia fiel de un CTX de la ENT que lo contenga, o de entradas/epicas/EPIC-001.md; si no hay:>
> **Pendiente:** objetivo de la épica (la ENT no lo incluye; aportarlo en `entradas/epicas/EPIC-001.md`).

## Roles
- [ROL-001 · <rol>](../../roles.md)

## Diagrama de casos de uso
```mermaid
flowchart LR
    R1([ROL-001 · <rol>])
    U1[US-001 · <título>]
    R1 --> U1
```
(Rol → historia según el «Como [ROL-XXX]» de cada historia documentada.)

## Historias documentadas
| ID | Historia | Propósito |
|---|---|---|
| [US-001](US-001-<slug>.md) | <título> | <propósito de la ENT> |

## Historias de la épica aún no documentadas
| ID | Motivo |
|---|---|
| US-003 | Unidad `u-15` en `in_progress` |

## Matriz RACI
[Ver matriz RACI](raci.md)   (solo si existe raci.md)

## Fuentes
- ENT-001 (orden de implementación, CTX-01)
````
No se enlaza entre `docs-tecnica/` y `docs-usuario/`: son dos instancias distintas de Docusaurus y el enlace relativo entre ellas no se resuelve.

## 7. `docs-tecnica/epicas/EPIC-NNN-<slug>/US-NNN-<slug>.md`
````markdown
---
title: US-001 · <título>
---

# US-001 · <título>

| Campo | Valor |
|---|---|
| Épica | [EPIC-001 · <nombre>](index.md) |
| Roles | ROL-001 · <rol> |
| Prioridad | <de la ENT> |
| Entrega | ENT-001 |
| Implementación | unidades `u-12`, `u-13` · verificación `dirigida_ok` · revisión `APPROVED` |
| Commit documentado | `a1b2c3d` |

## Propósito
<copia fiel>

## Historia de usuario
Como **<rol>**, quiero **<acción>**, para **<beneficio>**.

## Alcance
- **Incluye:** <...>
- **No incluye:** <...>

## Diagrama de actividad
```mermaid
flowchart TD
    A[<paso 1 del flujo principal>] --> B[<paso 2>]
    B --> C{<condición de una excepción>}
    C -- Sí --> E[Error: <mensaje>]
    C -- No --> D[<siguiente paso>]
```
(Solo pasos del *Flujo* de la ENT y decisiones de sus *Excepciones*/`CA` de error; los nombres de botones y pantallas, los del código.)

## Reglas de negocio
| ID | Regla |
|---|---|
| RN-001 | <copia fiel> |

## Precondiciones
- <condición del «Dado» del CA del camino feliz o de *Dependencias*> (de CA-01)

## Postcondiciones
- <resultado del «Entonces» del CA del camino feliz> (de CA-01)

## Datos
| Dato | Descripción | Obligatorio | Formato / validación | Etiqueta en pantalla |
|---|---|---|---|---|
| <...> | <ENT> | Sí | <ENT> | <código, o Pendiente> |

## Mensajes de error
| Caso | Mensaje en el sistema | Criterio |
|---|---|---|
| <caso> | «<texto literal del código>» | CA-02 |

## Criterios de aceptación
| ID | Dado | Cuando | Entonces | Evidencia |
|---|---|---|---|---|
| CA-01 | <...> | <...> | <...> | <prueba de impl/review, o «revisión APPROVED sin prueba específica»> |

## Implementación
- Archivos principales: `<ruta>`, `<ruta>` (de `progress/impl_u-12.md`)
- Pruebas: `<ruta o nombre de prueba>`

## Fuentes
- ENT-001 · US-001 (propósito, flujo, RN, datos, CA)
- `<archivo>:<línea> @ a1b2c3d` (etiquetas y mensajes)
- `progress/impl_u-12.md`, `progress/review_u-12.md`
````
Reglas de la página:
- Pre y postcondiciones se derivan **solo** de `CA` o *Dependencias* y citan el `CA`; si no se pueden derivar, `> **Pendiente:**`.
- *Mensaje en el sistema* es el literal del código. Si difiere del texto del `CA`, es una discrepancia (regla dura 4): la celda queda `Pendiente (ver discrepancias)`.

## 8. `docs-tecnica/epicas/EPIC-NNN-<slug>/raci.md` (solo con `entradas/raci/EPIC-NNN.md`)
```markdown
---
title: Matriz RACI · EPIC-001
sidebar_label: Matriz RACI
---

# Matriz RACI · EPIC-001 <nombre>

| Historia | ROL-001 · <rol> | ROL-002 · <rol> |
|---|---|---|
| US-001 · <título> | R | R, A |

> R: responsable · A: aprueba · C: consultado · I: informado

## Fuentes
- `entradas/raci/EPIC-001.md`
```

## 9. `docs-usuario/intro.md`
```markdown
---
title: Bienvenido
sidebar_position: 1
---

# Bienvenido a <sistema>

<entradas/vision-usuario.md, copia fiel; si no existe:>
> **Pendiente:** presentación del sistema para el usuario final (`entradas/vision-usuario.md`).

## Guías disponibles
- **<EPIC-001 nombre>**
  - [<título de la guía>](guias/EPIC-001-<slug>/US-001-<slug>.md)
```

## 10. `docs-usuario/guias/EPIC-NNN-<slug>/US-NNN-<slug>.md`
```markdown
---
title: Cómo <acción en infinitivo, de la historia>
---

# Cómo <acción>

**Quién puede hacerlo:** <roles, con su nombre de negocio>

## Pasos
1. Ve a **<menú/pantalla literal del código>**.
2. Presiona **<botón literal>**.
3. Completa: **<etiqueta>**, **<etiqueta>**.
4. Presiona **<botón literal>**.
5. <resultado visible del «Entonces» del CA-01>.

![<descripción>](../../capturas/US-001-01.png)

## Si algo sale mal
| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| «<literal del código>» | <del CA de error> | <de la ENT; si no está, Pendiente> |

## Preguntas frecuentes
**¿<pregunta derivada de un CA de error o una RN>?**
<respuesta con el texto de esa RN/CA>
```
Reglas de la guía:
- Sin IDs internos (`US`, `CA`, `RN`), rutas de código ni términos técnicos: la trazabilidad de la guía está en `trazabilidad.md`.
- Cada paso combina un paso del *Flujo* de la ENT con el literal de la interfaz encontrado en el código. Sin literal → `> **Pendiente:** nombre exacto del botón/menú`.
- Capturas: solo si el archivo existe en `docs-usuario/capturas/`; si no, una línea `> **Pendiente:** captura de <qué> (\`capturas/US-001-01.png\`)`.
- Historias sin interacción de usuario (procesos automáticos, integraciones) no tienen guía.

## 11. `docs-usuario/faqs.md`
```markdown
---
title: Preguntas frecuentes
sidebar_position: 2
---

# Preguntas frecuentes

<entradas/faqs.md, copia fiel; y, por épica, las FAQs de las guías:>
## <EPIC-001 nombre>
**<pregunta>** — <respuesta> ([ver guía](guias/EPIC-001-<slug>/US-001-<slug>.md))
```

## 12. `progress/extract_US-NNN.md` (lo escribe el extractor)
```markdown
# Extracto US-001 · <título> @ a1b2c3d

## Inclusión
| Unidad | Estado | Revisión | Verificación |
|---|---|---|---|
| u-12 | done | APPROVED (`progress/review_u-12.md`) | dirigida_ok |

## Hechos de negocio (copia fiel de la ENT)
| # | Sección | Contenido | Fuente |
|---|---|---|---|
| N1 | Propósito | <literal> | ENT-001 · US-001 |
| N2 | CA-02 | Dado… Cuando… Entonces… | ENT-001 · US-001 · CA-02 |

## Hechos de interfaz (literal del código)
| # | Elemento | Texto literal | Fuente |
|---|---|---|---|
| I1 | Menú | Gestión de Personas | `resources/views/menu.blade.php:18 @ a1b2c3d` |
| I2 | Mensaje error duplicado | Persona ya existe | `app/Services/PersonaService.php:57 @ a1b2c3d` |

## Implementación
| Tipo | Ruta | Fuente |
|---|---|---|
| Archivo | `app/Services/PersonaService.php` | `progress/impl_u-12.md` |
| Prueba | `tests/Feature/CrearPersonaTest.php` | `progress/impl_u-12.md` |

## No encontrado
- <qué se buscó, dónde y con qué patrón, sin resultado>

## Discrepancias
- <ENT dice X (fuente) · código dice Y (fuente)>
```

## 13. `progress/inventario.md`
```markdown
# Inventario @ <sha corto> (<rama_fuente>) — <AAAA-MM-DD>

| Historia | Épica | Unidades (estado) | Revisión | ENT | Cambio | Decisión |
|---|---|---|---|---|---|---|
| US-001 | EPIC-001 | u-12 (done) | APPROVED | ENT-001 | Nueva | Documentar |
| US-003 | EPIC-001 | u-15 (in_progress) | — | ENT-001 | — | Excluida: unidad no done |
| US-009 | — | u-20 (done) | APPROVED | — | — | Excluida: sin fuente de negocio |
```

## 14. `progress/discrepancias.md`
```markdown
# Discrepancias pendientes de decisión del humano

| # | Fecha | Historia | Punto | ENT dice | Código dice | Decisión |
|---|---|---|---|---|---|---|
| D-001 | <AAAA-MM-DD> | US-001 | Mensaje de duplicado | «Persona duplicada» (ENT-001 · CA-02) | «Persona ya existe» (`...:57 @ a1b2c3d`) | Pendiente |
```
Cuando el humano decide, se anota la decisión con `[decisión del humano, AAAA-MM-DD]` y en la siguiente generación se aplica.

## 15. `progress/review_doc_<AAAA-MM-DD>.md` (lo escribe el revisor)
```markdown
# Revisión de documentación — <AAAA-MM-DD> — ronda <n>

**Veredicto:** APPROVED | CHANGES_REQUESTED

## Checkpoints
- [x] D1 … — <razón concreta, página y línea>

## Hallazgos
1. `docs-tecnica/epicas/EPIC-001-.../US-001-....md:34` — <qué está mal> — <qué fuente lo contradice>
```

## 16. `progress/current.md` y `history.md`
```markdown
# Sesión actual
- **Fase:** —
- **Commit fuente:** —
- **Alcance confirmado:** —

## Bitácora
## Próximo paso
```
Entrada de `history.md`:
```markdown
## <AAAA-MM-DD> — generación @ <sha corto> (<rama>)
- Documentadas: US-001, US-002 · Excluidas: US-003 (motivo)
- Discrepancias abiertas: D-001
- Revisión: `progress/review_doc_<fecha>.md` (APPROVED, ronda n)
```
