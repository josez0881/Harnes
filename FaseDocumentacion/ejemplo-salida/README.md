# Ejemplo de salida

Muestra cómo queda la salida del harness con el ejemplo original de `plantilla-docs.zip` (módulo «Gestión de Contratos de Personas»), ya con IDs de planificación:

| Antes (plantilla) | Ahora |
|---|---|
| `MOD-01` | `EPIC-001` |
| `FUNC-MOD01-01` · Crear persona | `US-001` |
| `FUNC-MOD01-02` · Crear contrato | `US-002` (no documentada: sin flujo, RN ni CA) |
| `ACT-01`, `ACT-02` | `ROL-001`, `ROL-002` |
| `modulos/` + `especificaciones/` + `raci/` | una carpeta por épica en `epicas/` |

> Ejemplo ilustrativo: `ENT-001`, el commit `a1b2c3d`, las unidades `u-01` y las rutas de código son **ficticios**. Los textos de negocio son los del ejemplo original; sus mensajes de error eran «de ejemplo, no confirmados».
