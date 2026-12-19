# Registro de cambios

Todos los cambios importantes en el **AI Agents for Beginners** curso se documentan en este archivo.

## [Released] — 2026-12-07

### Añadido

- **Instrucciones para iniciar sesión en Azure con una cuenta personal** en [Configuración del curso](./00-course-setup/README.md), incluida la selección del inquilino, la fijación opcional del inquilino, el acceso al proyecto de Foundry, la verificación de la configuración y la solución de problemas de autenticación.
- **Ejemplos ejecutables de agentes de indicaciones de Foundry y del arnés de Copilot** en la lección 02, junto con indicaciones que comparan los agentes de indicaciones, alojados y otros tipos de agentes de Microsoft.
- **Dependencias remotas A2A opcionales** en [la lección 11](./11-agentic-protocols/README.md), separadas de la instalación predeterminada del curso porque el cuaderno de flujo de trabajo demuestra la colaboración en el mismo proceso.
- **Se corrigió el ejemplo de viajes concurrentes de la lección 08** para que el planificador funcione de forma independiente, cada respuesta transmitida se etiquete con el ID de su ejecutor y la guía coincida con el grafo de ramificación del cuaderno y explique cuándo usar una dependencia secuencial.

### Modificado

- **Se actualizaron la descripción general del curso y las orientaciones de aprendizaje** en el README principal y la [Guía de estudio](./STUDY_GUIDE.md), aclarando las rutas de Foundry, Azure OpenAI directo y proveedor local, y enlazando los requisitos previos de las lecciones.
- **Se estandarizó la autenticación de los cuadernos de Python de Agent Framework que usan Foundry** mediante credenciales de Azure CLI, con selección opcional del inquilino y comprobaciones previas útiles. No se incluyen configuraciones ni credenciales de Azure activas.
- **Se actualizaron las versiones fijadas de las dependencias del SDK predeterminado** y se documentaron por separado en `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Se migró el servidor MCP de la lección 11 al SDK MCP 2.x `MCPServer` API**, se actualizó su cliente directo para `streamable_http_client`, y se aisló el conjunto de dependencias MCP 1.x de la demostración de Chainlit. El ejemplo del protocolo muestra el progreso y la solicitud de información sin notificaciones obsoletas de muestreo o registro iniciadas por el servidor.
- **Se corrigieron las indicaciones de autorización de las pruebas de humo** para usar Foundry Agent Consumer para la identidad de carga de trabajo, en lugar del rol Foundry User del desarrollador.

### Validación y limitaciones

- Los conjuntos actuales de dependencias raíz y de Chainlit aislado se resolvieron correctamente con `pip install --dry-run`; los índices de paquetes publicados confirmaron que las versiones fijadas de Agent Framework, Azure y MCP son las actuales.
- Seis pruebas del almacén de eventos MCP pasaron. Una ejecución de integración de bucle local con MCP SDK 2.3.0 enumeró las herramientas, aceptó la solicitud de información, ejecutó las tres herramientas del servidor y recibió devoluciones de llamada de progreso; el grafo de viajes concurrentes también pasó con Agent Framework Core 1.26.0 usando agentes de prueba locales.
- La validación activa anterior abarcó diez cuadernos principales de Python de Agent Framework y los ejemplos de agentes de indicaciones y arnés de la lección 02; cinco pruebas de autenticación específicas también pasaron. Es anterior a la actualización actual de dependencias y no demuestra que todos los cuadernos pasen con las versiones fijadas actuales.
- El par de paquetes A2A opcionales superó las comprobaciones de dependencias y la construcción local del cliente. No se probó la interoperabilidad A2A remota.
- No se probaron en vivo el inicio de sesión con una cuenta personal, la ejecución de Foundry alojada, las ejecuciones de cuadernos respaldadas por Azure, el flujo de conexión a Bing de la lección 08 ni la implementación de agentes alojados; el flujo de la lección 08 se probó con agentes locales.
- No se añadieron configuraciones ni credenciales de proyectos activos, y no se modificaron los archivos de traducción.

## [Released] — 2026-12-02

### Añadido

- **Descripción general de los tipos de agentes de Microsoft** en [la lección 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tablas comparativas de agentes declarativos de Microsoft 365 Copilot,/agentes de motor personalizado y agentes de indicaciones, de indicaciones por voz y alojados de Microsoft Foundry; el arnés de Copilot de Microsoft (versión preliminar) orientación sobre el tiempo de ejecución; una guía para elegir y tres preguntas para comprobar los conocimientos.
- **Enlaces cruzados** desde [la lección 01](./01-intro-to-ai-agents/README.md), [la lección 14](./14-microsoft-agent-framework/README.md), y [la lección 16](./16-deploying-scalable-agents/README.md), además de enlaces a ingeniería de contexto y memoria en las lecciones 12 y 13.

### Modificado

- **La orientación sobre servicios de la lección 02** ahora usa Microsoft Foundry Agent Service (antes Azure AI Agent Service), elimina la afirmación general de que está en versión preliminar pública, distingue la pila V2 del curso de los ejemplos heredados del SDK de thread/run y enlaza la documentación actual.
- **La orientación sobre alojamiento de la lección 16** ahora distingue entre asumir la orquestación en un agente alojado y la orquestación administrada por Foundry en un agente de indicaciones. No se recomienda el arnés de Copilot de Microsoft en versión preliminar para cargas de trabajo de producción.
- **Las correcciones basadas en fuentes actuales** incluyen Work IQ Dev Tools como la ruta recomendada de desarrollo profesional para los escenarios compatibles de agentes declarativos de Microsoft 365, y la opción de Copilot Studio para crear un agente con tecnología de arnés a partir de un agente de arnés estándar.

### Notas y limitaciones conocidas

- Los flujos de trabajo declarativos de Foundry (en versión preliminar) se retiraron el **1 de diciembre de 2026**; ; la descripción general remite a la orquestación basada en código de Microsoft Agent Framework y a la orientación para la migración.
- Fuentes consultadas el **2 de diciembre de 2026**. Los ejemplos de código, cuadernos, dependencias y CI no han cambiado. Las traducciones y las imágenes traducidas quedan a cargo de Co-op Translator después de la fusión.

## [Released] — 2026-07-14

Esta versión deja de usar dos modelos recién declarados obsoletos, migra los cuadernos restantes de las lecciones a la API estable de Microsoft Agent Framework y valida los cuadernos de Python frente a una implementación activa de Microsoft Foundry.

### Modificado

- **Se dejó de usar modelos obsoletos (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tanto `gpt-4.1` como `gpt-4.1-mini` ahora están obsoletos (fecha de retiro publicada **14 de octubre de 2026**). Se sustituyeron todas las referencias del curso (documentación, `.env.example`, cuadernos y ejemplos de Python/.NET) por el modelo no obsoleto `gpt-5-mini`. El ejemplo de enrutamiento de modelos de la lección 16 mantiene un pequeño contraste entre/y grande usando `gpt-5-nano` (pequeño) y `gpt-5-mini` (grande). Los archivos de terceros incluidos ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), el texto histórico de GitHub Models y las `azure-openai-to-responses` notas de capacidades de la skill se dejaron sin cambios intencionalmente.
- **Cuaderno de transferencia de la lección 14 migrado a la API estable.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ahora usa `agent_framework.orchestrations.HandoffBuilder` con transmisión basada en `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, y `FoundryChatClient` (en sustitución de los elementos eliminados anteriores a la versión 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` símbolos).
- **Cuaderno de intervención humana de la lección 14 migrado a la API estable.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ahora se pausa mediante `ctx.request_info(...)` + `@response_handler` (en sustitución de los elementos eliminados `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), se compila con `WorkflowBuilder(start_executor=..., output_executors=[...])`, procesa la salida estructurada mediante `default_options={"response_format": ...}`y usa una respuesta programada para que el cuaderno se ejecute sin supervisión (sin bloqueos `input()`).
- **Configuración del entorno** ([.env.example](../../.env.example)): se cambiaron los nombres de las implementaciones de modelos a `gpt-5-mini`; se añadió `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Enrutamiento de la lección 16) y el elemento que faltaba anteriormente `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Uso del navegador en la lección 15).
- **Dependencias** ([requirements.txt](../../requirements.txt)): se fijaron las versiones de `agent-framework`, `agent-framework-foundry`, y `agent-framework-openai` a `~=1.10.0` para obtener un conjunto coherente y validado (La versión 1.11.0 incluye cambios experimentales incompatibles en las superficies que usan estas lecciones).

