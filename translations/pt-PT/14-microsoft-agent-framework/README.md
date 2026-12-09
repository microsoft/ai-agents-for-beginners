# Explorar o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-PT/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição abordará:

- Compreender o Microsoft Agent Framework: principais funcionalidades e valor  
- Explorar os principais conceitos do Microsoft Agent Framework
- Padrões avançados do MAF: fluxos de trabalho, middleware e memória

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Criar agentes de IA prontos para produção com o Microsoft Agent Framework
- Aplicar as funcionalidades principais do Microsoft Agent Framework aos seus casos de utilização agentiva
- Utilizar padrões avançados, incluindo fluxos de trabalho, middleware e observabilidade

## Exemplos de código 

Os exemplos de código do [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) encontram-se neste repositório nos ficheiros `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Compreender o Microsoft Agent Framework

![Framework Intro](../../../translated_images/pt-PT/framework-intro.077af16617cf130c.webp)

O [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é a framework unificada da Microsoft para criar agentes de IA. Oferece flexibilidade para responder à grande variedade de casos de utilização agentiva encontrados em ambientes de produção e de investigação, incluindo:

- **Orquestração sequencial de agentes** em cenários que requerem fluxos de trabalho passo a passo.
- **Orquestração concorrente** em cenários em que os agentes têm de concluir tarefas ao mesmo tempo.
- **Orquestração por chat de grupo** em cenários em que os agentes podem colaborar numa tarefa.
- **Orquestração por transferência** em cenários em que os agentes passam a tarefa uns aos outros à medida que as subtarefas são concluídas.
- **Orquestração magnética** em cenários em que um agente gestor cria e modifica uma lista de tarefas e coordena os subagentes para concluir a tarefa.

Para disponibilizar agentes de IA em produção, o MAF também inclui funcionalidades para:

- **Observabilidade** através da utilização do OpenTelemetry, com acompanhamento de todas as ações do agente de IA, incluindo invocação de ferramentas, etapas de orquestração, fluxos de raciocínio e monitorização do desempenho através dos dashboards do Microsoft Foundry.
- **Segurança** através do alojamento nativo de agentes no Microsoft Foundry, que inclui controlos de segurança como acesso baseado em funções, tratamento de dados privados e segurança de conteúdos integrada.
- **Durabilidade**, uma vez que as threads dos agentes e os fluxos de trabalho podem ser interrompidos, retomados e recuperados de erros, permitindo processos de execução prolongada.
- **Controlo**, uma vez que são suportados fluxos de trabalho com intervenção humana, nos quais as tarefas são assinaladas como necessitando de aprovação humana.

O Microsoft Agent Framework também se concentra na interoperabilidade através de:

- **Independência da cloud** - Os agentes podem ser executados em contentores, em instalações locais e em várias clouds.
- **Independência do fornecedor** - Os agentes podem ser criados através do SDK da sua preferência, incluindo Azure OpenAI e OpenAI
- **Integração de normas abertas** - Os agentes podem utilizar protocolos como Agent-to-Agent(A2A) e Model Context Protocol (MCP) para descobrir e utilizar outros agentes e ferramentas.
- **Plug-ins e conectores** - É possível estabelecer ligações a serviços de dados e memória, como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vejamos como estas funcionalidades se aplicam a alguns dos conceitos principais do Microsoft Agent Framework.

Execute o seu código do Microsoft Agent Framework localmente, implemente-o no Microsoft Foundry como agente alojado ou ligue-o a um agente de prompt do Foundry. A utilização de um agente de prompt significa que o Foundry executa a orquestração desse agente; a implementação de um agente alojado significa que o seu código controla a orquestração, enquanto o Foundry gere o alojamento. Consulte [Tipos de agentes da Microsoft numa perspetiva geral na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir a escolha da framework das opções de execução e alojamento.

## Conceitos principais do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-PT/agent-components.410a06daf87b4fef.webp)

**Criar agentes**

A criação de agentes é feita através da definição do serviço de inferência (fornecedor de LLM), de um
conjunto de instruções a seguir pelo agente de IA e de um `name` atribuído.
Instale as dependências do curso e configure o seu projeto do Microsoft Foundry
utilizando o [guia de configuração do curso](../00-course-setup/README.md) antes de executar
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

Para um ponto final autónomo do Azure OpenAI, consulte o [exemplo do Azure OpenAI da Lição 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se também utilizar o OpenAI, defina `OPENAI_API_KEY` no seu ambiente. `OpenAIChatClient`
utiliza a API Responses e `OpenAIChatCompletionClient` utiliza a API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para um ponto final Chat Completions compatível com OpenAI, especifique o URL base e o modelo.
Este exemplo de [MiniMax](https://platform.minimaxi.com/) também requer `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos que utilizam o protocolo A2A, consulte o [exemplo A2A da Lição 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executar agentes**

Utilize `agent.run()` para obter uma resposta completa. Para receber atualizações à medida que chegam,
percorra `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada execução do agente também pode ter opções para personalizar parâmetros, como `max_tokens` utilizado pelo agente, `tools` que o agente pode chamar e até mesmo o próprio `model` utilizado pelo agente.

Isto é útil nos casos em que são necessários modelos ou ferramentas específicos para concluir a tarefa de um utilizador.

**Ferramentas**

As ferramentas podem ser definidas durante a definição do agente:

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

e também durante a execução do agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessões de agente**

Utilize `agent.create_session()` e passe a mesma sessão a cada execução para manter
o estado da conversa entre turnos. Uma execução sem sessão não partilha contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pode então serializar a sessão para a guardar e utilizar mais tarde:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware de agente**

Os agentes interagem com ferramentas e LLMs para concluir as tarefas dos utilizadores. Em determinados cenários, queremos executar ou acompanhar ações entre estas interações. O middleware de agente permite-nos fazê-lo através de:

*Middleware de função*

Este middleware permite-nos executar uma ação entre o agente e uma função/ferramenta que este irá chamar. Um exemplo da sua utilização é quando se pretende registar algumas informações sobre a chamada à função.

No código abaixo, `next` define se deve ser chamado o middleware seguinte ou a função propriamente dita.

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

Este middleware permite-nos executar ou registar uma ação entre o agente e os pedidos enviados ao LLM.

Contém informações importantes, como `messages` que estão a ser enviadas para o serviço de IA.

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

Conforme abordado na lição `Agentic Memory`, a memória é um elemento importante para permitir que o agente opere em diferentes contextos. O MAF oferece vários tipos de memória:

*Armazenamento em memória*

Esta é a memória armazenada nas sessões durante a execução da aplicação.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mensagens persistentes*

Esta memória é utilizada para armazenar o histórico da conversa entre sessões diferentes. É definida através de `chat_message_store_factory` :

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

Esta memória é adicionada ao contexto antes da execução dos agentes. Estas memórias podem ser armazenadas em serviços externos, como o mem0:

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

**Observabilidade dos agentes**

A observabilidade é importante para criar sistemas agentivos fiáveis e fáceis de manter. O MAF integra-se com o OpenTelemetry para fornecer rastreios e métricas que melhoram a observabilidade.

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

Os fluxos de trabalho são constituídos por diferentes componentes que permitem um melhor controlo do fluxo. Também permitem a **orquestração de vários agentes** e a **criação de pontos de verificação** para guardar o estado dos fluxos de trabalho.

Os componentes principais de um fluxo de trabalho são:

**Executores**

Os executores recebem mensagens de entrada, executam as tarefas que lhes foram atribuídas e, em seguida, produzem uma mensagem de saída. Isto faz avançar o fluxo de trabalho até à conclusão da tarefa mais abrangente. Os executores podem ser agentes de IA ou lógica personalizada.

**Arestas**

As arestas são utilizadas para definir o fluxo de mensagens num fluxo de trabalho. Podem ser:

*Arestas diretas* - Ligações simples, um para um, entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arestas condicionais* - Ativadas quando uma determinada condição é satisfeita. Por exemplo, quando os quartos de hotel não estão disponíveis, um executor pode sugerir outras opções.

*Arestas switch-case* - Encaminham mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagens tiver acesso prioritário, as respetivas tarefas serão tratadas através de outro fluxo de trabalho.

*Arestas fan-out* - Enviam uma mensagem para vários destinos.

*Arestas fan-in* - Recolhem várias mensagens de diferentes executores e enviam-nas para um único destino.

**Eventos**

Para proporcionar uma melhor observabilidade dos fluxos de trabalho, o MAF oferece eventos de execução integrados, incluindo:

- `WorkflowStartedEvent`  - A execução do fluxo de trabalho começa
- `WorkflowOutputEvent` - O fluxo de trabalho produz uma saída
- `WorkflowErrorEvent` - O fluxo de trabalho encontra um erro
- `ExecutorInvokeEvent`  - O executor começa a processar
- `ExecutorCompleteEvent`  -  O executor termina o processamento
- `RequestInfoEvent` - É emitido um pedido

## Padrões avançados do MAF

As secções acima abordam os principais conceitos do Microsoft Agent Framework. À medida que cria agentes mais complexos, considere os seguintes padrões avançados:

- **Composição de middleware**: Encadeie vários handlers de middleware (registo, autenticação, limitação de taxa) utilizando middleware de função e de chat para controlar detalhadamente o comportamento dos agentes.
- **Pontos de verificação de fluxos de trabalho**: Utilize eventos e serialização de fluxos de trabalho para guardar e retomar processos de agentes de execução prolongada.
- **Seleção dinâmica de ferramentas**: Combine RAG sobre descrições de ferramentas com o registo de ferramentas do MAF para apresentar apenas as ferramentas relevantes para cada consulta.
- **Transferência entre vários agentes**: Utilize arestas de fluxo de trabalho e encaminhamento condicional para orquestrar transferências entre agentes especializados.

## Alojar agentes LangChain / LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável com outras frameworks** — não está limitado a agentes escritos com o MAF. Se já tiver um agente criado com **LangChain** ou **LangGraph**, pode executá-lo como **agente alojado no Microsoft Foundry**, para que o Foundry faça a gestão do ambiente de execução, das sessões, do dimensionamento, da identidade e dos pontos finais de protocolo, enquanto a lógica do agente permanece no LangGraph.

Isto é feito com o pacote `langchain_azure_ai.agents.hosting`, que expõe um grafo LangGraph compilado através dos mesmos protocolos utilizados pelos agentes alojados no Foundry.

**1. Instale o extra de alojamento:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O extra `hosting` instala as bibliotecas de protocolo do Foundry: `azure-ai-agentserver-responses` (o ponto final `/responses` compatível com OpenAI) e `azure-ai-agentserver-invocations` (o ponto final `/invocations` genérico).

**2. Escolha um protocolo de alojamento:**

| Protocolo | Classe de alojamento | Ponto final | Utilizar quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Pretende chat compatível com OpenAI, transmissão em fluxo, histórico de respostas e encadeamento de conversas — a opção predefinida recomendada para agentes conversacionais. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Precisa de uma estrutura JSON personalizada, de um ponto final ao estilo webhook ou de processamento não conversacional. |

Uma vez que a **API Responses é a API principal para o desenvolvimento de agentes no Foundry**, comece com `ResponsesHostServer` para a maioria dos agentes.

**3. Configure as variáveis de ambiente** (`az login` primeiro, para que `DefaultAzureCredential` possa autenticar-se):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente for posteriormente executado como agente alojado no Foundry, a plataforma injeta `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

**4. Exponha um agente LangGraph através do protocolo Responses:**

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

Execute-o localmente com `python main.py` e, em seguida, envie um pedido Responses para `http://localhost:8088/responses`.

**Comportamentos principais:**

- **Conversas**: Os clientes continuam uma conversa passando `previous_response_id` ou um ID `conversation`. Se o seu grafo for compilado com um checkpointer do LangGraph, o Foundry associa o estado da conversa ao ponto de verificação (utilize um checkpointer durável em produção; `MemorySaver` é adequado para testes locais).
- **Intervenção humana**: Se o seu grafo utilizar `interrupt()` do LangGraph, `ResponsesHostServer` apresenta a interrupção pendente como um item Responses `function_call` / `mcp_approval_request`, e os clientes retomam com um `function_call_output` / `mcp_approval_response` correspondente.
- **Implementar no Foundry**: Este exemplo local de `ResponsesHostServer` não é, por si só, um modelo de implementação no Foundry. Para uma implementação efetiva, siga o [guia de início rápido atual para agentes alojados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecione o percurso LangChain/LangGraph e utilize o [exemplo mantido de agente alojado no Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A implementação requer a função **Foundry Project Manager** e outros pré-requisitos do projeto; consulte o modelo antes de aprovisionar recursos.

Uma versão local executável deste exemplo encontra-se em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para consultar o tutorial completo de alojamento do LangGraph, incluindo o protocolo Invocations, esquemas de pedidos personalizados e resolução de problemas, veja [Alojar agentes LangGraph como agentes alojados no Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de código 

Os exemplos de código do Microsoft Agent Framework podem ser encontrados neste repositório nos ficheiros `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Tem mais perguntas sobre o Microsoft Agent Framework?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar nas sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Memória para agentes de IA](../13-agent-memory/README.md)

## Lição seguinte

[Criar agentes de utilização do computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->