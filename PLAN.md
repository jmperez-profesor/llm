# PLAN.md — Proyecto LLM

> Plan maestro recuperable entre sesiones. Última actualización: 2026-12-15.

## 1. Contexto

- **Proyecto:** apuntes y materiales docentes sobre Large Language Models.
- **Curso:** Curso de Especialización en Inteligencia Artificial y Big Data, FP Grado E.
- **Ámbito:** Comunitat Valenciana.
- **Curso académico:** 2026-2027.
- **Profesor:** José Manuel Pérez Torres.
- **Docencia prevista:** abril-mayo de 2027.
- **Unidad mínima:** sesión presencial de 2 horas.
- **Alcance inicial:** 14 sesiones agrupadas en 4 bloques.

## 2. Estado y decisiones pendientes

| Elemento | Estado |
|---|---|
| Scaffolding y gobierno | Hecho |
| Configuración MkDocs | Hecho; repositorio, Pages y Colab configurados |
| Módulo principal | Confirmado: 5071 MIA |
| Módulo de aplicación | Confirmado: 5073 PIA |
| RA/CE | Eje provisional confirmado: RA2/RA3; completar CE concretos |
| Fechas y horario | Fechas confirmadas; horario concreto pendiente |
| Reutilización de `hf/` e `iabd/.../llm/` | Pendiente de autorización editorial |
| Contenido de sesiones | No iniciado |
| Notebooks | No iniciados |
| Evaluación y rúbricas | Estructura creada; contenido pendiente |
| Revisión bibliográfica Manning | Hecha; ficha en `docs/recursos/bibliografia_manning.md` |

## 3. Alcance curricular

Las 14 sesiones forman un bloque transversal especializado en LLM dentro del módulo principal **5071 — Modelos de Inteligencia Artificial (MIA)**, con eje en:

- **MIA RA3:** procesamiento del lenguaje natural, aplicaciones, potencial y limitaciones.
- **MIA RA2:** utilización de modelos de IA para resolver problemas.

La contextualización inicial se vincula con **MIA RA1** y la ética, legalidad, privacidad y seguridad con **MIA RA6**.

El desarrollo práctico y la integración de aplicaciones se coordinan con **5073 — Programación de Inteligencia Artificial (PIA)**, especialmente:

- **PIA RA2:** desarrollo de aplicaciones de IA.
- **PIA RA3:** integración y convergencia tecnológica en soluciones de negocio.

La relación concreta con criterios de evaluación queda pendiente de completar con la programación oficial del centro. `curriculo.yml` contiene la matriz provisional de sesiones.

## 4. Bloques y sesiones provisionales

| Bloque | Sesiones | Tema |
|---|---:|---|
| B01 | 1-4 | Fundamentos de los LLM |
| B02 | 5-9 | Embeddings, RAG, fine-tuning, agentes y frameworks |
| B03 | 10-12 | Interfaces, producción, evaluación y seguridad |
| B04 | 13-14 | Multimodalidad y proyecto final |

| Nº | Título provisional | Notebook | Estado |
|---:|---|---|---|
| 1 | Qué es un LLM: evolución, tokens y contexto | Apuntes + ejercicios + notebook probado | Borrador revisado |
| 2 | El Transformer por dentro | Apuntes + ejercicios + notebook probado | Borrador revisado |
| 3 | Uso de LLMs mediante API | Apuntes + ejercicios + notebook probado | Borrador revisado |
| 4 | Prompt engineering | Apuntes + ejercicios + notebook probado | Borrador revisado |
| 5 | Embeddings y búsqueda semántica | Pendiente | Planificada |
| 6 | RAG: recuperación aumentada | Pendiente | Planificada |
| 7 | Fine-tuning y adaptación eficiente | Pendiente | Planificada |
| 8 | Agentes LLM y uso de herramientas | Pendiente | Planificada |
| 9 | LangChain y LlamaIndex | Pendiente | Planificada |
| 10 | Interfaces con Chainlit y Gradio | Pendiente | Planificada |
| 11 | Ollama, vLLM, FastAPI y Docker | Pendiente | Planificada |
| 12 | Evaluación, alucinaciones y guardarraíles | Pendiente | Planificada |
| 13 | Multimodalidad y aplicaciones avanzadas | Pendiente | Planificada |
| 14 | Proyecto final y presentación | Pendiente | Planificada |

## 5. Temporalización

Fechas calculadas a partir de `curriculo.yml`: lunes y miércoles, dos sesiones semanales de 2 h. Se excluyen las vacaciones de Pascua y el 3 de mayo, no lectivo en Elche. La S08 se desplaza al miércoles 5 de mayo.

