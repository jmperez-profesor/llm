# FUENTES.md — Fuentes legales y técnicas

> Registro inicial. Las fuentes se incorporarán y verificarán antes de usar contenido en las sesiones.

## Criterios de uso

- Priorizar textos legales y documentación oficial.
- Registrar URL y fecha de consulta.
- Distinguir fuente normativa, documentación técnica y material propio.
- No copiar literalmente prosa de proyectos externos sin permiso y atribución.
- Revisar versiones de APIs y bibliotecas antes de publicar notebooks.

## Adscripción curricular del bloque LLM

Las 14 sesiones se organizan como un bloque transversal de LLM con doble encaje:

- **Módulo principal:** `5071 — Modelos de Inteligencia Artificial (MIA)`.
  - RA2: uso de modelos de IA para resolver problemas.
  - RA3: procesamiento del lenguaje natural, aplicaciones, potencial y limitaciones.
  - RA1: contextualización de sistemas de IA y eficiencia operativa.
  - RA6: ética, legalidad, privacidad y seguridad, como dimensión transversal.
- **Módulo de aplicación:** `5073 — Programación de Inteligencia Artificial (PIA)`.
  - RA2: desarrollo de aplicaciones de IA.
  - RA3: integración y convergencia tecnológica en soluciones de negocio.

La asignación concreta de criterios de evaluación a cada sesión queda pendiente de completar en `curriculo.yml` y en la programación oficial del centro.

### CUR-001 — Currículo de MIA y PIA

- Tipo: normativa curricular
- Módulos: 5071 MIA y 5073 PIA
- RA/CE: RA2 y RA3 como eje; RA1 y RA6 de MIA como apoyo/transversal
- Fuentes: F1, F2, F5 y F9
- Uso previsto: adscripción de las 14 sesiones y trazabilidad curricular

### CUR-002 — Normativa de evaluación

- Tipo: normativa de evaluación
- Ámbito: Comunitat Valenciana
- Fuente principal: F6
- Uso previsto: instrumentos, evidencias, ponderaciones y recuperación

## Fuentes técnicas previstas

### TEC-001 — OpenAI API

- Tipo: documentación oficial de proveedor
- URL: https://platform.openai.com/docs
- Fecha de consulta: pendiente
- Sesiones: S03, S04, S08, S12
- Uso: API, mensajes, herramientas y evaluación

### TEC-002 — Mistral AI API

- Tipo: documentación oficial de proveedor
- URL: https://docs.mistral.ai/
- Fecha de consulta: pendiente
- Sesiones: S03, S08
- Uso: API y tool calling

### TEC-003 — Anthropic API

- Tipo: documentación oficial de proveedor
- URL: https://docs.anthropic.com/
- Fecha de consulta: pendiente
- Sesiones: S03, S04, S12
- Uso: comparación de APIs y prompting

### TEC-004 — Hugging Face Transformers

- Tipo: documentación oficial de biblioteca
- URL: https://huggingface.co/docs/transformers
- Fecha de consulta: pendiente
- Sesiones: S01, S02, S07, S13
- Uso: tokenizadores, modelos y adaptación

### TEC-013 — Hugging Face Tokenizers

- Tipo: documentación oficial de biblioteca
- URL: https://huggingface.co/docs/tokenizers/
- Fecha de consulta: 2026-12-15
- Sesiones: S01, S02
- Uso: tokenización subword, vocabulario y alineación entre texto y tokens

### TEC-014 — Attention Is All You Need

- Tipo: artículo científico primario
- Autores: Ashish Vaswani et al.
- Año: 2017
- URL: https://arxiv.org/abs/1706.03762
- Fecha de consulta: 2026-12-15
- Sesiones: S02
- Uso: referencia original de la arquitectura Transformer y atención escalada

### TEC-015 — OpenAI API: documentación de generación

- Tipo: documentación oficial de proveedor
- URL: https://developers.openai.com/api/docs/guides/text
- Fecha de consulta: 2026-12-15
- Sesiones: S03, S04
- Uso: ejemplo de API; comprobar parámetros y modelos disponibles antes de clase

