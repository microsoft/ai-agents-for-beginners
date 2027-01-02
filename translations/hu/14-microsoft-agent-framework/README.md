# A Microsoft Agent Framework felfedezése

![Agent Framework](../../../translated_images/hu/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Bevezetés

Ebben a leckében a következőkről lesz szó:

- A Microsoft Agent Framework megismerése: főbb funkciók és előnyök  
- A Microsoft Agent Framework alapfogalmainak megismerése
- Haladó MAF-minták: munkafolyamatok, middleware és memória

## Tanulási célok

A lecke elvégzése után tudni fogja, hogyan kell:

- éles környezetben használható MI-ügynököket készíteni a Microsoft Agent Framework használatával
- a Microsoft Agent Framework alapfunkcióit alkalmazni az ügynökalapú felhasználási esetekben
- haladó mintákat használni, többek között munkafolyamatokat, middleware-t és megfigyelhetőséget

## Kódminták 

A következőhöz tartozó kódminták: [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ebben a tárházban, a következő helyen találhatók: `xx-python-agent-framework` és `xx-dotnet-agent-framework` fájlok.

## A Microsoft Agent Framework megismerése

![A keretrendszer bemutatása](../../../translated_images/hu/framework-intro.077af16617cf130c.webp)

[A Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) a Microsoft egységes keretrendszere MI-ügynökök létrehozásához. Rugalmasságot biztosít az éles környezetekben és kutatási környezetekben egyaránt előforduló, sokféle ügynökalapú felhasználási eset megoldásához, többek között:

- **Szekvenciális ügynök-vezénylés** olyan esetekben, amikor lépésről lépésre végrehajtott munkafolyamatokra van szükség.
- **Párhuzamos vezénylés** olyan esetekben, amikor az ügynököknek egyszerre kell feladatokat végrehajtaniuk.
- **Csoportos csevegés vezénylése** olyan esetekben, amikor az ügynökök együttműködhetnek egy feladat megoldásán.
- **Feladatátadásos vezénylés** olyan esetekben, amikor az ügynökök átadják egymásnak a feladatot az alfeladatok elvégzése után.
- **Magnetikus vezénylés** olyan esetekben, amikor egy irányító ügynök létrehoz és módosít egy feladatlistát, valamint koordinálja az alügynököket a feladat végrehajtásához.

Az MI-ügynökök éles környezetbe helyezéséhez a MAF a következő funkciókat is tartalmazza:

- **Megfigyelhetőség** az OpenTelemetry használatával, amely lehetővé teszi az MI-ügynök minden műveletének nyomon követését, beleértve az eszközmeghívásokat, a vezénylési lépéseket, a következtetési folyamatokat és a teljesítmény Microsoft Foundry-irányítópultokon történő figyelését.
- **Biztonság** az ügynökök közvetlen Microsoft Foundry-környezetben való üzemeltetésével, amely biztonsági vezérlőket is tartalmaz, például szerepköralapú hozzáférést, a privát adatok kezelését és beépített tartalombiztonságot.
- **Hibatűrés** mivel az ügynökszálak és a munkafolyamatok szüneteltethetők, folytathatók és hibákból helyreállíthatók, ami hosszabb ideig futó folyamatokat tesz lehetővé.
- **Felügyelet** mivel támogatottak az olyan, emberi felügyeletet is tartalmazó munkafolyamatok, amelyekben a feladatok emberi jóváhagyást igénylőként vannak megjelölve.

A Microsoft Agent Framework emellett az együttműködési képességre is összpontosít az alábbiakkal:

- **Felhőfüggetlenség** – Az ügynökök tárolókban, helyszíni környezetben és több különböző felhőben is futtathatók.
- **Szolgáltatófüggetlenség** – Az ügynökök az Ön által előnyben részesített SDK-val hozhatók létre, beleértve az Azure OpenAI-t és az OpenAI-t.
- **Nyílt szabványok integrálása** – Az ügynökök olyan protokollokat használhatnak, mint az Agent-to-Agent(A2A) és a Model Context Protocol (MCP) más ügynökök és eszközök felderítésére és használatára.
- **Bővítmények és csatlakozók** – Kapcsolatok hozhatók létre adatokhoz és memóriaszolgáltatásokhoz, például a Microsoft Fabrichez, a SharePointhoz, a Pinecone-hoz és a Qdranthoz.

Nézzük meg, hogyan alkalmazhatók ezek a funkciók a Microsoft Agent Framework néhány alapfogalmánál.

Futtassa helyben a Microsoft Agent Framework-kódját, telepítse üzemeltetett ügynökként a Microsoft Foundryba, vagy csatlakoztassa egy Foundry promptügynökhöz. Promptügynök használatakor a Foundry végzi az ügynök vezénylését; üzemeltetett ügynök telepítésekor a kódja felel a vezénylésért, míg a Foundry kezeli az üzemeltetést. Tekintse át a következőt: [A Microsoft-ügynöktípusok rövid áttekintése a 2. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) hogy különválassza a keretrendszer kiválasztását a futtatási és üzemeltetési lehetőségektől.

## A Microsoft Agent Framework alapfogalmai

### Ügynökök

![Agent Framework](../../../translated_images/hu/agent-components.410a06daf87b4fef.webp)

**Ügynökök létrehozása**

Az ügynök létrehozásához meg kell adni a következtetési szolgáltatást (LLM-szolgáltató), egy
utasításkészletet, amelyet az MI-ügynöknek követnie kell, valamint egy hozzárendelt `name`.
Telepítse a kurzus függőségeit, és konfigurálja a Microsoft Foundry-projektjét
a [kurzus beállítási útmutatója](../00-course-setup/README.md) használatával, mielőtt futtatná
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

Önálló Azure OpenAI-végpont esetén tekintse meg a következőt: [A 2. lecke Azure OpenAI-mintája](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Az Agent Framework két OpenAI-klienst is tartalmaz. A kettő közötti különbség az, hogy melyik
API-t hívják meg:

• **`OpenAIChatClient`**: A Responses API-t használja, az újabb API-t, amelyet ez a kurzus az ügynökökhöz és az eszközökhöz alkalmaz.

• **`OpenAIChatCompletionClient`**: A Chat Completions API-t használja, a régebbi „üzenetek küldése, válaszüzenet fogadása” API-t, amelyet sok meglévő alkalmazás továbbra is használ.

Ebben a kurzusban mindkét kliens a Microsoft Foundry egyik modelltelepítéséhez csatlakozik. Adja át nekik a következőket:
nekik `azure_endpoint` és `credential`, a következők `AZURE_OPENAI_ENDPOINT` és
`AZURE_OPENAI_DEPLOYMENT` értékeinek használatával, a [kurzus beállítási útmutatójából:](../00-course-setup/README.md):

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

Ha nem tudja, melyiket válassza, válassza ezt: `OpenAIChatClient`. A `model` érték a Foundry-telepítés
neve, ezért az a
[Foundry-modell kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
követi, nem az OpenAI-ét.

OpenAI-kompatibilis Chat Completions-végpont esetén adja meg az alap URL-címet és a modellt.
Ez a [MiniMax](https://platform.minimaxi.com/) példa ezt is megköveteli: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Az A2A protokollt használó távoli ügynökökhöz tekintse meg a következőt: [A 11. lecke A2A-mintája](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ügynökök futtatása**

Használja a következőt `agent.run()` a teljes válasz lekéréséhez. Ha érkezésükkor szeretné megkapni a frissítéseket,
iteráljon a következőn: `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Az ügynök minden futtatásához megadhatók olyan beállítások is, amelyekkel testre szabhatók például az ügynök által használt `max_tokens` , az általa meghívható `tools` és akár maga az ügynökhöz használt `model` is.

Ez akkor hasznos, ha a felhasználó feladatának elvégzéséhez meghatározott modellekre vagy eszközökre van szükség.

**Eszközök**

Az eszközök az ügynök definiálásakor is megadhatók:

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

valamint az ügynök futtatásakor is:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Ügynökmenetek**

Használja a következőt `agent.create_session()` és ugyanazt a menetet adja át minden futtatásnak, hogy megőrizze a
beszélgetés állapotát a fordulók között. A menet nélküli futtatás nem oszt meg kontextust
egy későbbi futtatással.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Ezután szerializálhatja a menetet, hogy későbbi használatra elmentse:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Ügynök-middleware**

Az ügynökök eszközökkel és LLM-ekkel együttműködve hajtják végre a felhasználói feladatokat. Bizonyos esetekben szeretnénk közben műveleteket végrehajtani vagy nyomon követni ezeket az interakciókat. Az ügynök-middleware ezt a következők révén teszi lehetővé:

*Függvénymiddleware*

Ez a middleware lehetővé teszi, hogy műveletet hajtsunk végre az ügynök és az általa meghívandó függvény között/eszköz között. Ilyen lehet például, ha naplózni szeretnénk a függvényhívást.

Az alábbi kódban a `next` határozza meg, hogy a következő middleware vagy maga a függvény legyen-e meghívva.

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

*Csevegési middleware*

Ez a middleware lehetővé teszi, hogy műveletet hajtsunk végre vagy naplózzunk az ügynök és az LLM-nek küldött kérések között.

Ez olyan fontos információkat tartalmaz, mint a `messages` MI-szolgáltatásnak küldött adatok.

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

**Ügynökmemória**

Az [Ügynökmemória leckében](../13-agent-memory/README.md)láthatta, miért fontos a memória:
lehetővé teszi, hogy az ügynök emlékezzen arra, amit elmondott neki, így nem kell ismételnie magát.
A Microsoft Agent Framework három építőelemet biztosít a memóriához, és mindegyik
az előzőre épül. Nem kell egyszerre mind a hármat használnia. Kezdje a menetekkel, és
akkor adja hozzá a többit, ha az ügynökének szüksége van rájuk.

*Rövid távú memória menetekkel*

Egy **menet** egy beszélgetés előzményeit tárolja. Gondoljon rá úgy, mint egy jegyzetfüzetre, amelyet az ügynök
beszélgetés közben vezet. A menetekről már volt szó fentebb, az Ügynökmenetek című részben:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nincs szükség további beállításra. Az Agent Framework a menetben tárolja az üzeneteket
az Ön számára egy beépített **előzménykezelő** (összetevő segítségével, amely betölti és menti az üzeneteket,)
amelynek neve `InMemoryHistoryProvider`. Ez a jegyzetfüzet csak addig marad meg, amíg a program fut.

*Beszélgetés mentése későbbre*

Ha az alkalmazás újraindítása után folytatni szeretne egy beszélgetést, mentse el a menetet, majd töltse be újra.
`to_dict()` a menetet – az előzményekkel együtt – tárolható, egyszerű adattá alakítja, például JSON formátumban:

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

Az ügynök azért tud „Lisszabon” választ adni, mert a visszaállított menet továbbra is tartalmazza a korábbi
üzeneteket. Egy valódi alkalmazásban általában minden felhasználó menetét adatbázisban mentenék el,
nem pedig helyi fájlban.

*Hosszú távú memória kontextusszolgáltatókkal*

Előfordulhat, hogy egy ügynöknek különböző *beszélgetések* között is emlékeznie kell egy tényre, például egy
utazó kedvenc ülőhelyére. Ezt egy **kontextusszolgáltató** kezeli. Ez egy egyszerű osztály, amely két
horgot tartalmaz, amelyeket az Agent Framework minden futtatáskor meghív:

• **`before_run`**: A modell meghívása előtt fut le. Ezzel adhatja meg, mire kell az ügynöknek emlékeznie, például: „Ez az utazó az ablak melletti ülést részesíti előnyben.”

• **`after_run`**: A modell válasza után fut le. Segítségével felismerhetők a megőrzésre érdemes új tények.

Íme egy egyszerű szolgáltató, amely egyfajta preferenciát jegyez meg:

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

A használatához adja át a szolgáltatót a következőnek: `as_agent()` ugyanazzal a `client` példánnyal, amelyet a lecke
elején hozott létre:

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
ügynök mégis az ablak melletti ülést javasolja, mert a `before_run` hozzáadta a mentett preferenciát
az utasításaihoz. A menetek továbbra is ugyanúgy működnek: az Agent Framework automatikusan hozzáadja a
beépített előzménykezelőt, hacsak nem ad meg sajátot.

Ez a példa minden felhasználó preferenciáit memóriában tartja, ami tanuláshoz megfelelő.
Egy valódi alkalmazásban felhasználónként, adatbázisban tárolná őket. Az előre elkészített memóriaszolgáltatások
ugyanígy csatlakoztathatók. Például az opcionális `agent-framework-mem0` csomag (a kiadás előtti verziója
a szöveg írásának időpontjában) a következőt biztosítja: `Mem0ContextProvider`, amely a memóriákat a következőben tárolja:
[Mem0](../13-agent-memory/README.md#mem0).

**Ügynökök megfigyelhetősége**

A megfigyelhetőség fontos a megbízható és karbantartható ügynökalapú rendszerek létrehozásához. A MAF az OpenTelemetry integrációjával nyomkövetést és mérőszámokat biztosít a jobb megfigyelhetőség érdekében.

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

A MAF előre meghatározott lépésekből álló munkafolyamatokat kínál egy feladat elvégzéséhez; ezekben a lépésekben MI-ügynökök is használhatók összetevőként.

A munkafolyamatok különböző összetevőkből állnak, amelyek jobb vezérlésifolyamat-kezelést tesznek lehetővé. A munkafolyamatok emellett támogatják a **többügynökös vezénylést** és az **ellenőrzőpontok létrehozását** a munkafolyamat állapotának mentéséhez.

A munkafolyamat alapvető összetevői a következők:

**Végrehajtók**

A végrehajtók bemeneti üzeneteket fogadnak, elvégzik a rájuk osztott feladatokat, majd kimeneti üzenetet állítanak elő. Ezzel előreviszik a munkafolyamatot a nagyobb feladat elvégzése felé. A végrehatók lehetnek MI-ügynökök vagy egyéni logikák.

**Élek**

Az élek határozzák meg az üzenetek útját a munkafolyamatban. Ezek lehetnek:

*Közvetlen élek* – Egyszerű, egy-egyhez kapcsolat a végrehajtók között:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Feltételes élek* – Egy adott feltétel teljesülésekor aktiválódnak. Például, ha nincs szabad szobájuk a szállodáknak, egy végrehajtó más lehetőségeket javasolhat.

*Switch-case élek* – Meghatározott feltételek alapján különböző végrehajtókhoz irányítják az üzeneteket. Például ha egy utazó ügyfél kiemelt hozzáféréssel rendelkezik, a feladatait egy másik munkafolyamat kezelheti.

*Fan-out élek* – Egy üzenetet több címzettnek küldenek el.

*Fan-in élek* – Több végrehajtótól származó üzeneteket gyűjtenek össze, majd egy címzettnek küldenek el.

**Események**

Ellenőrizze a `event.type` minden egyes `WorkflowEvent` eseményt, hogy megtudja, mi történt:

- `started` – Megkezdődik a munkafolyamat végrehajtása
- `output` – A munkafolyamat kimenetet állít elő a következőben: `event.data`
- `failed` – A munkafolyamat hibával leáll
- `executor_invoked` – Egy végrehajtó megkezdi a feldolgozást
- `executor_completed` – Egy végrehajtó befejezi a feldolgozást
- `request_info` – Egy végrehajtó bemenetet kér. Használja a következőt: `event.request_id` a válasz elküldéséhez.

## Haladó MAF-minták

A fenti részek a Microsoft Agent Framework alapfogalmait mutatják be. Összetettebb ügynökök létrehozásakor érdemes megfontolnia a következő haladó mintákat:

- **Middleware-ek összeállítása**: Fűzzön láncba több middleware-kezelőt (naplózás, hitelesítés, sebességkorlátozás) a függvény- és csevegési middleware használatával, hogy pontosan szabályozhassa az ügynök viselkedését.
- **Munkafolyamatok ellenőrzőpontjai**: Használja a munkafolyamat-eseményeket és a szerializálást a hosszú ideig futó ügynökfolyamatok mentéséhez és folytatásához.
- **Dinamikus eszközválasztás**: Kombinálja az eszközleírásokon végzett RAG-ot a MAF eszközregisztrációjával, hogy lekérdezésenként csak a releváns eszközöket jelenítse meg.
- **Többügynökös feladatátadás**: Használja a munkafolyamat-éleket és a feltételes útválasztást a specializált ügynökök közötti feladatátadások vezényléséhez.

## LangChain üzemeltetése / LangGraph-ügynökök üzemeltetése a Microsoft Foundryban

A Microsoft Agent Framework **keretrendszerek között interoperábilis** — nem korlátozódik a MAF-fel írt ügynökökre. Ha már van **LangChain** vagy **LangGraph** használatával létrehozott ügynököd, futtathatod **Microsoft Foundry által hosztolt ügynökként**, így a Foundry kezeli a futtatókörnyezetet, a munkameneteket, a skálázást, az identitást és a protokollvégpontokat, miközben az ügynököd logikája a LangGraphban marad.

Ehhez a `langchain_azure_ai.agents.hosting` csomagot kell használni, amely egy lefordított LangGraph-gráfot tesz elérhetővé ugyanazokon a protokollokon keresztül, mint amelyeket a Foundry által hosztolt ügynökök használnak.

**1. Telepítsd a hosztolási kiegészítőt:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

A `hosting` kiegészítő telepíti a Foundry protokollkönyvtárait: a `azure-ai-agentserver-responses`-t (az OpenAI-kompatibilis `/responses` végpontot) és a `azure-ai-agentserver-invocations`-t (az általános `/invocations` végpontot).

**2. Válassz hosztolási protokollt:**

| Protokoll | Hosztosztály | Végpont | Mikor használd |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Ha OpenAI-kompatibilis csevegésre, adatfolyam-kezelésre, válaszelőzményekre és beszélgetés-szálkezelésre van szükséged — ez az ajánlott alapértelmezés társalgási ügynökök esetén. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ha egyéni JSON-struktúrára, webhook-stílusú végpontra vagy nem társalgási feldolgozásra van szükséged. |

Mivel a **Responses API az ügynökfejlesztés elsődleges API-ja a Foundryban**, a legtöbb ügynök esetén a `ResponsesHostServer` megoldással érdemes kezdeni.

**3. Állítsd be a környezeti változókat** (először a `az login`-t, hogy a `DefaultAzureCredential` hitelesíteni tudjon):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Amikor az ügynök később hosztolt ügynökként fut a Foundryban, a platform automatikusan beállítja a `FOUNDRY_PROJECT_ENDPOINT` értékét.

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

**Főbb működési jellemzők:**

- **Beszélgetések**: Az ügyfelek a `previous_response_id` vagy egy `conversation` azonosító megadásával folytathatnak egy beszélgetést. Ha a gráfod LangGraph-ellenőrzőpontozóval van lefordítva, a Foundry az ellenőrzőponthoz társítja a beszélgetés állapotát (éles környezetben használj tartós ellenőrzőpontozót; helyi teszteléshez a `MemorySaver` is megfelelő).
- **Ember bevonása a folyamatba**: Ha a gráfod a LangGraph `interrupt()` megoldását használja, a `ResponsesHostServer` a függőben lévő megszakítást Responses `function_call` / `mcp_approval_request` elemként jeleníti meg, az ügyfelek pedig egy megfelelő `function_call_output` / `mcp_approval_response` segítségével folytathatják a munkát.
- **Üzembe helyezés a Foundryban**: Ez a helyi `ResponsesHostServer` példa önmagában nem Foundry-üzembehelyezési sablon. Tényleges üzembe helyezéshez kövesd az aktuális [hosztolt ügynökökhöz készült rövid útmutatót](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), válaszd a LangChain/LangGraph útvonalat, és használd a karbantartott [Foundry hosztolt ügynök mintát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Az üzembe helyezéshez **Foundry Project Manager** szerepkörre és további projekt-előfeltételekre van szükség; az erőforrások létrehozása előtt tekintsd át a sablont.

Ennek a példának egy helyben futtatható változata a [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) fájlban található. A LangGraph hosztolásának teljes leírásáért, beleértve az Invocations protokollt, az egyéni kérési sémákat és a hibaelhárítást, lásd: [LangGraph-ügynökök hosztolása Foundry által hosztolt ügynökökként](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kódminták 

A Microsoft Agent Framework kódmintái ebben a tárolóban, a `xx-python-agent-framework` és `xx-dotnet-agent-framework` fájlok között találhatók.

## További kérdéseid vannak a Microsoft Agent Frameworkről?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ahol találkozhatsz más tanulókkal, részt vehetsz fogadóórákon, és választ kaphatsz a mesterséges intelligenciát használó ügynökökkel kapcsolatos kérdéseidre.
## Előző lecke

[Memória mesterséges intelligenciát használó ügynököknek](../13-agent-memory/README.md)

## Következő lecke

[Számítógép-használó ügynökök létrehozása (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->