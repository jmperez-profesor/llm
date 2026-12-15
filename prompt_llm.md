Eres mi asistente de agentes en OpenCode. Vamos a construir DESDE CERO, en modo PLAN primero, un proyecto de apuntes y materiales docentes para un bloque de **14 sesiones sobre LLMs (Large Language Models)**, dentro del Curso de Especialización en Inteligencia Artificial y Big Data (FP, Grado E). Comunitat Valenciana, curso 2026-2027; las sesiones se impartirán en **abril–mayo de 2027**. Profesor: José Manuel Pérez Torres.

## Referencia de proceso y convenciones (NO de contenido literal)

Tengo dos proyectos propios que quiero que tomes como referencia de METODOLOGÍA y CONVENCIONES (la "programación agéntica" que ya uso en MIA):

- **`/home/jmperez/Documentos/mia/`** — proyecto "Modelos de IA" (5071). Referencia PRINCIPAL: ficheros de gobierno (`PLAN.md`, `AGENTS.md`, `FUENTES.md`), configuración `mkdocs.yml`, convenciones de **sesiones de 2 h**, `legislacion/plantilla_sesion.md`, y las secciones **FAQ de preguntas de entrevista** al final de cada sesión (desplegables con respuesta).
- **`/home/jmperez/Documentos/hf/`** — proyecto "Hugging Face". Referencia de contenido LLM (Transformers, Hub, Datasets, fine-tuning, visión/audio).

Analiza su ARQUITECTURA y su flujo de trabajo por sesiones; **NO copies su prosa**. (Tengo contenido LLM propio que quizá quiera reutilizar/adaptar, pero eso lo decidiré yo.)

## Diferencia clave / enfoque

- Organizo la docencia en **SESIONES DE 2 HORAS** (mi unidad mínima real de programación de aula), agrupadas en bloques temáticos.
- Cada sesión de 2 h debe tener: objetivos, contenidos, actividades, duración desglosada en minutos (apertura / desarrollo / cierre y evaluación), materiales/recursos y enlace al notebook si aplica.
- Al final de cada sesión añado una sección **«Preguntas frecuentes (FAQ)»** con **preguntas de entrevista de trabajo** (o mínimos que deben saber), cada una desplegable con su respuesta orientativa. Uso esas FAQ como fuente para los cuestionarios del trimestre.
- Todo el proyecto se documenta en `PLAN.md` + `AGENTS.md` (estado, historial de decisiones, mapa de ficheros) para poder **retomar el trabajo en sesiones distintas sin perder contexto**.

## Objetivo del proyecto

1. Legislación y currículo aplicable, si procede (módulo/RA al que se asocian las 14 sesiones).
2. Programación: bloques temáticos → **14 sesiones de 2 h**, con temporalización real (abril–mayo 2027).
3. Web de apuntes con **MkDocs Material** (español), organizada por bloques y sesiones, con notebooks Jupyter renderizados (`mkdocs-jupyter`) y botones "Descargar .ipynb" / "Abrir en Colab" (`hooks.py`).
4. Prácticas y talleres en Python: APIs de LLMs (OpenAI, Mistral, Anthropic), prompting, embeddings, RAG, agentes (ReAct/tool calling), LangChain/LlamaIndex, Chainlit/Gradio, fine-tuning, despliegue (Ollama/vLLM, FastAPI, Docker), etc.
5. Banco de pruebas (test + desarrollo) y rúbricas por bloque.
6. Informe final de mejoras y decisiones (equivalente a `PROPUESTAS_MEJORA.md`).

## Estructura de proyecto a crear (adaptar del patrón MIA)

```
_llm/
├── PLAN.md            # plan maestro recuperable entre sesiones (temporalización por SESIONES de 2h)
├── AGENTS.md          # estado, historial de decisiones, convenciones, mapa de ficheros
├── FUENTES.md         # fichas de fuentes legales y técnicas
├── README.md, .gitignore, requirements.txt, serve.sh
├── mkdocs.yml, hooks.py
├── legislacion/       # plantilla_sesion.md (+ análisis normativo si aplica)
├── docs/              # web mkdocs: index.md, bloques/ (una página + notebook por sesión), evaluacion/
├── practicas/         # notebooks por sesión/bloque
└── evaluacion/        # bancos de pruebas y rúbricas
```

