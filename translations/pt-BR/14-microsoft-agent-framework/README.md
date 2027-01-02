# Explorando o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-BR/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição abordará:

- Compreender o Microsoft Agent Framework: principais recursos e valor  
- Explorar os principais conceitos do Microsoft Agent Framework
- Padrões avançados do MAF: workflows, middleware e memória

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como:

- Criar agentes de IA prontos para produção usando o Microsoft Agent Framework
- Aplicar os principais recursos do Microsoft Agent Framework aos seus casos de uso agênticos
- Usar padrões avançados, incluindo workflows, middleware e observabilidade

## Exemplos de código 

Os exemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Compreendendo o Microsoft Agent Framework

![Framework Intro](../../../translated_images/pt-BR/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é o framework unificado da Microsoft para criar agentes de IA. Ele oferece a flexibilidade necessária para atender à grande variedade de casos de uso agênticos encontrados em ambientes de produção e pesquisa, incluindo:

- **Orquestração sequencial de agentes** em cenários que exigem workflows passo a passo.
- **Orquestração concorrente** em cenários nos quais os agentes precisam concluir tarefas ao mesmo tempo.
- **Orquestração por chat em grupo** em cenários nos quais os agentes podem colaborar em uma mesma tarefa.
- **Orquestração por transferência** em cenários nos quais os agentes passam a tarefa uns aos outros à medida que as subtarefas são concluídas.
- **Orquestração magnética** em cenários nos quais um agente gerente cria e modifica uma lista de tarefas e coordena os subagentes para concluí-las.

Para disponibilizar agentes de IA em produção, o MAF também inclui recursos para:

- **Observabilidade** por meio do uso do OpenTelemetry, com o qual cada ação do agente de IA — incluindo invocação de ferramentas, etapas de orquestração, fluxos de raciocínio e monitoramento de desempenho — pode ser acompanhada pelos painéis do Microsoft Foundry.
- **Segurança** ao hospedar agentes nativamente no Microsoft Foundry, que inclui controles de segurança como acesso baseado em função, tratamento de dados privados e segurança de conteúdo integrada.
- **Durabilidade**, pois threads e workflows de agentes podem ser pausados, retomados e recuperados de erros, permitindo processos de execução mais longa.
- **Controle**, pois há suporte para workflows com intervenção humana, nos quais as tarefas são marcadas como necessitando de aprovação humana.

O Microsoft Agent Framework também prioriza a interoperabilidade ao:

- **Ser independente de nuvem** - Os agentes podem ser executados em contêineres, localmente e em várias nuvens diferentes.
- **Ser independente de provedor** - Os agentes podem ser criados usando seu SDK preferido, incluindo Azure OpenAI e OpenAI
- **Integrar padrões abertos** - Os agentes podem usar protocolos como Agent-to-Agent(A2A) e Model Context Protocol (MCP) para descobrir e usar outros agentes e ferramentas.
- **Plugins e conectores** - É possível estabelecer conexões com serviços de dados e memória, como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vamos ver como esses recursos são aplicados a alguns dos principais conceitos do Microsoft Agent Framework.

Execute seu código do Microsoft Agent Framework localmente, implante-o no Microsoft Foundry como um agente hospedado ou conecte-o a um agente de prompt do Foundry. Ao usar um agente de prompt, o Foundry executa a orquestração desse agente; ao implantar um agente hospedado, seu código controla a orquestração, enquanto o Foundry gerencia a hospedagem. Consulte [Tipos de agentes da Microsoft em resumo na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir a escolha do framework das escolhas de runtime e hospedagem.

## Principais conceitos do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-BR/agent-components.410a06daf87b4fef.webp)

**Criando agentes**

A criação de agentes é feita definindo o serviço de inferência (provedor de LLM), um
conjunto de instruções a serem seguidas pelo agente de IA e um `name` atribuído.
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

O Agent Framework também inclui dois clientes OpenAI. A diferença entre eles é qual
API eles chamam:

• **`OpenAIChatClient`**: usa a Responses API, a API mais recente que este curso usa para agentes e ferramentas.

• **`OpenAIChatCompletionClient`**: usa a Chat Completions API, a API mais antiga de "enviar mensagens e receber uma mensagem de volta", ainda usada por muitos aplicativos existentes.

Neste curso, ambos os clientes se conectam a uma implantação de modelo no Microsoft Foundry. Você passa
a eles `azure_endpoint` e `credential`, usando os valores `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_DEPLOYMENT` do [guia de configuração do curso](../00-course-setup/README.md):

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

Se não tiver certeza de qual escolher, escolha `OpenAIChatClient`. O valor `model` é o
nome da implantação do Foundry, então ele segue a
[programação de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
em vez da da OpenAI.

Para um endpoint Chat Completions compatível com OpenAI, especifique sua URL base e o modelo.
Este exemplo da [MiniMax](https://platform.minimaxi.com/) também requer `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos que usam o protocolo A2A, consulte o [exemplo A2A da Lição 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executando agentes**

Use `agent.run()` para obter uma resposta completa. Para receber atualizações à medida que chegam,
faça a iteração em `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada execução de agente também pode ter opções para personalizar parâmetros como `max_tokens` usados pelo agente, `tools` que o agente pode chamar e até mesmo o próprio `model` usado pelo agente.

Isso é útil em situações nas quais modelos ou ferramentas específicos são necessários para concluir a tarefa de um usuário.

**Ferramentas**

As ferramentas podem ser definidas ao criar o agente:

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

**Sessões de agente**

Use `agent.create_session()` e passe a mesma sessão para cada execução para manter
o estado da conversa entre os turnos. Uma execução sem sessão não compartilha contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Você pode então serializar a sessão para armazená-la e usá-la posteriormente:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware de agente**

Os agentes interagem com ferramentas e LLMs para concluir as tarefas dos usuários. Em certos cenários, queremos executar ou acompanhar ações entre essas interações. O middleware de agente nos permite fazer isso por meio de:

*Middleware de função*

Esse middleware nos permite executar uma ação entre o agente e uma função/ferramenta que ele chamará. Um exemplo de uso seria quando você quisesse registrar algumas informações sobre a chamada da função.

No código abaixo, `next` define se o próximo middleware ou a própria função deve ser chamado.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware de chat*

Esse middleware nos permite executar ou registrar uma ação entre o agente e as solicitações enviadas ao LLM.

Isso contém informações importantes, como o `messages` que está sendo enviado ao serviço de IA.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Memória do agente**

Na [lição sobre memória de agente](../13-agent-memory/README.md), você viu por que a memória é importante:
ela permite que um agente se lembre do que você contou, para que você não precise repetir tudo.
O Microsoft Agent Framework oferece três componentes básicos para memória, cada um
construído sobre o anterior. Você não precisa usar os três de uma só vez. Comece com sessões e
adicione os outros quando seu agente precisar deles.

*Memória de curto prazo com sessões*

Uma **sessão** armazena o histórico de uma conversa. Pense nela como um bloco de notas que o agente
mantém enquanto vocês conversam. Você conheceu as sessões na seção Sessões de agente acima:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Não é necessário configurar mais nada. O Agent Framework mantém as mensagens na sessão
para você, usando um **provedor de histórico** integrado (um componente que carrega e salva mensagens)
chamado `InMemoryHistoryProvider`. Esse bloco de notas só dura enquanto seu programa está em execução.

*Salvando uma conversa para usar posteriormente*

Para continuar uma conversa depois que seu aplicativo for reiniciado, salve a sessão e carregue-a novamente.
`to_dict()` transforma a sessão, incluindo seu histórico, em dados simples que você pode armazenar como JSON:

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

O agente pode responder "Lisboa" porque a sessão restaurada ainda contém as mensagens
anteriores. Em geral, um aplicativo real manteria uma sessão salva por usuário em um banco de dados, em vez
de um arquivo local.

*Memória de longo prazo com provedores de contexto*

Às vezes, um agente deve se lembrar de um fato em *diferentes* conversas, como o
assento preferido de um viajante. Um **provedor de contexto** cuida disso. É uma pequena classe com
dois hooks que o Agent Framework chama a cada execução:

• **`before_run`**: é executado antes da chamada ao modelo. Use-o para adicionar aquilo de que o agente deve se lembrar, como "Este viajante prefere um assento na janela".

• **`after_run`**: é executado depois que o modelo responde. Use-o para identificar novos fatos que valha a pena guardar.

Veja um pequeno provedor que lembra um tipo de preferência:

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

Para usá-lo, passe o provedor para `as_agent()` com o mesmo `client` que você criou no
início desta lição:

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

A segunda execução inicia uma sessão nova, então não consegue ver a primeira conversa. O
agente ainda sugere um assento na janela, porque `before_run` adicionou a preferência salva
às instruções dele. As sessões também continuam funcionando como antes: o Agent Framework adiciona automaticamente seu
provedor de histórico integrado, a menos que você forneça o seu próprio.

Este exemplo mantém as preferências em memória para todos os usuários, o que é adequado para aprendizado.
Em um aplicativo real, você as salvaria por usuário em um banco de dados. Serviços de memória prontos para uso se conectam
da mesma forma. Por exemplo, o pacote opcional `agent-framework-mem0` (em versão prévia
no momento da redação deste texto) fornece `Mem0ContextProvider`, que armazena memórias no
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilidade de agentes**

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

### Workflows

O MAF oferece workflows com etapas predefinidas para concluir uma tarefa e que incluem agentes de IA como componentes dessas etapas.

Os workflows são compostos por diferentes componentes que permitem um melhor controle do fluxo. Eles também possibilitam a **orquestração multiagente** e o **checkpointing** para salvar os estados do workflow.

Os principais componentes de um workflow são:

**Executores**

Os executores recebem mensagens de entrada, realizam as tarefas atribuídas e, em seguida, produzem uma mensagem de saída. Isso faz o workflow avançar rumo à conclusão da tarefa maior. Os executores podem ser agentes de IA ou lógica personalizada.

**Arestas**

As arestas são usadas para definir o fluxo de mensagens em um workflow. Elas podem ser:

*Arestas diretas* - Conexões simples, de um para um, entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Arestas condicionais* - Ativadas quando uma determinada condição é atendida. Por exemplo, quando não há quartos disponíveis em hotéis, um executor pode sugerir outras opções.

*Arestas switch-case* - Direcionam mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagem tem acesso prioritário, suas tarefas serão tratadas por outro workflow.

*Arestas fan-out* - Enviam uma mensagem para vários destinos.

*Arestas fan-in* - Coletam várias mensagens de diferentes executores e as enviam para um único destino.

**Eventos**

Verifique `event.type` em cada `WorkflowEvent` para saber o que aconteceu:

- `started` - A execução do workflow começa
- `output` - O workflow produz uma saída em `event.data`
- `failed` - O workflow termina com um erro
- `executor_invoked` - Um executor começa o processamento
- `executor_completed` - Um executor termina o processamento
- `request_info` - Um executor solicita uma entrada. Use `event.request_id` para enviar a resposta.

## Padrões avançados do MAF

As seções acima abordam os principais conceitos do Microsoft Agent Framework. À medida que você cria agentes mais complexos, considere os seguintes padrões avançados:

- **Composição de middleware**: Encadeie vários manipuladores de middleware (registro em log, autenticação, limitação de taxa) usando middleware de função e de chat para controlar detalhadamente o comportamento do agente.
- **Checkpointing de workflows**: Use eventos e serialização de workflows para salvar e retomar processos de agente de longa duração.
- **Seleção dinâmica de ferramentas**: Combine RAG sobre descrições de ferramentas com o registro de ferramentas do MAF para apresentar somente as ferramentas relevantes para cada consulta.
- **Transferência entre vários agentes**: Use arestas de workflow e roteamento condicional para orquestrar transferências entre agentes especializados.

## Hospedando agentes LangChain / LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — você não está limitado a agentes escritos com MAF. Se você já tem um agente criado com **LangChain** ou **LangGraph**, pode executá-lo como um **agente hospedado do Microsoft Foundry** para que o Foundry gerencie o runtime, as sessões, o dimensionamento, a identidade e os endpoints de protocolo para você, enquanto a lógica do seu agente continua no LangGraph.

Isso é feito com o pacote `langchain_azure_ai.agents.hosting`, que expõe um grafo LangGraph compilado usando os mesmos protocolos que os agentes hospedados do Foundry utilizam.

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

Como a **API Responses é a API principal para o desenvolvimento no estilo de agentes no Foundry**, comece com `ResponsesHostServer` na maioria dos agentes.

**3. Configure as variáveis de ambiente** (`az login` primeiro para que `DefaultAzureCredential` possa se autenticar):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente for executado posteriormente como um agente hospedado no Foundry, a plataforma injetará `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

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

- **Conversas**: os clientes continuam uma conversa passando `previous_response_id` ou um ID `conversation`. Se o seu grafo for compilado com um checkpointer do LangGraph, o Foundry associa o estado da conversa ao checkpoint (use um checkpointer durável em produção; `MemorySaver` é suficiente para testes locais).
- **Participação humana no processo**: se o seu grafo usar `interrupt()` do LangGraph, `ResponsesHostServer` expõe a interrupção pendente como um item `function_call` / `mcp_approval_request` de Responses, e os clientes retomam com um `function_call_output` / `mcp_approval_response` correspondente.
- **Implantar no Foundry**: este exemplo local `ResponsesHostServer` não é, por si só, um modelo de implantação do Foundry. Para uma implantação real, siga o [guia de início rápido atual para agentes hospedados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecione o caminho do LangChain/LangGraph e use o [exemplo mantido de agente hospedado do Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A implantação exige a função **Gerente de Projeto do Foundry** e pré-requisitos adicionais do projeto; revise o modelo antes de provisionar recursos.

Uma versão executável local deste exemplo está em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para ver o passo a passo completo de hospedagem do LangGraph, incluindo o protocolo Invocations, esquemas de solicitação personalizados e solução de problemas, consulte [Hospedar agentes LangGraph como agentes hospedados do Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de código 

Os exemplos de código do Microsoft Agent Framework podem ser encontrados neste repositório nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Tem mais dúvidas sobre o Microsoft Agent Framework?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.
## Lição anterior

[Memória para agentes de IA](../13-agent-memory/README.md)

## Próxima lição

[Criando agentes de uso do computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->