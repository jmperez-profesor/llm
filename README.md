# LLM — Apuntes y prácticas

Materiales docentes para un bloque de 14 sesiones de 2 horas sobre Large Language Models dentro del Curso de Especialización en Inteligencia Artificial y Big Data (FP, Grado E), Comunitat Valenciana, curso 2026-2027.

**Profesor:** José Manuel Pérez Torres

## Estado

El proyecto se encuentra en fase de scaffolding. La adscripción curricular ya está fijada en **5071 MIA** como módulo principal y **5073 PIA** como módulo de aplicación. El calendario real, los criterios concretos y el contenido de las sesiones están pendientes de desarrollo.

## Desarrollo local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
./serve.sh
```

Para construir la web:

```bash
mkdocs build --clean
```

## Organización

- `PLAN.md`: plan maestro y estado recuperable.
- `AGENTS.md`: convenciones y memoria operativa.
- `FUENTES.md`: fuentes legales y técnicas.
- `legislacion/`: plantillas y análisis curricular.
- `docs/`: web MkDocs, organizada por bloques.
- `practicas/`: notebooks y material de trabajo.
- `evaluacion/`: bancos y rúbricas.
- `PROPUESTAS_MEJORA.md`: informe final.

Repositorio: <https://github.com/jmperez-profesor/llm>.
Sitio previsto: <https://jmperez-profesor.github.io/llm/>.

## Nota de independencia

Este repositorio es autónomo. No requiere que estén instalados ni presentes los proyectos MIA o HF. Esos proyectos solo podrán servir como referencias de metodología o como origen de material seleccionado expresamente.