Configuración técnica a replicar de `mia/mkdocs.yml`: tema Material en español, `use_directory_urls: false`, plugin `mkdocs-jupyter`, `hooks.py` con botones Colab/Descargar, matemáticas con MathJax, diagramas con Mermaid, y **sin `polyfill.io`**.

## Propuesta inicial de las 14 sesiones (para VALIDAR y ajustar a tu currículo)

**Bloque 1 · Fundamentos (4 sesiones)**
1. Qué es un LLM: historia (n-gramas → RNN → Transformer), tokens, contexto.
2. El Transformer por dentro: atención (QKV), multi-head, encoder/decoder (BERT vs GPT).
3. Usar LLMs por API: OpenAI/Mistral/Anthropic; parámetros (temperatura, top-p, max_tokens).
4. Prompt engineering: zero/few-shot, chain-of-thought, system prompts.

**Bloque 2 · Técnicas (5 sesiones)**
5. Embeddings y búsqueda semántica: vectores, similitud coseno, bases vectoriales.
6. RAG (retrieval-augmented generation): chunking, recuperación, generación.
7. Fine-tuning: LoRA/QLoRA, datasets, Trainer, evaluación.
8. Agentes LLM: ReAct, tool calling, CodeAct.
9. Frameworks: LangChain y LlamaIndex.

**Bloque 3 · Interfaces y producción (3 sesiones)**
10. Interfaces de chat: Chainlit y Gradio.
11. Servir y desplegar LLMs: Ollama/vLLM, FastAPI, Docker.
12. Evaluación, alucinaciones y guardarraíles (seguridad).

**Bloque 4 · Avanzado y proyecto (2 sesiones)**
13. Multimodal y casos avanzados: visión, audio, RAG avanzado.
14. Proyecto final + presentación.

## Primera sesión de trabajo (lo que quiero que hagas AHORA, en modo PLAN)

1. Lee `mia/AGENTS.md` y `mia/PLAN.md` (y, si ayuda, `mia/prompt.md`) y confírmame que has captado las convenciones y la "programación agéntica".
2. Propón el **scaffolding completo** de carpetas y ficheros de gobierno (`PLAN.md`, `AGENTS.md`, `FUENTES.md`, `README.md`, `mkdocs.yml`, `hooks.py`) adaptados a 14 sesiones de LLM.
3. Pregúntame explícitamente:
   - Nombre del repo/sitio (p. ej. `jmperez-profesor/llm`) y carpeta local destino.
   - Módulo/RA al que se asocian las 14 sesiones (¿SAA? ¿bloque propio? ¿complementa HF?).
   - Fechas y horario reales de abril–mayo 2027 (días de clase, festivos).
   - Si reutilizo/adapto el contenido LLM que ya tengo en `hf/` y en `iabd/iabd/docs/llm/` (chatbot→agentes→RAG, Mistral, Chainlit, smolagents, LangChain), o partimos de cero.
4. Propón el **desglose definitivo de las 14 sesiones** (bloques + títulos + objetivos por sesión), validando o corrigiendo mi propuesta inicial.
5. Propón la **plantilla de ficha de sesión** (adaptando `legislacion/plantilla_sesion.md`) y la **plantilla de sección FAQ**.
6. NO generes contenido de las sesiones todavía: primero cerramos plan, estructura y plantillas.
7. Al final de cada sesión de trabajo futura, actualiza `PLAN.md` y `AGENTS.md` con el progreso para poder retomar sin perder contexto.

Responde en modo PLAN: no escribas ficheros todavía; preséntame el plan de scaffolding, el desglose de sesiones y las preguntas abiertas para que las valide antes de que empieces a generar nada.
