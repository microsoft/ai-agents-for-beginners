# Creación de aplicaciones multiagente con el flujo de trabajo de Microsoft Agent Framework

Este tutorial te guiará para comprender y crear aplicaciones multiagente con Microsoft Agent Framework. Exploraremos los conceptos fundamentales de los sistemas multiagente, profundizaremos en la arquitectura del componente Workflow del framework y recorreremos ejemplos prácticos en Python y .NET para distintos patrones de flujo de trabajo.

### Requisitos previos de Microsoft Foundry para el flujo de trabajo condicional

El flujo de trabajo condicional de la lección 8 requiere un proyecto de Foundry con una implementación que admita la API Responses, resultados estructurados y las herramientas integradas del ejemplo. También requiere un recurso de pago de **Grounding with Bing Search** conectado al proyecto. La identidad con sesión iniciada necesita el rol **Foundry User** en el proyecto y permiso para usar la conexión de Bing. Pídele a un administrador del proyecto con el rol **Foundry Project Manager** que cree o modifique la conexión. Sigue [Configuración del curso](../../../00-course-setup/README.md) para iniciar sesión en Azure y configurar la conexión.

## 1\. Comprender los sistemas multiagente

Un agente de IA es un sistema que va más allá de las capacidades de un modelo de lenguaje grande (LLM) estándar. Puede percibir su entorno, tomar decisiones y actuar para alcanzar objetivos específicos. Un sistema multiagente incluye varios de estos agentes que colaboran para resolver un problema que sería difícil o imposible de abordar por un solo agente.

### Escenarios de aplicación comunes

  * **Resolución de problemas complejos**: Dividir una tarea grande (por ejemplo, planificar un evento para toda la empresa) en subtareas más pequeñas que gestionan agentes especializados (por ejemplo, un agente de presupuesto, un agente de logística y un agente de marketing).
  * **Asistentes virtuales**: Un agente asistente principal que delega tareas como programar, investigar y hacer reservas a otros agentes especializados.
  * **Creación automatizada de contenido**: Un flujo de trabajo en el que un agente redacta contenido, otro lo revisa para comprobar su precisión y tono, y un tercero lo publica.

### Patrones multiagente

Los sistemas multiagente se pueden organizar en varios patrones que determinan cómo interactúan:

  * **Secuencial**: Los agentes trabajan en un orden predefinido, como en una cadena de montaje. El resultado de un agente se convierte en la entrada del siguiente.
  * **Concurrente**: Los agentes trabajan en paralelo en distintas partes de una tarea y sus resultados se agregan al final.
  * **Condicional**: El flujo de trabajo sigue distintas rutas según el resultado de un agente, de forma similar a una instrucción if-then-else.

## 2\. Arquitectura del flujo de trabajo de Microsoft Agent Framework

El sistema de flujo de trabajo de Agent Framework es un motor de orquestación avanzado diseñado para gestionar interacciones complejas entre varios agentes. Se basa en una arquitectura de grafos que utiliza un [modelo de ejecución al estilo Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), en el que el procesamiento ocurre en pasos sincronizados llamados «superpasos».

### Componentes principales

La arquitectura consta de tres partes principales:

1.  **Ejecutores**: Son las unidades fundamentales de procesamiento. En nuestros ejemplos, un `Agent` es un tipo de ejecutor. Cada ejecutor puede tener varios controladores de mensajes que se invocan automáticamente según el tipo de mensaje recibido.
2.  **Aristas**: Definen la ruta que siguen los mensajes entre los ejecutores. Las aristas pueden tener condiciones, lo que permite el enrutamiento dinámico de la información a través del grafo del flujo de trabajo.
3.  **Flujo de trabajo**: Este componente orquesta todo el proceso y gestiona los ejecutores, las aristas y el flujo general de ejecución. Se asegura de que los mensajes se procesen en el orden correcto y transmite eventos para facilitar la observabilidad.

*Diagrama que ilustra los componentes principales del sistema de flujo de trabajo.*

