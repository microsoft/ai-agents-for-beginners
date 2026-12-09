[![Hogyan tervezzünk jó AI-ügynököket](../../../translated_images/hu/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Eszközhasználati tervezési minta

Az eszközök azért érdekesek, mert szélesebb képességekkel ruházzák fel az AI-ügynököket. Ahelyett, hogy az ügynök csak korlátozott számú műveletet végezhetne, egy eszköz hozzáadásával már sokféle műveletet hajthat végre. Ebben a fejezetben az eszközhasználati tervezési mintát tekintjük át, amely bemutatja, hogyan használhatnak az AI-ügynökök konkrét eszközöket céljaik eléréséhez.

## Bevezetés

Ebben a leckében a következő kérdésekre keressük a választ:

- Mi az eszközhasználati tervezési minta?
- Milyen felhasználási esetekben alkalmazható?
- Melyek azok az elemek/építőelemek, amelyek a tervezési minta megvalósításához szükségesek?
- Milyen különleges szempontokat kell figyelembe venni, ha az eszközhasználati tervezési mintával megbízható AI-ügynököket építünk?

## Tanulási célok

A lecke elvégzése után képes leszel a következőkre:

- Az eszközhasználati tervezési minta és céljának meghatározása.
- Az eszközhasználati tervezési mintához megfelelő felhasználási esetek felismerése.
- A tervezési minta megvalósításához szükséges kulcsfontosságú elemek megértése.
- Az e tervezési mintát használó AI-ügynökök megbízhatóságának biztosításához szükséges szempontok felismerése.

## Mi az eszközhasználati tervezési minta?

Az **eszközhasználati tervezési minta** arra összpontosít, hogy az LLM-ek külső eszközökkel léphessenek kapcsolatba konkrét célok elérése érdekében. Az eszközök olyan kódok, amelyeket egy ügynök műveletek végrehajtására futtathat. Egy eszköz lehet egyszerű függvény, például egy számológép, vagy egy harmadik féltől származó szolgáltatás API-hívása, például részvényárfolyam-lekérdezés vagy időjárás-előrejelzés. Az AI-ügynökök esetében az eszközöket úgy tervezik, hogy az ügynökök a következőkre válaszul futtassák őket: **a modell által generált függvényhívások**.

## Milyen felhasználási esetekben alkalmazható?

Az AI-ügynökök eszközök segítségével összetett feladatokat végezhetnek el, információt kérhetnek le vagy döntéseket hozhatnak. Az eszközhasználati tervezési mintát gyakran olyan helyzetekben alkalmazzák, amelyek külső rendszerekkel – például adatbázisokkal, webszolgáltatásokkal vagy kódértelmezőkkel – való dinamikus interakciót igényelnek. Ez a képesség számos különféle felhasználási esetben hasznos, többek között az alábbiakban:

- **Dinamikus információlekérés:** Az ügynökök külső API-k vagy adatbázisok lekérdezésével naprakész adatokat kérhetnek le (például egy SQLite-adatbázis lekérdezése adatelemzéshez, részvényárfolyamok vagy időjárási adatok lekérése).
- **Kódfuttatás és -értelmezés:** Az ügynökök kódot vagy szkripteket futtathatnak matematikai problémák megoldásához, jelentések készítéséhez vagy szimulációk végrehajtásához.
- **Munkafolyamatok automatizálása:** Ismétlődő vagy több lépésből álló munkafolyamatok automatizálása olyan eszközök integrálásával, mint a feladatütemezők, az e-mail-szolgáltatások vagy az adatfolyamatok.
- **Ügyfélszolgálat:** Az ügynökök CRM-rendszerekkel, jegykezelő platformokkal vagy tudásbázisokkal léphetnek kapcsolatba a felhasználói kérdések megválaszolásához.
- **Tartalomkészítés és -szerkesztés:** Az ügynökök nyelvhelyesség-ellenőrzőkhöz, szövegösszefoglalókhoz vagy tartalombiztonság-értékelőkhöz hasonló eszközökkel segíthetik a tartalomkészítési feladatokat.

## Melyek azok az elemek/építőelemek, amelyek az eszközhasználati tervezési minta megvalósításához szükségesek?

Ezek az építőelemek teszik lehetővé, hogy az AI-ügynök számos különféle feladatot hajtson végre. Tekintsük át az eszközhasználati tervezési minta megvalósításához szükséges kulcsfontosságú elemeket:

- **Függvény-/és eszközsémák**: Az elérhető eszközök részletes leírásai, beleértve a függvény nevét, célját, kötelező paramétereit és várt kimeneteit. Ezek a sémák segítenek az LLM-nek megérteni, milyen eszközök állnak rendelkezésre, és hogyan kell érvényes kéréseket összeállítani.

- **Függvényfuttatási logika**: Meghatározza, hogyan és mikor hívódnak meg az eszközök a felhasználó szándéka és a beszélgetés kontextusa alapján. Ide tartozhatnak a tervezőmodulok, az útválasztási mechanizmusok vagy az eszközhasználatot dinamikusan meghatározó feltételes folyamatok.

- **Üzenetkezelő rendszer**: A felhasználói bemenetek, az LLM válaszai, az eszközhívások és az eszközök kimenetei közötti párbeszédet kezelő komponensek.

- **Eszközintegrációs keretrendszer**: Az infrastruktúra, amely összekapcsolja az ügynököt a különféle eszközökkel, legyenek azok egyszerű függvények vagy összetett külső szolgáltatások.

- **Hibakezelés és -érvényesítés**: Az eszközfuttatási hibák kezelésére, a paraméterek érvényesítésére és a váratlan válaszok kezelésére szolgáló mechanizmusok.

- **Állapotkezelés**: Nyomon követi a beszélgetés kontextusát, a korábbi eszközinterakciókat és a megőrzött adatokat, így többfordulós interakciók során is biztosítja a következetességet.

Ezután tekintsük át a függvény-/és eszközhívást részletesebben.
 
### Függvény-/és eszközhívás

A függvényhívás az elsődleges módja annak, hogy a nagy nyelvi modelleket ((LLM-eket)) eszközökkel való interakcióra tegyük képessé. Gyakran felváltva használják a „függvény” és az „eszköz” kifejezést, mert a „függvények” (újrafelhasználható kódblokkok,) amelyeket az ügynökök feladatok végrehajtására használnak. Ahhoz, hogy egy függvény kódja lefusson, az LLM-nek össze kell vetnie a felhasználó kérését a függvény leírásával. Ehhez az LLM megkapja az összes elérhető függvény leírását tartalmazó sémát. Az LLM ezután kiválasztja a feladathoz legmegfelelőbb függvényt, és visszaadja annak nevét és argumentumait. A kiválasztott függvény lefut, a válasza visszakerül az LLM-hez, amely ezt az információt felhasználva válaszol a felhasználó kérésére.

A függvényhívás ügynökökben való megvalósításához a fejlesztőknek a következőkre lesz szükségük:

1. egy függvényhívást támogató LLM-modellre
2. a függvények leírását tartalmazó sémára
3. az egyes leírt függvények kódjára

Szemléltetésképpen nézzük meg, hogyan kérdezhetjük le egy város pontos idejét:

1. **Inicializálj egy függvényhívást támogató LLM-et:**

    Nem minden modell támogatja a függvényhívást, ezért fontos ellenőrizni, hogy az általad használt LLM képes-e erre.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Az Azure OpenAI</a> támogatja a függvényhívást. Kezdésként inicializáljuk az OpenAI-klienst az Azure OpenAI **Responses API-jához** (a stabil `/openai/v1/` végponton – nincs szükség `api_version` megadására). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Hozz létre egy függvénysémát**:

    Ezután meghatározunk egy JSON-sémát, amely tartalmazza a függvény nevét, a függvény működésének leírását, valamint a függvény paramétereinek nevét és leírását.
    Ezután átadjuk ezt a sémát a korábban létrehozott kliensnek, a felhasználó San Franciscó-i pontos időre vonatkozó kérésével együtt. Fontos megjegyezni, hogy a visszakapott eredmény egy **eszközhívás,** és **nem** a kérdésre adott végső válasz. Ahogy korábban említettük, az LLM visszaadja a feladathoz kiválasztott függvény nevét és a neki átadandó argumentumokat.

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
  
1. **A feladat végrehajtásához szükséges függvénykód:**

    Miután az LLM kiválasztotta a futtatandó függvényt, meg kell valósítani és végre kell hajtani a feladatot elvégző kódot.
    Pythonban megírhatjuk a kódot az aktuális idő lekéréséhez. A response_message értékből ki kell nyernünk a nevet és az argumentumokat is, hogy megkapjuk a végeredményt.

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

A függvényhívás a legtöbb, ha nem az összes ügynöki eszközhasználati tervezés központi eleme, de a nulláról történő megvalósítása néha kihívást jelenthet.
Ahogy a [2. leckében](../../../02-explore-agentic-frameworks) megtanultuk, az ügynöki keretrendszerek előre elkészített építőelemeket biztosítanak az eszközhasználat megvalósításához.
 
## Példák az eszközhasználatra ügynöki keretrendszerekkel

Íme néhány példa arra, hogyan valósítható meg az eszközhasználati tervezési minta különböző ügynöki keretrendszerekkel:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> egy nyílt forráskódú AI-keretrendszer AI-ügynökök építéséhez. Egyszerűbbé teszi a függvényhívás használatát: a Python-függvényeket a `@tool` dekorátorral eszközként határozhatod meg. A keretrendszer kezeli a modell és a kód közötti oda-vissza kommunikációt. Emellett hozzáférést biztosít előre elkészített eszközökhöz, például a File Searchhöz és a Code Interpreterhez, a `FoundryChatClient`.

A következő ábra a függvényhívás folyamatát szemlélteti a Microsoft Agent Framework használatával:

![függvényhívás](../../../translated_images/hu/functioncalling-diagram.a84006fc287f6014.webp)

A Microsoft Agent Frameworkben az eszközöket dekorátorral ellátott függvényekként definiáljuk. A korábban bemutatott `get_current_time` függvényt eszközzé alakíthatjuk a `@tool` dekorátor használatával. A keretrendszer automatikusan szerializálja a függvényt és a paramétereit, és létrehozza az LLM-nek elküldendő sémát.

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

Az eszközöknek nem kell a saját kódodban definiált függvényeknek lenniük. A Model Context Protocolt ((MCP-t, amelyről a [11. leckében](../11-agentic-protocols/README.md)) lesz szó) támogató kiszolgáló közzéteszi eszközeit a hozzájuk tartozó sémákkal együtt, a keretrendszer pedig ugyanúgy betöltheti őket, mint a dekorátorral ellátott függvényeket. `MCPStreamableHTTPTool` HTTP-n keresztül csatlakozik egy ilyen kiszolgálóhoz, beolvassa az eszközsémákat, és a helyi eszközök mellett felkínálja őket a modellnek.

Az alábbi példa a következő által üzemeltetett webes keresőkiszolgálót használja: <a href="https://keenable.ai" target="_blank">Keenable</a>. Fiók vagy API-kulcs nélkül, ingyenesen használható (a kérések IP-címenként korlátozottak), ezért csak a modellhez szükséges hitelesítő adatokra van szükséged. Mint minden távoli eszköz esetében, a modell által összeállított lekérdezések erre a kiszolgálóra kerülnek.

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

A kiszolgáló két eszközt tesz elérhetővé: `search_web_pages` és `fetch_page_content`. Ha egy kérdés megválaszolásához naprakész információra van szükség, a modell meghívja a `search_web_pages`eszközt, megkapja a címeket, URL-eket és szövegrészleteket, majd ezek alapján megírja a választ – ugyanúgy, mint a fenti `get_current_time` példában.
  
### Microsoft Foundry Agent Service

[A Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) egy felügyelt szolgáltatás, nem egy második ügynöki keretrendszer. Fontos, hogy hol fut az eszköz: a Foundry olyan üzemeltetett eszközöket futtat, mint a Code Interpreter, míg egy egyéni függvényhívást az alkalmazásodnak kell végrehajtania, majd visszaadnia az eredményét. A beszélgetés több fordulón át tárolhatja az előzményeket; a klasszikus szál/futtatási API-ra nincs szükség.

Képzeljünk el egy értékesítési elemzőt a Contosónál. Egy helyi függvény lekérheti az engedélyezett értékesítési adatokat. Ezután egy üzemeltetett eszköz elemezheti ezeket az adatokat anélkül, hogy a modell által generált kód az elemző munkaállomásán futna.

![Az ügynöki szolgáltatás működés közben](../../../translated_images/hu/agent-service-in-action.34fb465c9a84659e.webp)

Az alábbi példa szintetikus adatokkal, külön lépésként mutatja be az elemzést. Közvetlenül a projekt Responses API-ját hívja meg, állandó ügynök létrehozása nélkül. [A Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) használatához támogatott modellre és régióra van szükség, és külön konténerdíjjal járhat. Nem **kötelező** a lecke jegyzetfüzetének használatához.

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

## Milyen különleges szempontokat kell figyelembe venni, ha az eszközhasználati tervezési mintával megbízható AI-ügynököket építünk?

Az LLM-ek által dinamikusan generált SQL-lel kapcsolatos gyakori aggály a biztonság, különösen az SQL-injektálás vagy az olyan rosszindulatú műveletek kockázata, mint az adatbázis eldobása vagy módosítása. Ezek az aggályok jogosak, de az adatbázis-hozzáférési jogosultságok megfelelő beállításával hatékonyan mérsékelhetők. A legtöbb adatbázis esetében ez az adatbázis csak olvashatóként való beállítását jelenti. Az olyan adatbázis-szolgáltatásoknál, mint a PostgreSQL vagy az Azure SQL, az alkalmazásnak csak olvasási jogosultságú (SELECT) szerepkört kell kapnia.

Az alkalmazás biztonságos környezetben történő futtatása tovább növeli a védelmet. Vállalati környezetben az adatokat jellemzően kinyerik a működési rendszerekből, majd átalakítják és egy csak olvasható adatbázisba vagy adattárházba töltik, felhasználóbarát sémával. Ez a megközelítés biztosítja az adatok védelmét, a teljesítmény és hozzáférhetőség optimalizálását, valamint az alkalmazás korlátozott, csak olvasási hozzáférését.

## Példakódok

Végezd el a [Foundry-jegyzetfüzet beállítását](../00-course-setup/README.md#verify-your-setup). A Python-jegyzetfüzet helyi eszközfüggvényeket használ; nincs szüksége távoli eszközkiszolgálóra vagy modell-API-kulcsra.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## További kérdéseid vannak az eszközhasználati tervezési mintákról?

Csatlakozz a [Microsoft Foundry Discord-közösségéhez](https://discord.com/invite/ATgtXmAS5D) hogy találkozz más tanulókkal, részt vegyél konzultációkon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

## További források

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service-műhely</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer többügynökös műhely</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework áttekintése</a>

## Az ügynök gyors ellenőrzése (Választható)

Miután megtanultad, hogyan helyezhetsz üzembe ügynököket a [16. leckében](../16-deploying-scalable-agents/README.md), gyorsan ellenőrizheted, hogy a lecke `TravelToolAgent` (továbbra is meghívja-e az eszközeit, és válaszol-e) az alábbiak [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). A futtatás módját lásd itt: [`tests/README.md`](../tests/README.md) .

## Előző lecke

[Az ügynöki tervezési minták megértése](../03-agentic-design-patterns/README.md)

## Következő lecke

[Ügynöki RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->