# Prozkoumání Microsoft Agent Framework

![Agent Framework](../../../translated_images/cs/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Úvod

Tato lekce pokryje:

- Porozumění Microsoft Agent Framework: Klíčové funkce a hodnota  
- Prozkoumání klíčových konceptů Microsoft Agent Framework
- Pokročilé vzory MAF: Pracovní postupy, middleware a paměť

## Výukové cíle

Po dokončení této lekce budete umět:

- Vytvořit AI agenty připravené do produkce pomocí Microsoft Agent Framework
- Aplikovat základní funkce Microsoft Agent Framework na vaše agentní použití
- Používat pokročilé vzory včetně pracovních postupů, middleware a pozorovatelnosti

## Ukázky kódu 

Ukázky kódu pro [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) najdete v tomto repozitáři ve souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Porozumění Microsoft Agent Framework

![Framework Intro](../../../translated_images/cs/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je jednotné prostředí Microsoftu pro vytváření AI agentů. Nabízí flexibilitu k řešení široké škály agentních použití jak v produkčním, tak výzkumném prostředí, včetně:

- **Sekvenční orchestrace agentů** v situacích, kde jsou potřeba krok za krokem pracovní postupy.
- **Současná orchestrace** v případech, kdy agenti musí dokončit úkoly současně.
- **Orchestrace skupinového chatu** v případech, kdy agenti spolupracují na jednom úkolu.
- **Orchestrace předání úkolu** v situacích, kdy agenti předávají úkol jeden druhému jakmile jsou dílčí úkoly dokončeny.
- **Magnetická orchestrace** v případech, kdy agent manažer vytváří a upravuje seznam úkolů a koordinuje podagenty k dokončení úkolu.

Aby MAF doručil AI agenty v produkci, zahrnuje také funkce pro:

- **Pozorovatelnost** prostřednictvím použití OpenTelemetry, kdy každá akce AI agenta včetně vyvolání nástroje, kroků orchestrace, rozumování a monitorování výkonu přes dashboardy Microsoft Foundry je sledována.
- **Zabezpečení** díky nativnímu hostování agentů na Microsoft Foundry, které zahrnuje bezpečnostní kontroly jako přístup na základě rolí, zpracování soukromých dat a vestavěnou ochranu obsahu.
- **Trvanlivost** protože vlákna agentů a pracovní postupy mohou být pozastaveny, obnoveny a zotaveny z chyb, což umožňuje dlouhodobé procesy.
- **Kontrolu** protože pracovní postupy s lidským dozorem jsou podporovány, kde jsou úkoly označeny jako vyžadující lidské schválení.

Microsoft Agent Framework je také zaměřen na interoperabilitu:

- **Nezávislost na cloudu** - Agenti mohou běžet v kontejnerech, on-premise i napříč různými cloudy.
- **Nezávislost na poskytovateli** - Agenti mohou být vytvářeni přes vaše preferované SDK včetně Azure OpenAI a OpenAI
- **Integrace otevřených standardů** - Agenti mohou využívat protokoly jako Agent-to-Agent (A2A) a Model Context Protocol (MCP) k objevování a využívání jiných agentů a nástrojů.
- **Pluginy a konektory** - Možnosti připojení k datovým a paměťovým službám jako Microsoft Fabric, SharePoint, Pinecone a Qdrant.

Pojďme se podívat, jak jsou tyto funkce aplikovány na některé základní koncepty Microsoft Agent Framework.

Spusťte svůj Microsoft Agent Framework kód lokálně, nasazujte jej do Microsoft Foundry jako hostovaného agenta, nebo jej připojte k Foundry prompt agentovi. Použití prompt agenta znamená, že Foundry řídí orchestrace agenta; nasazení hostovaného agenta znamená, že orchestrace je spravována vaším kódem zatímco Foundry spravuje hostování. Pro lepší přehled si projděte [typy Microsoft agentů v lekci 02](../02-explore-agentic-frameworks/README.md#rychlý-přehled-typů-agentů-microsoft), abyste oddělili výběr frameworku od výběru běhového prostředí a hostingu.

## Klíčové koncepty Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/cs/agent-components.410a06daf87b4fef.webp)

**Vytváření agentů**

Vytvoření agenta se provádí definováním inferenční služby (dodavatele LLM), 
sady instrukcí, které má AI agent následovat, a přiděleného `name`.
Nainstalujte závislosti kurzu a nakonfigurujte svůj projekt Microsoft Foundry
pomocí [návodu na nastavení kurzu](../00-course-setup/README.md) před spuštěním
těchto příkladů.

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

Pro samostatný Azure OpenAI endpoint viz [Ukázka z Lekce 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Pokud také používáte OpenAI, nastavte `OPENAI_API_KEY` ve svém prostředí. `OpenAIChatClient`
používá Responses API a `OpenAIChatCompletionClient` používá Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pro OpenAI-kompatibilní Chat Completions endpoint určete jeho základní URL a model.
Tento [MiniMax](https://platform.minimaxi.com/) příklad také vyžaduje `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pro vzdálené agenty využívající protokol A2A viz [Ukázka z Lekce 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Spouštění agentů**

Pro kompletní odpověď použijte `agent.run()`. Pro přijímání aktualizací jak přicházejí,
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

Každé spuštění agenta může mít také možnosti přizpůsobení parametrů jako `max_tokens` používaný agentem, `tools`, které může agent volat, a dokonce i samotný `model` používaný agentem.

To je užitečné v případech, kdy jsou určité modely nebo nástroje vyžadovány pro dokončení úkolu uživatele.

**Nástroje**

Nástroje lze definovat jak při definování agenta:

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

a také při spuštění agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentní relace**

Použijte `agent.create_session()` a předejte tu samou relaci každému běhu, abyste zachovali
stav konverzace napříč kroky. Běh bez relace nesdílí kontext
s pozdějším během.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Relaci lze poté serializovat pro pozdější použití:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware pro agenta**

Agenti komunikují s nástroji a LLM k dokončení úkolů uživatele. V určitých scénářích chceme provést nebo sledovat akci mezi těmito interakcemi. Middleware agenta nám to umožňuje prostřednictvím:

*Middleware funkcí*

Tento middleware nám umožňuje provést akci mezi agentem a funkcí/nástrojem, který volá. Příkladem použití je, když chceme zaznamenat volání funkce.

V níže uvedeném kódu `next` určuje, zda má být volán další middleware nebo skutečná funkce.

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

Tento middleware nám umožňuje provést nebo zaznamenat akci mezi agentem a požadavky mezi LLM.

Obsahuje důležité informace jako jsou `messages`, které jsou odesílány AI službě.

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

Jak bylo pokryto v lekci `Agentic Memory`, paměť je důležitým prvkem umožňujícím agentovi pracovat v různých kontextech. MAF nabízí několik typů pamětí:

*Paměť v běhu*

Tato paměť je uložena v relacích během běhu aplikace.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trvalé zprávy*

Tato paměť se používá pro ukládání historie konverzace napříč relacemi. Je definována pomocí `chat_message_store_factory`:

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

Tato paměť je přidána do kontextu před spuštěním agentů. Tyto paměti mohou být uloženy v externích službách jako mem0:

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

**Pozorovatelnost agenta**

Pozorovatelnost je důležitá pro budování spolehlivých a udržitelných agentních systémů. MAF se integruje s OpenTelemetry pro poskytování sledování a metrik pro lepší pozorovatelnost.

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

### Pracovní postupy

MAF nabízí pracovní postupy, které jsou předdefinované kroky k dokončení úkolu a zahrnují AI agenty jako součásti těchto kroků.

Pracovní postupy se skládají z různých komponent, které umožňují lepší řízení toku. Pracovní postupy také umožňují **multi-agentní orchestrace** a **checkpointing** pro ukládání stavů pracovního postupu.

Základními komponentami pracovního postupu jsou:

**Exekutoři**

Exekutoři přijímají vstupní zprávy, vykonávají přidělené úkoly a následně produkují výstupní zprávu. Posouvají tak pracovní postup k dokončení většího úkolu. Exekutoři mohou být buď AI agenti, nebo vlastní logika.

**Hrany**

Hrany se používají k definování toku zpráv ve workflow. Tyto mohou být:

*Přímé hrany* - Jednoduchá spojení jeden na jednoho mezi exekutory:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Podmíněné hrany* - Aktivují se, když je splněna určitá podmínka. Například, pokud nejsou volné hotelové pokoje, exekutor může navrhnout jiné možnosti.

*Switch-case hrany* - Směrují zprávy k různým exekutorům podle definovaných podmínek. Například pokud cestující má prioritní přístup, jeho úkoly budou řešeny skrze jiný workflow.

*Fan-out hrany* - Odesílají jednu zprávu na více cílů.

*Fan-in hrany* - Sbírají více zpráv od různých exekutorů a posílají je jednomu cíli.

**Události**

Pro lepší pozorovatelnost pracovních postupů nabízí MAF vestavěné události pro vykonávání včetně:

- `WorkflowStartedEvent`  - Spuštění workflow
- `WorkflowOutputEvent` - Workflow produkuje výstup
- `WorkflowErrorEvent` - Workflow narazí na chybu
- `ExecutorInvokeEvent`  - Exekutor začíná zpracovávat
- `ExecutorCompleteEvent`  - Exekutor dokončil zpracování
- `RequestInfoEvent` - Požadavek je vydán

## Pokročilé vzory MAF

Výše uvedené části pokrývají základní koncepty Microsoft Agent Framework. Jak vytváříte složitější agenty, zde jsou některé pokročilé vzory k zvážení:

- **Složení middleware**: Řetězení více middleware handlerů (logování, autentizace, omezení rychlosti) pomocí middleware funkcí a chatu pro jemné řízení chování agenta.
- **Checkpointing pracovních postupů**: Použití událostí workflow a serializace k ukládání a obnově dlouhotrvajících procesů agentů.
- **Dynamický výběr nástrojů**: Kombinace RAG nad popisy nástrojů s registrací nástrojů MAF pro zobrazení pouze relevantních nástrojů pro dotaz.
- **Předávání mezi více agenty**: Použití hran workflow a podmíněného směrování k orchestrace předání mezi specializovanými agenty.

## Hostování LangChain / LangGraph agentů na Microsoft Foundry

Microsoft Agent Framework je **kompatibilní s různými frameworky** — nejste omezeni pouze na agenty napsané v MAF. Pokud již máte agenta vytvořeného pomocí **LangChain** nebo **LangGraph**, můžete jej spustit jako **hostovaného agenta Microsoft Foundry**, kde Foundry spravuje běhové prostředí, relace, škálování, identitu a protokolové koncové body, zatímco logika agenta zůstává v LangGraph.

Toto je realizováno balíčkem `langchain_azure_ai.agents.hosting`, který vystavuje zkompilovaný LangGraph graf přes stejné protokoly, které používají hostovaní agenti Foundry.

**1. Nainstalujte hostingový addon:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Addon `hosting` instaluje knihovny Foundry protokolů: `azure-ai-agentserver-responses` (OpenAI-kompatibilní endpoint `/responses`) a `azure-ai-agentserver-invocations` (generický endpoint `/invocations`).

**2. Vyberte hostingový protokol:**

| Protokol | Hostitelská třída | Koncový bod | Používá se když |
|----------|-------------------|------------|------------------|
| **Responses** | `ResponsesHostServer` | `/responses` | Chcete OpenAI-kompatibilní chat, streamování, historii odpovědí a vlákno konverzací — doporučený výchozí režim pro konverzační agenty. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potřebujete vlastní JSON formát, endpoint ve stylu webhooku nebo ne-konverzační zpracování. |

Protože **Responses API je primární API pro vývoj agentního stylu ve Foundry**, začněte s `ResponsesHostServer` pro většinu agentů.

**3. Nakonfigurujte proměnné prostředí** (`az login` jako první, aby se mohl `DefaultAzureCredential` autentizovat):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Při spuštění agenta jako hostovaného agenta ve Foundry platforma automaticky injektuje `FOUNDRY_PROJECT_ENDPOINT`.

**4. Vystavte LangGraph agenta přes protokol Responses:**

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

Spusťte lokálně s `python main.py`, následně pošlete Responses požadavek na `http://localhost:8088/responses`.

**Klíčové chování:**

- **Konverzace**: Klienti pokračují v konverzaci předáváním `previous_response_id` nebo ID `conversation`. Pokud je váš graf zkompilován s LangGraph checkpointerem, Foundry uloží stav konverzace k tomuto checkpointu (v produkci používejte trvalý checkpointer; `MemorySaver` je vhodný pro lokální testování).
- **Lidský dohled**: Pokud váš graf používá LangGraph `interrupt()`, zobrazí `ResponsesHostServer` čekající přerušení jako položku Responses `function_call` / `mcp_approval_request` a klienti pokračují s odpovídajícím `function_call_output` / `mcp_approval_response`.
- **Nasazení do Foundry**: Použijte Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokálně, vyžaduje Docker), poté `azd provision` a `azd deploy`. Nasazení jako hostovaný agent vyžaduje roli **Foundry Project Manager**.

Spustitelná verze tohoto příkladu je v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pro kompletní průvodce (protokol Invocations, vlastní schémata požadavků a řešení problémů) viz [Hostování LangGraph agentů jako hostovaných agentů Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ukázky kódu 

Ukázky kódu pro Microsoft Agent Framework naleznete v tomto repozitáři ve souborech `xx-python-agent-framework` a `xx-dotnet-agent-framework`.

## Máte další otázky ohledně Microsoft Agent Framework?

Připojte se k [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), setkejte se s dalšími studenty, účastněte se konzultací a získejte odpovědi na své otázky týkající se AI Agentů.
## Předchozí lekce

[Paměť pro AI Agenty](../13-agent-memory/README.md)

## Další lekce

[Vytváření agentů pro využívání počítače (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->