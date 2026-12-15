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

## Apuntes

### 1. Anatomía de una llamada

Una aplicación cliente reúne credenciales, modelo, instrucciones, historial y opciones; serializa una petición HTTPS; el proveedor aplica autenticación, cuotas y políticas; y devuelve texto o contenido estructurado junto a metadatos de uso. La aplicación debe manejar errores y no asumir que dos proveedores aceptan exactamente los mismos campos.

```mermaid
sequenceDiagram
  participant U as Usuario
  participant A as Aplicación Python
  participant P as Proveedor
  U->>A: Mensaje
  A->>P: HTTPS + modelo + mensajes + opciones
  P-->>A: Respuesta + uso + estado
  A-->>U: Resultado validado
```

### 2. Mensajes y estado

Las APIs conversacionales suelen representar mensajes con roles como `system`/`developer`, `user` y `assistant`; las herramientas pueden tener roles o campos propios. Los nombres, prioridades, formatos y capacidades cambian entre APIs. La conversación no «vive» necesariamente en el modelo: normalmente la aplicación vuelve a enviar el historial relevante en cada petición.

### 3. Parámetros de generación

- **Temperatura:** reescala logits antes del muestreo; baja suele concentrar la distribución, alta la aplana.
- **Top-p:** muestrea desde el conjunto mínimo de tokens cuya probabilidad acumulada alcanza *p*.
- **Límite de salida:** restringe longitud, uso y latencia; el nombre del parámetro varía (`max_tokens`, `max_output_tokens`, etc.).
- **Parada y formato:** algunos servicios ofrecen secuencias de parada, JSON o esquemas. Hay que comprobar compatibilidad por modelo.
- **Semilla:** si existe, puede hacer resultados más reproducibles dentro de ciertos límites; no garantiza identidad entre versiones o proveedores.

No se recomienda ajustar temperatura y top-p a la vez sin un diseño experimental. En clasificación, extracción y tareas estrictas interesa medir exactitud y validez, no perseguir una configuración universal.

### 4. Robustez de una integración

Una integración de aula debería incluir timeout, manejo de errores de autenticación/cuota/servidor, reintento limitado con espera, registro de latencia y uso, límite de gasto y evaluación de salida. Los reintentos indiscriminados pueden duplicar coste; las operaciones con efectos secundarios requieren idempotencia.

### 5. Seguridad y privacidad

La clave es un secreto: variable de entorno o gestor de secretos; nunca notebook, Git, captura o log. Revisar términos, retención, ubicación y políticas del proveedor. En pruebas usar datos sintéticos. No hay que afirmar que una API «no entrena con tus datos» sin verificar el contrato y configuración aplicables en ese momento.

## Ejemplo resuelto · coste aproximado

Supongamos, solo como ejemplo didáctico, que una tarifa hipotética es 0,40 €/millón de tokens de entrada y 1,20 €/millón de salida. Una llamada con 2.500 tokens de entrada y 500 de salida cuesta `2.500×0,40/1.000.000 + 500×1,20/1.000.000 = 0,0016 €`. La tarifa real depende del modelo y puede cambiar; no usar este ejemplo para presupuestar producción.

## Ejercicios

1. Dibuja el trayecto de una petición desde el navegador hasta el proveedor y de vuelta. Indica dónde protegerías la clave.
2. Explica qué factor variarías para lograr respuestas más estables en una extracción de campos; diseña una prueba con cinco casos.
3. Calcula el coste didáctico de 100 peticiones como la del ejemplo resuelto.
4. Diseña una política de manejo para: 401, 429, timeout y error 5xx. Indica cuáles reintentarías y con qué límite.
5. **Reto:** escribe un adaptador Python que permita sustituir el proveedor sin cambiar la lógica de la aplicación; enumera qué diferencias no consigue ocultar.

### Soluciones orientativas

1. La clave debe quedar del lado servidor/entorno seguro, no en JavaScript del navegador ni en un notebook público. La respuesta se valida antes de mostrarse o persistirse.
2. Probaría temperatura baja y fija (si la API la admite), manteniendo modelo, prompt y datos. Métrica: exactitud de campos, JSON válido y abstención correcta.
3. `100 × 0,0016 € = 0,16 €`, sin incluir otros costes ni redondeos comerciales.
4. 401: no reintentar hasta corregir credencial; 429: respetar `Retry-After` y limitar intentos; timeout: reintento acotado si la operación es segura; 5xx: espera exponencial con jitter y límite.
5. Puede ocultar transporte, modelo y forma básica de `generate`, pero no iguala capacidades, roles, límites, precios, privacidad, formato estructurado o semantics de parámetros.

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

- [OpenAI · text generation / Responses API](https://developers.openai.com/api/docs/guides/text).
- [Anthropic · prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).
- [Mistral AI · documentación oficial](https://docs.mistral.ai/).
- Estas interfaces son APIs vivas: revisar modelo recomendado, nombres de parámetros, límites y precios justo antes de impartir.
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

??? question "¿Los mismos nombres de parámetros significan lo mismo entre proveedores?"
    No necesariamente. Un adaptador ayuda a ordenar la aplicación, pero hay que consultar la documentación por proveedor y probar equivalencia de comportamiento.

??? question "¿Qué debe hacerse ante un error 429?"
    Comprobar límites y cuota, respetar la indicación de espera si existe y reintentar un número limitado de veces con backoff. No hacer un bucle inmediato que aumente carga y coste.
