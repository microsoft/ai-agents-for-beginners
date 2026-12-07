[![AI Ügynökkeretrendszerek felfedezése](../../../translated_images/hu/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kattints a fenti képre a tanóra videójának megtekintéséhez)_

# AI Ügynökkeretrendszerek felfedezése

Az AI ügynökkeretrendszerek olyan szoftverplatformok, melyeket az AI ügynökök létrehozásának, telepítésének és kezelésének egyszerűsítésére terveztek. Ezek a keretrendszerek előre elkészített összetevőket, absztrakciókat és eszközöket biztosítanak a fejlesztőknek, amelyek megkönnyítik az összetett AI rendszerek fejlesztését.

Ezek a keretrendszerek segítik a fejlesztőket, hogy alkalmazásaik egyedi aspektusaira koncentrálhassanak, szabványosított megközelítéseket kínálva az AI ügynökfejlesztés közös kihívásaira. Növelik a skálázhatóságot, elérhetőséget és hatékonyságot az AI rendszerek építésében.

## Bevezetés 

Ez a tanóra a következőket fedi le:

- Mik azok az AI Ügynökkeretrendszerek és mit tesznek lehetővé a fejlesztők számára?
- Hogyan használhatják a csapatok ezeket gyors prototípus-készítésre, iterációra és az ügynökök képességeinek fejlesztésére?
- Milyen különbségek vannak a Microsoft által létrehozott keretrendszerek és eszközök között (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> és a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Integrálhatom-e közvetlenül a meglévő Azure ökoszisztémám eszközeit, vagy önálló megoldásokra van szükségem?
- Mi az a Microsoft Foundry Agent Service és hogyan segít nekem?
- Mely Microsoft ügynöktípusok illeszkednek az igényeidhez, és hogyan változtatja meg a Microsoft Copilot harness (előzetes verzió) a futási környezetet?

## Tanulási célok

Ennek a tanórának az a célja, hogy segítsen megérteni:

- Az AI Ügynökkeretrendszerek szerepét az AI fejlesztésben.
- Hogyan lehet az AI Ügynökkeretrendszereket intelligens ügynökök építésére használni.
- Az AI Ügynökkeretrendszerek által biztosított kulcsképességeket.
- A Microsoft Agent Framework és a Microsoft Foundry Agent Service közötti különbségeket.
- Hogyan válassz Microsoft ügynöktípusokat az alapján, hogy ki kezeli az összehangolást és a futtatási környezetet, valamint hogyan különböztessük meg az ügynöktípust a Microsoft Copilot harness-től (előzetes verzió).

## Mik azok az AI Ügynökkeretrendszerek, és mit tesznek lehetővé a fejlesztők számára?

A hagyományos AI keretrendszerek segítenek az AI integrálásában az alkalmazásaidba, és a következő módokon teszik jobbá azokat:

- **Személyre szabás**: Az AI képes elemezni a felhasználói viselkedést és preferenciákat, hogy személyre szabott ajánlásokat, tartalmat és élményeket nyújtson.
Példa: Az olyan streaming szolgáltatások, mint a Netflix, az AI segítségével ajánlanak filmeket és műsorokat a megtekintési előzmények alapján, növelve a felhasználói elköteleződést és elégedettséget.
- **Automatizálás és Hatékonyság**: Az AI képes automatizálni az ismétlődő feladatokat, egyszerűsíteni a munkafolyamatokat és javítani a működési hatékonyságot.
Példa: Az ügyfélszolgálati alkalmazások AI-vezérelt chatbotokat használnak gyakori kérdések kezelésére, csökkentve a válaszidőt és felszabadítva az emberi ügynököket összetettebb problémákhoz.
- **Fokozott felhasználói élmény**: Az AI javíthatja az általános felhasználói élményt olyan intelligens funkciókkal, mint a hangfelismerés, a természetes nyelvfeldolgozás és a prediktív szöveg.
Példa: A virtuális asszisztensek, mint Siri és Google Asszisztens, AI-t használnak a hangutasítások megértésére és megválaszolására, megkönnyítve a felhasználók interakcióját az eszközökkel.

### Ez mind nagyszerűen hangzik, de akkor miért van szükség az AI Ügynökkeretrendszerre?

Az AI Ügynökkeretrendszerek többet jelentenek, mint egyszerű AI keretrendszerek. Olyan intelligens ügynökök létrehozását teszik lehetővé, amelyek kapcsolatba lépnek a felhasználókkal, más ügynökökkel és a környezettel, hogy konkrét célokat érjenek el. Ezek az ügynökök autonóm viselkedést mutathatnak, döntéseket hozhatnak és alkalmazkodhatnak a változó körülményekhez. Nézzük meg az AI Ügynökkeretrendszerek kulcsképességeit:

- **Ügynökök együttműködése és koordinációja**: Több AI ügynök létrehozását teszi lehetővé, amelyek együtt dolgoznak, kommunikálnak és koordinálják a komplex feladatok megoldását.
- **Feladat-automatizálás és menedzsment**: Mechanizmusokat biztosít többlépéses munkafolyamatok automatizálására, feladatdelegálásra és dinamikus feladatkezelésre az ügynökök között.
- **Kontextus-alapú megértés és alkalmazkodás**: Az ügynökök képesek megérteni a kontextust, alkalmazkodni a változó környezethez és valós idejű információk alapján döntéseket hozni.

Összefoglalva, az ügynökök lehetővé teszik, hogy többet tegyél, az automatizációt a következő szintre emeld, és intelligensebb rendszereket hozz létre, amelyek képesek alkalmazkodni és tanulni a környezetükből.

## Hogyan prototípuzzunk, iteráljunk és fejlesszük gyorsan az ügynök képességeit?

Ez egy gyorsan változó terület, de van néhány általános elem a legtöbb AI Ügynökkeretrendszerben, amelyek segítenek gyors prototípus-készítésben és iterációban: moduláris komponensek, együttműködési eszközök és valós idejű tanulás. Nézzük ezeket részletesebben:

- **Használj moduláris komponenseket**: Az AI SDK-k előre elkészített komponenseket kínálnak, mint AI és memória csatlakozók, természetes nyelven vagy kód pluginokkal való függvényhívás, prompt sablonok és egyebek.
- **Használd az együttműködési eszközöket**: Tervezd meg az ügynököket specifikus szerepekkel és feladatokkal, lehetővé téve azok tesztelését és kollaboratív munkafolyamatok finomítását.
- **Tanulj valós időben**: Vezess be visszacsatolási hurkokat, ahol az ügynökök a interakciókból tanulnak és dinamikusan igazítják a viselkedésüket.

### Használj moduláris komponenseket

Az olyan SDK-k, mint a Microsoft Agent Framework, előre elkészített komponenseket kínálnak, például AI csatlakozókat, eszköz-definíciókat és ügynökkezelést.

**Hogyan használhatják ezt a csapatok**: A csapatok gyorsan összeállíthatják ezeket a komponenseket egy működő prototípus létrehozásához, így nem kell nulláról kezdeni, lehetővé téve a gyors kísérletezést és iterációt.

**Hogyan működik a gyakorlatban**: Használhatsz előre elkészített elemzőt, hogy kinyerj információkat a felhasználói bemenetből, egy memória modult adatok tárolására és előhívására, valamint egy prompt generátort a felhasználókkal való interakcióra, mindezt anélkül, hogy ezeket a komponenseket nulláról kellene építened.

**Példakód**. Nézzük meg egy példát, hogyan használhatod a Microsoft Agent Frameworköt `FoundryChatClient` segítségével, hogy a modell eszközhívással válaszoljon a felhasználói bemenetre:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Ebből a példából láthatod, hogyan használhatod az előre elkészített elemzőt, hogy kinyerd a fontos információkat a felhasználói bemenetből, például a járatfoglalás eredetét, célját és dátumát. Ez a moduláris megközelítés lehetővé teszi, hogy a magas szintű logikára koncentrálj.

### Használd az együttműködési eszközöket

Olyan keretrendszerek, mint a Microsoft Agent Framework, megkönnyítik több ügynök létrehozását, akik együtt dolgozhatnak.

**Hogyan használhatják ezt a csapatok**: A csapatok ügynököket tervezhetnek specifikus szerepekkel és feladatokkal, lehetővé téve számukra az együttműködési munkafolyamatok tesztelését és finomítását, valamint a rendszer hatékonyságának javítását.

**Hogyan működik a gyakorlatban**: Létrehozhatsz egy ügynökcsapatot, ahol minden ügynök specializált funkciót lát el, például adatlekérést, elemzést vagy döntéshozatalt. Ezek az ügynökök kommunikálnak és megosztják az információkat, hogy elérjenek egy közös célt, például egy felhasználói kérdés megválaszolását vagy egy feladat végrehajtását.

**Példakód (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

A korábbi kódban azt láthatod, hogyan hozhatsz létre egy feladatot, amely több ügynök együttműködését igényli az adatok elemzésére. Minden ügynök egy specifikus funkciót végez, és a feladatot úgy hajtják végre, hogy összehangolják az ügynökök munkáját a kívánt eredmény eléréséhez. Külön dedikált, specializált szerepekkel rendelkező ügynökök létrehozásával javíthatod a hatékonyságot és a teljesítményt.

### Tanulj valós időben

Fejlett keretrendszerek kínálnak valós idejű kontextusértést és alkalmazkodás képességét.

**Hogyan használhatják ezt a csapatok**: A csapatok bevezethetnek visszacsatolási hurkokat, ahol az ügynökök az interakciókból tanulnak és dinamikusan igazítják viselkedésüket, folyamatos fejlesztést és képességfejlesztést eredményezve.

**Hogyan működik a gyakorlatban**: Az ügynökök elemezhetik a felhasználói visszajelzéseket, környezeti adatokat és a feladatok kimenetét, hogy frissítsék tudásbázisukat, módosítsák döntéshozatali algoritmusaikat és javítsák a teljesítményt az idő múlásával. Ez az iteratív tanulási folyamat lehetővé teszi az ügynökök számára, hogy alkalmazkodjanak a változó körülményekhez és a felhasználói preferenciákhoz, növelve ezzel a rendszer hatékonyságát.

## Miben különbözik a Microsoft Agent Framework a Microsoft Foundry Agent Service-től?

Sokféleképpen lehet összehasonlítani ezeket a megközelítéseket, de nézzünk néhány kulcsfontosságú különbséget a tervezés, képességek és célfelhasználási esetek szempontjából:

## Microsoft Agent Framework (MAF)

A Microsoft Agent Framework egy letisztult SDK-t biztosít AI ügynökök építéséhez `FoundryChatClient` használatával. Lehetővé teszi a fejlesztőknek, hogy Azure OpenAI modelleket használó ügynököket hozzanak létre, beépített eszközhasználattal, beszélgetéskezeléssel és vállalati szintű biztonsággal az Azure identitáson keresztül.

**Használati esetek**: Gyártásra kész AI ügynökök építése eszközhasználattal, többlépéses munkafolyamatokkal és vállalati integrációs forgatókönyvekkel.

Íme néhány fontos alapfogalom a Microsoft Agent Frameworkben:

- **Ügynökök**. Ügynököt a `FoundryChatClient` segítségével hozol létre, konfigurálva egy névvel, utasításokkal és eszközökkel. Az ügynök:
  - **Feldolgozza a felhasználói üzeneteket** és válaszokat generál Azure OpenAI modellek segítségével.
  - **Automatikusan hív eszközöket** a beszélgetés kontextusa alapján.
  - **Fenntartja a beszélgetés állapotát** több interakción keresztül.

  Itt egy kódrészlet, ami megmutatja, hogyan hozz létre egy ügynököt:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Eszközök**. A keretrendszer támogatja az eszközök definiálását Python függvényekként, amelyeket az ügynök automatikusan meghívhat. Az eszközök regisztrálása az ügynök létrehozásakor történik:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Több-ügynök koordináció**. Létrehozhatsz több ügynököt különböző specializációkkal és összehangolhatod a munkájukat:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure identitás integráció**. A keretrendszer `AzureCliCredential` (vagy `DefaultAzureCredential`) segítségével biztosít biztonságos, kulcs nélküli hitelesítést, így nem kell közvetlenül kezelni az API kulcsokat.

## Microsoft Foundry Agent Service

A Microsoft Foundry Agent Service (korábban Azure AI Agent Service) egy menedzselt platform az ügynökök létrehozására, telepítésére és skálázására. Támogatja a prompt-alapú ügynököket, hangalapú prompt ügynököket és hosztolt ügynököket, Microsoft Foundry által támogatott modellekkel és eszközökkel.

A Foundry identitást, skálázást és megfigyelhetőséget biztosít. Az ügynöktípus kiválasztása határozza meg, hogy a Foundry kezeli-e az összehangolást, vagy te futtatod saját ügynök-kódodat.

Ez a tanfolyam a Microsoft Agent Frameworköt használja a Foundry Agent Service V2-vel. Telepítsd a keretrendszer kódodat hosztolt ügynökként, amikor Foundry által kezelt hosztolásra van szükséged.

Az előzetes verzió státusza képességtől függ. A Microsoft Copilot harness (előzetes verzió) opcionális futtatási környezet, nem az egész szolgáltatás státusza.

Az alábbi SDK kivonatok és a szál/futtatás koncepciói a régebbi Agent Service API-t mutatják be, nem a tanfolyam V2 Responses API rétegét. Ehhez a modellhez használd a csatolt [aktuális prompt-agent dokumentációt](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents). A régi példa egy felhasználó által definiált eszközzel hoz létre ügynököt:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Alapfogalmak

A Microsoft Foundry Agent Service az alábbi alapfogalmakkal rendelkezik:

- **Ügynök**. A Microsoft Foundry Agent Service integrálódik a Microsoft Foundry-vel. A Microsoft Foundry-n belül az AI Ügynök egy „okos” mikro-szolgáltatás, amely kérdések megválaszolására (RAG), műveletek végrehajtására vagy teljes munkafolyamatok automatizálására használható. Ezt úgy éri el, hogy generatív AI modellek erejét kombinálja eszközökkel, amelyek lehetővé teszik a valós adatforrások elérését és velük való interakciót. Íme egy példa egy ügynökre:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Ebben a példában egy ügynököt hoznak létre a `gpt-5-mini` modellel, egy `my-agent` névvel és `You are helpful agent` utasításokkal. Az ügynök fel van szerelve eszközökkel és erőforrásokkal kódértelmezési feladatok elvégzéséhez.

- **Szál és üzenetek**. A szál egy másik fontos fogalom. Egy ügynök és felhasználó közötti beszélgetést vagy interakciót jelöl. A szálakat használhatjuk a beszélgetés előrehaladásának nyomon követésére, kontextusinformáció tárolására és az interakció állapotának kezelésére. Íme egy szál példa:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    A korábbi kódban egy szálat hoznak létre. Ezt követően küldenek egy üzenetet a szálnak. A `create_and_process_run` hívásával az ügynököt munkára kérik a szálban. Végül lekérdezik és naplózzák az üzeneteket, hogy lássák az ügynök válaszát. Az üzenetek jelzik a beszélgetés előrehaladását a felhasználó és az ügynök között. Fontos megérteni, hogy az üzenetek különböző típusúak lehetnek, például szöveg, kép vagy fájl, azaz az ügynök munkája például képet vagy szöveges választ eredményezhet. Fejlesztőként ezt az információt felhasználhatod a válasz további feldolgozására vagy a felhasználónak való bemutatására.

- **Integrálódik a Microsoft Agent Frameworkkel**. A Microsoft Foundry Agent Service zökkenőmentesen működik a Microsoft Agent Frameworkkel, ami azt jelenti, hogy az ügynököket a `FoundryChatClient` segítségével építheted, és az Agent Service-en keresztül telepítheted éles környezetbe.

**Használati esetek**: A Microsoft Foundry Agent Service vállalati alkalmazásokhoz készült, ahol biztonságos, skálázható és rugalmas AI ügynök telepítés szükséges.

## Mi a különbség ezek között a megközelítések között?
 
Bár úgy tűnhet, hogy átfedés van, néhány kulcsfontosságú különbség van a tervezésük, képességeik és célfelhasználási eseteik szerint:
 
- **Microsoft Agent Framework (MAF)**: Gyártásra kész SDK AI ügynökök építéséhez. Letisztult API-t kínál ügynökök létrehozásához eszközhasználattal, beszélgetéskezeléssel és Azure identitás integrációval.
- **Microsoft Foundry Agent Service**: Egy platform és telepítési szolgáltatás a Microsoft Foundry-ben ügynökök számára. Beépített csatlakozást kínál olyan szolgáltatásokhoz, mint az Azure OpenAI, Azure AI Search, Bing Search és kód végrehajtás.
 
Még nem vagy biztos benne, melyiket válaszd?

### Használati esetek
 
Nézzük, tudunk-e segíteni néhány gyakori eset áttekintésével:
 
> Kérdés: Gyártásra szánt AI ügynök alkalmazásokat építek, és gyorsan szeretnék kezdeni.
>

> Válasz: A Microsoft Agent Framework kiváló választás. Egyszerű, Python-szerű API-t kínál `FoundryChatClient` segítségével, amely lehetővé teszi, hogy néhány sor kódban definiálj ügynököket eszközökkel és utasításokkal.

> Kérdés: Vállalati szintű telepítésre van szükségem Azure integrációkkal, mint a Search és kód végrehajtás.
>
> Válasz: A Microsoft Foundry Agent Service a legjobb választás. Ez egy platformszolgáltatás, amely beépített képességeket kínál több modellhez, Azure AI Search-hoz, Bing Search-hez és Azure Functions-hoz. Könnyen létrehozhatod az ügynökeidet a Foundry Portálon és telepítheted nagy léptékben.
 
> Kérdés: Még mindig bizonytalan vagyok, adj egy opciót.
>
> Válasz: Kezdd a Microsoft Agent Frameworkkel az ügynökök fejlesztését, majd használj Microsoft Foundry Agent Service-t, amikor éles környezetben szeretnéd telepíteni és skálázni őket. Ez a megközelítés lehetővé teszi, hogy gyorsan iterálj az ügynök logikáján, miközben világos utat kapsz a vállalati telepítéshez.
 
Foglaljuk össze a kulcskülönbségeket egy táblázatban:

| Keretrendszer | Fókusz | Alapfogalmak | Használati esetek |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Egyszerűsített ügynök SDK eszközhívással | Ügynökök, Eszközök, Azure-identitás | AI-ügynökök építése, eszközhasználat, többlépéses munkafolyamatok |
| Microsoft Foundry Agent Service | Rugalmas modellek, vállalati biztonság, kódgenerálás, eszközhívás | Moduláris felépítés, Együttműködés, Folyamatmenedzsment | Biztonságos, skálázható és rugalmas AI-ügynök üzembe helyezés |

## Áttekintés a Microsoft ügynöktípusokról

A Microsoft platform szerint osztályozza az ügynököket, így ugyanaz a szó különböző választásokat írhat le. Kezdj egy kérdéssel: **ki kezeli az ütemezést és a futtatókörnyezetet – a Microsoft vagy Ön?** Az ütemezés azt jelenti, hogy eldönti, mi történjen a következő lépésben: modell hívása, eszköz használata vagy munka delegálása. A futtatókörnyezet a lépések végrehajtásáért felelős környezet.

Ezt a kérdést külön válaszd el az 01. leckében bemutatott viselkedés-alapú ügynöktípusoktól. Egy cél-alapú utazási asszisztens több Microsoft platformot is használhat. Itt arról döntesz, hogyan építsd és futtasd, nem a célját változtatod meg. Először határozd meg, mennyi vezérlést szeretnél az ügynök futtatásában, majd hasonlítsd össze a platformlehetőségeket.

### Microsoft 365 Copilot

Ha felhasználóid a Microsoft 365 Copilotban dolgoznak, választhatsz a Copilot saját motorjának kiterjesztése vagy egy saját motorral rendelkező ügynök kapcsolódása között. Mindkét megközelítés az ügynököt oda helyezi, ahol az emberek dolgoznak; a fontos különbség, hogy ki irányítja a modelljeit és az ütemezést.

| Típus | Mi az | Ki futtatja | Mivel építhető |
| --- | --- | --- | --- |
| Deklaratív ügynök | Hozzáadja az utasításokat, tudást és műveleteket a Copilot ütemezőjéhez és modelljeihez. Örökli a Microsoft 365 biztonsági, megfelelőségi és Felelős AI követelményeit. | A Microsoft futtatja a motort a Microsoft 365-ben. Nincs szükség külön ügynök hostingra. | Agent Builder vagy Copilot Studio; a Work IQ Dev Tools a jelenlegi ajánlás támogatott pro-kódos forgatókönyvekhez. |
| Egyedi motoros ügynök | Lehetővé teszi a modellek, ütemezés, tudás és képességek kiválasztását összetett, autonóm vagy ügynökök közti forgatókönyvekhez. | A választott motor a Copilot beépített ütemezésén kívül fut. Egyedi megoldások Microsoft 365-ön kívüli hostingot igényelnek; a Copilot Studio kezelt lehetőséget nyújt. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne csak az app alapján dönts, ahol az ügynök megjelenik. Egy Teams vagy Outlook élmény nem feltétlenül jelent deklaratív ügynököt. Ha az adott élmény mögött saját modelleket és ütemezést szeretnél, fontolj egy egyedi motoros ügynököt. Egyedi motorral te vagy felelős a biztonsági, megfelelőségi és Felelős AI követelmények teljesítéséért.

### Microsoft Foundry Agent Service

Az Azure-ban a Foundry Agent Service hasonló választást kínál konfiguráció és kód között. Válassz prompt ügynököt, ha az utasítások, modell és eszközök írják le a szükségletet. Válassz hosztolt ügynököt, ha alkalmazásodnak kell biztosítania a keretrendszert és az ütemezést.

| Típus | Mi az | Ki futtatja | Mikor válaszd |
| --- | --- | --- | --- |
| Prompt ügynök | Verziózott konfiguráció modellből, utasításokból és eszközökből, a Responses API-n keresztül hívható. | A Foundry kezeli az ütemezést és futtatást. | A leggyorsabb út at akarod, extra ütemezési kód telepítése nélkül. |
| Hangalapú prompt ügynök | Valós idejű hangalapú ügynök, a Voice Live-n keresztül kapcsolódva. | A Foundry kezeli a hangalapú ütemezést. | Beszélt interakciókra van szükséged, de nem akarsz hangalapú ütemezést hosztolni. |
| Hosztolt ügynök | Saját kód és keretrendszer, pl. Microsoft Agent Framework vagy LangGraph, konténerben futtatva. | Te kezeled az ügynök logikáját; a Foundry biztosítja a végpontot, azonosítást, méretezést és megfigyelhetőséget. | Saját keretrendszert, állapotot, köztes réteget vagy több ügynök közti ütemezést igényelsz. Ez a tanfolyam Agent Framework kódjának telepítési útvonala. |

A Foundry hívásához nem szükséges elmentett ügynök. Hívd közvetlenül a Responses API-t, ha alkalmazásod minden kérésre biztosítja a modellt, utasításokat és eszközöket. Tartsd ezt az opciót elkülönítve az elmentett prompt ügynöktől: az ügynök definíciója az alkalmazásodban van, nem egy verziózott Foundry ügynök erőforrásban.

> [!NOTE]
> A Foundry deklaratív munkafolyamatai (preview) 2026. december 1-jén megszűntek. Használj inkább kód-alapú ütemezést a Microsoft Agent Framework segítségével. Ez a megszűntetés nem érinti a hosztolt ügynökök kód-alapú ütemezését. Lásd a [munkafolyamat-migrációs útmutatót](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — egy futtatókörnyezet, nem új ügynöktípus

A harness a motor körüli motor, amely az ügynök ciklust futtatja. A **Microsoft Copilot harness (preview)** dönt a következő lépésről futásidőben, eszközöket hív, képességeket alkalmaz, fájlokkal dolgozik egy homokozóban, és feladatokat delegál alügynököknek. A Microsoft futtatja a ciklust és a homokozót; te biztosítod a tudást, képességeket és eszközöket.

**A Foundry-ban (nyilvános előnézet)**, 2026. október 28-án bejelentve, a harness opcionális futtatókörnyezet prompt ügynököknek. Az erőforrásod továbbra is prompt ügynök marad, és továbbra is a Responses API-n keresztül hívod. Ennek a futtatókörnyezetnek a választása nem alakítja át az ügynöködet hosztolt ügynökké.

Beépített fájlrendszer-, parancssor-, web-lekérés- és alügynök eszközöket ad hozzá, mellettük támogatott MCP eszközökkel és újrahasznosítható képességekkel, amelyeket mappákba csomagolva `SKILL.md`. Minden beszélgetés külön, sandboxolt munkaterületet kap. Kapcsold ezt az ötletet a [kontekstus mérnökséghez a 12. leckében](../12-context-engineering/README.md): a képességek újrahasznosítható eljárásokat és a munkához szükséges kontextust adnak az ügynöknek.

**A Copilot Studio-ban (előnézet)** a harness a standard harness alternatívája. Az ügynököt természetes nyelven írod le, nem pedig explicit beszélgetési témákat szerkesztesz. A képességek helyettesítik a prompt eszközöket, a hook-ok a témákat, és be van építve a kódfordító. A Memória (preview) korábbi interakciók kontextusát adja hozzá; tekintsd át a [13. leckét](../13-agent-memory/README.md) az alapul szolgáló memória koncepciókért. Ezeknek az ügynököknek az építése, tesztelése, értékelése és használata Copilot Krediteket fogyaszthat a használatalapú számlázás révén.

Ellenőrizd az előnézeti korlátokat választás előtt. A Foundry-ban a hasteszt csak az ügynök létrehozásakor választható; meglévő ügynököt nem lehet váltani, és a bring-your-own-model nem támogatott. A Copilot Studio-ban szintén létrehozáskor választod, de a jelenlegi dokumentáció a standard harness-ből hastesztet használó ügynök létrehozását támogatja; visszavitel nem lehetséges. Ne feltételezd, hogy a két platform migrációs lehetőségei megegyeznek. A Microsoft nem ajánlja a Foundry harness előnézetet éles munkaterhelésekhez.

### Mit válasszak?

> K: Az ügynököm Teams-ben vagy Outlookban van, és azt akarom, hogy a Microsoft futtasson mindent.
>
> V: Válassz deklaratív ügynököt a Microsoft 365 Copilot motorjával.

> K: A leggyorsabb, felügyelt ügynököt akarom Azure-ban.
>
> V: Kezdd egy Foundry prompt ügynökkel.

> K: A prompt ügynökömnek többlépéses fájl-, eszköz- és képességmunkára van szüksége, az előnézet elfogadható.
>
> V: Fontold meg a Microsoft Copilot harness-szel ellátott prompt ügynököt (előnézet).

> K: Saját keretrendszerre, állapotra, köztes rétegre vagy több ügynök közti ütemezésre van szükségem.
>
> V: Válassz egy Foundry hosztolt ügynököt.

> K: Saját modelleket és ütemezést akarok, de a felhasználók a Microsoft 365 Copilotban találkoznak az ügynökkel.
>
> V: Válassz egy egyedi motoros ügynököt.

Szabály: **Agyat a Microsoft futtasson? Deklaratív vagy prompt ügynök. Az agyat magadnak akarod? Egyedi motor vagy hosztolt ügynök.** Itt az „agy” az ütemezést jelenti, nem csak a modell kiválasztást.

### Tudásellenőrzés

**1. A Microsoft Copilot harness új ügynöktípus?**

<details>
<summary>Válasz</summary>

Nem. Ez egy futtatási lehetőség; egy Foundry prompt ügynök prompt ügynök marad.
</details>

**2. Melyik Foundry ügynöktípus telepíti a Microsoft Agent Framework kódját?**

<details>
<summary>Válasz</summary>

Egy hosztolt ügynök.
</details>

**3. Melyik Microsoft 365 ügynöktípus használja a Copilot saját ütemezőjét?**

<details>
<summary>Válasz</summary>

Egy deklaratív ügynök.
</details>

## Integrálhatom közvetlenül meglévő Azure ökoszisztéma eszközeimet, vagy külön megoldások kellenek?

A válasz igen, különösen a Microsoft Foundry Agent Service képes közvetlenül integrálni meglévő Azure ökoszisztéma eszközöket, mivel úgy épült, hogy zökkenőmentesen működjön együtt más Azure szolgáltatásokkal. Például integrálhatod a Binget, Azure AI Search-t és Azure Functions-t. Van mély integráció a Microsoft Foundry-val is.

A Microsoft Agent Framework is integrálódik az Azure szolgáltatásokkal az `FoundryChatClient` és Azure identitás segítségével, így az ügynök eszközök közvetlenül hívhatják az Azure szolgáltatásokat.

## Példa kódok

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Van még kérdésed az AI Agent Framework-ökről?

Csatlakozz a [Microsoft Foundry Discord-hoz](https://discord.com/invite/ATgtXmAS5D), hogy találkozz más tanulókkal, részt vegyél nyitott órákon, és választ kapj AI ügynökökkel kapcsolatos kérdéseidre.

## Hivatkozások

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework áttekintés</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot deklaratív és egyedi motoros ügynökök összehasonlítása</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service áttekintés</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt ügynökök a Microsoft Foundry-ban</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot harness használata prompt ügynökökkel (előnézet)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness bejelentése a Foundry-ban (2026. október 28.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness a Copilot Studio-ban (előnézet)</a>

## Előző lecke

[Bevezetés az AI ügynökökbe és használati esetekbe](../01-intro-to-ai-agents/README.md)

## Következő lecke

[Az ügynöki tervezési minták megértése](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->