# Creación de aplicaciones multiagente con Microsoft Agent Framework Workflow

Este tutorial te guiará para comprender y crear aplicaciones multiagente con Microsoft Agent Framework. Exploraremos los conceptos fundamentales de los sistemas multiagente, profundizaremos en la arquitectura del componente Workflow del framework y recorreremos ejemplos prácticos tanto en Python como en .NET para distintos patrones de flujo de trabajo.

### Requisitos previos de Microsoft Foundry para el flujo de trabajo condicional

El flujo de trabajo condicional de la lección 8 requiere un proyecto de Foundry con una implementación que admita Responses API, salida estructurada y las herramientas integradas de la muestra. También requiere un recurso de pago de **Grounding with Bing Search** conectado al proyecto. La identidad con la sesión iniciada necesita el rol de **Foundry User** en el proyecto y permiso para usar la conexión de Bing. Pide a un administrador del proyecto que tenga el rol de **Foundry Project Manager** que cree o cambie la conexión. Sigue las instrucciones de [Configuración del curso](../../../00-course-setup/README.md) para iniciar sesión en Azure y configurar la conexión.

## 1\. Comprensión de los sistemas multiagente

Un agente de IA es un sistema que va más allá de las capacidades de un modelo de lenguaje grande estándar (LLM). Puede percibir su entorno, tomar decisiones y realizar acciones para alcanzar objetivos específicos. Un sistema multiagente implica que varios de estos agentes colaboren para resolver un problema que sería difícil o imposible de abordar para un único agente por sí solo.

### Escenarios de aplicación comunes

  * **Resolución de problemas complejos**: Dividir una tarea grande (p. ej., planificar un evento para toda la empresa) en subtareas más pequeñas que gestionan agentes especializados (p. ej., un agente de presupuesto, uno de logística y uno de marketing).
  * **Asistentes virtuales**: Un agente asistente principal delega tareas como programar, investigar y hacer reservas a otros agentes especializados.
  * **Creación automatizada de contenido**: Un flujo de trabajo en el que un agente redacta contenido, otro lo revisa para verificar su exactitud y tono, y un tercero lo publica.

### Patrones multiagente

Los sistemas multiagente se pueden organizar siguiendo varios patrones, que determinan cómo interactúan:

  * **Secuencial**: Los agentes trabajan en un orden predefinido, como en una cadena de montaje. La salida de un agente se convierte en la entrada del siguiente.
  * **Concurrente**: Los agentes trabajan en paralelo en distintas partes de una tarea, y sus resultados se agregan al final.
  * **Condicional**: El flujo de trabajo sigue distintas rutas según la salida de un agente, de forma similar a una instrucción if-then-else.

## 2\. Arquitectura de flujo de trabajo de Microsoft Agent Framework

El sistema de flujos de trabajo de Agent Framework es un motor de orquestación avanzado diseñado para gestionar interacciones complejas entre varios agentes. Se basa en una arquitectura de grafos que utiliza un [modelo de ejecución al estilo de Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), en el que el procesamiento ocurre en pasos sincronizados llamados «superpasos».

### Componentes principales

La arquitectura consta de tres partes principales:

1.  **Ejecutores**: Estas son las unidades fundamentales de procesamiento. En nuestros ejemplos, un `Agent` es un tipo de ejecutor. Cada ejecutor puede tener varios controladores de mensajes que se invocan automáticamente según el tipo de mensaje recibido.
2.  **Aristas**: Estas definen la ruta que siguen los mensajes entre los ejecutores. Las aristas pueden tener condiciones, lo que permite el enrutamiento dinámico de la información a través del grafo del flujo de trabajo.
3.  **Flujo de trabajo**: Este componente orquesta todo el proceso y administra los ejecutores, las aristas y el flujo general de ejecución. Garantiza que los mensajes se procesen en el orden correcto y transmite eventos para facilitar la observabilidad.

*Diagrama que ilustra los componentes principales del sistema de flujos de trabajo.*

