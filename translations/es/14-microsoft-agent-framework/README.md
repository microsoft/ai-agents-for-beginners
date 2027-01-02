# Exploración de Microsoft Agent Framework

![Agent Framework](../../../translated_images/es/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducción

En esta lección veremos:

- Comprender Microsoft Agent Framework: características clave y valor  
- Explorar los conceptos clave de Microsoft Agent Framework
- Patrones avanzados de MAF: flujos de trabajo, middleware y memoria

## Objetivos de aprendizaje

Al terminar esta lección, sabrás cómo:

- Crear agentes de IA listos para producción con Microsoft Agent Framework
- Aplicar las características principales de Microsoft Agent Framework a tus casos de uso agénticos
- Usar patrones avanzados, incluidos flujos de trabajo, middleware y observabilidad

## Ejemplos de código 

Los ejemplos de código de [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se encuentran en este repositorio, en los archivos `xx-python-agent-framework` y `xx-dotnet-agent-framework` .

## Comprender Microsoft Agent Framework

![Introducción a Agent Framework](../../../translated_images/es/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) es el marco de trabajo unificado de Microsoft para crear agentes de IA. Ofrece la flexibilidad necesaria para abordar la amplia variedad de casos de uso agénticos que se presentan tanto en entornos de producción como de investigación, incluidos:

- **Orquestación secuencial de agentes** en situaciones donde se necesitan flujos de trabajo paso a paso.
- **Orquestación simultánea** en situaciones donde los agentes deben completar tareas al mismo tiempo.
- **Orquestación mediante chat grupal** en situaciones donde los agentes pueden colaborar en una tarea.
- **Orquestación con transferencia** en situaciones donde los agentes se transfieren la tarea entre sí a medida que completan las subtareas.
- **Orquestación magnética** en situaciones donde un agente administrador crea y modifica una lista de tareas y coordina a los subagentes para completarlas.

Para implementar agentes de IA en producción, MAF también incluye funciones de:

- **Observabilidad** mediante OpenTelemetry, que permite supervisar cada acción del agente de IA —incluidas las invocaciones de herramientas, los pasos de orquestación y los flujos de razonamiento— y su rendimiento a través de los paneles de Microsoft Foundry.
- **Seguridad** al alojar agentes de forma nativa en Microsoft Foundry, que incluye controles de seguridad como el acceso basado en roles, la gestión de datos privados y la seguridad de contenido integrada.
- **Durabilidad** ya que los hilos y los flujos de trabajo del agente pueden pausarse, reanudarse y recuperarse de errores, lo que permite procesos de mayor duración.
- **Control** ya que se admiten flujos de trabajo con intervención humana, en los que las tareas se marcan como pendientes de aprobación humana.

Microsoft Agent Framework también se centra en la interoperabilidad mediante:

- **Independencia de la nube** - Los agentes pueden ejecutarse en contenedores, en instalaciones locales y en varias nubes.
- **Independencia del proveedor** - Los agentes se pueden crear con el SDK que prefieras, incluidos Azure OpenAI y OpenAI
- **Integración de estándares abiertos** - Los agentes pueden usar protocolos como Agent-to-Agent(A2A) y Model Context Protocol (MCP) para descubrir y usar otros agentes y herramientas.
- **Complementos y conectores** - Se pueden establecer conexiones con servicios de datos y memoria como Microsoft Fabric, SharePoint, Pinecone y Qdrant.

Veamos cómo se aplican estas funciones a algunos de los conceptos centrales de Microsoft Agent Framework.

Ejecuta tu código de Microsoft Agent Framework localmente, impleméntalo en Microsoft Foundry como agente alojado o conéctalo a un agente de indicaciones de Foundry. Al usar un agente de indicaciones, Foundry ejecuta la orquestación de ese agente; al implementar un agente alojado, tu código se encarga de la orquestación mientras Foundry administra el alojamiento. Consulta [Resumen de los tipos de agentes de Microsoft en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir la elección del marco de trabajo de las opciones de ejecución y alojamiento.

## Conceptos clave de Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/es/agent-components.410a06daf87b4fef.webp)

**Creación de agentes**

La creación de agentes se realiza definiendo el servicio de inferencia (proveedor de LLM), un
conjunto de instrucciones que debe seguir el agente de IA y un `name`.
Instala las dependencias del curso y configura tu proyecto de Microsoft Foundry
con la [guía de configuración del curso](../00-course-setup/README.md) antes de ejecutar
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

Para obtener un punto de conexión independiente de Azure OpenAI, consulta el [ejemplo de Azure OpenAI de la lección 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework también incluye dos clientes de OpenAI. La diferencia entre ellos es a qué
API llaman:

• **`OpenAIChatClient`**: Usa la API Responses, la API más reciente que utiliza este curso para agentes y herramientas.

• **`OpenAIChatCompletionClient`**: Usa la API Chat Completions, la API más antigua de «enviar mensajes y recibir un mensaje» que todavía usan muchas aplicaciones existentes.

En este curso, ambos clientes se conectan a una implementación de modelo en Microsoft Foundry. Se les pasan
y `azure_endpoint` y `credential`, usando los valores `AZURE_OPENAI_ENDPOINT` y
`AZURE_OPENAI_DEPLOYMENT` del [la guía de configuración del curso](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Si no sabes cuál elegir, elige `OpenAIChatClient`. El valor `model` es el
nombre de tu implementación de Foundry, por lo que sigue el
[calendario de retirada de modelos de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
y no el de OpenAI.

Para un punto de conexión de Chat Completions compatible con OpenAI, especifica su URL base y el modelo.
Este [MiniMax](https://platform.minimaxi.com/) ejemplo también requiere `MINIMAX_API_KEY`.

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

Cada ejecución del agente también puede tener opciones para personalizar parámetros como el `max_tokens` que usa el agente, las `tools` que puede invocar el agente e incluso el `model` utilizado para el propio agente.

Esto resulta útil cuando se requieren modelos o herramientas específicos para completar la tarea de un usuario.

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

Usa `agent.create_session()` y pasa la misma sesión a cada ejecución para mantener el
estado de la conversación entre turnos. Una ejecución sin sesión no comparte contexto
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

Los agentes interactúan con herramientas y LLM para completar las tareas de los usuarios. En ciertas situaciones, queremos ejecutar o hacer un seguimiento de acciones durante estas interacciones. El middleware de agente nos permite hacerlo mediante:

*Middleware de funciones*

Este middleware permite ejecutar una acción entre el agente y una herramienta de/función que se va a invocar. Por ejemplo, se puede usar para registrar la llamada a la función.

En el código siguiente, `next` se define si debe llamarse al siguiente middleware o a la función propiamente dicha.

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

Este middleware permite ejecutar o registrar una acción entre el agente y las solicitudes al LLM.

Esto contiene información importante, como las `messages` que se envían al servicio de IA.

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

En la [lección sobre la memoria del agente](../13-agent-memory/README.md), viste por qué importa la memoria:
permite que un agente recuerde lo que le dijiste, para que no tengas que repetirlo.
Microsoft Agent Framework ofrece tres componentes básicos para la memoria, y cada uno
se apoya en el anterior. No necesitas los tres a la vez. Empieza con las sesiones y
añade los demás cuando tu agente los necesite.

*Memoria a corto plazo con sesiones*

Una **sesión** contiene el historial de una conversación. Imagínala como un bloc de notas que el agente
usa mientras conversas. Ya viste las sesiones en la sección Sesiones de agente anterior:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

No hay que configurar nada más. Agent Framework mantiene los mensajes en la sesión
por ti, mediante un **proveedor de historial** (un componente que carga y guarda mensajes)
llamado `InMemoryHistoryProvider`. Este bloc de notas solo dura mientras se ejecuta el programa.

*Guardar una conversación para más adelante*

Para continuar una conversación después de reiniciar la aplicación, guarda la sesión y vuelve a cargarla.
`to_dict()` convierte la sesión, incluido su historial, en datos simples que puedes almacenar como JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

El agente puede responder «Lisboa» porque la sesión restaurada aún contiene los
mensajes anteriores. En una aplicación real, normalmente se guardaría una sesión por usuario en una base de datos,
en lugar de un archivo local.

*Memoria a largo plazo con proveedores de contexto*

A veces, un agente debería recordar un dato a través de *distintas* conversaciones, como el asiento favorito de un
viajero. Un **proveedor de contexto** se encarga de esto. Es una clase pequeña con
dos enlaces que Agent Framework invoca en cada ejecución:

• **`before_run`**: Se ejecuta antes de llamar al modelo. Úsalo para añadir lo que el agente debería recordar, como «Este viajero prefiere un asiento junto a la ventana».

• **`after_run`**: Se ejecuta después de que responde el modelo. Úsalo para detectar datos nuevos que valga la pena conservar.

Aquí tienes un proveedor sencillo que recuerda un tipo de preferencia:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Para usarlo, pasa el proveedor a `as_agent()` con el mismo `client` que creaste al
inicio de esta lección:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

La segunda ejecución inicia una sesión nueva, por lo que no puede ver la primera conversación. El
agente aun así sugiere un asiento junto a la ventana porque `before_run` añadió la preferencia guardada
a sus instrucciones. Las sesiones también siguen funcionando como antes: Agent Framework añade automáticamente su
proveedor de historial integrado, a menos que proporciones uno propio.

Este ejemplo mantiene las preferencias en memoria para todos los usuarios, lo cual está bien para aprender.
En una aplicación real, las guardarías en una base de datos por usuario. Los servicios de memoria listos para usar se integran
de la misma manera. Por ejemplo, el paquete opcional `agent-framework-mem0` el paquete (una versión preliminar
en el momento de redactar este texto) ofrece `Mem0ContextProvider`, que almacena recuerdos en
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilidad de agentes**

La observabilidad es importante para crear sistemas agénticos fiables y fáciles de mantener. MAF se integra con OpenTelemetry para ofrecer trazas y métricas que mejoran la observabilidad.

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

Los flujos de trabajo constan de distintos componentes que permiten controlar mejor el flujo. También permiten la **orquestación multiagente** y el **guardado de puntos de control** para guardar los estados del flujo de trabajo.

Los componentes principales de un flujo de trabajo son:

**Ejecutores**

Los ejecutores reciben mensajes de entrada, realizan las tareas asignadas y luego generan un mensaje de salida. Esto hace avanzar el flujo de trabajo para completar la tarea general. Los ejecutores pueden ser agentes de IA o lógica personalizada.

**Aristas**

Las aristas se usan para definir el flujo de mensajes en un flujo de trabajo. Pueden ser:

*Aristas directas* - Conexiones sencillas de uno a uno entre ejecutores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Aristas condicionales* - Se activan cuando se cumple una condición determinada. Por ejemplo, si no hay habitaciones de hotel disponibles, un ejecutor puede sugerir otras opciones.

*Aristas de selección de caso* - Dirigen mensajes a distintos ejecutores según condiciones definidas. Por ejemplo, si un cliente de viajes tiene acceso prioritario, sus tareas se gestionarán mediante otro flujo de trabajo.

*Aristas de ramificación* - Envían un mensaje a varios destinos.

*Aristas de convergencia* - Recopilan varios mensajes de distintos ejecutores y los envían a un único destino.

**Eventos**

Para mejorar la observabilidad de los flujos de trabajo, MAF ofrece eventos integrados para la ejecución, entre ellos:

- `WorkflowStartedEvent`  - Comienza la ejecución del flujo de trabajo
- `WorkflowOutputEvent` - El flujo de trabajo genera una salida
- `WorkflowErrorEvent` - El flujo de trabajo encuentra un error
- `ExecutorInvokeEvent`  - El ejecutor comienza a procesar
- `ExecutorCompleteEvent`  - El ejecutor termina de procesar
- `RequestInfoEvent` - Se emite una solicitud

## Patrones avanzados de MAF

Las secciones anteriores cubren los conceptos clave de Microsoft Agent Framework. A medida que crees agentes más complejos, considera estos patrones avanzados:

- **Composición de middleware**: Encadena varios controladores de middleware (registro, autenticación y limitación de velocidad) mediante middleware de funciones y de chat para controlar con precisión el comportamiento del agente.
- **Guardado de puntos de control del flujo de trabajo**: Usa los eventos del flujo de trabajo y la serialización para guardar y reanudar procesos de agente de larga duración.
- **Selección dinámica de herramientas**: Combina RAG sobre descripciones de herramientas con el registro de herramientas de MAF para presentar solo las herramientas pertinentes para cada consulta.
- **Transferencia entre varios agentes**: Usa las aristas del flujo de trabajo y el enrutamiento condicional para orquestar transferencias entre agentes especializados.

## Alojamiento de agentes de LangChain / y LangGraph en Microsoft Foundry

Microsoft Agent Framework es **interoperable entre frameworks** — no estás limitado a agentes creados con MAF. Si ya tienes un agente creado con **LangChain** o **LangGraph**, puedes ejecutarlo como un **agente alojado en Microsoft Foundry** para que Foundry gestione el entorno de ejecución, las sesiones, el escalado, la identidad y los puntos de conexión de protocolo, mientras que la lógica de tu agente permanece en LangGraph.

Esto se hace con el `langchain_azure_ai.agents.hosting` paquete, que expone un grafo LangGraph compilado mediante los mismos protocolos que utilizan los agentes alojados en Foundry.

**1. Instala el complemento de alojamiento:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

El `hosting` complemento instala las bibliotecas de protocolo de Foundry: `azure-ai-agentserver-responses` (el `/responses` compatible con OpenAI) y `azure-ai-agentserver-invocations` (el `/invocations` genérico).

**2. Elige un protocolo de alojamiento:**

| Protocolo | Clase de host | Punto de conexión | Cuándo usarlo |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Quieres chat compatible con OpenAI, transmisión en tiempo real, historial de respuestas e hilos de conversación: la opción predeterminada recomendada para agentes conversacionales. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Necesitas una estructura JSON personalizada, un punto de conexión similar a un webhook o procesamiento no conversacional. |

Dado que la **API de Responses es la API principal para el desarrollo de agentes en Foundry**, empieza con `ResponsesHostServer` para la mayoría de los agentes.

**3. Configura las variables de entorno** (`az login` primero para que `DefaultAzureCredential` pueda autenticarse):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Cuando el agente se ejecute más adelante como agente alojado en Foundry, la plataforma inyectará `FOUNDRY_PROJECT_ENDPOINT` automáticamente.

**4. Expón un agente LangGraph mediante el protocolo Responses:**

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

Ejecútalo localmente con `python main.py`, y luego envía una solicitud de Responses a `http://localhost:8088/responses`.

**Comportamientos clave:**

- **Conversaciones**: Los clientes continúan una conversación pasando `previous_response_id` o un `conversation` ID. Si el grafo se compila con un gestor de puntos de control de LangGraph, Foundry vincula el estado de la conversación al punto de control (usa un gestor de puntos de control duradero en producción; `MemorySaver` es suficiente para las pruebas locales).
- **Intervención humana**: Si tu grafo utiliza `interrupt()`, `ResponsesHostServer` expone la interrupción pendiente como un elemento de Responses, y los clientes reanudan la conversación con un `function_call` / `mcp_approval_request` elemento correspondiente `function_call_output` / `mcp_approval_response`.
- **Implementación en Foundry**: Este ejemplo local `ResponsesHostServer` no es por sí solo una plantilla de implementación de Foundry. Para una implementación real, sigue la guía de inicio rápido actual para agentes alojados [Guía de inicio rápido para agentes alojados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecciona la ruta de LangChain/LangGraph y utiliza el ejemplo mantenido de agentes alojados en [Ejemplo de agente alojado en Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)La implementación requiere el rol de **Foundry Project Manager** y requisitos previos adicionales del proyecto; revisa la plantilla antes de aprovisionar recursos.

Puedes encontrar una versión ejecutable local de este ejemplo en [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para ver el tutorial completo sobre el alojamiento de LangGraph, incluido el protocolo Invocations, los esquemas de solicitud personalizados y la solución de problemas, consulta [Alojar agentes LangGraph como agentes alojados en Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ejemplos de código 

Los ejemplos de código de Microsoft Agent Framework se encuentran en este repositorio, en `xx-python-agent-framework` y `xx-dotnet-agent-framework` archivos.

## ¿Tienes más preguntas sobre Microsoft Agent Framework?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.
## Lección anterior

[Memoria para agentes de IA](../13-agent-memory/README.md)

## Siguiente lección

[Creación de agentes de uso del ordenador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->