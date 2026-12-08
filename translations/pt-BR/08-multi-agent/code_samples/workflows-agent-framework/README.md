# Criando aplicativos multiagentes com o Workflow do Microsoft Agent Framework

Este tutorial vai orientar você a entender e criar aplicativos multiagentes usando o Microsoft Agent Framework. Vamos explorar os conceitos fundamentais dos sistemas multiagentes, conhecer a arquitetura do componente Workflow do framework e percorrer exemplos práticos em Python e .NET para diferentes padrões de fluxo de trabalho.

### Pré-requisitos do Microsoft Foundry para o fluxo de trabalho condicional

O fluxo de trabalho condicional da Lição 8 requer um projeto do Foundry com uma implantação compatível com a Responses API, saída estruturada e as ferramentas integradas da amostra. Também requer um recurso pago de **Grounding with Bing Search** conectado ao projeto. A identidade conectada precisa da função **Foundry User** no projeto e de permissão para usar a conexão do Bing. Peça a um administrador do projeto com a função **Foundry Project Manager** que crie ou altere a conexão. Siga [Configuração do curso](../../../00-course-setup/README.md) para configurar o acesso ao Azure e a conexão.

## 1\. Entendendo os sistemas multiagentes

Um agente de IA é um sistema que vai além dos recursos de um modelo de linguagem grande (LLM) padrão. Ele pode perceber seu ambiente, tomar decisões e executar ações para atingir objetivos específicos. Um sistema multiagente envolve vários desses agentes colaborando para resolver um problema que seria difícil ou impossível de resolver para um único agente.

### Cenários comuns de aplicação

  * **Resolução de problemas complexos**: decomposição de uma tarefa grande (por exemplo, planejar um evento para toda a empresa) em subtarefas menores, realizadas por agentes especializados (por exemplo, um agente de orçamento, um agente de logística e um agente de marketing).
  * **Assistentes virtuais**: um agente assistente principal delega tarefas como agendamento, pesquisa e reservas a outros agentes especializados.
  * **Criação automatizada de conteúdo**: um fluxo de trabalho em que um agente redige o conteúdo, outro o revisa quanto à precisão e ao tom, e um terceiro o publica.

### Padrões multiagentes

Os sistemas multiagentes podem ser organizados em vários padrões, que determinam como eles interagem:

  * **Sequencial**: os agentes trabalham em uma ordem predefinida, como em uma linha de montagem. A saída de um agente se torna a entrada do próximo.
  * **Concorrente**: os agentes trabalham em paralelo em diferentes partes de uma tarefa, e seus resultados são agregados no final.
  * **Condicional**: o fluxo de trabalho segue caminhos diferentes com base na saída de um agente, de forma semelhante a uma instrução if-then-else.

## 2\. A arquitetura do Workflow do Microsoft Agent Framework

O sistema de fluxo de trabalho do Agent Framework é um mecanismo avançado de orquestração, projetado para gerenciar interações complexas entre vários agentes. Ele se baseia em uma arquitetura de grafos que usa um [modelo de execução no estilo Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), em que o processamento ocorre em etapas sincronizadas chamadas de "superetapas".

### Componentes principais

A arquitetura é composta por três partes principais:

1.  **Executores**: são as unidades fundamentais de processamento. Em nossos exemplos, um `Agent` é um tipo de executor. Cada executor pode ter vários manipuladores de mensagens, invocados automaticamente com base no tipo de mensagem recebida.
2.  **Arestas**: definem o caminho que as mensagens percorrem entre os executores. As arestas podem ter condições, permitindo o roteamento dinâmico de informações pelo grafo do fluxo de trabalho.
3.  **Workflow**: esse componente orquestra todo o processo, gerenciando os executores, as arestas e o fluxo geral de execução. Ele garante que as mensagens sejam processadas na ordem correta e transmite eventos para observabilidade.

*Um diagrama que ilustra os componentes principais do sistema de fluxo de trabalho.*

Essa estrutura permite criar aplicativos robustos e escaláveis usando padrões fundamentais, como cadeias sequenciais, fan-out/fan-in para processamento paralelo e lógica switch-case para fluxos condicionais.

