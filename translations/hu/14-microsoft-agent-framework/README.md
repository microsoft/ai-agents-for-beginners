# A Microsoft Agent Framework felfedezése

![Agent Framework](../../../translated_images/hu/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Bevezetés

Ebben a leckében a következőket tekintjük át:

- A Microsoft Agent Framework megismerése: főbb funkciók és értékek  
- A Microsoft Agent Framework alapfogalmainak áttekintése
- Fejlett MAF-minták: munkafolyamatok, köztesréteg és memória

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan kell:

- éles környezetben használható AI-ügynököket készíteni a Microsoft Agent Framework segítségével
- alkalmazni a Microsoft Agent Framework alapvető funkcióit az ügynökalapú felhasználási esetekben
- használni a fejlett mintákat, többek között a munkafolyamatokat, a köztesréteget és a megfigyelhetőséget

## Kódminták 

A kódminták [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ehhez a tárházban találhatók meg, a következő helyen: `xx-python-agent-framework` és `xx-dotnet-agent-framework` fájlok.

## A Microsoft Agent Framework megismerése

![A keretrendszer bemutatása](../../../translated_images/hu/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) a Microsoft egységes keretrendszere AI-ügynökök készítéséhez. Rugalmasságával az éles környezetben és kutatási környezetben egyaránt előforduló, változatos ügynökalapú felhasználási esetek széles körét támogatja, például:

- **Szekvenciális ügynökvezénylés** olyan helyzetekben, ahol lépésről lépésre haladó munkafolyamatokra van szükség.
- **Párhuzamos vezénylés** olyan helyzetekben, ahol az ügynököknek egyszerre kell elvégezniük a feladatokat.
- **Csoportos csevegés vezénylése** olyan helyzetekben, ahol az ügynökök együttműködhetnek egy feladaton.
- **Átadásos vezénylés** olyan helyzetekben, ahol az ügynökök átadják egymásnak a feladatot az alfeladatok elvégzésekor.
- **Mágneses vezénylés** olyan helyzetekben, amikor egy vezető ügynök létrehozza és módosítja a feladatlistát, valamint koordinálja az alügynököket a feladat elvégzése érdekében.

Az éles környezetben használható AI-ügynökök biztosításához a MAF a következő funkciókat is tartalmazza:

- **Megfigyelhetőség** az OpenTelemetry használatával, amely lehetővé teszi az AI-ügynök minden műveletének – többek között az eszközhívásoknak, a vezénylési lépéseknek és a következtetési folyamatoknak – a nyomon követését, valamint a teljesítmény monitorozását a Microsoft Foundry irányítópultjain keresztül.
- **Biztonság** az ügynökök natív Microsoft Foundry-környezetben való üzemeltetésével, amely biztonsági vezérlőket is tartalmaz, például szerepköralapú hozzáférést, a privát adatok kezelését és beépített tartalombiztonságot.
- **Hibatűrő működés** mivel az ügynökszálak és munkafolyamatok szüneteltethetők, folytathatók és hibákból helyreállíthatók, ami hosszabb ideig futó folyamatokat tesz lehetővé.
- **Vezérlés** mivel támogatottak az emberi közreműködést igénylő munkafolyamatok, ahol a feladatok emberi jóváhagyást igénylőként jelölhetők meg.

A Microsoft Agent Framework emellett az együttműködési képességre is összpontosít, többek között az alábbiakkal:

- **Felhőfüggetlenség** – Az ügynökök konténerekben, helyszíni környezetben és több különböző felhőben is futtathatók.
- **Szolgáltatófüggetlenség** – Az ügynökök az általad előnyben részesített SDK-val hozhatók létre, többek között az Azure OpenAI és az OpenAI SDK-val.
- **Nyílt szabványok integrálása** – Az ügynökök olyan protokollokat használhatnak, mint az Agent-to-Agent(A2A) és a Model Context Protocol (MCP) más ügynökök és eszközök felderítésére és használatára.
- **Bővítmények és összekötők** – Kapcsolat létesíthető olyan adat- és memóriaszolgáltatásokkal, mint a Microsoft Fabric, a SharePoint, a Pinecone és a Qdrant.

Nézzük meg, hogyan alkalmazhatók ezek a funkciók a Microsoft Agent Framework néhány alapfogalmában.

Futtasd helyben a Microsoft Agent Framework kódodat, telepítsd üzemeltetett ügynökként a Microsoft Foundryba, vagy csatlakoztasd egy Foundry promptügynökhöz. Promptügynök használatakor a Foundry futtatja az ügynök vezénylését; üzemeltetett ügynök telepítésekor a kódod kezeli a vezénylést, míg a Foundry az üzemeltetést. Tekintsd át a következőt: [A Microsoft ügynöktípusai röviden, a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) hogy különválaszd a keretrendszer kiválasztását a futtatási és üzemeltetési lehetőségektől.

## A Microsoft Agent Framework alapfogalmai

### Ügynökök

![Agent Framework](../../../translated_images/hu/agent-components.410a06daf87b4fef.webp)

**Ügynökök létrehozása**

Az ügynök létrehozásához meg kell adni a következtetési szolgáltatást (LLM-szolgáltató), egy
követendő utasításkészletet az AI-ügynök számára, valamint hozzá kell rendelni egy `name`.
Telepítsd a kurzus függőségeit, és konfiguráld a Microsoft Foundry-projektedet
a [kurzus beállítási útmutatójának](../00-course-setup/README.md) használatával, mielőtt futtatnád
ezeket a példákat.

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

Önálló Azure OpenAI-végpont esetén lásd a [2. lecke Azure OpenAI-mintáját](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Az Agent Framework két OpenAI-ügyfelet is tartalmaz. A különbség közöttük az, hogy melyik
API-t hívják meg:

• **`OpenAIChatClient`**: A Responses API-t használja, az újabb API-t, amelyet ez a kurzus az ügynökökhöz és eszközökhöz használ.

• **`OpenAIChatCompletionClient`**: A Chat Completions API-t használja, a régebbi „üzenetküldés, válasz fogadása” API-t, amelyet sok meglévő alkalmazás még mindig használ.

Ebben a kurzusban mindkét ügyfél egy Microsoft Foundry-modelltelepítéshez csatlakozik. Add át
nekik `azure_endpoint` és `credential`értékét a következő használatával: `AZURE_OPENAI_ENDPOINT` és
`AZURE_OPENAI_DEPLOYMENT` a [kurzus beállítási útmutatójában](../00-course-setup/README.md):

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

Ha nem tudod, melyiket válaszd, válaszd ezt: `OpenAIChatClient`. Az `model` érték a Foundry-telepítés
neve, ezért a
[Foundry-modellkivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
követi az OpenAI ütemterve helyett.

OpenAI-kompatibilis Chat Completions-végpont esetén add meg az alap URL-címét és a modellt.
Ehhez a [MiniMax](https://platform.minimaxi.com/) példához is szükség van a következőre: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-protokollt használó távoli ügynökök esetén lásd a [11. lecke A2A-mintáját](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ügynökök futtatása**

Használd a következőt `agent.run()` a teljes válasz megkapásához. Ha érkezésükkor szeretnéd fogadni a frissítéseket,
iterálj a következőn: `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Az egyes ügynökfuttatásokhoz olyan beállítások is tartozhatnak, amelyekkel testre szabhatók például a következők: `max_tokens` az ügynök által használt `tools` , az ügynök által meghívható `model` , sőt maga az ügynök

is. Ez olyan esetekben hasznos, amikor egy felhasználói feladat elvégzéséhez meghatározott modellekre vagy eszközökre van szükség.

**Eszközök**

Az eszközök megadhatók az ügynök definiálásakor:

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

**Ügynökmenetek**

Használd a következőt `agent.create_session()` és add át ugyanazt a menetet minden futtatásnak, hogy megőrizd a
beszélgetés állapotát a fordulók között. A menet nélküli futtatás nem osztja meg a kontextust
egy későbbi futtatással.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Ezután szerializálhatod a menetet, hogy későbbi használatra eltárold:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Ügynökköztesréteg**

Az ügynökök eszközökkel és LLM-ekkel lépnek kapcsolatba a felhasználói feladatok elvégzéséhez. Bizonyos esetekben szeretnénk e műveletek közé ékelődve végrehajtani vagy nyomon követni dolgokat. Az ügynökköztesréteg ezt a következőkkel teszi lehetővé:

*Függvényköztesréteg*

Ez a köztesréteg lehetővé teszi, hogy műveletet hajtsunk végre az ügynök és az általa meghívandó függvény/eszköz között. Például akkor használható, ha naplózni szeretnénk a függvényhívást.

Az alábbi kódban `next` határozza meg, hogy a következő köztesréteg vagy maga a függvény legyen-e meghívva.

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

*Csevegési köztesréteg*

Ez a köztesréteg lehetővé teszi, hogy műveletet hajtsunk végre vagy naplózzunk az ügynök és az LLM-nek küldött kérések között.

Ez fontos információkat tartalmaz, például a `messages` AI-szolgáltatásnak küldött adatokat.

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

Az [Ügynökmemória című leckében](../13-agent-memory/README.md)láthattad, miért fontos a memória:
lehetővé teszi, hogy az ügynök emlékezzen arra, amit elmondtál neki, így nem kell ismételned magad.
A Microsoft Agent Framework három építőelemet kínál a memóriához, amelyek mindegyike
az előzőre épül. Nem kell egyszerre mindhárom. Kezdd a menetekkel, és
akkor add hozzá a többit, amikor az ügynöködnek szüksége van rájuk.

*Rövid távú memória menetekkel*

Egy **menet** egy beszélgetés előzményeit tárolja. Úgy képzelheted el, mint egy jegyzettömböt, amelyet az ügynök
beszélgetés közben vezet. A fenti Ügynökmenetek szakaszban már megismerkedtél a menetekkel:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nincs szükség további beállításra. Az Agent Framework a menetben tárolja az üzeneteket
egy beépített **előzmény-szolgáltató** (segítségével, amely betölti és menti az üzeneteket,)
ennek neve `InMemoryHistoryProvider`. Ez a jegyzettömb csak addig marad meg, amíg a program fut.

*Beszélgetés mentése későbbre*

Ha az alkalmazás újraindítása után folytatni szeretnél egy beszélgetést, mentsd el, majd töltsd be újra a menetet.
`to_dict()` a menetet – az előzményekkel együtt – tárolható egyszerű adatokká alakítja, amelyeket JSON-ként menthetsz:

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

Az ügynök azért tud „Lisszabon” választ adni, mert a visszaállított menet még mindig tartalmazza a korábbi
üzeneteket. Egy valódi alkalmazásban általában minden felhasználóhoz külön mentett menetet tárolnánk egy adatbázisban,
nem pedig helyi fájlban.

*Hosszú távú memória kontextusszolgáltatókkal*

Előfordulhat, hogy az ügynöknek egy tényt több *különböző* beszélgetésen át is meg kell jegyeznie, például egy
utazó kedvenc ülőhelyét. Ezt egy **kontextusszolgáltató** kezeli. Ez egy kis osztály, két
horoggal, amelyeket az Agent Framework minden futtatáskor meghív:

• **`before_run`**: A modell meghívása előtt fut le. Ezzel adhatod meg, mire emlékezzen az ügynök, például: „Ez az utazó az ablak melletti ülést részesíti előnyben.”

• **`after_run`**: A modell válasza után fut le. Ezzel azonosíthatod a megőrzésre érdemes új tényeket.

Íme egy egyszerű szolgáltató, amely egyféle preferenciát jegyez meg:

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

A használatához add át a szolgáltatót a következőnek: `as_agent()` ugyanazzal a `client` példánnyal, amelyet a lecke
elején hoztál létre:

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

A második futtatás új menetet indít, ezért nem látja az első beszélgetést. Az
ügynök mégis az ablak melletti ülést javasolja, mert a `before_run` hozzáadta az elmentett preferenciát
az utasításaihoz. A menetek továbbra is a megszokott módon működnek: az Agent Framework automatikusan hozzáadja a beépített előzményszolgáltatót,
hacsak nem adsz meg sajátot.

Ez a példa minden felhasználó preferenciáit memóriában tárolja, ami tanulási célokra megfelelő.
Egy valódi alkalmazásban felhasználónként mentenéd ezeket egy adatbázisba. A kész memóriaszolgáltatások ugyanígy csatlakoztathatók.
Például az opcionális `agent-framework-mem0` csomag (amely az írás idején előzetes kiadású volt,
a) szolgáltatást biztosítja `Mem0ContextProvider`, amely az emlékeket a következőben tárolja:
[Mem0](../13-agent-memory/README.md#mem0).

**Ügynökmegfigyelhetőség**

A megfigyelhetőség fontos a megbízható és karbantartható ügynökalapú rendszerek létrehozásához. A MAF az OpenTelemetry integrálásával biztosít nyomkövetést és mérőszámokat a jobb megfigyelhetőség érdekében.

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

A MAF előre meghatározott lépésekből álló munkafolyamatokat kínál egy feladat elvégzéséhez, és ezekbe a lépésekbe AI-ügynökök is beépíthetők.

A munkafolyamatok különböző összetevőkből állnak, amelyek jobb vezérlésifolyamat-szabályozást tesznek lehetővé. A munkafolyamatok emellett támogatják a **többügynökös vezénylést** és az **ellenőrzőpontok használatát** a munkafolyamat állapotának mentéséhez.

A munkafolyamatok alapvető összetevői:

**Végrehajtók**

A végrehajtók bemeneti üzeneteket fogadnak, elvégzik a hozzájuk rendelt feladatokat, majd kimeneti üzenetet állítanak elő. Ezzel előreviszik a munkafolyamatot a nagyobb feladat elvégzése felé. A végrehajtók lehetnek AI-ügynökök vagy egyéni logikák.

**Élek**

Az élek határozzák meg az üzenetek útját a munkafolyamatban. Ezek lehetnek:

*Közvetlen élek* – Egyszerű, egy az egyhez kapcsolat a végrehajtók között:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Feltételes élek* – Egy adott feltétel teljesülésekor aktiválódnak. Ha például a szállodai szobák nem elérhetők, egy végrehajtó más lehetőségeket javasolhat.

*Switch-case élek* – Meghatározott feltételek alapján különböző végrehajtókhoz irányítják az üzeneteket. Például ha egy utazó elsőbbségi hozzáféréssel rendelkezik, a feladatait egy másik munkafolyamat kezelheti.

*Szétosztó élek* – Egy üzenetet több célponthoz küldenek.

*Összegyűjtő élek* – Több végrehajtótól gyűjtenek össze üzeneteket, és egyetlen célponthoz továbbítják őket.

**Események**

A munkafolyamatok jobb megfigyelhetősége érdekében a MAF beépített eseményeket kínál a végrehajtás nyomon követéséhez, többek között:

- `WorkflowStartedEvent`  – Megkezdődik a munkafolyamat végrehajtása
- `WorkflowOutputEvent` – A munkafolyamat kimenetet állít elő
- `WorkflowErrorEvent` – A munkafolyamat hibába ütközik
- `ExecutorInvokeEvent`  – A végrehajtó megkezdi a feldolgozást
- `ExecutorCompleteEvent`  – A végrehajtó befejezi a feldolgozást
- `RequestInfoEvent` – Kérés érkezik

## Fejlett MAF-minták

A fenti szakaszok a Microsoft Agent Framework alapfogalmait mutatták be. Összetettebb ügynökök készítésekor érdemes megfontolni a következő fejlett mintákat:

- **Köztesrétegek összeállítása**: Több köztesréteg-kezelő láncba fűzése (naplózáshoz, hitelesítéshez és sebességkorlátozáshoz) függvény- és csevegési köztesrétegek használatával, az ügynök viselkedésének részletes szabályozásához.
- **Munkafolyamat-ellenőrzőpontok**: Munkafolyamat-események és szerializálás használata a hosszan futó ügynökfolyamatok mentéséhez és folytatásához.
- **Dinamikus eszközkiválasztás**: A MAF eszközregisztrációját az eszközleírásokon végzett RAG-gal kombinálva csak a lekérdezés szempontjából releváns eszközöket jelenítsd meg.
- **Többügynökös átadás**: Munkafolyamat-élek és feltételes útválasztás használata a specializált ügynökök közötti átadások vezényléséhez.

## LangChain-ügynökök üzemeltetése / LangGraph-ügynökök a Microsoft Foundryban

A Microsoft Agent Framework **keretrendszerek között együttműködő** — nem korlátozódsz a MAF-fel írt ügynökökre. Ha már létrehoztál egy ügynököt a következővel: **LangChain** vagy **LangGraph**, futtathatod **Microsoft Foundry által üzemeltetett ügynökként** így a Foundry kezeli helyetted a futtatókörnyezetet, a munkameneteket, a skálázást, az identitást és a protokollvégpontokat, miközben az ügynököd logikája a LangGraphban marad.

Ehhez a következő `langchain_azure_ai.agents.hosting` csomagot kell használni, amely ugyanazokon a protokollokon keresztül tesz elérhetővé egy lefordított LangGraph-gráfot, amelyeket a Foundry által üzemeltetett ügynökök is használnak.

**1. Telepítsd az üzemeltetési kiegészítőt:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

A `hosting` kiegészítő telepíti a Foundry protokollkönyvtárait: `azure-ai-agentserver-responses` (az OpenAI-kompatibilis `/responses` végpontot) és az általános `azure-ai-agentserver-invocations` (végpontot `/invocations` .).

**2. Válassz üzemeltetési protokollt:**

| Protokoll | Állomásosztály | Végpont | Mikor használd |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Ha OpenAI-kompatibilis csevegésre, adatfolyam-alapú válaszokra, válaszelőzményekre és beszélgetésszálak kezelésére van szükséged — ez a javasolt alapértelmezés a társalgási ügynökökhöz. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ha egyéni JSON-struktúrára, webhook jellegű végpontra vagy nem társalgási feldolgozásra van szükséged. |

Mivel a **Responses API az ügynökök fejlesztésének elsődleges API-ja a Foundryban**, kezdd ezzel: `ResponsesHostServer` a legtöbb ügynök esetében.

**3. Konfiguráld a környezeti változókat** (`az login` először, hogy a `DefaultAzureCredential` hitelesíteni tudja magát):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Amikor az ügynök később a Foundryban üzemeltetett ügynökként fut, a platform automatikusan átadja a `FOUNDRY_PROJECT_ENDPOINT` értéket.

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

Futtasd helyben a következővel: `python main.py`, majd küldj egy Responses-kérést a következőhöz: `http://localhost:8088/responses`.

**Fontos működési tudnivalók:**

- **Beszélgetések**: Az ügyfelek a következő átadásával folytathatják a beszélgetést: `previous_response_id` vagy egy `conversation` azonosítóval. Ha a gráfodat LangGraph-ellenőrzőpontkezelővel fordítod le, a Foundry a beszélgetés állapotát az ellenőrzőponthoz rendeli (éles környezetben használj tartós ellenőrzőpontkezelőt; a `MemorySaver` helyi teszteléshez megfelelő).
- **Ember a folyamatban**: Ha a gráfod LangGraphot használ, a `interrupt()`, `ResponsesHostServer` a függőben lévő megszakítást Responses `function_call` / `mcp_approval_request` elem formájában teszi elérhetővé, az ügyfelek pedig egy egyező `function_call_output` / `mcp_approval_response`.
- **Üzembe helyezés a Foundryban**: Ez a helyi `ResponsesHostServer` példa önmagában nem Foundry-üzembehelyezési sablon. Tényleges üzembe helyezéshez kövesd az aktuális [üzemeltetett ügynökök gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), válaszd a LangChain/LangGraph-útvonalat, és használd a karbantartott [Foundry által üzemeltetettügynök-mintát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Az üzembe helyezéshez szükség van a **Foundry Project Manager** szerepkörre és további projekt-előfeltételekre; az erőforrások létrehozása előtt tekintsd át a sablont.

A példa helyben futtatható változata itt található: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). A LangGraph üzemeltetésének teljes útmutatójáért — beleértve az Invocations protokollt, az egyéni kérési sémákat és a hibaelhárítást — lásd: [LangGraph-ügynökök üzemeltetése Foundry által üzemeltetett ügynökként](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kódminták 

A Microsoft Agent Framework kódmintái ebben a tárolóban találhatók a következő helyen: `xx-python-agent-framework` és `xx-dotnet-agent-framework` fájlok.

## További kérdéseid vannak a Microsoft Agent Frameworkről?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D) ahol találkozhatsz más tanulókkal, részt vehetsz fogadóórákon, és választ kaphatsz az AI-ügynökökkel kapcsolatos kérdéseidre.
## Előző lecke

[Memória AI-ügynökökhöz](../13-agent-memory/README.md)

## Következő lecke

[Számítógép-használó ügynökök létrehozása (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->