# AGENTS.md — Proyecto LLM

## Qué es

Proyecto independiente de apuntes, prácticas y materiales docentes sobre Large Language Models para el Curso de Especialización en Inteligencia Artificial y Big Data (FP, Grado E), Comunitat Valenciana, curso 2026-2027. Profesor: José Manuel Pérez Torres.

La unidad mínima de planificación es una sesión de 2 horas. Este proyecto es autónomo y no depende de `mia/` ni de `hf/`; ambos pueden consultarse como referencias externas, pero no son dependencias de ejecución ni fuentes de contenido automático.

## Estado actual

- Fase: scaffolding y gobierno creados.
- Contenido de B01 S01-S04 desarrollado como borrador revisado; B02-B04 pendiente.
- Adscripción curricular confirmada: 5071 MIA como módulo principal y 5073 PIA como módulo de aplicación.
- Eje curricular provisional: MIA RA2/RA3 y PIA RA2/RA3; criterios concretos pendientes.
- Calendario de las 14 sesiones: confirmado del 07/04/2027 al 26/05/2027; horario concreto pendiente.
- Repositorio remoto configurado: `https://github.com/jmperez-profesor/llm`.
- GitHub Pages/Colab configurados para la rama `main`.

## Comandos

```bash
./serve.sh
mkdocs serve
mkdocs build
mkdocs build --clean
```

## Instalación manual

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuración

- `mkdocs.yml` es la fuente de verdad de navegación, tema, plugins y extensiones.
- `use_directory_urls: false` genera URLs con `.html`.
- `mkdocs-jupyter` renderiza los notebooks incluidos en `docs/`.
- `hooks.py` añade botones de Colab y descarga cuando se configure el repositorio.
- Matemáticas: MathJax.
- Diagramas: Mermaid.
- No usar `polyfill.io`.
- No introducir claves API en notebooks ni en el repositorio.

## Convenciones de contenido

- Cada sesión se documentará en `docs/bloques/Bxx_*/sesionNN_*.md`.
- El notebook publicado asociado vivirá junto a su ficha Markdown.
- La plantilla canónica es `legislacion/plantilla_sesion.md`.
- Cada sesión termina con una sección `Preguntas frecuentes (FAQ)` usando bloques desplegables.
- Las FAQ deben poder alimentar los cuestionarios de evaluación.
- Los ejemplos de APIs deben usar variables de entorno y datos no sensibles.
- Los notebooks deben poder ejecutarse con una alternativa local, simulada o de bajo coste cuando sea posible.
- No copiar literalmente prosa de proyectos externos.

## Política de fuentes

- Registrar las fuentes en `FUENTES.md`.
- Priorizar normativa oficial y documentación primaria.
- Indicar fecha de consulta en fuentes técnicas cambiantes.
- Separar material propio, material adaptado y referencias externas.

## Mapa de ficheros

```text
PLAN.md, AGENTS.md, FUENTES.md, README.md
curriculo.yml, mkdocs.yml, hooks.py, requirements.txt, serve.sh
legislacion/                  plantillas y análisis curricular
 docs/                        web publicada
   bloques/B01..B04/          fichas y notebooks por sesión
   evaluacion/                bancos y rúbricas visibles
 practicas/                    material de trabajo por bloque
evaluacion/                   fuentes de bancos y rúbricas
PROPUESTAS_MEJORA.md          informe final
```

## Historial de trabajo

- 2026-12-15: creado el scaffolding independiente de MIA y HF, con cuatro bloques y 14 sesiones provisionales.
- 2026-12-15: confirmada la adscripción curricular a 5071 MIA y 5073 PIA; actualizado `curriculo.yml`, `PLAN.md`, `FUENTES.md` y la documentación visible.
- 2026-12-15: iniciado B01; creadas cuatro fichas Markdown y cuatro notebooks base, con enlaces en navegación y web.
- 2026-12-15: ampliado B01 con apuntes, ejercicios y soluciones orientativas; los cuatro notebooks se ejecutan sin errores.

## Próximo paso

Continuar con B02. Consultar `docs/recursos/bibliografia_manning.md` como mapa de lecturas, comprobando en cada sesión el estado editorial y la vigencia de APIs/frameworks; volver a verificar los MEAP cerca de marzo de 2027.
