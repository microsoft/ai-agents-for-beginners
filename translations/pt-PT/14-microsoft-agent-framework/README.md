# Explorando o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-PT/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição irá abordar:

- Compreensão do Microsoft Agent Framework: Funcionalidades-chave e Valor  
- Exploração dos Conceitos-chave do Microsoft Agent Framework
- Padrões Avançados do MAF: Workflows, Middleware e Memória

## Objetivos de Aprendizagem

Após completar esta lição, saberá como:

- Construir Agentes de IA Prontos para Produção usando o Microsoft Agent Framework
- Aplicar as funcionalidades core do Microsoft Agent Framework aos seus Casos de Uso Agénticos
- Usar padrões avançados incluindo workflows, middleware e observabilidade

## Exemplos de Código 

Exemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório nos ficheiros `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Compreendendo o Microsoft Agent Framework

![Framework Intro](../../../translated_images/pt-PT/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é o framework unificado da Microsoft para construir agentes de IA. Oferece a flexibilidade para abordar a ampla variedade de casos de uso agénticos vistos tanto em ambientes de produção como de investigação, incluindo:

- **Orquestração Sequencial de Agentes** em cenários onde são necessários workflows passo a passo.
- **Orquestração Concorrente** em cenários onde os agentes necessitam completar tarefas ao mesmo tempo.
- **Orquestração de Chat em Grupo** em cenários onde agentes podem colaborar juntos numa tarefa.
- **Orquestração de Passagem** em cenários onde agentes passam a tarefa um ao outro conforme as subtarefas são completadas.
- **Orquestração Magnética** em cenários onde um agente gestor cria e modifica uma lista de tarefas e gere a coordenação dos subagentes para completar a tarefa.

Para fornecer Agentes de IA em Produção, o MAF inclui também funcionalidades para:

- **Observabilidade** através do uso do OpenTelemetry onde cada ação do Agente de IA incluindo invocação de ferramentas, passos da orquestração, fluxos de raciocínio e monitorização de desempenho é feita através dos dashboards Microsoft Foundry.
- **Segurança** ao hospedar agentes nativamente na Microsoft Foundry que inclui controlos de segurança como acesso baseado em função, tratamento de dados privados e segurança integrada de conteúdo.
- **Durabilidade** pois workflows e threads de agentes podem pausar, retomar e recuperar de erros, permitindo processos de longa duração.
- **Controlo** pois workflows com intervenção humana são suportados, onde tarefas são marcadas como requerendo aprovação humana.

O Microsoft Agent Framework está também focado em ser interoperável por:

- **Ser Cloud-agnóstico** - Agentes podem correr em containers, on-premises e em várias nuvens diferentes.
- **Ser Provider-agnóstico** - Agentes podem ser criados pelo seu SDK preferido, incluindo Azure OpenAI e OpenAI.
- **Integrar Padrões Abertos** - Agentes podem utilizar protocolos como Agent-to-Agent (A2A) e Model Context Protocol (MCP) para descobrir e usar outros agentes e ferramentas.
- **Plugins e Conetores** - Podem ser feitas conexões a serviços de dados e memória como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vamos ver como estas funcionalidades são aplicadas a alguns dos conceitos centrais do Microsoft Agent Framework.

Execute o seu código Microsoft Agent Framework localmente, implante-o na Microsoft Foundry como agente alojado, ou conecte-o a um agente de prompt Foundry. Usar um agente de prompt significa que o Foundry executa a orquestração desse agente; implantar um agente alojado significa que o seu código gere a orquestração enquanto o Foundry gere a hospedagem. Reveja [Tipos de agentes Microsoft num relance na Lição 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-microsoft-de-um-olhar) para separar a sua escolha de framework da sua escolha de runtime e hosting.

## Conceitos-chave do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-PT/agent-components.410a06daf87b4fef.webp)

**Criar Agentes**

A criação de agentes é feita definindo o serviço de inferência (Fornecedor de LLM), um
conjunto de instruções para o Agente IA seguir, e um `name` atribuído.
Instale as dependências do curso e configure o seu projeto Microsoft Foundry
usando o [guia de configuração do curso](../00-course-setup/README.md) antes de correr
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

Para um endpoint Azure OpenAI autónomo, veja o [exemplo Lição 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se usar também OpenAI, defina `OPENAI_API_KEY` no seu ambiente. `OpenAIChatClient`
usa a API de Responses e `OpenAIChatCompletionClient` usa a API de Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para um endpoint OpenAI-compatible Chat Completions, especifique o seu URL base e modelo.
Este exemplo [MiniMax](https://platform.minimaxi.com/) também requer `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos usando o protocolo A2A, veja o [exemplo Lição 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executar Agentes**

Use `agent.run()` para uma resposta completa. Para receber atualizações à medida que chegam,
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

Cada execução de agente também pode ter opções para personalizar parâmetros como `max_tokens` usados pelo agente, `tools` que este agente pode chamar, e até o próprio `model` usado para o agente.

Isto é útil em casos onde modelos ou ferramentas específicas são requeridos para completar a tarefa do utilizador.

**Ferramentas**

Ferramentas podem ser definidas tanto ao definir o agente:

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
o estado da conversa entre turnos. Uma execução sem sessão não partilha o contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pode então serializar a sessão para a armazenar para uso posterior:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware do Agente**

Agentes interagem com ferramentas e LLMs para completar tarefas do utilizador. Em certos cenários, queremos executar ou registar entre essas interações. Middleware do agente permite-nos fazer isto através de:

*Middleware de Função*

Este middleware permite executar uma ação entre o agente e uma função/ferramenta que ele irá chamar. Um exemplo de quando isso seria usado é quando poderá querer registar uma chamada de função.

No código abaixo `next` define se o próximo middleware ou a função real deve ser chamada.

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

Este middleware permite executar ou registar uma ação entre o agente e os pedidos ao LLM.

Isto contém informação importante como os `messages` que estão a ser enviados ao serviço de IA.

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

Como coberto na lição `Agentic Memory`, a memória é um elemento importante para permitir que o agente opere sobre diferentes contextos. O MAF oferece vários tipos diferentes de memórias:

*Armazenamento em Memória*

Esta é a memória guardada em sessões durante o runtime da aplicação.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensagens Persistentes*

Esta memória é usada para guardar o histórico da conversa ao longo de diferentes sessões. É definida usando o `chat_message_store_factory`:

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

Esta memória é adicionada ao contexto antes dos agentes serem executados. Estas memórias podem ser guardadas em serviços externos como mem0:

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

A observabilidade é importante para construir sistemas agénticos confiáveis e mantíveis. O MAF integra-se com OpenTelemetry para providenciar tracing e medidores para melhor observabilidade.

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

Workflows são compostos de diferentes componentes que permitem melhor controlo do fluxo. Workflows também permitem **orquestração multiagente** e **checkpointing** para salvar estados do workflow.

Os componentes principais de um workflow são:

**Executores**

Executores recebem mensagens de entrada, executam as suas tarefas atribuídas, e depois produzem uma mensagem de saída. Isto move o workflow em direção à conclusão da tarefa maior. Executores podem ser agentes de IA ou lógica customizada.

**Edges (Arestas)**

Edges são usados para definir o fluxo de mensagens em um workflow. Estes podem ser:

*Edges Diretos* - Conexões simples um-para-um entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Edges Condicionados* - Ativados depois de uma certa condição ser cumprida. Por exemplo, quando quartos de hotel não estão disponíveis, um executor pode sugerir outras opções.

*Edges de Switch-case* - Direcionar mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagens tem acesso prioritário e as suas tarefas serão tratadas por outro workflow.

*Edges Fan-out* - Enviar uma mensagem para múltiplos alvos.

*Edges Fan-in* - Recolher múltiplas mensagens de diferentes executores e enviar a um único alvo.

**Eventos**

Para providenciar melhor observabilidade nos workflows, o MAF oferece eventos integrados para execução incluindo:

- `WorkflowStartedEvent`  - Início da execução do workflow
- `WorkflowOutputEvent` - Workflow produz uma saída
- `WorkflowErrorEvent` - Workflow encontra um erro
- `ExecutorInvokeEvent`  - Executor inicia o processamento
- `ExecutorCompleteEvent`  - Executor termina o processamento
- `RequestInfoEvent` - Um pedido é emitido

## Padrões Avançados do MAF

As secções acima cobrem os conceitos chave do Microsoft Agent Framework. Conforme construir agentes mais complexos, aqui estão alguns padrões avançados a considerar:

- **Composição de Middleware**: Encadear múltiplos manipuladores de middleware (logging, autenticação, rate-limiting) usando middleware de função e chat para controlo detalhado do comportamento do agente.
- **Checkpointing de Workflow**: Usar eventos de workflow e serialização para salvar e retomar processos longos de agentes.
- **Seleção Dinâmica de Ferramentas**: Combinar RAG sobre descrições de ferramentas com o registo de ferramentas do MAF para apresentar só as ferramentas relevantes por consulta.
- **Passagem Multiagente**: Usar edges de workflow e roteamento condicional para orquestrar passagens entre agentes especializados.

## Hospedar Agentes LangChain / LangGraph na Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — não está limitado a agentes escritos com MAF. Se já tem um agente construído com **LangChain** ou **LangGraph**, pode executá-lo como um **agente alojado Microsoft Foundry** para que a Foundry gere o runtime, sessões, escalamento, identidade, e endpoints de protocolo para si, enquanto a lógica do seu agente permanece no LangGraph.

Isto é feito com o pacote `langchain_azure_ai.agents.hosting`, que expõe um grafo LangGraph compilado sobre os mesmos protocolos usados pelos agentes alojados Foundry.

**1. Instale o extra de hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O extra `hosting` instala as bibliotecas do protocolo Foundry: `azure-ai-agentserver-responses` (o endpoint `/responses` compatível com OpenAI) e `azure-ai-agentserver-invocations` (o endpoint genérico `/invocations`).

**2. Escolha um protocolo de hosting:**

| Protocolo | Classe de Host | Endpoint | Use quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Quer chat compatível com OpenAI, streaming, histórico de respostas e threading de conversação — o recomendado por defeito para agentes conversacionais. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Precisa de uma forma JSON customizada, um endpoint estilo webhook, ou processamento não conversacional. |

Porque a **API Responses é a API principal para desenvolvimento estilo agente no Foundry**, comece com `ResponsesHostServer` para a maioria dos agentes.

**3. Configure variáveis de ambiente** (`az login` primeiro para `DefaultAzureCredential` poder autenticar):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente for executado como agente alojado no Foundry, a plataforma injeta `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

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

Execute localmente com `python main.py`, depois envie um pedido Responses para `http://localhost:8088/responses`.

**Comportamentos chave:**

- **Conversações**: Clientes continuam a conversa passando `previous_response_id` ou um ID `conversation`. Se o seu grafo é compilado com checkpoint LangGraph, o Foundry associa o estado da conversa ao checkpoint (use checkpoint durável em produção; `MemorySaver` é aceitável para testes locais).
- **Intervenção humana**: Se o seu grafo usa `interrupt()` LangGraph, `ResponsesHostServer` apresenta o interrupt pendente como um item `function_call` / `mcp_approval_request` Responses, e os clientes retomam com uma resposta correspondente `function_call_output` / `mcp_approval_response`.
- **Implante no Foundry**: Use a Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, requer Docker), depois `azd provision` e `azd deploy`. O deployment de agentes alojados requer a função **Foundry Project Manager**.

Uma versão executável deste exemplo está em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para a walkthrough completa (protocolo Invocations, esquemas customizados de requisição, e resolução de problemas), veja [Hospedar agentes LangGraph como agentes alojados Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de Código 

Exemplos de código para Microsoft Agent Framework podem ser encontrados neste repositório nos ficheiros `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Tem Mais Perguntas Sobre o Microsoft Agent Framework?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para encontrar outros aprendizes, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre Agentes de IA.
## Aula Anterior

[Memória para Agentes de IA](../13-agent-memory/README.md)

## Próxima Aula

[Construir Agentes de Utilização de Computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->