### Notas y limitaciones conocidas

- **Validado con Microsoft Foundry activo.** Los cuadernos de Python se ejecutaron sin interfaz gráfica con `nbconvert` frente a un proyecto de Microsoft Foundry usando `gpt-5-mini` (y `gpt-5-nano` para el enrutamiento de la lección 16). Implementa modelos equivalentes no obsoletos en tu propio proyecto; los cuadernos leen el nombre de la implementación desde `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algunas lecciones siguen necesitando recursos adicionales.** La lección 05 requiere Azure AI Search; el flujo de fundamentación en Bing de la lección 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) requiere una conexión a Bing y herramientas alojadas de Microsoft Foundry Agent Service; Cognee, de la lección 13, (Cognee) y (Foundry Local) de la lección 17 requieren sus propios entornos de ejecución.

## [Released] — 2026-07-13

Esta versión añade dos lecciones nuevas que completan la trayectoria de implementación —escalado de agentes con Microsoft Foundry y reducción a una sola estación de trabajo—, además de una canalización de pruebas de humo, una navegación del curso actualizada, nuevas habilidades para el alumnado y una imagen de marca renovada.

### Añadido

- **Lección 16: Implementación de agentes escalables con Microsoft Foundry.** Nueva lección [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) y cuaderno ejecutable [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) para crear un agente de atención al cliente de producción (herramientas, RAG, memoria, enrutamiento de modelos, almacenamiento en caché de respuestas, aprobación humana, una etapa de evaluación y seguimiento con OpenTelemetry), con diagramas Mermaid del entorno de desarrollo,/implementación/y tiempo de ejecución, una comprobación de conocimientos, una tarea y un desafío.
- **Lección 17: Creación de agentes de IA locales con Foundry Local y Qwen.** Nueva lección [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) y cuaderno [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) para crear un asistente de ingeniería que funciona completamente en el dispositivo (llamadas a funciones de Qwen mediante Foundry Local, herramientas de archivos en entorno aislado, RAG local con Chroma y MCP local opcional), con diagramas solo locales de / RAG local / y llamadas a herramientas, una comprobación de conocimientos, una tarea y un desafío.
- **Canalización de pruebas de humo.** Nuevo [flujo de trabajo](https://github.com/marketplace/actions/ai-smoke-test) de AI Smoke Test [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) además de catálogos por lección en [tests/](./tests/README.md) para los agentes implementables de las lecciones 01, 04, 05 y 16, con un README de índice que asigna cada catálogo a su lección y al nombre del agente alojado. La lección 16 incorpora una sección «Validación de un agente implementado con pruebas de humo»; las lecciones 01/04/y 05 incorporan una referencia opcional a las pruebas de humo.
- **Habilidades para el alumnado.** Nuevas Agent Skills en `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (que recopilan las orientaciones de las lecciones 16 y 17), y [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (sobre cómo validar los ejemplos de cuaderno con un Microsoft Foundry activo / y una configuración de Azure OpenAI).
- **Ejecutor de validación de cuadernos.** Nuevo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) que ejecuta todos los cuadernos de Python sin interfaz gráfica con `nbconvert` e imprime una matriz de APROBADO/y SUSPENDIDO (además de `results.json`). Detecta automáticamente la raíz del repositorio y Python, y excluye los cuadernos que no pertenecen al curso (`.venv`, `site-packages`, `translations`, así como los recursos de plantillas de skills) y `.NET` los cuadernos de forma predeterminada, y admite `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, además de `-Python`.
- **Navegación del curso.** Se añadieron enlaces a las lecciones anterior y siguiente para las lecciones 11–15/que antes faltaban (para que todo el curso se encadene del 00 al 18 en ambas direcciones.) Miniaturas nuevas
- **Miniaturas de las lecciones 16 y 17, además de una imagen social del repositorio renovada.** images [repo-thumbnailv3.png/que ahora anuncia las dos lecciones nuevas y la](./images/repo-thumbnailv3.png) (URL `aka.ms/ai-agents-beginners` Dependencias).
- **requirements.txt** ([: se añadieron](../../requirements.txt))y `foundry-local-sdk` para la lección 17. `chromadb` Modificado

### README.md

- **Principal [README.md](./README.md)** tabla de lecciones: las lecciones 16 y 17 ahora enlazan a su contenido (antes indicadas como «Próximamente»); la imagen del repositorio se actualizó a `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: se añadieron las lecciones 16 y 17 a la guía detallada de cada lección y a las rutas de aprendizaje, así como una sección «Validación de agentes implementados con pruebas de humo».
- **[AGENTS.md](./AGENTS.md)**: se actualizó el número de lecciones/descripción (00–18), se añadió una sección de validación con pruebas de humo y se añadieron ejemplos de nombres de muestras de las lecciones 16/y 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "La «Lección anterior» ahora apunta a la lección 17 (antes era la lección 15), con lo que se completa la secuencia.
- **Referencias de modelos estandarizadas para modelos no obsoletos.** Se reemplazaron todas las `gpt-4o` / `gpt-4o-mini` referencias en todo el curso (documentación, `.env.example`, cuadernos de Python/.NET y ejemplos) por `gpt-4.1-mini` — `gpt-4o` (todas las versiones) se retirará en 2026. El ejemplo de enrutamiento de modelos de la lección 16 mantiene un contraste pequeño/grande mediante `gpt-4.1-mini` (pequeño) y `gpt-4.1` (grande). Los cuadernos de Python ahora seleccionan el modelo a partir de variables de entorno (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) en lugar de codificar directamente el nombre del modelo.

