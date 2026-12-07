# Registro de cambios

Todos los cambios importantes del curso **AI Agents for Beginners** se documentan en este archivo.

## [Publicado] — 2026-12-07

### Añadido

- **Instrucciones para iniciar sesión en Azure con una cuenta personal** en [Configuración del curso](./00-course-setup/README.md), incluidas la selección del inquilino, la asignación opcional de un inquilino, el acceso al proyecto Foundry, la verificación de la configuración y la solución de problemas de autenticación.
- **Ejemplos ejecutables de agentes de indicaciones de Foundry y del entorno de ejecución de Copilot** en la lección 02, junto con instrucciones para comparar agentes de indicaciones, hospedados y otros tipos de agentes de Microsoft.
- **Dependencias remotas A2A opcionales** en la [lección 11](./11-agentic-protocols/README.md), separadas de la instalación predeterminada del curso porque el cuaderno de flujo de trabajo muestra la colaboración en proceso.
- **Corrección del ejemplo de viajes simultáneos de la lección 08** para que el planificador funcione de manera independiente, cada respuesta transmitida se etiquete con el ID de su ejecutor y la guía coincida con el gráfico de ramificación del cuaderno y explique cuándo usar una dependencia secuencial.

### Cambiado

- **Actualización de la descripción general del curso y las pautas de aprendizaje** en el README principal y la [Guía de estudio](./STUDY_GUIDE.md), aclarando las rutas de Foundry, Azure OpenAI directo y proveedores locales, y añadiendo enlaces a los requisitos previos de las lecciones.
- **Estandarización de la autenticación para los cuadernos de Python Agent Framework respaldados por Foundry** con credenciales de Azure CLI, compatibilidad opcional con la selección de inquilino y comprobaciones previas prácticas. No se incluyen configuraciones activas ni credenciales de Azure.
- **Actualización de las versiones fijadas de las dependencias del SDK** y documentación por separado del adaptador y el SDK A2A opcionales en `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migración del servidor MCP de la lección 11 a la API MCP SDK 2.x `MCPServer`**, actualización de su cliente directo para `streamable_http_client` y aislamiento del conjunto de dependencias MCP 1.x de la demostración de Chainlit. El ejemplo del protocolo muestra el progreso y la solicitud de información sin notificaciones obsoletas de muestreo o registro iniciadas por el servidor.
- **Corrección de las instrucciones de autorización de las pruebas de humo** para usar Foundry Agent Consumer para la identidad de carga de trabajo en lugar del rol Foundry User del desarrollador.

### Validación y limitaciones

- Los conjuntos actuales de dependencias de la raíz y de Chainlit aislado se resolvieron correctamente con `pip install --dry-run`; los índices de paquetes publicados confirmaron que las versiones fijadas de Agent Framework, Azure y MCP son las actuales.
- Seis pruebas del almacén de eventos MCP superaron. Una ejecución de integración de bucle local con MCP SDK 2.3.0 enumeró las herramientas, aceptó una solicitud de información, ejecutó las tres herramientas del servidor y recibió devoluciones de llamada de progreso; el gráfico de viajes simultáneos también superó con Agent Framework Core 1.26.0 usando agentes de prueba locales.
- La validación activa anterior abarcó diez cuadernos básicos de Python Agent Framework y los ejemplos de agente de indicaciones y entorno de ejecución de la lección 02, con cinco pruebas específicas de autenticación superadas. Es anterior a la actualización actual de dependencias y no demuestra que todos los cuadernos funcionen con las versiones fijadas actuales.
- El par de paquetes A2A opcionales superó las comprobaciones de dependencias y la construcción del cliente local. No se probó la interoperabilidad A2A remota.
- No se probaron en un entorno activo el inicio de sesión con una cuenta personal, la ejecución de Foundry hospedado, las ejecuciones de cuadernos respaldadas por Azure, el flujo de trabajo de conexión Bing de la lección 08 ni la implementación de agentes hospedados; el flujo de trabajo de la lección 08 se probó con agentes de prueba locales.
- No se añadieron configuraciones ni credenciales de proyectos activos, y no se modificaron los archivos de traducción.

## [Publicado] — 2026-12-02

### Añadido

- **Descripción general de los tipos de agentes de Microsoft** en la [lección 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tablas comparativas de agentes declarativos y de motor personalizado de Microsoft 365 Copilot, así como agentes de indicaciones, de indicaciones basados en voz y hospedados de Microsoft Foundry; instrucciones sobre el entorno de ejecución de Microsoft Copilot harness (versión preliminar); una guía para elegir y tres preguntas de comprobación de conocimientos.
- **Enlaces cruzados** desde la [lección 01](./01-intro-to-ai-agents/README.md), la [lección 14](./14-microsoft-agent-framework/README.md) y la [lección 16](./16-deploying-scalable-agents/README.md), además de enlaces a la ingeniería de contexto y la memoria en las lecciones 12 y 13.

### Cambiado

- **Las instrucciones sobre servicios de la lección 02** ahora usan Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service), eliminan la afirmación general de que está en versión preliminar pública, distinguen la pila V2 del curso de los ejemplos heredados del SDK de subprocesos y ejecuciones, e incluyen enlaces a la documentación actual.
- **Las instrucciones de hospedaje de la lección 16** ahora distinguen entre administrar la orquestación en un agente hospedado y la orquestación administrada por Foundry en un agente de indicaciones. No se recomienda la versión preliminar de Microsoft Copilot harness para cargas de trabajo de producción.
- **Las correcciones basadas en fuentes actuales** incluyen Work IQ Dev Tools como la ruta recomendada de programación profesional para los escenarios de agentes declarativos de Microsoft 365 admitidos, y la opción de Copilot Studio para crear un agente con tecnología de harness a partir de uno de harness estándar.

### Notas y limitaciones conocidas

- Los flujos de trabajo declarativos de Foundry (versión preliminar) se retiraron el **1 de diciembre de 2026**; la descripción general remite a las instrucciones de migración y orquestación basada en código de Microsoft Agent Framework.
- Fuentes consultadas el **2 de diciembre de 2026**. Los ejemplos de código, los cuadernos, las dependencias y CI no se modificaron. Co-op Translator se encargará de las traducciones y las imágenes traducidas después de la fusión.

## [Publicado] — 2026-07-14

Esta versión migra el curso para dejar de usar dos modelos que se acaban de declarar obsoletos, migra los cuadernos restantes de las lecciones a la API estable de Microsoft Agent Framework y valida los cuadernos de Python con una implementación activa de Microsoft Foundry.

### Cambiado

- **Se dejaron de usar modelos obsoletos (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tanto `gpt-4.1` como `gpt-4.1-mini` están ahora obsoletos (fecha de retirada anunciada: **14 de octubre de 2026**). Se reemplazaron todas las referencias del curso (documentación, `.env.example`, cuadernos y ejemplos de Python/.NET) por `gpt-5-mini`, que no está obsoleto. El ejemplo de enrutamiento de modelos de la lección 16 mantiene el contraste entre un modelo pequeño y uno grande mediante `gpt-5-nano` (pequeño) y `gpt-5-mini` (grande). Se dejaron intencionalmente sin modificar los archivos de terceros incluidos ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), el texto histórico de GitHub Models y las notas sobre capacidades de la habilidad `azure-openai-to-responses`.
- **El cuaderno de transferencia de la lección 14 se migró a la API estable.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ahora usa `agent_framework.orchestrations.HandoffBuilder` con `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, transmisión basada en `event.type` y `FoundryChatClient` (en reemplazo de los símbolos `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` eliminados antes de la versión 1.0).
- **El cuaderno de intervención humana de la lección 14 se migró a la API estable.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ahora hace una pausa mediante `ctx.request_info(...)` + `@response_handler` (en reemplazo de `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, que se eliminaron), se construye con `WorkflowBuilder(start_executor=..., output_executors=[...])`, dirige la salida estructurada mediante `default_options={"response_format": ...}` y usa una respuesta programada para que el cuaderno se ejecute sin supervisión (sin un `input()` bloqueante).
- **Configuración del entorno** ([.env.example](../../.env.example)): se cambiaron los nombres de las implementaciones del modelo a `gpt-5-mini`; se añadieron `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (enrutamiento de la lección 16) y `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, que faltaba (browser-use de la lección 15).
- **Dependencias** ([requirements.txt](../../requirements.txt)): se fijaron `agent-framework`, `agent-framework-foundry` y `agent-framework-openai` en `~=1.10.0` para obtener un conjunto coherente y validado (la versión 1.11.0 introduce cambios experimentales incompatibles en las interfaces que usan estas lecciones).

### Notas y limitaciones conocidas

- **Validado con Microsoft Foundry activo.** Los cuadernos de Python se ejecutaron sin interfaz con `nbconvert` en un proyecto de Microsoft Foundry usando `gpt-5-mini` (y `gpt-5-nano` para el enrutamiento de la lección 16). Implemente modelos equivalentes que no estén obsoletos en su propio proyecto; los cuadernos leen el nombre de la implementación de `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algunas lecciones aún requieren recursos adicionales.** La lección 05 necesita Azure AI Search; el flujo de trabajo de fundamentación en Bing de la lección 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) necesita una conexión a Bing y herramientas hospedadas de Microsoft Foundry Agent Service; la lección 13 (Cognee) y la lección 17 (Foundry Local) necesitan sus propios entornos de ejecución.

