---
title: EPIC-001 · Gestión de Contratos de Personas
sidebar_label: Resumen de la épica
---

# EPIC-001 · Gestión de Contratos de Personas

**Definición:** Permite crear contratos de tipo servicios especiales.

## Roles
- [ROL-001 · Analista de Contratos](../../roles.md)
- [ROL-002 · Administrador](../../roles.md)

## Diagrama de casos de uso
```mermaid
flowchart LR
    R1([ROL-001 · Analista de Contratos])
    R2([ROL-002 · Administrador])
    U1[US-001 · Crear persona]
    R1 --> U1
    R2 --> U1
```

## Historias documentadas
| ID | Historia | Propósito |
|---|---|---|
| [US-001](US-001-crear-persona.md) | Crear persona | Registrar una persona para poder hacerle contratos |

## Historias de la épica aún no documentadas
| ID | Motivo |
|---|---|
| US-002 · Crear contrato | Sin flujo, reglas ni criterios en la entrega; no implementada |

## Matriz RACI
[Ver matriz RACI](raci.md)

## Fuentes
- ENT-001 (CTX-01: definición de la épica)