Esta estructura permite crear aplicaciones sólidas y escalables mediante patrones fundamentales como las cadenas secuenciales, la distribución/y la agregación en paralelo, y la lógica switch-case para los flujos condicionales.

## 3\. Ejemplos prácticos y análisis del código

Ahora, veamos cómo implementar distintos patrones de flujo de trabajo con el framework. Revisaremos código de Python y .NET para cada ejemplo.

### Caso 1: flujo de trabajo secuencial básico

Este es el patrón más sencillo, en el que la salida de un agente se pasa directamente a otro. Nuestro escenario incluye un agente del hotel `FrontDesk` que hace una recomendación de viaje, que luego revisa un agente `Concierge` .

*Diagrama del flujo de trabajo básico de FrontDesk -\> Concierge.*

#### Contexto del escenario

Un viajero pide una recomendación en París.

1.  El `FrontDesk` agente, diseñado para ser conciso, sugiere visitar el Museo del Louvre.
2.  El `Concierge` agente, que prioriza las experiencias auténticas, recibe esta sugerencia. Revisa la recomendación y ofrece comentarios, sugiriendo una alternativa más local y menos turística.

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

A continuación, se utiliza `WorkflowBuilder` para construir el grafo. El `front_desk_agent` inicia el flujo de trabajo y pasa su respuesta al `reviewer_agent`. La respuesta del revisor es la salida del flujo de trabajo.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Por último, el flujo de trabajo se ejecuta con la indicación inicial del usuario.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Análisis de la implementación

La implementación de .NET sigue una lógica muy similar. Primero se definen constantes para los nombres e instrucciones de los agentes.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Los agentes de .NET comparten un cliente de Responses respaldado por un modelo del proyecto de Microsoft Foundry. `WorkflowBuilder` dirige la recomendación de recepción al revisor.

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

### Caso 2: flujo de trabajo secuencial de varios pasos

Este patrón amplía la secuencia básica para incluir más agentes. Es ideal para procesos que requieren varias etapas de refinamiento o transformación.

#### Contexto del escenario

Un usuario pide un presupuesto para muebles basándose en una descripción o una imagen de una sala de estar.

1.  **Sales-Agent**: Identifica los muebles y crea una lista.
2.  **Price-Agent**: Toma la lista de muebles y proporciona un desglose detallado de precios, con opciones económicas, de gama media y prémium.
3.  **Quote-Agent**: Recibe la lista con los precios y le da formato de presupuesto formal en Markdown.

*Diagrama del flujo de trabajo Sales -\> Price -\> Quote.*

#### Análisis de la implementación en Python

Se definen tres agentes, cada uno con una función especializada. El flujo de trabajo se construye mediante `add_edge` para crear una cadena: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

La entrada es una descripción textual de la habitación. Cada agente pasa su respuesta al siguiente. La respuesta del agente de presupuestos es la salida del flujo de trabajo.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Análisis de la implementación

El ejemplo de .NET refleja la versión de Python. Se crean tres agentes (`salesAgent`, `priceAgent`, `quoteAgent`) . El `WorkflowBuilder` los enlaza secuencialmente.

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

El mensaje del usuario se construye con los datos de la imagen (en forma de bytes) y la indicación de texto. El método `InProcessExecution.RunStreamingAsync` inicia el flujo de trabajo y la salida final se captura desde el flujo de eventos.

### Caso 3: flujo de trabajo concurrente

Este patrón se utiliza cuando las tareas se pueden realizar simultáneamente para ahorrar tiempo. Consiste en distribuir el trabajo entre varios agentes y agregar sus resultados.

#### Contexto del escenario

Un usuario pide planificar un viaje a Seattle.

1.  **Dispatcher (Distribución)**: La solicitud del usuario se envía a dos agentes al mismo tiempo.
2.  **Researcher-Agent**: Investiga atracciones, el clima y aspectos importantes para un viaje a Seattle en diciembre.
3.  **Plan-Agent**: Crea de forma independiente un itinerario de viaje detallado, día por día.
4.  **Aggregator (Agregación)**: Las salidas del investigador y del planificador se recopilan y presentan juntas como resultado final.

