# Instalar Python en Windows para los harness

Lo necesitan el script del backlog (planificación, `scripts/backlog.py`), el hook de protección de ramas (desarrollo, `.claude/hooks/proteger-ramas.py`) y el hook de aprendizajes (ambos, `.claude/hooks/aprendizajes.py`). Sirve Python 3.8 o superior.

**Sin Python, el hook de ramas no bloquea nada**, los fallos no se registran solos y el backlog queda sin verificar.

## 1. Comprobar si ya funciona

En una terminal nueva:

```powershell
python --version
```

Si responde `Python 3.x`, no hay que hacer nada. Que el comando exista no basta: tiene que responder la versión.

## 2. Instalar

Elige una opción:

| Opción | Cómo |
|---|---|
| Instalador de python.org | Marcar **«Add python.exe to PATH»** |
| winget | `winget install --id Python.Python.3.12 -e --scope user` |
| Laragon (si ya lo usas) | Usar el que trae, en `C:\laragon\bin\python\python-3.13` |

Después, cierra VS Code por completo y vuelve a abrirlo.

## 3. Si sigue sin funcionar

| Síntoma | Causa | Solución |
|---|---|---|
| `Python was not found; run without arguments to install from the Microsoft Store` | El acceso directo de Microsoft Store responde antes que tu Python | Configuración → buscar **«Alias de ejecución de aplicaciones»** → desactivar **python.exe** y **python3.exe** |
| La carpeta está en el PATH y aun así no responde | La entrada apunta al archivo (`...\python.exe`) | Debe apuntar a la **carpeta** que lo contiene |
| La carpeta es correcta y aun así responde Microsoft Store | `WindowsApps` está antes en el PATH (el de sistema se lee antes que el de usuario) | Desactivar los alias (fila 1), o subir tu carpeta en el PATH de sistema (requiere administrador) |
| `Organization policies are preventing installation` (error 1625) | La organización bloquea el instalador | Pedir la instalación al administrador, o usar un Python ya autorizado en el equipo |
| `python` funciona pero `python3` no | En Windows no siempre existe `python3` | El harness usa `python`. No hace falta `python3` |

Para ver qué encuentra Windows y en qué orden:

```powershell
Get-Command python -All | Select-Object Source
```

## 4. Verificar

```powershell
python --version
```

En un proyecto de planificación:

```powershell
python scripts/backlog.py verificar
```

## Notas

- En macOS o Linux, si solo existe `python3`, cambia el comando de los hooks en `.claude/settings.json`.
- Con Python de Laragon, al cambiar de versión cambia la carpeta y hay que actualizar el PATH.
