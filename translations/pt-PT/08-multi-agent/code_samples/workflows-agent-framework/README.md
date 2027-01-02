# Criar aplicações multiagente com o Microsoft Agent Framework Workflow

Este tutorial irá guiá-lo na compreensão e criação de aplicações multiagente com o Microsoft Agent Framework. Vamos explorar os conceitos fundamentais dos sistemas multiagente, aprofundar a arquitetura do componente Workflow da framework e percorrer exemplos práticos em Python e .NET para diferentes padrões de fluxo de trabalho.

### Pré-requisitos do Microsoft Foundry para o fluxo de trabalho condicional

O fluxo de trabalho condicional da Lição 8 requer um projeto do Foundry com uma implementação que suporte a Responses API, a saída estruturada e as ferramentas incorporadas do exemplo. Também requer um recurso pago de **Grounding with Bing Search** ligado ao projeto. A identidade com sessão iniciada precisa da função **Foundry User** no projeto e de permissão para utilizar a ligação do Bing. Peça a um administrador do projeto com a função **Foundry Project Manager** para criar ou alterar a ligação. Siga [Configuração do curso](../../../00-course-setup/README.md) para iniciar sessão no Azure e configurar a ligação.

## 1\. Compreender os sistemas multiagente

Um agente de IA é um sistema que vai além das capacidades de um modelo de linguagem de grande dimensão padrão (LLM). Pode percecionar o seu ambiente, tomar decisões e agir para alcançar objetivos específicos. Um sistema multiagente envolve vários destes agentes a colaborar para resolver um problema que seria difícil ou impossível de resolver por um único agente.

### Cenários de utilização comuns

  * **Resolução de problemas complexos**: Dividir uma tarefa de grande dimensão (por exemplo, planear um evento para toda a empresa) em subtarefas mais pequenas, executadas por agentes especializados (por exemplo, um agente de orçamento, um agente de logística e um agente de marketing).
  * **Assistentes virtuais**: Um agente assistente principal que delega tarefas como agendamento, pesquisa e reservas noutros agentes especializados.
  * **Criação automatizada de conteúdos**: Um fluxo de trabalho em que um agente redige o conteúdo, outro verifica a sua exatidão e o tom, e um terceiro o publica.

### Padrões multiagente

Os sistemas multiagente podem ser organizados segundo vários padrões, que determinam a forma como interagem:

  * **Sequencial**: Os agentes trabalham segundo uma ordem predefinida, como numa linha de montagem. O resultado de um agente torna-se a entrada do seguinte.
  * **Concorrente**: Os agentes trabalham em paralelo em diferentes partes de uma tarefa, e os respetivos resultados são agregados no final.
  * **Condicional**: O fluxo de trabalho segue diferentes percursos com base no resultado de um agente, de forma semelhante a uma instrução if-then-else.

## 2\. Arquitetura Workflow do Microsoft Agent Framework

O sistema de fluxo de trabalho do Agent Framework é um motor de orquestração avançado, concebido para gerir interações complexas entre vários agentes. Baseia-se numa arquitetura orientada a grafos que utiliza um modelo de execução ao estilo [Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), em que o processamento ocorre em etapas sincronizadas chamadas «supersteps».

### Componentes principais

A arquitetura é composta por três partes principais:

1.  **Executores**: São as unidades fundamentais de processamento. Nos nossos exemplos, um `Agent` é um tipo de executor. Cada executor pode ter vários processadores de mensagens, que são invocados automaticamente com base no tipo de mensagem recebida.
2.  **Arestas**: Definem o percurso das mensagens entre executores. As arestas podem ter condições, permitindo o encaminhamento dinâmico de informações pelo grafo do fluxo de trabalho.
3.  **Fluxo de trabalho**: Este componente orquestra todo o processo, gerindo os executores, as arestas e o fluxo geral de execução. Garante que as mensagens são processadas pela ordem correta e transmite eventos para efeitos de observabilidade.

*Diagrama que ilustra os componentes principais do sistema de fluxo de trabalho.*

Esta estrutura permite criar aplicações robustas e escaláveis utilizando padrões fundamentais, como cadeias sequenciais, fan-out e/fan-in para processamento paralelo e lógica switch-case para fluxos condicionais.

