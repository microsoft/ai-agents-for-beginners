# Skúmanie Microsoft Agent Framework

![Agent Framework](../../../translated_images/sk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

Táto lekcia sa bude venovať:

- Pochopeniu Microsoft Agent Framework: kľúčové funkcie a prínosy  
- Skúmaniu kľúčových konceptov Microsoft Agent Framework
- Pokročilým vzorom MAF: workflowom, middleware a pamäti

## Ciele výučby

Po dokončení tejto lekcie budete vedieť, ako:

- Vytvárať produkčne pripravených AI agentov pomocou Microsoft Agent Framework
- Používať základné funkcie Microsoft Agent Framework vo svojich prípadoch použitia agentov
- Používať pokročilé vzory vrátane workflowov, middleware a pozorovateľnosti

## Ukážky kódu 

Ukážky kódu pre [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nájdete v tomto úložisku v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Pochopenie Microsoft Agent Framework

![Úvod do frameworku](../../../translated_images/sk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework spoločnosti Microsoft na vytváranie AI agentov. Ponúka flexibilitu potrebnú na pokrytie širokej škály prípadov použitia agentov v produkčnom aj výskumnom prostredí vrátane:

- **Sekvenčnej orchestrácie agentov** v situáciách, keď sú potrebné postupné workflowy.
- **Súbežnej orchestrácie** v situáciách, keď agenti potrebujú súčasne dokončiť úlohy.
- **Orchestrácie skupinového chatu** v situáciách, keď môžu agenti spolupracovať na jednej úlohe.
- **Orchestrácie s odovzdávaním úloh** v situáciách, keď si agenti odovzdávajú úlohu po dokončení čiastkových úloh.
- **Magnetickej orchestrácie** v situáciách, keď riadiaci agent vytvára a upravuje zoznam úloh a koordinuje podagentov pri ich plnení.

Na podporu nasadenia AI agentov do produkcie obsahuje MAF aj funkcie na:

- **Pozorovateľnosť** prostredníctvom OpenTelemetry, ktoré umožňuje sledovať každú činnosť AI agenta vrátane volania nástrojov, krokov orchestrácie a tokov uvažovania, ako aj monitorovať výkon prostredníctvom panelov Microsoft Foundry.
- **Zabezpečenie** natívnym hosťovaním agentov v Microsoft Foundry, ktoré zahŕňa bezpečnostné kontroly, ako je riadenie prístupu na základe rolí, spracúvanie súkromných údajov a vstavaná bezpečnosť obsahu.
- **Odolnosť** – vlákna agentov a workflowy možno pozastaviť, obnoviť a zotaviť sa z chýb, čo umožňuje dlhšie bežiace procesy.
- **Riadenie** – podporované sú workflowy s človekom v slučke, v ktorých sú úlohy označené ako vyžadujúce schválenie človekom.

Microsoft Agent Framework sa zameriava aj na interoperabilitu:

- **Nezávislosť od cloudu** – Agenti môžu bežať v kontajneroch, lokálne aj v rôznych cloudoch.
- **Nezávislosť od poskytovateľa** – Agentov možno vytvárať pomocou preferovaného SDK vrátane Azure OpenAI a OpenAI
- **Integrácia otvorených štandardov** – Agenti môžu používať protokoly, ako sú Agent-to-Agent(A2A) a Model Context Protocol (MCP), na vyhľadávanie a používanie ďalších agentov a nástrojov.
- **Doplnky a konektory** – Možno vytvárať pripojenia k službám na prácu s údajmi a pamäťou, ako sú Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Pozrime sa, ako sa tieto funkcie uplatňujú v niektorých základných konceptoch Microsoft Agent Framework.

Kód Microsoft Agent Framework môžete spúšťať lokálne, nasadiť ho do Microsoft Foundry ako hosťovaného agenta alebo ho pripojiť k promptovému agentovi Foundry. Pri použití promptového agenta spúšťa orchestráciu daného agenta Foundry; pri nasadení hosťovaného agenta vlastní orchestráciu váš kód a Foundry zabezpečuje jeho hostovanie. V [Lekcii 02 si pozrite prehľad typov agentov Microsoft](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), aby ste odlíšili výber frameworku od výberu runtime prostredia a spôsobu hostovania.

## Kľúčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sk/agent-components.410a06daf87b4fef.webp)

**Vytváranie agentov**

Agent sa vytvára definovaním inferenčnej služby (poskytovateľa LLM),
súboru pokynov, ktorými sa má AI agent riadiť, a priradeného `name`.
Pred spustením týchto príkladov nainštalujte závislosti kurzu a nakonfigurujte svoj projekt Microsoft Foundry
podľa [sprievodcu nastavením kurzu](../00-course-setup/README.md).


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

Samostatný koncový bod Azure OpenAI nájdete v [ukážke Azure OpenAI z Lekcie 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework obsahuje aj dvoch klientov OpenAI. Líšia sa tým, ktoré
API volajú:

• **`OpenAIChatClient`**: Používa Responses API, novšie API, ktoré tento kurz používa pre agentov a nástroje.

• **`OpenAIChatCompletionClient`**: Používa Chat Completions API, staršie API v štýle „odošli správy, získaj odpoveď“, ktoré stále používa mnoho existujúcich aplikácií.

V tomto kurze sa oba klienty pripájajú k nasadeniu modelu v Microsoft Foundry. Odovzdávate im
hodnoty `azure_endpoint` a `credential`, pričom použijete hodnoty `AZURE_OPENAI_ENDPOINT` a
`AZURE_OPENAI_DEPLOYMENT` zo [sprievodcu nastavením kurzu](../00-course-setup/README.md):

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

Ak neviete, ktorý vybrať, zvoľte `OpenAIChatClient`. Hodnota `model` je
názov vášho nasadenia vo Foundry, takže sa riadi
[harmonogramom ukončovania podpory modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
nie harmonogramom OpenAI.

Pre koncový bod Chat Completions kompatibilný s OpenAI zadajte jeho základnú URL adresu a model.
Táto ukážka [MiniMax](https://platform.minimaxi.com/) vyžaduje aj `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Vzdialených agentov používajúcich protokol A2A nájdete v [ukážke A2A z Lekcie 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spúšťanie agentov**

Na získanie celej odpovede použite `agent.run()`. Ak chcete dostávať aktualizácie hneď po ich doručení,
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

Každé spustenie agenta môže mať aj možnosti na prispôsobenie parametrov, ako napríklad `max_tokens` používané agentom, `tools` ktoré môže agent volať, a dokonca aj samotné `model` používané agentom.

Je to užitočné v prípadoch, keď sú na splnenie úlohy používateľa potrebné konkrétne modely alebo nástroje.

**Nástroje**

Nástroje možno definovať pri definovaní agenta:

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

aj pri spúšťaní agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Relácie agenta**

Použite `agent.create_session()` a odovzdajte tú istú reláciu pri každom spustení, aby sa
zachoval stav konverzácie medzi jednotlivými ťahmi. Spustenie bez relácie nezdieľa kontext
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

**Middleware agenta**

Agenti pracujú s nástrojmi a LLM, aby plnili úlohy používateľov. V určitých situáciách chceme medzi týmito interakciami vykonať alebo sledovať určité činnosti. Middleware agenta to umožňuje prostredníctvom:

*Middleware funkcií*

Tento middleware nám umožňuje vykonať akciu medzi agentom a funkciou/nástrojom, ktorý bude volať. Použiť ho možno napríklad vtedy, keď chceme zaznamenávať volanie funkcie.

V nižšie uvedenom kóde `next` určuje, či sa má zavolať ďalší middleware alebo samotná funkcia.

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

Tento middleware nám umožňuje vykonať alebo zaznamenať akciu medzi agentom a požiadavkami odosielanými do LLM.

Obsahuje dôležité informácie, ako napríklad `messages`, ktoré sa odosielajú službe AI.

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

**Pamäť agenta**

V [lekcii o pamäti agentov](../13-agent-memory/README.md) ste sa dozvedeli, prečo je pamäť dôležitá:
umožňuje agentovi zapamätať si, čo ste mu povedali, takže sa nemusíte opakovať.
Microsoft Agent Framework poskytuje tri základné stavebné prvky pamäte a každý z nich
nadväzuje na predchádzajúci. Nemusíte ich používať všetky naraz. Začnite s reláciami a
ďalšie pridajte, keď ich bude váš agent potrebovať.

*Krátkodobá pamäť pomocou relácií*

**Relácia** uchováva históriu jednej konverzácie. Predstavte si ju ako poznámkový blok, ktorý si agent
vedie počas rozhovoru s vami. S reláciami ste sa stretli vyššie v časti Relácie agenta:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Netreba nič ďalšie nastavovať. Agent Framework za vás uchováva správy v relácii
pomocou vstavaného **poskytovateľa histórie** (komponentu, ktorý načítava a ukladá správy)
s názvom `InMemoryHistoryProvider`. Tento poznámkový blok je k dispozícii len počas behu programu.

*Uloženie konverzácie na neskôr*

Ak chcete pokračovať v konverzácii po reštartovaní aplikácie, uložte reláciu a znova ju načítajte.
`to_dict()` prevedie reláciu vrátane jej histórie na obyčajné údaje, ktoré môžete uložiť ako JSON:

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
správy. Skutočná aplikácia by zvyčajne uchovávala jednu uloženú reláciu pre každého používateľa v databáze,
nie v lokálnom súbore.

*Dlhodobá pamäť pomocou poskytovateľov kontextu*

Niekedy by si agent mal zapamätať skutočnosť aj naprieč *rôznymi* konverzáciami, napríklad
obľúbené sedadlo cestujúceho. O to sa stará **poskytovateľ kontextu**. Je to malá trieda s
dvoma háčikmi, ktoré Agent Framework volá pri každom spustení:

• **`before_run`**: Spúšťa sa pred volaním modelu. Použite ho na pridanie informácií, ktoré by si agent mal zapamätať, napríklad „Tento cestujúci uprednostňuje sedadlo pri okne“.

• **`after_run`**: Spúšťa sa po odpovedi modelu. Použite ho na rozpoznanie nových skutočností, ktoré sa oplatí uchovať.

Tu je jednoduchý poskytovateľ, ktorý si pamätá jeden druh preferencie:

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

Ak ho chcete použiť, odovzdajte poskytovateľa do `as_agent()` spolu s tým istým `client`, ktoré ste vytvorili na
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

Druhé spustenie začína novou reláciou, takže nevidí prvú konverzáciu. Agent
napriek tomu navrhne sedadlo pri okne, pretože `before_run` pridal uloženú preferenciu
do svojich pokynov. Aj relácie naďalej fungujú ako predtým: Agent Framework automaticky pridáva svoj
vstavaný poskytovateľ histórie, pokiaľ nedodáte vlastný.

V tomto príklade sa preferencie uchovávajú v pamäti pre všetkých používateľov, čo je vhodné na učenie.
V skutočnej aplikácii by ste ich ukladali pre každého používateľa osobitne do databázy. Rovnakým spôsobom možno pripojiť
aj hotové pamäťové služby. Napríklad voliteľný balík `agent-framework-mem0` (v čase písania
vo verzii pred vydaním) poskytuje `Mem0ContextProvider`, ktorý ukladá spomienky do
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

### Workflows

MAF ponúka workflowy pozostávajúce z vopred definovaných krokov na dokončenie úlohy, ktoré v týchto krokoch zahŕňajú aj AI agentov.

Workflowy sa skladajú z rôznych komponentov, ktoré umožňujú lepšie riadenie toku. Umožňujú aj **orchestráciu viacerých agentov** a **vytváranie kontrolných bodov** na ukladanie stavov workflowu.

Základné komponenty workflowu sú:

**Vykonávacie komponenty**

Vykonávacie komponenty prijímajú vstupné správy, vykonávajú pridelené úlohy a potom vytvárajú výstupnú správu. Tým posúvajú workflow k dokončeniu rozsiahlejšej úlohy. Vykonávacím komponentom môže byť AI agent alebo vlastná logika.

**Hrany**

Hrany slúžia na definovanie toku správ vo workflowe. Môžu to byť:

*Priame hrany* – Jednoduché spojenia jedna k jednej medzi vykonávacími komponentmi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Podmienené hrany* – Aktivujú sa po splnení určitej podmienky. Napríklad keď sú hotelové izby nedostupné, vykonávací komponent môže navrhnúť iné možnosti.

*Hrany typu switch-case* – Smerujú správy k rôznym vykonávacím komponentom podľa definovaných podmienok. Napríklad ak má cestujúci prioritný prístup, jeho úlohy sa spracujú prostredníctvom iného workflowu.

*Hrany typu fan-out* – Odošlú jednu správu viacerým cieľom.

*Hrany typu fan-in* – Zhromažďujú viacero správ od rôznych vykonávacích komponentov a odosielajú ich jednému cieľu.

**Udalosti**

Skontrolujte `event.type` pri každom `WorkflowEvent`, aby ste zistili, čo sa stalo:

- `started` - Spúšťa sa vykonávanie workflowu
- `output` - Workflow vytvorí výstup v `event.data`
- `failed` - Workflow sa ukončí chybou
- `executor_invoked` - Vykonávací komponent začne spracúvanie
- `executor_completed` - Vykonávací komponent dokončí spracúvanie
- `request_info` - Vykonávací komponent požiada o vstup. Odpoveď odošlite pomocou `event.request_id`.

## Pokročilé vzory MAF

Vyššie uvedené časti pokrývajú kľúčové koncepty Microsoft Agent Framework. Pri vytváraní zložitejších agentov zvážte tieto pokročilé vzory:

- **Skladanie middleware**: Reťazte viacero obslužných middleware prvkov (zaznamenávanie, overovanie, obmedzovanie frekvencie) pomocou middleware funkcií a chatu, aby ste získali podrobnú kontrolu nad správaním agenta.
- **Vytváranie kontrolných bodov workflowu**: Pomocou udalostí workflowu a serializácie ukladajte a obnovujte dlhotrvajúce procesy agentov.
- **Dynamický výber nástrojov**: Skombinujte RAG nad popismi nástrojov s registráciou nástrojov MAF a ponúkajte pri každom dopyte iba relevantné nástroje.
- **Odovzdávanie úloh medzi agentmi**: Pomocou hrán workflowu a podmieneného smerovania koordinujte odovzdávanie úloh medzi špecializovanými agentmi.

## Hostovanie agentov LangChain / LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilný medzi frameworkmi** — nie ste obmedzení na agentov vytvorených pomocou MAF. Ak už máte agenta vytvoreného pomocou **LangChain** alebo **LangGraph**, môžete ho spustiť ako **hosťovaného agenta Microsoft Foundry**, aby Foundry za vás spravovala jeho runtime, relácie, škálovanie, identitu a koncové body protokolov, zatiaľ čo logika vášho agenta zostane v LangGraph.

Dosiahnete to pomocou balíka `langchain_azure_ai.agents.hosting`, ktorý sprístupňuje skompilovaný graf LangGraph prostredníctvom rovnakých protokolov, aké používajú hosťovaní agenti Foundry.

**1. Nainštalujte doplnok na hosťovanie:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Doplnok `hosting` nainštaluje knižnice protokolov Foundry: `azure-ai-agentserver-responses` (koncový bod `/responses` kompatibilný s OpenAI) a `azure-ai-agentserver-invocations` (všeobecný koncový bod `/invocations`).

**2. Vyberte protokol hosťovania:**

| Protokol | Trieda hostiteľa | Koncový bod | Použite, keď |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrebujete chat kompatibilný s OpenAI, streamovanie, históriu odpovedí a prepojenie konverzácií — odporúčané predvolené nastavenie pre konverzačných agentov. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete vlastný formát JSON, koncový bod typu webhook alebo nekonverzačné spracovanie. |

Keďže **Responses API je primárnym rozhraním API na vývoj agentov vo Foundry**, pri väčšine agentov začnite s `ResponsesHostServer`.

**3. Nakonfigurujte premenné prostredia** (`az login` ako prvú, aby sa `DefaultAzureCredential` mohlo autentifikovať):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Keď agent neskôr pobeží ako hosťovaný agent vo Foundry, platforma automaticky vloží `FOUNDRY_PROJECT_ENDPOINT`.

**4. Sprístupnite agenta LangGraph prostredníctvom protokolu Responses:**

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

Spustite ho lokálne pomocou `python main.py` a potom odošlite požiadavku Responses na `http://localhost:8088/responses`.

**Kľúčové správanie:**

- **Konverzácie**: Klienti pokračujú v konverzácii odovzdaním `previous_response_id` alebo ID `conversation`. Ak je váš graf skompilovaný s kontrolným bodom LangGraph, Foundry priradí stav konverzácie ku kontrolnému bodu (v produkcii použite trvalý kontrolný bod; `MemorySaver` postačí na lokálne testovanie).
- **Človek v slučke**: Ak váš graf používa LangGraph `interrupt()`, `ResponsesHostServer` sprístupní čakajúce prerušenie ako položku Responses `function_call` / `mcp_approval_request` a klienti pokračujú pomocou zodpovedajúceho `function_call_output` / `mcp_approval_response`.
- **Nasadenie do Foundry**: Tento lokálny príklad `ResponsesHostServer` sám osebe nie je šablónou nasadenia vo Foundry. Pri skutočnom nasadení postupujte podľa aktuálneho [stručného návodu na hosťovaného agenta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vyberte cestu LangChain/LangGraph a použite udržiavanú [ukážku hosťovaného agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasadenie vyžaduje rolu **Foundry Project Manager** a ďalšie predpoklady projektu; pred vytvorením prostriedkov si šablónu prezrite.

Spustiteľná lokálna verzia tohto príkladu sa nachádza v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Úplný postup hosťovania LangGraph vrátane protokolu Invocations, vlastných schém požiadaviek a riešenia problémov nájdete v téme [Hosťovanie agentov LangGraph ako hosťovaných agentov Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukážky kódu 

Ukážky kódu pre Microsoft Agent Framework nájdete v tomto úložisku v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte ďalšie otázky o Microsoft Agent Framework?

Pridajte sa na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o AI agentoch.
## Predchádzajúca lekcia

[Pamäť pre AI agentov](../13-agent-memory/README.md)

## Nasledujúca lekcia

[Vytváranie agentov na prácu s počítačom (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->