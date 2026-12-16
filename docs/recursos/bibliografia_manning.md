# Revisión de libros Manning para el bloque LLM

> **Revisión del catálogo:** 16 de diciembre de 2026. Estados editoriales y fechas estimadas pueden cambiar; revisar las fichas antes de preparar las clases de abril-mayo de 2027.

## Conclusión ejecutiva

No recomiendo adoptar un único libro para las 14 sesiones. La combinación que mejor encaja es:

1. **Fundamentos:** *Build a Large Language Model (From Scratch)*, Sebastian Raschka.
2. **Aplicaciones y decisiones de diseño:** *Generative AI in Action*, Amit Bahree, complementado con documentación actual.
3. **RAG:** *Retrieval Augmented Generation, The Foundational Ideas*, Ben Auffarth, para el docente y profundización; *Build an Advanced RAG Application (From Scratch)*, Hamza Farooq, como candidato práctico si la edición queda disponible antes del bloque.
4. **Adaptación:** *LLM Customization and Fine-Tuning*, Amit Bahree y Weehyong Tok; verificar edición final y hardware requerido.
5. **Agentes:** *AI Agents in Action, Second Edition*, Micheal Lanham; escoger patrones y actualizar sus SDKs/APIs.
6. **Evaluación y fiabilidad:** *LLM Evaluation and Alignment, The Foundational Ideas*, Han Lee; revisar el estado final antes de abril.
7. **Lectura panorámica accesible:** *Introduction to Generative AI, Second Edition*, Dhamani y Engler; útil como lectura de contexto, no como manual de programación.

Los libros no deben ser la fuente de verdad para APIs, modelos, precios, límites de contexto o versiones de frameworks. Esos detalles se deben enseñar desde la documentación oficial vigente y fijar para cada práctica.

## Criterios de selección

- Correspondencia directa con una o más sesiones de dos horas.
- Código y ejercicios que puedan convertirse en actividades acotadas.
- Vigencia de conceptos y disponibilidad de materiales/código.
- Nivel adecuado para alumnado de FP de especialización.
- Requisitos de Python, ML, GPU y coste compatibles con el aula.
- Valor adicional frente a los apuntes propios; evitar duplicar teoría extensa.

## Evaluación de títulos

