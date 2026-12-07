---
name: deploying-scalable-agents
license: MIT
---
# Implementación de agentes escalables con Microsoft Foundry

> Habilidad complementaria para [Lección 16 – Implementación de agentes escalables](../../../16-deploying-scalable-agents/README.md).
> Úsala para ayudar a un alumno a pasar un agente de prototipo a una implementación
> de producción escalable y observable. Fundamenta cada recomendación en el contenido de la lección y
> el cuaderno ejecutable; no inventes API de Foundry.

## Activadores

Activa esta habilidad cuando un alumno quiera:
- Implementar un agente en Microsoft Foundry como **agente hospedado** y hacer que tenga versiones y sea observable.
- Elegir entre los patrones de implementación **alojado en el cliente, agente hospedado y flujo de trabajo de agentes**.
- Añadir **enrutamiento de modelos**, **almacenamiento en caché de respuestas** o **concurrencia acotada** para controlar la latencia y el costo.
- Añadir una **barrera de evaluación** para impedir que se publique una versión defectuosa del agente.
- Añadir un paso de **aprobación con intervención humana** para acciones de alto riesgo.
- Instrumentar un agente con trazas de **OpenTelemetry** para la observabilidad en producción.
- **Probar rápidamente** un agente implementado como barrera rápida posterior a la implementación.

## Modelo mental básico

Un agente de producción consiste en su mayor parte en el esqueleto operativo *alrededor* del modelo (aproximadamente el 80 %),
no en el modelo en sí. Asocia cada recomendación con una de estas preocupaciones:

| Preocupación | De prototipo a producción |
|---------|------------------------|
| Hospedaje | cuaderno → servicio hospedado con versiones |
| Identidad | tu `az login` → identidad administrada + RBAC con ámbito |
| Estado | en memoria → almacén externo de hilos/memoria |
| Errores | rastreo de errores → reintentos, alternativas, alertas |
| Costo | «unos centavos» → seguimiento, enrutamiento, almacenamiento en caché, presupuestos |
| Calidad | evaluación a simple vista → barrera de evaluación automatizada |
| Confianza | tú apruebas → directiva + intervención humana |

## Patrones de implementación (elige uno o combínalos)

1. **Alojado en el cliente** — el bucle de razonamiento se ejecuta en tu proceso. Máximo control; tú gestionas el escalado y el estado.
2. **Agente hospedado (Foundry Agent Service)** — Foundry aloja el bucle, almacena los hilos, aplica RBAC y la seguridad del contenido, y muestra el agente en el portal. Menos control, mucha menos carga operativa.
3. **Flujo de trabajo de agentes** — varios agentes/herramientas se combinan en un grafo con ramificaciones, nodos de aprobación y puntos de control duraderos.

## Ciclo de vida (el ciclo para poner un agente en producción)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**La evaluación sin conexión es una barrera, no algo que se deja para el final** — una versión no se publica
a menos que supere el umbral. La observabilidad en línea devuelve los fallos reales
al conjunto de pruebas sin conexión.

## Palancas de escalado y costo (por orden de prioridad)

1. **Ajusta el tamaño del modelo** — usa el modelo más pequeño que supere la barrera de evaluación.
2. **Enruta según la complejidad** — modelo pequeño/rápido para solicitudes simples, modelo grande para razonamiento real (clasificador propio o Foundry Model Router).
3. **Almacena en caché** — atiende solicitudes casi duplicadas sin llamar a un modelo.
4. **Diseño sin estado + concurrencia acotada** — externaliza el estado; reintenta con espera progresiva.

## Patrones clave que se deben reproducir

Dirige al alumno a estos ejemplos del cuaderno
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Controlador de solicitudes**: caché → enrutamiento según la complejidad → intervalo de traza → ejecución → caché.
- **Barrera de evaluación**: puntúa un conjunto de pruebas sin conexión; devuelve `pass_rate >= threshold` y solo implementa si es true.
- **Aprobación humana**: `@tool(approval_mode="always_require")` para acciones como reembolsos cuantiosos.
- **Trazado**: encapsula cada solicitud en `tracer.start_as_current_span(...)` y establece atributos como `routed.model`, `customer.id`.

## Prueba rápida de un agente implementado

Después de la implementación, comprueba que el punto de conexión realmente responda (una implementación correcta puede seguir
sin responder). Usa la acción [Prueba de humo de IA](https://github.com/marketplace/actions/ai-smoke-test)
mediante [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
con el catálogo de [`tests/`](../../../tests/README.md). El ejecutor envía mediante POST cada
solicitud al punto de conexión `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
y comprueba el texto de la respuesta. Usa **Foundry Agent Consumer** en el agente, o
en el proyecto para varios agentes. Solicita un token para la audiencia de Foundry.

Combina las barreras: **prueba de humo** (accesible y responde, en cada implementación) → **evaluación
sin conexión** (calidad suficiente para publicar, antes de la promoción) → **evaluación en línea** (cómo
funciona en condiciones reales, de forma continua).

## Controles empresariales

- **RBAC**: asigna a cada agente hospedado una identidad administrada con los privilegios mínimos.
- **MCP en producción**: trata cada servidor MCP como un límite que no es de confianza: fija la versión, limita el ámbito de su identidad, valida las salidas, limita la velocidad y nunca expongas secretos.

## Límites para el asistente

- Prefiere el patrón canónico `FoundryChatClient(...)` + `provider.as_agent(...)` que se usa en todo el curso.
- No prometas resultados en Azure en vivo que no hayas verificado; recomienda el flujo de trabajo de prueba rápida para confirmar una implementación.
- Relaciona las recomendaciones sobre evaluación y costo: la evaluación establece el nivel mínimo de calidad; el enrutamiento y el almacenamiento en caché mantienen el costo cerca de ese nivel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->