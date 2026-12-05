# Explorando o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-BR/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição cobrirá:

- Compreendendo o Microsoft Agent Framework: Recursos principais e valor  
- Explorando os conceitos chave do Microsoft Agent Framework
- Padrões avançados do MAF: Workflows, Middleware e Memória

## Objetivos de Aprendizagem

Após concluir esta lição, você saberá como:

- Construir Agentes de IA prontos para produção usando o Microsoft Agent Framework
- Aplicar os recursos principais do Microsoft Agent Framework aos seus casos de uso agenticos
- Usar padrões avançados incluindo workflows, middleware e observabilidade

## Exemplos de Código 

Exemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Compreendendo o Microsoft Agent Framework

![Framework Intro](../../../translated_images/pt-BR/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é a estrutura unificada da Microsoft para construção de agentes de IA. Ele oferece a flexibilidade para atender à ampla variedade de casos de uso agenticos vistos tanto em ambientes de produção quanto de pesquisa, incluindo:

- **Orquestração Sequencial de Agentes** em cenários onde são necessários workflows passo a passo.
- **Orquestração Concorrente** em cenários onde os agentes precisam completar tarefas ao mesmo tempo.
- **Orquestração de Chat em Grupo** em cenários onde agentes podem colaborar juntos em uma tarefa.
- **Orquestração de Transferência** em cenários onde agentes transferem a tarefa entre si conforme as subtarefas são concluídas.
- **Orquestração Magnética** em cenários onde um agente gerente cria e modifica uma lista de tarefas e gerencia a coordenação de subagentes para completar a tarefa.

Para entregar Agentes de IA em Produção, o MAF também inclui recursos para:

- **Observabilidade** por meio do uso do OpenTelemetry onde toda ação do Agente de IA, incluindo invocação de ferramentas, passos de orquestração, fluxos de raciocínio e monitoramento de performance através dos dashboards do Microsoft Foundry.
- **Segurança** ao hospedar agentes nativamente no Microsoft Foundry, que inclui controles de segurança como acesso baseado em função, tratamento de dados privados e segurança de conteúdo embutida.
- **Durabilidade** pois threads e workflows do agente podem pausar, retomar e recuperar de erros, o que possibilita processos longos.
- **Controle** pois workflows com interação humana são suportados onde tarefas são marcadas como requerendo aprovação humana.

O Microsoft Agent Framework também foca em ser interoperável por:

- **Ser agnóstico à nuvem** - Agentes podem rodar em containers, on-premises e em múltiplas nuvens diferentes.
- **Ser agnóstico ao provedor** - Agentes podem ser criados através do seu SDK preferido, incluindo Azure OpenAI e OpenAI.
- **Integrar Padrões Abertos** - Agentes podem utilizar protocolos como Agent-to-Agent (A2A) e Model Context Protocol (MCP) para descobrir e usar outros agentes e ferramentas.
- **Plugins e Conectores** - Conexões podem ser realizadas com serviços de dados e memória como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vamos ver como esses recursos são aplicados a alguns dos conceitos principais do Microsoft Agent Framework.

Execute seu código Microsoft Agent Framework localmente, faça o deploy dele no Microsoft Foundry como um agente hospedado, ou conecte-o a um agente de prompt do Foundry. Usar um agente de prompt significa que o Foundry executa a orquestração desse agente; fazer o deploy de um agente hospedado significa que seu código controla a orquestração enquanto o Foundry gerencia a hospedagem. Revise [tipos de agentes Microsoft rapidamente na Lição 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-microsoft-em-resumo) para separar sua escolha de framework das escolhas de runtime e hospedagem.

## Conceitos principais do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-BR/agent-components.410a06daf87b4fef.webp)

**Criando Agentes**

A criação de agentes é feita definindo o serviço de inferência (Provedor LLM), um
conjunto de instruções para o Agente de IA seguir, e um `name` atribuído.
Instale as dependências do curso e configure seu projeto Microsoft Foundry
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

Para um endpoint Azure OpenAI standalone, consulte o [exemplo da Lição 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se você também usar OpenAI, configure `OPENAI_API_KEY` no seu ambiente. `OpenAIChatClient`
usa a API de Respostas e `OpenAIChatCompletionClient` usa a API de Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para um endpoint compatível com OpenAI Chat Completions, especifique sua URL base e modelo.
Este exemplo [MiniMax](https://platform.minimaxi.com/) também requer `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos usando o protocolo A2A, veja o [exemplo da Lição 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executando Agentes**

Use `agent.run()` para uma resposta completa. Para receber atualizações conforme chegam,
itere sobre `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada execução do agente também pode ter opções para personalizar parâmetros como `max_tokens` usados pelo agente, `tools` que o agente pode chamar, e até mesmo o próprio `model` usado para o agente.

Isso é útil em casos onde modelos ou ferramentas específicas são necessárias para completar uma tarefa do usuário.

**Ferramentas**

Ferramentas podem ser definidas tanto na definição do agente:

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

**Sessões do Agente**

Use `agent.create_session()` e passe a mesma sessão para cada execução para manter
o estado de conversa ao longo das interações. Uma execução sem sessão não compartilha contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Você pode então serializar a sessão para armazená-la para uso futuro:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware do Agente**

Agentes interagem com ferramentas e LLMs para completar tarefas dos usuários. Em certos cenários, queremos executar ou rastrear interações entre esses pontos. Middleware de agente nos permite fazer isso através de:

*Middleware de Função*

Este middleware permite executar uma ação entre o agente e uma função/ferramenta que ele chamará. Um exemplo de uso é quando você deseja fazer algum registro (logging) na chamada da função.

No código abaixo `next` define se o próximo middleware ou a função real será chamada.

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

*Middleware de Chat*

Este middleware permite executar ou registrar uma ação entre o agente e as requisições entre o LLM.

Isso contém informações importantes como os `messages` que estão sendo enviados ao serviço de IA.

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

**Memória do Agente**

Como foi abordado na lição `Agentic Memory`, memória é um elemento importante para permitir que o agente opere sobre diferentes contextos. O MAF oferece vários tipos diferentes de memórias:

*Armazenamento em Memória*

Esta é a memória armazenada em sessões durante o tempo de execução da aplicação.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensagens Persistentes*

Esta memória é usada ao armazenar histórico de conversas entre diferentes sessões. É definida usando o `chat_message_store_factory` :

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

*Memória Dinâmica*

Esta memória é adicionada ao contexto antes dos agentes serem executados. Essas memórias podem ser armazenadas em serviços externos tais como mem0:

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

**Observabilidade do Agente**

Observabilidade é importante para construir sistemas agenticos confiáveis e fáceis de manter. O MAF integra-se ao OpenTelemetry para fornecer tracing e métricas para melhor observabilidade.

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

### Workflows

O MAF oferece workflows que são passos pré-definidos para completar uma tarefa e incluem agentes de IA como componentes nesses passos.

Workflows são compostos por diferentes componentes que permitem melhor fluxo de controle. Workflows também habilitam **orquestração multiagente** e **checkpointing** para salvar estados do fluxo de trabalho.

Os componentes principais de um workflow são:

**Executores**

Executores recebem mensagens de entrada, realizam suas tarefas atribuídas e então produzem uma mensagem de saída. Isso move o fluxo de trabalho rumo à conclusão da tarefa maior. Executores podem ser agentes de IA ou lógica personalizada.

**Edges (Arestas)**

Edges são usados para definir o fluxo de mensagens em um workflow. Estes podem ser:

*Edges Diretas* - Conexões simples um-a-um entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Edges Condicionais* - Ativadas após uma certa condição ser satisfeita. Por exemplo, quando quartos de hotel estão indisponíveis, um executor pode sugerir outras opções.

*Edges tipo Switch-case* - Roteiam mensagens para executores diferentes baseados em condições definidas. Por exemplo, se o cliente de viagem tem acesso prioritário e suas tarefas serão tratadas por outro workflow.

*Edges Fan-out* - Enviam uma mensagem para múltiplos destinos.

*Edges Fan-in* - Coletam múltiplas mensagens de diferentes executores e enviam para um destino único.

**Eventos**

Para fornecer melhor observabilidade nos workflows, o MAF oferece eventos embutidos para execução incluindo:

- `WorkflowStartedEvent`  - Início da execução do workflow
- `WorkflowOutputEvent` - Workflow produz uma saída
- `WorkflowErrorEvent` - Workflow encontra um erro
- `ExecutorInvokeEvent`  - Executor começa o processamento
- `ExecutorCompleteEvent`  - Executor termina o processamento
- `RequestInfoEvent` - Uma requisição é emitida

## Padrões Avançados do MAF

As seções acima cobrem os conceitos-chave do Microsoft Agent Framework. Ao construir agentes mais complexos, aqui estão alguns padrões avançados para considerar:

- **Composição de Middleware**: Encadeie múltiplos handlers de middleware (registro, autenticação, limitação de taxa) usando middleware de função e chat para controle detalhado do comportamento do agente.
- **Checkpointing de Workflow**: Use eventos do workflow e serialização para salvar e retomar processos longos de agentes.
- **Seleção Dinâmica de Ferramentas**: Combine RAG sobre descrições de ferramentas com o registro de ferramentas do MAF para apresentar apenas ferramentas relevantes por consulta.
- **Transferência Multiagente**: Use edges de workflow e roteamento condicional para orquestrar transferências entre agentes especializados.

## Hospedando Agentes LangChain / LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — você não está limitado a agentes escritos com MAF. Se você já tem um agente construído com **LangChain** ou **LangGraph**, você pode executá-lo como um **agente hospedado Microsoft Foundry** para que o Foundry gerencie o runtime, sessões, escala, identidade e endpoints de protocolo para você, enquanto a lógica do seu agente permanece no LangGraph.

Isso é feito com o pacote `langchain_azure_ai.agents.hosting`, que expõe um grafo compilado do LangGraph sobre os mesmos protocolos usados por agentes hospedados no Foundry.

**1. Instale o extra de hospedagem:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O extra `hosting` instala as bibliotecas de protocolo Foundry: `azure-ai-agentserver-responses` (o endpoint `/responses` compatível com OpenAI) e `azure-ai-agentserver-invocations` (o endpoint genérico `/invocations`).

**2. Escolha um protocolo de hospedagem:**

| Protocolo | Classe de Host | Endpoint | Use quando |
|----------|----------------|----------|-----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Você quer chat compatível com OpenAI, streaming, histórico de respostas e threading de conversas — o padrão recomendado para agentes conversacionais. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Você precisa de um formato JSON customizado, endpoint estilo webhook, ou processamento não conversacional. |

Como a **API Responses é a principal API para desenvolvimento estilo agente no Foundry**, comece com `ResponsesHostServer` para a maioria dos agentes.

**3. Configure variáveis de ambiente** (`az login` primeiro para que `DefaultAzureCredential` possa autenticar):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente rodar depois como agente hospedado no Foundry, a plataforma injeta `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

**4. Exponha um agente LangGraph sobre o protocolo Responses:**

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

Execute localmente com `python main.py`, depois envie uma requisição Responses para `http://localhost:8088/responses`.

**Comportamentos chave:**

- **Conversas**: Clientes continuam uma conversa passando `previous_response_id` ou um ID `conversation`. Se seu grafo for compilado com um LangGraph checkpointer, o Foundry assinala o estado da conversa ao checkpoint (use um checkpointer durável em produção; `MemorySaver` é suficiente para testes locais).
- **Humano no Loop**: Se seu grafo usar LangGraph `interrupt()`, `ResponsesHostServer` exibe a interrupção pendente como um item `function_call` / `mcp_approval_request` do Responses, e clientes retomam com um `function_call_output` / `mcp_approval_response` correspondente.
- **Deploy no Foundry**: Use o Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, requer Docker), depois `azd provision` e `azd deploy`. Deploy de agente hospedado requer a função de **Foundry Project Manager**.

Uma versão executável deste exemplo está em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para o passo a passo completo (protocolo Invocations, schemas exclusivos de requisição e solução de problemas), veja [Hospedagem de agentes LangGraph como agentes hospedados no Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de Código 

Exemplos de código para o Microsoft Agent Framework podem ser encontrados neste repositório nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Tem Mais Perguntas Sobre o Microsoft Agent Framework?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para encontrar outros aprendizes, participar de horários de atendimento e tirar suas dúvidas sobre Agentes de IA.
## Aula Anterior

[Memória para Agentes de IA](../13-agent-memory/README.md)

## Próxima Aula

[Construindo Agentes de Uso de Computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->