### Notas y limitaciones conocidas

- **Prueba de humo de autorización.** Configura los secretos de Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) y asigna la identidad de carga de trabajo **Foundry Agent Consumer** a cada agente de destino, o en el ámbito del proyecto cuando se prueban varios agentes. La identidad del flujo de trabajo no necesita el rol de **Foundry User** . Consulta [las pruebas/README.md](./tests/README.md).
- **La lección 17 es solo local.** No tiene un punto de conexión de Foundry Responses, por lo que la acción de prueba de humo no se aplica; valídala ejecutando el cuaderno en tu estación de trabajo.

## [Released] — 2026-07-06

Esta versión migra el curso a la **Azure OpenAI Responses API**, estandariza los nombres de los productos como **Microsoft Foundry** y el **Microsoft Agent Framework (MAF)**, retira GitHub Models, actualiza las versiones del SDK y añade contenido nuevo sobre modelos locales y el alojamiento de otros frameworks en Foundry.

### Añadido

- **Habilidad de migración** : se instaló la [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) habilidad de agente (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) en `.agents/skills/`, incluidos sus archivos de referencia y el script de análisis.
- **Foundry Local (ejecutar modelos en el dispositivo)** : nueva sección «Proveedor alternativo: Foundry Local» en [00-course-setup/README.md](./00-course-setup/README.md) que cubre la instalación (`winget` / `brew`), `foundry model run`, el `foundry-local-sdk`y la conexión `FoundryLocalManager` con Microsoft Agent Framework mediante `OpenAIChatClient`.
- **Alojamiento de LangChain / y agentes de LangGraph en Microsoft Foundry** : nueva sección en [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) además de un ejemplo ejecutable [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) que usa `langchain-azure-ai[hosting]` y `ResponsesHostServer` (el `/responses` protocolo), basado en [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** : nueva sección «Ejemplo del mundo real: Microsoft Project Opal» en [15-browser-use/README.md](./15-browser-use/README.md) que presenta Opal como un agente empresarial de uso del equipo y lo relaciona con conceptos del curso (interacción humana, confianza/seguridad, planificación y habilidades).
- **Segundo ejemplo de Python de la lección 02** : se añadió [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulta «Modificado»: migrado desde el cuaderno anterior de Semantic Kernel) y enlazado en el README de la lección.
- **Modelos y proveedores** sección añadida a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modificado

- **Chat Completions → Responses API (Python).** Los ejemplos que llamaban directamente al modelo se migraron de Chat Completions a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando el `OpenAI` cliente con el punto de conexión estable de Azure OpenAI `/openai/v1/` punto de conexión (sin `api_version`). Entre los ejemplos afectados se incluyen:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) : el recorrido completo por las llamadas a funciones (el esquema de la herramienta se adaptó al formato de Responses, y los resultados de las herramientas se devuelven como `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models está obsoleto (y se retirará en **julio de 2026**) y no es compatible con Responses API. Todas las rutas de código de GitHub Models se convirtieron a Azure OpenAI / Microsoft Foundry en los ejemplos de Python y .NET:
  - Python: cuadernos de flujo de trabajo de la lección 08 (`01`–`03`), lección 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` y la documentación complementaria `.md` y los cuadernos de flujo de trabajo dotNET de la lección 08/`.md` (`01`–`03`) ahora usan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` con `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** El anterior `02-semantic-kernel.ipynb` se reescribió para usar Microsoft Agent Framework con Azure OpenAI (Responses API) y se le cambió el nombre a `02-python-agent-framework-azure-openai.ipynb`.
- **Estandarización en `FoundryChatClient` + `as_agent`.** El código del README y de los cuadernos que hacía referencia a `AzureAIProjectAgentProvider` se estandarizó según el patrón canónico usado en la lección 01 y en los propios ejemplos del framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` con `provider.as_agent(...)`. Se actualizó en los README y cuadernos de las lecciones 02–14 (por ejemplo, la memoria de la lección 13 y todos los cuadernos de la lección 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nombres de productos.** Se cambiaron en todo el contenido en inglés:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Sin cambios: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» y los nombres de variables de entorno.)
- **Dependencias** ([requirements.txt](../../requirements.txt)):
  - Se fijó `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Se fijó `openai>=1.108.1` (el mínimo requerido para Responses API).
  - Se eliminó `azure-ai-inference` (solo se usaba en los ejemplos migrados de GitHub Models).
- **Configuración del entorno** ([.env.example](../../.env.example)): se eliminaron las variables de GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); se añadieron `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`y `AZURE_OPENAI_API_KEY`opcional; se actualizaron los nombres para usar Microsoft Foundry.
- **Documentación** : se actualizaron [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)y [STUDY_GUIDE.md](./STUDY_GUIDE.md) para reflejar lo anterior (las variables de entorno de configuración, el fragmento de verificación, las indicaciones sobre proveedores y los nombres).

