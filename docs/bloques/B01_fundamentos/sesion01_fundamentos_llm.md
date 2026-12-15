---
sesion: "01"
bloque: "B01"
titulo: "Qué es un LLM: evolución, tokens y contexto"
fecha_prevista: "2027-04-07"
fecha_real: ""
duracion: "120 min"
ra: ["5071/RA3", "5071/RA1"]
ce: []
tipo: "presencial"
estado: "borrador"
notebook: "docs/bloques/B01_fundamentos/sesion01_fundamentos_llm.ipynb"
---

# Sesión 01 · Qué es un LLM: evolución, tokens y contexto

## Objetivos

Al finalizar la sesión, el alumnado será capaz de:

- Diferenciar un modelo de lenguaje, un modelo fundacional y un LLM.
- Explicar la evolución n-gramas → RNN → Transformer → LLM.
- Interpretar qué es un token y cómo se relaciona con el texto.
- Explicar la ventana de contexto y sus implicaciones prácticas.
- Relacionar tokens, contexto y coste de inferencia.

## Relación curricular

- **Módulo principal:** 5071 — Modelos de Inteligencia Artificial.
- **RA principal:** RA3 — procesamiento del lenguaje natural, aplicaciones, potencial y limitaciones.
- **RA contextual:** RA1 — caracterización y eficiencia operativa.
- **Módulo coordinado:** 5073 PIA, como preparación para el desarrollo de aplicaciones.

## Contenidos

### Conceptos

- Modelos de lenguaje y predicción del siguiente token.
- N-gramas, redes recurrentes y limitaciones de memoria/secuencialidad.
- Transformer y escalado: datos, parámetros y computación.
- Tokenización, vocabulario, tokens especiales y tokens de control.
- Ventana de contexto, entrada, salida y conversación.
- Inferencia, latencia y coste.

### Procedimientos

- Tokenizar textos en español y código.
- Comparar distintas segmentaciones.
- Estimar si un documento cabe en un contexto dado.
- Diseñar una petición que separe instrucciones y datos.

## Temporalización — 120 minutos

| Fase | Duración | Actividad |
|---|---:|---|
| Apertura | 10 min | ¿Cómo puede completar texto una máquina? Activación de ideas previas. |
| Desarrollo | 35 min | Línea temporal y modelo mental de un LLM. |
| Demostración | 15 min | Tokenización de frases, emojis y código. |
| Práctica guiada | 40 min | Notebook: tokens, conteo y ventana de contexto. |
| Cierre y evaluación | 20 min | Ticket de salida y puesta en común. |

## Actividades

1. **Mapa de evolución:** ordenar n-gramas, RNN, atención y Transformer.
2. **Laboratorio de tokens:** comparar cómo se tokenizan español, inglés y código.
3. **Caso profesional:** estimar si un manual cabe en una petición y proponer una división.

## Práctica y notebook

- [Notebook de la sesión](sesion01_fundamentos_llm.ipynb)
- El cuaderno usa una tokenización aproximada local y no necesita claves API.
- Entregable: respuestas del cuaderno y una breve explicación de la estrategia de contexto.

## Materiales y recursos

- `curriculo.yml` y [programación del bloque](../../programacion.md).
- Documentación de tokenizadores, que se concretará en la versión técnica del notebook.
- Python 3.11+.

## Evaluación

- Identifica correctamente la función de un modelo de lenguaje.
- Explica la diferencia entre palabra, token y carácter.
- Razona una limitación de la ventana de contexto.
- Completa el notebook y justifica sus resultados.

## Atención a la diversidad

- Versión guiada con ejemplos de frases cortas.
- Tabla de vocabulario para quien necesite apoyo.
- Ampliación: comparar tokenización de texto natural y código.

## Seguridad, privacidad y costes

En esta sesión no se envían datos a servicios externos. Se introduce el principio de no incluir información personal o confidencial en una API sin autorización.

## Preguntas frecuentes (FAQ)

??? question "¿Qué predice un modelo de lenguaje?"
    Predice una distribución de probabilidad sobre el siguiente token, condicionado por los tokens anteriores. La respuesta completa se genera repitiendo ese proceso.

??? question "¿Qué es un token?"
    Es una unidad de texto que utiliza el modelo. Puede ser una palabra completa, una parte de palabra, un signo o un fragmento de código; no coincide necesariamente con una palabra humana.

??? question "¿Qué es la ventana de contexto?"
    Es la cantidad máxima de tokens que el modelo puede procesar conjuntamente en una petición, incluyendo instrucciones, contexto, historial y, según el proveedor, la respuesta.

??? question "¿Por qué un texto en español puede consumir más tokens que el mismo texto en inglés?"
    Depende del vocabulario y del tokenizador utilizado. La segmentación no asigna necesariamente un token a cada palabra y puede variar entre idiomas y modelos.

??? question "¿Un LLM comprende el texto como una persona?"
    Produce representaciones y predicciones muy sofisticadas, pero no debe asumirse comprensión humana, intención propia ni conocimiento garantizado de la realidad.
