---
sesion: "02"
bloque: "B01"
titulo: "El Transformer por dentro"
fecha_prevista: "2027-04-12"
fecha_real: ""
duracion: "120 min"
ra: ["5071/RA3"]
ce: []
tipo: "presencial"
estado: "borrador"
notebook: "docs/bloques/B01_fundamentos/sesion02_transformer.ipynb"
---

# Sesión 02 · El Transformer por dentro

## Objetivos

- Explicar la intuición de la atención mediante consultas, claves y valores.
- Describir el flujo básico de un bloque Transformer.
- Diferenciar encoder-only, decoder-only y encoder-decoder.
- Comparar BERT, GPT y modelos seq2seq sin confundir arquitectura y producto.
- Identificar por qué la atención permite procesar secuencias en paralelo durante el entrenamiento.

## Relación curricular

- **Módulo:** 5071 MIA.
- **RA:** RA3 — procesamiento del lenguaje natural y sus limitaciones.
- **Conexión práctica:** 5073 PIA RA2, uso de modelos en aplicaciones.

## Contenidos

- Embeddings de entrada y codificación posicional.
- Matrices Q, K y V.
- Atención escalada y máscara causal.
- Atención multi-cabeza.
- MLP, conexiones residuales y normalización.
- Encoder, decoder y variantes de Transformer.
- BERT, GPT y modelos encoder-decoder.

## Apuntes

### 1. De identificadores a representaciones contextuales

El texto se tokeniza y cada identificador se transforma en un vector aprendido (*embedding*). Se añade información posicional para que el modelo pueda distinguir el orden: sin ella, una operación de atención no sabría si «perro muerde persona» y «persona muerde perro» permutan los mismos elementos.

En un Transformer encoder, las posiciones pueden atender bidireccionalmente a la secuencia. En un decoder causal, una máscara impide mirar tokens futuros. Los modelos encoder-decoder combinan un encoder de entrada con un decoder que genera atendiendo también a la representación codificada.

### 2. Atención escalada

Para una secuencia representada por una matriz \(X\), se obtienen proyecciones aprendidas:

\[Q=XW_Q,\quad K=XW_K,\quad V=XW_V\]

La atención calcula compatibilidad entre consultas y claves, escala por la dimensión y normaliza con softmax:

\[\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V\]

`M` puede ser una máscara. En atención causal, las posiciones futuras reciben una puntuación muy negativa antes de softmax. La escala evita que productos punto grandes saturen la distribución. El resultado es una combinación ponderada de valores; no es una explicación semántica literal de lo que «piensa» cada cabeza.

```mermaid
flowchart LR
  X[Tokens + posición] --> QKV[Proyecciones Q, K, V]
  QKV --> S[Q Kᵀ / √dₖ]
  M[Mascara opcional] --> S
  S --> P[Softmax: pesos]
  QKV --> V[Valores V]
  P --> O[Combinación ponderada]
  V --> O
  O --> F[MLP + residual + normalización]
```

### 3. Multi-head y bloque Transformer

Cada cabeza usa proyecciones distintas y opera en subespacios; sus resultados se concatenan y proyectan. No se asigna de antemano una cabeza a «gramática» o «entidades»: esa es una interpretación simplificada que requiere análisis empírico.

Un bloque típico combina atención, conexión residual y normalización, seguido de una red feed-forward por posición y otra conexión residual. Hay variaciones de orden y normalización entre arquitecturas. Se apilan bloques para producir representaciones contextualizadas.

### 4. Encoder, decoder y modelos conocidos

| Familia | Atención típica | Objetivo/uso frecuente | Ejemplo conocido |
|---|---|---|---|
| Encoder-only | Bidireccional | Representar texto, clasificación, extracción | BERT |
| Decoder-only | Causal | Continuar y generar texto | GPT y muchas familias conversacionales |
| Encoder-decoder | Encoder bidireccional + decoder causal | Transformar entrada en salida | T5, BART |

Son tendencias de diseño, no fronteras absolutas de capacidad. Nombre comercial, arquitectura y política de acceso son conceptos distintos. Los modelos actuales pueden ser multimodales o utilizar componentes que no se describen con una única etiqueta simple.

### 5. Paralelización y coste

Durante el entrenamiento de un Transformer, se pueden calcular muchas posiciones en paralelo, a diferencia del estado recurrente paso a paso. La generación autoregresiva de una respuesta, en cambio, sigue produciendo tokens secuencialmente (con optimizaciones como caché KV). La atención densa sobre longitud \(n\) tiene coste de memoria/cálculo que crece aproximadamente como \(n^2\), lo que motiva atención eficiente, ventanas locales y otras variantes.

## Ejemplo resuelto · máscara causal

Para tres posiciones, la matriz de puntuaciones tiene una fila por consulta y columna por clave. La posición 1 solo puede atender a la 1; la posición 2 a 1 y 2; la posición 3 a las tres. La máscara conserva la diagonal y el triángulo inferior, y bloquea el superior. Después de softmax, los pesos bloqueados son cero (en cómputo ideal).