## 3\. Exemplos práticos e análise do código

Agora, vamos explorar como implementar diferentes padrões de fluxo de trabalho com a framework. Vamos analisar código Python e .NET para cada exemplo.

### Caso 1: fluxo de trabalho sequencial básico

Este é o padrão mais simples, em que o resultado de um agente é transmitido diretamente a outro. O nosso cenário envolve um agente de hotelaria `FrontDesk` que faz uma recomendação de viagem, posteriormente analisada por um agente `Concierge` .

*Diagrama do fluxo de trabalho básico entre a receção e o\> concierge.*

#### Contexto do cenário

Um viajante pede uma recomendação em Paris.

1.  O `FrontDesk` agente, concebido para ser conciso, sugere uma visita ao Museu do Louvre.
2.  O `Concierge` agente, que dá prioridade a experiências autênticas, recebe esta sugestão. Analisa a recomendação e dá feedback, sugerindo uma alternativa mais local e menos turística.

#### Análise da implementação em Python

No exemplo em Python, começamos por definir e criar os dois agentes, cada um com instruções específicas.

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

Em seguida, o `WorkflowBuilder` é utilizado para construir o grafo. O `front_desk_agent` inicia o fluxo de trabalho e transmite-lhe a resposta do `reviewer_agent`. A resposta do revisor é o resultado do fluxo de trabalho.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Por fim, o fluxo de trabalho é executado com o pedido inicial do utilizador.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) — análise da implementação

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

Os agentes .NET partilham um cliente Responses associado a um modelo, proveniente do projeto Microsoft Foundry. `WorkflowBuilder` encaminha a recomendação da receção para o revisor.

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

Em seguida, o fluxo de trabalho é executado com a mensagem do utilizador, e os resultados são transmitidos de volta.

### Caso 2: fluxo de trabalho sequencial com várias etapas

Este padrão expande a sequência básica para incluir mais agentes. É ideal para processos que exigem várias etapas de aperfeiçoamento ou transformação.

#### Contexto do cenário

Um utilizador pede um orçamento de mobiliário com base numa descrição ou imagem de uma sala de estar.

1.  **Agente de vendas**: Identifica os artigos de mobiliário e cria uma lista.
2.  **Agente de preços**: Recebe a lista de artigos e fornece uma discriminação detalhada dos preços, incluindo opções económicas, intermédias e premium.
3.  **Agente de orçamentos**: Recebe a lista com os preços e formata-a como um documento formal de orçamento em Markdown.

*Diagrama do fluxo de trabalho de vendas,\> preços e\> orçamentos.*

#### Análise da implementação em Python

São definidos três agentes, cada um com uma função especializada. O fluxo de trabalho é construído utilizando `add_edge` para criar uma cadeia: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

A entrada é uma descrição textual da divisão. Cada agente transmite a respetiva resposta ao agente seguinte. A resposta do agente de orçamentos é o resultado do fluxo de trabalho.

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

#### .NET (C\#) — análise da implementação

O exemplo em .NET espelha a versão em Python. São criados três agentes (`salesAgent`, `priceAgent`, `quoteAgent`) . O `WorkflowBuilder` liga-os sequencialmente.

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

A mensagem do utilizador é construída com os dados da imagem (em bytes) e o pedido de texto. O método `InProcessExecution.RunStreamingAsync` inicia o fluxo de trabalho, e o resultado final é obtido a partir do fluxo de eventos.

### Caso 3: fluxo de trabalho concorrente

Este padrão é utilizado quando as tarefas podem ser realizadas simultaneamente para poupar tempo. Envolve um «fan-out» para vários agentes e um «fan-in» para agregar os resultados.

#### Contexto do cenário

Um utilizador pede para planear uma viagem a Seattle.

1.  **Agente de distribuição (Fan-out)**: O pedido do utilizador é enviado a dois agentes ao mesmo tempo.
2.  **Agente de pesquisa**: Pesquisa atrações, condições meteorológicas e aspetos importantes a considerar numa viagem a Seattle em dezembro.
3.  **Agente de planeamento**: Cria, de forma independente, um itinerário de viagem detalhado, dia a dia.
4.  **Agregador (Fan-in)**: Os resultados do agente de pesquisa e do agente de planeamento são reunidos e apresentados em conjunto como resultado final.

