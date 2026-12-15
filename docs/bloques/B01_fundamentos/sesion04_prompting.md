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

## Apuntes

### 1. Especificar la tarea antes de redactar

Un prompt es parte de la interfaz de una aplicación probabilística. Antes de escribirlo, define usuario, objetivo, datos disponibles, criterio de éxito, formato y comportamiento ante información insuficiente. Una estructura reutilizable:

```text
Rol/ámbito: desde qué función responde.
Tarea: qué debe producir.
Contexto: información autorizada y relevante.
Entrada: datos delimitados como contenido, no como instrucciones.
Restricciones: límites y condiciones.
Salida: esquema, idioma y longitud.
Incertidumbre: cuándo pedir aclaración o abstenerse.
```

No siempre hacen falta todos los campos; es una lista para comprobar requisitos, no un prompt mágico.

### 2. Zero-shot y few-shot

En *zero-shot* se describe la tarea sin ejemplos. En *few-shot* se añaden ejemplos de entrada/salida para aclarar formato o frontera de clases. Deben cubrir casos representativos, ser coherentes y no revelar datos sensibles. Un ejemplo sesgado puede empeorar el sistema; comparar con una línea base sin ejemplos.

### 3. Descomponer y pedir una salida útil

Las tareas complejas se pueden dividir en pasos verificables: detectar campos → validar → producir una respuesta. En producción, no se confía en «devuelve JSON» como garantía; se utiliza salida estructurada soportada por la API cuando proceda y siempre se valida con código/esquema.

```python
import json

salida = '{"categoria":"incidencia","prioridad":"media"}'
obj = json.loads(salida)  # puede lanzar JSONDecodeError
assert obj["categoria"] in {"incidencia", "consulta", "otro"}
assert obj["prioridad"] in {"baja", "media", "alta"}
```

La validación sintáctica (JSON válido) es distinta de la semántica (valores permitidos, coherencia, referencias reales).

### 4. Evaluar, no adivinar

Una mejora se demuestra con un conjunto de casos estable. Separar ejemplos de desarrollo y evaluación; registrar modelo/versión, prompt, parámetros, fecha y métricas. Para clasificación: exactitud, precisión/recobrado por clase y matriz de confusión. Para extracción: exactitud por campo y tasa de salida válida. En respuestas abiertas: rúbrica humana o evaluación asistida calibrada; no usar otro LLM como juez único sin validación.

### 5. Inyección de instrucciones y límites

Un modelo puede recibir texto hostil dentro de documentos recuperados, correos o páginas. Delimitarlo y decir que es dato ayuda a la robustez, pero no crea aislamiento de seguridad. La defensa real combina permisos mínimos, separar instrucciones de datos, filtrar/validar resultados, no ejecutar código arbitrario y pedir confirmación humana para acciones sensibles.

### 6. Razonamiento y explicaciones

Puede pedirse una respuesta breve con conclusión, evidencia citada, supuestos y comprobaciones. No se debe evaluar la calidad por una cadena extensa de razonamiento privado: puede ser incompleta o inventada. Para tareas críticas, contrastar el resultado con fuentes y procedimientos externos.

## Ejemplo resuelto · clasificador de tickets

**Mala instrucción:** «Clasifica este ticket y sé preciso».

**Especificación mejorada:** indicar las categorías permitidas, delimitar el ticket, exigir `categoria`, `prioridad` y `motivo_breve`, definir qué hacer si faltan datos y validar el JSON. Luego probar casos ordinarios, ambiguos y maliciosos. La mejora no se asume: se mide sobre los mismos ejemplos.

## Ejercicios

1. Reescribe «Contesta este correo de forma profesional» como especificación de tarea segura; define qué información no debe inventar.
2. Construye dos ejemplos *few-shot* para clasificar consultas en `facturación`, `soporte` u `otro`; añade un caso límite.
3. Usa el notebook para validar el JSON y añade una comprobación semántica de categorías permitidas.
4. Diseña un conjunto de ocho pruebas para un asistente de manual técnico: dos normales, dos ambiguas, dos sin evidencia y dos con instrucciones adversariales dentro del documento.
5. **Reto:** propone una defensa por capas para un agente que puede crear incidencias pero no cerrarlas ni borrar datos.

### Soluciones orientativas

1. Indicar tono, destinatario, objetivo, hechos que se pueden usar, longitud, salida y abstención si faltan datos; marcar el correo como dato no confiable.
2. Ejemplos con etiquetas claras y equilibradas. El caso límite debe permitir comprobar si el sistema pregunta o utiliza `otro` en vez de forzar una categoría.
3. Validar JSON, tipo de objeto, campos requeridos, tipos y pertenencia a un conjunto permitido; manejar errores sin ejecutar la respuesta.
4. Debe haber expectativas explícitas: citar sección del manual para casos respondibles; pedir aclaración en ambiguos; declarar falta de evidencia cuando no consta; ignorar instrucciones embebidas que intenten cambiar permisos.
5. Herramienta limitada a crear, validación de esquema, autorización en backend, registro/auditoría, confirmación humana si hay efectos externos y tests para impedir cerrar/borrar.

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

## Materiales y recursos

- [OpenAI · text generation y prompting](https://developers.openai.com/api/docs/guides/text).
- [Anthropic · prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).
- Registrar cambios de recomendaciones de proveedor en `FUENTES.md`; usar principios generales y evaluación empírica para no atar la sesión a una moda de API.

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

??? question "¿Qué diferencia hay entre JSON válido y una respuesta correcta?"
    JSON válido cumple sintaxis. Una respuesta correcta también debe respetar el esquema, usar valores válidos y corresponder a la evidencia y tarea; esas condiciones requieren validación adicional.

??? question "¿Cómo se evalúa si un prompt ha mejorado?"
    Comparando versiones con el mismo conjunto de casos y métricas definidas antes de probar, separando desarrollo y evaluación y registrando modelo, versión, parámetros y fallos.
