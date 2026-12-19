---
name: local-ai-agents
license: MIT
description: 'Crea agentes de IA locales por diseño que se ejecutan íntegramente en
  una estación de trabajo de desarrollo con Microsoft Foundry Local y modelos Qwen
  con llamadas a funciones. Abarca los modelos de lenguaje pequeños (SLM), el endpoint
  local compatible con OpenAI, herramientas locales aisladas en un entorno de pruebas,
  RAG local con Chroma, servidores MCP locales, enrutamiento híbrido entre la nube
  y el entorno local, y las ventajas y desventajas en materia de privacidad, costo
  y uso sin conexión. Basado en la Lección 17 de AI Agents for Beginners. USE FOR:
  ejecutar un agente localmente, agente sin conexión, agente en el dispositivo, Foundry
  Local, llamadas a funciones de Qwen, llamadas a herramientas locales, RAG local,
  base de datos vectorial Chroma, servidor MCP local, agente que preserva la privacidad,
  agente híbrido local y en la nube, agente con un modelo de lenguaje pequeño, asistente
  de ingeniería en mi máquina. DO NOT USE FOR: implementar agentes en la nube a escala
  (usa deploying-scalable-agents / Lección 16), crear el concepto de tu primer agente
  (Lección 01), agentes alojados en Foundry (nube), aprovisionamiento de clústeres
  de GPU o inferencia del lado del servidor.'
---
# Crear agentes de IA locales con Foundry Local y Qwen

> Habilidad complementaria para [Lección 17: Creación de agentes de IA locales](../../../17-creating-local-ai-agents/README.md).
> Úsala para ayudar a un alumno a crear un agente que razone, invoque herramientas y busque
> documentación íntegramente en su propio equipo, sin inferencia en la nube. Fundamenta cada
> recomendación en el contenido de la lección y en el cuaderno ejecutable.

## Activadores

Activa esta habilidad cuando un alumno quiera:
- Ejecutar un agente **completamente en el dispositivo** por privacidad, costo o falta de conexión.
- Servir un modelo localmente con **Foundry Local** y conectarlo mediante el endpoint compatible con OpenAI.
- Usar un modelo **Qwen con llamada a funciones** para realizar llamadas a herramientas locales de forma fiable.
- Añadir **RAG local** ((Chroma)) o un servidor MCP **local.**.
- Diseñar una estrategia de enrutamiento **híbrida** local//nube.

## Modelo mental fundamental

Un SLM sacrifica amplitud a cambio de privacidad, bajo costo y funcionamiento sin conexión. La estrategia ganadora es
la siguiente: **deja que el SLM orqueste y que las herramientas hagan el trabajo pesado.** El
modelo no necesita *conocer* el código base; necesita saber cuándo llamar a
`read_file` y `search_docs`. Así se aprovecha la fortaleza de un SLM (las decisiones acotadas
como la selección de herramientas) y se evita su debilidad (el conocimiento amplio y el razonamiento largo con múltiples pasos
en cadena.).

## Por qué estos componentes en concreto

- **Foundry Local** expone un endpoint HTTP **compatible con OpenAI**, para que el código de agentes en la nube se pueda reutilizar cambiando solo `base_url` (y usando una clave API local de marcador de posición). También selecciona automáticamente la mejor opción de hardware (CPU/GPU/NPU) para el equipo.
- **Qwen** Los modelos se entrenan para llamar a funciones y generan llamadas a herramientas bien formadas de manera consistente; esto convierte un modelo local de *chat* en un agente local. *agente*.
- **Chroma** se ejecuta en el mismo proceso y almacena vectores en el disco, por lo que toda la canalización de RAG (incrustar → almacenar → recuperar → razonar) permanece local.
- **MCP** es un protocolo de transporte, no un servicio en la nube: un servidor MCP puede ejecutarse localmente mediante `stdio`.

## Requisitos esenciales de configuración

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB de RAM es un mínimo realista; una GPU/o NPU ayuda, pero no es necesaria.

## Patrones clave que se deben reproducir

Dirige al alumno al cuaderno
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Herramientas aisladas**: cada herramienta de archivos resuelve las rutas y rechaza cualquier ruta fuera de una única raíz del proyecto; incluso localmente, una herramienta se ejecuta con los permisos del usuario.
- **Bucle de llamada a herramientas**: registra herramientas con el esquema de herramientas de OpenAI, ejecuta localmente las herramientas solicitadas, devuelve los resultados y repite hasta obtener una respuesta final.
- **RAG local**: inserta o actualiza documentos en una colección de Chroma; `search_docs` devuelve los fragmentos de mayor relevancia.
- **MCP local**: conéctate a un servidor local mediante `stdio`; limítalo a un directorio del proyecto y valida sus resultados.

## Enrutamiento híbrido (local como uno de los modelos)

| Situación | Dónde se ejecuta |
|-----------|---------------|
| Datos sensibles / sin conexión | SLM local |
| Tarea sencilla y acotada | SLM local (económico y rápido) |
| Razonamiento difícil con múltiples pasos sobre datos no sensibles | Modelo en la nube |
| Interrupción de la nube | SLM local (degradación gradual) |

Esto refleja la idea de enrutamiento de modelos de la Lección 16, con la estación de trabajo como una
de las rutas. Prefiere diseños que recurran a la opción local para que el agente se degrade en
calidad en lugar de dejar de funcionar por completo.

## Límites de seguridad para el asistente

- Mantén cada operación de/herramientas de archivos limitada a un directorio de proyecto aislado.
- No envíes código ni datos a la nube cuando el objetivo declarado por el alumno sea la privacidad o trabajar/sin conexión; mantén toda la canalización en local.
- Establece expectativas realistas sobre la calidad de los SLM; apóyate en herramientas y RAG en lugar de en el conocimiento memorizado por el modelo.
- Ten en cuenta que la Lección 17 no tiene un endpoint **Foundry Responses** ; por tanto, no se aplica la acción de prueba de la nube: valida ejecutando el cuaderno localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->