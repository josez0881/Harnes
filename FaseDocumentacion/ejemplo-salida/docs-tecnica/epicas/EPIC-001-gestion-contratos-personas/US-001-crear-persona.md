---
title: US-001 · Crear persona
---

# US-001 · Crear persona

| Campo | Valor |
|---|---|
| Épica | [EPIC-001 · Gestión de Contratos de Personas](index.md) |
| Roles | ROL-001 · Analista de Contratos, ROL-002 · Administrador |
| Entrega | ENT-001 |
| Implementación | unidad `u-01` · verificación `dirigida_ok` · revisión `APPROVED` |
| Commit documentado | `a1b2c3d` |

## Propósito
Registrar una persona para poder hacerle contratos.

## Diagrama de actividad
```mermaid
flowchart TD
    A[Accede a Gestión de Personas] --> B[Presiona Crear Persona]
    B --> C[Completa Nombre, Apellido y Fecha de Nacimiento]
    C --> D[Selecciona tipo de identificación: Provincia o Letra]
    D --> E[Ingresa número de cédula]
    E --> F[Presiona Guardar]
    F --> G{¿Persona ya existe?}
    G -- Sí --> H[Error: Persona ya existe]
    G -- No --> I{¿Es mayor de edad?}
    I -- No --> J[Error: No es mayor de edad]
    I -- Sí --> K[Sistema crea persona activa]
    K --> L[Confirmación al usuario]
```

## Reglas de negocio
| ID | Regla |
|---|---|
| RN-001 | La persona debe ser panameña (identificación por Provincia) o nacionalizada (identificación por Letra). |

## Precondiciones
- La persona no existe previamente en el sistema (de CA-02).
- La persona es mayor de edad (de CA-03).

## Postcondiciones
- La persona queda activa y disponible para crear contrato (de CA-01).

## Mensajes de error
| Caso | Mensaje en el sistema | Criterio |
|---|---|---|
| Persona ya existe | «Persona ya existe» | CA-02 |
| No es mayor de edad | «No es mayor de edad» | CA-03 |

## Implementación
- Archivos principales: `app/Personas/CrearPersona.php` (de `progress/impl_u-01.md`)
- Pruebas: `tests/Personas/CrearPersonaTest.php`

## Fuentes
- ENT-001 · US-001 (propósito, flujo, RN-001, CA-01 a CA-03)
- `app/Personas/CrearPersona.php:57 @ a1b2c3d`, `:63 @ a1b2c3d` (mensajes)
- `progress/impl_u-01.md`, `progress/review_u-01.md`