Esta estructura permite crear aplicaciones sólidas y escalables mediante patrones fundamentales como las cadenas secuenciales, la ramificación y agregación para el procesamiento paralelo, y la lógica switch-case para los flujos condicionales.

## 3\. Ejemplos prácticos y análisis del código

Ahora, exploremos cómo implementar distintos patrones de flujo de trabajo con el framework. Veremos código de Python y .NET para cada ejemplo.

### Caso 1: Flujo de trabajo secuencial básico

Este es el patrón más sencillo, en el que el resultado de un agente se pasa directamente a otro. Nuestro escenario incluye un agente `FrontDesk` de hotel que hace una recomendación de viaje, que luego revisa un agente `Concierge`.

*Diagrama del flujo de trabajo básico FrontDesk -\> Concierge.*

#### Contexto del escenario

Un viajero pide una recomendación en París.

1.  El agente `FrontDesk`, diseñado para ser conciso, sugiere visitar el Museo del Louvre.
2.  El agente `Concierge`, que da prioridad a las experiencias auténticas, recibe esta sugerencia. Revisa la recomendación y ofrece comentarios, con una alternativa más local y menos turística.

#### Análisis de la implementación en Python

En el ejemplo de Python, primero definimos y creamos los dos agentes, cada uno con instrucciones específicas.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

A continuación, se usa `WorkflowBuilder` para construir el grafo. Se establece `front_desk_agent` como punto de partida y se crea una arista para conectar su resultado con `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Por último, se ejecuta el flujo de trabajo con la solicitud inicial del usuario.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Análisis de la implementación en .NET (C\#)

La implementación en .NET sigue una lógica muy similar. Primero, se definen constantes para los nombres e instrucciones de los agentes.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Los agentes de .NET comparten un cliente Responses respaldado por un modelo del proyecto de Microsoft Foundry. `WorkflowBuilder` dirige la recomendación de recepción al revisor.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

A continuación, se ejecuta el flujo de trabajo con el mensaje del usuario y se transmiten los resultados.

### Caso 2: Flujo de trabajo secuencial de varios pasos

Este patrón amplía la secuencia básica para incluir más agentes. Es ideal para procesos que requieren varias etapas de perfeccionamiento o transformación.

#### Contexto del escenario

Un usuario proporciona una imagen de una sala de estar y pide un presupuesto de muebles.

1.  **Agente de ventas**: Identifica los muebles de la imagen y crea una lista.
2.  **Agente de precios**: Recibe la lista de artículos y proporciona un desglose detallado de precios, con opciones económicas, de gama media y prémium.
3.  **Agente de presupuestos**: Recibe la lista con precios y le da formato de presupuesto formal en Markdown.

*Diagrama del flujo de trabajo Ventas -\> Precios -\> Presupuesto.*

#### Análisis de la implementación en Python

Se definen tres agentes, cada uno con una función especializada. El flujo de trabajo se construye con `add_edge` para crear una cadena: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

La entrada es un `ChatMessage` que incluye tanto texto como el URI de la imagen. El framework se encarga de pasar el resultado de cada agente al siguiente en la secuencia hasta generar el presupuesto final.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Análisis de la implementación en .NET (C\#)

El ejemplo de .NET refleja la versión de Python. Se crean tres agentes (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` los enlaza secuencialmente.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

El mensaje del usuario se construye con los datos de la imagen (en bytes) y la solicitud de texto. El método `InProcessExecution.RunStreamingAsync` inicia el flujo de trabajo y la salida final se captura de la secuencia.

### Caso 3: Flujo de trabajo concurrente

Este patrón se usa cuando las tareas se pueden realizar simultáneamente para ahorrar tiempo. Consiste en una «distribución» a varios agentes y una «agregación» para reunir los resultados.

#### Contexto del escenario

Un usuario pide planificar un viaje a Seattle.

1.  **Distribuidor (distribución)**: La solicitud del usuario se envía a dos agentes al mismo tiempo.
2.  **Agente investigador**: Investiga atracciones, el clima y consideraciones importantes para un viaje a Seattle en diciembre.
3.  **Agente planificador**: Crea de forma independiente un itinerario de viaje detallado día por día.
4.  **Agregador (agregación)**: Se reúnen los resultados del investigador y del planificador y se presentan juntos como resultado final.

