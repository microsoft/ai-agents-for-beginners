# Explorar o Microsoft Agent Framework

![Agent Framework](../../../translated_images/pt-PT/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introdução

Esta lição abordará:

- Compreender o Microsoft Agent Framework: funcionalidades principais e valor  
- Explorar os conceitos principais do Microsoft Agent Framework
- Padrões avançados do MAF: fluxos de trabalho, middleware e memória

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Criar agentes de IA prontos para produção com o Microsoft Agent Framework
- Aplicar as funcionalidades principais do Microsoft Agent Framework aos seus casos de utilização de agentes
- Utilizar padrões avançados, incluindo fluxos de trabalho, middleware e observabilidade

## Exemplos de código 

Os exemplos de código para [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) podem ser encontrados neste repositório, nos ficheiros `xx-python-agent-framework` e `xx-dotnet-agent-framework` .

## Compreender o Microsoft Agent Framework

![Introdução ao Framework](../../../translated_images/pt-PT/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) é a framework unificada da Microsoft para criar agentes de IA. Oferece flexibilidade para responder à grande variedade de casos de utilização de agentes observados tanto em ambientes de produção como de investigação, incluindo:

- **Orquestração sequencial de agentes** em cenários que exigem fluxos de trabalho passo a passo.
- **Orquestração concorrente** em cenários em que os agentes têm de concluir tarefas em simultâneo.
- **Orquestração de conversação em grupo** em cenários em que os agentes podem colaborar numa tarefa.
- **Orquestração por transferência** em cenários em que os agentes passam a tarefa uns aos outros à medida que as subtarefas são concluídas.
- **Orquestração magnética** em cenários em que um agente gestor cria e modifica uma lista de tarefas e coordena os subagentes para concluir a tarefa.

Para disponibilizar agentes de IA em produção, o MAF também inclui funcionalidades de:

- **Observabilidade** através da utilização do OpenTelemetry, que permite acompanhar todas as ações do agente de IA, incluindo invocações de ferramentas, passos de orquestração, fluxos de raciocínio e monitorização do desempenho através dos dashboards do Microsoft Foundry.
- **Segurança** alojando os agentes nativamente no Microsoft Foundry, que inclui controlos de segurança como acesso baseado em funções, tratamento de dados privados e segurança de conteúdo incorporada.
- **Durabilidade** uma vez que as threads e os fluxos de trabalho dos agentes podem ser colocados em pausa, retomados e recuperados de erros, permitindo processos de execução mais longos.
- **Controlo** uma vez que são suportados fluxos de trabalho com intervenção humana, nos quais as tarefas são assinaladas como necessitando de aprovação humana.

O Microsoft Agent Framework também se centra na interoperabilidade através de:

- **Independência da cloud** - Os agentes podem ser executados em contentores, no local e em várias clouds diferentes.
- **Independência do fornecedor** - Os agentes podem ser criados com o SDK da sua preferência, incluindo Azure OpenAI e OpenAI
- **Integração de normas abertas** - Os agentes podem utilizar protocolos como Agent-to-Agent(A2A) e Model Context Protocol (MCP) para descobrir e utilizar outros agentes e ferramentas.
- **Plug-ins e conectores** - É possível estabelecer ligações a serviços de dados e memória, como Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vejamos como estas funcionalidades se aplicam a alguns dos conceitos principais do Microsoft Agent Framework.

Execute localmente o código do Microsoft Agent Framework, implemente-o no Microsoft Foundry como um agente alojado ou ligue-o a um agente de prompts do Foundry. A utilização de um agente de prompts significa que o Foundry executa a orquestração desse agente; a implementação de um agente alojado significa que o seu código controla a orquestração enquanto o Foundry gere o alojamento. Consulte [Tipos de agentes da Microsoft em resumo na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) para distinguir a escolha da framework das escolhas de tempo de execução e alojamento.

## Conceitos principais do Microsoft Agent Framework

### Agentes

![Agent Framework](../../../translated_images/pt-PT/agent-components.410a06daf87b4fef.webp)

**Criar agentes**

A criação de agentes é feita através da definição do serviço de inferência (Fornecedor de LLM), de um
conjunto de instruções a seguir pelo agente de IA e de um(a) `name`.
Instale as dependências do curso e configure o seu projeto Microsoft Foundry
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

O Agent Framework também inclui dois clientes OpenAI. A diferença entre eles está na
API a que recorrem:

• **`OpenAIChatClient`**: Utiliza a Responses API, a API mais recente utilizada neste curso para agentes e ferramentas.

• **`OpenAIChatCompletionClient`**: Utiliza a Chat Completions API, a API mais antiga do tipo «enviar mensagens, receber uma mensagem», ainda utilizada por muitas aplicações existentes.

Neste curso, ambos os clientes ligam-se a uma implementação de modelo no Microsoft Foundry. Passe-lhes
os `azure_endpoint` e `credential`, utilizando os `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_DEPLOYMENT` valores do [guia de configuração do curso](../00-course-setup/README.md):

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

Se não tiver a certeza de qual escolher, escolha `OpenAIChatClient`. O `model` valor é o
nome da sua implementação do Foundry, pelo que segue o
[calendário de descontinuação dos modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
em vez do da OpenAI.

Para um ponto final Chat Completions compatível com OpenAI, especifique o respetivo URL base e modelo.
Este [MiniMax](https://platform.minimaxi.com/) exemplo também requer `MINIMAX_API_KEY`.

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
percorra iterativamente `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Cada execução do agente também pode ter opções para personalizar parâmetros como o `max_tokens` utilizado pelo agente, as `tools` que o agente pode chamar e até mesmo o `model` próprio utilizado para o agente.

Isto é útil nos casos em que são necessários modelos ou ferramentas específicos para concluir a tarefa de um utilizador.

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

**Sessões de agente**

Utilize `agent.create_session()` e passe a mesma sessão a cada execução para manter o
estado da conversa entre turnos. Uma execução sem sessão não partilha o contexto
com uma execução posterior.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pode então serializar a sessão para a guardar para utilização posterior:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware do agente**

Os agentes interagem com ferramentas e LLMs para concluir as tarefas dos utilizadores. Em alguns cenários, queremos executar ou acompanhar ações durante estas interações. O middleware do agente permite fazê-lo através de:

*Middleware de funções*

Este middleware permite executar uma ação entre o agente e uma ferramenta de função/que irá chamar. Por exemplo, pode ser utilizado para registar a chamada da função.

No código abaixo, `next` define se deve ser chamado o middleware seguinte ou a própria função.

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

Este middleware permite executar uma ação ou registar os pedidos enviados entre o agente e o LLM.

Contém informações importantes, como os `messages` que estão a ser enviados para o serviço de IA.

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

Na [lição sobre a memória do agente](../13-agent-memory/README.md), viu porque é que a memória é importante:
permite que um agente se lembre do que lhe disse, para não ter de repetir a informação.
O Microsoft Agent Framework disponibiliza três blocos de construção para a memória, cada um
assente no anterior. Não precisa de utilizar os três de uma só vez. Comece pelas sessões e
adicione os restantes quando o seu agente precisar deles.

*Memória de curto prazo com sessões*

Uma **sessão** contém o histórico de uma conversa. Pense nela como um bloco de notas que o agente
mantém enquanto conversa consigo. Viu as sessões na secção Sessões de agente acima:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Não há nada adicional a configurar. O Agent Framework mantém as mensagens na sessão por si,
utilizando um fornecedor de histórico **incorporado,** (um componente que carrega e guarda mensagens,)
chamado `InMemoryHistoryProvider`. Este bloco de notas só dura enquanto o programa está em execução.

*Guardar uma conversa para mais tarde*

Para continuar uma conversa depois de a aplicação reiniciar, guarde a sessão e carregue-a novamente.
`to_dict()` transforma a sessão, incluindo o respetivo histórico, em dados simples que pode guardar como JSON:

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

O agente pode responder «Lisboa» porque a sessão restaurada ainda contém as mensagens anteriores.
Uma aplicação real guardaria normalmente uma sessão por utilizador numa base de dados, em vez de
a guardar num ficheiro local.

*Memória de longo prazo com fornecedores de contexto*

Por vezes, um agente deve lembrar-se de um facto ao longo de *várias* conversas, como o
lugar favorito de um viajante. Um **fornecedor de contexto** trata disso. É uma pequena classe com
dois hooks que o Agent Framework chama em cada execução:

• **`before_run`**: É executado antes de chamar o modelo. Utilize-o para acrescentar aquilo de que o agente se deve lembrar, como «Este viajante prefere um lugar à janela».

• **`after_run`**: É executado depois de o modelo responder. Utilize-o para detetar novos factos que valha a pena guardar.

Eis um pequeno fornecedor que se lembra de um tipo de preferência:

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

Para o utilizar, passe o fornecedor a `as_agent()` com o mesmo `client` que criou no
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

A segunda execução começa uma sessão nova, pelo que não consegue ver a primeira conversa. O
agente continua a sugerir um lugar à janela, porque `before_run` adicionou a preferência guardada
às respetivas instruções. As sessões também continuam a funcionar como antes: o Agent Framework adiciona
automaticamente o seu fornecedor de histórico incorporado, a menos que forneça o seu próprio.

Este exemplo mantém as preferências em memória para todos os utilizadores, o que é adequado para aprendizagem.
Numa aplicação real, guardá-las-ia por utilizador numa base de dados. Os serviços de memória prontos a utilizar integram-se
da mesma forma. Por exemplo, o pacote opcional `agent-framework-mem0` pacote (uma versão pré-lançamento
à data da redação) disponibiliza `Mem0ContextProvider`, que armazena memórias no
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilidade do agente**

A observabilidade é importante para criar sistemas de agentes fiáveis e fáceis de manter. O MAF integra-se com o OpenTelemetry para disponibilizar rastreios e métricas que melhoram a observabilidade.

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

O MAF disponibiliza fluxos de trabalho com passos predefinidos para concluir uma tarefa e que incluem agentes de IA como componentes desses passos.

Os fluxos de trabalho são compostos por diferentes componentes que permitem um melhor controlo do fluxo. Também permitem **orquestração multiagente** e **pontos de verificação** para guardar os estados dos fluxos de trabalho.

Os componentes principais de um fluxo de trabalho são:

**Executores**

Os executores recebem mensagens de entrada, executam as tarefas que lhes foram atribuídas e, em seguida, produzem uma mensagem de saída. Isto faz avançar o fluxo de trabalho até à conclusão da tarefa mais abrangente. Os executores podem ser agentes de IA ou lógica personalizada.

**Arestas**

As arestas são utilizadas para definir o fluxo de mensagens num fluxo de trabalho. Podem ser:

*Arestas diretas* - Ligações simples, de um para um, entre executores:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arestas condicionais* - Ativadas quando uma determinada condição é satisfeita. Por exemplo, quando não há quartos de hotel disponíveis, um executor pode sugerir outras opções.

*Arestas switch-case* - Encaminham mensagens para diferentes executores com base em condições definidas. Por exemplo, se um cliente de viagens tiver acesso prioritário, as respetivas tarefas serão tratadas através de outro fluxo de trabalho.

*Arestas fan-out* - Enviam uma mensagem para vários destinos.

*Arestas fan-in* - Recolhem várias mensagens de diferentes executores e enviam-nas para um único destino.

**Eventos**

Para proporcionar melhor observabilidade dos fluxos de trabalho, o MAF disponibiliza eventos incorporados para a execução, incluindo:

- `WorkflowStartedEvent`  - A execução do fluxo de trabalho é iniciada
- `WorkflowOutputEvent` - O fluxo de trabalho produz uma saída
- `WorkflowErrorEvent` - O fluxo de trabalho encontra um erro
- `ExecutorInvokeEvent`  - O executor começa a processar
- `ExecutorCompleteEvent`  - O executor termina o processamento
- `RequestInfoEvent` - É emitido um pedido

## Padrões avançados do MAF

As secções acima abordam os conceitos principais do Microsoft Agent Framework. À medida que cria agentes mais complexos, considere os seguintes padrões avançados:

- **Composição de middleware**: Encadeie vários processadores de middleware (registo em log, autenticação e limitação de taxa) utilizando middleware de funções e de chat para um controlo detalhado do comportamento do agente.
- **Pontos de verificação de fluxos de trabalho**: Utilize eventos de fluxo de trabalho e serialização para guardar e retomar processos de agente de longa duração.
- **Seleção dinâmica de ferramentas**: Combine RAG sobre descrições de ferramentas com o registo de ferramentas do MAF para apresentar apenas as ferramentas relevantes para cada consulta.
- **Transferência entre vários agentes**: Utilize arestas de fluxo de trabalho e encaminhamento condicional para orquestrar transferências entre agentes especializados.

## Alojamento de agentes LangChain / LangGraph no Microsoft Foundry

O Microsoft Agent Framework é **interoperável entre frameworks** — não está limitado a agentes escritos com o MAF. Se já tiver um agente criado com **LangChain** ou **LangGraph**, pode executá-lo como um **Microsoft Foundry hosted agent** para que o Foundry faça a gestão do runtime, das sessões, da escalabilidade, da identidade e dos endpoints de protocolo por si, enquanto a lógica do agente permanece no LangGraph.

Isto é feito com o `langchain_azure_ai.agents.hosting` pacote, que expõe um grafo LangGraph compilado através dos mesmos protocolos usados pelos agentes alojados do Foundry.

**1. Instalar o extra de alojamento:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

O `hosting` extra instala as bibliotecas de protocolo do Foundry: `azure-ai-agentserver-responses` (compatível com OpenAI `/responses` endpoint) e `azure-ai-agentserver-invocations` (genérico `/invocations` endpoint).

**2. Escolher um protocolo de alojamento:**

| Protocolo | Classe de alojamento | Endpoint | Utilizar quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Pretende chat compatível com OpenAI, transmissão em fluxo, histórico de respostas e encadeamento de conversas — a opção predefinida recomendada para agentes conversacionais. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Precisa de uma estrutura JSON personalizada, de um endpoint ao estilo de um webhook ou de processamento não conversacional. |

Uma vez que a **Responses API é a API principal para o desenvolvimento de agentes no Foundry**, comece por `ResponsesHostServer` para a maioria dos agentes.

**3. Configurar as variáveis de ambiente** (`az login` primeiro, para que `DefaultAzureCredential` possa autenticar-se):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando o agente for executado mais tarde como agente alojado no Foundry, a plataforma injeta automaticamente `FOUNDRY_PROJECT_ENDPOINT` no agente.

**4. Expor um agente LangGraph através do protocolo Responses:**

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

Execute-o localmente com `python main.py`, e depois envie um pedido Responses para `http://localhost:8088/responses`.

**Comportamentos principais:**

- **Conversas**: Os clientes continuam uma conversa passando `previous_response_id` ou um `conversation` ID. Se o seu grafo for compilado com um verificador de pontos de controlo do LangGraph, o Foundry associa o estado da conversa ao ponto de controlo (utilize um verificador de pontos de controlo durável em produção; `MemorySaver` é suficiente para testes locais).
- **Interação com intervenção humana**: Se o seu grafo utilizar o `interrupt()`, `ResponsesHostServer` apresenta a interrupção pendente como um elemento Responses `function_call` / `mcp_approval_request` e os clientes retomam com um item correspondente `function_call_output` / `mcp_approval_response`.
- **Implementar no Foundry**: Este exemplo local `ResponsesHostServer` não é, por si só, um modelo de implementação do Foundry. Para uma implementação real, siga o [guia de início rápido atual para agentes alojados](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecione o percurso de LangChain/LangGraph e utilize o exemplo mantido de [agente alojado do Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A implementação requer a função **Foundry Project Manager** e pré-requisitos adicionais do projeto; reveja o modelo antes de aprovisionar recursos.

Uma versão executável localmente deste exemplo encontra-se em [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para consultar o guia completo de alojamento do LangGraph, incluindo o protocolo Invocations, esquemas de pedidos personalizados e resolução de problemas, veja [Alojar agentes LangGraph como agentes alojados do Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemplos de código 

Os exemplos de código do Microsoft Agent Framework podem ser encontrados neste repositório, na pasta `xx-python-agent-framework` e nos `xx-dotnet-agent-framework` ficheiros.

## Tem mais perguntas sobre o Microsoft Agent Framework?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Memória para agentes de IA](../13-agent-memory/README.md)

## Lição seguinte

[Criar agentes de utilização do computador (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->