## [Publicado] — 2026-07-13

Esta versión añade dos lecciones nuevas que completan el recorrido de implementación —escalar los agentes hasta Microsoft Foundry y reducirlos a una sola estación de trabajo—, además de una canalización de pruebas de humo, navegación del curso renovada, nuevas habilidades para estudiantes y una marca actualizada.

### Añadido

- **Lección 16 — Implementación de agentes escalables con Microsoft Foundry.** Nueva lección [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) y cuaderno ejecutable [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) para crear un agente de atención al cliente de producción (herramientas, RAG, memoria, enrutamiento de modelos, almacenamiento en caché de respuestas, aprobación humana, una puerta de evaluación y seguimiento con OpenTelemetry), con diagramas Mermaid de desarrollo/implementación/entorno de ejecución, una comprobación de conocimientos, una tarea y un desafío.
- **Lección 17 — Creación de agentes de IA locales con Foundry Local y Qwen.** Nueva lección [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) y cuaderno [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) para crear un asistente de ingeniería que funciona íntegramente en el dispositivo (llamadas a funciones de Qwen mediante Foundry Local, herramientas de archivos aisladas, RAG local con Chroma y MCP local opcional), con diagramas de funcionamiento solo local/local-RAG/llamadas a herramientas, una comprobación de conocimientos, una tarea y un desafío.
- **Canalización de pruebas de humo.** Nuevo flujo de trabajo [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), además de catálogos por lección en [tests/](./tests/README.md) para los agentes implementables de las lecciones 01, 04, 05 y 16, con un README de índice que relaciona cada catálogo con su lección y el nombre del agente hospedado. La lección 16 incorpora una sección «Validación de un agente implementado con pruebas de humo»; las lecciones 01/04/05 incorporan una referencia opcional a las pruebas de humo.
- **Habilidades para estudiantes.** Nuevas habilidades de agente en `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (que recopila las instrucciones de las lecciones 16 y 17) y [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cómo validar los ejemplos de cuaderno con una configuración activa de Microsoft Foundry / Azure OpenAI).
- **Ejecutor de validación de cuadernos.** Nuevo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) que ejecuta todos los cuadernos de Python sin interfaz con `nbconvert` e imprime una matriz de APROBADO/FALLIDO (además de `results.json`). Detecta automáticamente la raíz del repositorio y Python, excluye de forma predeterminada los cuadernos que no son del curso (`.venv`, `site-packages`, `translations`, recursos de plantillas de habilidades) y los cuadernos `.NET`, y admite `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` y `-Python`.
- **Navegación del curso.** Se añadieron enlaces a las lecciones anterior y siguiente en las lecciones 11–15 (que antes no los tenían) para enlazar todo el curso del 00 al 18 en ambas direcciones.
- **Nuevas miniaturas.** Miniaturas para las lecciones 16 y 17, además de una imagen social del repositorio actualizada [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ahora anuncia las dos nuevas lecciones y la URL `aka.ms/ai-agents-beginners`).
- **Dependencias** ([requirements.txt](../../requirements.txt)): se añadieron `foundry-local-sdk` y `chromadb` para la lección 17.

### Cambiado

- Tabla de lecciones del **[README.md](./README.md) principal**: las lecciones 16 y 17 ahora enlazan a su contenido (antes indicaban «Próximamente»); se actualizó la imagen del repositorio a `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: se añadieron las lecciones 16 y 17 a la guía detallada y a las rutas de aprendizaje, además de una sección «Validación de agentes implementados con pruebas de humo».
- **[AGENTS.md](./AGENTS.md)**: se actualizó el número y la descripción de las lecciones (00–18), se añadió una sección de validación con pruebas de humo y se agregaron ejemplos de nombres de muestras de las lecciones 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: «Lección anterior» ahora apunta a la lección 17 (antes apuntaba a la lección 15), completando la cadena.
- **Referencias a modelos estandarizadas para modelos no obsoletos.** Se reemplazaron todas las referencias a `gpt-4o` / `gpt-4o-mini` en todo el curso (documentación, `.env.example`, notebooks y ejemplos de Python/.NET) por `gpt-4.1-mini` — `gpt-4o` (todas las versiones) dejará de estar disponible en 2026. El ejemplo de enrutamiento de modelos de la Lección 16 mantiene un contraste entre modelos pequeños y grandes mediante `gpt-4.1-mini` (pequeño) y `gpt-4.1` (grande). Los notebooks de Python ahora seleccionan el modelo a partir de variables de entorno (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) en lugar de codificar directamente el nombre de un modelo.

