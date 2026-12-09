# Spoznávanie Microsoft Agent Framework

![Agent Framework](../../../translated_images/sk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

V tejto lekcii sa budeme venovať:

- Pochopeniu Microsoft Agent Framework: kľúčové funkcie a prínosy  
- Preskúmaniu kľúčových konceptov Microsoft Agent Framework
- Pokročilým vzorom MAF: workflowy, middleware a pamäť

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť, ako:

- Vytvárať produkčne pripravených AI agentov pomocou Microsoft Agent Framework
- Používať základné funkcie Microsoft Agent Framework vo svojich prípadoch použitia agentov
- Používať pokročilé vzory vrátane workflowov, middleware a pozorovateľnosti

## Ukážky kódu 

Ukážky kódu pre [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nájdete v tomto úložisku v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Pochopenie Microsoft Agent Framework

![Framework Intro](../../../translated_images/sk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný framework spoločnosti Microsoft na vytváranie AI agentov. Ponúka flexibilitu potrebnú na riešenie širokej škály prípadov použitia agentov, s ktorými sa stretávame v produkčných aj výskumných prostrediach, vrátane:

- **Orchestrácia sekvenčných agentov** v situáciách, ktoré si vyžadujú postupné workflowy.
- **Súbežná orchestrácia** v situáciách, keď agenti potrebujú dokončiť úlohy súčasne.
- **Orchestrácia skupinového chatu** v situáciách, keď agenti môžu spolupracovať na jednej úlohe.
- **Orchestrácia odovzdávania** v situáciách, keď si agenti navzájom odovzdávajú úlohu po dokončení čiastkových úloh.
- **Magnetická orchestrácia** v situáciách, keď riadiaci agent vytvorí a upravuje zoznam úloh a koordinuje subagentov pri ich plnení.

Na zabezpečenie nasadenia AI agentov do produkcie MAF zahŕňa aj funkcie na:

- **Pozorovateľnosť** pomocou OpenTelemetry, pričom každá akcia AI agenta vrátane vyvolania nástroja, krokov orchestrácie, tokov uvažovania a monitorovania výkonu sa zobrazuje prostredníctvom dashboardov Microsoft Foundry.
- **Zabezpečenie** natívnym hosťovaním agentov v Microsoft Foundry, ktoré zahŕňa bezpečnostné kontroly, ako je prístup na základe rolí, spracovanie súkromných údajov a vstavaná bezpečnosť obsahu.
- **Odolnosť** vďaka možnosti pozastaviť, obnoviť a zotaviť sa z chýb vo vláknach agentov a workflowoch, čo umožňuje dlhšie bežiace procesy.
- **Kontrola**, keďže sú podporované workflowy s účasťou človeka, v ktorých sú úlohy označené ako vyžadujúce schválenie človekom.

Microsoft Agent Framework sa zameriava aj na interoperabilitu:

- **Nezávislosť od cloudu** – Agenti môžu bežať v kontajneroch, lokálne aj v rôznych cloudoch.
- **Nezávislosť od poskytovateľa** – Agenti sa dajú vytvárať pomocou preferovaného SDK vrátane Azure OpenAI a OpenAI
- **Integrácia otvorených štandardov** – Agenti môžu používať protokoly, ako sú Agent-to-Agent(A2A) a Model Context Protocol (MCP), na vyhľadávanie a používanie ďalších agentov a nástrojov.
- **Zásuvné moduly a konektory** – Možno vytvárať pripojenia k dátovým a pamäťovým službám, ako sú Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Pozrime sa, ako sa tieto funkcie uplatňujú v niektorých základných konceptoch Microsoft Agent Framework.

Kód Microsoft Agent Framework môžete spúšťať lokálne, nasadiť ho do Microsoft Foundry ako hosťovaného agenta alebo ho pripojiť k promptovému agentovi Foundry. Pri použití promptového agenta zabezpečuje orchestráciu daného agenta Foundry; pri nasadení hosťovaného agenta spravuje orchestráciu váš kód, zatiaľ čo Foundry zabezpečuje hosťovanie. Prečítajte si [Prehľad typov agentov Microsoft v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), aby ste odlíšili výber frameworku od výberu prostredia a spôsobu hosťovania.

## Kľúčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sk/agent-components.410a06daf87b4fef.webp)

**Vytváranie agentov**

Agent sa vytvára definovaním inferenčnej služby (poskytovateľa LLM),
množiny pokynov, ktorými sa má AI agent riadiť, a priradeného `name`.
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

Samostatný koncový bod Azure OpenAI nájdete v [ukážke Azure OpenAI z lekcie 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ak používate aj OpenAI, nastavte vo svojom prostredí `OPENAI_API_KEY`. `OpenAIChatClient`
používa Responses API a `OpenAIChatCompletionClient` používa Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pri koncovom bode Chat Completions kompatibilnom s OpenAI zadajte jeho základnú URL adresu a model.
Tento príklad [MiniMax](https://platform.minimaxi.com/) vyžaduje aj `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informácie o vzdialených agentoch používajúcich protokol A2A nájdete v [ukážke A2A z lekcie 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spúšťanie agentov**

Na získanie úplnej odpovede použite `agent.run()`. Ak chcete dostávať aktualizácie hneď po ich doručení,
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

Každé spustenie agenta môže mať aj možnosti prispôsobenia parametrov, napríklad `max_tokens` použitý agentom, `tools`, ktoré môže agent volať, a dokonca aj samotný `model` použitý pre agenta.

Je to užitočné v prípadoch, keď sú na dokončenie úlohy používateľa potrebné konkrétne modely alebo nástroje.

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

a tiež pri spúšťaní agenta:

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

Agenti pracujú s nástrojmi a LLM, aby plnili úlohy používateľov. V niektorých situáciách chceme medzi týmito interakciami vykonávať akcie alebo ich sledovať. Middleware agentov nám to umožňuje prostredníctvom:

*Middleware funkcií*

Tento middleware nám umožňuje vykonať akciu medzi agentom a funkciou/nástrojom, ktorý bude agent volať. Príkladom použitia je situácia, keď chceme zaznamenávať volania funkcie.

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

Tento middleware nám umožňuje vykonať akciu alebo zaznamenať ju medzi agentom a požiadavkami odosielanými LLM.

Obsahuje dôležité informácie, napríklad `messages` odosielané službe AI.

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

Ako sme preberali v lekcii `Agentic Memory`, pamäť je dôležitým prvkom, ktorý agentovi umožňuje pracovať v rôznych kontextoch. MAF ponúka niekoľko rôznych typov pamäte:

*Pamäť v operačnej pamäti*

Ide o pamäť ukladanú v reláciách počas behu aplikácie.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trvalé správy*

Táto pamäť sa používa na ukladanie histórie konverzácie medzi rôznymi reláciami. Definuje sa pomocou `chat_message_store_factory` :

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

*Dynamická pamäť*

Táto pamäť sa pridáva do kontextu pred spustením agentov. Možno ju ukladať v externých službách, napríklad mem0:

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

### Workflowy

MAF ponúka workflowy s vopred definovanými krokmi na dokončenie úlohy, ktoré v týchto krokoch zahŕňajú AI agentov ako komponenty.

Workflowy sa skladajú z rôznych komponentov, ktoré umožňujú lepšie riadenie toku. Umožňujú tiež **orchestráciu viacerých agentov** a **ukladanie kontrolných bodov** na uloženie stavov workflowu.

Základné komponenty workflowu sú:

**Vykonávače**

Vykonávače prijímajú vstupné správy, vykonávajú priradené úlohy a potom vytvárajú výstupnú správu. Tým sa workflow posúva smerom k dokončeniu väčšej úlohy. Vykonávačmi môžu byť AI agenti alebo vlastná logika.

**Hrany**

Hrany sa používajú na definovanie toku správ vo workfl ow. Môžu to byť:

*Priame hrany* – jednoduché spojenia jeden k jednému medzi vykonávačmi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Podmienené hrany* – aktivujú sa po splnení určitej podmienky. Napríklad, ak nie sú dostupné hotelové izby, vykonávač môže navrhnúť iné možnosti.

*Hrany typu switch-case* – smerujú správy k rôznym vykonávačom na základe definovaných podmienok. Napríklad, ak má cestujúci prioritný prístup, jeho úlohy sa spracujú prostredníctvom iného workflowu.

*Rozvetvujúce hrany* – odosielajú jednu správu viacerým cieľom.

*Zbiehajúce hrany* – zhromažďujú viacero správ od rôznych vykonávačov a odosielajú ich jednému cieľu.

**Udalosti**

Na zabezpečenie lepšej pozorovateľnosti workflowov ponúka MAF vstavané udalosti vykonávania vrátane:

- `WorkflowStartedEvent`  – Vykonávanie workflowu sa začína
- `WorkflowOutputEvent` – Workflow vytvorí výstup
- `WorkflowErrorEvent` – Vo workfl ow dôjde k chybe
- `ExecutorInvokeEvent`  – Vykonávač začne spracovanie
- `ExecutorCompleteEvent`  – Vykonávač dokončí spracovanie
- `RequestInfoEvent` – Vydá sa požiadavka

## Pokročilé vzory MAF

Vyššie uvedené časti pokrývajú kľúčové koncepty Microsoft Agent Framework. Pri vytváraní zložitejších agentov zvážte tieto pokročilé vzory:

- **Kompozícia middleware**: Reťazte viacero obslužných middleware (zaznamenávanie, autentifikácia, obmedzovanie frekvencie) pomocou middleware funkcií a chatu, aby ste mohli podrobne riadiť správanie agenta.
- **Ukladanie kontrolných bodov workflowu**: Pomocou udalostí workflowu a serializácie ukladajte a obnovujte dlhotrvajúce procesy agentov.
- **Dynamický výber nástrojov**: Skombinujte RAG nad opismi nástrojov s registráciou nástrojov MAF, aby sa pre každý dopyt ponúkali iba relevantné nástroje.
- **Odovzdávanie medzi viacerými agentmi**: Na koordináciu odovzdávania medzi špecializovanými agentmi používajte hrany workflowu a podmienené smerovanie.

## Hosťovanie agentov LangChain / LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilný s frameworkmi** – nemusíte používať iba agentov napísaných pomocou MAF. Ak už máte agenta vytvoreného pomocou **LangChain** alebo **LangGraph**, môžete ho spúšťať ako **hosťovaného agenta Microsoft Foundry**, takže Foundry za vás spravuje prostredie vykonávania, relácie, škálovanie, identitu a koncové body protokolov, zatiaľ čo logika agenta zostáva v LangGraph.

Dosahuje sa to pomocou balíka `langchain_azure_ai.agents.hosting`, ktorý sprístupňuje skompilovaný graf LangGraph prostredníctvom rovnakých protokolov, aké používajú hosťovaní agenti Foundry.

**1. Nainštalujte doplnok na hosťovanie:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Doplnok `hosting` nainštaluje knižnice protokolov Foundry: `azure-ai-agentserver-responses` (koncový bod `/responses` kompatibilný s OpenAI) a `azure-ai-agentserver-invocations` (všeobecný koncový bod `/invocations`).

**2. Vyberte protokol hosťovania:**

| Protokol | Trieda hostiteľa | Koncový bod | Použite, keď |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrebujete chat kompatibilný s OpenAI, streamovanie, históriu odpovedí a vlákna konverzácií – odporúčané predvolené nastavenie pre konverzačných agentov. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete vlastnú štruktúru JSON, koncový bod v štýle webhooku alebo nekonverzačné spracovanie. |

Keďže **Responses API je primárne API na vývoj agentov vo Foundry**, pri väčšine agentov začnite s `ResponsesHostServer`.

**3. Nakonfigurujte premenné prostredia** (`az login` nastavte ako prvé, aby sa `DefaultAzureCredential` mohol autentifikovať):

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

- **Konverzácie**: Klienti pokračujú v konverzácii odovzdaním `previous_response_id` alebo ID `conversation`. Ak je váš graf skompilovaný s kontrolným bodom LangGraph, Foundry viaže stav konverzácie na kontrolný bod (v produkcii používajte trvalý kontrolný bod; `MemorySaver` stačí na lokálne testovanie).
- **Účasť človeka v procese**: Ak váš graf používa LangGraph `interrupt()`, `ResponsesHostServer` sprístupní čakajúce prerušenie ako položku Responses `function_call` / `mcp_approval_request` a klienti pokračujú pomocou zodpovedajúceho `function_call_output` / `mcp_approval_response`.
- **Nasadenie do Foundry**: Táto lokálna ukážka `ResponsesHostServer` sama osebe nie je šablónou nasadenia do Foundry. Skutočné nasadenie vykonajte podľa aktuálneho [stručného sprievodcu hosťovanými agentmi](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vyberte cestu LangChain/LangGraph a použite udržiavanú [ukážku hosťovaného agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nasadenie vyžaduje rolu **Foundry Project Manager** a ďalšie predpoklady projektu; pred vytvorením prostriedkov si šablónu skontrolujte.

Spustiteľná lokálna verzia tohto príkladu sa nachádza v súbore [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Kompletný návod na hosťovanie v LangGraph, ktorý zahŕňa protokol Invocations, vlastné schémy požiadaviek a riešenie problémov, nájdete v článku [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukážky kódu 

Ukážky kódu pre Microsoft Agent Framework nájdete v tomto úložisku v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte ďalšie otázky o Microsoft Agent Framework?

Pridajte sa na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na svoje otázky o AI agentoch.
## Predchádzajúca lekcia

[Pamäť pre AI agentov](../13-agent-memory/README.md)

## Nasledujúca lekcia

[Vytváranie agentov na ovládanie počítača (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->