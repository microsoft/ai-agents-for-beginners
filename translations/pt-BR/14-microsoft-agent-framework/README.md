# Explorando o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-BR/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição abordará:

- Entenda o Microsoft Agent Framework: principais recursos e benefícios  
- Explore os principais conceitos do Microsoft Agent Framework
- Padrões avançados do MAF: fluxos de trabalho, middleware e memória

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como:

- Criar agentes de IA prontos para produção usando o Microsoft Agent Framework
- Aplicar os principais recursos do Microsoft Agent Framework aos seus casos de uso com agentes
- Usar padrões avançados, incluindo fluxos de trabalho, middleware e observabilidade

## Exemplos de código 

Os exemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório, nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework` .

## Entendendo o Microsoft Agent Framework

![Introdução ao Framework](../../../translated_images/pt-BR/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é o framework unificado da Microsoft para criar agentes de IA. Ele oferece flexibilidade para atender à ampla variedade de casos de uso com agentes encontrados em ambientes de produção e pesquisa, incluindo:

- **Orquestração sequencial de agentes** em cenários que exigem fluxos de trabalho passo a passo.
- **Orquestração concorrente** em cenários nos quais os agentes precisam concluir tarefas ao mesmo tempo.
- **Orquestração por chat em grupo** em cenários nos quais os agentes podem colaborar em uma tarefa.
- **Orquestração com transferência** em cenários nos quais os agentes transferem a tarefa uns aos outros à medida que as subtarefas são concluídas.
- **Orquestração magnética** em cenários nos quais um agente gerente cria e modifica uma lista de tarefas e coordena os subagentes para concluí-las.

Para disponibilizar agentes de IA em produção, o MAF também inclui recursos de:

- **Observabilidade** por meio do OpenTelemetry, que permite acompanhar cada ação do agente de IA — incluindo invocação de ferramentas, etapas de orquestração e fluxos de raciocínio — e monitorar o desempenho nos painéis do Microsoft Foundry.
- **Segurança** hospedando agentes nativamente no Microsoft Foundry, que inclui controles de segurança como acesso baseado em funções, tratamento de dados privados e segurança de conteúdo integrada.
- **Durabilidade** já que threads de agentes e fluxos de trabalho podem ser pausados, retomados e recuperados de erros, permitindo processos de execução mais longa.
- **Controle** pois há suporte a fluxos de trabalho com intervenção humana, nos quais as tarefas podem ser marcadas como exigindo aprovação humana.

O Microsoft Agent Framework também prioriza a interoperabilidade por meio de:

- **Independência de nuvem** - Os agentes podem ser executados em contêineres, localmente e em várias nuvens diferentes.
- **Independência de provedor** - Os agentes podem ser criados usando o SDK de sua preferência, incluindo Azure OpenAI e OpenAI
- **Integração de padrões abertos** - Os agentes podem usar protocolos como Agent-to-Agent(A2A) e Model Context Protocol (MCP) para descobrir e usar outros agentes e ferramentas.
- **Plug-ins e conectores** - É possível estabelecer conexões com serviços de dados e memória, como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vamos ver como esses recursos se aplicam a alguns dos principais conceitos do Microsoft Agent Framework.

Execute seu código do Microsoft Agent Framework localmente, implante-o no Microsoft Foundry como um agente hospedado ou conecte-o a um agente de prompt do Foundry. Com um agente de prompt, o Foundry executa a orquestração desse agente; ao implantar um agente hospedado, seu código controla a orquestração enquanto o Foundry gerencia a hospedagem. Consulte [Visão geral dos tipos de agente da Microsoft na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir a escolha do framework das escolhas de ambiente de execução e hospedagem.

## Principais conceitos do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-BR/agent-components.410a06daf87b4fef.webp)

**Criando agentes**

A criação de agentes é feita definindo o serviço de inferência (Provedor de LLM), um
conjunto de instruções que o agente de IA deve seguir e uma ferramenta atribuída `name`.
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

Para um endpoint autônomo do Azure OpenAI, consulte o [exemplo do Azure OpenAI da Lição 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

O Agent Framework também inclui dois clientes OpenAI. A diferença entre eles está na
API que eles chamam:

• **`OpenAIChatClient`**: Usa a Responses API, a API mais recente usada neste curso para agentes e ferramentas.

• **`OpenAIChatCompletionClient`**: Usa a Chat Completions API, a API mais antiga de “enviar mensagens, receber uma mensagem”, ainda usada por muitos aplicativos existentes.

Neste curso, ambos os clientes se conectam a uma implantação de modelo no Microsoft Foundry. Você fornece a
eles `azure_endpoint` e `credential`, usando os valores de `AZURE_OPENAI_ENDPOINT` e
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

Se não souber qual escolher, escolha `OpenAIChatClient`. O valor de `model` é o
nome da sua implantação do Foundry, então ele segue o
[cronograma de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
em vez do da OpenAI.

Para um endpoint Chat Completions compatível com OpenAI, especifique a URL base e o modelo.
Este [MiniMax](https://platform.minimaxi.com/) exemplo também exige `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para agentes remotos que usam o protocolo A2A, consulte o [exemplo de A2A da Lição 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Executando agentes**

Use `agent.run()` para obter uma resposta completa. Para receber atualizações à medida que chegam,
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

Cada execução do agente também pode ter opções para personalizar parâmetros como o `max_tokens` usado pelo agente, as `tools` que o agente pode chamar e até mesmo o próprio `model` usado pelo agente.

Isso é útil quando são necessários modelos ou ferramentas específicos para concluir a tarefa de um usuário.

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

Use `agent.create_session()` e passe a mesma sessão para cada execução para manter o
estado da conversa entre turnos. Uma execução sem sessão não compartilha contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Em seguida, você pode serializar a sessão para armazená-la e usá-la mais tarde:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware de agente**

Os agentes interagem com ferramentas e LLMs para concluir as tarefas dos usuários. Em certos cenários, queremos executar ações ou acompanhar o que acontece durante essas interações. O middleware de agente permite fazer isso por meio de:

*Middleware de função*

Esse middleware permite executar uma ação entre o agente e uma ferramenta de função/que ele chamará. Um exemplo de uso seria registrar chamadas de função.

No código abaixo, `next` define se o próximo middleware ou a própria função deve ser chamado.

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

Esse middleware permite executar uma ação ou registrar informações entre o agente e as solicitações enviadas ao LLM.

Isso contém informações importantes, como as `messages` que estão sendo enviadas ao serviço de IA.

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

Na [lição sobre memória de agentes](../13-agent-memory/README.md), você viu por que a memória é importante:
ela permite que um agente se lembre do que você contou, para que você não precise repetir as informações.
O Microsoft Agent Framework oferece três componentes básicos para memória, cada um
construído sobre o anterior. Você não precisa usar os três de uma vez. Comece com sessões e
adicione os outros quando seu agente precisar deles.

*Memória de curto prazo com sessões*

Uma **sessão** armazena o histórico de uma conversa. Pense nela como um bloco de notas que o agente
mantém enquanto vocês conversam. Você conheceu as sessões na seção Sessões de agente acima:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Não é necessário configurar nada adicional. O Agent Framework mantém as mensagens na sessão
para você, usando um **provedor de histórico** (um componente que carrega e salva mensagens)
chamado `InMemoryHistoryProvider`. Esse bloco de notas só dura enquanto o programa está em execução.

*Salvando uma conversa para mais tarde*

Para continuar uma conversa depois que o aplicativo for reiniciado, salve a sessão e carregue-a novamente.
`to_dict()` transforma a sessão, incluindo o histórico, em dados simples que você pode armazenar como JSON:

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

O agente pode responder “Lisboa” porque a sessão restaurada ainda contém as mensagens
anteriores. Em um aplicativo real, geralmente seria mantida uma sessão salva para cada usuário em um banco de dados,
em vez de em um arquivo local.

*Memória de longo prazo com provedores de contexto*

Às vezes, um agente precisa se lembrar de um fato em *diferentes* conversas, como o
assento favorito de um viajante. Um **provedor de contexto** cuida disso. É uma classe pequena com
dois pontos de extensão que o Agent Framework chama em cada execução:

• **`before_run`**: É executado antes da chamada ao modelo. Use-o para adicionar o que o agente deve lembrar, como “Este viajante prefere um assento na janela”.

• **`after_run`**: É executado depois que o modelo responde. Use-o para identificar novos fatos que valem a pena guardar.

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

A segunda execução inicia uma sessão nova, portanto não consegue ver a primeira conversa. O
agente ainda sugere um assento na janela porque `before_run` adicionou a preferência salva
às instruções. As sessões também continuam funcionando como antes: o Agent Framework adiciona automaticamente seu
provedor de histórico integrado, a menos que você forneça o seu próprio.

Este exemplo mantém as preferências na memória para todos os usuários, o que é adequado para aprender.
Em um aplicativo real, você as salvaria por usuário em um banco de dados. Serviços de memória prontos se integram
da mesma forma. Por exemplo, o pacote opcional `agent-framework-mem0` pacote (uma versão de pré-lançamento
no momento da redação) fornece `Mem0ContextProvider`, que armazena memórias no
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilidade de agentes**

A observabilidade é importante para criar sistemas de agentes confiáveis e fáceis de manter. O MAF integra-se ao OpenTelemetry para fornecer rastreamentos e métricas que melhoram a observabilidade.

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

O MAF oferece fluxos de trabalho com etapas predefinidas para concluir uma tarefa, incluindo agentes de IA como componentes dessas etapas.

Os fluxos de trabalho são compostos por diferentes componentes que permitem controlar melhor o fluxo. Eles também possibilitam a **orquestração multiagente** e o **salvamento de pontos de verificação** para salvar o estado dos fluxos de trabalho.

Os principais componentes de um fluxo de trabalho são:

**Executores**

Os executores recebem mensagens de entrada, realizam as tarefas atribuídas e produzem uma mensagem de saída. Isso faz o fluxo de trabalho avançar rumo à conclusão da tarefa maior. Os executores podem ser agentes de IA ou lógica personalizada.

**Arestas**

As arestas definem o fluxo de mensagens em um fluxo de trabalho. Elas podem ser:

*Arestas diretas* - Conexões simples, de um para um, entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arestas condicionais* - Ativadas quando uma determinada condição é atendida. Por exemplo, quando não há quartos de hotel disponíveis, um executor pode sugerir outras opções.

*Arestas do tipo switch-case* - Direcionam mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagem tem acesso prioritário, as tarefas dele podem ser processadas por outro fluxo de trabalho.

*Arestas de ramificação* - Enviam uma mensagem para vários destinos.

*Arestas de convergência* - Reúnem várias mensagens de diferentes executores e as enviam para um único destino.

**Eventos**

Para proporcionar melhor observabilidade dos fluxos de trabalho, o MAF oferece eventos integrados de execução, incluindo:

- `WorkflowStartedEvent`  - A execução do fluxo de trabalho é iniciada
- `WorkflowOutputEvent` - O fluxo de trabalho produz uma saída
- `WorkflowErrorEvent` - O fluxo de trabalho encontra um erro
- `ExecutorInvokeEvent`  - O executor começa a processar
- `ExecutorCompleteEvent`  - O executor termina o processamento
- `RequestInfoEvent` - Uma solicitação é emitida

## Padrões avançados do MAF

As seções acima abordam os principais conceitos do Microsoft Agent Framework. À medida que você cria agentes mais complexos, considere estes padrões avançados:

- **Composição de middleware**: Encadeie vários manipuladores de middleware (registro em log, autenticação e limitação de taxa) usando middleware de função e de chat para controlar detalhadamente o comportamento do agente.
- **Pontos de verificação em fluxos de trabalho**: Use eventos de fluxo de trabalho e serialização para salvar e retomar processos de agente de longa duração.
- **Seleção dinâmica de ferramentas**: Combine RAG sobre descrições de ferramentas com o registro de ferramentas do MAF para apresentar apenas as ferramentas relevantes para cada consulta.
- **Transferência entre vários agentes**: Use arestas de fluxo de trabalho e roteamento condicional para orquestrar transferências entre agentes especializados.

## Hospedagem de agentes do LangChain / e do LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — você não está limitado a agentes escritos com MAF. Se já tem um agente criado com **LangChain** ou **LangGraph**, pode executá-lo como um **agente hospedado no Microsoft Foundry** para que o Foundry gerencie o runtime, as sessões, o dimensionamento, a identidade e os endpoints de protocolo para você, enquanto a lógica do agente permanece no LangGraph.

Isso é feito com o `langchain_azure_ai.agents.hosting` pacote, que expõe um grafo compilado do LangGraph usando os mesmos protocolos que os agentes hospedados no Foundry.

**1. Instale o extra de hospedagem:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O `hosting` extra instala as bibliotecas de protocolo do Foundry: `azure-ai-agentserver-responses` (o endpoint compatível com OpenAI `/responses` endpoint) e o `azure-ai-agentserver-invocations` (genérico `/invocations` endpoint).

**2. Escolha um protocolo de hospedagem:**

| Protocolo | Classe de host | Endpoint | Use quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Você quer chat compatível com OpenAI, streaming, histórico de respostas e encadeamento de conversas — o padrão recomendado para agentes conversacionais. |
| **Invocações** | `InvocationsHostServer` | `/invocations` | Você precisa de um formato JSON personalizado, de um endpoint no estilo webhook ou de processamento não conversacional. |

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

Execute-o localmente com `python main.py`, depois envie uma solicitação Responses para `http://localhost:8088/responses`.

**Comportamentos principais:**

- **Conversas**: Os clientes continuam uma conversa passando `previous_response_id` ou um `conversation` ID. Se o grafo tiver sido compilado com um checkpoint do LangGraph, o Foundry associa o estado da conversa ao checkpoint (use um checkpoint durável em produção; `MemorySaver` é adequado para testes locais).
- **Interação humana no loop**: Se o grafo usar o LangGraph `interrupt()`, `ResponsesHostServer` expõe a interrupção pendente como um item `function_call` / `mcp_approval_request` , e os clientes retomam com um `function_call_output` / `mcp_approval_response`.
- **Implantar no Foundry**: Este `ResponsesHostServer` exemplo local, por si só, não é um modelo de implantação do Foundry. Para uma implantação real, siga o guia de início rápido atual para [agentes hospedados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecione o caminho do LangChain/LangGraph e use o exemplo mantido de [agente hospedado no Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A implantação exige a função **Gerenciador de Projetos do Foundry** e pré-requisitos adicionais do projeto; revise o modelo antes de provisionar recursos.

Uma versão executável localmente deste exemplo está em [exemplos de código/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para o passo a passo completo de hospedagem do LangGraph, incluindo o protocolo Invocations, esquemas de solicitação personalizados e solução de problemas, consulte [Hospedar agentes LangGraph como agentes hospedados no Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de código 

Os exemplos de código do Microsoft Agent Framework estão neste repositório, nos arquivos `xx-python-agent-framework` e `xx-dotnet-agent-framework` .

## Tem mais dúvidas sobre o Microsoft Agent Framework?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar do horário de atendimento e tirar suas dúvidas sobre agentes de IA.
## Aula anterior

[Memória para agentes de IA](../13-agent-memory/README.md)

## Próxima aula

[Criando agentes de uso do computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->