### TEC-016 — Anthropic: prompting

- Tipo: documentación oficial de proveedor
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
- Fecha de consulta: 2026-12-15
- Sesiones: S03, S04
- Uso: técnicas de prompting; comprobar vigencia antes de clase

### TEC-017 — Mistral: capacidades de API

- Tipo: documentación oficial de proveedor
- URL: https://docs.mistral.ai/
- Fecha de consulta: 2026-12-15
- Sesiones: S03, S04
- Uso: comparar capacidades, parámetros y tool calling; comprobar vigencia antes de clase

### TEC-005 — LangChain

- Tipo: documentación oficial de biblioteca
- URL: https://python.langchain.com/docs/
- Fecha de consulta: pendiente
- Sesiones: S06, S08, S09

### TEC-006 — LlamaIndex

- Tipo: documentación oficial de biblioteca
- URL: https://docs.llamaindex.ai/
- Fecha de consulta: pendiente
- Sesiones: S06, S09

### TEC-007 — Chainlit

- Tipo: documentación oficial de biblioteca
- URL: https://docs.chainlit.io/
- Fecha de consulta: pendiente
- Sesiones: S10

### TEC-008 — Gradio

- Tipo: documentación oficial de biblioteca
- URL: https://www.gradio.app/docs
- Fecha de consulta: pendiente
- Sesiones: S10, S14

### TEC-009 — Ollama

- Tipo: documentación oficial de herramienta
- URL: https://docs.ollama.com/
- Fecha de consulta: pendiente
- Sesiones: S11

### TEC-010 — vLLM

- Tipo: documentación oficial de biblioteca
- URL: https://docs.vllm.ai/
- Fecha de consulta: pendiente
- Sesiones: S11

### TEC-011 — FastAPI

- Tipo: documentación oficial de biblioteca
- URL: https://fastapi.tiangolo.com/
- Fecha de consulta: pendiente
- Sesiones: S11

### TEC-012 — Docker

- Tipo: documentación oficial de plataforma
- URL: https://docs.docker.com/
- Fecha de consulta: pendiente
- Sesiones: S11

## Material propio pendiente de clasificación

- `/home/jmperez/Documentos/hf/`: revisar y seleccionar materiales sobre Transformers, tokenización, fine-tuning, Gradio y multimodalidad.
- `/home/jmperez/Documentos/iabd/iabd/docs/llm/`: revisar materiales sobre Mistral, agentes, RAG, LangChain, Chainlit y Ollama.

Estos materiales no se consideran incorporados hasta registrar su decisión de reutilización y su procedencia.

## Bibliografía Manning revisada para el bloque LLM

La evaluación comparativa, el mapeo por sesión y los estados editoriales consultados el **2026-12-16** están documentados en [`docs/recursos/bibliografia_manning.md`](docs/recursos/bibliografia_manning.md). El catálogo y las fichas individuales son referencias para selección didáctica; no se copia su contenido.

### LIB-001 — Build a Large Language Model (From Scratch)

- Autor: Sebastian Raschka
- Editorial/ficha: https://www.manning.com/books/build-a-large-language-model-from-scratch
- Uso: fundamentos, tokenización, Transformer, generación y fine-tuning.
- Estado consultado: publicado (2024); la ficha indica traducción al español.

### LIB-002 — Introduction to Generative AI, Second Edition

- Autoras: Numa Dhamani y Maggie Engler
- Editorial/ficha: https://www.manning.com/books/introduction-to-generative-ai-second-edition
- Uso: lectura panorámica, impactos, riesgos, agentes y multimodalidad.
- Estado consultado: publicado (diciembre de 2025).

### LIB-003 — Generative AI in Action

- Autor: Amit Bahree
- Editorial/ficha: https://www.manning.com/books/generative-ai-in-action
- Uso: aplicaciones, prompting, RAG, coste, alucinaciones y casos profesionales.
- Estado consultado: publicado (2024); actualizar las referencias técnicas cambiantes.

