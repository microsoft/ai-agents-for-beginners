# Explorando o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-BR/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição abordará:

- Entendendo o Microsoft Agent Framework: principais recursos e valor  
- Explorando os principais conceitos do Microsoft Agent Framework
- Padrões avançados do MAF: fluxos de trabalho, middleware e memória

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Criar agentes de IA prontos para produção usando o Microsoft Agent Framework
- Aplicar os principais recursos do Microsoft Agent Framework aos seus casos de uso agênticos
- Usar padrões avançados, incluindo fluxos de trabalho, middleware e observabilidade

## Exemplos de código 

Os exemplos de código de [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório, nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Entendendo o Microsoft Agent Framework

![Introdução ao framework](../../../translated_images/pt-BR/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é o framework unificado da Microsoft para criar agentes de IA. Ele oferece flexibilidade para lidar com a grande variedade de casos de uso agênticos encontrados em ambientes de produção e pesquisa, incluindo:

- **Orquestração sequencial de agentes** em cenários que exigem fluxos de trabalho passo a passo.
- **Orquestração concorrente** em cenários nos quais os agentes precisam concluir tarefas ao mesmo tempo.
- **Orquestração de chat em grupo** em cenários nos quais os agentes podem colaborar em uma tarefa.
- **Orquestração por transferência** em cenários nos quais os agentes passam a tarefa uns para os outros à medida que as subtarefas são concluídas.
- **Orquestração magnética** em cenários nos quais um agente gerente cria e modifica uma lista de tarefas e coordena os subagentes para concluir a tarefa.

Para disponibilizar agentes de IA em produção, o MAF também inclui recursos de:

- **Observabilidade** por meio do uso do OpenTelemetry, com o qual cada ação do agente de IA — incluindo invocação de ferramentas, etapas de orquestração, fluxos de raciocínio e monitoramento de desempenho — pode ser acompanhada nos painéis do Microsoft Foundry.
- **Segurança** por meio da hospedagem nativa dos agentes no Microsoft Foundry, que inclui controles de segurança como acesso baseado em função, tratamento de dados privados e segurança de conteúdo integrada.
- **Durabilidade**, pois as conversas e os fluxos de trabalho dos agentes podem ser pausados, retomados e recuperados de erros, permitindo processos de execução mais longa.
- **Controle**, pois há suporte a fluxos de trabalho com intervenção humana, nos quais as tarefas são marcadas como dependentes de aprovação humana.

O Microsoft Agent Framework também tem como foco a interoperabilidade, por meio de:

- **Independência de nuvem** - Os agentes podem ser executados em contêineres, localmente e em várias nuvens diferentes.
- **Independência de provedor** - Os agentes podem ser criados usando seu SDK preferido, incluindo Azure OpenAI e OpenAI
- **Integração de padrões abertos** - Os agentes podem usar protocolos como Agent-to-Agent(A2A) e Model Context Protocol (MCP) para descobrir e usar outros agentes e ferramentas.
- **Plugins e conectores** - É possível estabelecer conexões com serviços de dados e memória, como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vamos ver como esses recursos se aplicam a alguns dos principais conceitos do Microsoft Agent Framework.

Execute seu código do Microsoft Agent Framework localmente, implante-o no Microsoft Foundry como um agente hospedado ou conecte-o a um agente de prompt do Foundry. Usar um agente de prompt significa que o Foundry executa a orquestração desse agente; implantar um agente hospedado significa que seu código controla a orquestração, enquanto o Foundry gerencia a hospedagem. Consulte [Tipos de agentes da Microsoft em resumo na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir a escolha do framework das escolhas de runtime e hospedagem.

## Principais conceitos do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-BR/agent-components.410a06daf87b4fef.webp)

**Criando agentes**

A criação de agentes é feita definindo o serviço de inferência (provedor de LLM), um
conjunto de instruções que o agente de IA deve seguir e um `name` atribuído.
Instale as dependências do curso e configure seu projeto do Microsoft Foundry
usando o [guia de configuração do curso](../00-course-setup/README.md) antes de executar
estes exemplos.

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

Para um endpoint independente do Azure OpenAI, consulte o [exemplo do Azure OpenAI da Lição 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se você também usar OpenAI, defina `OPENAI_API_KEY` no ambiente. `OpenAIChatClient`
usa a API Responses e `OpenAIChatCompletionClient` usa a API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para um endpoint compatível com OpenAI Chat Completions, especifique a URL base e o modelo.
Este exemplo de [MiniMax](https://platform.minimaxi.com/) também requer `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos que usam o protocolo A2A, consulte o [exemplo de A2A da Lição 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executando agentes**

Use `agent.run()` para obter uma resposta completa. Para receber atualizações assim que chegarem,
itere por `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada execução de agente também pode ter opções para personalizar parâmetros como `max_tokens` usado pelo agente, `tools` que esse agente pode chamar e até mesmo o próprio `model` usado pelo agente.

Isso é útil quando modelos ou ferramentas específicos são necessários para concluir a tarefa de um usuário.

**Ferramentas**

As ferramentas podem ser definidas ao definir o agente:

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

e também ao executar o agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessões do agente**

Use `agent.create_session()` e passe a mesma sessão para cada execução para manter
o estado da conversa entre turnos. Uma execução sem sessão não compartilha contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Você pode serializar a sessão para armazená-la e usá-la posteriormente:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware de agente**

Os agentes interagem com ferramentas e LLMs para concluir as tarefas dos usuários. Em certos cenários, queremos executar ou acompanhar ações intermediárias nessas interações. O middleware de agente permite fazer isso por meio de:

*Middleware de função*

Esse middleware permite executar uma ação entre o agente e uma função/ferramenta que ele chamará. Um exemplo de uso seria quando você quisesse registrar algumas informações sobre a chamada da função.

No código abaixo, `next` define se o próximo middleware ou a função em si deve ser chamado.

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

Esse middleware permite executar ou registrar uma ação entre o agente e as solicitações enviadas ao LLM.

Isso contém informações importantes, como o `messages` que está sendo enviado ao serviço de IA.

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

**Memória do agente**

Como abordado na lição `Agentic Memory`, a memória é um elemento importante para permitir que o agente opere em diferentes contextos. O MAF oferece vários tipos diferentes de memória:

*Armazenamento em memória*

Essa é a memória armazenada nas sessões durante a execução do aplicativo.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensagens persistentes*

Essa memória é usada para armazenar o histórico da conversa entre diferentes sessões. Ela é definida usando `chat_message_store_factory`:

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

*Memória dinâmica*

Essa memória é adicionada ao contexto antes da execução dos agentes. Essas memórias podem ser armazenadas em serviços externos, como mem0:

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

**Observabilidade do agente**

A observabilidade é importante para criar sistemas agênticos confiáveis e fáceis de manter. O MAF integra-se ao OpenTelemetry para fornecer rastreamentos e métricas que melhoram a observabilidade.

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

### Fluxos de trabalho

O MAF oferece fluxos de trabalho com etapas predefinidas para concluir uma tarefa, que incluem agentes de IA como componentes dessas etapas.

Os fluxos de trabalho são compostos por diferentes componentes que permitem um melhor controle do fluxo. Eles também possibilitam **orquestração multiagente** e **pontos de verificação** para salvar os estados do fluxo de trabalho.

Os principais componentes de um fluxo de trabalho são:

**Executores**

Os executores recebem mensagens de entrada, realizam as tarefas atribuídas e produzem uma mensagem de saída. Isso faz o fluxo de trabalho avançar rumo à conclusão da tarefa maior. Os executores podem ser agentes de IA ou lógica personalizada.

**Arestas**

As arestas são usadas para definir o fluxo de mensagens em um fluxo de trabalho. Elas podem ser:

*Arestas diretas* - Conexões simples, de um para um, entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arestas condicionais* - Ativadas quando uma determinada condição é atendida. Por exemplo, quando não há quartos de hotel disponíveis, um executor pode sugerir outras opções.

*Arestas switch-case* - Direcionam mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagens tiver acesso prioritário, suas tarefas serão tratadas por outro fluxo de trabalho.

*Arestas fan-out* - Enviam uma mensagem para vários destinos.

*Arestas fan-in* - Reúnem várias mensagens de diferentes executores e as enviam para um único destino.

**Eventos**

Para oferecer melhor observabilidade dos fluxos de trabalho, o MAF fornece eventos integrados para a execução, incluindo:

- `WorkflowStartedEvent`  - A execução do fluxo de trabalho é iniciada
- `WorkflowOutputEvent` - O fluxo de trabalho produz uma saída
- `WorkflowErrorEvent` - O fluxo de trabalho encontra um erro
- `ExecutorInvokeEvent`  - O executor começa o processamento
- `ExecutorCompleteEvent`  -  O executor termina o processamento
- `RequestInfoEvent` - Uma solicitação é emitida

## Padrões avançados do MAF

As seções acima abordam os principais conceitos do Microsoft Agent Framework. À medida que você cria agentes mais complexos, considere os seguintes padrões avançados:

- **Composição de middleware**: Encadeie vários manipuladores de middleware (registro em log, autenticação, limitação de taxa) usando middleware de função e de chat para controlar com precisão o comportamento do agente.
- **Pontos de verificação de fluxo de trabalho**: Use eventos e serialização de fluxos de trabalho para salvar e retomar processos de agentes de longa duração.
- **Seleção dinâmica de ferramentas**: Combine RAG sobre descrições de ferramentas com o registro de ferramentas do MAF para apresentar apenas as ferramentas relevantes para cada consulta.
- **Transferência entre vários agentes**: Use arestas de fluxo de trabalho e roteamento condicional para orquestrar transferências entre agentes especializados.

## Hospedando agentes LangChain / LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — você não está limitado a agentes escritos com o MAF. Se você já tem um agente criado com **LangChain** ou **LangGraph**, pode executá-lo como um **agente hospedado do Microsoft Foundry** para que o Foundry gerencie o runtime, as sessões, o dimensionamento, a identidade e os endpoints de protocolo, enquanto a lógica do agente permanece no LangGraph.

Isso é feito com o pacote `langchain_azure_ai.agents.hosting`, que expõe um grafo LangGraph compilado pelos mesmos protocolos usados pelos agentes hospedados do Foundry.

**1. Instale o extra de hospedagem:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O extra `hosting` instala as bibliotecas de protocolo do Foundry: `azure-ai-agentserver-responses` (o endpoint `/responses` compatível com OpenAI) e `azure-ai-agentserver-invocations` (o endpoint `/invocations` genérico).

**2. Escolha um protocolo de hospedagem:**

| Protocolo | Classe de host | Endpoint | Use quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Você quer chat compatível com OpenAI, streaming, histórico de respostas e encadeamento de conversas — a opção padrão recomendada para agentes conversacionais. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Você precisa de um formato JSON personalizado, um endpoint no estilo webhook ou processamento não conversacional. |

Como a **API Responses é a API principal para o desenvolvimento de agentes no Foundry**, comece com `ResponsesHostServer` para a maioria dos agentes.

**3. Configure as variáveis de ambiente** (`az login` primeiro para que `DefaultAzureCredential` possa autenticar):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente for executado posteriormente como agente hospedado no Foundry, a plataforma injetará `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

**4. Exponha um agente LangGraph pelo protocolo Responses:**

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

Execute-o localmente com `python main.py` e, em seguida, envie uma solicitação Responses para `http://localhost:8088/responses`.

**Principais comportamentos:**

- **Conversas**: Os clientes continuam uma conversa passando `previous_response_id` ou um ID `conversation`. Se o grafo for compilado com um ponto de verificação LangGraph, o Foundry associa o estado da conversa ao ponto de verificação (use um ponto de verificação durável em produção; `MemorySaver` é adequado para testes locais).
- **Intervenção humana**: Se o grafo usar `interrupt()` do LangGraph, `ResponsesHostServer` expõe a interrupção pendente como um item `function_call` / `mcp_approval_request` de Responses, e os clientes retomam com um `function_call_output` / `mcp_approval_response` correspondente.
- **Implantação no Foundry**: Este exemplo local de `ResponsesHostServer` não é, por si só, um modelo de implantação do Foundry. Para uma implantação real, siga o [guia de início rápido atual para agentes hospedados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecione o caminho do LangChain/LangGraph e use o [exemplo mantido de agente hospedado do Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A implantação exige a função **Foundry Project Manager** e pré-requisitos adicionais do projeto; revise o modelo antes de provisionar recursos.

Uma versão local executável deste exemplo está em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para ver o passo a passo completo de hospedagem do LangGraph, incluindo o protocolo Invocations, esquemas de solicitação personalizados e solução de problemas, consulte [Hospedar agentes do LangGraph como agentes hospedados do Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de código 

Os exemplos de código do Microsoft Agent Framework podem ser encontrados neste repositório nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Tem mais perguntas sobre o Microsoft Agent Framework?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Memória para agentes de IA](../13-agent-memory/README.md)

## Próxima lição

[Construindo agentes de uso do computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->