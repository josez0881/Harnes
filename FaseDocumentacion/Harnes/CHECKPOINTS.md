# CHECKPOINTS — Documentación terminada

Criterios objetivos que el revisor recorre en cada generación. Cada uno se marca con una razón concreta (página y línea, o comando y resultado).

## D1 Alcance
- [ ] Las historias documentadas son exactamente las `Documentar` de `progress/inventario.md`.
- [ ] Ninguna página corresponde a una historia excluida o a una unidad técnica (`historia: "—"`).

## D2 Fuente
- [ ] Toda afirmación de `docs-tecnica/` se puede señalar en un extracto o en `entradas/`; cada página tiene sección *Fuentes*.
- [ ] Los textos de interfaz y los mensajes son literales del código, con `archivo:línea @ sha` en el extracto.
- [ ] Los derivados (pre/postcondiciones, FAQs) citan su `CA`/`RN`.
- [ ] Ningún hueco se completó con un valor plausible: está como `> **Pendiente:**`.

## D3 Discrepancias
- [ ] Toda discrepancia de los extractos está en `progress/discrepancias.md`.
- [ ] Las abiertas aparecen como `Pendiente (ver discrepancias)` en la página; las decididas citan la decisión del humano.

## D4 Formato Obsidian + Docusaurus
- [ ] `grep -rnE '<!--|%%|\[\[|^:::|\]\(\)' docs-tecnica docs-usuario` no devuelve nada.
- [ ] Todo enlace e imagen relativo apunta a un archivo existente; no hay enlaces entre `docs-tecnica/` y `docs-usuario/`.
- [ ] Front matter solo con `title`, `sidebar_label`, `sidebar_position`, `description`.
- [ ] Cada carpeta de épica tiene `_category_.json` válido; nombres de archivo ASCII en minúsculas (salvo IDs).

## D5 Audiencia
- [ ] Las guías de usuario no tienen IDs internos, rutas de código ni jerga técnica.
- [ ] Ninguna página contiene credenciales, hosts, cadenas de conexión, valores de `.env` ni datos personales reales.

## D6 Trazabilidad y estado
- [ ] `trazabilidad.md` tiene una fila por página escrita, con el `sha` de esta generación.
- [ ] `fuente.json` queda con `ultimo_sha_documentado` y `ultima_generacion` de esta generación (lo actualiza el coordinador en el cierre).

## D7 Proyecto fuente intacto
- [ ] `git -C <fuente> status --porcelain` es igual antes y después de la generación (el coordinador lo anota en `progress/current.md` al inicio y al cierre).