*Diagrama del flujo de trabajo concurrente de Researcher y Planner.*

#### Análisis de la implementación en Python

El cuaderno utiliza un ejecutor `InputDispatcher` para enviar la misma solicitud a ambos agentes. `WorkflowBuilder` Luego distribuye ese mensaje y designa a ambos agentes como ejecutores de salida:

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

Ambos agentes reciben la solicitud original de forma independiente. El planificador crea un itinerario a partir de esa solicitud; no puede utilizar la respuesta del investigador en este grafo. Transmite los eventos de salida del flujo de trabajo para etiquetar cada respuesta con su `event.executor_id`; el orden de finalización puede variar, así que no atribuyas significado a la posición de la respuesta.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Si el planificador debe utilizar los hallazgos del investigador, usa una arista secuencial en lugar de distribuir la tarea:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

El grafo secuencial pasa la salida del investigador al planificador antes de que este se ejecute. Consulta el [ejemplo de flujo de trabajo secuencial](#case-2-multi-step-sequential-workflow) para ver el patrón.

#### .NET (C\#) Análisis de la implementación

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

A continuación, el `WorkflowBuilder` utiliza `AddFanOutEdge` y `AddFanInBarrierEdge` para construir el grafo con estos ejecutores personalizados y los agentes.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Caso 4: flujo de trabajo condicional

Los flujos de trabajo condicionales introducen lógica de ramificación, lo que permite que el sistema siga distintas rutas en función de resultados intermedios.

#### Contexto del escenario

Este flujo de trabajo automatiza la creación y publicación de un tutorial técnico.

1.  **Evangelist-Agent**: Redacta un borrador del tutorial basándose en un esquema y unas URL proporcionados.
2.  **ContentReviewer-Agent**: Revisa el borrador. Comprueba si tiene más de 200 palabras.
3.  **Rama condicional**:
      * **Si se aprueba (`Yes`)**: El flujo de trabajo continúa hacia el `Publisher-Agent`.
      * **Si se rechaza (`No`)**: El flujo de trabajo se detiene y muestra el motivo del rechazo.
4.  **Publisher-Agent**: Si se aprueba el borrador, este agente guarda el contenido en un archivo Markdown.

#### Análisis de la implementación en Python

Este ejemplo utiliza una función personalizada, `select_targets`, para implementar la lógica condicional. Esta función se pasa a `add_multi_selection_edge_group` y dirige el flujo de trabajo según el campo `review_result` de la salida del revisor.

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

Los ejecutores personalizados, como `to_reviewer_result` se utilizan para analizar la salida JSON de los agentes y convertirla en objetos fuertemente tipados que la función de selección puede inspeccionar.

#### .NET (C\#) Análisis de la implementación

En .NET, el redactor utiliza una conexión de Grounding with Bing Search del proyecto. La respuesta estructurada del revisor se convierte en un `ReviewResult`; las condiciones de arista tipadas seleccionan el publicador Code Interpreter o el aviso de revisión.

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

Solo `Yes` llega a `publishExecutor`; `No` envía el motivo y el borrador de vuelta para que se revisen. El ejecutor de revisión rechaza cualquier otro valor.

## Conclusión

Microsoft Agent Framework Workflow proporciona una base sólida y flexible para orquestar sistemas multiagente complejos. Gracias a su arquitectura basada en grafos y sus componentes principales, los desarrolladores pueden diseñar e implementar flujos de trabajo sofisticados tanto en Python como en .NET. Tanto si tu aplicación requiere un procesamiento secuencial sencillo, ejecución en paralelo o lógica condicional dinámica, el framework ofrece las herramientas necesarias para crear soluciones eficaces, escalables y con seguridad de tipos basadas en IA.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->