## Ejercicios

1. Dibuja el flujo texto → token ids → embeddings → bloques → logits → selección del siguiente token.
2. Calcula manualmente `QKᵀ` para Q=[[1,0],[0,1]] y K=[[1,0],[0,1]], y explica el efecto de dividir por √2 antes de softmax.
3. En el notebook, compara atención sin máscara y causal. Explica las filas y qué información está disponible.
4. Selecciona encoder, decoder o encoder-decoder para clasificación de sentimiento, generación de texto y traducción; justifica.
5. **Reto:** con una secuencia de longitud 4, escribe la máscara causal (1 permitido, 0 bloqueado) y cuenta cuántas conexiones se bloquean.

### Soluciones orientativas

1. Los logits son puntuaciones para el próximo token; la estrategia de decodificación transforma esas puntuaciones en una selección. La salida se añade al contexto y se repite.
2. `QKᵀ` es la identidad. La escala divide cada puntuación por √2, reduciendo su magnitud antes del softmax; normalmente hace la distribución menos extrema.
3. Con máscara causal, cada fila no asigna masa a columnas futuras. La última posición puede atender a todo el prefijo.
4. Sentimiento: encoder es una elección habitual; generación: decoder; traducción: encoder-decoder. Hay implementaciones alternativas y la tarea/datos mandan.
5. Máscara triangular inferior de 4×4; se permiten 10 conexiones y se bloquean 6.

## Temporalización — 120 minutos

| Fase | Duración | Actividad |
|---|---:|---|
| Apertura | 10 min | Recuperación de tokens y predicción del siguiente token. |
| Desarrollo | 40 min | Diagrama paso a paso del bloque Transformer. |
| Demostración | 20 min | Cálculo de atención con vectores pequeños. |
| Práctica guiada | 35 min | Notebook de QKV y máscara causal. |
| Cierre y evaluación | 15 min | Comparativa BERT/GPT y preguntas de salida. |

## Actividades

1. **Atención como relevancia:** construir manualmente una matriz de similitud pequeña.
2. **Máscara causal:** comprobar por qué un modelo generativo no debe mirar tokens futuros.
3. **Clasificación de arquitecturas:** asignar tareas a encoder-only, decoder-only y encoder-decoder.

## Práctica y notebook

- [Notebook de la sesión](sesion02_transformer.ipynb)
- La primera parte implementa atención con NumPy, sin entrenar un modelo real.
- Entregable: interpretación de una matriz de atención y comparación de arquitecturas.

## Materiales y recursos

- Diagrama Mermaid de atención incluido arriba.
- NumPy.
- Lectura técnica: *Attention Is All You Need* (Vaswani et al., 2017), registrada en `FUENTES.md`.

## Evaluación

- Explica el papel de Q, K y V.
- Interpreta el efecto de una máscara causal.
- Diferencia BERT y GPT por su arquitectura y uso habitual.
- Relaciona paralelización y atención con el entrenamiento de Transformers.

## Atención a la diversidad

- Analogía verbal de consulta, clave y valor antes de la formulación matricial.
- Código inicial parcialmente completado.
- Ampliación: variar la temperatura de la atención o visualizar varias cabezas simuladas.

## Preguntas frecuentes (FAQ)

??? question "¿Qué significa QKV en la atención?"
    Query, Key y Value son tres proyecciones de las representaciones. Las consultas se comparan con las claves para obtener pesos, que se aplican a los valores.

??? question "¿Por qué se utiliza una máscara causal en GPT?"
    Para impedir que cada posición consulte tokens futuros durante el entrenamiento o la generación. Así se mantiene la tarea de predecir el siguiente token.

??? question "¿Qué diferencia hay entre BERT y GPT?"
    BERT utiliza principalmente una arquitectura encoder y se adapta bien a comprender o clasificar texto. GPT utiliza un decoder causal y está orientado a generar continuaciones token a token.

??? question "¿Qué aporta la atención multi-cabeza?"
    Permite que distintas cabezas aprendan relaciones diferentes entre posiciones, por ejemplo dependencias sintácticas, referencias o patrones locales y globales.

??? question "¿Un Transformer es necesariamente un LLM?"
    No. Transformer es una arquitectura. Un LLM es un modelo de lenguaje de gran escala, que puede utilizar una variante Transformer, pero no todo Transformer es un LLM.

??? question "¿Qué hace la división por √dₖ?"
    Escala los productos punto para evitar puntuaciones de magnitud excesiva que podrían saturar softmax y producir gradientes poco útiles.

??? question "¿Las cabezas de atención tienen funciones humanas fijas?"
    No. Algunas cabezas pueden mostrar patrones interpretables, pero no se debe asignarles una función semántica universal sin análisis y evidencia.

??? question "¿La generación de un Transformer es paralela?"
    El entrenamiento puede procesar posiciones en paralelo; la generación autoregresiva produce normalmente el siguiente token después del anterior, aunque usa optimizaciones para acelerar el proceso.
