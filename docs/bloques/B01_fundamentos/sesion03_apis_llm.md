---
sesion: "03"
bloque: "B01"
titulo: "Uso de LLMs mediante API"
fecha_prevista: "2027-04-14"
fecha_real: ""
duracion: "120 min"
ra: ["5071/RA3", "5071/RA2", "5073/RA2"]
ce: []
tipo: "presencial"
estado: "borrador"
notebook: "docs/bloques/B01_fundamentos/sesion03_apis_llm.ipynb"
---

# Sesión 03 · Uso de LLMs mediante API

## Objetivos

- Consumir un modelo de lenguaje desde Python mediante una API.
- Gestionar claves con variables de entorno y `.env` local no versionado.
- Diferenciar mensajes de sistema, usuario y asistente.
- Explicar temperatura, `top_p`, límite de salida y aleatoriedad.
- Comparar proveedores sin asumir que sus parámetros o modelos son idénticos.
- Registrar entradas, salidas, latencia, errores y coste estimado.

## Relación curricular

- **MIA RA3:** aplicaciones de PLN y limitaciones.
- **MIA RA2:** utilización de modelos para resolver problemas.
- **PIA RA2:** desarrollo de una aplicación de IA.

## Contenidos

- API, SDK, endpoint, autenticación y cuotas.
- Mensajes y roles.
- Generación determinista y estocástica.
- Temperatura, `top_p`, límites y parada.
- Reintentos, timeouts y gestión de errores.
- Privacidad, retención y coste.
- Adaptador común frente a APIs específicas.

## Temporalización — 120 minutos

| Fase | Duración | Actividad |
|---|---:|---|
| Apertura | 10 min | Analizar una petición HTTP y sus componentes. |
| Desarrollo | 30 min | API, mensajes, parámetros y seguridad. |
| Demostración | 20 min | Cliente Python con proveedor simulado. |
| Práctica guiada | 45 min | Notebook: cliente compatible y experimentos. |
| Cierre y evaluación | 15 min | Comparación de respuestas y checklist de seguridad. |

## Actividades

1. **Configuración segura:** crear un `.env` local y comprobar que no se registra en Git.
2. **Experimento controlado:** repetir una misma petición con diferentes temperaturas.
3. **Comparativa:** documentar una diferencia entre dos proveedores a partir de sus documentaciones oficiales.

## Práctica y notebook

- [Notebook de la sesión](sesion03_apis_llm.ipynb)
- Incluye un modo simulado que funciona sin clave.
- El modo real se activa únicamente si el alumnado configura una variable de entorno local.
- No se almacenan claves, conversaciones reales ni datos personales.

## Materiales y recursos

- Documentación oficial registrada en `FUENTES.md`.
- Python y `os.environ`.
- Opcional: SDK oficial de un proveedor autorizado por el centro.

## Evaluación

- Configura la autenticación sin exponer secretos.
- Explica la función de los principales parámetros.
- Registra un experimento reproducible.
- Identifica al menos un riesgo de coste o privacidad.

## Seguridad, privacidad y costes

Nunca se deben subir claves al notebook ni al repositorio. Las pruebas deben utilizar datos sintéticos o autorizados. Se fijará un presupuesto o límite de uso antes de ejecutar llamadas reales.

## Preguntas frecuentes (FAQ)

??? question "¿Qué diferencia hay entre una API y un modelo?"
    El modelo es el sistema que genera o transforma información. La API es la interfaz que permite a un programa solicitar servicios al modelo.

??? question "¿Qué hace la temperatura?"
    Modifica la distribución de probabilidad utilizada durante la generación. Valores bajos tienden a respuestas más estables; valores altos aumentan la variabilidad, aunque no garantizan creatividad ni calidad.

??? question "¿Temperatura y top-p son lo mismo?"
    No. La temperatura reescala las probabilidades; `top_p` limita el conjunto acumulado de candidatos considerados. Usarlos simultáneamente dificulta atribuir los efectos y debe hacerse con experimentos controlados.

??? question "¿Dónde se debe guardar una clave API?"
    En una variable de entorno o gestor de secretos, nunca en el código, el notebook, el historial de Git ni un mensaje compartido.

??? question "¿Una respuesta de API es reproducible?"
    Solo de forma aproximada. Depende del modelo, parámetros, semilla si está disponible, cambios del proveedor y estado del servicio. Hay que registrar el contexto del experimento.
