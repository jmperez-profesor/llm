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

- Diagrama Mermaid de la arquitectura incluido en la ficha ampliada de la sesión.
- NumPy.
- Lectura técnica: *Attention Is All You Need*, que se registrará en `FUENTES.md` antes de publicar la versión final.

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