### LIB-004 — LLM Customization and Fine-Tuning

- Autores: Amit Bahree y Weehyong Tok
- Editorial/ficha: https://www.manning.com/books/llm-customization-and-fine-tuning
- Uso: comparar prompting, RAG, LoRA/QLoRA, SFT, distilación y DPO.
- Estado consultado: MEAP, capítulos disponibles; edición aún en desarrollo.

### LIB-005 — Retrieval Augmented Generation, The Foundational Ideas

- Autor: Ben Auffarth
- Editorial/ficha: https://www.manning.com/books/retrieval-augmented-generation-the-foundational-ideas
- Uso: fundamentos, taxonomía de fallos, variantes y evaluación de RAG.
- Estado consultado: MEAP, capítulos completos disponibles; edición en desarrollo.

### LIB-006 — Build an Advanced RAG Application (From Scratch)

- Autor: Hamza Farooq
- Editorial/ficha: https://www.manning.com/books/build-an-advanced-rag-application-from-scratch
- Uso: proyecto práctico de RAG, búsqueda, reranking, evaluación y despliegue local.
- Estado consultado: MEAP 7/8 capítulos; publicación estimada primavera de 2027.

### LIB-007 — AI Agents in Action, Second Edition

- Autor: Micheal Lanham
- Editorial/ficha: https://www.manning.com/books/ai-agents-in-action-second-edition
- Uso: agentes, herramientas, ReAct, trazas, RAG, evaluación y despliegue.
- Estado consultado: publicado (junio de 2026); la ficha indica disponibilidad en español.

### LIB-008 — Build an AI Agent (From Scratch)

- Autores: Jungjun Hur y Younghee Song
- Editorial/ficha: https://www.manning.com/books/build-an-ai-agent-from-scratch
- Uso: arquitectura interna de agente, tool calling, RAG, memoria, MCP y evaluación.
- Estado consultado: ficha de libro publicado.

### LIB-009 — LLM Evaluation and Alignment, The Foundational Ideas

- Autor: Han Lee
- Editorial/ficha: https://www.manning.com/books/llm-evaluation-and-alignment-the-foundational-ideas
- Uso: métricas, evaluación con jueces, alucinaciones, alineamiento y red teaming.
- Estado consultado: MEAP con capítulos disponibles; publicación estimada marzo de 2027.

### LIB-010 — Context Engineering

- Autor: Boni García
- Editorial/ficha: https://www.manning.com/books/context-engineering
- Uso: contexto, RAG, estado, memoria y diseño de sistemas.
- Estado consultado: MEAP aún inicial; publicación estimada enero de 2027. Revisar de nuevo.

### LIB-011 — Agent Design Patterns

- Autor: Peter Belcak
- Editorial/ficha: https://www.manning.com/books/agent-design-patterns
- Uso: patrones de diseño, fiabilidad, coste y control de agentes.
- Estado consultado: MEAP 9/18 capítulos; publicación estimada marzo de 2027.

### LIB-012 — Designing AI Agents

- Autor: Jia Huang
- Editorial/ficha: https://www.manning.com/books/designing-ai-agents
- Uso: patrones, arquitectura y gobernanza de agentes.
- Estado consultado: MEAP completo; publicación estimada primavera de 2027.

### LIB-013 — LLMs in Production

- Autores: Christopher Brousseau y Matthew Sharp
- Editorial/ficha: https://www.manning.com/books/llms-in-production
- Uso: LLMOps, costes, evaluación, hardware y despliegue.
- Estado consultado: publicado (diciembre de 2024); revisar stack y dependencias.

### LIB-014 — Self-Hosting LLMs at Scale

- Autor: Arek Borucki
- Editorial/ficha: https://www.manning.com/books/self-hosting-llms-at-scale
- Uso: vLLM, Kubernetes, GPU, cuantización y operación de inferencia.
- Estado consultado: MEAP 1/12 capítulos; publicación estimada verano de 2027, posterior al bloque.

### Catálogo Manning