*Diagrama del flujo de trabajo concurrente del investigador y el planificador.*

#### Análisis de la implementación en Python

El cuaderno usa un ejecutor `InputDispatcher` para enviar la misma solicitud a ambos agentes. `WorkflowBuilder` distribuye ese mensaje y designa a ambos agentes como ejecutores de salida:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Ambos agentes reciben la solicitud original de forma independiente. El planificador crea un itinerario a partir de esa solicitud; no puede usar la respuesta del investigador en este grafo. Transmite los eventos de salida del flujo de trabajo para identificar cada respuesta con su `event.executor_id`; el orden de finalización puede variar, así que no atribuyas significado a la posición de la respuesta.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Si el planificador debe usar los hallazgos del investigador, usa una arista secuencial en lugar de la distribución:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

El grafo secuencial pasa el resultado del investigador al planificador antes de que este se ejecute. Consulta el [ejemplo de flujo de trabajo secuencial](#case-2-multi-step-sequential-workflow) para ver el patrón.

#### Análisis de la implementación en .NET (C\#)

En .NET, este patrón requiere una definición más explícita. Se crean ejecutores personalizados (`ConcurrentStartExecutor` y `ConcurrentAggregationExecutor`) para gestionar la lógica de distribución y agregación.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

A continuación, `WorkflowBuilder` usa `AddFanOutEdge` y `AddFanInBarrierEdge` para construir el grafo con estos ejecutores personalizados y los agentes.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Caso 4: Flujo de trabajo condicional

Los flujos de trabajo condicionales incorporan lógica de ramificación, lo que permite que el sistema siga distintas rutas según los resultados intermedios.

#### Contexto del escenario

Este flujo de trabajo automatiza la creación y publicación de un tutorial técnico.

1.  **Agente divulgador**: Redacta un borrador del tutorial a partir de un esquema y unas URL proporcionadas.
2.  **Agente revisor de contenido**: Revisa el borrador. Comprueba si supera las 200 palabras.
3.  **Rama condicional**:
      * **Si se aprueba (`Yes`)**: El flujo de trabajo continúa con `Publisher-Agent`.
      * **Si se rechaza (`No`)**: El flujo de trabajo se detiene y muestra el motivo del rechazo.
4.  **Agente publicador**: Si se aprueba el borrador, este agente guarda el contenido en un archivo Markdown.

#### Análisis de la implementación en Python

Este ejemplo usa una función personalizada, `select_targets`, para implementar la lógica condicional. Esta función se pasa a `add_multi_selection_edge_group` y dirige el flujo de trabajo según el campo `review_result` del resultado del revisor.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Se usan ejecutores personalizados como `to_reviewer_result` para analizar la salida JSON de los agentes y convertirla en objetos fuertemente tipados que la función de selección pueda inspeccionar.

#### Análisis de la implementación en .NET (C\#)

En .NET, el redactor usa una conexión del proyecto de Grounding with Bing Search. La respuesta estructurada del revisor se convierte en un `ReviewResult`; las condiciones de arista tipadas seleccionan el publicador de Code Interpreter o el aviso de revisión.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Solo `Yes` llega a `publishExecutor`; `No` devuelve el motivo y el borrador para su revisión. El ejecutor de revisión rechaza cualquier otro valor.

## Conclusión

Microsoft Agent Framework Workflow ofrece una base sólida y flexible para orquestar sistemas multiagente complejos. Al aprovechar su arquitectura basada en grafos y sus componentes principales, los desarrolladores pueden diseñar e implementar flujos de trabajo sofisticados tanto en Python como en .NET. Tanto si tu aplicación requiere un procesamiento secuencial sencillo, una ejecución en paralelo o una lógica condicional dinámica, el framework ofrece las herramientas para crear soluciones potentes, escalables y seguras en cuanto a tipos, impulsadas por IA.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->