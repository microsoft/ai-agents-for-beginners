[![Hogyan tervezzünk jó AI-ügynököket](../../../translated_images/hu/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Eszközhasználati tervezési minta

Az eszközök azért érdekesek, mert szélesebb képességeket tesznek lehetővé az AI-ügynökök számára. Ahelyett, hogy az ügynök csak korlátozott számú műveletet hajthatna végre, egy eszköz hozzáadásával már sokféle műveletet végezhet. Ebben a fejezetben az Eszközhasználati tervezési mintát tekintjük át, amely leírja, hogyan használhatnak az AI-ügynökök meghatározott eszközöket céljaik eléréséhez.

## Bevezetés

Ebben a leckében a következő kérdésekre keressük a választ:

- Mi az eszközhasználati tervezési minta?
- Milyen felhasználási esetekben alkalmazható?
- Melyek az elemei,/azaz a tervezési minta megvalósításához szükséges építőelemek?
- Milyen speciális szempontokat kell figyelembe venni, ha az Eszközhasználati tervezési mintával megbízható AI-ügynököket építünk?

## Tanulási célok

A lecke elvégzése után képes leszel a következőkre:

- Az Eszközhasználati tervezési minta és céljának meghatározása.
- Az Eszközhasználati tervezési minta alkalmazására alkalmas felhasználási esetek azonosítása.
- A tervezési minta megvalósításához szükséges kulcsfontosságú elemek megértése.
- A tervezési mintát használó AI-ügynökök megbízhatóságának biztosításához szükséges szempontok felismerése.

## Mi az Eszközhasználati tervezési minta?

Az **Eszközhasználati tervezési minta** arra összpontosít, hogy az LLM-ek külső eszközökkel léphessenek kapcsolatba meghatározott célok elérése érdekében. Az eszközök olyan kódok, amelyeket az ügynök műveletek végrehajtásához futtathat. Egy eszköz lehet egy egyszerű függvény, például egy számológép, vagy egy külső szolgáltatás API-hívása, például részvényárfolyam-lekérdezés vagy időjárás-előrejelzés. Az AI-ügynökök esetében az eszközöket úgy alakítják ki, hogy az ügynökök a **modell által generált függvényhívásokra**.

## Milyen felhasználási esetekben alkalmazható?

Az AI-ügynökök eszközöket használhatnak összetett feladatok elvégzésére, információk lekérésére vagy döntések meghozatalára. Az eszközhasználati tervezési mintát gyakran olyan esetekben alkalmazzák, amelyek külső rendszerekkel, például adatbázisokkal, webszolgáltatásokkal vagy kódértelmezőkkel való dinamikus interakciót igényelnek. Ez a képesség számos felhasználási esetben hasznos, többek között az alábbiakban:

- **Dinamikus információlekérés:** Az ügynökök külső API-kat vagy adatbázisokat kérdezhetnek le naprakész adatokért (például SQLite-adatbázis lekérdezése adatelemzéshez, részvényárfolyamok vagy időjárási adatok lekérése).
- **Kódfuttatás és -értelmezés:** Az ügynökök matematikai problémák megoldására, jelentések készítésére vagy szimulációk végrehajtására futtathatnak kódot vagy szkripteket.
- **Munkafolyamatok automatizálása:** Ismétlődő vagy több lépésből álló munkafolyamatok automatizálása olyan eszközök integrálásával, mint a feladatütemezők, az e-mail-szolgáltatások vagy az adatfolyamok.
- **Ügyféltámogatás:** Az ügynökök CRM-rendszerekkel, jegykezelő platformokkal vagy tudásbázisokkal léphetnek kapcsolatba a felhasználói kérdések megválaszolása érdekében.
- **Tartalomkészítés és -szerkesztés:** Az ügynökök olyan eszközöket használhatnak a tartalomkészítési feladatok támogatására, mint a nyelvhelyesség-ellenőrzők, a szövegösszefoglalók vagy a tartalombiztonság-értékelők.

## Melyek az elemek,/azaz az eszközhasználati tervezési minta megvalósításához szükséges építőelemek?

Ezek az építőelemek sokféle feladat végrehajtását teszik lehetővé az AI-ügynök számára. Tekintsük át az Eszközhasználati tervezési minta megvalósításához szükséges kulcsfontosságú elemeket:

- **Függvény-/és eszközsémák**: Az elérhető eszközök részletes meghatározásai, beleértve a függvény nevét, célját, a kötelező paramétereket és a várt kimeneteket. Ezek a sémák lehetővé teszik az LLM számára, hogy megértse, milyen eszközök állnak rendelkezésre, és hogyan állítson össze érvényes kéréseket.

- **Függvény-végrehajtási logika**: Meghatározza, hogy a felhasználó szándéka és a beszélgetés kontextusa alapján hogyan és mikor hívódnak meg az eszközök. Ez magában foglalhat tervezőmodulokat, útválasztási mechanizmusokat vagy az eszközhasználatot dinamikusan meghatározó feltételes folyamatokat.

- **Üzenetkezelő rendszer**: A felhasználói bemenetek, az LLM-válaszok, az eszközhívások és az eszközök kimenetei közötti társalgási folyamatot kezelő összetevők.

- **Eszközintegrációs keretrendszer**: Az ügynököt különféle eszközökhöz kapcsoló infrastruktúra, legyenek azok egyszerű függvények vagy összetett külső szolgáltatások.

- **Hibakezelés és -ellenőrzés**: Az eszközök végrehajtása során fellépő hibák kezelésére, a paraméterek ellenőrzésére és a váratlan válaszok kezelésére szolgáló mechanizmusok.

- **Állapotkezelés**: Nyomon követi a beszélgetés kontextusát, a korábbi eszközinterakciókat és a megőrzött adatokat, hogy biztosítsa a többfordulós interakciók következetességét.

Ezután tekintsük át a függvény-/és eszközhívást részletesebben.
 
### Függvény-/és eszközhívás

A függvényhívás az elsődleges módja annak, hogy a nagy nyelvi modellek (LLM-ek) eszközökkel lépjenek kapcsolatba. A „függvény” és az „eszköz” kifejezéseket gyakran felváltva használják, mivel a „függvények”, vagyis az (újrafelhasználható kódblokkok) azok az „eszközök”, amelyeket az ügynökök a feladatok elvégzésére használnak. Ahhoz, hogy egy függvény kódja meghívható legyen, az LLM-nek össze kell vetnie a felhasználó kérését a függvény leírásával. Ehhez az LLM-nek elküldik az összes elérhető függvény leírását tartalmazó sémát. Az LLM ezután kiválasztja a feladathoz legmegfelelőbb függvényt, majd visszaadja annak nevét és argumentumait. A kiválasztott függvény meghívódik, a válasza visszakerül az LLM-hez, amely az információ felhasználásával válaszol a felhasználó kérésére.

Az ügynökök függvényhívásának megvalósításához a fejlesztőknek a következőkre lesz szükségük:

1. Függvényhívást támogató LLM-modell
2. A függvények leírását tartalmazó séma
3. Az egyes leírt függvények kódja

Szemléltetésként nézzük meg, hogyan kérdezhetjük le egy városban az aktuális időt:

1. **Függvényhívást támogató LLM inicializálása:**

    Nem minden modell támogatja a függvényhívást, ezért fontos ellenőrizni, hogy az általad használt LLM támogatja-e.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> támogatja a függvényhívást. Kezdésként inicializálhatjuk az OpenAI-klienst az Azure OpenAI **Responses API-jával** (a stabil `/openai/v1/` végponton — nincs szükség `api_version` megadására). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Függvényséma létrehozása**:

    Ezután meghatározunk egy JSON-sémát, amely tartalmazza a függvény nevét, annak leírását, hogy mit végez, valamint a függvényparaméterek nevét és leírását.
    Ezután átadjuk ezt a sémát a korábban létrehozott kliensnek a felhasználó San Franciscó-i idő lekérésére irányuló kérésével együtt. Fontos megjegyezni, hogy egy **eszközhívás** az, ami visszatér, **nem** pedig a kérdésre adott végső válasz. Ahogy korábban említettük, az LLM visszaadja a feladathoz kiválasztott függvény nevét és a neki átadandó argumentumokat.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **A feladat elvégzéséhez szükséges függvénykód:**

    Most, hogy az LLM kiválasztotta a futtatandó függvényt, meg kell írni és végre kell hajtani a feladatot elvégző kódot.
    Pythonban megírhatjuk a kódot az aktuális idő lekéréséhez. A response_message értékének kinyeréséhez is meg kell írnunk a kódot, hogy megkapjuk a végeredményt.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

A függvényhívás központi szerepet játszik a legtöbb, ha nem az összes ügynöki eszközhasználati tervezési mintában, a nulláról történő megvalósítása azonban néha kihívást jelenthet.
Ahogy a [2. leckében](../../../02-explore-agentic-frameworks) tanultuk, az ügynöki keretrendszerek előre elkészített építőelemeket biztosítanak az eszközhasználat megvalósításához.
 
## Példák az eszközhasználatra ügynöki keretrendszerekkel

Íme néhány példa arra, hogyan valósítható meg az Eszközhasználati tervezési minta különböző ügynöki keretrendszerekkel:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> egy nyílt forráskódú AI-keretrendszer AI-ügynökök készítéséhez. Egyszerűsíti a függvényhívás használatát azáltal, hogy lehetővé teszi eszközök Python-függvényekként való meghatározását a `@tool` dekorátorral. A keretrendszer kezeli a modell és a kód közötti oda-vissza kommunikációt. Emellett előre elkészített eszközökhöz, például a File Search és a Code Interpreter eszközhöz is hozzáférést biztosít a `FoundryChatClient`.

A következő ábra a függvényhívás folyamatát szemlélteti a Microsoft Agent Framework használatával:

![függvényhívás](../../../translated_images/hu/functioncalling-diagram.a84006fc287f6014.webp)

A Microsoft Agent Frameworkben az eszközök dekorátorral ellátott függvényekként vannak meghatározva. A korábban bemutatott `get_current_time` függvényt eszközzé alakíthatjuk a `@tool` dekorátor használatával. A keretrendszer automatikusan szerializálja a függvényt és annak paramétereit, és létrehozza az LLM-nek elküldendő sémát.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Eszközök MCP-kiszolgálóról

Az eszközöknek nem kell a saját kódodban szereplő függvényeknek lenniük. A Model Context Protocolt ((MCP), amelyről a [11. leckében](../11-agentic-protocols/README.md)) tanulhatsz, megvalósító kiszolgáló a sémáikkal együtt teszi közzé az eszközeit, a keretrendszer pedig ugyanúgy be tudja tölteni őket, ahogyan egy dekorátorral ellátott függvényt szerializál. `MCPStreamableHTTPTool` HTTP-n keresztül csatlakozik egy ilyen kiszolgálóhoz, beolvassa az eszközsémákat, majd a helyi eszközök mellett felkínálja őket a modellnek.

Az alábbi példa a következő által üzemeltetett webes keresőkiszolgálót használja: <a href="https://keenable.ai" target="_blank">Keenable</a>. Fiók vagy API-kulcs nélkül is ingyenesen használható (a kérések IP-címenként sebességkorlátozás alá esnek), ezért csak a modellhez szükséges hitelesítő adatokra lesz szükséged. Mint minden távoli eszköz esetében, a modell által összeállított lekérdezések erre a kiszolgálóra kerülnek.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

A kiszolgáló két eszközt tesz közzé: `search_web_pages` és `fetch_page_content`. Ha egy kérdéshez naprakész információra van szükség, a modell meghívja a `search_web_pages`eszközt, megkapja a címeket, URL-eket és szövegrészleteket, majd ezek alapján írja meg a választ — ugyanúgy, ahogyan a `get_current_time` fenti példában.
  
### Microsoft Foundry Agent Service

[A Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) egy felügyelt szolgáltatás, nem pedig egy második ügynöki keretrendszer. Fontos, hogy hol fut az eszköz: a Foundry olyan üzemeltetett eszközöket futtat, mint a Code Interpreter, míg egy egyéni függvényhívást az alkalmazásodnak kell végrehajtania, majd visszaadnia az eredményt. A beszélgetés fordulók között is megőrizheti az előzményeket; a klasszikus szál-/futtatási API-ra nincs szükség.

Képzelj el egy értékesítési elemzőt a Contosónál. Egy helyi függvény lekérhetné az engedélyezett értékesítési adatokat. Ezután egy üzemeltetett eszköz elemezhetné ezeket az adatokat anélkül, hogy a modell által generált kód az elemző munkaállomásán futna.

![Az ügynökszolgáltatás működés közben](../../../translated_images/hu/agent-service-in-action.34fb465c9a84659e.webp)

Az alábbi példa szintetikus adatokkal szemlélteti az elemzési lépést. Közvetlenül a projekt Responses API-ját hívja meg, állandó ügynök létrehozása nélkül. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) használatához támogatott modell és régió szükséges, és külön konténerhasználati költséggel járhat. Ez **nem** szükséges a lecke jegyzetfüzetéhez.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Milyen speciális szempontokat kell figyelembe venni, ha az Eszközhasználati tervezési mintával megbízható AI-ügynököket építünk?

Az LLM-ek által dinamikusan generált SQL-lel kapcsolatos gyakori aggály a biztonság, különösen az SQL-injekció, illetve az olyan rosszindulatú műveletek kockázata, mint az adatbázis törlése vagy manipulálása. Bár ezek az aggályok jogosak, az adatbázis-hozzáférési engedélyek megfelelő beállításával hatékonyan mérsékelhetők. A legtöbb adatbázis esetében ez az adatbázis csak olvashatóként való beállítását jelenti. Az olyan adatbázis-szolgáltatásoknál, mint a PostgreSQL vagy az Azure SQL, az alkalmazásnak csak olvasási (SELECT) szerepkört kell kapnia.

Az alkalmazás biztonságos környezetben való futtatása tovább növeli a védelmet. Vállalati környezetben az adatokat jellemzően működési rendszerekből nyerik ki és alakítják át egy csak olvasható adatbázisba vagy adattárházba, amely felhasználóbarát sémával rendelkezik. Ez a megközelítés biztosítja az adatok biztonságát, a teljesítmény és az elérhetőség szempontjából való optimalizálását, valamint azt, hogy az alkalmazás hozzáférése korlátozott és csak olvasási legyen.

## Példakódok

Végezd el a [Foundry-jegyzetfüzet beállítását](../00-course-setup/README.md#verify-your-setup). A Python-jegyzetfüzet helyi eszközfüggvényeket használ; nincs szüksége távoli eszközkiszolgálóra vagy modell-API-kulcsra.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## További kérdéseid vannak az eszközhasználati tervezési mintákkal kapcsolatban?

Csatlakozz a [Microsoft Foundry Discord-közösséghez](https://discord.com/invite/ATgtXmAS5D) hogy más tanulókkal ismerkedj, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

## További források

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service-műhely</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer többügynökös műhely</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework áttekintése</a>

## Az ügynök gyors ellenőrzése (Választható)

Miután megtanultad, hogyan helyezhetők üzembe az ügynökök a [16. leckében](../16-deploying-scalable-agents/README.md), gyorsan ellenőrizheted a lecke `TravelToolAgent` (továbbra is meghívja-e az eszközeit, és válaszol-e) a [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). A futtatás módját lásd itt: [`tests/README.md`](../tests/README.md) .

## Előző lecke

[Az ügynöki tervezési minták megértése](../03-agentic-design-patterns/README.md)

## Következő lecke

[Ügynöki RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->