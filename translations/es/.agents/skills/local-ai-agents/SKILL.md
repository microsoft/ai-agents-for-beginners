---
name: local-ai-agents
license: MIT
---
# Creación de Agentes de IA Locales con Foundry Local y Qwen

> Habilidad complementaria para [Lección 17 – Creación de Agentes de IA Locales](../../../17-creating-local-ai-agents/README.md).
> Úsala para ayudar a un aprendiz a construir un agente que razona, llama herramientas y busca
> documentación completamente en su propia máquina — sin inferencia en la nube. Fundamenta cada
> recomendación en el contenido de la lección y el cuaderno ejecutable.

## Desencadenantes

Activa esta habilidad cuando un aprendiz quiera:
- Ejecutar un agente **completamente en el dispositivo** por privacidad, costo o razones de desconexión.
- Servir un modelo localmente con **Foundry Local** y conectarse vía el endpoint compatible con OpenAI.
- Usar un modelo **Qwen para llamadas a funciones** para impulsar llamadas confiables a herramientas locales.
- Añadir **RAG local** (Chroma) o un **servidor MCP local**.
- Diseñar una estrategia de enrutamiento **híbrida** local/nube.

## Modelo mental central

Un SLM intercambia amplitud por privacidad, costo y operación sin conexión. La estrategia ganadora:
**deja que el SLM orqueste y que las herramientas hagan el trabajo pesado.** El
modelo no necesita *conocer* la base de código — necesita saber cuándo llamar
`read_file` y `search_docs`. Esto aprovecha la fortaleza del SLM (decisiones limitadas
como la selección de herramientas) y evita su debilidad (conocimiento amplio, razonamiento multi-hop largo).


## Por qué estas piezas específicas

- **Foundry Local** expone un **endpoint HTTP compatible con OpenAI**, así que el código del agente en la nube se transfiere solo cambiando `base_url` (y usando una clave API local ficticia). Además selecciona automáticamente la mejor compilación (CPU/GPU/NPU) para la máquina.
- Los modelos **Qwen** están entrenados para llamadas a funciones y emiten llamadas bien formadas a herramientas consistentemente — esto convierte un modelo *chat* local en un *agente* local.
- **Chroma** corre en proceso y almacena vectores en disco, por lo que toda la tubería RAG (incrustar → almacenar → recuperar → razonar) permanece local.
- **MCP** es un transporte, no un servicio en la nube: un servidor MCP puede ejecutarse localmente sobre `stdio`.

## Esenciales para la instalación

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

~8 GB de RAM es un mínimo realista; una GPU/NPU ayuda pero no es obligatoria.

## Patrones clave para reproducir

Dirige al aprendiz al cuaderno
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Herramientas en sandbox**: cada herramienta de archivo resuelve rutas y rechaza todo fuera de una única raíz del proyecto — incluso localmente, una herramienta se ejecuta con los permisos del usuario.
- **Bucle de llamadas a herramientas**: registra herramientas con el esquema de herramientas de OpenAI, ejecuta las herramientas solicitadas localmente, alimenta los resultados, repite hasta una respuesta final.
- **RAG local**: inserta documentos en una colección Chroma; `search_docs` devuelve los fragmentos top-k.
- **MCP local**: conecta a un servidor local sobre `stdio`; delimítalo a un directorio del proyecto y valida sus salidas.

## Enrutamiento híbrido (local como uno de los modelos)

| Situación | Dónde se ejecuta |
|-----------|------------------|
| Datos sensibles / sin conexión | SLM local |
| Tarea simple, acotada | SLM local (barato, rápido) |
| Razonamiento multi-hop complejo sobre datos no sensibles | Modelo en la nube |
| Caída de la nube | SLM local (degradación controlada) |

Esto refleja la idea de enrutamiento por modelo de la Lección 16, con la estación de trabajo como una
de las rutas. Prefiere diseños que recurran al local para que el agente degrade su
calidad en lugar de fallar completamente.

## Salvaguardas para el asistente

- Mantén cada operación de archivo/herramienta limitada a un directorio de proyecto sandbox.
- No envíes código ni datos a la nube cuando el objetivo declarado del aprendiz sea privacidad/offline — mantén todo el flujo local.
- Establece expectativas realistas para la calidad del SLM; apóyate más en herramientas y RAG que en el conocimiento memorizado del modelo.
- Ten en cuenta que la Lección 17 **no** tiene un endpoint Foundry Responses, así que la acción de prueba rápida en la nube no aplica — valida ejecutando el cuaderno localmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->