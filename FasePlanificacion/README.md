# Harnes Planifiacción

## Vista general

La sesión principal actúa como **leader**: te entrevista y lanza al Documentador como subagente. La revisión sigue en sesión nueva que abres tú (por independencia); el leader te da la instrucción lista para pegar. Máximo 2 rondas de corrección por historia antes de consultarte.

```
CADA SESIÓN (Documentador)
├── Arranque: lee backlog.json + progress/current.md → te dice dónde vas y qué sigue
│
├── A. Capability      cuestionario → docs/00_capabilities.md, 04_, 05_
├── B. Épicas          desglose     → docs/epics/EPIC-NNN-*/00-EPIC-NNN.md
├── C. Historias       una por archivo → 01-US-NNN-*.md  (Borrador → En refinamiento)
│
├── D. Revisión DoR    SESIÓN NUEVA, Revisor → "Lista para desarrollo" o "En refinamiento"
│        ▲                                   │
│        └──── hallazgos como OBS ◄──────────┘   (bucle C ↔ D hasta que quede lista)
│
├── E. Cierre de épica → confirmas → apruebas el orden → entregas/ENT-NNN-*.md
│                                      → SESIÓN NUEVA: Revisor valida la entrega (E1–E6)
│
├── Cierre: OBS de lo abierto → backlog.json al día → history.md → current.md vaciado → commit
│
└──▶ Tú copias la ENT al harness de implementación (otro repo)
        │
        ▼
     F. Retorno: pegas su informe → estados, criterios y OBS actualizados
        └── si hay ambigüedad: la historia vuelve a "En refinamiento" → C/D → nueva ENT
```

## Fase por fase

| Fase | Quién | Qué ocurre | Sale con |
|---|---|---|---|
| **Arranque** | Documentador | Lee `backlog.json` y `progress/current.md`. Te dice en qué fase vas, qué sigue y qué bloquea; si hay sesión en curso, la retoma. Lee `docs/` antes de escribir y actualiza, no regenera. | Contexto cargado |
| **A. Capability** | Documentador | Te entrevista con preguntas de una línea con opciones, máximo 3 por ronda. Tras cada ronda anota en `current.md` lo confirmado y lo pendiente, antes de redactar. | Capacidades, roles, reglas globales e integraciones. Lo que no sabes queda como `OBS`. |
| **B. Épicas** | Documentador | Desglosa en módulos lógicos. Cada épica lleva su tabla de historias. | `00-EPIC-NNN.md` |
| **C. Historias** | Documentador | Una historia por archivo, con contexto heredado, alcance, reglas, datos y criterios `CA-NN` en Dado/Cuando/Entonces. Al cerrar la pasada registra como `OBS` lo débil o ambiguo. | Historias en `En refinamiento` |
| **D. Revisión DoR** | Revisor | En sesión distinta, lee solo los documentos. Evalúa D1 a D7, incluida la prueba del desarrollador ciego. Registra hallazgos como `OBS` y concede o no `Lista para desarrollo`. | Veredicto y estado de la historia |
| **E. Cierre y entrega** | Documentador y Revisor | Con las historias listas, sin `OBS` bloqueantes y tu confirmación, propone el orden con el motivo de cada lugar. Tú lo apruebas. Genera la `ENT` y marca las historias como `Entregada`. Luego el Revisor valida la entrega. | `entregas/ENT-NNN-*.md` |
| **Implementación** | Tú | Das la `ENT` al otro harness: «Implementa las historias de este documento en el orden indicado». | Informe de retorno |
| **F. Retorno** | Documentador | Pegas el informe y dices «registra el retorno de ENT-NNN». Actualiza estados y criterios. Las dudas pasan a `OBS` con origen `Desarrollo`. Un supuesto del implementador no cambia un requisito hasta que lo confirmes. | Estados al día |

**Ciclo de estados de una historia:** `Borrador` → `En refinamiento` → `Lista para desarrollo` → `Entregada` → `En desarrollo` → `Implementada` → `Validada`. Solo el Revisor concede `Lista para desarrollo`. Solo tú confirmas `Validada`.

## Backlog

```
backlog.json
├── posicion        fase, foco, paso_siguiente, esperando_a
├── epicas          ┐
├── historias       ├ espejo del Estado escrito en cada archivo
├── entregas        ┘
├── observaciones   OBS (dueño)
└── tareas          FUT: tareas internas y deuda (dueño)
```

Pregunta «¿dónde vamos?» o «¿qué hay pendiente?» y la respuesta sale de este archivo. No contiene requisitos: esos siguen en `docs/`.

```
python scripts/backlog.py
├── resumen      dónde vas, qué bloquea, qué falta
├── ver <ID>     un ítem y lo que lo referencia
└── verificar    compara el backlog con los archivos
```

Requiere Python 3.8 o superior. El harness lo comprueba al iniciar y, si falta, pide instalarlo.

## Aprendizajes y comandos propios

```
aprendizajes.md                 errores, causa y regla para no repetirlos
├── fallos de herramientas      los anota el hook .claude/hooks/aprendizajes.py
├── rechazos del Revisor        los registra el leader
└── correcciones tuyas          las registra el leader
```

- Las reglas se muestran al iniciar cada sesión. Si un error se repite, el leader te propone un control más fuerte.
- Si pides lo mismo más de una vez en el día, el leader te propone guardarlo como comando (`/<nombre>`). Solo lo crea si confirmas.
- El hook guarda tus peticiones del día, recortadas, en `progress/.registro-dia.jsonl`: es local y no se versiona. Oculta contraseñas y tokens evidentes, no todos.

## Qué decides tú

- Aprobar cada fase antes de pasar a la siguiente.
- Confirmar que la épica está lista.
- Aprobar el orden de implementación.
- Abrir la sesión nueva para las revisiones.
- Responder las preguntas de la entrevista (un subagente no puede preguntarte; las hace el leader).
- Copiar la entrega y pegar el retorno.
- Confirmar `Validada`.
- Confirmar cada commit.
- Aceptar o rechazar cada comando propio que te proponga.

## Cambios después de la entrega

Si cambia una historia ya entregada:
1. Se anota en su Registro de cambios y vuelve a `En refinamiento`.
2. Pasa otra vez por la revisión DoR.
3. Se genera una `ENT` nueva y la anterior queda `Reemplazada`.

## Críticas

0. **El script detecta, no obliga.** `verificar` solo corre si el agente sigue la instrucción, y no puede saber si `paso_siguiente` está al día. El backlog crece, porque los ítems cerrados no se borran; para consultarlo están `resumen` y `ver`.
1. **El ciclo tiene dos pasos manuales:** copiar la entrega y pegar el retorno. [Inferencia] Si omites el retorno, los estados de la planificación se desactualizan sin que nada lo avise.
2. **Las puertas son instrucciones, no mecanismos.** La independencia del Revisor depende de que abras una sesión nueva. [Inferencia] Si lo haces en la misma sesión que redactó, pierdes buena parte del valor de esa revisión.
3. **No hay camino corto.** Un cambio pequeño en una historia pasa por revisión DoR y por una `ENT` nueva. Si en la práctica te resulta pesado, conviene definir un flujo ligero para cambios menores.
4. **El contrato con el implementador vive solo en la entrega.** Como no tocamos el BOOTSTRAP de desarrollo, que lo siga depende de que ese harness lea las instrucciones y el formato de retorno. Pruébalo primero con una entrega pequeña.
5. **Los aprendizajes recuerdan, no impiden.** El hook asegura el registro del fallo; escribir una buena regla y cumplirla depende del agente.
