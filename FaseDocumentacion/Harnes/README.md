# Documentación del sistema

Generada por el harness de documentación a partir del proyecto fuente indicado en `fuente.json`. **No edites a mano `docs-tecnica/` ni `docs-usuario/`**: lo que quieras aportar va en `entradas/` (capturas en `docs-usuario/capturas/`).

| Carpeta | Para quién |
|---|---|
| `docs-tecnica/` | Equipo técnico y funcional: roles, épicas, especificación de cada historia, arquitectura |
| `docs-usuario/` | Usuario final: guías paso a paso y preguntas frecuentes |

## Ver en Obsidian
1. *Open folder as vault* → esta carpeta.
2. *Settings → Files and links*: desactiva **Use [[Wikilinks]]** y pon **New link format = Relative path to file**, para que lo que edites siga siendo compatible con Docusaurus.
3. *Settings → Files and links → Excluded files*: añade `node_modules`, `build`, `.docusaurus`, `.claude`, `progress` (si instalaste Docusaurus, `node_modules` llena el índice de Obsidian).
4. Mermaid se ve sin plugins. `_category_.json` no tiene efecto en Obsidian.

## Ver en Docusaurus
```bash
npm install
npm run start     # http://localhost:3000/tecnica/intro y /usuario/intro
npm run build     # falla si hay enlaces rotos (onBrokenLinks: 'throw')
```
`docusaurus.config.js` define dos instancias (`/tecnica`, `/usuario`), sidebars autogenerados y Mermaid.
