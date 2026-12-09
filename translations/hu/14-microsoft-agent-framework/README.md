# A Microsoft Agent Framework felfedezése

![Agent Framework](../../../translated_images/hu/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Bevezetés

Ebben a leckében a következőket vesszük át:

- A Microsoft Agent Framework megismerése: főbb funkciók és érték  
- A Microsoft Agent Framework alapfogalmainak felfedezése
- Haladó MAF-minták: munkafolyamatok, middleware és memória

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan:

- Hozz létre éles használatra kész AI-ügynököket a Microsoft Agent Framework használatával
- Alkalmazd a Microsoft Agent Framework alapvető funkcióit az agentalapú felhasználási eseteidre
- Használj haladó mintákat, többek között munkafolyamatokat, middleware-t és megfigyelhetőséget

## Kódminták 

A [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) kódmintái ebben a tárolóban, a `xx-python-agent-framework` és `xx-dotnet-agent-framework` fájlokban találhatók.

## A Microsoft Agent Framework megismerése

![A keretrendszer bemutatása](../../../translated_images/hu/framework-intro.077af16617cf130c.webp)

A [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) a Microsoft egységes keretrendszere AI-ügynökök létrehozásához. Rugalmasságot biztosít az éles és kutatási környezetekben egyaránt előforduló agentalapú felhasználási esetek széles körének kezeléséhez, többek között:

- **Szekvenciális ügynökvezénylés** olyan helyzetekben, ahol lépésről lépésre haladó munkafolyamatokra van szükség.
- **Párhuzamos vezénylés** olyan helyzetekben, ahol az ügynököknek egyidejűleg kell elvégezniük a feladatokat.
- **Csoportos csevegés vezénylése** olyan helyzetekben, ahol az ügynökök közösen dolgozhatnak egy feladaton.
- **Feladatátadásos vezénylés** olyan helyzetekben, ahol az ügynökök átadják egymásnak a feladatot, ahogy az alfeladatok elkészülnek.
- **Mágneses vezénylés** olyan helyzetekben, ahol egy vezető ügynök létrehozza és módosítja a feladatlistát, valamint koordinálja az alügynököket a feladat elvégzéséhez.

Az AI-ügynökök éles környezetben történő biztosításához a MAF a következő funkciókat is tartalmazza:

- **Megfigyelhetőség** az OpenTelemetry használatával, amely lehetővé teszi az AI-ügynök minden műveletének nyomon követését, beleértve az eszközök meghívását, a vezénylési lépéseket, a gondolatmeneteket és a teljesítmény figyelését a Microsoft Foundry irányítópultjain keresztül.
- **Biztonság** az ügynökök natív Microsoft Foundry-környezetben történő üzemeltetésével, amely olyan biztonsági vezérlőket foglal magában, mint a szerepköralapú hozzáférés, a privát adatok kezelése és a beépített tartalombiztonság.
- **Tartósság**, mivel az ügynökszálak és munkafolyamatok szüneteltethetők, folytathatók és helyreállíthatók a hibákból, ami hosszabb ideig futó folyamatokat tesz lehetővé.
- **Felügyelet**, mivel támogatottak azok a folyamatok, amelyekben egyes feladatok emberi jóváhagyást igénylőként vannak megjelölve.

A Microsoft Agent Framework az együttműködési képességre is összpontosít:

- **Felhőfüggetlenség** - Az ügynökök konténerekben, helyszíni környezetben és többféle felhőben is futtathatók.
- **Szolgáltatófüggetlenség** - Az ügynökök az általad előnyben részesített SDK-val hozhatók létre, többek között az Azure OpenAI és az OpenAI használatával
- **Nyílt szabványok integrálása** - Az ügynökök olyan protokollokat használhatnak, mint az Agent-to-Agent(A2A) és a Model Context Protocol (MCP), más ügynökök és eszközök felderítésére és használatára.
- **Bővítmények és csatlakozók** - Kapcsolatok létesíthetők olyan adat- és memóriaszolgáltatásokhoz, mint a Microsoft Fabric, a SharePoint, a Pinecone és a Qdrant.

Nézzük meg, hogyan alkalmazhatók ezek a funkciók a Microsoft Agent Framework néhány alapvető fogalmára.

Futtasd a Microsoft Agent Framework-kódodat helyben, telepítsd a Microsoft Foundryba üzemeltetett ügynökként, vagy csatlakoztasd egy Foundry-utasításügynökhöz. Utasításügynök használatakor a Foundry futtatja az ügynök vezénylését; üzemeltetett ügynök telepítésekor a kódod felel a vezénylésért, a Foundry pedig az üzemeltetést kezeli. Tekintsd át a [Microsoft-ügynöktípusok áttekintését a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), hogy különválaszd a keretrendszer kiválasztását a futtatókörnyezeti és üzemeltetési lehetőségektől.

## A Microsoft Agent Framework alapfogalmai

### Ügynökök

![Agent Framework](../../../translated_images/hu/agent-components.410a06daf87b4fef.webp)

**Ügynökök létrehozása**

Az ügynök létrehozásához meg kell határozni a következtetési szolgáltatást (LLM-szolgáltatót), az AI-ügynök számára követendő
utasítások készletét és egy hozzárendelt `name` értéket.
A példák futtatása előtt telepítsd a kurzus függőségeit, és konfiguráld a Microsoft Foundry-projektedet
a [kurzus beállítási útmutatója](../00-course-setup/README.md) alapján.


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

Önálló Azure OpenAI-végponthoz lásd a [2. lecke Azure OpenAI-mintáját](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ha OpenAI-t is használsz, állítsd be a `OPENAI_API_KEY` változót a környezetedben. A `OpenAIChatClient`
a Responses API-t, a `OpenAIChatCompletionClient` pedig a Chat Completions API-t használja.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-kompatibilis Chat Completions-végponthoz add meg az alap-URL-t és a modellt.
Ehhez a [MiniMax](https://platform.minimaxi.com/)-példához a `MINIMAX_API_KEY` is szükséges.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Az A2A-protokollt használó távoli ügynökökről lásd a [11. lecke A2A-mintáját](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ügynökök futtatása**

Teljes válaszhoz használd a `agent.run()` elemet. A beérkezésük sorrendjében történő frissítések fogadásához
iterálj a `agent.run(..., stream=True)` elemein.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Minden ügynökfuttatáshoz testre szabhatók az olyan paraméterek is, mint az ügynök által használt `max_tokens`, az általa meghívható `tools`, sőt még maga az ügynökhöz használt `model` is.

Ez akkor hasznos, ha egy felhasználó feladatának elvégzéséhez meghatározott modellekre vagy eszközökre van szükség.

**Eszközök**

Az eszközök meghatározhatók az ügynök definiálásakor:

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

és az ügynök futtatásakor is:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Ügynökmunkamenetek**

Használd a `agent.create_session()` elemet, és add át ugyanazt a munkamenetet minden futtatásnak, hogy a
beszélgetés állapota megmaradjon a fordulók között. A munkamenet nélküli futtatás nem oszt meg kontextust
egy későbbi futtatással.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Ezután szerializálhatod a munkamenetet, hogy későbbi használatra eltárold:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Ügynök-middleware**

Az ügynökök eszközökkel és LLM-ekkel lépnek kapcsolatba a felhasználói feladatok elvégzéséhez. Bizonyos helyzetekben a köztük zajló interakciók során műveleteket szeretnénk végrehajtani vagy nyomon követni. Az ügynök-middleware ezt teszi lehetővé a következőkkel:

*Függvény-middleware*

Ez a middleware lehetővé teszi, hogy műveletet hajtsunk végre az ügynök és az általa meghívandó függvény/eszköz között. Ilyen például, ha naplózni szeretnénk a függvényhívást.

Az alábbi kódban a `next` határozza meg, hogy a következő middleware-t vagy magát a függvényt kell-e meghívni.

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

*Csevegési middleware*

Ez a middleware lehetővé teszi, hogy műveletet hajtsunk végre vagy naplózzunk az ügynök és az LLM-nek küldött kérések között.

Fontos információkat tartalmaz, például az AI-szolgáltatásnak küldött `messages` értékeket.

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

**Ügynökmemória**

Ahogy a `Agentic Memory` leckében is szó volt róla, a memória fontos szerepet játszik abban, hogy az ügynök különböző kontextusokban is működhessen. A MAF többféle memóriatípust kínál:

*Memóriaalapú tárolás*

Ez az alkalmazás futása során a munkamenetekben tárolt memória.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Tartós üzenetek*

Ez a memória a különböző munkamenetek beszélgetési előzményeinek tárolására szolgál. A `chat_message_store_factory` használatával határozható meg:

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

*Dinamikus memória*

Ez a memória az ügynökök futtatása előtt kerül a kontextusba. Az ilyen memóriák külső szolgáltatásokban, például a mem0-ban is tárolhatók:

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

**Ügynökök megfigyelhetősége**

A megfigyelhetőség fontos a megbízható és könnyen karbantartható agentalapú rendszerek létrehozásához. A MAF az OpenTelemetryvel integrálva biztosít nyomkövetést és metrikákat a jobb megfigyelhetőség érdekében.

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

### Munkafolyamatok

A MAF előre meghatározott lépésekből álló munkafolyamatokat kínál egy feladat elvégzéséhez, amelyekben az AI-ügynökök e lépések összetevőiként szerepelnek.

A munkafolyamatok különböző összetevőkből épülnek fel, amelyek jobb vezérlést tesznek lehetővé. A munkafolyamatok emellett **többügynökös vezénylést** és **ellenőrzőpontok használatát** is lehetővé teszik a munkafolyamat állapotának mentéséhez.

A munkafolyamat alapvető összetevői:

**Végrehajtók**

A végrehajtók bemeneti üzeneteket fogadnak, elvégzik a rájuk bízott feladatokat, majd kimeneti üzenetet állítanak elő. Ezzel továbbviszik a munkafolyamatot a nagyobb feladat elvégzése felé. A végrehajtók lehetnek AI-ügynökök vagy egyéni logikák.

**Élek**

Az élek a munkafolyamaton belüli üzenetáramlás meghatározására szolgálnak. Ezek lehetnek:

*Közvetlen élek* - Egyszerű, egy-egyhez típusú kapcsolatok a végrehajtók között:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Feltételes élek* - Egy adott feltétel teljesülésekor aktiválódnak. Például, ha a szállodai szobák nem elérhetők, egy végrehajtó más lehetőségeket javasolhat.

*Switch-case élek* - Meghatározott feltételek alapján különböző végrehajtókhoz irányítják az üzeneteket. Például, ha egy utazási ügyfél kiemelt hozzáféréssel rendelkezik, a feladatait egy másik munkafolyamat kezelheti.

*Szétosztó élek* - Egy üzenetet több célponthoz küldenek.

*Összegyűjtő élek* - Különböző végrehajtóktól több üzenetet gyűjtenek össze, majd egyetlen célponthoz küldik őket.

**Események**

A munkafolyamatok jobb megfigyelhetősége érdekében a MAF beépített végrehajtási eseményeket kínál, többek között:

- `WorkflowStartedEvent`  - Megkezdődik a munkafolyamat végrehajtása
- `WorkflowOutputEvent` - A munkafolyamat kimenetet állít elő
- `WorkflowErrorEvent` - A munkafolyamat hibába ütközik
- `ExecutorInvokeEvent`  - A végrehajtó megkezdi a feldolgozást
- `ExecutorCompleteEvent`  -  A végrehajtó befejezi a feldolgozást
- `RequestInfoEvent` - Kérés érkezik

## Haladó MAF-minták

A fenti részek a Microsoft Agent Framework alapfogalmait mutatják be. Összetettebb ügynökök építésekor érdemes figyelembe venni a következő haladó mintákat:

- **Middleware-összeállítás**: Fűzz össze több middleware-kezelőt (naplózás, hitelesítés, sebességkorlátozás) függvény- és csevegési middleware használatával, hogy pontosan szabályozhasd az ügynök viselkedését.
- **Munkafolyamatok ellenőrzőpontjai**: Használj munkafolyamat-eseményeket és szerializálást a hosszú ideig futó ügynökfolyamatok mentéséhez és folytatásához.
- **Dinamikus eszközválasztás**: Kombináld az eszközleírásokon végzett RAG-ot a MAF eszközregisztrációjával, hogy minden lekérdezéshez csak a releváns eszközöket jelenítsd meg.
- **Többügynökös feladatátadás**: Használj munkafolyamat-éleket és feltételes útválasztást a specializált ügynökök közötti feladatátadások vezényléséhez.

## LangChain / LangGraph-ügynökök üzemeltetése a Microsoft Foundryban

A Microsoft Agent Framework **keretrendszer-szinten együttműködő** — nem vagy csak a MAF-fal írt ügynökökre korlátozva. Ha már van **LangChainnel** vagy **LangGraphfal** létrehozott ügynököd, **Microsoft Foundry által üzemeltetett ügynökként** futtathatod, így a Foundry kezeli helyetted a futtatókörnyezetet, a munkameneteket, a skálázást, az identitást és a protokollvégpontokat, miközben az ügynök logikája továbbra is LangGraphban marad.

Ehhez a `langchain_azure_ai.agents.hosting` csomagot kell használni, amely egy lefordított LangGraph-gráfot tesz elérhetővé a Foundry által üzemeltetett ügynökök által használt protokollokon keresztül.

**1. Telepítsd az üzemeltetési kiegészítőt:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

A `hosting` kiegészítő telepíti a Foundry protokollkönyvtárait: a `azure-ai-agentserver-responses` könyvtárat (az OpenAI-kompatibilis `/responses` végponthoz) és a `azure-ai-agentserver-invocations` könyvtárat (az általános `/invocations` végponthoz).

**2. Válassz üzemeltetési protokollt:**

| Protokoll | Üzemeltető osztály | Végpont | Mikor használd |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Ha OpenAI-kompatibilis csevegésre, adatfolyam-kezelésre, válaszelőzményekre és beszélgetési szálakra van szükséged — ez az ajánlott alapértelmezés beszélgető ügynökök esetén. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ha egyéni JSON-struktúrára, webhook jellegű végpontra vagy nem beszélgetésalapú feldolgozásra van szükséged. |

Mivel a **Responses API a Foundryban az ügynökalapú fejlesztés elsődleges API-ja**, a legtöbb ügynök esetén kezdd a `ResponsesHostServer` elemmel.

**3. Konfiguráld a környezeti változókat** (először a `az login` értékét, hogy a `DefaultAzureCredential` hitelesíteni tudjon):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Amikor az ügynök később üzemeltetett ügynökként fut a Foundryban, a platform automatikusan beállítja a `FOUNDRY_PROJECT_ENDPOINT` változót.

**4. Tegyél elérhetővé egy LangGraph-ügynököt a Responses protokollon keresztül:**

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

Futtasd helyben a `python main.py` paranccsal, majd küldj egy Responses-kérést a `http://localhost:8088/responses` címre.

**Fontos viselkedések:**

- **Beszélgetések**: Az ügyfelek a `previous_response_id` vagy egy `conversation` azonosító átadásával folytathatják a beszélgetést. Ha a gráf LangGraph-ellenőrzőpontozóval van lefordítva, a Foundry az ellenőrzőponthoz rendeli a beszélgetés állapotát (éles környezetben használj tartós ellenőrzőpontozót; a `MemorySaver` megfelelő a helyi teszteléshez).
- **Ember bevonása a folyamatba**: Ha a gráfod LangGraph `interrupt()` elemet használ, a `ResponsesHostServer` függőben lévő megszakításként jeleníti meg a Responses `function_call` / `mcp_approval_request` elemet, az ügyfelek pedig a megfelelő `function_call_output` / `mcp_approval_response` elemmel folytathatják.
- **Telepítés a Foundryba**: Ez a helyi `ResponsesHostServer` példa önmagában nem Foundry-telepítési sablon. Valódi telepítéshez kövesd az aktuális [üzemeltetett ügynökök gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), válaszd ki a LangChain/LangGraph útvonalat, és használd a karbantartott [Foundry üzemeltetett ügynökmintát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A telepítéshez **Foundry Project Manager** szerepkör és további projekt-előfeltételek szükségesek; az erőforrások létrehozása előtt tekintsd át a sablont.

Ennek a példának egy futtatható helyi változata a [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) fájlban található. A LangGraph Foundry által üzemeltetett agentként való futtatásának teljes útmutatójáért, beleértve az Invocations protokollt, az egyéni kérés-sémákat és a hibaelhárítást, lásd: [LangGraph-agentek üzemeltetése Foundry által üzemeltetett agentként](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kódminták 

A Microsoft Agent Framework kódmintái ebben a tárházban, a `xx-python-agent-framework` és a `xx-dotnet-agent-framework` fájlokban találhatók.

## További kérdései vannak a Microsoft Agent Frameworkről?

Csatlakozzon a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) közösséghez, ahol megismerkedhet más tanulókkal, részt vehet fogadóórákon, és választ kaphat az AI-agentekkel kapcsolatos kérdéseire.
## Előző lecke

[Memória AI-agentek számára](../13-agent-memory/README.md)

## Következő lecke

[Számítógép-használó agentek készítése (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->