# Seznamte se s Microsoft Agent Framework

![Agent Framework](../../../translated_images/cs/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

V této lekci se dozvíte&#58;

- Porozumění Microsoft Agent Framework&#58; klíčové funkce a přínosy  
- Seznámení s klíčovými koncepty Microsoft Agent Framework
- Pokročilé vzory MAF&#58; workflows, middleware a paměť

## Cíle výuky

Po dokončení této lekce budete vědět, jak&#58;

- Vytvářet produkčně připravené agenty AI pomocí Microsoft Agent Framework
- Používat základní funkce Microsoft Agent Framework ve svých případech použití agentů
- Používat pokročilé vzory včetně workflows, middleware a observability

## Ukázky kódu 

Ukázky kódu pro [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) najdete v tomto úložišti v souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework` &#46;

## Porozumění Microsoft Agent Framework

![Úvod do frameworku](../../../translated_images/cs/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework společnosti Microsoft pro vytváření agentů AI&#46; Nabízí flexibilitu potřebnou k řešení široké škály případů použití agentů, s nimiž se setkáváme v produkčním prostředí i ve výzkumu, například&#58;

- **Sekvenční orchestrace agentů** pro scénáře, které vyžadují postupné pracovní postupy&#46;
- **Souběžná orchestrace** pro scénáře, kdy agenti potřebují plnit úkoly současně&#46;
- **Orchestrace skupinového chatu** pro scénáře, kdy agenti mohou spolupracovat na jednom úkolu&#46;
- **Orchestrace předávání úkolů** pro scénáře, kdy si agenti předávají úkol, jakmile dokončí dílčí úkoly&#46;
- **Orchestrace Magnetic** pro scénáře, kdy řídicí agent vytváří a upravuje seznam úkolů a koordinuje dílčí agenty při jejich plnění&#46;

Aby bylo možné nasazovat agenty AI do produkčního prostředí, MAF zahrnuje také funkce pro&#58;

- **Observability** pomocí OpenTelemetry, které umožňuje sledovat každou akci agenta AI, včetně volání nástrojů, kroků orchestrace a postupů uvažování, a také monitorovat výkon prostřednictvím řídicích panelů Microsoft Foundry&#46;
- **Zabezpečení** hostováním agentů nativně v Microsoft Foundry, které zahrnuje bezpečnostní prvky, jako je řízení přístupu na základě rolí, zpracování soukromých dat a integrovaná ochrana obsahu&#46;
- **Odolnost** protože vlákna agentů a workflows lze pozastavit, obnovit a zotavit z chyb, což umožňuje dlouhotrvající procesy&#46;
- **Řízení** protože jsou podporovány workflows s účastí člověka, v nichž jsou úkoly označeny jako vyžadující lidské schválení&#46;

Microsoft Agent Framework se také zaměřuje na interoperabilitu, a to díky&#58;

- **Nezávislosti na cloudu** &#45; Agenti mohou běžet v kontejnerech, lokálně i v různých cloudech&#46;
- **Nezávislosti na poskytovateli** &#45; Agenty lze vytvářet pomocí preferovaného SDK, včetně Azure OpenAI a OpenAI&#46;
- **Integraci otevřených standardů** &#45; Agenti mohou využívat protokoly, jako je Agent&#45;to&#45;Agent(A2A) a Model Context Protocol (MCP) k vyhledávání a používání dalších agentů a nástrojů&#46;
- **Moduly plug&#45;in a konektory** &#45; Lze navazovat spojení se službami pro práci s daty a pamětí, jako jsou Microsoft Fabric, SharePoint, Pinecone a Qdrant&#46;

Podívejme se, jak se tyto funkce uplatňují v některých základních konceptech Microsoft Agent Framework&#46;

Kód Microsoft Agent Framework můžete spouštět lokálně, nasadit ho do Microsoft Foundry jako hostovaného agenta nebo ho připojit k prompt agentovi Foundry&#46; Při použití prompt agenta zajišťuje orchestraci daného agenta Foundry; při nasazení hostovaného agenta vlastní orchestraci váš kód, zatímco Foundry spravuje hostování&#46; Projděte si [Přehled typů agentů Microsoft v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) a oddělte výběr frameworku od rozhodnutí o běhovém prostředí a hostování&#46;

## Klíčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/cs/agent-components.410a06daf87b4fef.webp)

**Vytváření agentů**

Agent se vytvoří definováním inferenční služby (poskytovatel LLM),
souboru pokynů, jimiž se má agent AI řídit, a přiřazeného `name`.
Nainstalujte závislosti kurzu a nakonfigurujte svůj projekt Microsoft Foundry
pomocí [průvodce nastavením kurzu](../00-course-setup/README.md) ještě před spuštěním
těchto příkladů&#46;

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

U samostatného koncového bodu Azure OpenAI najdete informace v [ukázce Azure OpenAI z lekce 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework zahrnuje také dva klienty OpenAI&#46; Liší se tím, které
API volají&#58;

• **`OpenAIChatClient`**: Používá Responses API, novější API, které tento kurz používá pro agenty a nástroje&#46;

• **`OpenAIChatCompletionClient`**: Používá Chat Completions API, starší API ve stylu „odešli zprávy, dostaň zprávu zpět“, které stále využívá řada stávajících aplikací&#46;

V tomto kurzu se oba klienti připojují k nasazení modelu v Microsoft Foundry&#46; Předáte jim
a `azure_endpoint` a `credential`s použitím hodnot `AZURE_OPENAI_ENDPOINT` a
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

Pokud si nejste jisti, který zvolit, vyberte `OpenAIChatClient`&#46; Hodnota `model` je
název vašeho nasazení ve Foundry, takže se řídí
[plánem vyřazování modelů Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
nikoli plánem OpenAI&#46;

U koncového bodu Chat Completions kompatibilního s OpenAI zadejte jeho základní adresu URL a model&#46;
Tento příklad [MiniMax](https://platform.minimaxi.com/) vyžaduje také `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informace o vzdálených agentech používajících protokol A2A najdete v [ukázce A2A z lekce 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spouštění agentů**

Použijte `agent.run()` pro získání úplné odpovědi&#46; Chcete&#45;li přijímat aktualizace průběžně,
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

Každé spuštění agenta může mít také možnosti pro přizpůsobení parametrů, například `max_tokens` používaný agentem, `tools` které může agent volat, a dokonce i `model` samotný model použitý pro agenta&#46;

To se hodí v případech, kdy jsou k dokončení uživatelského úkolu zapotřebí konkrétní modely nebo nástroje&#46;

**Nástroje**

Nástroje lze definovat při vytváření agenta&#58;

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

a také při jeho spuštění&#58;

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Relace agentů**

Použijte `agent.create_session()` a předejte stejnou relaci každému spuštění, aby se zachoval
stav konverzace mezi jednotlivými tahy&#46; Spuštění bez relace nesdílí kontext
s pozdějším spuštěním&#46;

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Relaci pak můžete serializovat a uložit pro pozdější použití&#58;

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware agentů**

Agenti komunikují s nástroji a LLM, aby plnili uživatelské úkoly&#46; V některých situacích chceme tyto interakce mezi nimi provádět nebo sledovat&#46; Middleware agentů to umožňuje pomocí&#58;

*Middleware funkcí*

Tento middleware umožňuje provést akci mezi agentem a funkcí/nástroje, který bude volat&#46; Můžete ho použít například tehdy, když chcete zaznamenávat volání funkce&#46;

V níže uvedeném kódu `next` určuje, zda se má zavolat další middleware, nebo samotná funkce&#46;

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

Tento middleware umožňuje provádět akci nebo ji zaznamenávat mezi agentem a požadavky odesílanými LLM&#46;

Obsahuje důležité informace, například `messages` odesílané službě AI&#46;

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

V lekci [Paměť agenta](../13-agent-memory/README.md)jste se dozvěděli, proč je paměť důležitá&#58;
umožňuje agentovi zapamatovat si, co jste mu řekli, takže se nemusíte opakovat&#46;
Microsoft Agent Framework nabízí tři stavební prvky pro práci s pamětí a každý z nich
navazuje na předchozí&#46; Nemusíte používat všechny tři najednou&#46; Začněte relacemi a
další prvky přidejte, až je váš agent bude potřebovat&#46;

*Krátkodobá paměť pomocí relací*

Relace **uchovává historii jedné konverzace&#46; Představte si ji jako poznámkový blok, který si agent** vede během vašeho rozhovoru&#46; S relacemi jste se setkali výše v části Relace agentů&#58;
Agent Framework uchovává zprávy v relaci za

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

vás, a to pomocí integrovaného
poskytovatele historie **tedy komponenty, která načítá a ukládá zprávy** (s názvem)
&#46; Tento poznámkový blok vydrží jen po dobu běhu programu&#46; `InMemoryHistoryProvider`Uložení konverzace na později

*Chcete&#45;li po restartování aplikace v konverzaci pokračovat, uložte relaci a znovu ji načtěte&#46;*

převede relaci včetně její historie na běžná data, která můžete uložit jako JSON&#58;
`to_dict()` Agent může odpovědět „Lisabon“, protože obnovená relace stále obsahuje předchozí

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

zprávy&#46; Skutečná aplikace by obvykle uchovávala pro každého uživatele jednu uloženou relaci v databázi,
nikoli v místním souboru&#46;
Dlouhodobá paměť pomocí poskytovatelů kontextu

*Někdy by si agent měl pamatovat určitou informaci napříč*

různými *konverzacemi, například* oblíbené místo v letadle&#46; Zajišťuje to
poskytovatel kontextu **&#46; Jde o malou třídu se** dvěma háčky, které Agent Framework volá při každém spuštění&#58;
Spustí se před voláním modelu&#46; Přidejte pomocí něj informaci, kterou si má agent pamatovat, například „Tento cestující upřednostňuje místo u okna“&#46;

• **`before_run`**: Spustí se po odpovědi modelu&#46; Pomocí něj můžete rozpoznat nové informace, které stojí za to si uchovat&#46;

• **`after_run`**: Zde je jednoduchý poskytovatel, který si pamatuje jeden typ preference&#58;

Chcete&#45;li ho použít, předejte poskytovatele do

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

se stejným `as_agent()` , který jste vytvořili na `client` začátku této lekce&#58;
Druhé spuštění začíná novou relací, takže nevidí první konverzaci&#46; Agent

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

přesto doporučí místo u okna, protože
přidalo uloženou preferenci `before_run` do svých pokynů&#46; Relace nadále fungují jako dříve&#58; Agent Framework automaticky přidává svého
integrovaného poskytovatele historie, pokud nezadáte vlastního&#46;
Tento příklad uchovává preference všech uživatelů v paměti, což pro účely výuky stačí&#46;

Ve skutečné aplikaci byste je ukládali pro každého uživatele do databáze&#46; Stejným způsobem lze připojit
předpřipravené služby paměti&#46; Například volitelný balíček
v době psaní tohoto textu ve verzi předběžného vydání `agent-framework-mem0` poskytuje (, který ukládá vzpomínky do
Mem0) Observability agentů `Mem0ContextProvider`Observability je důležitá pro budování spolehlivých a snadno udržovatelných systémů agentů&#46; MAF se integruje s OpenTelemetry a poskytuje trasování a metriky pro lepší observability&#46;
[Workflows](../13-agent-memory/README.md#mem0).

**MAF nabízí workflows s předem definovanými kroky k dokončení úkolu, jejichž součástí mohou být v jednotlivých krocích agenti AI&#46;**

Workflows se skládají z různých komponent, které umožňují lépe řídit tok&#46; Umožňují také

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

### orchestraci více agentů

a

ukládání kontrolních bodů **pro uložení stavů workflow&#46;** Základní komponenty workflow jsou&#58; **Spouštěče** Spouštěče přijímají vstupní zprávy, plní přiřazené úkoly a následně vytvářejí výstupní zprávu&#46; Tím posouvají workflow k dokončení celého úkolu&#46; Spouštěče mohou být agenti AI nebo vlastní logika&#46;

Hrany

**Hrany určují tok zpráv ve workflow&#46; Mohou být&#58;**

Přímé hrany

**&#45; Jednoduchá spojení jedna ku jedné mezi spouštěči&#58;**

Podmíněné hrany

*&#45; Aktivují se po splnění určité podmínky&#46; Pokud například nejsou dostupné hotelové pokoje, může spouštěč navrhnout jiné možnosti&#46;* Hrany typu switch&#45;case

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*&#45; Směrují zprávy k různým spouštěčům podle definovaných podmínek&#46; Například pokud má cestující prioritní přístup, lze jeho úkoly zpracovat v jiném workflow&#46;* Hrany fan&#45;out

*&#45; Odešlou jednu zprávu více cílům&#46;* Hrany fan&#45;in

*&#45; Shromáždí více zpráv od různých spouštěčů a odešlou je jednomu cíli&#46;* Události

*Pro lepší observability workflows nabízí MAF integrované události pro běh, například&#58;* &#45; Spuštění workflow

**&#45; Workflow vytvoří výstup**

&#45; Workflow narazí na chybu

- `WorkflowStartedEvent`  &#45; Spouštěč začne zpracovávat
- `WorkflowOutputEvent` &#45; Spouštěč dokončí zpracování
- `WorkflowErrorEvent` &#45; Je odeslán požadavek
- `ExecutorInvokeEvent`  Pokročilé vzory MAF
- `ExecutorCompleteEvent`  Výše uvedené části pokrývají klíčové koncepty Microsoft Agent Framework&#46; Při vytváření složitějších agentů zvažte tyto pokročilé vzory&#58;
- `RequestInfoEvent` Kombinování middleware

## Propojte několik obslužných vrstev middleware

protokolování, ověřování, omezení rychlosti

- **pomocí funkčního a chat middleware pro podrobné řízení chování agentů&#46;**: Ukládání kontrolních bodů workflow (Pomocí událostí workflow a serializace ukládejte a obnovujte dlouhotrvající procesy agentů&#46;) Dynamický výběr nástrojů
- **Spojte RAG nad popisy nástrojů s registrací nástrojů MAF, abyste pro každý dotaz zpřístupnili pouze relevantní nástroje&#46;**: Předávání mezi agenty
- **Pomocí hran workflow a podmíněného směrování koordinujte předávání úkolů mezi specializovanými agenty&#46;**: Hostování agentů LangChain
- **a LangGraph v Microsoft Foundry**: Krátkodobá paměť pomocí relací

## Dlouhodobá paměť pomocí poskytovatelů kontextu / Paměť agenta

Microsoft Agent Framework je **interoperabilní napříč frameworky** — nejste omezeni na agenty vytvořené pomocí MAF. Pokud už máte agenta vytvořeného pomocí **LangChain** nebo **LangGraph**, můžete jej spustit jako **agenta hostovaného v Microsoft Foundry** a Foundry se tak postará o běhové prostředí, relace, škálování, identitu a koncové body protokolů, zatímco logika vašeho agenta zůstane v LangGraphu.

Dosáhnete toho pomocí `langchain_azure_ai.agents.hosting` balíčku, který zpřístupňuje zkompilovaný graf LangGraph prostřednictvím stejných protokolů, jaké používají agenti hostovaní ve Foundry.

**1. Instalace doplňku pro hostování:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Doplněk `hosting` instaluje knihovny protokolu Foundry: `azure-ai-agentserver-responses` (kompatibilní s OpenAI `/responses` koncový bod) a `azure-ai-agentserver-invocations` (obecný `/invocations` koncový bod).

**2. Výběr protokolu hostování:**

| Protokol | Třída hostitele | Koncový bod | Použití |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Chcete chat kompatibilní s OpenAI, streamování, historii odpovědí a provázání konverzací — doporučenou výchozí volbu pro konverzační agenty. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potřebujete vlastní strukturu JSON, koncový bod ve stylu webhooku nebo nekonverzační zpracování. |

Protože **Responses API je primární API pro vývoj agentů ve Foundry**, začněte s `ResponsesHostServer` pro většinu agentů.

**3. Konfigurace proměnných prostředí** (`az login` nejprve, aby se `DefaultAzureCredential` mohl ověřit):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Až agent později poběží jako hostovaný agent ve Foundry, platforma vloží `FOUNDRY_PROJECT_ENDPOINT` automaticky.

**4. Zpřístupnění agenta LangGraph prostřednictvím protokolu Responses:**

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

Spusťte jej lokálně pomocí `python main.py`, poté odešlete požadavek Responses na `http://localhost:8088/responses`.

**Klíčová chování:**

- **Konverzace**: Klienti pokračují v konverzaci předáním `previous_response_id` nebo `conversation` ID. Pokud je graf zkompilován s kontrolním bodem LangGraph, Foundry přiřadí stav konverzace ke kontrolnímu bodu (v produkčním prostředí používejte trvalý kontrolní bod; `MemorySaver` pro místní testování stačí).
- **Člověk v procesu**: Pokud váš graf používá LangGraph `interrupt()`, `ResponsesHostServer` zpřístupní čekající přerušení jako položku Responses `function_call` / `mcp_approval_request` a klienti pokračují pomocí odpovídající položky `function_call_output` / `mcp_approval_response`.
- **Nasazení do Foundry**: Tento místní `ResponsesHostServer` příklad sám o sobě není šablonou pro nasazení ve Foundry. Pro skutečné nasazení postupujte podle aktuálního [stručného návodu pro hostované agenty](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vyberte v něm cestu LangChain/LangGraph a použijte udržovanou ukázku [hostovaného agenta ve Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasazení vyžaduje roli **Foundry Project Manager** a další předpoklady pro projekt; před zřizováním prostředků si šablonu prostudujte.

Spustitelná místní verze tohoto příkladu se nachází v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Úplný návod k hostování LangGraphu, včetně protokolu Invocations, vlastních schémat požadavků a řešení problémů, najdete v části [Hostování agentů LangGraph jako hostovaných agentů ve Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukázky kódu 

Ukázky kódu pro Microsoft Agent Framework najdete v tomto úložišti ve složce `xx-python-agent-framework` a v `xx-dotnet-agent-framework` souborech.

## Máte další otázky ohledně Microsoft Agent Framework?

Připojte se na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a seznamte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky týkající se vašich AI agentů.
## Předchozí lekce

[Paměť pro AI agenty](../13-agent-memory/README.md)

## Další lekce

[Vytváření agentů pro ovládání počítače (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->