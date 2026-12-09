# Seznamte se s Microsoft Agent Framework

![Agent Framework](../../../translated_images/cs/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

V této lekci se budeme věnovat:

- Seznámení s Microsoft Agent Framework: klíčové funkce a přínosy  
- Prozkoumání klíčových konceptů Microsoft Agent Framework
- Pokročilé vzory MAF: workflow, middleware a paměť

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Vytvářet produkčně připravené AI agenty pomocí Microsoft Agent Framework
- Používat základní funkce Microsoft Agent Framework pro své případy použití agentů
- Využívat pokročilé vzory včetně workflow, middleware a observability

## Ukázky kódu 

Ukázky kódu pro [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) najdete v tomto úložišti v souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Seznámení s Microsoft Agent Framework

![Úvod do frameworku](../../../translated_images/cs/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework společnosti Microsoft pro vytváření AI agentů. Nabízí flexibilitu potřebnou pro širokou škálu agentních případů použití, se kterými se setkáváme v produkčním prostředí i ve výzkumu, včetně:

- **Orchestrace sekvenčních agentů** ve scénářích, kde jsou potřeba postupné workflow.
- **Souběžná orchestrace** ve scénářích, kde agenti potřebují dokončovat úlohy současně.
- **Orchestrace skupinového chatu** ve scénářích, kde mohou agenti spolupracovat na jednom úkolu.
- **Orchestrace předávání úloh** ve scénářích, kde si agenti předávají úlohu po dokončení dílčích úloh.
- **Magnetická orchestrace** ve scénářích, kde manažerský agent vytváří a upravuje seznam úkolů a koordinuje podřízené agenty, aby úkol dokončili.

Pro nasazení AI agentů do produkčního prostředí zahrnuje MAF také funkce pro:

- **Observability** prostřednictvím OpenTelemetry, které umožňuje sledovat každou akci AI agenta, včetně volání nástrojů, kroků orchestrace, průběhu uvažování a monitorování výkonu prostřednictvím řídicích panelů Microsoft Foundry.
- **Zabezpečení** díky nativnímu hostování agentů v Microsoft Foundry, které zahrnuje bezpečnostní opatření, jako je řízení přístupu na základě rolí, práce se soukromými daty a integrované zabezpečení obsahu.
- **Odolnost**: vlákna agentů a workflow lze pozastavit, obnovit a zotavit se z chyb, což umožňuje provozovat déle běžící procesy.
- **Řízení**: podporována jsou workflow s účastí člověka, kde jsou úkoly označeny jako vyžadující lidské schválení.

Microsoft Agent Framework se také zaměřuje na interoperabilitu:

- **Nezávislost na cloudu** – agenty lze spouštět v kontejnerech, místně i v různých cloudech.
- **Nezávislost na poskytovateli** – agenty lze vytvářet pomocí preferované sady SDK, včetně Azure OpenAI a OpenAI.
- **Integrace otevřených standardů** – agenti mohou používat protokoly, jako jsou Agent-to-Agent(A2A) a Model Context Protocol (MCP), k vyhledávání a používání dalších agentů a nástrojů.
- **Zásuvné moduly a konektory** – lze se připojit ke službám pro práci s daty a pamětí, jako jsou Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Podívejme se, jak se tyto funkce uplatňují v některých základních konceptech Microsoft Agent Framework.

Kód Microsoft Agent Framework můžete spouštět místně, nasadit jej do Microsoft Foundry jako hostovaného agenta nebo jej připojit k agentovi s promptem ve Foundry. Pokud použijete agenta s promptem, orchestrace tohoto agenta běží ve Foundry; při nasazení hostovaného agenta řídí orchestraci váš kód a Foundry spravuje hostování. V lekci 02 si projděte přehled [typů agentů Microsoftu](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), abyste odlišili volbu frameworku od volby běhového prostředí a hostování.

## Klíčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/cs/agent-components.410a06daf87b4fef.webp)

**Vytváření agentů**

Agent se vytváří definováním inferenční služby (poskytovatele LLM),
sady pokynů, kterými se má AI agent řídit, a přiřazením `name`.
Před spuštěním těchto příkladů nainstalujte závislosti kurzu a nakonfigurujte svůj projekt Microsoft Foundry
podle [průvodce nastavením kurzu](../00-course-setup/README.md).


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

Samostatný koncový bod Azure OpenAI najdete v [ukázce Azure OpenAI z lekce 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Pokud používáte také OpenAI, nastavte ve svém prostředí `OPENAI_API_KEY`. `OpenAIChatClient`
používá rozhraní Responses API a `OpenAIChatCompletionClient` používá rozhraní Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

U koncového bodu Chat Completions kompatibilního s OpenAI zadejte jeho základní adresu URL a model.
Tato ukázka [MiniMax](https://platform.minimaxi.com/) také vyžaduje `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informace o vzdálených agentech používajících protokol A2A najdete v [ukázce A2A z lekce 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spouštění agentů**

Úplnou odpověď získáte pomocí `agent.run()`. Chcete-li dostávat aktualizace průběžně,
iterujte přes `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Každé spuštění agenta může mít také možnosti pro přizpůsobení parametrů, například `max_tokens`, které agent používá, `tools`, které může agent volat, a dokonce i samotné `model`, které agent používá.

To se hodí v případech, kdy jsou k dokončení uživatelského úkolu potřeba konkrétní modely nebo nástroje.

**Nástroje**

Nástroje lze definovat při vytváření agenta:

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

a také při jeho spouštění:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Relace agentů**

Použijte `agent.create_session()` a při každém spuštění předejte stejnou relaci, aby se zachoval
stav konverzace mezi jednotlivými tahy. Spuštění bez relace nesdílí kontext
s pozdějším spuštěním.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Relaci pak můžete serializovat a uložit pro pozdější použití:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware agenta**

Agenti komunikují s nástroji a LLM, aby plnili úkoly uživatelů. V některých scénářích chceme mezi těmito interakcemi něco provést nebo je sledovat. Middleware agenta nám to umožňuje:

*Middleware funkcí*

Toto middleware nám umožňuje provést akci mezi agentem a funkcí/nástrojem, který bude volat. Příkladem použití je situace, kdy chcete zaznamenávat volání funkce.

V níže uvedeném kódu `next` určuje, zda se má zavolat další middleware, nebo samotná funkce.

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

*Chat middleware*

Toto middleware nám umožňuje provést akci nebo zaznamenat činnost mezi agentem a požadavky odesílanými do LLM.

Obsahuje důležité informace, například `messages` odesílané do služby AI.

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

**Paměť agenta**

Jak bylo probráno v lekci `Agentic Memory`, paměť je důležitým prvkem, který agentovi umožňuje pracovat v různých kontextech. MAF nabízí několik různých typů paměti:

*Paměť uložená v operační paměti*

Tato paměť se ukládá do relací během běhu aplikace.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trvalé zprávy*

Tato paměť se používá při ukládání historie konverzací napříč různými relacemi. Definuje se pomocí `chat_message_store_factory` :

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

*Dynamická paměť*

Tato paměť se přidává do kontextu před spuštěním agentů. Lze ji ukládat do externích služeb, například mem0:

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

**Observability agentů**

Observability je důležitá pro vytváření spolehlivých a snadno udržovatelných agentních systémů. MAF se integruje s OpenTelemetry, které zajišťuje trasování a měření pro lepší observability.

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

### Workflow

MAF nabízí workflow tvořená předem definovanými kroky k dokončení úkolu, které v těchto krocích zahrnují AI agenty jako komponenty.

Workflow se skládají z různých komponent, které umožňují lépe řídit tok. Umožňují také **orchestraci více agentů** a **ukládání kontrolních bodů** pro ukládání stavů workflow.

Základní komponenty workflow jsou:

**Vykonavatelé**

Vykonavatelé přijímají vstupní zprávy, plní jim přiřazené úkoly a následně vytvářejí výstupní zprávu. Tím posouvají workflow směrem k dokončení většího úkolu. Vykonavateli mohou být AI agenti nebo vlastní logika.

**Hrany**

Hrany slouží k definování toku zpráv ve workflow. Mohou být:

*Přímé hrany* – jednoduchá spojení jedna ku jedné mezi vykonavateli:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Podmíněné hrany* – aktivují se po splnění určité podmínky. Pokud například nejsou k dispozici hotelové pokoje, může vykonavatel navrhnout jiné možnosti.

*Hrany typu switch-case* – směrují zprávy k různým vykonavatelům na základě definovaných podmínek. Například pokud má zákazník cestovní kanceláře prioritní přístup, jeho úkoly se zpracují v jiném workflow.

*Rozvětvující hrany* – odešlou jednu zprávu několika cílům.

*Slučovací hrany* – shromáždí více zpráv od různých vykonavatelů a odešlou je jednomu cíli.

**Události**

Pro lepší observability workflow nabízí MAF vestavěné události pro jejich vykonávání, například:

- `WorkflowStartedEvent`  – Spouští se vykonávání workflow
- `WorkflowOutputEvent` – Workflow vytvoří výstup
- `WorkflowErrorEvent` – Ve workflow dojde k chybě
- `ExecutorInvokeEvent`  – Vykonavatel začne zpracovávat
- `ExecutorCompleteEvent`  -  Vykonavatel dokončí zpracování
- `RequestInfoEvent` – Je vydán požadavek

## Pokročilé vzory MAF

Výše uvedené části se věnují klíčovým konceptům Microsoft Agent Framework. Při vytváření složitějších agentů zvažte následující pokročilé vzory:

- **Kompozice middleware**: Propojte několik obslužných rutin middleware (pro protokolování, ověřování a omezení četnosti požadavků) pomocí middleware funkcí a chatu, abyste mohli chování agenta přesně řídit.
- **Kontrolní body workflow**: Pomocí událostí workflow a serializace ukládejte a obnovujte dlouho běžící procesy agentů.
- **Dynamický výběr nástrojů**: Kombinujte RAG nad popisy nástrojů s registrací nástrojů v MAF a pro každý dotaz nabízejte pouze relevantní nástroje.
- **Předávání úloh mezi agenty**: Pomocí hran workflow a podmíněného směrování orchestrujte předávání úloh mezi specializovanými agenty.

## Hostování agentů LangChain / LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilní s různými frameworky** — nejste omezeni na agenty vytvořené pomocí MAF. Pokud už máte agenta vytvořeného pomocí **LangChain** nebo **LangGraph**, můžete ho spustit jako **hostovaného agenta Microsoft Foundry** a nechat Foundry spravovat běhové prostředí, relace, škálování, identitu a koncové body protokolů, zatímco logika agenta zůstane v LangGraph.

Toho lze dosáhnout pomocí balíčku `langchain_azure_ai.agents.hosting`, který zpřístupňuje zkompilovaný graf LangGraph prostřednictvím stejných protokolů, jaké používají hostovaní agenti Foundry.

**1. Nainstalujte doplněk pro hostování:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Doplněk `hosting` nainstaluje knihovny protokolů Foundry: `azure-ai-agentserver-responses` (koncový bod `/responses` kompatibilní s OpenAI) a `azure-ai-agentserver-invocations` (obecný koncový bod `/invocations`).

**2. Vyberte protokol hostování:**

| Protokol | Třída hostitele | Koncový bod | Použijte, když |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potřebujete chat kompatibilní s OpenAI, streamování, historii odpovědí a vlákna konverzací — doporučené výchozí nastavení pro konverzační agenty. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potřebujete vlastní strukturu JSON, koncový bod ve stylu webhooku nebo nekonverzační zpracování. |

Protože **Responses API je hlavním API pro vývoj agentů ve Foundry**, u většiny agentů začněte s `ResponsesHostServer`.

**3. Nakonfigurujte proměnné prostředí** (nejprve `az login`, aby se `DefaultAzureCredential` mohl ověřit):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Když agent později poběží jako hostovaný agent ve Foundry, platforma automaticky vloží `FOUNDRY_PROJECT_ENDPOINT`.

**4. Zpřístupněte agenta LangGraph prostřednictvím protokolu Responses:**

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

Spusťte ho místně pomocí `python main.py` a poté odešlete požadavek Responses na `http://localhost:8088/responses`.

**Klíčové vlastnosti:**

- **Konverzace**: Klienti pokračují v konverzaci předáním `previous_response_id` nebo ID `conversation`. Pokud je váš graf zkompilován s kontrolním bodem LangGraph, Foundry přiřazuje stav konverzace ke kontrolnímu bodu (v produkčním prostředí používejte trvalý kontrolní bod; `MemorySaver` stačí pro místní testování).
- **Účast člověka**: Pokud váš graf používá LangGraph `interrupt()`, `ResponsesHostServer` zpřístupní čekající přerušení jako položku Responses `function_call` / `mcp_approval_request` a klienti pokračují pomocí odpovídajícího `function_call_output` / `mcp_approval_response`.
- **Nasazení do Foundry**: Tato místní ukázka `ResponsesHostServer` sama o sobě není šablonou pro nasazení do Foundry. Skutečné nasazení provedete podle aktuálního [stručného průvodce hostovanými agenty](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vyberte v něm postup pro LangChain/LangGraph a použijte udržovanou [ukázku hostovaného agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasazení vyžaduje roli **Foundry Project Manager** a další předpoklady pro projekt; před zřízením prostředků si šablonu prostudujte.

Spustitelná místní verze tohoto příkladu je v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Úplný návod na hostování LangGraphu, včetně protokolu Invocations, vlastních schémat požadavků a řešení problémů, najdete v článku [Hostování agentů LangGraph jako hostovaných agentů Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukázky kódu 

Ukázky kódu pro Microsoft Agent Framework najdete v tomto úložišti v souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte další otázky ohledně Microsoft Agent Framework?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), seznamte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky týkající se vašich agentů AI.
## Předchozí lekce

[Paměť pro agenty AI](../13-agent-memory/README.md)

## Další lekce

[Vytváření agentů pro práci s počítačem (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->