# Preskúmanie Microsoft Agent Framework

![Agent Framework](../../../translated_images/sk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

Táto lekcia pokryje:

- Porozumenie Microsoft Agent Framework: Kľúčové funkcie a hodnota  
- Preskúmanie kľúčových konceptov Microsoft Agent Framework
- Pokročilé vzory MAF: Pracovné toky, middleware a pamäť

## Ciele učenia

Po dokončení tejto lekcie budete vedieť:

- Vytvárať produkčne pripravených AI agentov pomocou Microsoft Agent Framework
- Použiť jadrové funkcie Microsoft Agent Framework na vaše agentné použitia
- Používať pokročilé vzory vrátane pracovných tokov, middleware a sledovania

## Ukážky kódu 

Ukážky kódu pre [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nájdete v tomto repozitári v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Porozumenie Microsoft Agent Framework

![Framework Intro](../../../translated_images/sk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotný rámec Microsoftu na vytváranie AI agentov. Ponúka flexibilitu riešiť širokú škálu agentných prípadov použitia v produkčnom a výskumnom prostredí vrátane:

- **Sekvenčná orchestrácia agentov** v situáciách, kde sú potrebné krok za krokom pracovné toky.
- **Súbežná orchestrácia** v situáciách, kde agenti musia súčasne vykonať úlohy.
- **Orchestrácia skupinovej konverzácie** v situáciách, kde agenti spolupracujú na jednej úlohe.
- **Orchestrácia odovzdávania úloh** v situáciách, kde si agenti odovzdávajú úlohu, keď sú podúlohy dokončené.
- **Magnetická orchestrácia** v situáciách, kde riaditeľský agent vytvára a upravuje zoznam úloh a riadi koordináciu podagentov na dokončenie úlohy.

Na dodanie AI agentov v produkcii má MAF aj funkcie pre:

- **Sledovateľnosť** pomocou OpenTelemetry, kde každá akcia AI agenta vrátane volania nástrojov, krokov orchestrácie, tokov uvažovania a monitorovania výkonu cez Microsoft Foundry dashboardy je zaznamenaná.
- **Bezpečnosť** hosťovaním agentov natívne na Microsoft Foundry, ktoré zahŕňa bezpečnostné kontroly, ako prístup na základe rolí, spracovanie súkromných údajov a zabudovanú bezpečnosť obsahu.
- **Trvácnosť** ako vlákna agentov a pracovné toky môžu byť pozastavené, obnovené a zotavené z chýb, čo umožňuje dlhodobejšie procesy.
- **Kontrolu** ako sú podporované pracovné toky so zapojením človeka do slučky, kde úlohy sú označené ako vyžadujúce schválenie človekom.

Microsoft Agent Framework sa tiež zameriava na interoperabilitu:

- **Byť nezávislý od cloudu** - Agentov možno spúšťať v kontajneroch, na vlastnom hardvéri aj naprieč viacerými cloudmi.
- **Byť nezávislý od poskytovateľa** - Agenti môžu byť vytváraní cez preferované SDK vrátane Azure OpenAI a OpenAI.
- **Integráciu otvorených štandardov** - Agent môžu využívať protokoly ako Agent-to-Agent (A2A) a Model Context Protocol (MCP) na objavovanie a používanie iných agentov a nástrojov.
- **Pluginy a konektory** - Možno vytvárať spojenia na dáta a pamäťové služby ako Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Pozrime sa, ako sú tieto funkcie aplikované na niektoré základné koncepty Microsoft Agent Framework.

Spúšťajte svoj Microsoft Agent Framework kód lokálne, nasadzujte ho ako hosťovaného agenta na Microsoft Foundry alebo ho prepojte s agenta promptov v Foundry. Použitie prompt agenta znamená, že Foundry riadi orchestráciu toho agenta; nasadenie hosťovaného agenta znamená, že orchestráciu ovláda váš kód, zatiaľ čo Foundry spravuje hostovanie. Prezrite si [typy Microsoft agentov v prehľade v Lekcii 02](../02-explore-agentic-frameworks/README.md#typy-microsoft-agentov-na-prvý-pohľad) na oddelenie vášho výberu rámca od výberu runtime a hostingu.

## Kľúčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sk/agent-components.410a06daf87b4fef.webp)

**Vytvorenie agentov**

Agent sa vytvára definovaním inferenčnej služby (poskytovateľ LLM),  
súboru inštrukcií, ktoré má AI Agent dodržiavať, a priradeného `name`.
Nainštalujte závislosti kurzu a nakonfigurujte svoj projekt Microsoft Foundry
pomocou [príručky nastavenia kurzu](../00-course-setup/README.md) pred spustením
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

Pre samostatný Azure OpenAI endpoint, pozrite si [Ukážku Azure OpenAI v Lekcii 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ak tiež používate OpenAI, nastavte `OPENAI_API_KEY` vo svojom prostredí. `OpenAIChatClient`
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

Pre OpenAI-kompatibilný Chat Completions endpoint špecifikujte jeho základnú URL a model.
Tento príklad [MiniMax](https://platform.minimaxi.com/) tiež vyžaduje `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pre vzdialených agentov používajúcich protokol A2A, pozrite si [Ukážku Lekcie 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spúšťanie agentov**

Použite `agent.run()` pre kompletnú odpoveď. Ak chcete prijímať aktualizácie hneď, ako prichádzajú,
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

Každé spustenie agenta môže mať tiež možnosti na prispôsobenie parametrov, ako je napríklad `max_tokens` používaný agentom, `tools`, ktorý môže agent volať, a dokonca samotný `model` použitý pre agenta.

Toto je užitočné v prípadoch, kde sú pre splnenie úlohy používateľa potrebné konkrétne modely alebo nástroje.

**Nástroje**

Nástroje môžu byť definované počas vytvárania agenta:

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

a taktiež počas behu agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sedenia agentov**

Použite `agent.create_session()` a posielajte rovnakú session pri každom behu, aby ste zachovali
stav konverzácie medzi kolami. Bežanie bez session nezdieľa kontext
s neskorším behom.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Session potom môžete serializovať na uloženie na neskoršie použitie:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agent interagujú s nástrojmi a LLM, aby splnili úlohy používateľa. V určitých scenároch chceme vykonať alebo zaznamenať činnosť medzi týmito interakciami. Middleware agenta nám to umožňuje prostredníctvom:

*Function Middleware*

Tento middleware nám umožňuje vykonať akciu medzi agentom a funkciou/nástrojom, ktorý bude volať. Príkladom použitia je, keď chcete zaznamenať volanie funkcie.

V kóde nižšie `next` definuje, či sa má zavolať ďalší middleware alebo samotná funkcia.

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

*Chat Middleware*

Tento middleware nám umožňuje vykonať alebo zaznamenať akciu medzi agentom a požiadavkami medzi LLM.

Obsahuje dôležité informácie, ako je napríklad `messages`, ktoré sa posielajú AI službe.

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

Ako bolo pokryté v lekcii `Agentic Memory`, pamäť je dôležitý prvok umožňujúci agentovi pracovať v rôznych kontextoch. MAF ponúka niekoľko rôznych typov pamätí:

*Pamäť v prípade behu (in-memory)*

Toto je pamäť uložená v session počas behu aplikácie.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trvalé správy*

Táto pamäť sa používa pri ukladaní histórie konverzácií medzi rôznymi session. Je definovaná pomocou `chat_message_store_factory`:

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

Táto pamäť sa pridáva do kontextu pred spustením agentov. Tieto pamäte môžu byť uložené v externých službách ako mem0:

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

**Pozorovateľnosť agenta**

Pozorovateľnosť je dôležitá na vytváranie spoľahlivých a udržiavateľných agentných systémov. MAF sa integruje s OpenTelemetry na poskytovanie trasovania a meraní pre lepšiu pozorovateľnosť.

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

### Pracovné toky

MAF ponúka pracovné toky, ktoré sú preddefinované kroky na splnenie úlohy a zahŕňajú AI agentov ako komponenty týchto krokov.

Pracovné toky sa skladajú z rôznych komponentov, ktoré umožňujú lepšiu kontrolu toku. Pracovné toky tiež umožňujú **multi-agentnú orchestráciu** a **checkpointing** na uloženie stavov pracovného toku.

Kľúčové komponenty pracovného toku sú:

**Exekútory**

Exekútory prijímajú vstupné správy, vykonávajú priradené úlohy a potom vytvárajú výstupnú správu. To posúva pracovný tok vpred k dokončeniu väčšej úlohy. Exekútory môžu byť buď AI agenti alebo vlastná logika.

**Hrany**

Hrany sa používajú na definovanie toku správ v pracovnom toku. Môžu byť:

*Priame hrany* - Jednoduché spojenia jeden na jedného medzi exekútormi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Podmienené hrany* - Aktivované po splnení určitej podmienky. Napríklad, keď sú hotelové izby nedostupné, exekútor môže navrhnúť iné možnosti.

*Switch-case hrany* - Smerujú správy k rôznym exekútorom na základe definovaných podmienok. Napríklad ak má zákazník prioritný prístup na cestovanie, jeho úlohy sa spracujú cez iný pracovný tok.

*Fan-out hrany* - Posielajú jednu správu viacerým cieľom.

*Fan-in hrany* - Zhromažďujú viaceré správy od rôznych exekútorov a posielajú ich jednému cieľu.

**Udalosti**

Na lepšiu pozorovateľnosť pracovných tokov ponúka MAF zabudované udalosti pre vykonávanie vrátane:

- `WorkflowStartedEvent`  - Spustenie pracovného toku
- `WorkflowOutputEvent` - Pracovný tok vytvára výstup
- `WorkflowErrorEvent` - Pracovný tok narazí na chybu
- `ExecutorInvokeEvent`  - Exekútor začína spracovanie
- `ExecutorCompleteEvent`  - Exekútor končí spracovanie
- `RequestInfoEvent` - Požiadavka je odoslaná

## Pokročilé vzory MAF

Sekcie vyššie pokryli kľúčové koncepty Microsoft Agent Framework. Pri tvorbe zložitejších agentov zvažte tieto pokročilé vzory:

- **Kombinácia middleware**: Reťazenie viacerých middleware handlerov (logovanie, autentifikácia, obmedzovanie rýchlosti) pomocou funkčného a chat middleware pre jemnú kontrolu správania agenta.
- **Checkpointing pracovných tokov**: Použitie udalostí pracovných tokov a serializácia na uloženie a obnovenie dlhodobých agentných procesov.
- **Dynamický výber nástrojov**: Kombinácia RAG nad popismi nástrojov s registráciou nástrojov v MAF na prezentovanie len relevantných nástrojov pre daný dotaz.
- **Multi-agentné odovzdávanie úloh**: Použitie hrán pracovných tokov a podmieneného smerovania na orchestráciu odovzdávania medzi špecializovanými agentmi.

## Hosťovanie LangChain / LangGraph agentov na Microsoft Foundry

Microsoft Agent Framework je **frameworkovo interoperabilný** — nie ste limitovaní na agentov napísaných len pomocou MAF. Ak už máte agenta vytvoreného s použitím **LangChain** alebo **LangGraph**, môžete ho spustiť ako **Microsoft Foundry hosťovaného agenta**, takže Foundry spravuje runtime, sedenia, škálovanie, identitu a protokolové endpointy za vás, zatiaľ čo vaša agentná logika zostáva v LangGraphu.

Toto sa robí pomocou balíka `langchain_azure_ai.agents.hosting`, ktorý vystavuje skompilovaný LangGraph graf cez tie isté protokoly, ktoré používajú hosťovaní agenti Foundry.

**1. Nainštalujte hosťujúcu extra súčasť:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra `hosting` inštaluje Foundry protokolové knižnice: `azure-ai-agentserver-responses` (OpenAI-kompatibilný endpoint `/responses`) a `azure-ai-agentserver-invocations` (všeobecný endpoint `/invocations`).

**2. Vyberte hosťovací protokol:**

| Protokol | Host trieda | Endpoint | Použite keď |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrebujete OpenAI-kompatibilný chat, streamovanie, históriu odpovedí a vlákna konverzácií — odporúčaná predvolená voľba pre konverzačných agentov. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete vlastný JSON tvar, endpoint typu webhook alebo ne-konverzačné spracovanie. |

Pretože **Responses API je hlavné API pre vývoj agentov v Foundry**, začnite s `ResponsesHostServer` pre väčšinu agentov.

**3. Nakonfigurujte premenné prostredia** (najskôr `az login` aby sa `DefaultAzureCredential` mohol autentifikovať):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Keď agent neskôr beží ako hosťovaný agent v Foundry, platforma automaticky injektuje `FOUNDRY_PROJECT_ENDPOINT`.

**4. Vystavte LangGraph agenta cez protokol Responses:**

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

Spustite lokálne s `python main.py`, potom pošlite Responses požiadavku na `http://localhost:8088/responses`.

**Kľúčové správanie:**

- **Konverzácie**: Klienti pokračujú v konverzácii posielaním `previous_response_id` alebo ID `conversation`. Ak je váš graf skompilovaný s LangGraph checkpointom, Foundry viaže stav konverzácie ku checkpointu (v produkcii použite trvalý checkpoint; `MemorySaver` je v poriadku pre lokálne testovanie).
- **Človek v slučke**: Ak váš graf používa LangGraph `interrupt()`, `ResponsesHostServer` zobrazuje čakajúci prerušenie ako položku Responses `function_call` / `mcp_approval_request`, a klienti pokračujú s odpovedajúcim `function_call_output` / `mcp_approval_response`.
- **Nasadenie do Foundry**: Použite Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokálne, vyžaduje Docker), potom `azd provision` a `azd deploy`. Nasadenie hosťovaného agenta vyžaduje rolu **Foundry Project Manager**.

Spustiteľná verzia tohto príkladu je v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pre úplný návod (protokol Invocations, vlastné schémy požiadaviek a riešenie problémov) pozrite si [Hostovanie LangGraph agentov ako Foundry hosťovaných agentov](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukážky kódu 

Ukážky kódu pre Microsoft Agent Framework nájdete v tomto repozitári v súboroch `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte ďalšie otázky o Microsoft Agent Framework?

Pridajte sa do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ostatnými študentmi, zúčastniť sa konzultačných hodín a získať odpovede na svoje otázky o AI Agentochoch.
## Predchádzajúca lekcia

[Pamäť pre AI Agentov](../13-agent-memory/README.md)

## Nasledujúca lekcia

[Tvorba agentov na používanie počítača (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->