## 3\. Exemplos práticos e análise do código

Agora, vamos explorar como implementar diferentes padrões de fluxo de trabalho usando o framework. Veremos o código em Python e .NET para cada exemplo.

### Caso 1: fluxo de trabalho sequencial básico

Este é o padrão mais simples, em que a saída de um agente é passada diretamente para outro. Nosso cenário envolve um agente `FrontDesk` de hotel que faz uma recomendação de viagem, a qual é então revisada por um agente `Concierge`.

*Diagrama do fluxo de trabalho básico FrontDesk -\> Concierge.*

#### Contexto do cenário

Um viajante pede uma recomendação em Paris.

1.  O agente `FrontDesk`, projetado para ser conciso, sugere uma visita ao Museu do Louvre.
2.  O agente `Concierge`, que prioriza experiências autênticas, recebe essa sugestão. Ele analisa a recomendação e dá seu parecer, sugerindo uma alternativa mais local e menos turística.

#### Análise da implementação em Python

No exemplo em Python, primeiro definimos e criamos os dois agentes, cada um com instruções específicas.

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

Em seguida, o `WorkflowBuilder` é usado para construir o grafo. O `front_desk_agent` é definido como ponto inicial, e uma aresta é criada para conectar sua saída ao `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Por fim, o fluxo de trabalho é executado com o prompt inicial do usuário.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Análise da implementação em .NET (C\#)

A implementação em .NET segue uma lógica muito semelhante. Primeiro, são definidas constantes para os nomes e as instruções dos agentes.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Os agentes .NET compartilham um cliente Responses baseado em modelo do projeto do Microsoft Foundry. `WorkflowBuilder` encaminha a recomendação da recepção para o revisor.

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

Em seguida, o fluxo de trabalho é executado com a mensagem do usuário, e os resultados são transmitidos de volta.

### Caso 2: fluxo de trabalho sequencial com várias etapas

Esse padrão amplia a sequência básica para incluir mais agentes. É ideal para processos que exigem vários estágios de refinamento ou transformação.

#### Contexto do cenário

Um usuário fornece uma imagem de uma sala de estar e pede um orçamento de móveis.

1.  **Sales-Agent**: identifica os móveis na imagem e cria uma lista.
2.  **Price-Agent**: recebe a lista de itens e fornece uma discriminação detalhada dos preços, incluindo opções econômicas, intermediárias e premium.
3.  **Quote-Agent**: recebe a lista com os preços e a formata como um documento de orçamento formal em Markdown.

*Diagrama do fluxo de trabalho Sales -\> Price -\> Quote.*

#### Análise da implementação em Python

São definidos três agentes, cada um com uma função especializada. O fluxo de trabalho é construído usando `add_edge` para criar uma cadeia: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

A entrada é um `ChatMessage` que inclui tanto o texto quanto o URI da imagem. O framework cuida de passar a saída de cada agente para o próximo na sequência até que o orçamento final seja gerado.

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

#### Análise da implementação em .NET (C\#)

O exemplo em .NET segue a versão em Python. São criados três agentes (`salesAgent`, `priceAgent`, `quoteAgent`). O `WorkflowBuilder` os conecta sequencialmente.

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

A mensagem do usuário é construída com os dados da imagem (em bytes) e o prompt de texto. O método `InProcessExecution.RunStreamingAsync` inicia o fluxo de trabalho, e a saída final é capturada do fluxo.

### Caso 3: fluxo de trabalho concorrente

Esse padrão é usado quando as tarefas podem ser realizadas simultaneamente para economizar tempo. Ele envolve um "fan-out" para vários agentes e um "fan-in" para agregar os resultados.

#### Contexto do cenário

Um usuário pede para planejar uma viagem a Seattle.

1.  **Dispatcher (Fan-Out)**: a solicitação do usuário é enviada a dois agentes ao mesmo tempo.
2.  **Researcher-Agent**: pesquisa atrações, clima e pontos importantes a considerar em uma viagem a Seattle em dezembro.
3.  **Plan-Agent**: cria de forma independente um itinerário de viagem detalhado, dia a dia.
4.  **Aggregator (Fan-In)**: as saídas do pesquisador e do planejador são coletadas e apresentadas juntas como resultado final.

*Diagrama do fluxo de trabalho concorrente do Researcher e do Planner.*

#### Análise da implementação em Python

O notebook usa um executor `InputDispatcher` para enviar a mesma solicitação aos dois agentes. Em seguida, `WorkflowBuilder` distribui essa mensagem e designa ambos os agentes como executores de saída:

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

Ambos os agentes recebem a solicitação original de forma independente. O planejador cria um itinerário com base nessa solicitação; ele não pode usar a resposta do pesquisador neste grafo. Transmita os eventos de saída do fluxo de trabalho para identificar cada resposta com seu `event.executor_id`; a ordem de conclusão pode variar, portanto, não atribua significado com base na posição da resposta.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Se o planejador precisar usar as descobertas do pesquisador, use uma aresta sequencial em vez de fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

O grafo sequencial passa a saída do pesquisador para o planejador antes da execução deste. Consulte o [exemplo de fluxo de trabalho sequencial](#case-2-multi-step-sequential-workflow) para ver o padrão.

#### Análise da implementação em .NET (C\#)

Em .NET, esse padrão exige uma definição mais explícita. São criados executores personalizados (`ConcurrentStartExecutor` e `ConcurrentAggregationExecutor`) para lidar com a lógica de fan-out e fan-in.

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

Em seguida, o `WorkflowBuilder` usa `AddFanOutEdge` e `AddFanInBarrierEdge` para construir o grafo com esses executores personalizados e os agentes.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Caso 4: fluxo de trabalho condicional

Os fluxos de trabalho condicionais introduzem lógica de ramificação, permitindo que o sistema siga caminhos diferentes com base em resultados intermediários.

#### Contexto do cenário

Esse fluxo de trabalho automatiza a criação e a publicação de um tutorial técnico.

1.  **Evangelist-Agent**: redige uma versão inicial do tutorial com base em um esboço e em URLs fornecidos.
2.  **ContentReviewer-Agent**: revisa o rascunho. Ele verifica se a contagem de palavras ultrapassa 200 palavras.
3.  **Ramificação condicional**:
      * **Se aprovado (`Yes`)**: o fluxo de trabalho prossegue para o `Publisher-Agent`.
      * **Se rejeitado (`No`)**: o fluxo de trabalho é interrompido e apresenta o motivo da rejeição.
4.  **Publisher-Agent**: se o rascunho for aprovado, esse agente salva o conteúdo em um arquivo Markdown.

#### Análise da implementação em Python

Este exemplo usa uma função personalizada, `select_targets`, para implementar a lógica condicional. Essa função é passada para `add_multi_selection_edge_group` e direciona o fluxo de trabalho com base no campo `review_result` da saída do revisor.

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

Executores personalizados, como `to_reviewer_result`, são usados para analisar a saída JSON dos agentes e convertê-la em objetos fortemente tipados que a função de seleção pode inspecionar.

#### Análise da implementação em .NET (C\#)

Em .NET, o redator usa uma conexão Grounding with Bing Search do projeto. A resposta estruturada do revisor se torna um `ReviewResult`; condições tipadas nas arestas selecionam o publicador do Code Interpreter ou o aviso de revisão.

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

Somente `Yes` chega a `publishExecutor`; `No` envia o motivo e o rascunho de volta para revisão. O executor de revisão rejeita qualquer outro valor.

## Conclusão

O Workflow do Microsoft Agent Framework oferece uma base robusta e flexível para orquestrar sistemas multiagentes complexos. Aproveitando sua arquitetura baseada em grafos e seus componentes principais, os desenvolvedores podem projetar e implementar fluxos de trabalho sofisticados em Python e .NET. Quer seu aplicativo exija processamento sequencial simples, execução paralela ou lógica condicional dinâmica, o framework oferece as ferramentas para criar soluções poderosas, escaláveis e de IA com segurança de tipos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->