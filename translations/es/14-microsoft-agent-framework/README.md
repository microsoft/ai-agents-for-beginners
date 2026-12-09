# Exploración de Microsoft Agent Framework

![Agent Framework](../../../translated_images/es/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducción

En esta lección veremos:

- Comprender Microsoft Agent Framework: características clave y valor  
- Explorar los conceptos clave de Microsoft Agent Framework
- Patrones avanzados de MAF: flujos de trabajo, middleware y memoria

## Objetivos de aprendizaje

Después de completar esta lección, sabrás cómo:

- Crear agentes de IA listos para producción con Microsoft Agent Framework
- Aplicar las características principales de Microsoft Agent Framework a tus casos de uso agénticos
- Usar patrones avanzados, incluidos flujos de trabajo, middleware y observabilidad

## Ejemplos de código 

Los ejemplos de código de [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se encuentran en este repositorio, en los archivos `xx-python-agent-framework` y `xx-dotnet-agent-framework`.

## Comprender Microsoft Agent Framework

![Introducción al framework](../../../translated_images/es/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) es el framework unificado de Microsoft para crear agentes de IA. Ofrece la flexibilidad necesaria para abordar la gran variedad de casos de uso agénticos que se encuentran tanto en entornos de producción como de investigación, incluidos:

- **Orquestación secuencial de agentes** en escenarios donde se necesitan flujos de trabajo paso a paso.
- **Orquestación concurrente** en escenarios donde los agentes deben completar tareas al mismo tiempo.
- **Orquestación de chat grupal** en escenarios donde los agentes pueden colaborar en una tarea.
- **Orquestación con traspaso** en escenarios donde los agentes se transfieren la tarea entre sí a medida que se completan las subtareas.
- **Orquestación magnética** en escenarios donde un agente administrador crea y modifica una lista de tareas y coordina a los subagentes para completar la tarea.

Para ofrecer agentes de IA en producción, MAF también incluye funcionalidades para:

- **Observabilidad** mediante el uso de OpenTelemetry, donde cada acción del agente de IA —incluidas las invocaciones de herramientas, los pasos de orquestación y los flujos de razonamiento— y la supervisión del rendimiento se pueden consultar en los paneles de Microsoft Foundry.
- **Seguridad** al alojar agentes de forma nativa en Microsoft Foundry, que incluye controles de seguridad como el acceso basado en roles, el manejo de datos privados y la seguridad de contenido integrada.
- **Durabilidad**, ya que los hilos de agentes y los flujos de trabajo pueden pausarse, reanudarse y recuperarse de errores, lo que permite procesos de ejecución más prolongada.
- **Control**, ya que se admiten flujos de trabajo con intervención humana, en los que las tareas se marcan como pendientes de aprobación humana.

Microsoft Agent Framework también se centra en la interoperabilidad mediante:

- **Independencia de la nube**: los agentes pueden ejecutarse en contenedores, en instalaciones locales y en distintas nubes.
- **Independencia del proveedor**: los agentes se pueden crear con el SDK que prefieras, incluidos Azure OpenAI y OpenAI
- **Integración de estándares abiertos**: los agentes pueden utilizar protocolos como Agent-to-Agent(A2A) y Model Context Protocol (MCP) para descubrir y usar otros agentes y herramientas.
- **Complementos y conectores**: se pueden establecer conexiones con servicios de datos y memoria como Microsoft Fabric, SharePoint, Pinecone y Qdrant.

Veamos cómo se aplican estas funcionalidades a algunos de los conceptos principales de Microsoft Agent Framework.

Ejecuta tu código de Microsoft Agent Framework localmente, impleméntalo en Microsoft Foundry como agente alojado o conéctalo a un agente de indicaciones de Foundry. Al usar un agente de indicaciones, Foundry ejecuta la orquestación de ese agente; al implementar un agente alojado, tu código controla la orquestación mientras Foundry administra el alojamiento. Consulta [Tipos de agentes de Microsoft de un vistazo en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para diferenciar la elección de framework de las opciones de entorno de ejecución y alojamiento.

## Conceptos clave de Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/es/agent-components.410a06daf87b4fef.webp)

**Creación de agentes**

La creación de agentes se realiza definiendo el servicio de inferencia (proveedor de LLM), un
conjunto de instrucciones que debe seguir el agente de IA y un `name` asignado.
Instala las dependencias del curso y configura tu proyecto de Microsoft Foundry
siguiendo la [guía de configuración del curso](../00-course-setup/README.md) antes de ejecutar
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

Para un punto de conexión independiente de Azure OpenAI, consulta el [ejemplo de Azure OpenAI de la lección 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Si también usas OpenAI, configura `OPENAI_API_KEY` en tu entorno. `OpenAIChatClient`
usa la API Responses y `OpenAIChatCompletionClient` usa la API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para un punto de conexión de Chat Completions compatible con OpenAI, especifica su URL base y el modelo.
Este ejemplo de [MiniMax](https://platform.minimaxi.com/) también requiere `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos que usan el protocolo A2A, consulta el [ejemplo de A2A de la lección 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ejecución de agentes**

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

Cada ejecución del agente también puede tener opciones para personalizar parámetros como `max_tokens` que usa el agente, `tools` a los que puede llamar el agente y hasta el propio `model` que usa el agente.

Esto es útil en casos en los que se requieren modelos o herramientas específicos para completar la tarea de un usuario.

**Herramientas**

Las herramientas se pueden definir al definir el agente:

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

**Sesiones de agente**

Usa `agent.create_session()` y pasa la misma sesión a cada ejecución para mantener
el estado de la conversación entre turnos. Una ejecución sin sesión no comparte contexto
con una ejecución posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Luego puedes serializar la sesión para almacenarla y usarla más adelante:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware de agente**

Los agentes interactúan con herramientas y LLM para completar las tareas de los usuarios. En determinados escenarios, queremos ejecutar acciones o hacer un seguimiento entre estas interacciones. El middleware de agente nos permite hacerlo mediante:

*Middleware de funciones*

Este middleware nos permite ejecutar una acción entre el agente y una función/herramienta a la que llamará. Un ejemplo de uso sería cuando se quiere registrar una llamada a una función.

En el código siguiente, `next` define si se debe llamar al siguiente middleware o a la función propiamente dicha.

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

Este middleware nos permite ejecutar una acción o registrarla entre el agente y las solicitudes al LLM.

Contiene información importante, como `messages` que se envían al servicio de IA.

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

Como se explicó en la lección `Agentic Memory`, la memoria es un elemento importante para permitir que el agente opere en distintos contextos. MAF ofrece varios tipos de memoria:

*Almacenamiento en memoria*

Esta es la memoria almacenada en las sesiones durante la ejecución de la aplicación.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensajes persistentes*

Esta memoria se usa para almacenar el historial de conversaciones entre distintas sesiones. Se define con `chat_message_store_factory` :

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

Esta memoria se añade al contexto antes de ejecutar los agentes. Puede almacenarse en servicios externos como mem0:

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

La observabilidad es importante para crear sistemas agénticos confiables y fáciles de mantener. MAF se integra con OpenTelemetry para proporcionar trazas y métricas que mejoran la observabilidad.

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

MAF ofrece flujos de trabajo con pasos predefinidos para completar una tarea e incluye agentes de IA como componentes de esos pasos.

Los flujos de trabajo constan de distintos componentes que permiten un mejor control del flujo. También habilitan la **orquestación multiagente** y los **puntos de control** para guardar los estados del flujo de trabajo.

Los componentes principales de un flujo de trabajo son:

**Ejecutores**

Los ejecutores reciben mensajes de entrada, realizan las tareas asignadas y luego producen un mensaje de salida. Esto hace avanzar el flujo de trabajo hacia la finalización de la tarea general. Los ejecutores pueden ser agentes de IA o lógica personalizada.

**Aristas**

Las aristas se usan para definir el flujo de mensajes en un flujo de trabajo. Pueden ser:

*Aristas directas* - Conexiones simples uno a uno entre ejecutores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Aristas condicionales* - Se activan cuando se cumple una condición determinada. Por ejemplo, si no hay habitaciones de hotel disponibles, un ejecutor puede sugerir otras opciones.

*Aristas switch-case* - Enrutan mensajes a distintos ejecutores según las condiciones definidas. Por ejemplo, si un cliente de viajes tiene acceso prioritario, sus tareas se gestionarán mediante otro flujo de trabajo.

*Aristas de bifurcación* - Envían un mensaje a varios destinos.

*Aristas de convergencia* - Recopilan varios mensajes de distintos ejecutores y los envían a un único destino.

**Eventos**

Para mejorar la observabilidad de los flujos de trabajo, MAF ofrece eventos integrados para la ejecución, entre ellos:

- `WorkflowStartedEvent`  - Comienza la ejecución del flujo de trabajo
- `WorkflowOutputEvent` - El flujo de trabajo produce una salida
- `WorkflowErrorEvent` - El flujo de trabajo encuentra un error
- `ExecutorInvokeEvent`  - El ejecutor comienza el procesamiento
- `ExecutorCompleteEvent`  -  El ejecutor termina el procesamiento
- `RequestInfoEvent` - Se emite una solicitud

## Patrones avanzados de MAF

Las secciones anteriores cubren los conceptos clave de Microsoft Agent Framework. A medida que crees agentes más complejos, considera estos patrones avanzados:

- **Composición de middleware**: encadena varios controladores de middleware (registro, autenticación y limitación de frecuencia) mediante middleware de funciones y de chat para controlar con precisión el comportamiento del agente.
- **Puntos de control de flujos de trabajo**: usa eventos y serialización de flujos de trabajo para guardar y reanudar procesos de agentes de larga duración.
- **Selección dinámica de herramientas**: combina RAG sobre descripciones de herramientas con el registro de herramientas de MAF para presentar solo las herramientas pertinentes para cada consulta.
- **Traspaso entre varios agentes**: usa aristas de flujo de trabajo y enrutamiento condicional para coordinar traspasos entre agentes especializados.

## Alojamiento de agentes de LangChain / LangGraph en Microsoft Foundry

Microsoft Agent Framework es **interoperable con otros frameworks**: no estás limitado a agentes escritos con MAF. Si ya tienes un agente creado con **LangChain** o **LangGraph**, puedes ejecutarlo como un **agente alojado en Microsoft Foundry** para que Foundry administre por ti el entorno de ejecución, las sesiones, el escalado, la identidad y los puntos de conexión de protocolo, mientras que la lógica de tu agente permanece en LangGraph.

Esto se hace con el paquete `langchain_azure_ai.agents.hosting`, que expone un grafo de LangGraph compilado a través de los mismos protocolos que usan los agentes alojados en Foundry.

**1. Instala el complemento de alojamiento:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

El complemento `hosting` instala las bibliotecas de protocolo de Foundry: `azure-ai-agentserver-responses` (el punto de conexión `/responses` compatible con OpenAI) y `azure-ai-agentserver-invocations` (el punto de conexión `/invocations` genérico).

**2. Elige un protocolo de alojamiento:**

| Protocolo | Clase de host | Punto de conexión | Usar cuando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Quieres chat compatible con OpenAI, streaming, historial de respuestas e hilos de conversación: la opción predeterminada recomendada para agentes conversacionales. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Necesitas una estructura JSON personalizada, un punto de conexión al estilo webhook o procesamiento no conversacional. |

Como **la API Responses es la API principal para desarrollar agentes en Foundry**, empieza con `ResponsesHostServer` en la mayoría de los casos.

**3. Configura las variables de entorno** (`az login` primero para que `DefaultAzureCredential` pueda autenticarse):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Cuando el agente se ejecute más adelante como agente alojado en Foundry, la plataforma inyectará `FOUNDRY_PROJECT_ENDPOINT` automáticamente.

**4. Expón un agente de LangGraph mediante el protocolo Responses:**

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

Ejecútalo localmente con `python main.py` y luego envía una solicitud de Responses a `http://localhost:8088/responses`.

**Comportamientos clave:**

- **Conversaciones**: los clientes pueden continuar una conversación pasando `previous_response_id` o un identificador `conversation`. Si tu grafo se compila con un punto de control de LangGraph, Foundry vincula el estado de la conversación al punto de control (usa un punto de control duradero en producción; `MemorySaver` es adecuado para pruebas locales).
- **Intervención humana**: si tu grafo usa LangGraph `interrupt()`, `ResponsesHostServer` presenta la interrupción pendiente como un elemento Responses `function_call` / `mcp_approval_request`, y los clientes reanudan con el elemento correspondiente `function_call_output` / `mcp_approval_response`.
- **Implementar en Foundry**: este ejemplo local de `ResponsesHostServer` no es, por sí solo, una plantilla de implementación de Foundry. Para una implementación real, sigue la [guía de inicio rápido de agentes alojados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) actual, selecciona la ruta de LangChain/LangGraph y usa el [ejemplo mantenido de agente alojado en Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). La implementación requiere el rol **Foundry Project Manager** y otros requisitos previos del proyecto; revisa la plantilla antes de aprovisionar recursos.

Una versión local ejecutable de este ejemplo se encuentra en [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para ver el tutorial completo sobre el alojamiento de LangGraph, incluido el protocolo de Invocations, los esquemas de solicitud personalizados y la solución de problemas, consulta [Alojar agentes de LangGraph como agentes alojados de Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ejemplos de código 

Los ejemplos de código de Microsoft Agent Framework se encuentran en este repositorio, en los archivos `xx-python-agent-framework` y `xx-dotnet-agent-framework`.

## ¿Tienes más preguntas sobre Microsoft Agent Framework?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a sesiones de consulta y obtener respuestas a tus preguntas sobre agentes de IA.
## Lección anterior

[Memoria para agentes de IA](../13-agent-memory/README.md)

## Lección siguiente

[Creación de agentes de uso del ordenador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->