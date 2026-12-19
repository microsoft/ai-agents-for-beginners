---
name: deploying-scalable-agents
license: MIT
---
# Implementación de agentes escalables con Microsoft Foundry

> Recurso complementario para [Lección 16: Implementación de agentes escalables](../../../16-deploying-scalable-agents/README.md).
> Úsalo para ayudar a un alumno a llevar un agente del prototipo a una implementación escalable y
> observable en producción. Fundamenta cada recomendación en el contenido de la lección y
> en el cuaderno ejecutable; no inventes API de Foundry.

## Activadores

Activa esta habilidad cuando un alumno quiera:
- Implementar un agente en Microsoft Foundry como agente **alojado** y hacerlo versionado y/observable.
- Elegir entre patrones de implementación **alojados en el cliente, como agente alojado y como flujo de trabajo de agentes** .
- Añadir **enrutamiento de modelos**, **almacenamiento en caché de respuestas**, o **concurrencia limitada** para controlar la latencia y el costo.
- Añadir una **barrera de evaluación** para impedir que se publique una versión defectuosa del agente.
- Añadir un paso de **aprobación con intervención humana** para las acciones de alto riesgo.
- Instrumentar un agente con trazas de **OpenTelemetry** para la observabilidad en producción.
- **Probar** un agente implementado con una prueba rápida posterior a la implementación.

## Modelo mental básico

Un agente de producción consiste principalmente en el esqueleto operativo *que rodea* al modelo (~80%),
no en el modelo mismo. Relaciona cada recomendación con una de estas áreas:

| Área | Del prototipo a producción |
|---------|------------------------|
| Alojamiento | cuaderno → servicio alojado con versiones |
| Identidad | tu `az login` → identidad administrada + RBAC con alcance limitado |
| Estado | en memoria → almacén externo de memoria/de hilos |
| Fallas | rastreo de pila → reintentos, alternativas, alertas |
| Costo | «unos pocos centavos» → seguimiento, enrutamiento, almacenamiento en caché y presupuestos |
| Calidad | evaluación visual → barrera de evaluación automatizada |
| Confianza | tú apruebas → políticas + intervención humana |

## Patrones de implementación (elige uno o combínalos)

1. **Alojado en el cliente** : el ciclo de razonamiento se ejecuta en tu proceso. Control máximo; tú gestionas el escalado y el/estado.
2. **Agente alojado (Foundry Agent Service)** : Foundry aloja el ciclo, almacena los hilos, aplica RBAC y la/seguridad del contenido, y muestra el agente en el portal. Menos control, pero mucha menos carga operativa.
3. **Flujo de trabajo de agentes** : varios agentes y/herramientas se combinan en un grafo con bifurcaciones, nodos de aprobación y puntos de control duraderos.

## Ciclo de vida (el ciclo que lleva un agente a producción)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**La evaluación sin conexión es una barrera, no algo que se deja para después** : una versión no se publica
a menos que supere el umbral. La observabilidad en línea devuelve los fallos reales
al conjunto de pruebas sin conexión.

## Medidas para escalar y reducir costos (por orden de prioridad)

1. **Ajusta el tamaño del modelo** : usa el modelo más pequeño que supere la barrera de evaluación.
2. **Enruta según la complejidad** : un modelo pequeño y/rápido para solicitudes sencillas y uno grande para razonamiento real (clasificador propio o Foundry Model Router).
3. **Almacenamiento en caché** : atiende solicitudes casi duplicadas sin llamar a un modelo.
4. **Diseño sin estado + concurrencia limitada** : externaliza el estado; reintenta con retroceso exponencial.

## Patrones clave que debes reproducir

Dirige al alumno a estos patrones del cuaderno
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Controlador de solicitudes**: caché → enrutamiento según la complejidad → tramo de rastreo → ejecución → caché.
- **Barrera de evaluación**: puntúa un conjunto de pruebas sin conexión; devuelve `pass_rate >= threshold` y solo implementa si es verdadero.
- **Aprobación humana**: `@tool(approval_mode="always_require")` para acciones como los reembolsos elevados.
- **Trazas**: envuelve cada solicitud en `tracer.start_as_current_span(...)` y establece atributos como `routed.model`, `customer.id`.

## Pruebas rápidas de un agente implementado

Tras la implementación, verifica que el punto de conexión realmente responda ((un despliegue marcado como correcto aún puede estar
silencioso)). Usa la [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
acción mediante [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
con el catálogo en [`tests/`](../../../tests/README.md). El ejecutor envía por POST cada
indicador a `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
y comprueba el texto de la respuesta. Usa **Foundry Agent Consumer** en el agente, o
en el proyecto si hay varios agentes. Solicita un token para la audiencia de Foundry.

Combina las barreras: **prueba rápida** (accesible/y con respuesta; cada implementación) → **evaluación
sin conexión** (lo bastante buena para publicarse antes de promoverla) → **evaluación en línea** (cómo
funciona en la práctica, de forma continua).

## Controles empresariales

- **RBAC**: asigna a cada agente alojado una identidad administrada con los mínimos privilegios.
- **MCP en producción**: trata cada servidor MCP como un límite no confiable: fija la versión, limita el alcance de su identidad, valida las salidas, limita la tasa de solicitudes y nunca expongas secretos.

## Directrices para el asistente

- Prefiere el patrón `FoundryChatClient(...)` + `provider.as_agent(...)` canónico utilizado en todo el curso.
- No prometas resultados en Azure en vivo que no hayas verificado; recomienda el flujo de trabajo de pruebas rápidas para confirmar una implementación.
- Mantén vinculados los consejos sobre evaluación y costos: la evaluación fija el nivel mínimo de calidad, y el enrutamiento/y el almacenamiento en caché mantienen los costos cerca de ese nivel mínimo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->