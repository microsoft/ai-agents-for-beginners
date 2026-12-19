[![AI-ügynök-keretrendszerek felfedezése](../../../translated_images/hu/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Az AI-ügynök-keretrendszerek felfedezése

Az AI-ügynök-keretrendszerek olyan szoftverplatformok, amelyek egyszerűbbé teszik az AI-ügynökök létrehozását, üzembe helyezését és kezelését. Ezek a keretrendszerek előre elkészített összetevőket, absztrakciókat és eszközöket kínálnak, amelyek gördülékenyebbé teszik az összetett AI-rendszerek fejlesztését.

Ezek a keretrendszerek szabványos megközelítéseket biztosítanak az AI-ügynökök fejlesztése során felmerülő gyakori kihívások kezelésére, így a fejlesztők az alkalmazásaik egyedi aspektusaira összpontosíthatnak. Növelik az AI-rendszerek építésének skálázhatóságát, hozzáférhetőségét és hatékonyságát.

## Bevezetés 

Ez a lecke a következő témákat tárgyalja:

- Mik azok az AI-ügynök-keretrendszerek, és milyen lehetőségeket teremtenek a fejlesztők számára?
- Hogyan használhatják a csapatok ezeket az ügynökök képességeinek gyors prototípus-készítésére, továbbfejlesztésére és javítására?
- Miben különböznek a Microsoft által létrehozott keretrendszerek és eszközök, például a (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> és a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Integrálhatom közvetlenül a meglévő Azure-ökoszisztémám eszközeit, vagy önálló megoldásokra van szükségem?
- Mi az a Microsoft Foundry Agent Service, és miben segít nekem?
- Melyik Microsoft-ügynöktípus felel meg az igényeidnek, és hogyan változtatja meg a Microsoft Copilot harness (előzetes verziója) a futtatókörnyezetet?

## Tanulási célok

A lecke célja, hogy segítsen megérteni a következőket:

- Az AI-ügynök-keretrendszerek szerepe az AI-fejlesztésben.
- Az AI-ügynök-keretrendszerek használata intelligens ügynökök létrehozására.
- Az AI-ügynök-keretrendszerek által biztosított főbb képességek.
- A Microsoft Agent Framework és a Microsoft Foundry Agent Service közötti különbségek.
- Hogyan válassz Microsoft-ügynöktípust az alapján, hogy ki kezeli a vezénylést és a futtatókörnyezetet, és hogyan különböztesd meg az ügynöktípust a Microsoft Copilot harness (előzetes verziójától).

## Mik azok az AI-ügynök-keretrendszerek, és mit tesznek lehetővé a fejlesztők számára?

A hagyományos AI-keretrendszerek többek között a következő módokon segíthetnek az AI alkalmazásokba való integrálásában és azok továbbfejlesztésében:

- **Személyre szabás**: Az AI elemezheti a felhasználói viselkedést és preferenciákat, hogy személyre szabott ajánlásokat, tartalmakat és élményeket nyújtson.
Példa: Az olyan streaming szolgáltatások, mint a Netflix, mesterséges intelligenciát használnak arra, hogy a megtekintési előzmények alapján filmeket és sorozatokat ajánljanak, növelve ezzel a felhasználói elköteleződést és elégedettséget.
- **Automatizálás és hatékonyság**: Az AI automatizálhatja az ismétlődő feladatokat, egyszerűsítheti a munkafolyamatokat és javíthatja a működési hatékonyságot.
Példa: Az ügyfélszolgálati alkalmazások AI-alapú chatbotokkal kezelik a gyakori kérdéseket, csökkentve a válaszidőt, és lehetővé téve, hogy az ügyintézők az összetettebb ügyekre összpontosítsanak.
- **Továbbfejlesztett felhasználói élmény**: Az AI olyan intelligens funkciókkal javíthatja az általános felhasználói élményt, mint a hangfelismerés, a természetesnyelv-feldolgozás és a prediktív szövegbevitel.
Példa: Az olyan virtuális asszisztensek, mint a Siri és a Google Assistant, AI segítségével értelmezik és hajtják végre a hangutasításokat, így a felhasználók könnyebben léphetnek kapcsolatba az eszközeikkel.

### Ez mind remekül hangzik, ugye? Akkor miért van szükségünk AI-ügynök-keretrendszerre?

Az AI-ügynök-keretrendszerek többet nyújtanak az egyszerű AI-keretrendszereknél. Olyan intelligens ügynökök létrehozását teszik lehetővé, amelyek meghatározott célok elérése érdekében kapcsolatba léphetnek a felhasználókkal, más ügynökökkel és a környezetükkel. Ezek az ügynökök önállóan viselkedhetnek, döntéseket hozhatnak, és alkalmazkodhatnak a változó körülményekhez. Nézzünk meg néhány, az AI-ügynök-keretrendszerek által biztosított fontos képességet:

- **Ügynökök közötti együttműködés és koordináció**: Lehetővé teszik több AI-ügynök létrehozását, amelyek együttműködhetnek, kommunikálhatnak és összehangolhatják a munkájukat összetett feladatok megoldása érdekében.
- **Feladatautomatizálás és -kezelés**: Lehetővé teszik a többlépéses munkafolyamatok automatizálását, a feladatok delegálását és az ügynökök közötti dinamikus feladatkezelést.
- **Kontextusértelmezés és alkalmazkodás**: Az ügynökök képessé válnak a kontextus értelmezésére, a változó környezethez való alkalmazkodásra és a valós idejű információkon alapuló döntéshozatalra.

Összefoglalva: az ügynökök segítségével többet érhetsz el, magasabb szintre emelheted az automatizálást, és intelligensebb rendszereket hozhatsz létre, amelyek képesek alkalmazkodni a környezetükhöz és tanulni abból.

## Hogyan készítsünk gyorsan prototípust, fejlesszük tovább és javítsuk az ügynök képességeit?

Ez gyorsan változó terület, de a legtöbb AI-ügynök-keretrendszerben vannak közös elemek, amelyek segíthetik a gyors prototípus-készítést és továbbfejlesztést: moduláris összetevők, együttműködési eszközök és valós idejű tanulás. Nézzük meg ezeket:

- **Használj moduláris összetevőket**: Az AI SDK-k előre elkészített összetevőket kínálnak, például AI- és memóriacsatlakozókat, természetes nyelvvel vagy kódpluginekkel történő függvényhívást, prompt-sablonokat és egyebeket.
- **Használd ki az együttműködési eszközöket**: Hozz létre meghatározott szerepkörökkel és feladatokkal rendelkező ügynököket, hogy tesztelhesd és továbbfejleszthesd az együttműködési munkafolyamatokat.
- **Tanulj valós időben**: Vezess be visszacsatolási ciklusokat, amelyekben az ügynökök tanulnak az interakciókból, és dinamikusan módosítják a viselkedésüket.

### Használj moduláris összetevőket

Az olyan SDK-k, mint a Microsoft Agent Framework, előre elkészített összetevőket kínálnak, például AI-csatlakozókat, eszközdefiníciókat és ügynökkezelést.

**Hogyan használhatják ezeket a csapatok?**: A csapatok gyorsan összeállíthatják ezekből az összetevőkből a működő prototípust anélkül, hogy mindent elölről kellene kezdeniük, így gyors kísérletezésre és továbbfejlesztésre nyílik lehetőség.

**Hogyan működik a gyakorlatban?**: Használhatsz egy előre elkészített elemzőt a felhasználói bemenetekből származó információk kinyerésére, egy memóriamodult az adatok tárolására és lekérésére, valamint egy promptgenerátort a felhasználókkal való interakcióhoz – mindezt anélkül, hogy ezeket az összetevőket a nulláról kellene megépítened.

**Példakód**. Nézzünk meg egy példát arra, hogyan használhatod a Microsoft Agent Frameworköt a `FoundryChatClient` modellel, hogy eszközhívással válaszoljon a felhasználói bemenetekre:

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

A példából látható, hogyan használhatsz előre elkészített elemzőt a felhasználói bemenetből származó fontos információk – például egy repülőjegy-foglalási kérelem indulási helyének, úti céljának és dátumának – kinyerésére. Ez a moduláris megközelítés lehetővé teszi, hogy a magas szintű logikára összpontosíts.

### Használd ki az együttműködési eszközöket

Az olyan keretrendszerek, mint a Microsoft Agent Framework, megkönnyítik az együttműködésre képes, több ügynök létrehozását.

**Hogyan használhatják ezeket a csapatok?**: A csapatok meghatározott szerepkörökkel és feladatokkal rendelkező ügynököket tervezhetnek, így tesztelhetik és továbbfejleszthetik az együttműködési munkafolyamatokat, valamint javíthatják a rendszer általános hatékonyságát.

**Hogyan működik a gyakorlatban?**: Létrehozhatsz egy ügynökökből álló csapatot, amelyben mindegyik ügynök egy speciális feladatot lát el, például adatlekérést, elemzést vagy döntéshozatalt. Az ügynökök kommunikálhatnak és megoszthatják egymással az információkat egy közös cél elérése érdekében, például egy felhasználói kérdés megválaszolására vagy egy feladat elvégzésére.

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

Az előző kódból látható, hogyan hozhatsz létre olyan feladatot, amelyben több ügynök együttműködve elemzi az adatokat. Minden ügynök egy adott funkciót lát el, a feladat pedig az ügynökök összehangolásával éri el a kívánt eredményt. A speciális szerepkörű, dedikált ügynökök létrehozásával növelheted a feladatvégzés hatékonyságát és teljesítményét.

### Tanulj valós időben

A fejlett keretrendszerek valós idejű kontextusértelmezési és alkalmazkodási képességeket biztosítanak.

**Hogyan használhatják ezeket a csapatok?**: A csapatok olyan visszacsatolási ciklusokat vezethetnek be, amelyekben az ügynökök tanulnak az interakciókból, és dinamikusan módosítják viselkedésüket, így képességeik folyamatosan fejlődnek és finomodnak.

**Hogyan működik a gyakorlatban?**: Az ügynökök elemezhetik a felhasználói visszajelzéseket, a környezeti adatokat és a feladatok eredményeit, hogy frissítsék tudásbázisukat, módosítsák döntéshozatali algoritmusaikat, és idővel javítsák a teljesítményüket. Ez az iteratív tanulási folyamat lehetővé teszi az ügynökök számára, hogy alkalmazkodjanak a változó körülményekhez és a felhasználói preferenciákhoz, növelve a rendszer általános hatékonyságát.

## Miben különbözik a Microsoft Agent Framework a Microsoft Foundry Agent Service-től?

Sokféleképpen összehasonlíthatjuk ezt a két megközelítést, de nézzünk meg néhány fontos különbséget a kialakításuk, képességeik és célzott felhasználási területeik szempontjából:

## Microsoft Agent Framework (MAF)

A Microsoft Agent Framework SDK-kat biztosít ügynökök és többügynökös munkafolyamatok létrehozásához. `FoundryChatClient` az alkalmazásodat egy Foundry-projektben üzembe helyezett modellhez kapcsolja; nem hoz létre és nem tesz közzé Foundry által kezelt ügynököt. A kód és az eszközök a hívó folyamatban futnak, az Azure-identitás pedig kulcs nélküli hozzáférést biztosít.

**Felhasználási területek**: Éles használatra kész AI-ügynökök létrehozása eszközhasználattal, többlépéses munkafolyamatokkal és vállalati integrációs forgatókönyvekkel.

Íme a Microsoft Agent Framework néhány fontos alapfogalma:

- **Ügynökök**. `FoundryChatClient` az a modellügyfél. A meghívása `provider.as_agent()` létrehoz egy Agent Framework-ügynököt az alkalmazásodban, névvel, utasításokkal és eszközökkel konfigurálva. Az ügynök képes a következőkre:
  - **Felhasználói üzenetek feldolgozása** és válaszok létrehozása a Foundry-projektedben üzembe helyezett modell használatával.
  - **Eszközök meghívása** automatikusan, a beszélgetés kontextusa alapján.
  - **Beszélgetés folytatása** amikor az alkalmazásod ugyanazt a szálat használja újra.

  Az alábbi kódrészlet bemutatja, hogyan hozhatsz létre ügynököt:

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

- **Eszközök**. A keretrendszer támogatja olyan eszközök Python-függvényekként való definiálását, amelyeket az ügynök automatikusan meghívhat. Az eszközöket az ügynök létrehozásakor kell regisztrálni:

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

- **Több ügynök koordinálása**. Létrehozhatsz különböző szakterületekre specializálódott ügynököket, és összehangolhatod a munkájukat:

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

- **Azure-identitásintegráció**. A keretrendszer a következőt használja: `AzureCliCredential` (vagy `DefaultAzureCredential`) a biztonságos, kulcs nélküli hitelesítéshez, így nincs szükség az API-kulcsok közvetlen kezelésére.

## Microsoft Foundry Agent Service

A Microsoft Foundry Agent Service (korábbi nevén Azure AI Agent Service) egy felügyelt platform ügynökök létrehozására, üzembe helyezésére és skálázására. Támogatja a promptügynököket, a hangalapú promptügynököket és a hosztolt ügynököket, valamint a Microsoft Foundry által támogatott modelleket és eszközöket.

A Foundry identitáskezelést, skálázást és megfigyelhetőséget biztosít. Az ügynöktípus kiválasztása határozza meg, hogy a Foundry kezeli-e a vezénylést, vagy a saját ügynökkódodat futtatja.

A fő Python-jegyzetfüzet a kernelben futtatja az ügynököt, és kéréseket küld a projekt Responses API-jának. Ha inkább a Foundryban szeretnéd futtatni az ügynököt, hozz létre egy felügyelt promptügynököt, vagy telepítsd a keretrendszerkódodat hosztolt ügynökként.

### Felügyelt promptügynök létrehozása

A(z) `provider.as_agent()`, `project.agents.create_version()` verziózott definíciót ment a projektedbe. Ez a példa a [Kurzus beállítása](../00-course-setup/README.md)részben megadott konfigurációt használja. Ugyanabban a beszélgetésben két kérdést tesz fel egy menüasszisztensnek, majd törli a létrehozott beszélgetést és verziót.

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

A harness egy opcionális futtatókörnyezet az alábbihoz: **új promptügynök**, nem egy másik ügynöktípus. Futtasd a [harness létrehozási és meghívási példáját](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a repository gyökérkönyvtárából, miután elvégezted a [Kurzus beállítása](../00-course-setup/README.md)lépéseit. A(z) `.env`projektvégpontot és modelltelepítést használja, egyedi nevű promptügynököt hoz létre, egy ügynökhöz rendelt Responses-ügyfélen keresztül hívja meg, majd törli a beszélgetést és az ügynököt.

A példa arra kéri a harness-t, hogy hozzon létre és olvasson be egy kitalált útitervet a saját, elkülönített munkaterületén. A beépített munkaterületi eszközök alapértelmezés szerint engedélyezettek, de a modellek és eszközök elérhetősége a projekt régiójától és a szolgáltatási szabályzattól függ. A projekthez szükség van a(z) **Foundry User**, szerepkörre, a modellnek pedig támogatnia kell a következtetést és az eszközhívást egy, a harness-t támogató régióban. Az előzetes verzió funkciói változhatnak, és a Microsoft nem javasolja a Foundry harness előzetes verziójának éles használatát. A harness használatához explicit beszélgetésre és az ügynökhöz rendelt végpontra van szükség; ne helyettesítsd a projekt szintű Responses-végponttal vagy a következővel: `previous_response_id`.

### Hosztolt ügynök üzembe helyezése

A hosztolt ügynök a Foundryban futtatja a keretrendszerkódodat. A fenti promptügynök-példával ellentétben ez az útvonal becsomagolja és üzembe helyezi az alkalmazáskódot, és szükség van a **Foundry Project Manager** szerepkörre, egy kompatibilis projekthez tartozó/modellre, valamint a hosztolt ügynök előfeltételeire, például az Application Insights szolgáltatásra. Kövesd a(z) [hosztolt ügynökök gyorsútmutatóját](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) és a hozzá tartozó [Microsoft Agent Framework Responses-példát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) az aktuális, végpontok közötti létrehozási, üzembe helyezési, meghívási és takarítási munkafolyamathoz.

A meglévő [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) bemutatja, hogyan szolgálhatja ki a keretrendszerkód helyben a Responses-protokollt; ez önmagában nem jelent Foundry-üzembe helyezést. Lásd még: [Lesson 16](../16-deploying-scalable-agents/README.md) az éles üzembe helyezési mintákért.

### Alapfogalmak

- **Ügynökverzió**: a Foundryban tárolt modell, utasítások és eszközök. Ha név alapján hivatkozol az ügynökre, a szolgáltatás minden fordulóban ezt a definíciót használja.
- **Beszélgetés**: a szolgáltatás oldalán tárolt előzmény, amelyet mindkét hívás megoszt. Az azonosító újrafelhasználásával a menüasszisztens megérti, mire utal az „az”.
- **Válasz**: egy forduló eredménye, amely szöveget és eszközhívásokat is tartalmazhat. Szöveges válasz esetén olvasd be a(z) `output_text` értékét.

Lásd a(z) [Microsoft Foundry promptügynökökhöz készült gyorsútmutatóját](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) a szolgáltatás életciklusáról és a más nyelveken írt példákról.

**Felhasználási területek**: A Microsoft Foundry Agent Service olyan vállalati alkalmazásokhoz készült, amelyek biztonságos, skálázható és rugalmas AI-ügynök-üzembe helyezést igényelnek.

## Mi a különbség a két megközelítés között?
 
Valóban van átfedés a kettő között, de kialakításuk, képességeik és célzott felhasználási területeik szempontjából vannak fontos különbségek:
 
- **Microsoft Agent Framework (MAF)**: Éles használatra kész SDK AI-ügynökök létrehozásához. Egyszerűsített API-t biztosít ügynökök létrehozásához eszközhívással, beszélgetéskezeléssel és Azure-identitásintegrációval.
- **Microsoft Foundry Agent Service**: A Microsoft Foundry ügynökökhöz készült platformja és üzembe helyezési szolgáltatása. Beépített csatlakozást biztosít olyan szolgáltatásokhoz, mint az Azure OpenAI, az Azure AI Search, a Bing Search és a kódvégrehajtás.
 
Még mindig nem tudod, melyiket válaszd?

### Felhasználási területek
 
Nézzük meg néhány gyakori felhasználási területen keresztül, hogy tudunk-e segíteni:
 
> K: Éles AI-ügynökalkalmazásokat építek, és szeretnék gyorsan elkezdeni.
>

>V: A Microsoft Agent Framework remek választás. Egyszerű, Python-idiomatikus API-t biztosít a(z) `FoundryChatClient` segítségével, amellyel néhány sornyi kódban definiálhatsz eszközökkel és utasításokkal rendelkező ügynököket.

>K: Vállalati szintű üzembe helyezésre van szükségem olyan Azure-integrációkkal, mint a Search és a kódvégrehajtás.
>
> V: A Microsoft Foundry Agent Service a legjobb választás. Ez egy platformszolgáltatás, amely több modellhez, az Azure AI Searchhez, a Bing Searchhöz és az Azure Functions szolgáltatáshoz biztosít beépített képességeket. Egyszerűvé teszi az ügynökök létrehozását a Foundry Portalban, majd nagy léptékű üzembe helyezését.
 
> K: Még mindig nem értem, csak mondj egy lehetőséget
>
> V: Kezdésként hozd létre az ügynökeidet a Microsoft Agent Frameworkkel, majd használd a Microsoft Foundry Agent Service szolgáltatást, amikor éles környezetben kell üzembe helyezned és skáláznod őket. Ezzel a megközelítéssel gyorsan finomíthatod az ügynök logikáját, miközben egyértelmű utad van a vállalati üzembe helyezéshez.
 
Foglaljuk össze a fő különbségeket egy táblázatban:

| Keretrendszer | Fókusz | Alapfogalmak | Felhasználási esetek |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Egyszerűsített ügynök-SDK eszközhívással | Ügynökök, eszközök, Azure Identity | AI-ügynökök létrehozása, eszközhasználat, többlépéses munkafolyamatok |
| Microsoft Foundry Agent Service | Rugalmas modellek, vállalati biztonság, kódgenerálás, eszközhívás | Modularitás, együttműködés, folyamatok vezénylése | Biztonságos, skálázható és rugalmas AI-ügynök-üzembe helyezés |

## A Microsoft-ügynöktípusok áttekintése

A Microsoft platform szerint osztályozza az ügynököket, ezért ugyanaz a szó különböző lehetőségeket is jelölhet. Egy kérdéssel kezdd: **ki felel a vezénylésért és a futtatókörnyezetért — a Microsoft vagy te?** A vezénylés annak eldöntését jelenti, hogy mi történjen ezután: modell meghívása, eszköz használata vagy munka delegálása. A futtatókörnyezet az a környezet, amely végrehajtja ezeket a lépéseket.

Ezt a kérdést különítsd el az 01. leckében bemutatott, viselkedésen alapuló ügynöktípusoktól. Egy célalapú utazási asszisztens több különböző Microsoft-platformot is használhat. Itt azt választod ki, hogyan építed fel és futtatod az ügynököt, nem pedig a célját változtatod meg. Először döntsd el, mennyire szeretnéd kézben tartani az ügynök végrehajtását, majd hasonlítsd össze a platformlehetőségeket.

### Microsoft 365 Copilot

Ha a felhasználóid a Microsoft 365 Copilotban dolgoznak, választhatsz a Copilot saját motorjának kiterjesztése és egy saját motorral rendelkező ügynök csatlakoztatása között. Mindkét megközelítéssel ott jelenhet meg az ügynök, ahol az emberek dolgoznak; a lényeges különbség az, hogy ki vezérli a modelleket és a vezénylést.

| Típus | Mi ez? | Ki futtatja? | Mivel építhető fel? |
| --- | --- | --- | --- |
| Deklaratív ügynök | Utasításokat, tudást és műveleteket ad a Copilot vezénylőjéhez és modelljeihez. Örökli a Microsoft 365 biztonsági, megfelelőségi és felelős AI-ra vonatkozó követelményeit. | A Microsoft futtatja a motort a Microsoft 365-ben. Nincs szükség külön ügynöküzemeltetésre. | Agent Builder vagy Copilot Studio; a támogatott professzionális kódolási forgatókönyvekhez jelenleg a Work IQ Dev Tools az ajánlott. |
| Egyéni motorral rendelkező ügynök | Lehetővé teszi, hogy összetett, autonóm vagy ügynökök közötti forgatókönyvekhez te válaszd ki a modelleket, a vezénylést, a tudást és a készségeket. | A választott motor a Copilot beépített vezénylésén kívül fut. Az egyéni megoldásokat a Microsoft 365-ön kívül kell üzemeltetni; a Copilot Studio felügyelt lehetőséget biztosít. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne csak az alapján válassz, hogy melyik alkalmazásban jelenik meg az ügynök. A Teams- vagy Outlook-élmény önmagában nem jelenti azt, hogy deklaratív ügynökről van szó. Ha ehhez az élményhez saját modelleket és vezénylést szeretnél használni, fontold meg az egyéni motorral rendelkező ügynököt. Egyéni motor esetén arról is neked kell gondoskodnod, hogy a megoldásod megfeleljen a biztonsági, megfelelőségi és felelős AI-ra vonatkozó követelményeknek.

### Microsoft Foundry Agent Service

Az Azure-ban a Foundry Agent Service hasonló választást kínál a konfiguráció és a kód között. Válassz promptügynököt, ha az utasítások, a modell és az eszközök elegendők ahhoz, amit szeretnél. Válassz üzemeltetett ügynököt, ha az alkalmazásodnak kell biztosítania a keretrendszert és a vezénylést.

| Típus | Mi ez? | Ki futtatja? | Mikor érdemes választani? |
| --- | --- | --- | --- |
| Promptügynök | A modell, az utasítások és az eszközök verziózott konfigurációja, amely a Responses API-n keresztül hívható meg. | A Foundry végzi a vezénylést és biztosítja a futtatókörnyezetet. | A lehető leggyorsabb megoldást szeretnéd anélkül, hogy vezénylőkódot kellene üzembe helyezned. |
| Promptügynök Microsoft Copilot harness használatával (előzetes verzió) | Ugyanaz a promptügynöktípus, opcionális, felügyelt harness-futtatókörnyezettel. | A Foundry futtatja a harnesst és az elkülönített munkaterületét. | Támogatott, többlépéses fájl-, eszköz- vagy készségmunkára van szükséged, és elfogadod az előzetes verzió korlátait. |
| Hangalapú promptügynök | Valós idejű hangügynök, amely a Voice Live-on keresztül csatlakozik. | A Foundry kezeli a hangvezénylést. | Beszédalapú interakciókra van szükséged a hangvezénylés üzemeltetése nélkül. |
| Üzemeltetett ügynök | A kódod és a keretrendszered – például a Microsoft Agent Framework vagy a LangGraph – konténerben fut. | Az ügynöklogika a te felelősséged; a Foundry biztosítja a végpontot, az identitást, a skálázást és a megfigyelhetőséget. | Saját keretrendszerre, állapotra, köztes rétegre vagy többügynökös vezénylésre van szükséged. Ez az üzembe helyezési útvonal a kurzus Agent Framework-kódjához. |

A Foundry meghívásához nem szükséges mentett ügynök. Közvetlenül is meghívhatod a Responses API-t, ha az alkalmazásod minden kérésnél biztosítja a modellt, az utasításokat és az eszközöket. Ezt a lehetőséget különböztesd meg a mentett promptügynöktől: az ügynök definíciója az alkalmazásodban található, nem pedig egy verziózott Foundry-ügynökerőforrásban.

> [!NOTE]
> Foundry deklaratív munkafolyamatok (előzetes verzió) 2026. december 1-jén megszűnt. Helyette kódalapú vezénylést használj a Microsoft Agent Frameworkkel. Ez a megszűnés nem érinti az üzemeltetett ügynökök kódalapú vezénylését. Lásd a [munkafolyamatok migrálására vonatkozó útmutatót](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — futtatókörnyezet, nem új ügynöktípus

A harness a modell körüli motor, amely futtatja az ügynökciklust. A **Microsoft Copilot harness (előzetes verzió)** futás közben dönti el a következő lépést, hív meg eszközöket, alkalmaz készségeket, dolgozik fájlokkal egy homokozóban, és delegál feladatokat alügynököknek. A ciklust és a homokozót a Microsoft futtatja; te biztosítod a tudást, a készségeket és az eszközöket.

**A Foundryban (nyilvános előzetes verzióként)**, 2026. október 28-án bejelentették, hogy a harness a promptügynökök opcionális futtatókörnyezete. Az erőforrásod továbbra is promptügynök marad, és továbbra is a Responses API-n keresztül hívod meg. Ennek a futtatókörnyezetnek a kiválasztása nem alakítja át az ügynöködet üzemeltetett ügynökké.

Beépített fájlrendszer-, shell-, webes lekérési és alügynök-eszközöket ad a támogatott MCP-eszközök, valamint mappaként csomagolt, újrafelhasználható készségek mellé, `SKILL.md`. Minden beszélgetés külön, homokozóval elkülönített munkaterületet kap. Kapcsold ezt a gondolatot a [kontextustervezéshez a 12. leckében](../12-context-engineering/README.md): a készségek újrafelhasználható eljárásokat és a munkához szükséges kiegészítő kontextust biztosítanak az ügynöknek.

**A Copilot Studioban (előzetes verzió)**, a harness a szabványos harness alternatívája. Kifejezett beszélgetési témák létrehozása helyett természetes nyelven írd le az ügynököt. A készségek helyettesítik a prompteszközöket, a hookok a témákat, a kódértelmező pedig beépített. A memória (előzetes verzió) korábbi interakciókból származó kontextust ad hozzá; tekintsd át a [13. leckét](../13-agent-memory/README.md) az alapul szolgáló memóriakoncepciókért. Ezeknek az ügynököknek a létrehozása, tesztelése, értékelése és használata a használatalapú számlázás keretében Copilot-kreditekbe kerülhet.

Mielőtt ezt választod, ellenőrizd az előzetes verzió korlátait. A Foundryban csak az ügynök létrehozásakor válaszd ki a harnesst; meglévő ügynök nem állítható át, és a saját modell használata nem támogatott. A Copilot Studioban szintén létrehozáskor kell választanod, de a jelenlegi dokumentáció szerint szabványos harness használatával működő ügynökből létrehozható harness-alapú ügynök; visszaalakítás nem támogatott. Ne feltételezd, hogy a két platform migrációs lehetőségei megegyeznek. A Microsoft nem javasolja a Foundry harnessének előzetes verzióját éles számítási feladatokhoz.

### Melyiket válasszam?

> K: Az ügynököm a Teamsben vagy az Outlookban működik, és azt szeretném, hogy mindent a Microsoft futtasson.
>
> V: Válassz deklaratív ügynököt a Microsoft 365 Copilot motorjával.

> K: A lehető leggyorsabban szeretnék szabályozott ügynököt az Azure-ban.
>
> V: Kezdj egy Foundry promptügynökkel.

> K: A promptügynökömnek többlépéses fájl-, eszköz- és készségmunkára van szüksége, és megfelel az előzetes verzió.
>
> V: Fontold meg a Microsoft Copilot harnesst használó promptügynököt (előzetes verzió).

> K: Saját keretrendszerre, állapotra, köztes rétegre vagy többügynökös vezénylésre van szükségem.
>
> V: Válassz Foundry-üzemeltetett ügynököt.

> K: Saját modellekre és vezénylésre van szükségem, de a felhasználók a Microsoft 365 Copilotban találkoznak az ügynökkel.
>
> V: Válassz egyéni motorral rendelkező ügynököt.

Ökölszabály: **Azt szeretnéd, hogy a Microsoft működtesse az „agyat”? Deklaratív vagy promptügynök. Saját magad szeretnéd irányítani az „agyat”? Egyéni motorral rendelkező vagy üzemeltetett ügynök.** Itt az „agy” a vezénylést jelenti, nem pusztán a modell kiválasztását.

### Ellenőrző kérdések

**1. Új ügynöktípus a Microsoft Copilot harness??**

<details>
<summary>Válasz</summary>

Nem. Ez futtatókörnyezeti lehetőség; a Foundry promptügynök továbbra is promptügynök marad.
</details>

**2. Melyik Foundry-ügynöktípus helyezi üzembe a Microsoft Agent Framework-kódot??**

<details>
<summary>Válasz</summary>

Az üzemeltetett ügynök.
</details>

**3. Melyik Microsoft 365-ügynöktípus használja a Copilot saját vezénylőjét??**

<details>
<summary>Válasz</summary>

A deklaratív ügynök.
</details>

## Közvetlenül integrálhatom a meglévő Azure-ökoszisztéma-eszközeimet, vagy önálló megoldásokra van szükségem?

Igen, közvetlenül integrálhatod a meglévő Azure-ökoszisztéma-eszközeidet, különösen a Microsoft Foundry Agent Service szolgáltatással, amelyet úgy alakítottak ki, hogy zökkenőmentesen együttműködjön más Azure-szolgáltatásokkal. Integrálhatod például a Binget, az Azure AI Searchöt és az Azure Functions szolgáltatást. A Microsoft Foundryval is szorosan integrálható.

A Microsoft Agent Framework az Azure-szolgáltatásokkal is integrálható a `FoundryChatClient` és az Azure Identity révén, így közvetlenül az ügynök eszközeiből hívhatsz meg Azure-szolgáltatásokat.

## Példakódok

A Foundry-jegyzetfüzethez végezd el a [kurzus beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup). A különálló Azure OpenAI-jegyzetfüzet közvetlenül hív meg egy modellt; az ottani sikeres futtatás nem ellenőrzi a Foundry-projekthez való hozzáférést.

- Portálgyakorlat: [Ügynök létrehozása a Microsoft Foundryban](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Foundry promptügynök létrehozása és meghívása a Copilot harness használatával (előzetes verzió)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Üzemeltetett Agent Framework-ügynök üzembe helyezése](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## További kérdéseid vannak az AI-ügynökök keretrendszereiről?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D) hogy találkozz más tanulókkal, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

## Hivatkozások

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">A Microsoft 365 Copilot deklaratív és egyéni motorral rendelkező ügynökeinek összehasonlítása</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">A Microsoft Foundry Agent Service áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptügynökök a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Üzemeltetett ügynök üzembe helyezése</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">A Microsoft Agent Framework üzemeltetettügynök-mintája</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">A Microsoft Copilot harness használata promptügynökökkel (előzetes verzió)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">A Microsoft Copilot harness bejelentése a Foundryban (2026. október 28.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness a Copilot Studioban (előzetes verzió)</a>

## Előző lecke

[Bevezetés az AI-ügynökökbe és az ügynökök felhasználási eseteibe](../01-intro-to-ai-agents/README.md)

## Következő lecke

[Az ügynöki tervezési minták megértése](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->