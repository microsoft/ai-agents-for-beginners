# Explorando Microsoft Agent Framework

![Agent Framework](../../../translated_images/es/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducción

Esta lección cubrirá:

- Comprender Microsoft Agent Framework: características clave y valor  
- Explorar los conceptos clave de Microsoft Agent Framework
- Patrones avanzados de MAF: flujos de trabajo, middleware y memoria

## Objetivos de aprendizaje

Después de completar esta lección, sabrás cómo:

- Construir agentes de IA listos para producción usando Microsoft Agent Framework
- Aplicar las características principales de Microsoft Agent Framework a tus casos de uso agenticos
- Usar patrones avanzados que incluyen flujos de trabajo, middleware y observabilidad

## Ejemplos de código 

Los ejemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se pueden encontrar en este repositorio en los archivos `xx-python-agent-framework` y `xx-dotnet-agent-framework`.

## Comprendiendo Microsoft Agent Framework

![Framework Intro](../../../translated_images/es/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) es el marco unificado de Microsoft para construir agentes de IA. Ofrece la flexibilidad para abordar la amplia variedad de casos de uso agenticos que se ven tanto en entornos de producción como de investigación, incluyendo:

- **Orquestación secuencial de agentes** en escenarios donde se necesitan flujos de trabajo paso a paso.
- **Orquestación concurrente** en escenarios donde los agentes deben completar tareas al mismo tiempo.
- **Orquestación de chat en grupo** en escenarios donde los agentes pueden colaborar juntos en una tarea.
- **Orquestación de traspaso** en escenarios donde los agentes pasan la tarea unos a otros a medida que se completan las subtareas.
- **Orquestación magnética** en escenarios donde un agente gestor crea y modifica una lista de tareas y maneja la coordinación de subagentes para completar la tarea.

Para entregar agentes de IA en producción, MAF también incluye características para:

- **Observabilidad** mediante el uso de OpenTelemetry donde cada acción del agente de IA, incluyendo invocación de herramientas, pasos de orquestación, flujos de razonamiento y monitoreo de desempeño a través de los paneles de Microsoft Foundry.
- **Seguridad** alojando agentes nativamente en Microsoft Foundry que incluye controles de seguridad como acceso basado en roles, manejo de datos privados y seguridad de contenido integrada.
- **Durabilidad** ya que los hilos y flujos de trabajo del agente pueden pausar, reanudar y recuperarse de errores, lo que permite procesos de mayor duración.
- **Control** ya que se soportan flujos de trabajo con intervención humana donde las tareas se marcan como requeridas de aprobación humana.

Microsoft Agent Framework también está enfocado en ser interoperable mediante:

- **Ser independiente de la nube** - Los agentes pueden ejecutarse en contenedores, localmente y a través de múltiples nubes diferentes.
- **Ser independiente del proveedor** - Los agentes pueden crearse a través de tu SDK preferido, incluyendo Azure OpenAI y OpenAI.
- **Integrar estándares abiertos** - Los agentes pueden utilizar protocolos como Agent-to-Agent (A2A) y Model Context Protocol (MCP) para descubrir y usar otros agentes y herramientas.
- **Plugins y conectores** - Se pueden establecer conexiones con servicios de datos y memoria como Microsoft Fabric, SharePoint, Pinecone y Qdrant.

Veamos cómo estas características se aplican a algunos de los conceptos centrales de Microsoft Agent Framework.

Ejecuta tu código de Microsoft Agent Framework localmente, despliegalo en Microsoft Foundry como un agente alojado o conéctalo a un agente de aviso de Foundry. Usar un agente de aviso significa que Foundry ejecuta la orquestación de ese agente; desplegar un agente alojado significa que tu código controla la orquestación mientras Foundry gestiona el alojamiento. Revisa [tipos de agentes de Microsoft en resumen en la Lección 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-de-microsoft-en-un-vistazo) para separar tu elección de marco de las opciones de tiempo de ejecución y hosting.

## Conceptos clave de Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/es/agent-components.410a06daf87b4fef.webp)

**Creando agentes**

La creación de agentes se realiza definiendo el servicio de inferencia (Proveedor de LLM), un
conjunto de instrucciones para que el agente de IA siga, y un `name` asignado.
Instala las dependencias del curso y configura tu proyecto en Microsoft Foundry
usando la [guía de configuración del curso](../00-course-setup/README.md) antes de ejecutar
estos ejemplos.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Para un endpoint independiente de Azure OpenAI, consulta el [ejemplo de Azure OpenAI de la Lección 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Si también usas OpenAI, configura `OPENAI_API_KEY` en tu entorno. `OpenAIChatClient`
usa la API de respuestas y `OpenAIChatCompletionClient` usa la API de chat completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para un endpoint compatible con chat completions de OpenAI, especifica su URL base y modelo.
Este ejemplo de [MiniMax](https://platform.minimaxi.com/) también requiere `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos usando el protocolo A2A, consulta el [ejemplo A2A de la Lección 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ejecutando agentes**

Usa `agent.run()` para obtener una respuesta completa. Para recibir actualizaciones a medida que llegan,
itera sobre `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada ejecución del agente también puede tener opciones para personalizar parámetros como `max_tokens` usados por el agente, `tools` que el agente puede llamar, e incluso el `model` mismo usado para el agente.

Esto es útil en casos donde modelos o herramientas específicas son requeridas para completar la tarea del usuario.

**Herramientas**

Las herramientas pueden definirse tanto al definir el agente:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

y también al ejecutar el agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesiones de agentes**

Usa `agent.create_session()` y pasa la misma sesión a cada ejecución para mantener
el estado de la conversación entre turnos. Una ejecución sin sesión no comparte contexto
con una ejecución posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Luego puedes serializar la sesión para almacenarla para uso posterior:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware del agente**

Los agentes interactúan con herramientas y LLMs para completar las tareas de los usuarios. En ciertos escenarios, queremos ejecutar o rastrear entre estas interacciones. El middleware del agente nos permite hacer esto a través de:

*Middleware de función*

Este middleware nos permite ejecutar una acción entre el agente y una función/herramienta que va a llamar. Un ejemplo de cuándo se usaría es cuando quieres hacer un registro (logging) en la llamada a la función.

En el código a continuación `next` define si se debe llamar al siguiente middleware o a la función real.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware de chat*

Este middleware nos permite ejecutar o registrar una acción entre el agente y las solicitudes entre el LLM.

Contiene información importante como las `messages` que se están enviando al servicio de IA.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Memoria del agente**

Como se cubrió en la lección `Agentic Memory`, la memoria es un elemento importante para permitir que el agente opere sobre diferentes contextos. MAF ofrece varios tipos diferentes de memorias:

*Almacenamiento en memoria*

Esta es la memoria almacenada en sesiones durante el tiempo de ejecución de la aplicación.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensajes persistentes*

Esta memoria se usa para almacenar el historial de la conversación a través de diferentes sesiones. Se define usando el `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Memoria dinámica*

Esta memoria se añade al contexto antes de que se ejecuten los agentes. Estas memorias pueden almacenarse en servicios externos como mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Observabilidad del agente**

La observabilidad es importante para construir sistemas agenticos confiables y mantenibles. MAF se integra con OpenTelemetry para proporcionar trazas y métricas para mejor observabilidad.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Flujos de trabajo

MAF ofrece flujos de trabajo que son pasos predefinidos para completar una tarea e incluyen agentes de IA como componentes de esos pasos.

Los flujos de trabajo están compuestos por diferentes componentes que permiten un mejor control del flujo. Los flujos de trabajo también permiten la **orquestación multiagente** y el **punto de control** para guardar estados del flujo de trabajo.

Los componentes principales de un flujo de trabajo son:

**Ejecutores**

Los ejecutores reciben mensajes de entrada, realizan sus tareas asignadas y luego producen un mensaje de salida. Esto mueve el flujo de trabajo hacia la finalización de la tarea mayor. Los ejecutores pueden ser agentes de IA o lógica personalizada.

**Aristas**

Las aristas se usan para definir el flujo de mensajes en un flujo de trabajo. Estas pueden ser:

*Aristas directas* - Conexiones simples uno a uno entre ejecutores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Aristas condicionales* - Se activan después de que se cumple cierta condición. Por ejemplo, cuando no hay habitaciones de hotel disponibles, un ejecutor puede sugerir otras opciones.

*Aristas switch-case* - Enrutan mensajes a diferentes ejecutores según condiciones definidas. Por ejemplo, si un cliente de viaje tiene acceso prioritario, sus tareas serán manejadas a través de otro flujo de trabajo.

*Aristas de dispersión* - Envía un mensaje a múltiples destinos.

*Aristas de convergencia* - Recoge múltiples mensajes de diferentes ejecutores y los envía a un destino.

**Eventos**

Para proporcionar mejor observabilidad en los flujos de trabajo, MAF ofrece eventos incorporados para la ejecución, incluyendo:

- `WorkflowStartedEvent`  - Comienza la ejecución del flujo de trabajo
- `WorkflowOutputEvent` - El flujo de trabajo produce una salida
- `WorkflowErrorEvent` - El flujo de trabajo encuentra un error
- `ExecutorInvokeEvent`  - El ejecutor comienza a procesar
- `ExecutorCompleteEvent`  - El ejecutor termina de procesar
- `RequestInfoEvent` - Se emite una petición

## Patrones avanzados de MAF

Las secciones anteriores cubren los conceptos clave de Microsoft Agent Framework. Al construir agentes más complejos, aquí hay algunos patrones avanzados a considerar:

- **Composición de middleware**: encadena múltiples manejadores de middleware (registro, autenticación, limitación de tasa) usando middleware de función y chat para control detallado del comportamiento del agente.
- **Punto de control en flujos de trabajo**: usa eventos del flujo de trabajo y serialización para guardar y reanudar procesos de agente de larga duración.
- **Selección dinámica de herramientas**: combina RAG sobre descripciones de herramientas con el registro de herramientas de MAF para presentar solo herramientas relevantes por consulta.
- **Traspaso multiagente**: usa aristas de flujo de trabajo y enrutamiento condicional para orquestar traspasos entre agentes especializados.

## Hospedando agentes LangChain / LangGraph en Microsoft Foundry

Microsoft Agent Framework es **interoperable con frameworks** — no estás limitado a agentes escritos con MAF. Si ya tienes un agente construido con **LangChain** o **LangGraph**, puedes ejecutarlo como un **agente alojado en Microsoft Foundry** para que Foundry gestione el tiempo de ejecución, sesiones, escalabilidad, identidad y puntos finales de protocolo para ti, mientras tu lógica de agente permanece en LangGraph.

Esto se hace con el paquete `langchain_azure_ai.agents.hosting`, que expone un grafo LangGraph compilado sobre los mismos protocolos que usan los agentes alojados en Foundry.

**1. Instala el extra de hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

El extra `hosting` instala las bibliotecas de protocolo de Foundry: `azure-ai-agentserver-responses` (el endpoint compatible con OpenAI `/responses`) y `azure-ai-agentserver-invocations` (el endpoint genérico `/invocations`).

**2. Elige un protocolo de hosting:**

| Protocolo | Clase Host | Endpoint | Úsalo cuando |
|----------|-----------|----------|------------|
| **Respuestas** | `ResponsesHostServer` | `/responses` | Deseas chat compatible con OpenAI, streaming, historial de respuestas y encadenamiento de conversación — el valor predeterminado recomendado para agentes conversacionales. |
| **Invocaciones** | `InvocationsHostServer` | `/invocations` | Necesitas una forma JSON personalizada, un endpoint estilo webhook o procesamiento no conversacional. |

Debido a que **la API de Respuestas es la API principal para desarrollo estilo agente en Foundry**, comienza con `ResponsesHostServer` para la mayoría de los agentes.

**3. Configura variables de entorno** (`az login` primero para que `DefaultAzureCredential` pueda autenticarse):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Cuando el agente se ejecute más tarde como agente alojado en Foundry, la plataforma inyectará `FOUNDRY_PROJECT_ENDPOINT` automáticamente.

**4. Expón un agente LangGraph sobre el protocolo de Respuestas:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Ejecútalo localmente con `python main.py`, luego envía una solicitud de Respuestas a `http://localhost:8088/responses`.

**Comportamientos clave:**

- **Conversaciones**: Los clientes continúan una conversación pasando `previous_response_id` o un ID `conversation`. Si tu grafo está compilado con un LangGraph checkpoint, Foundry asocia el estado de la conversación al checkpoint (usa un checkpoint durable en producción; `MemorySaver` está bien para pruebas locales).
- **Intervención humana**: Si tu grafo usa LangGraph `interrupt()`, `ResponsesHostServer` muestra la interrupción pendiente como un ítem de Respuestas `function_call` / `mcp_approval_request`, y los clientes reanudan con un `function_call_output` / `mcp_approval_response` correspondiente.
- **Despliega en Foundry**: Usa Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, requiere Docker), luego `azd provision` y `azd deploy`. Desplegar agentes alojados requiere el rol **Foundry Project Manager**.

Una versión ejecutable de este ejemplo se encuentra en [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para la guía completa (protocolo Invocations, esquemas de solicitud personalizados y solución de problemas), consulta [Hospedar agentes LangGraph como agentes alojados en Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ejemplos de código 

Los ejemplos de código para Microsoft Agent Framework se pueden encontrar en este repositorio en los archivos `xx-python-agent-framework` y `xx-dotnet-agent-framework`.

## ¿Tienes más preguntas sobre Microsoft Agent Framework?

Únete al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para encontrarte con otros aprendices, asistir a horas de oficina y resolver tus preguntas sobre Agentes de IA.
## Lección anterior

[Memoria para Agentes de IA](../13-agent-memory/README.md)

## Siguiente lección

[Construyendo Agentes de Uso de Computadora (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->