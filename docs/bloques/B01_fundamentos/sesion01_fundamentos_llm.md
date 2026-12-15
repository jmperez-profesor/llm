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

## Apuntes

### 1. Un modelo de lenguaje predice continuaciones

Un modelo de lenguaje asigna probabilidades a secuencias. En generación autoregresiva estima el siguiente token a partir del prefijo disponible:

\[P(x_1,\ldots,x_n)=\prod_{t=1}^{n}P(x_t\mid x_1,\ldots,x_{t-1})\]

El modelo no consulta una base de datos de frases para copiar la respuesta: calcula una distribución y selecciona tokens sucesivos. La selección puede ser determinista o estocástica. Que una continuación sea probable no garantiza que sea cierta, útil o adecuada.

### 2. Del recuento local al Transformer

| Etapa | Idea | Ventaja | Límite didáctico importante |
|---|---|---|---|
| N-gramas | Estimar el siguiente elemento a partir de los últimos *n−1* | Sencillos, rápidos y explicables | Contexto corto; combinaciones no observadas reciben poca probabilidad |
| RNN/LSTM | Mantener un estado que se actualiza al recorrer la secuencia | Modelan orden y contexto secuencial | El cálculo es secuencial; las dependencias largas y el entrenamiento son difíciles |
| Transformer | Relacionar posiciones mediante atención | Entrena paralelizando posiciones y modela dependencias flexibles | La atención completa tiene coste cuadrático respecto a la longitud; requiere muchos datos y cómputo |
| LLM | Escalar un modelo de lenguaje y adaptarlo para interacción/instrucciones | Amplia capacidad de transferencia y generación | Puede alucinar, sesgarse y variar; exige evaluación y controles externos |

El Transformer no equivale por sí solo a «inteligencia general». El resultado también depende de datos, objetivo de entrenamiento, arquitectura, tamaño, ajuste posterior, herramientas y evaluación.

### 3. Tokenización: texto visible y unidades del modelo

Un token es una entrada del vocabulario aprendido por el tokenizador. Puede corresponder a una palabra frecuente, una subcadena, puntuación, un espacio, un símbolo o una unidad de código. El texto se convierte a identificadores enteros; una capa de embeddings los transforma después en vectores.

```text
texto UTF-8 → tokenizador → [id₁, id₂, …, idₙ] → embeddings → red neuronal
```

Los tokenizadores suelen equilibrar vocabulario y longitud mediante subpalabras (por ejemplo, BPE o SentencePiece). El diseño concreto depende del modelo. Por eso `len(texto.split())` cuenta palabras aproximadas, **no** tokens. Emojis, nombres propios, errores ortográficos, español y código pueden fragmentarse de maneras poco intuitivas.

### 4. Ventana de contexto y presupuesto

La ventana de contexto es el máximo de tokens que el modelo puede atender en una llamada o secuencia. El presupuesto utilizable se reparte entre instrucciones, historial, documentos recuperados y salida reservada. En chats con herramientas se añaden mensajes y resultados de herramientas. Los límites y reglas de conteo varían por modelo/proveedor: siempre se consulta la ficha vigente y se mide con el tokenizador pertinente.

Una ventana grande no significa memoria persistente ni atención perfecta a cada dato. El sistema puede perder detalles, dar más peso a ciertas posiciones o no recuperar con precisión información enterrada. RAG y resúmenes gestionan el contexto, no lo amplían mágicamente.

### 5. Coste y eficiencia

El coste de una llamada hospedada suele depender de tokens de entrada y salida, modelo y condiciones del proveedor; también importan latencia, caché, reintentos y herramientas. En local aparecen otros costes: GPU/CPU, memoria, energía, operación y mantenimiento. Para comparar alternativas, medir una tarea representativa y registrar calidad además de coste.

## Ejemplo resuelto · ¿Cabe el manual en el prompt?

Una petición dispone de 8.000 tokens; se reservan 1.200 para instrucciones e historial y 1.000 para la respuesta. El espacio máximo teórico para documentos es `8.000 − 1.200 − 1.000 = 5.800` tokens. En producción se deja margen para mensajes de control, formato y variación del conteo. Si el manual supera ese presupuesto, se recuperan fragmentos relevantes o se resume con evaluación; no se trunca a ciegas.

## Ejercicios

1. **Conceptual:** explica por qué un modelo de n-gramas tiene un problema con una frase nueva aunque sus palabras sean conocidas.
2. **Comparación:** completa la tabla de n-gramas, RNN y Transformer con una tarea donde cada enfoque sea útil o insuficiente.
3. **Tokens:** en el notebook compara palabras, caracteres y estimación didáctica para `¿Re-leeremos el archivo README.md? 🚀`. Explica por qué la estimación no representa a un proveedor.
4. **Presupuesto:** tienes un límite de 16.000 tokens, con 900 instrucciones, 3.600 historial y salida reservada de 1.500. Calcula el presupuesto documental; propone margen operativo del 10 % del límite.
5. **Decisión profesional:** elige entre enviar un documento completo, dividirlo o recuperar fragmentos para una consulta sobre una cláusula específica. Justifica por relevancia, coste y riesgo de omisión.

### Soluciones orientativas

1. El modelo solo combina ventanas de longitud limitada y puede asignar probabilidad nula o muy baja a una secuencia no vista; suavizado ayuda, pero no crea una representación general del significado.
2. No hay un ganador universal. N-gramas sirven como baseline interpretable; RNN modela secuencia pero ejecuta pasos encadenados; Transformer permite atención paralela en entrenamiento y dependencias flexibles, a coste computacional.
3. `split()` cuenta fragmentos separados por espacio, no tokens de un vocabulario subword; signos, emoji y código pueden dividirse distinto según tokenizador.
4. Presupuesto documental bruto: 10.000 tokens. Margen: 1.600. Presupuesto recomendado: 8.400 tokens.
5. Para una cláusula concreta, recuperación de fragmentos con metadatos y referencia a origen suele reducir coste y ruido; debe comprobarse que la recuperación no omitió la cláusula relevante.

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
- Documentación oficial del tokenizador del modelo elegido; enlace versionado en `FUENTES.md`.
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

??? question "¿Una ventana de contexto de un millón de tokens equivale a memoria fiable?"
    No. Es un límite de entrada/procesamiento anunciado para una configuración concreta, no una garantía de que toda la información se use correctamente. Deben probarse recuperación, posición de la evidencia, calidad y coste.

??? question "¿Por qué no puedo contar tokens con `split()`?"
    Porque `split()` separa por espacios; el tokenizador del modelo usa un vocabulario y reglas de segmentación propias. La cifra sirve como aproximación pedagógica, no para estimar costes reales.