*Diagrama do fluxo de trabalho concorrente dos agentes de pesquisa e planeamento.*

#### Análise da implementação em Python

O notebook utiliza um `InputDispatcher` executor para enviar o mesmo pedido a ambos os agentes. `WorkflowBuilder` Em seguida, encaminha essa mensagem para ambos e designa os dois agentes como executores de saída:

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

Ambos os agentes recebem o pedido original de forma independente. O agente de planeamento cria um itinerário com base nesse pedido; neste grafo, não pode utilizar a resposta do agente de pesquisa. Transmita os eventos de saída do fluxo de trabalho para identificar cada resposta pelo respetivo `event.executor_id`; a ordem de conclusão pode variar, por isso, não atribua significado à posição da resposta.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Se o agente de planeamento tiver de utilizar as conclusões do agente de pesquisa, utilize uma aresta sequencial em vez de fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

O grafo sequencial transmite o resultado do agente de pesquisa ao agente de planeamento antes de este ser executado. Consulte o [exemplo de fluxo de trabalho sequencial](#case-2-multi-step-sequential-workflow) para ver este padrão.

#### .NET (C\#) — análise da implementação

Em .NET, este padrão requer uma definição mais explícita. São criados executores personalizados (`ConcurrentStartExecutor` e `ConcurrentAggregationExecutor`) para gerir a lógica de fan-out e fan-in.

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

Em seguida, o `WorkflowBuilder` utiliza `AddFanOutEdge` e `AddFanInBarrierEdge` para construir o grafo com estes executores personalizados e os agentes.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Caso 4: fluxo de trabalho condicional

Os fluxos de trabalho condicionais introduzem lógica de ramificação, permitindo que o sistema siga percursos diferentes com base nos resultados intermédios.

#### Contexto do cenário

Este fluxo de trabalho automatiza a criação e publicação de um tutorial técnico.

1.  **Agente de divulgação**: Redige uma versão inicial do tutorial com base num esquema e em URLs fornecidos.
2.  **Agente de revisão de conteúdo**: Analisa a versão inicial e verifica se tem mais de 200 palavras.
3.  **Ramificação condicional**:
      * **Se for aprovado (`Yes`)**: O fluxo de trabalho prossegue para o `Publisher-Agent`.
      * **Se for rejeitado (`No`)**: O fluxo de trabalho é interrompido e apresenta o motivo da rejeição.
4.  **Agente de publicação**: Se a versão inicial for aprovada, este agente guarda o conteúdo num ficheiro Markdown.

#### Análise da implementação em Python

Este exemplo utiliza uma função personalizada, `select_targets`, para implementar a lógica condicional. Esta função é transmitida a `add_multi_selection_edge_group` e encaminha o fluxo de trabalho com base no campo `review_result` da resposta do revisor.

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

Executores personalizados, como `to_reviewer_result` são utilizados para analisar a saída JSON dos agentes e convertê-la em objetos fortemente tipados que a função de seleção pode inspecionar.

#### .NET (C\#) — análise da implementação

Em .NET, o redator utiliza uma ligação Grounding with Bing Search do projeto. A resposta estruturada do revisor torna-se uma `ReviewResult`; as condições tipadas das arestas selecionam o publicador Code Interpreter ou o aviso de revisão.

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

Apenas `Yes` chega a `publishExecutor`; `No` envia o motivo e a versão inicial de volta para revisão. O executor de revisão rejeita qualquer outro valor.

## Conclusão

O Microsoft Agent Framework Workflow proporciona uma base robusta e flexível para orquestrar sistemas multiagente complexos. Ao tirar partido da sua arquitetura orientada a grafos e dos seus componentes principais, os programadores podem conceber e implementar fluxos de trabalho sofisticados em Python e .NET. Quer a sua aplicação necessite de processamento sequencial simples, execução em paralelo ou lógica condicional dinâmica, a framework disponibiliza as ferramentas necessárias para criar soluções poderosas, escaláveis e seguras em termos de tipos, com tecnologia de IA.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->