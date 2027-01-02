# Prozkoumání Microsoft Agent Framework

![Agent Framework](../../../translated_images/cs/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

Tato lekce se věnuje:

- Porozumění Microsoft Agent Framework: klíčové funkce a přínosy  
- Prozkoumání klíčových konceptů Microsoft Agent Framework
- Pokročilé vzory MAF: workflow, middleware a paměť

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Vytvářet produkčně připravené agenty AI pomocí Microsoft Agent Framework
- Používat základní funkce Microsoft Agent Framework ve svých případech použití agentů
- Využívat pokročilé vzory včetně workflow, middleware a observability

## Ukázky kódu 

Ukázky kódu pro [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) najdete v tomto úložišti v souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Porozumění Microsoft Agent Framework

![Úvod do frameworku](../../../translated_images/cs/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework společnosti Microsoft pro tvorbu agentů AI. Nabízí flexibilitu pro širokou škálu případů použití agentů, se kterými se setkáváme v produkčním prostředí i ve výzkumu, včetně:

- **Sekvenční orchestraci agentů** ve scénářích, kde jsou zapotřebí postupné pracovní postupy.
- **Souběžnou orchestraci** ve scénářích, kdy agenti potřebují plnit úlohy současně.
- **Orchestraci skupinového chatu** ve scénářích, kdy mohou agenti spolupracovat na jednom úkolu.
- **Orchestraci předávání úloh** ve scénářích, kdy si agenti předávají úkol, jakmile jsou dokončeny dílčí úkoly.
- **Magnetickou orchestraci** ve scénářích, kdy řídicí agent vytváří a upravuje seznam úkolů a koordinuje dílčí agenty při jejich plnění.

Aby bylo možné nasazovat agenty AI do produkčního prostředí, MAF zahrnuje také funkce pro:

- **Observability** prostřednictvím OpenTelemetry, které umožňuje sledovat každou akci agenta AI, včetně volání nástrojů, kroků orchestrace a toků uvažování, i monitorovat výkon prostřednictvím řídicích panelů Microsoft Foundry.
- **Zabezpečení** díky nativnímu hostování agentů v Microsoft Foundry, které zahrnuje bezpečnostní prvky, jako je řízení přístupu na základě rolí, ochrana soukromých dat a integrované zabezpečení obsahu.
- **Odolnost** díky tomu, že vlákna agentů a workflow lze pozastavit, obnovit a zotavit se z chyb, což umožňuje delší běh procesů.
- **Kontrolu**, protože jsou podporována workflow s lidským dohledem, v nichž jsou úkoly označeny jako vyžadující schválení člověkem.

Microsoft Agent Framework klade důraz také na interoperabilitu:

- **Nezávislost na cloudu** – Agenti mohou běžet v kontejnerech, lokálně i v různých cloudech.
- **Nezávislost na poskytovateli** – Agenty lze vytvářet pomocí preferovaných SDK, včetně Azure OpenAI a OpenAI.
- **Integrace otevřených standardů** – Agenti mohou využívat protokoly, jako jsou Agent-to-Agent (A2A) a Model Context Protocol (MCP), k vyhledávání a používání dalších agentů a nástrojů.
- **Zásuvné moduly a konektory** – Lze navázat spojení se službami pro práci s daty a pamětí, jako jsou Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Podívejme se, jak se tyto funkce uplatňují v některých základních konceptech Microsoft Agent Framework.

Kód Microsoft Agent Framework můžete spouštět lokálně, nasadit ho do Microsoft Foundry jako hostovaného agenta nebo ho připojit k prompt agentovi Foundry. Při použití prompt agenta zajišťuje orchestraci tohoto agenta Foundry; při nasazení hostovaného agenta zajišťuje orchestraci váš kód a Foundry spravuje hostování. V [Lekci 02 si prohlédněte přehled typů agentů Microsoft](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), abyste odlišili volbu frameworku od rozhodnutí o běhovém prostředí a hostování.

## Klíčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/cs/agent-components.410a06daf87b4fef.webp)

**Vytváření agentů**

Agent se vytváří definováním inferenční služby (poskytovatele LLM),
sady pokynů, kterými se má agent AI řídit, a přiřazeného `name`.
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

Samostatný koncový bod Azure OpenAI najdete v [ukázce Azure OpenAI pro lekci 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework obsahuje také dva klienty OpenAI. Liší se tím, které
API volají:

• **`OpenAIChatClient`**: Používá Responses API, novější API, které tento kurz využívá pro agenty a nástroje.

• **`OpenAIChatCompletionClient`**: Používá Chat Completions API, starší API typu „odešlete zprávy, dostanete zprávu zpět“, které stále používá mnoho existujících aplikací.

V tomto kurzu se oba klienti připojují k nasazení modelu v Microsoft Foundry. Předáte jim
`azure_endpoint` a `credential` pomocí hodnot `AZURE_OPENAI_ENDPOINT` a
`AZURE_OPENAI_DEPLOYMENT` z [průvodce nastavením kurzu](../00-course-setup/README.md):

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

Pokud si nejste jistí, který zvolit, vyberte `OpenAIChatClient`. Hodnota `model` je
název vašeho nasazení ve Foundry, takže se řídí
[plánem ukončování podpory modelů Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
nikoli plánem OpenAI.

U koncového bodu Chat Completions kompatibilního s OpenAI zadejte jeho základní URL a model.
Tento příklad s [MiniMax](https://platform.minimaxi.com/) vyžaduje také `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Ukázku vzdálených agentů používajících protokol A2A najdete v [ukázce A2A pro lekci 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spouštění agentů**

Úplnou odpověď získáte pomocí `agent.run()`. Chcete-li přijímat aktualizace hned, jak dorazí,
procházejte `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Každé spuštění agenta může mít také možnosti přizpůsobení parametrů, například `max_tokens` používaného agentem, `tools`, které může agent volat, a dokonce i samotného `model` používaného agentem.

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

i při jeho spuštění:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Relace agenta**

Pomocí `agent.create_session()` vytvořte relaci a předávejte stejnou relaci při každém spuštění, abyste zachovali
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

Agenti při plnění uživatelských úkolů komunikují s nástroji a LLM. V některých situacích chceme během těchto interakcí provádět akce nebo je sledovat. Middleware agenta nám to umožňuje prostřednictvím:

*Middleware funkcí*

Toto middleware nám umožňuje provést akci mezi agentem a funkcí či nástrojem, který bude volat. Můžeme ho použít například tehdy, když chceme zaznamenávat volání funkce.

V následujícím kódu `next` určuje, zda se má zavolat další middleware, nebo samotná funkce.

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

*Chat middleware*

Toto middleware nám umožňuje provádět akci nebo zaznamenávat ji mezi agentem a požadavky směřujícími do LLM.

Obsahuje důležité informace, například `messages` odesílané službě AI.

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

**Paměť agenta**

V [lekci o paměti agentů](../13-agent-memory/README.md) jste se dozvěděli, proč je paměť důležitá:
agent si díky ní může pamatovat, co jste mu řekli, takže se nemusíte opakovat.
Microsoft Agent Framework nabízí tři stavební prvky paměti a každý z nich
navazuje na předchozí. Nemusíte používat všechny tři najednou. Začněte s relacemi a
další přidejte, až je bude váš agent potřebovat.

*Krátkodobá paměť pomocí relací*

**Relace** uchovává historii jedné konverzace. Představte si ji jako poznámkový blok, který si agent
vede během vašeho rozhovoru. S relacemi jste se setkali v části Relace agenta výše:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Není potřeba nic dalšího nastavovat. Agent Framework za vás uchovává zprávy v relaci
pomocí integrovaného **poskytovatele historie** (komponenty, která načítá a ukládá zprávy)
s názvem `InMemoryHistoryProvider`. Tento poznámkový blok vydrží jen po dobu běhu programu.

*Uložení konverzace pro pozdější použití*

Chcete-li po restartování aplikace pokračovat v konverzaci, uložte relaci a znovu ji načtěte.
`to_dict()` převede relaci včetně její historie na běžná data, která můžete uložit jako JSON:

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

Agent dokáže odpovědět „Lisabon“, protože obnovená relace stále obsahuje předchozí
zprávy. Skutečná aplikace by obvykle uchovávala jednu uloženou relaci pro každého uživatele v databázi,
nikoli v místním souboru.

*Dlouhodobá paměť pomocí poskytovatelů kontextu*

Někdy by si agent měl pamatovat údaj napříč *různými* konverzacemi, například
oblíbené sedadlo cestujícího. To zajišťuje **poskytovatel kontextu**. Jde o malou třídu se
dvěma háčky, které Agent Framework volá při každém spuštění:

• **`before_run`**: Spustí se před voláním modelu. Použijte ho k doplnění toho, co by si agent měl pamatovat, například „Tento cestující dává přednost sedadlu u okna“.

• **`after_run`**: Spustí se po odpovědi modelu. Použijte ho k vyhledání nových údajů, které stojí za zapamatování.

Zde je jednoduchý poskytovatel, který si pamatuje jeden typ preferencí:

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

Chcete-li ho použít, předejte poskytovatele do `as_agent()` spolu se stejným `client`, který jste vytvořili na
začátku této lekce:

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

Druhé spuštění zahájí novou relaci, takže nevidí první konverzaci. Agent
přesto navrhne sedadlo u okna, protože `before_run` přidal uloženou preferenci
do jeho pokynů. Relace navíc nadále fungují jako dřív: Agent Framework automaticky přidává
integrovaného poskytovatele historie, pokud nepoužijete vlastního.

Tento příklad uchovává preference všech uživatelů v paměti, což pro výuku stačí.
Ve skutečné aplikaci byste je ukládali do databáze pro každého uživatele zvlášť. Stejným způsobem lze
připojit i hotové paměťové služby. Například volitelný balíček `agent-framework-mem0` (v době psaní
předběžná verze) poskytuje `Mem0ContextProvider`, který ukládá vzpomínky do
[Mem0](../13-agent-memory/README.md#mem0).

**Observability agentů**

Observability je důležitá pro vytváření spolehlivých a snadno udržovatelných agentních systémů. MAF se integruje s OpenTelemetry a poskytuje trasování a metriky pro lepší observability.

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

MAF nabízí workflow tvořená předem definovanými kroky k dokončení úkolu, v nichž jsou agenti AI součástí jednotlivých kroků.

Workflow se skládají z různých komponent, které umožňují lépe řídit tok. Umožňují také **orchestraci více agentů** a **ukládání kontrolních bodů** pro ukládání stavu workflow.

Základní komponenty workflow jsou:

**Vykonavatelé**

Vykonavatelé přijímají vstupní zprávy, plní přidělené úkoly a poté vytvářejí výstupní zprávu. Tím posouvají workflow k dokončení celého úkolu. Vykonavateli mohou být agenti AI nebo vlastní logika.

**Hrany**

Hrany slouží k definování toku zpráv ve workflow. Mohou to být:

*Přímé hrany* – Jednoduchá spojení jedna ku jedné mezi vykonavateli:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Podmíněné hrany* – Aktivují se po splnění určité podmínky. Pokud například nejsou k dispozici hotelové pokoje, může vykonavatel navrhnout jiné možnosti.

*Hrany typu switch-case* – Směrují zprávy k různým vykonavatelům na základě definovaných podmínek. Například pokud má cestující přednostní přístup, budou jeho úkoly zpracovány v jiném workflow.

*Rozvětvující se hrany* – Odesílají jednu zprávu více cílům.

*Slučující se hrany* – Shromažďují více zpráv od různých vykonavatelů a odesílají je jednomu cíli.

**Události**

Zkontrolujte `event.type` u každého `WorkflowEvent` a zjistěte, co se stalo:

- `started` – Spouštění workflow začíná
- `output` – Workflow vytvoří výstup v `event.data`
- `failed` – Workflow skončí chybou
- `executor_invoked` – Vykonavatel začne zpracovávat
- `executor_completed` – Vykonavatel dokončí zpracování
- `request_info` – Vykonavatel požaduje vstup. K odeslání odpovědi použijte `event.request_id`.

## Pokročilé vzory MAF

Výše uvedené části se věnovaly klíčovým konceptům Microsoft Agent Framework. Při vytváření složitějších agentů zvažte tyto pokročilé vzory:

- **Skládání middleware**: Propojte několik obslužných rutin middleware (pro protokolování, ověřování a omezení četnosti požadavků) pomocí middleware funkcí a chatu, abyste mohli chování agentů podrobně řídit.
- **Ukládání kontrolních bodů workflow**: Pomocí událostí workflow a serializace ukládejte a obnovujte dlouhotrvající procesy agentů.
- **Dynamický výběr nástrojů**: Propojte RAG nad popisy nástrojů s registrací nástrojů v MAF, abyste pro každý dotaz nabídli jen relevantní nástroje.
- **Předávání úloh mezi více agenty**: Pomocí hran workflow a podmíněného směrování orchestrujte předávání mezi specializovanými agenty.

## Hostování agentů LangChain / LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilní s frameworky** — nejste omezeni na agenty vytvořené pomocí MAF. Pokud už máte agenta vytvořeného pomocí **LangChain** nebo **LangGraph**, můžete ho spustit jako **agenta hostovaného v Microsoft Foundry**, aby Foundry spravovalo běhové prostředí, relace, škálování, identitu a koncové body protokolů, zatímco logika vašeho agenta zůstane v LangGraph.

Toho se dosahuje pomocí balíčku `langchain_azure_ai.agents.hosting`, který zpřístupňuje zkompilovaný graf LangGraph prostřednictvím stejných protokolů, jaké používají agenti hostovaní ve Foundry.

**1. Nainstalujte doplněk pro hostování:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Doplněk `hosting` nainstaluje knihovny protokolů Foundry: `azure-ai-agentserver-responses` (koncový bod kompatibilní s OpenAI `/responses`) a `azure-ai-agentserver-invocations` (obecný koncový bod `/invocations`).

**2. Zvolte protokol hostování:**

| Protokol | Třída hostitele | Koncový bod | Použijte, když |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Chcete chat kompatibilní s OpenAI, streamování, historii odpovědí a provázání konverzací — doporučené výchozí nastavení pro konverzační agenty. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potřebujete vlastní strukturu JSON, koncový bod ve stylu webhooku nebo nekonverzační zpracování. |

Protože **Responses API je primárním rozhraním API pro vývoj agentů ve Foundry**, u většiny agentů začněte s `ResponsesHostServer`.

**3. Nakonfigurujte proměnné prostředí** (nejprve `az login`, aby se `DefaultAzureCredential` mohlo ověřit):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Až agent později poběží jako hostovaný agent ve Foundry, platforma automaticky vloží `FOUNDRY_PROJECT_ENDPOINT`.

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

Spusťte ho lokálně pomocí `python main.py` a poté odešlete požadavek Responses na `http://localhost:8088/responses`.

**Klíčové chování:**

- **Konverzace**: Klienti pokračují v konverzaci předáním `previous_response_id` nebo ID `conversation`. Pokud je váš graf zkompilován s kontrolním bodem LangGraph, Foundry naváže stav konverzace na tento kontrolní bod (v produkčním prostředí používejte trvalý kontrolní bod; `MemorySaver` stačí pro lokální testování).
- **Zapojení člověka do procesu**: Pokud váš graf používá LangGraph `interrupt()`, `ResponsesHostServer` zpřístupní čekající přerušení jako položku Responses `function_call` / `mcp_approval_request` a klienti pokračují pomocí odpovídajícího `function_call_output` / `mcp_approval_response`.
- **Nasazení do Foundry**: Tento lokální příklad `ResponsesHostServer` sám o sobě není šablonou pro nasazení ve Foundry. Skutečné nasazení proveďte podle aktuálního [rychlého průvodce hostovanými agenty](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), zvolte v něm cestu LangChain/LangGraph a použijte udržovaný [ukázkový projekt hostovaného agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasazení vyžaduje roli **Foundry Project Manager** a další předpoklady projektu; před zřizováním prostředků si šablonu prostudujte.

Spustitelná lokální verze tohoto příkladu je v souboru [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Úplný návod k hostování LangGraph, včetně protokolu Invocations, vlastních schémat požadavků a řešení potíží, najdete v článku [Hostování agentů LangGraph jako hostovaných agentů Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukázky kódu 

Ukázky kódu pro Microsoft Agent Framework najdete v tomto úložišti v souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte další otázky ohledně Microsoft Agent Framework?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími zájemci, zúčastnit se konzultačních hodin a získat odpovědi na své otázky o agentech AI.
## Předchozí lekce

[Paměť pro agenty AI](../13-agent-memory/README.md)

## Následující lekce

[Vytváření agentů pro ovládání počítače (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->