- Large Language Models: https://www.manning.com/catalog/data-science/machine-learning/large-language-models
- Generative AI: https://www.manning.com/catalog/data-science/deep-learning/generative-ai
- AI Agents: https://www.manning.com/catalog/ai/ai-agents

## Normativa estatal

### F1 · RD 279/2021, de 20 de abril
- **BOE:** BOE-A-2021-7686, 10/05/2021.
- **URL:** https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-7686
- **Qué regula:** crea el CE «Inteligencia Artificial y Big Data» y fija los aspectos básicos del currículo. Contiene los RA/CE de los módulos del curso, incluidos **5071 MIA** y **5073 PIA**, en su Anexo.
- **Uso:** backbone curricular de `PLAN.md` §3 y de la programación didáctica.

### F2 · RD 497/2024, de 21 de mayo
- **BOE:** BOE-A-2024-10682, 28/05/2024.
- **URL:** https://www.boe.es/eli/es/rd/2024/05/21/497
- **Qué regula:** modifica determinados RD que establecen CE de FP y sus enseñanzas mínimas.
- **Uso:** cita de actualización de mínimos.

### F3 · RD 659/2023, de 18 de julio
- **Qué regula:** desarrolla la ordenación del Sistema de Formación Profesional (LFP).
- **Uso:** marco de organización del curso.

### F4 · LO 3/2022, de 31 de marzo
- **Qué regula:** ordenación e integración de la Formación Profesional.
- **Uso:** base del régimen de evaluación (Orden 8/2025).

## Normativa autonómica (Comunitat Valenciana)

### F5 · DECRETO 95/2026, de 19 de junio (Consell)
- **Qué regula:** currículos de los CE de FP en la CV, incluido el 5071. Concreta el módulo a **90 h** (4 ECTS).
- **Uso:** currículo de aplicación para 26-27; base de la programación.

### F6 · ORDEN 8/2025, de 22 de abril (Conselleria de Educación, Cultura, Universidades y Empleo)
- **Qué regula:** la **evaluación** del proceso de enseñanza-aprendizaje en ciclos formativos y CE (derivada de LO 3/2022).
- **Uso:** criterios de evaluación, escala (1–10 sin decimales), ponderaciones, recuperación.

### F7 · ORDEN 30/2022, de 12 de mayo
- **Qué regula:** organización y autorización de las enseñanzas de CF en régimen semipresencial en la CV.
- **Uso:** si el curso es semipresencial.

### F8 · Resolución SAE 15/07/2026 (DOGV 2026/24495)
- **Qué regula:** instrucciones de ordenación académica y organización 2026-2027.
- **Dato clave:** «docencia de los CE se iniciará el 1 de octubre de 2026 y finalizará como máximo el 18 de junio de 2027».
- **Uso:** calendario base de `PLAN.md` §4.

### F9 · Dosier CEICE-GVA del curso
- **URL:** https://ceice.gva.es/es/web/formacion-profesional/publicador-de-cursos-especialitzacio
- **Uso:** reparto horario del curso (5071=90 h, 5072=90, 5073=210, 5074=90, 5075=120; 600 h, 30 semanas).

## Fuentes técnicas / referencia metodológica

### F10 · Proyecto de David Martínez Peña (material_david/)
- **Web:** https://martinezpenya.es/ModelosIA/
- **Repo:** https://github.com/martinezpenya/ModelosIA
- **Uso:** **solo referencia de metodología, estructura y flujo de trabajo** (y como fuente de contenido a revisar/aportar mejoras). **No copiar literalmente su prosa.** Calendario 26-27 copiado en `material_david/datos/curriculo.yml`.

### F11 · TodoFP (ficha del título)
- **URL:** https://todofp.es/que-estudiar/familias-profesionales/informatica-comunicaciones/ce-inteligencia-artificial-bigdata.html
- **Uso:** datos oficiales del título, acceso, salidas.

## Pendiente
- Descargar los PDFs oficiales a `fuentes/` y enlazarlos desde aquí.