| Sesión | Fecha prevista | Día | Horario | Estado |
|---:|---|---|---|---|
| 1 | 2027-04-07 | Miércoles | Pendiente | Planificada |
| 2 | 2027-04-12 | Lunes | Pendiente | Planificada |
| 3 | 2027-04-14 | Miércoles | Pendiente | Planificada |
| 4 | 2027-04-19 | Lunes | Pendiente | Planificada |
| 5 | 2027-04-21 | Miércoles | Pendiente | Planificada |
| 6 | 2027-04-26 | Lunes | Pendiente | Planificada |
| 7 | 2027-04-28 | Miércoles | Pendiente | Planificada |
| 8 | 2027-05-05 | Miércoles | Pendiente | Planificada; desplazada del 03/05 |
| 9 | 2027-05-10 | Lunes | Pendiente | Planificada |
| 10 | 2027-05-12 | Miércoles | Pendiente | Planificada |
| 11 | 2027-05-17 | Lunes | Pendiente | Planificada |
| 12 | 2027-05-19 | Miércoles | Pendiente | Planificada |
| 13 | 2027-05-24 | Lunes | Pendiente | Planificada |
| 14 | 2027-05-26 | Miércoles | Pendiente | Planificada |

## 6. Estructura de cada sesión

Todas las fichas incluirán:

- objetivos;
- relación curricular;
- contenidos;
- actividades;
- temporalización en minutos, hasta completar 120;
- materiales y recursos;
- notebook y enlaces de Colab/descarga si aplica;
- evaluación;
- atención a la diversidad;
- seguridad, privacidad y costes;
- FAQ desplegables.

## 7. Prácticas previstas

- Tokenización y ventana de contexto.
- Atención y arquitectura Transformer.
- Cliente común para APIs.
- Diseño y evaluación de prompts.
- Embeddings y búsqueda semántica.
- RAG sobre documentación controlada.
- Adaptación eficiente con LoRA/QLoRA, si el entorno lo permite.
- Tool calling y agentes.
- LangChain/LlamaIndex.
- Chainlit/Gradio.
- Servicio con FastAPI, Ollama/vLLM y Docker.
- Evaluación, seguridad y guardarraíles.
- Multimodalidad.
- Proyecto integrado.

## 8. Evaluación

Se crearán:

- banco de preguntas tipo test;
- banco de preguntas de desarrollo;
- cuestionarios derivados de las FAQ;
- rúbrica por bloque;
- rúbrica del proyecto final;
- casos de prueba técnicos para aplicaciones LLM.

La ponderación definitiva queda pendiente de la programación curricular y de la decisión docente.

## 9. Política de independencia

Este proyecto no importa ficheros ni dependencias de `/home/jmperez/Documentos/mia/` o `/home/jmperez/Documentos/hf/`. Se podrán consultar esos proyectos como referencias metodológicas o para seleccionar material reutilizable, pero toda adaptación se registrará en `FUENTES.md` y se incorporará físicamente al proyecto solo tras decisión explícita.

## 10. Historial de decisiones

- 2026-12-15: se crea el scaffolding completo en la carpeta actual.
- 2026-12-15: se mantienen cuatro bloques y 14 sesiones como propuesta de trabajo.
- 2026-12-15: se dejan módulo, RA/CE, calendario y repositorio como pendientes, sin inventar datos oficiales.
- 2026-12-15: se confirma la adscripción del bloque a 5071 MIA como módulo principal y 5073 PIA como módulo de aplicación; eje curricular MIA RA2/RA3 y PIA RA2/RA3.
- 2026-12-15: configurado el repositorio `jmperez-profesor/llm`, GitHub Pages, edición y botones de Colab/descarga en `mkdocs.yml`.
- 2026-12-15: incorporado el calendario de las 14 sesiones del 07/04/2027 al 26/05/2027; S08 desplazada al 05/05 por el festivo/no lectivo del 03/05.
- 2026-12-15: creadas las fichas y notebooks base de B01 (S01-S04), con prácticas sin claves y FAQ profesionales.
- 2026-12-15: ampliado B01 con apuntes técnicos, ejercicios resueltos, prácticas guiadas y referencias oficiales consultadas; ejecutados correctamente los cuatro notebooks.
- 2026-12-16: revisado el catálogo Manning (LLM, Generative AI y AI Agents); creada bibliografía crítica con encaje por sesión, estado MEAP y cautelas de vigencia/licencia.
- 2026-12-15: creada la portada curricular, la página de programación y los índices visibles de los cuatro bloques.

## 11. Próximos pasos

1. Confirmar las preguntas abiertas del primer plan.
2. Completar `curriculo.yml` con la adscripción oficial.
3. Completar calendario y tabla de temporalización.
4. Validar títulos y secuencia de las sesiones.
5. Redactar las 14 fichas siguiendo la plantilla.
6. Crear notebooks y prácticas por fases.
7. Crear bancos, rúbricas y proyecto final.
8. Construir y revisar la web con `mkdocs build --clean`.
9. Redactar `PROPUESTAS_MEJORA.md` al cierre.