### Eliminado

- Los pasos de incorporación y las variables de entorno de GitHub Models de la documentación de configuración (sustituidos por Azure OpenAI / Microsoft Foundry).

### Seguridad / Privacidad (limpieza del contenido compartido públicamente)

- Se borraron los resultados de ejecución de los cuadernos de Jupyter que filtraban un **ID de suscripción de Azure**, grupo de recursos / nombres de recursos e ID de conexión de Bing, además de **rutas de archivos locales y nombres de usuario del desarrollador**, en:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Se verificó que no queden claves de API, tokens, ID de suscripción ni rutas personales en el contenido en inglés bajo seguimiento (las `GITHUB_TOKEN` referencias que permanecen corresponden al token de GitHub Actions en los flujos de trabajo y al PAT del servidor MCP de GitHub en la configuración de la lección 11; ambos son legítimos y no están relacionados con GitHub Models).

### Notas y limitaciones conocidas

- **No ejecutados/ni compilados.** Son ejemplos educativos actualizados para que los nombres de API/sean correctos; no se ejecutaron con recursos reales de Azure y los ejemplos de .NET no se compilaron en este entorno. Valídalos con tu propio despliegue de Microsoft Foundry / Azure OpenAI.
- **El despliegue del modelo debe ser compatible con Responses API.** Usa un despliegue como `gpt-4.1-mini`, `gpt-4.1`, o un `gpt-5.x` modelo. Los modelos más antiguos admiten la funcionalidad básica de Responses, pero no todas las características.
- **Versión de agent-framework.** Los ejemplos usan la versión más reciente de MAF (`>=1.10.0`). La llamada canónica para crear un agente es `client.as_agent(...)`; las API se validaron con la documentación publicada del framework y una compilación instalada. Si fijas otra versión, confirma que los métodos estén disponibles (`as_agent` frente a `create_agent`).
- **El cuaderno de flujo de trabajo 04 de la lección 08** conserva intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`) porque usa herramientas alojadas de Microsoft Foundry Agent Service (fundamentación de Bing, intérprete de código); ya está basado en Responses.
- **.NET: despliegue predeterminado.** Dos ejemplos de flujo de trabajo dotNET de la lección 08 codificaban anteriormente un modelo específico; ahora usan como predeterminado `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Si un ejemplo depende de entradas multimodales de/visión, configura `AZURE_OPENAI_DEPLOYMENT` con un modelo adecuado.
- **Foundry Local** expone un punto de conexión compatible con OpenAI **Chat Completions** y está pensado para el desarrollo local; usa Azure OpenAI / Microsoft Foundry para disponer del conjunto completo de funciones de Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->