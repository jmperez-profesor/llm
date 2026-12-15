---
sesion: "04"
bloque: "B01"
titulo: "Prompt engineering"
fecha_prevista: "2027-04-19"
fecha_real: ""
duracion: "120 min"
ra: ["5071/RA3", "5071/RA2", "5073/RA2"]
ce: []
tipo: "presencial"
estado: "borrador"
notebook: "docs/bloques/B01_fundamentos/sesion04_prompting.ipynb"
---

# Sesión 04 · Prompt engineering

## Objetivos

- Diseñar instrucciones claras, delimitadas y verificables.
- Aplicar zero-shot, few-shot, roles y mensajes de sistema.
- Separar instrucciones, contexto, datos y formato de salida.
- Pedir salidas estructuradas y validarlas en Python.
- Comparar variantes de un prompt con un pequeño conjunto de pruebas.
- Reconocer que un prompt no sustituye a la validación ni a la evaluación.

## Relación curricular

- **MIA RA3:** aplicaciones y limitaciones del PLN.
- **MIA RA2:** uso de modelos para resolver tareas.
- **PIA RA2:** desarrollo de aplicaciones que integran un modelo.

## Contenidos

- Anatomía de un prompt.
- Instrucciones, contexto, ejemplos y restricciones.
- Zero-shot y few-shot.
- Descomposición de tareas y plantillas.
- Salidas estructuradas, JSON y esquemas.
- Evaluación de prompts con casos de prueba.
- Inyección de instrucciones y límites de los mensajes de sistema.
- Razonamiento verificable: pedir resultados, criterios y evidencias sin exigir la exposición de razonamiento privado.

## Temporalización — 120 minutos

| Fase | Duración | Actividad |
|---|---:|---|
| Apertura | 10 min | Comparar una instrucción ambigua y una especificación de tarea. |
| Desarrollo | 30 min | Patrones de prompting y errores habituales. |
| Demostración | 20 min | Prompt libre frente a salida estructurada validada. |
| Práctica guiada | 45 min | Notebook: clasificador y evaluador de prompts. |
| Cierre y evaluación | 15 min | Revisión de casos límite y ticket de salida. |

## Actividades

1. Reescribir un prompt ambiguo usando contexto, restricciones y formato.
2. Añadir ejemplos representativos y analizar cuándo ayudan.
3. Diseñar cinco casos de prueba, incluidos dos casos adversariales.
4. Validar una respuesta JSON antes de usarla en una aplicación.

## Práctica y notebook

- [Notebook de la sesión](sesion04_prompting.ipynb)
- El notebook funciona en modo simulado y puede conectarse a una API autorizada.
- Entregable: plantilla de prompt, conjunto de pruebas y tabla de resultados.

## Evaluación

- Produce instrucciones no ambiguas.
- Separa datos no confiables de instrucciones.
- Utiliza un formato de salida validable.
- Evalúa más de un caso y documenta fallos.

## Seguridad y robustez

Un mensaje de sistema no es una frontera de seguridad suficiente. Los datos recuperados, ficheros y mensajes de usuario deben tratarse como entradas potencialmente no confiables. Las acciones sensibles requieren validación determinista y, cuando proceda, confirmación humana.

## Preguntas frecuentes (FAQ)

??? question "¿Qué es zero-shot prompting?"
    Es solicitar una tarea sin proporcionar ejemplos explícitos en el prompt. La instrucción debe describir suficientemente la tarea y el formato esperado.

??? question "¿Cuándo usarías few-shot prompting?"
    Cuando unos pocos ejemplos ayudan a fijar el formato, el estilo o el criterio de clasificación. Los ejemplos deben ser representativos y no introducir contradicciones.

??? question "¿Qué debe contener un buen prompt?"
    Como mínimo, objetivo, contexto necesario, datos claramente delimitados, restricciones y formato esperado. En tareas evaluables conviene añadir criterios y casos de prueba.

??? question "¿Puede el prompt garantizar que el modelo siempre responda bien?"
    No. Puede mejorar la probabilidad de una respuesta útil, pero hay que validar entradas y salidas, probar casos límite y definir qué hacer ante incertidumbre o error.

??? question "¿Es seguro confiar en el mensaje de sistema?"
    No por sí solo. Es una instrucción de alto nivel, pero no sustituye a controles de aplicación, permisos, validación de datos ni confirmación humana para acciones sensibles.
