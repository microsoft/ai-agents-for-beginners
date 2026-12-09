[![Az AI-ügynökkeretrendszerek felfedezése](../../../translated_images/hu/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

# Ismerje meg az AI-ügynökkeretrendszereket

Az AI-ügynökkeretrendszerek olyan szoftverplatformok, amelyek leegyszerűsítik az AI-ügynökök létrehozását, üzembe helyezését és kezelését. Előre elkészített komponenseket, absztrakciókat és eszközöket biztosítanak a fejlesztőknek, amelyek megkönnyítik az összetett AI-rendszerek fejlesztését.

Ezek a keretrendszerek szabványos megközelítéseket kínálnak az AI-ügynökök fejlesztésének gyakori kihívásaira, így a fejlesztők az alkalmazásaik egyedi jellemzőire összpontosíthatnak. Javítják az AI-rendszerek építésének skálázhatóságát, hozzáférhetőségét és hatékonyságát.

## Bevezetés 

A lecke a következő témákat tárgyalja:

- Mik az AI-ügynökkeretrendszerek, és mit tesznek lehetővé a fejlesztők számára?
- Hogyan használhatják ezeket a csapatok ügynökeik képességeinek gyors prototipizálására, iteratív fejlesztésére és javítására?
- Milyen különbségek vannak a Microsoft által létrehozott keretrendszerek és eszközök között (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> és <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Közvetlenül integrálhatom a meglévő Azure-ökoszisztémám eszközeit, vagy önálló megoldásokra van szükségem?
- Mi a Microsoft Foundry Agent Service, és hogyan segít nekem?
- Mely Microsoft-ügynöktípusok felelnek meg az igényeinek, és hogyan változtatja meg a Microsoft Copilot harness (előzetes verzió) a futtatókörnyezetet?

## Tanulási célok

A lecke célja, hogy segítsen megérteni:

- Az AI-ügynökkeretrendszerek szerepét az AI-fejlesztésben.
- Az AI-ügynökkeretrendszerek alkalmazását intelligens ügynökök létrehozásához.
- Az AI-ügynökkeretrendszerek által biztosított fő képességeket.
- A Microsoft Agent Framework és a Microsoft Foundry Agent Service közötti különbségeket.
- A Microsoft-ügynöktípusok kiválasztását az alapján, hogy ki felel az összehangolásért és a futtatókörnyezetért, valamint az ügynöktípusok és a Microsoft Copilot harness megkülönböztetését (előzetes verzió).

## Mik az AI-ügynökkeretrendszerek, és mit tesznek lehetővé a fejlesztők számára?

A hagyományos AI-keretrendszerek segíthetnek az AI alkalmazásokba integrálásában és az alkalmazások javításában a következő módokon:

- **Személyre szabás**: Az AI elemezheti a felhasználók viselkedését és preferenciáit, hogy személyre szabott ajánlásokat, tartalmakat és élményeket nyújtson.
Példa: Az olyan streamingszolgáltatások, mint a Netflix, AI segítségével ajánlanak filmeket és műsorokat a megtekintési előzmények alapján, növelve a felhasználók elkötelezettségét és elégedettségét.
- **Automatizálás és hatékonyság**: Az AI automatizálhatja az ismétlődő feladatokat, egyszerűsítheti a munkafolyamatokat és javíthatja a működési hatékonyságot.
Példa: Az ügyfélszolgálati alkalmazások AI-alapú chatbotokkal kezelik a gyakori kérdéseket, csökkentve a válaszidőt és felszabadítva az ügyintézőket az összetettebb problémák megoldására.
- **Jobb felhasználói élmény**: Az AI olyan intelligens funkciókkal javíthatja az általános felhasználói élményt, mint a hangfelismerés, a természetes nyelvi feldolgozás és a prediktív szövegbevitel.
Példa: Az olyan virtuális asszisztensek, mint a Siri és a Google Assistant, AI segítségével értik meg és válaszolják meg a hangutasításokat, megkönnyítve a felhasználók számára az eszközeikkel való interakciót.

### Mindez remekül hangzik, de akkor miért van szükség AI-ügynökkeretrendszerre?

Az AI-ügynökkeretrendszerek többet jelentenek egyszerű AI-keretrendszereknél. Céljuk olyan intelligens ügynökök létrehozásának támogatása, amelyek meghatározott célok elérése érdekében képesek kapcsolatba lépni a felhasználókkal, más ügynökökkel és a környezetükkel. Ezek az ügynökök önállóan működhetnek, döntéseket hozhatnak és alkalmazkodhatnak a változó körülményekhez. Nézzük meg az AI-ügynökkeretrendszerek néhány fő képességét:

- **Ügynökök együttműködése és összehangolása**: Lehetővé teszik több olyan AI-ügynök létrehozását, amelyek együtt dolgozhatnak, kommunikálhatnak és összehangolhatják tevékenységüket összetett feladatok megoldásához.
- **Feladatok automatizálása és kezelése**: Mechanizmusokat biztosítanak a többlépéses munkafolyamatok automatizálásához, a feladatok delegálásához és az ügynökök közötti dinamikus feladatkezeléshez.
- **A kontextus megértése és alkalmazkodás**: Képessé teszik az ügynököket a kontextus megértésére, a változó környezethez való alkalmazkodásra és a valós idejű információkon alapuló döntéshozatalra.

Összefoglalva: az ügynökökkel többet tehetünk, magasabb szintre emelhetjük az automatizálást, és intelligensebb rendszereket hozhatunk létre, amelyek alkalmazkodnak a környezetükhöz és tanulnak belőle.

## Hogyan készíthetünk gyorsan prototípusokat, és hogyan fejleszthetjük iteratívan az ügynök képességeit?

Ez a terület gyorsan változik, de a legtöbb AI-ügynökkeretrendszerben megtalálható néhány olyan elem, amely segíti a gyors prototipizálást és az iteratív fejlesztést: a moduláris komponensek, az együttműködési eszközök és a valós idejű tanulás. Vizsgáljuk meg ezeket:

- **Moduláris komponensek használata**: Az AI SDK-k előre elkészített komponenseket kínálnak, például AI- és memóriacsatlakozókat, természetes nyelvet vagy kódbővítményeket használó függvényhívást, promptsablonokat és egyebeket.
- **Együttműködési eszközök kihasználása**: Tervezzen meghatározott szerepkörrel és feladatokkal rendelkező ügynököket, amelyek tesztelhetik és finomíthatják az együttműködési munkafolyamatokat.
- **Valós idejű tanulás**: Alakítson ki visszacsatolási ciklusokat, amelyekben az ügynökök tanulnak az interakciókból, és dinamikusan módosítják viselkedésüket.

### Moduláris komponensek használata

Az olyan SDK-k, mint a Microsoft Agent Framework, előre elkészített komponenseket kínálnak, például AI-csatlakozókat, eszközdefiníciókat és ügynökkezelési funkciókat.

**Hogyan használhatják ezeket a csapatok?**: A csapatok gyorsan összeállíthatnak ezekből a komponensekből egy működő prototípust anélkül, hogy mindent az alapoktól kellene felépíteniük, így gyorsan kísérletezhetnek és iterálhatnak.

**Hogyan működik a gyakorlatban?**: Használhat egy előre elkészített elemzőt a felhasználói bemenetből történő információkinyeréshez, egy memóriamodult az adatok tárolásához és visszakereséséhez, valamint egy promptgenerátort a felhasználókkal való kommunikációhoz, anélkül hogy ezeket a komponenseket az alapoktól kellene elkészítenie.

**Példakód**. Nézzünk egy példát arra, hogyan használható a Microsoft Agent Framework a következővel: `FoundryChatClient` hogy a modell eszközhívással válaszoljon a felhasználói bemenetre:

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

A példa bemutatja, hogyan használható egy előre elkészített elemző a felhasználói bemenetből származó kulcsfontosságú információk, például egy repülőjegy-foglalási kérés kiindulási helyének, úti céljának és dátumának kinyerésére. Ez a moduláris megközelítés lehetővé teszi, hogy a magasabb szintű logikára összpontosítson.

### Együttműködési eszközök kihasználása

Az olyan keretrendszerek, mint a Microsoft Agent Framework, megkönnyítik több, egymással együttműködő ügynök létrehozását.

**Hogyan használhatják ezeket a csapatok?**: A csapatok meghatározott szerepkörökkel és feladatokkal rendelkező ügynököket tervezhetnek, amelyekkel tesztelhetik és finomíthatják az együttműködési munkafolyamatokat, és javíthatják a rendszer általános hatékonyságát.

**Hogyan működik a gyakorlatban?**: Létrehozhat egy ügynökcsapatot, amelyben minden ügynök egy adott feladatra, például adatlekérésre, elemzésre vagy döntéshozatalra szakosodik. Az ügynökök kommunikálhatnak és információkat oszthatnak meg egymással egy közös cél, például egy felhasználói kérdés megválaszolása vagy egy feladat elvégzése érdekében.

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

Az előző kód bemutatja, hogyan hozhat létre olyan feladatot, amelyben több ügynök együttműködve elemez adatokat. Minden ügynök meghatározott funkciót lát el, a feladat végrehajtása pedig az ügynökök összehangolásával éri el a kívánt eredményt. A specializált szerepkörökre létrehozott ügynökök javíthatják a feladatok hatékonyságát és teljesítményét.

### Valós idejű tanulás

A fejlett keretrendszerek képességeket biztosítanak a kontextus valós idejű megértéséhez és az alkalmazkodáshoz.

**Hogyan használhatják ezeket a csapatok?**: A csapatok olyan visszacsatolási ciklusokat alakíthatnak ki, amelyekben az ügynökök tanulnak az interakciókból és dinamikusan módosítják viselkedésüket, így képességeik folyamatosan fejlődnek és finomodnak.

**Hogyan működik a gyakorlatban?**: Az ügynökök elemezhetik a felhasználói visszajelzéseket, a környezeti adatokat és a feladatok eredményeit, hogy frissítsék tudásbázisukat, módosítsák döntéshozatali algoritmusaikat és idővel javítsák teljesítményüket. Ez az iteratív tanulási folyamat lehetővé teszi számukra, hogy alkalmazkodjanak a változó körülményekhez és felhasználói preferenciákhoz, javítva a rendszer általános eredményességét.

## Milyen különbségek vannak a Microsoft Agent Framework és a Microsoft Foundry Agent Service között?

Ezek a megközelítések sokféleképpen összehasonlíthatók, de nézzük meg a felépítésük, képességeik és célzott felhasználási eseteik közötti fő különbségeket:

## Microsoft Agent Framework (MAF)

A Microsoft Agent Framework SDK-kat biztosít ügynökök és többügynökös munkafolyamatok létrehozásához. `FoundryChatClient` az alkalmazást egy Foundry-projektben üzembe helyezett modellhez kapcsolja; nem hoz létre és nem tesz közzé Foundry által kezelt ügynököt. A kód és az eszközök a hívó folyamatban futnak, az Azure-identitás pedig kulcs nélküli hozzáférést biztosít.

**Felhasználási esetek**: Éles használatra kész, eszközöket használó AI-ügynökök, többlépéses munkafolyamatok és vállalati integrációs megoldások létrehozása.

A Microsoft Agent Framework néhány fontos alapfogalma:

- **Ügynökök**. `FoundryChatClient` a modellkliens. A következő hívása: `provider.as_agent()` egy Agent Framework-ügynököt hoz létre az alkalmazásban, névvel, utasításokkal és eszközökkel konfigurálva. Az ügynök képes:
  - **Felhasználói üzenetek feldolgozására** és válaszok generálására a Foundry-projektben üzembe helyezett modell segítségével.
  - **Eszközök hívására** automatikusan, a beszélgetés kontextusa alapján.
  - **Beszélgetés folytatására** amikor az alkalmazás ugyanazt a beszélgetésszálat használja újra.

  Az alábbi kódrészlet egy ügynök létrehozását mutatja be:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Eszközök**. A keretrendszer támogatja az eszközök Python-függvényként való definiálását, amelyeket az ügynök automatikusan meghívhat. Az eszközök regisztrálása az ügynök létrehozásakor történik:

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

- **Több ügynök összehangolása**. Létrehozhat több, különböző területekre szakosodott ügynököt, és összehangolhatja a munkájukat:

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

- **Azure-identitás integrációja**. A keretrendszer a következőt használja: `AzureCliCredential` (vagy `DefaultAzureCredential`) a biztonságos, kulcs nélküli hitelesítéshez, így nincs szükség az API-kulcsok közvetlen kezelésére.

## Microsoft Foundry Agent Service

A Microsoft Foundry Agent Service (korábbi nevén Azure AI Agent Service) felügyelt platform ügynökök létrehozásához, üzembe helyezéséhez és skálázásához. Támogatja a promptügynököket, a hangalapú promptügynököket és a hosztolt ügynököket, valamint a Microsoft Foundry által támogatott modelleket és eszközöket.

A Foundry identitáskezelést, skálázást és megfigyelhetőséget biztosít. A választott ügynöktípustól függ, hogy a Foundry kezeli-e az összehangolást, vagy az Ön saját ügynökkódját futtatja.

A fő Python-jegyzetfüzet a kernelben futtatja az ügynököt, és kéréseket küld a projekt Responses API-jának. Ha inkább a Foundryban szeretné futtatni az ügynököt, hozzon létre egy felügyelt promptügynököt, vagy helyezze üzembe a keretrendszerkódját hosztolt ügynökként.

### Felügyelt promptügynök létrehozása

A következővel: `provider.as_agent()`, `project.agents.create_version()` ellentétben ez egy verziózott definíciót ment a projektbe. Ez a példa az itt megadott konfigurációt használja: [A kurzus beállítása](../00-course-setup/README.md). Ugyanabban a beszélgetésben két kérdést tesz fel egy menüasszisztensnek, majd eltávolítja a beszélgetést és a létrehozott verziót.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Promptügynök létrehozása a Microsoft Copilot harness használatával (előzetes verzió)

A harness egy opcionális futtatókörnyezet egy **új promptügynökhöz**, nem pedig egy újabb ügynöktípus. Futtassa a [harness létrehozását és meghívását bemutató példát](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a tárház gyökérkönyvtárából, miután elvégezte a következőt: [A kurzus beállítása](../00-course-setup/README.md). A példa az itt megadott projektvégpontot és modelltelepítést használja: `.env`, létrehoz egy egyedi nevű promptügynököt, meghívja azt egy ügynökhöz rendelt Responses-kliensen keresztül, majd törli a beszélgetést és az ügynököt.

A példa arra kéri a harnesst, hogy hozzon létre és olvasson be egy kitalált útitervet az elkülönített munkaterületén. A beépített munkaterületi eszközök alapértelmezetten engedélyezve vannak, a modellek és eszközök rendelkezésre állása azonban a projekt régiójától és a szolgáltatás szabályzatától függ. A projekthez szükséges a **Foundry User**, szerepkör, a modellnek pedig támogatnia kell a következtetést és az eszközhívást egy olyan régióban, amely támogatja a harnesst. Az előzetes funkciók változhatnak, és a Microsoft nem javasolja a Foundry harness előzetes verzióját éles használatra. A harness kifejezetten megadott beszélgetést és az ügynökhöz rendelt végpontot igényel; ne helyettesítse ezeket a projektszintű Responses-végponttal vagy a következővel: `previous_response_id`.

### Hosztolt ügynök üzembe helyezése

A hosztolt ügynök a keretrendszerkódot a Foundryban futtatja. A fenti promptügynök-példával ellentétben ez a megközelítés becsomagolja és üzembe helyezi az alkalmazáskódot, és szükség van hozzá a **Foundry Project Manager** szerepkörre, kompatibilis projekt/modell párosra, valamint a hosztolt ügynök előfeltételeire, például az Application Insightsra. Kövesse a [hosztolt ügynökökről szóló rövid útmutatót](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) és az ahhoz tartozó [Microsoft Agent Framework Responses-példát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) a létrehozás, üzembe helyezés, meghívás és takarítás naprakész, teljes munkafolyamatához.

A meglévő [14. lecke LangGraph Responses-hosztja](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) bemutatja, hogyan szolgálhatja ki a keretrendszerkód helyileg a Responses protokollt; önmagában azonban nem jelent Foundry-üzembehelyezést. A [16. leckében](../16-deploying-scalable-agents/README.md) talál éles üzembe helyezési mintákat.

### Alapfogalmak

- **Ügynökverzió**: a Foundryban tárolt modell, utasítások és eszközök. Az ügynökre név szerint hivatkozva a szolgáltatás minden fordulóban ezt a definíciót használhatja.
- **Beszélgetés**: a két hívás által közösen használt, szolgáltatásoldali előzmény. Az azonosító újbóli használatával a menüasszisztens megértheti, mire utal egy korábbi elemre vonatkozó hivatkozás.
- **Válasz**: egy forduló eredménye, amely szöveget és eszközhívásokat is tartalmazhat. A következőből: `output_text` olvasható ki a szöveges válasz.

A szolgáltatás életciklusát és más nyelveken írt példákat a [Microsoft Foundry promptügynökökről szóló rövid útmutatója](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) mutatja be.

**Felhasználási esetek**: A Microsoft Foundry Agent Service olyan vállalati alkalmazásokhoz készült, amelyek biztonságos, skálázható és rugalmas AI-ügynök-üzembehelyezést igényelnek.

## Mi a különbség ezek között a megközelítések között?
 
Valóban van köztük átfedés, de néhány fontos különbség is akad a felépítésük, képességeik és célzott felhasználási eseteik tekintetében:
 
- **Microsoft Agent Framework (MAF)**: Éles használatra kész SDK AI-ügynökök létrehozásához. Egyszerűsített API-t biztosít eszközhívással, beszélgetéskezeléssel és Azure-identitásintegrációval rendelkező ügynökök készítéséhez.
- **Microsoft Foundry Agent Service**: A Microsoft Foundry ügynökökhöz készült platformja és üzembehelyezési szolgáltatása. Beépített kapcsolatot kínál többek között az Azure OpenAI, az Azure AI Search és a Bing Search szolgáltatáshoz, valamint kódfuttatási lehetőséget biztosít.
 
Még mindig nem biztos benne, melyiket válassza?

### Felhasználási esetek
 
Nézzünk meg néhány gyakori felhasználási esetet, hátha segíthetünk:
 
> K: Éles használatra szánt AI-ügynökalkalmazásokat fejlesztek, és gyorsan szeretnék elindulni.
>

>V: A Microsoft Agent Framework kiváló választás. Egyszerű, Python-szemléletű API-t biztosít a következőn keresztül: `FoundryChatClient` amellyel mindössze néhány sornyi kóddal definiálhat eszközökkel és utasításokkal ellátott ügynököket.

>K: Vállalati szintű üzembe helyezésre van szükségem Azure-integrációkkal, például kereséssel és kódfuttatással.
>
> V: A Microsoft Foundry Agent Service a legjobb választás. Ez egy platformszolgáltatás, amely több modellhez, az Azure AI Searchhez, a Bing Searchhöz és az Azure Functionshez biztosít beépített képességeket. Egyszerűvé teszi az ügynökök létrehozását a Foundry Portalon és nagy léptékű üzembe helyezésüket.
 
> K: Még mindig nem értem, csak mondj egy lehetőséget
>
> V: Kezdd a Microsoft Agent Frameworkkel az ügynökök létrehozását, majd használd a Microsoft Foundry Agent Service-t, amikor éles környezetben kell üzembe helyezned és skáláznod őket. Ezzel a megközelítéssel gyorsan iterálhatsz az ügynök logikáján, miközben világos utad van a vállalati szintű üzembe helyezéshez.
 
Foglaljuk össze a legfontosabb különbségeket egy táblázatban:

| Keretrendszer | Fókusz | Alapfogalmak | Felhasználási esetek |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Egyszerűsített ügynök-SDK eszközhívással | Ügynökök, eszközök, Azure Identity | AI-ügynökök létrehozása, eszközhasználat, többlépéses munkafolyamatok |
| Microsoft Foundry Agent Service | Rugalmas modellek, vállalati biztonság, kódgenerálás, eszközhívás | Modularitás, együttműködés, folyamatok vezénylése | Biztonságos, skálázható és rugalmas AI-ügynökök üzembe helyezése |

## A Microsoft-ügynöktípusok áttekintése

A Microsoft platform szerint osztályozza az ügynököket, ezért ugyanaz a szó különböző lehetőségeket takarhat. Kezdd egy kérdéssel: **ki felel a vezénylésért és a futtatókörnyezetért — a Microsoft vagy te?** A vezénylés annak eldöntését jelenti, hogy mi történjen legközelebb: egy modell meghívása, egy eszköz használata vagy a munka delegálása. A futtatókörnyezet az a környezet, amely végrehajtja ezeket a lépéseket.

Válaszd külön ezt a kérdést az 1. leckében szereplő, viselkedésen alapuló ügynöktípusoktól. Egy célalapú utazási asszisztens több különböző Microsoft-platformot is használhat. Itt azt választod ki, hogyan építsd fel és futtasd az ügynököt, nem pedig a célját változtatod meg. Először döntsd el, mennyire szeretnéd te irányítani az ügynök végrehajtását, majd hasonlítsd össze a platformlehetőségeket.

### Microsoft 365 Copilot

Ha a felhasználóid a Microsoft 365 Copilotban dolgoznak, választhatsz a Copilot saját motorjának kibővítése és egy saját motorral rendelkező ügynök csatlakoztatása között. Mindkét megközelítéssel oda viheted az ügynököt, ahol az emberek dolgoznak; a fontos különbség az, hogy ki irányítja a modelleket és a vezénylést.

| Típus | Mi ez? | Ki futtatja? | Ezzel hozd létre |
| --- | --- | --- | --- |
| Deklaratív ügynök | Saját utasításaidat, tudásodat és műveleteidet adja hozzá a Copilot vezénylőjéhez és modelljeihez. Örökli a Microsoft 365 biztonsági, megfelelőségi és felelős AI-követelményeit. | A motort a Microsoft futtatja a Microsoft 365-ben. Nincs szükség további ügynöküzemeltetésre. | Agent Builder vagy Copilot Studio; a Work IQ Dev Tools az aktuális ajánlás a támogatott, professzionális kódolást igénylő forgatókönyvekhez. |
| Egyéni motorral rendelkező ügynök | Lehetővé teszi, hogy kiválaszd a modelleket, a vezénylést, a tudást és a készségeket összetett, autonóm vagy ügynökök közötti forgatókönyvekhez. | Az általad választott motor a Copilot beépített vezénylésén kívül fut. Az egyéni megoldásokat a Microsoft 365-ön kívül kell üzemeltetned; a Copilot Studio felügyelt lehetőséget biztosít. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne csak az alapján válassz, hogy melyik alkalmazásban jelenik meg az ügynök. A Teams- vagy Outlook-élmény önmagában nem jelenti azt, hogy deklaratív ügynökről van szó. Ha saját modellekre és vezénylésre van szükséged az élmény mögött, inkább egyéni motorral rendelkező ügynököt válassz. Egyéni motor használatakor azért is te felelsz, hogy a megoldásod megfeleljen a biztonsági, megfelelőségi és felelős AI-követelményeknek.

### Microsoft Foundry Agent Service

Az Azure-ban a Foundry Agent Service hasonló választást kínál a konfiguráció és a kód között. Válassz promptügynököt, ha az utasítások, egy modell és az eszközök leírják, amire szükséged van. Válassz üzemeltetett ügynököt, ha az alkalmazásodnak kell biztosítania a keretrendszert és a vezénylést.

| Típus | Mi ez? | Ki futtatja? | Akkor válaszd, ha |
| --- | --- | --- | --- |
| Promptügynök | A modell, az utasítások és az eszközök verziózott konfigurációja, amelyet a Responses API-n keresztül lehet meghívni. | A vezénylést és a futtatókörnyezetet a Foundry biztosítja. | A leggyorsabb megoldást szeretnéd vezénylőkód üzembe helyezése nélkül. |
| Promptügynök Microsoft Copilot harness-szel (előzetes verzió) | Ugyanaz a promptügynök-típus, opcionális, felügyelt harness-futtatókörnyezettel. | A Foundry futtatja a harness-t és annak elkülönített munkaterületét. | Támogatott többlépéses fájl-, eszköz- vagy készségmunkára van szükséged, és elfogadod az előzetes verzió korlátozásait. |
| Hangalapú promptügynök | Valós idejű hangügynök, amely a Voice Live-on keresztül csatlakozik. | A hangvezénylést a Foundry kezeli. | Beszédalapú interakciókra van szükséged a hangvezénylés saját üzemeltetése nélkül. |
| Üzemeltetett ügynök | A saját kódod és keretrendszered, például a Microsoft Agent Framework vagy a LangGraph, konténerben fut. | Az ügynöklogika a te felelősséged; a Foundry biztosítja a végpontot, az identitást, a skálázást és a megfigyelhetőséget. | Saját keretrendszerre, állapotra, middleware-re vagy többügynökös vezénylésre van szükséged. Ez a kurzus Agent Framework-kódjának üzembe helyezési módja. |

A Foundry meghívásához nem kell mentett ügynök. Hívd meg közvetlenül a Responses API-t, ha az alkalmazásod minden kérésnél megadja a modellt, az utasításokat és az eszközöket. Ezt a lehetőséget különítsd el a mentett promptügynöktől: az ügynök definíciója az alkalmazásodban található, nem pedig egy verziózott Foundry-ügynökerőforrásban.

> [!NOTE]
> A Foundry deklaratív munkafolyamatait (előzetes verzió) 2026. december 1-jén kivezetik. Helyettük használj kódalapú vezénylést a Microsoft Agent Frameworkkel. Ez a kivezetés nem érinti az üzemeltetett ügynökök kódalapú vezénylését. Lásd a [munkafolyamatok migrációjára vonatkozó útmutatót](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — futtatókörnyezet, nem új ügynöktípus

A harness a modell körüli motor, amely futtatja az ügynök ciklusát. A **Microsoft Copilot harness (előzetes verzió)** futásidőben dönti el a következő lépést, meghívja az eszközöket, alkalmazza a készségeket, elkülönített környezetben dolgozik a fájlokkal, és részfeladatokat delegál alügynököknek. A ciklust és az elkülönített környezetet a Microsoft futtatja; te biztosítod a tudást, a készségeket és az eszközöket.

**A Foundryban (nyilvános előzetes verzió)** a 2026. október 28-án bejelentett harness a promptügynökök opcionális futtatókörnyezete. Az erőforrásod továbbra is promptügynök marad, és továbbra is a Responses API-n keresztül hívod meg. Ennek a futtatókörnyezetnek a kiválasztása nem alakítja az ügynöködet üzemeltetett ügynökké.

Beépített fájlrendszer-, shell-, webes adatlekérési és alügynökeszközöket, továbbá támogatott MCP-eszközöket és mappákba csomagolt újrafelhasználható készségeket ad hozzá `SKILL.md` használatával. Minden beszélgetés külön, elkülönített munkaterületet kap. Kapcsold ezt az ötletet a [kontextustervezéshez a 12. leckében](../12-context-engineering/README.md): a készségek újrafelhasználható eljárásokat és a munkához szükséges kiegészítő kontextust biztosítanak az ügynöknek.

**A Copilot Studióban (előzetes verzió)** a harness a standard harness alternatívája. A beszélgetési témák explicit megadásának szerkesztése helyett természetes nyelven írd le az ügynököt. A készségek helyettesítik a prompteszközöket, a hookok a témákat, a kódértelmező pedig beépített. A memória (előzetes verzió) korábbi interakciókból származó kontextust ad hozzá; az alapul szolgáló memóriakoncepciókért tekintsd át a [13. leckét](../13-agent-memory/README.md). Ezen ügynökök létrehozása, tesztelése, értékelése és használata használatalapú számlázással Copilot-kreditek felhasználásával járhat.

A választás előtt ellenőrizd az előzetes verzió korlátait. A Foundryban csak az ügynök létrehozásakor válaszd ki a harness-t; meglévő ügynök esetében nem válthatsz át rá, és a saját modell használata nem támogatott. A Copilot Studióban szintén létrehozáskor kell választani, de a jelenlegi dokumentáció szerint standard harness-t használó ügynökből létrehozható harness-alapú ügynök; a visszaállítás nem támogatott. Ne feltételezd, hogy a két platformon azonosak a migrációs lehetőségek. A Microsoft éles számítási feladatokhoz nem ajánlja a Foundry harness előzetes verzióját.

### Melyiket válasszam?

> K: Az ügynököm a Teamsben vagy az Outlookban jelenik meg, és azt szeretném, hogy mindent a Microsoft futtasson.
>
> V: Válassz deklaratív ügynököt a Microsoft 365 Copilot motorjával.

> K: A lehető leggyorsabban szeretnék egy felügyelt ügynököt az Azure-ban.
>
> V: Kezdj egy Foundry promptügynökkel.

> K: A promptügynökömnek többlépéses fájl-, eszköz- és készségmunkára van szüksége, és megfelel az előzetes verzió.
>
> V: Fontold meg a Microsoft Copilot harness-t használó promptügynököt (előzetes verzió).

> K: Saját keretrendszerre, állapotra, middleware-re vagy többügynökös vezénylésre van szükségem.
>
> V: Válassz Foundry-üzemeltetett ügynököt.

> K: Saját modellekre és vezénylésre van szükségem, de a felhasználók a Microsoft 365 Copilotban találkoznak az ügynökkel.
>
> V: Válassz egyéni motorral rendelkező ügynököt.

Ökölszabály: **Azt szeretnéd, hogy a Microsoft működtesse az „agyat”? Deklaratív vagy promptügynök. Saját magad irányítanád az „agyat”? Egyéni motorral rendelkező vagy üzemeltetett ügynök.** Itt az „agy” a vezénylést jelenti, nem csupán a modell kiválasztását.

### Tudásellenőrzés

**1. Új ügynöktípus a Microsoft Copilot harness?**

<details>
<summary>Válasz</summary>

Nem. Futtatókörnyezeti lehetőség; a Foundry promptügynök továbbra is promptügynök marad.
</details>

**2. Melyik Foundry-ügynöktípus helyezi üzembe a Microsoft Agent Framework kódját?**

<details>
<summary>Válasz</summary>

Az üzemeltetett ügynök.
</details>

**3. Melyik Microsoft 365-ügynöktípus használja a Copilot saját vezénylőjét?**

<details>
<summary>Válasz</summary>

A deklaratív ügynök.
</details>

## Közvetlenül integrálhatom a meglévő Azure-ökoszisztéma-eszközeimet, vagy különálló megoldásokra van szükségem?

A válasz igen: közvetlenül integrálhatod meglévő Azure-ökoszisztéma-eszközeidet, különösen a Microsoft Foundry Agent Service-szel, mivel úgy építették fel, hogy zökkenőmentesen működjön együtt más Azure-szolgáltatásokkal. Integrálhatod például a Binget, az Azure AI Searchöt és az Azure Functions szolgáltatást. A Microsoft Foundryval is szorosan integrálható.

A Microsoft Agent Framework az Azure-szolgáltatásokkal is integrálható a `FoundryChatClient` és az Azure Identity révén, így közvetlenül az ügynök eszközeiből hívhatsz meg Azure-szolgáltatásokat.

## Mintakódok

A Foundry-jegyzetfüzethez végezd el a [kurzus beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup). A különálló Azure OpenAI-jegyzetfüzet közvetlenül hív meg egy modellt; az ottani sikeres futtatás nem ellenőrzi a Foundry-projekthez való hozzáférést.

- Portálgyakorlat: [Ügynök létrehozása a Microsoft Foundryban](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Foundry promptügynök létrehozása és meghívása a Copilot harness-szel (előzetes verzió)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Üzemeltetett Agent Framework-ügynök üzembe helyezése](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## További kérdéseid vannak az AI-ügynökök keretrendszereiről?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), találkozz más tanulókkal, vegyél részt fogadóórákon, és kapj választ az AI-ügynökökkel kapcsolatos kérdéseidre.

## Hivatkozások

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">A Microsoft 365 Copilot deklaratív és egyéni motorral rendelkező ügynökeinek összehasonlítása</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">A Microsoft Foundry Agent Service áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptügynökök a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Üzemeltetett ügynök üzembe helyezése</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework üzemeltetettügynök-mintapélda</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">A Microsoft Copilot harness használata promptügynökökkel (előzetes verzió)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">A Microsoft Copilot harness bejelentése a Foundryban (2026. október 28.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness a Copilot Studióban (előzetes verzió)</a>

## Előző lecke

[Bevezetés az AI-ügynökökbe és az ügynökök felhasználási eseteibe](../01-intro-to-ai-agents/README.md)

## Következő lecke

[Az ügynöki tervezési minták megértése](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->