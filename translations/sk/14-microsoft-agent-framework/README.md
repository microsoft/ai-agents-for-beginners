# Predstavenie Microsoft Agent Framework

![Agent Framework](../../../translated_images/sk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

V tejto lekcii sa budeme venovať:

- pochopeniu Microsoft Agent Framework: kľúčové funkcie a prínosy  
- preskúmaniu kľúčových konceptov Microsoft Agent Framework
- pokročilým vzorcom MAF: pracovné postupy, middleware a pamäť

## Ciele lekcie

Po dokončení tejto lekcie budete vedieť:

- vytvárať produkčne pripravených AI agentov pomocou Microsoft Agent Framework
- používať základné funkcie Microsoft Agent Framework vo svojich prípadoch použitia agentov
- používať pokročilé vzorce vrátane pracovných postupov, middleware a pozorovateľnosti

## Ukážky kódu 

Ukážky kódu pre [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nájdete v tomto úložisku v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework` .

## Pochopenie Microsoft Agent Framework

![Úvod do Frameworku](../../../translated_images/sk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework spoločnosti Microsoft na vytváranie AI agentov. Ponúka flexibilitu pri riešení širokého spektra prípadov použitia agentov v produkčných aj výskumných prostrediach vrátane:

- **sekvenčnej orchestrácie agentov** v situáciách, keď sú potrebné pracovné postupy krok za krokom.
- **súbežnej orchestrácie** v situáciách, keď agenti potrebujú súčasne plniť úlohy.
- **orchestrácie skupinového chatu** v situáciách, keď môžu agenti spolupracovať na jednej úlohe.
- **orchestrácie s odovzdávaním úloh** v situáciách, keď si agenti odovzdávajú úlohu po dokončení čiastkových úloh.
- **magnetickej orchestrácie** v situáciách, keď riadiaci agent vytvára a upravuje zoznam úloh a koordinuje podriadených agentov pri ich plnení.

Na nasadzovanie AI agentov do produkcie obsahuje MAF aj funkcie na podporu:

- **pozorovateľnosti** pomocou OpenTelemetry, ktoré umožňuje sledovať každú činnosť AI agenta vrátane vyvolávania nástrojov, krokov orchestrácie a tokov uvažovania, ako aj monitorovať výkon prostredníctvom panelov Microsoft Foundry.
- **zabezpečenia** natívnym hostovaním agentov v Microsoft Foundry, ktoré zahŕňa bezpečnostné prvky, ako sú riadenie prístupu na základe rolí, spracovanie súkromných údajov a vstavaná ochrana obsahu.
- **odolnosti** keďže vlákna agentov a pracovné postupy možno pozastaviť, obnoviť a zotaviť sa z chýb, čo umožňuje dlhšie trvajúce procesy.
- **riadenia** keďže podporuje pracovné postupy s účasťou človeka, v ktorých sú úlohy označené ako vyžadujúce schválenie človekom.

Microsoft Agent Framework sa zameriava aj na interoperabilitu tým, že umožňuje:

- **nezávislosť od cloudu** – Agenti môžu bežať v kontajneroch, lokálne aj v rôznych cloudoch.
- **nezávislosť od poskytovateľa** – Agentov možno vytvárať pomocou preferovaného SDK vrátane Azure OpenAI a OpenAI
- **integráciu otvorených štandardov** – Agenti môžu využívať protokoly, ako je Agent-to-Agent(A2A) a Model Context Protocol (MCP) na vyhľadávanie a používanie ďalších agentov a nástrojov.
- **doplnky a konektory** – Možno vytvárať pripojenia k dátovým službám a službám pamäte, ako sú Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Pozrime sa, ako sa tieto funkcie uplatňujú v niektorých kľúčových konceptoch Microsoft Agent Framework.

Kód Microsoft Agent Framework môžete spúšťať lokálne, nasadiť ho do Microsoft Foundry ako hostovaného agenta alebo ho pripojiť k agentovi Foundry Prompt. Pri použití agenta Prompt zabezpečuje orchestráciu agenta Foundry; pri nasadení hostovaného agenta vlastní orchestráciu váš kód, zatiaľ čo Foundry spravuje jeho hosťovanie. Pozrite si [prehľad typov agentov Microsoft v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) a oddeľte výber frameworku od výberu prostredia a spôsobu hostovania.

## Kľúčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sk/agent-components.410a06daf87b4fef.webp)

**Vytváranie agentov**

Agent sa vytvára definovaním inferenčnej služby (poskytovateľa LLM),
súboru pokynov, ktorými sa má AI agent riadiť, a priradeného `name`.
Nainštalujte závislosti kurzu a nakonfigurujte projekt Microsoft Foundry
podľa [sprievodcu nastavením kurzu](../00-course-setup/README.md) pred spustením
týchto príkladov.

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

Informácie o samostatnom koncovom bode Azure OpenAI nájdete v [ukážke Azure OpenAI z lekcie 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework obsahuje aj dvoch klientov OpenAI. Líšia sa tým, ktoré
rozhranie API volajú:

• **`OpenAIChatClient`**: Používa rozhranie Responses API, novšie rozhranie API, ktoré tento kurz používa pre agentov a nástroje.

• **`OpenAIChatCompletionClient`**: Používa rozhranie Chat Completions API, staršie rozhranie API typu „odošli správy a získaj odpoveď“, ktoré stále používajú mnohé existujúce aplikácie.

V tomto kurze sa obaja klienti pripájajú k nasadeniu modelu v Microsoft Foundry. Odovzdáte im
hodnoty `azure_endpoint` a `credential`, pričom použijete `AZURE_OPENAI_ENDPOINT` a
`AZURE_OPENAI_DEPLOYMENT` hodnoty zo [sprievodcu nastavením kurzu](../00-course-setup/README.md):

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

Ak si nie ste istí, ktorý z nich vybrať, zvoľte `OpenAIChatClient`. Hodnota `model` je
názov vášho nasadenia vo Foundry, preto sa riadi
[harmonogramom ukončenia podpory modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
a nie harmonogramom OpenAI.

V prípade koncového bodu Chat Completions kompatibilného s OpenAI zadajte jeho základnú URL adresu a model.
Tento [MiniMax](https://platform.minimaxi.com/) príklad vyžaduje aj `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informácie o vzdialených agentoch používajúcich protokol A2A nájdete v [ukážke A2A z lekcie 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spúšťanie agentov**

Použite `agent.run()` pre úplnú odpoveď. Ak chcete prijímať aktualizácie hneď po ich doručení,
iterujte cez `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Každé spustenie agenta môže mať aj možnosti na prispôsobenie parametrov, napríklad `max_tokens` ktorý agent používa, `tools` ktoré môže tento agent volať, a dokonca aj `model` samotný model použitý pre agenta.

Je to užitočné v prípadoch, keď sú na splnenie úlohy používateľa potrebné konkrétne modely alebo nástroje.

**Nástroje**

Nástroje možno definovať pri vytváraní agenta:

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

aj pri jeho spustení:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Relácie agentov**

Použite `agent.create_session()` a pri každom spustení odovzdajte tú istú reláciu, aby sa zachoval
stav konverzácie medzi jednotlivými ťahmi. Spustenie bez relácie nezdieľa kontext
s neskorším spustením.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Reláciu potom môžete serializovať a uložiť na neskoršie použitie:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware agentov**

Agenti komunikujú s nástrojmi a LLM, aby plnili úlohy používateľov. V niektorých situáciách chceme medzi týmito interakciami vykonať určitú činnosť alebo ich sledovať. Middleware agentov nám to umožňuje prostredníctvom:

*middleware funkcií*

Tento middleware umožňuje vykonať akciu medzi agentom a funkčným/nástrojom, ktorý bude agent volať. Možno ho použiť napríklad vtedy, keď chcete zaznamenávať volania funkcie.

V nižšie uvedenom kóde `next` určuje, či sa má zavolať ďalší middleware alebo samotná funkcia.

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

Tento middleware umožňuje vykonávať akciu alebo zaznamenávať požiadavky medzi agentom a LLM.

Obsahuje dôležité informácie, napríklad `messages` správy odosielané službe AI.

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

**Pamäť agenta**

V lekcii [Pamäť agenta](../13-agent-memory/README.md)ste sa dozvedeli, prečo je pamäť dôležitá:
umožňuje agentovi zapamätať si, čo ste mu povedali, takže sa nemusíte opakovať.
Microsoft Agent Framework poskytuje tri stavebné prvky pamäte a každý z nich
vychádza z predchádzajúceho. Nemusíte používať všetky tri naraz. Začnite reláciami a
ďalšie pridajte, keď ich bude váš agent potrebovať.

*Krátkodobá pamäť pomocou relácií*

Relácia **uchováva históriu jednej konverzácie. Predstavte si ju ako poznámkový blok, ktorý si agent** vedie počas rozhovoru. S reláciami ste sa už stretli v časti Relácie agentov vyššie:
Relácie

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Netreba nič ďalšie nastavovať. Agent Framework za vás uchováva správy v relácii
pomocou vstavaného **poskytovateľa histórie** (komponentu, ktorý načítava a ukladá správy)
s názvom `InMemoryHistoryProvider`. Tento poznámkový blok vydrží iba počas behu programu.

*Uloženie konverzácie na neskôr*

Ak chcete pokračovať v konverzácii po reštartovaní aplikácie, uložte reláciu a znova ju načítajte.
`to_dict()` prevádza reláciu vrátane jej histórie na obyčajné údaje, ktoré môžete uložiť vo formáte JSON:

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

Agent môže odpovedať „Lisabon“, pretože obnovená relácia stále obsahuje predchádzajúce
správy. Skutočná aplikácia by zvyčajne ukladala jednu reláciu na používateľa do databázy,
namiesto lokálneho súboru.

*Dlhodobá pamäť pomocou poskytovateľov kontextu*

Niekedy by si agent mal pamätať určitú informáciu aj naprieč *rôznymi* konverzáciami, napríklad
obľúbené sedadlo cestujúceho. Postará sa o to **poskytovateľ kontextu** . Ide o malú triedu s
dvoma hookmi, ktoré Agent Framework volá pri každom spustení:

• **`before_run`**: Spustí sa pred volaním modelu. Použite ho na pridanie informácie, ktorú si má agent zapamätať, napríklad „Tento cestujúci uprednostňuje sedadlo pri okne“.

• **`after_run`**: Spustí sa po odpovedi modelu. Použite ho na rozpoznanie nových informácií, ktoré sa oplatí uložiť.

Tu je jednoduchý poskytovateľ, ktorý si pamätá jeden typ preferencie:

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

Ak ho chcete použiť, odovzdajte poskytovateľa funkcii `as_agent()` s tou istou `client` inštanciou, ktorú ste vytvorili na
začiatku tejto lekcie:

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

Druhé spustenie začína novou reláciou, takže nevidí prvú konverzáciu. Napriek tomu
agent navrhne sedadlo pri okne, pretože `before_run` pridal uloženú preferenciu
do svojich pokynov. Relácie pritom naďalej fungujú ako predtým: Agent Framework automaticky pridáva svoj
vstavaný poskytovateľ histórie, pokiaľ nezadáte vlastný.

V tomto príklade sa preferencie všetkých používateľov uchovávajú v pamäti, čo je na účely výučby v poriadku.
V skutočnej aplikácii by ste ich ukladali do databázy pre každého používateľa zvlášť. Rovnako možno pripojiť
pripravené pamäťové služby. Napríklad voliteľný balík `agent-framework-mem0` balík (vo verzii pred vydaním
v čase písania tohto textu) poskytuje `Mem0ContextProvider`, ktorý ukladá spomienky do služby
[Mem0](../13-agent-memory/README.md#mem0).

**Pozorovateľnosť agentov**

Pozorovateľnosť je dôležitá pri vytváraní spoľahlivých a udržiavateľných agentových systémov. MAF sa integruje s OpenTelemetry a poskytuje trasovanie a metriky na zlepšenie pozorovateľnosti.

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

### Pracovné postupy

MAF ponúka pracovné postupy s vopred definovanými krokmi na splnenie úlohy, ktoré v jednotlivých krokoch zahŕňajú AI agentov ako komponenty.

Pracovné postupy sa skladajú z rôznych komponentov, ktoré umožňujú lepšie riadiť tok. Umožňujú aj **orchestráciu viacerých agentov** a **vytváranie kontrolných bodov** na ukladanie stavov pracovného postupu.

Základné komponenty pracovného postupu sú:

**Vykonávatelia**

Vykonávatelia prijímajú vstupné správy, vykonávajú pridelené úlohy a potom vytvárajú výstupnú správu. Tým posúvajú pracovný postup k dokončeniu širšej úlohy. Vykonávateľmi môžu byť AI agenti alebo vlastná logika.

**Hrany**

Hrany určujú tok správ v pracovnom postupe. Môžu to byť:

*Priame hrany* – Jednoduché spojenia jedna k jednej medzi vykonávateľmi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Podmienené hrany* – Aktivujú sa po splnení určitej podmienky. Ak napríklad nie sú dostupné hotelové izby, vykonávateľ môže navrhnúť iné možnosti.

*Hrany typu switch-case* – Smerujú správy k rôznym vykonávateľom na základe definovaných podmienok. Napríklad ak má cestujúci prioritný prístup, jeho úlohy sa budú spracúvať v inom pracovnom postupe.

*Rozvetvujúce hrany* – Odosielajú jednu správu viacerým cieľom.

*Zlučovacie hrany* – Zhromažďujú viacero správ od rôznych vykonávateľov a odosielajú ich jednému cieľu.

**Udalosti**

Na zlepšenie pozorovateľnosti pracovných postupov ponúka MAF vstavané udalosti vykonávania vrátane:

- `WorkflowStartedEvent`  – Spustí sa vykonávanie pracovného postupu
- `WorkflowOutputEvent` – Pracovný postup vytvorí výstup
- `WorkflowErrorEvent` – V pracovnom postupe dôjde k chybe
- `ExecutorInvokeEvent`  – Vykonávateľ začne spracovanie
- `ExecutorCompleteEvent`  – Vykonávateľ dokončí spracovanie
- `RequestInfoEvent` – Vydá sa požiadavka

## Pokročilé vzorce MAF

Vyššie uvedené časti pokrývajú kľúčové koncepty Microsoft Agent Framework. Pri vytváraní zložitejších agentov zvážte tieto pokročilé vzorce:

- **Kombinovanie middleware**: Reťazenie viacerých obslužných rutín middleware (zaznamenávanie, overovanie a obmedzovanie frekvencie požiadaviek) pomocou funkčného a chat middleware na podrobné riadenie správania agenta.
- **Vytváranie kontrolných bodov pracovného postupu**: Pomocou udalostí pracovného postupu a serializácie ukladajte a obnovujte dlhotrvajúce procesy agentov.
- **Dynamický výber nástrojov**: Kombinujte RAG nad opismi nástrojov s registráciou nástrojov MAF, aby sa pre každý dotaz ponúkali iba relevantné nástroje.
- **Odovzdávanie úloh medzi agentmi**: Pomocou hrán pracovného postupu a podmieneného smerovania orchestrujte odovzdávanie úloh medzi špecializovanými agentmi.

## Hostovanie agentov LangChain / a LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilný naprieč frameworkmi** — nie ste obmedzení na agentov vytvorených pomocou MAF. Ak už máte agenta vytvoreného pomocou **LangChain** alebo **LangGraph**, môžete ho spustiť ako **hostovaného agenta v Microsoft Foundry** aby Foundry za vás spravoval runtime, relácie, škálovanie, identitu a koncové body protokolov, zatiaľ čo logika vášho agenta zostane v LangGraph.

Dosiahnete to pomocou `langchain_azure_ai.agents.hosting` balíka, ktorý sprístupňuje skompilovaný graf LangGraph cez rovnaké protokoly, aké používajú hostovaní agenti Foundry.

**1. Inštalácia doplnku na hostovanie:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Balík `hosting` doplnok nainštaluje knižnice protokolu Foundry: `azure-ai-agentserver-responses` (kompatibilný s OpenAI `/responses` koncový bod) a `azure-ai-agentserver-invocations` (všeobecný `/invocations` koncový bod).

**2. Výber protokolu hostovania:**

| Protokol | Trieda hostiteľa | Koncový bod | Použiť, keď |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Chcete chat kompatibilný s OpenAI, streamovanie, históriu odpovedí a prepájanie konverzácií — odporúčané predvolené nastavenie pre konverzačných agentov. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete vlastný tvar JSON, koncový bod v štýle webhooku alebo nekonverzačné spracovanie. |

Keďže rozhranie **API Responses je primárnym rozhraním API na vývoj agentov vo Foundry**, začnite s `ResponsesHostServer` pri väčšine agentov.

**3. Konfigurácia premenných prostredia** (`az login` najprv, aby sa `DefaultAzureCredential` mohlo autentifikovať):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Keď sa agent neskôr spustí ako hostovaný agent vo Foundry, platforma automaticky vloží `FOUNDRY_PROJECT_ENDPOINT` automaticky.

**4. Sprístupnenie agenta LangGraph cez protokol Responses:**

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

Spustite ho lokálne pomocou `python main.py`, potom odošlite požiadavku Responses na `http://localhost:8088/responses`.

**Kľúčové správanie:**

- **Konverzácie**: Klienti pokračujú v konverzácii odovzdaním `previous_response_id` alebo `conversation` ID. Ak je váš graf skompilovaný s kontrolným bodom LangGraph, Foundry priradí stav konverzácie ku kontrolnému bodu (v produkcii používajte trvalý kontrolný bod; `MemorySaver` je vhodný na lokálne testovanie).
- **Človek v slučke**: Ak váš graf používa LangGraph `interrupt()`, `ResponsesHostServer` sprístupní čakajúce prerušenie ako položku Responses a klienti pokračujú pomocou zodpovedajúceho `function_call` / `mcp_approval_request` a klienti pokračujú pomocou zodpovedajúceho `function_call_output` / `mcp_approval_response`.
- **Nasadenie do Foundry**: Tento lokálny `ResponsesHostServer` príklad sám osebe nie je šablónou nasadenia pre Foundry. Pri skutočnom nasadení postupujte podľa aktuálneho [rýchleho sprievodcu hostovaným agentom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vyberte cestu LangChain/LangGraph a použite udržiavanú [ukážku hostovaného agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasadenie vyžaduje rolu **Foundry Project Manager** a ďalšie predpoklady projektu; pred zriaďovaním zdrojov si šablónu prezrite.

Spustiteľná lokálna verzia tohto príkladu sa nachádza v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Úplný postup hostovania LangGraph vrátane protokolu Invocations, vlastných schém požiadaviek a riešenia problémov nájdete v časti [Hostovanie agentov LangGraph ako hostovaných agentov Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukážky kódu 

Ukážky kódu pre Microsoft Agent Framework nájdete v tomto úložisku v adresári `xx-python-agent-framework` a `xx-dotnet-agent-framework` súboroch.

## Máte ďalšie otázky o Microsoft Agent Framework?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.
## Predchádzajúca lekcia

[Pamäť agentov AI](../13-agent-memory/README.md)

## Nasledujúca lekcia

[Tvorba agentov na ovládanie počítača (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->