| Título y ficha | Estado visto el 16/12/2026 | Encaje | Valor y cautelas |
|---|---|---|---|
| [**Build a Large Language Model (From Scratch)**](https://www.manning.com/books/build-a-large-language-model-from-scratch), Sebastian Raschka | Publicado, septiembre de 2024; 368 pp.; la ficha indica traducción al español | S01-S02; apoyo conceptual a S07 | Mejor base para tokenización, embeddings, atención, GPT y fine-tuning desde código. Excelente para crear diagramas y miniejercicios propios. Nivel de Python/ML intermedio; no cubre por sí solo el ecosistema de APIs, RAG y despliegue actual. No hace falta entrenar un GPT-2 completo en las dos horas de clase. |
| [**Introduction to Generative AI, Second Edition**](https://www.manning.com/books/introduction-to-generative-ai-second-edition), Numa Dhamani y Maggie Engler | Publicado, diciembre de 2025; 480 pp.; sin experiencia técnica previa | Introducción, S01, S12-S13 | Buena exposición general de modelos fundacionales, usos, agentes, multimodalidad, razonamiento, RAG y aspectos sociales/legales. Adecuado como lectura de contexto o para preparar explicaciones. No sustituye a los notebooks ni a una guía de implementación Python. |
| [**Generative AI in Action**](https://www.manning.com/books/generative-ai-in-action), Amit Bahree | Publicado, septiembre de 2024; 464 pp. | S03-S06, S10-S12 y proyecto | Orientado a aplicaciones, prompting, RAG de producción, adaptación, alucinaciones, coste y casos de negocio. Útil para casos y decisiones de arquitectura. Por su fecha, no copiar sin revisión nombres de modelos, APIs, SDKs ni ejemplos de proveedores. |
| [**LLMs in Production**](https://www.manning.com/books/llms-in-production), Christopher Brousseau y Matthew Sharp | Publicado, diciembre de 2024; 456 pp. | S03, S07, S11-S12 | Aporta pensamiento LLMOps, coste/rendimiento, evaluación, carga, optimización, hardware y despliegue. Los principios de sistema son útiles; el stack y los ejemplos necesitan revisión de vigencia. Orientado a lectores con Python y nociones de despliegue cloud. |
| [**LLM Customization and Fine-Tuning**](https://www.manning.com/books/llm-customization-and-fine-tuning), Amit Bahree y Weehyong Tok | MEAP; ficha consultada: 100 % de capítulos disponibles, última actualización octubre de 2026, aún en desarrollo | S07; comparación de prompting/RAG/fine-tuning también apoya S06 | El mejor ajuste temático para prompting, RAG, LoRA/QLoRA, SFT, distilación, DPO y evaluación operacional en un caso común. Se anuncia reproducibilidad con GPU modesta, pero se debe comprobar el entorno real del capítulo seleccionado. Por ser MEAP, confirmar erratas, estado editorial y dependencias antes de convertir ejemplos en prácticas. |
| [**Retrieval Augmented Generation, The Foundational Ideas**](https://www.manning.com/books/retrieval-augmented-generation-the-foundational-ideas), Ben Auffarth | MEAP; capítulos completos disponibles en la ficha consultada; estado editorial en desarrollo | S05-S06, S12; principalmente fuente de diseño docente | El más sólido para entender taxonomía de fallos, recuperación, variantes de RAG y evaluación, con recorrido desde artículos fundacionales hasta enfoques actuales. Excelente para elegir qué enseñar y explicar por qué añadir complejidad. Es más denso y orientado a ingeniería/lectura técnica que a una introducción única para FP. |
| [**Build an Advanced RAG Application (From Scratch)**](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch), Hamza Farooq | MEAP; 7/8 capítulos disponibles, 87 %; publicación estimada primavera de 2027 | S05-S06, posible reto S14 | La mejor promesa de práctica integral: fundamentos, búsqueda léxica y semántica, embeddings, chunking, reranking, evaluación, caché semántica, agentes con RAG, cuantización, vLLM/Ollama. Muy alineado con el bloque, pero llega con poco margen antes de la docencia y su fecha es estimada. No basar el calendario en su lanzamiento. |
| [**AI Agents in Action, Second Edition**](https://www.manning.com/books/ai-agents-in-action-second-edition), Micheal Lanham | Publicado, junio de 2026; 392 pp.; ficha indica disponibilidad en español | S08-S10, S12 y S14 | Cubre agentes de extremo a extremo, herramientas, salidas tipadas, trazas, planificación, ReAct, MCP, RAG/memoria, evaluación y despliegue. Buen libro práctico para la secuencia agente → herramientas → evaluación. Elegir patrones y abstraer del SDK OpenAI, MCP/A2A o frameworks concretos; evitar intentar cubrir todos esos temas en una sesión. |
| [**Build an AI Agent (From Scratch)**](https://www.manning.com/books/build-an-ai-agent-from-scratch), Jungjun Hur y Younghee Song | Publicado; 336 pp. | S08-S09 y S14 como profundización | Construcción guiada de un agente de investigación en Python sin frameworks opacos; cubre tool calling, salidas estructuradas, RAG, memoria, MCP, ejecución aislada y evaluación. Muy útil para explicar el ciclo interno. La amplitud y la ejecución de código requieren recorte y sandbox; no convertir la práctica de aula en un agente con permisos reales. |
| [**LLM Evaluation and Alignment, The Foundational Ideas**](https://www.manning.com/books/llm-evaluation-and-alignment-the-foundational-ideas), Han Lee | MEAP; todos los capítulos disponibles; publicación estimada marzo de 2027 | S12; transversal a S03-S08 y S14 | Encaje directo: BLEU/ROUGE/BERTScore/COMET, LLM-as-a-judge, alucinaciones, RLHF, Constitutional AI y red teaming. Buen origen para rúbricas y banco de pruebas. Es una fecha estimada: confirmar versión final y simplificar métodos de alineamiento que excedan el alcance del bloque. |
| [**Context Engineering**](https://www.manning.com/books/context-engineering), Boni García | MEAP; ficha consultada: 0/12 capítulos, 0 %; publicación estimada enero de 2027 | S04, S06, S08-S09 | Aborda selección, organización, recuperación, compresión y priorización de contexto, incluyendo RAG, memoria, estado y evaluación. Conceptualmente muy pertinente y el autor es académico en España. El estado de avance es un riesgo: volver a comprobar al inicio de 2027 y no contar con el libro como fuente principal hasta que haya capítulos revisables. |
| [**Agent Design Patterns**](https://www.manning.com/books/agent-design-patterns), Peter Belcak | MEAP; ficha consultada: 9/18 capítulos, 50 %; publicación estimada marzo de 2027 | S08-S09, S12, proyecto | Marco de patrones composables, arquitectura, controlabilidad, coste, fiabilidad e intervención humana. Bueno para la rúbrica de proyecto y comparar agentes. Al estar incompleto, usar como lectura opcional si la edición avanza y mantener un diseño propio independiente de la obra. |
| [**Designing AI Agents**](https://www.manning.com/books/designing-ai-agents), Jia Huang | MEAP; todos los capítulos disponibles, 100 %; publicación estimada primavera de 2027 | S08-S09 y S14 | Marco sistemático y 27 patrones, gobernanza como parte de la arquitectura, referencia de harnesses actuales. Puede enriquecer criterios de diseño y el proyecto final. Publicación estimada próxima al bloque; su nivel presupone conocimientos básicos de agentes. |
| [**Self-Hosting LLMs at Scale**](https://www.manning.com/books/self-hosting-llms-at-scale), Arek Borucki | MEAP; 1/12 capítulos, 8 %; publicación estimada verano de 2027 | S11, ampliación de S14 | Muy relevante para vLLM, Kubernetes, GPU, dimensionamiento, benchmarking, cuantización y operación de API compatible. No estará previsiblemente completo para abril-mayo de 2027. Usar solo para orientar el roadmap y sustituir por documentación oficial actual. |
| [**Rearchitecting LLMs**](https://www.manning.com/books/rearchitecting-llms), Pere Martra | MEAP; capítulos completos disponibles; publicación estimada primavera de 2027 | S07, S11 y ampliación | Pruning, distilación, eficiencia y modelos locales/SLM. Interesante para separar ajuste de comportamiento y modificación estructural, pero excede el núcleo de 14 sesiones. Considerarlo lectura opcional tras confirmar publicación. |

## Mapa recomendado de lecturas por sesión

| Sesión | Lectura principal sugerida | Uso en el material de clase |
|---|---|---|
| S01 · Fundamentos, tokens y contexto | Raschka; panorámica Dhamani/Engler | Seleccionar una figura o ejercicio original sobre token IDs, BPE y presupuesto de contexto. |
| S02 · Transformer | Raschka | Diagrama de Q/K/V y un cálculo pequeño; contrastar terminología con el paper original y documentación. |
| S03 · APIs | Generative AI in Action; LLMs in Production | Extraer criterios de diseño/coste, no copiar llamadas; las APIs se documentan desde cada proveedor. |
| S04 · Prompting | Generative AI in Action; Context Engineering si avanza | Convertir estructura de prompt en especificación y pruebas de aceptación. |
| S05 · Embeddings | RAG Foundational Ideas; Advanced RAG si se publica | Comparar búsqueda léxica y semántica con corpus pequeño. |
| S06 · RAG | Advanced RAG From Scratch; RAG Foundational Ideas | Práctica mínima con chunking, retrieval, citas y evaluación de recuperación. |
| S07 · Fine-tuning | LLM Customization and Fine-Tuning; Raschka | Árbol de decisión prompting/RAG/LoRA/SFT y demo de bajo coste; no entrenar un modelo grande. |
| S08 · Agentes | AI Agents in Action, 2e; Build an AI Agent From Scratch | ReAct/tool calling con herramientas deterministas y permisos limitados. |
| S09 · Frameworks | AI Agents in Action, 2e; comparación con RAG Foundational | Usar un caso pequeño para distinguir abstracciones de fundamentos; fijar versiones. |
| S10 · Interfaces | Generative AI in Action | Aplicación de chat con interfaz fina y backend separado; librerías actuales desde documentación. |
| S11 · Despliegue | LLMs in Production; Self-Hosting solo si avanza | Comparar API hospedada y local; despliegue mínimo reproducible, sin prometer Kubernetes. |
| S12 · Evaluación y seguridad | LLM Evaluation and Alignment; Dhamani/Engler | Crear test set, rúbrica, casos adversariales y política de abstención. |
| S13 · Multimodalidad | Dhamani/Engler | Diseñar un caso de imagen/audio y discutir limitaciones; usar APIs/modelos vigentes. |
| S14 · Proyecto | Generative AI in Action; AI Agents in Action; Designing AI Agents si está disponible | Rúbrica basada en problema, evidencia, evaluación, privacidad, coste, despliegue y demo. |

## Recomendación editorial para el curso

### Núcleo prioritario

- Raschka para fundamentos técnicos.
- *Generative AI in Action* como fuente de casos de aplicación y decisiones de diseño.
- *AI Agents in Action, Second Edition* para práctica de agentes.
- *LLM Customization and Fine-Tuning* y *LLM Evaluation and Alignment* si el MEAP/ebook disponible en la suscripción ofrece capítulos estables antes del diseño final.
- Un solo título de RAG como lectura práctica principal; el segundo queda para consulta docente.

### No convertir el listado en lectura obligatoria

14 sesiones de dos horas no permiten cubrir de forma competente todos los libros ni todos sus temas. Recomiendo fragmentos seleccionados como lecturas optativas o referencia docente. Para el alumnado, cada sesión debería enlazar una lectura corta y concreta, nunca asignar un libro completo por semana.

### Copyright y uso de la suscripción

La suscripción o alta editorial permite consultar los materiales según las condiciones de Manning, pero no autoriza a copiar capítulos, figuras, ejercicios, código propietario o soluciones a la web pública. Para las fichas y notebooks:

- redactar explicaciones y ejercicios propios;
- enlazar la ficha del libro y citar capítulo/página cuando se use como referencia;
- adaptar solo lo permitido por la licencia de libro/código y atribuirlo;
- revisar la licencia de los repositorios de código y datasets por separado;
- no publicar contenido del libro reproducido ni subirlo a asistentes externos sin autorización.

## Fuentes de esta revisión

La selección se hizo desde las categorías actuales de [Large Language Models](https://www.manning.com/catalog/data-science/machine-learning/large-language-models), [Generative AI](https://www.manning.com/catalog/data-science/deep-learning/generative-ai) y [AI Agents](https://www.manning.com/catalog/ai/ai-agents), contrastando las fichas individuales. Los porcentajes MEAP y fechas de publicación son los que mostraba Manning el 16/12/2026, no garantías de entrega.

### Revisión previa a clase

En febrero-marzo de 2027, comprobar de nuevo: situación editorial de *Context Engineering*, *Agent Design Patterns*, *Designing AI Agents*, *LLM Evaluation and Alignment* y *Build an Advanced RAG Application*; modelos y APIs de ejemplos; versiones de dependencias; recursos descargables y licencias.