### Notas y limitaciones conocidas

- **Autorización de las pruebas de humo.** Configure los secretos de Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) y asigne la identidad de carga de trabajo **Foundry Agent Consumer** en cada agente de destino, o en el ámbito del proyecto al probar varios agentes. La identidad del flujo de trabajo no necesita el rol **Foundry User** del desarrollador. Consulte [tests/README.md](./tests/README.md).
- **La Lección 17 solo se ejecuta localmente.** No tiene un endpoint de Foundry Responses, así que la acción de prueba de humo no se aplica; valídela ejecutando el notebook en su estación de trabajo.

## [Publicado] — 2026-07-06

Esta versión migra el curso a la **API Azure OpenAI Responses**, estandariza los nombres de los productos como **Microsoft Foundry** y **Microsoft Agent Framework (MAF)**, retira GitHub Models, actualiza las versiones del SDK y agrega contenido nuevo sobre modelos locales y sobre el alojamiento de otros frameworks en Foundry.

### Agregado

- **Habilidad de migración** — Se instaló la Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) en `.agents/skills/`, junto con sus referencias y el script de análisis.
- **Foundry Local (ejecutar modelos en el dispositivo)** — Nueva sección «Proveedor alternativo: Foundry Local» en [00-course-setup/README.md](./00-course-setup/README.md), que abarca la instalación (`winget` / `brew`), `foundry model run`, el `foundry-local-sdk` y la conexión de `FoundryLocalManager` con Microsoft Agent Framework mediante `OpenAIChatClient`.
- **Alojamiento de agentes de LangChain / LangGraph en Microsoft Foundry** — Nueva sección en [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) y un ejemplo ejecutable [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) que usa `langchain-azure-ai[hosting]` y `ResponsesHostServer` (el protocolo `/responses`), basado en [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nueva sección «Ejemplo del mundo real: Microsoft Project Opal» en [15-browser-use/README.md](./15-browser-use/README.md) que presenta Opal como un agente empresarial para usar computadoras y lo relaciona con conceptos del curso (participación humana, confianza/seguridad, planificación, Skills).
- **Segundo ejemplo de Python para la Lección 02** — Se agregó [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulte «Cambios», migrado del notebook anterior de Semantic Kernel) y se incluyó un enlace en el README de la lección.
- Se agregó la sección **Modelos y proveedores** a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Cambios

- **Chat Completions → Responses API (Python).** Los ejemplos que llamaban directamente al modelo se migraron de Chat Completions a la Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando el cliente `OpenAI` con el endpoint estable de Azure OpenAI `/openai/v1/` (sin `api_version`). Entre los ejemplos afectados se incluyen:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — el tutorial completo sobre llamadas a funciones (el esquema de la herramienta se aplanó al formato Responses y los resultados de las herramientas se devuelven como `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models está obsoleto (dejará de estar disponible en **julio de 2026**) y no admite la Responses API. Todas las rutas de código de GitHub Models se convirtieron a Azure OpenAI / Microsoft Foundry en los ejemplos de Python y .NET:
  - Python: notebooks de flujos de trabajo de la Lección 08 (`01`–`03`), Lección 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentación complementaria `.md`, y los notebooks de flujos de trabajo de dotNET de la Lección 08/`.md` (`01`–`03`) ahora usan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` con `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** El `02-semantic-kernel.ipynb` anterior se reescribió para usar Microsoft Agent Framework con Azure OpenAI (Responses API) y se renombró como `02-python-agent-framework-azure-openai.ipynb`.
- **Estandarización en `FoundryChatClient` + `as_agent`.** El README y el código de los notebooks que hacían referencia a `AzureAIProjectAgentProvider` se estandarizaron según el patrón canónico utilizado en la Lección 01 y en los ejemplos propios del framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` con `provider.as_agent(...)`. Se actualizó en los README y notebooks de las Lecciones 02–14 (por ejemplo, la memoria de la Lección 13, todos los notebooks de la Lección 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nombres de productos.** Se cambiaron en todo el contenido en inglés:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Sin cambios: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» y los nombres de las variables de entorno.)
- **Dependencias** ([requirements.txt](../../requirements.txt)):
  - Se fijaron las versiones de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Se fijó la versión de `openai>=1.108.1` (mínima para la Responses API).
  - Se eliminó `azure-ai-inference` (solo se usaba en los ejemplos migrados de GitHub Models).
- **Configuración del entorno** ([.env.example](../../.env.example)): se eliminaron las variables de GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); se agregaron `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` y `AZURE_OPENAI_API_KEY` opcional; se actualizaron los nombres para usar Microsoft Foundry.
- **Documentación** — Se actualizaron [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) y [STUDY_GUIDE.md](./STUDY_GUIDE.md) para reflejar lo anterior (variables de entorno de configuración, fragmento de verificación, orientación sobre proveedores y nombres).

### Eliminado

- Se eliminaron de la documentación de configuración los pasos de incorporación y las variables de entorno de GitHub Models (reemplazados por Azure OpenAI / Microsoft Foundry).

### Seguridad y privacidad (limpieza para compartir públicamente)

- Se borraron los resultados de ejecución de notebooks de Jupyter que exponían un **ID real de suscripción de Azure**, nombres de grupos de recursos y de recursos, y un ID de conexión de Bing, además de **rutas de archivos locales y nombres de usuario** de desarrolladores, en:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Se verificó que no queden claves de API, tokens, ID de suscripción ni rutas personales en el contenido en inglés bajo seguimiento (las referencias a `GITHUB_TOKEN` que permanecen corresponden al token de GitHub Actions en los flujos de trabajo y al PAT del servidor GitHub MCP en la configuración de la Lección 11; ambos son legítimos y no están relacionados con GitHub Models).

### Notas y limitaciones conocidas

- **No se ejecutaron ni compilaron.** Estos son ejemplos educativos actualizados para que las API y los nombres sean correctos; no se ejecutaron contra recursos activos de Azure y los ejemplos de .NET no se compilaron en este entorno. Valídelos con su propia implementación de Microsoft Foundry / Azure OpenAI.
- **La implementación del modelo debe admitir la Responses API.** Use una implementación como `gpt-4.1-mini`, `gpt-4.1` o un modelo `gpt-5.x`. Los modelos anteriores admiten las funciones básicas de Responses, pero no todas las características.
- **Versión de Agent Framework.** Los ejemplos están dirigidos a la versión más reciente de MAF (`>=1.10.0`). La llamada canónica para crear un agente es `client.as_agent(...)`; las API se validaron con la documentación publicada del framework y una compilación instalada. Si fija una versión diferente, confirme que los métodos estén disponibles (`as_agent` frente a `create_agent`).
- **El notebook 04 del flujo de trabajo de la Lección 08** conserva intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`) porque usa herramientas alojadas de Microsoft Foundry Agent Service (fundamentación con Bing, intérprete de código); ya se basa en Responses.
- **Implementación predeterminada de .NET.** Dos ejemplos de flujos de trabajo dotNET de la Lección 08 tenían antes codificado directamente un modelo específico; ahora usan `AZURE_OPENAI_DEPLOYMENT` de forma predeterminada (`gpt-4.1-mini`). Si un ejemplo depende de entradas multimodales o de visión, configure `AZURE_OPENAI_DEPLOYMENT` con un modelo adecuado.
- **Foundry Local** expone un endpoint **Chat Completions** compatible con OpenAI y está pensado para el desarrollo local; use Azure OpenAI / Microsoft Foundry para disponer del conjunto completo de características de la Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->