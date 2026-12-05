[![Prozkoumávání rámců AI agentů](../../../translated_images/cs/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknutím na obrázek výše si můžete prohlédnout video této lekce)_

# Prozkoumejte rámce AI agentů

Rámce AI agentů jsou softwarové platformy navržené k usnadnění tvorby, nasazení a správy AI agentů. Tyto rámce poskytují vývojářům předpřipravené komponenty, abstrakce a nástroje, které zjednodušují vývoj složitých AI systémů.

Tyto rámce pomáhají vývojářům zaměřit se na jedinečné aspekty jejich aplikací tím, že poskytují standardizované přístupy k běžným výzvám ve vývoji AI agentů. Zlepšují škálovatelnost, přístupnost a efektivitu při budování AI systémů.

## Úvod

Tato lekce bude obsahovat:

- Co jsou rámce AI agentů a čeho umožňují vývojářům dosáhnout?
- Jak týmy mohou tyto rámce využít k rychlému prototypování, iteraci a zlepšování schopností svého agenta?
- Jaké jsou rozdíly mezi rámci a nástroji vytvořenými společností Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mohu integrovat své existující nástroje ekosystému Azure přímo, nebo potřebuji samostatná řešení?
- Co je Microsoft Foundry Agent Service a jak mi to pomáhá?
- Které typy Microsoft agentů vyhovují vašim potřebám a jak Microsoft Copilot harness (náhled) mění runtime?

## Cíle učení

Cílem této lekce je pomoci vám pochopit:

- roli rámců AI agentů ve vývoji AI.
- jak využívat rámce AI agentů k tvorbě inteligentních agentů.
- klíčové schopnosti umožněné rámci AI agentů.
- rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- jak vybírat typy Microsoft agentů podle toho, kdo vlastní orchestraci a runtime a odlišovat typ agenta od Microsoft Copilot harness (náhled).

## Co jsou rámce AI agentů a co vývojářům umožňují dělat?

Tradiční rámce AI vám pomohou integrovat AI do vašich aplikací a zlepšit tyto aplikace následujícími způsoby:

- **Personalizace**: AI může analyzovat chování a preference uživatelů, aby poskytovalo personalizovaná doporučení, obsah a zážitky.
Příklad: Streamingové služby jako Netflix používají AI k doporučování filmů a pořadů na základě historie sledování, čímž zvyšují zapojení a spokojenost uživatelů.
- **Automatizace a efektivita**: AI může automatizovat opakující se úkoly, zjednodušovat pracovní postupy a zlepšit provozní efektivitu.
Příklad: Aplikace zákaznické podpory používají chatboty poháněné AI k řešení běžných dotazů, čímž se zkracují doby odezvy a uvolňuje lidský personál pro náročnější problémy.
- **Zlepšený uživatelský zážitek**: AI může zlepšit celkový uživatelský zážitek poskytováním inteligentních funkcí, jako je rozpoznávání hlasu, zpracování přirozeného jazyka a prediktivní text.
Příklad: Virtuální asistenti jako Siri a Google Assistant používají AI k porozumění a odpovědím na hlasové příkazy, což usnadňuje uživatelům interakci se zařízeními.

### To vše zní skvěle, tak proč potřebujeme rámec AI agentů?

Rámce AI agentů představují něco víc než jen AI rámce. Jsou navrženy tak, aby umožnily tvorbu inteligentních agentů, kteří mohou komunikovat s uživateli, jinými agenty a prostředím, aby dosáhli konkrétních cílů. Tito agenti mohou vykazovat autonomní chování, rozhodovat se a přizpůsobovat se měnícím se podmínkám. Podívejme se na některé klíčové schopnosti umožněné rámci AI agentů:

- **Spolupráce a koordinace agentů**: Umožňují tvorbu více AI agentů, kteří spolu mohou pracovat, komunikovat a koordinovat se při řešení složitých úkolů.
- **Automatizace a správa úkolů**: Poskytují mechanismy pro automatizaci více krokových pracovních postupů, delegování úkolů a dynamickou správu úkolů mezi agenty.
- **Kontextuální porozumění a adaptace**: Vybavují agenty schopností chápat kontext, přizpůsobovat se měnícím se podmínkám a rozhodovat se na základě aktuálních informací.

Zjednodušeně řečeno, agenti vám umožňují dělat více, posunout automatizaci na vyšší úroveň a vytvářet inteligentnější systémy, které se mohou přizpůsobovat a učit ze svého prostředí.

## Jak rychle prototypovat, iterovat a zlepšovat schopnosti agenta?

Toto je dynamicky se měnící oblast, ale jsou zde některé věci, které jsou společné pro většinu rámců AI agentů a mohou vám pomoci rychle prototypovat a iterovat, hlavně modulární komponenty, kolaborativní nástroje a učení v reálném čase. Pojďme se na to podívat podrobněji:

- **Používejte modulární komponenty**: AI SDK nabízejí předpřipravené komponenty, jako jsou AI a paměťové konektory, volání funkcí pomocí přirozeného jazyka nebo pluginy, šablony výzev a další.
- **Využívejte kolaborativní nástroje**: Navrhujte agenty s konkrétními rolemi a úkoly, což jim umožní testovat a zlepšovat spolupráci ve workflow.
- **Učte se v reálném čase**: Implementujte smyčky zpětné vazby, kde se agenti učí z interakcí a dynamicky upravují své chování.

### Používejte modulární komponenty

SDK jako Microsoft Agent Framework nabízejí předpřipravené komponenty jako AI konektory, definice nástrojů a správu agentů.

**Jak týmy mohou tyto komponenty využít**: Týmy mohou rychle sestavit tyto komponenty k vytvoření funkčního prototypu bez nutnosti začínat od nuly, což umožňuje rychlé experimentování a iteraci.

**Jak to funguje v praxi**: Můžete použít předpřipravený parser k extrakci informací z uživatelského vstupu, paměťový modul k ukládání a načítání dat a generátor výzev k interakci s uživateli, to vše bez nutnosti stavět tyto komponenty od nuly.

**Ukázka kódu**. Podívejme se na příklad, jak můžete použít Microsoft Agent Framework s `FoundryChatClient`, aby model odpověděl na uživatelský vstup s voláním nástroje:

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

Co z tohoto příkladu vidíte, je jak můžete využít předpřipravený parser k extrakci klíčových informací z uživatelského vstupu, jako je odlet, cíl a datum žádosti o rezervaci letu. Tento modulární přístup vám umožňuje zaměřit se na logiku na vyšší úrovni.

### Využívejte kolaborativní nástroje

Rámce jako Microsoft Agent Framework usnadňují tvorbu více agentů, kteří spolu mohou pracovat.

**Jak týmy mohou tyto nástroje využít**: Týmy mohou navrhovat agenty s konkrétními rolemi a úkoly, což jim umožňuje testovat a zdokonalovat spolupráci v pracovních postupech a zlepšovat celkovou efektivitu systému.

**Jak to funguje v praxi**: Můžete vytvořit tým agentů, kde každý agent má specializovanou funkci, například získávání dat, analýzu nebo rozhodování. Tito agenti mohou komunikovat a sdílet informace, aby dosáhli společného cíle, jako je odpověď na uživatelský dotaz nebo dokončení úkolu.

**Ukázka kódu (Microsoft Agent Framework)**:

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

Co vidíte v předchozím kódu, je jak můžete vytvořit úkol zahrnující více agentů pracujících společně na analýze dat. Každý agent vykonává specifickou funkci a úkol je realizován koordinací agentů k dosažení požadovaného výsledku. Vytvářením dedikovaných agentů s specializovanými rolemi můžete zlepšit efektivitu a výkon úkolu.

### Učte se v reálném čase

Pokročilé rámce poskytují schopnosti pro porozumění kontextu a adaptaci v reálném čase.

**Jak týmy mohou tyto schopnosti využít**: Týmy mohou implementovat smyčky zpětné vazby, kde se agenti učí z interakcí a dynamicky upravují své chování, což vede k nepřetržitému zlepšování a zdokonalování schopností.

**Jak to funguje v praxi**: Agenti mohou analyzovat uživatelskou zpětnou vazbu, data o prostředí a výsledky úkolů, aby aktualizovali svůj znalostní základ, upravili algoritmy rozhodování a zlepšili výkon v čase. Tento iterativní proces učení umožňuje agentům přizpůsobovat se změnám a preferencím uživatelů, čímž se zvyšuje celková efektivita systému.

## Jaké jsou rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Existuje mnoho způsobů, jak tyto přístupy porovnat, ale podívejme se na některé klíčové rozdíly z hlediska jejich designu, schopností a cílových případů použití:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje zjednodušené SDK pro tvorbu AI agentů pomocí `FoundryChatClient`. Umožňuje vývojářům vytvářet agenty, kteří využívají Azure OpenAI modely s vestavěným voláním nástrojů, správou konverzace a podnikové bezpečností prostřednictvím identity Azure.

**Případy použití**: Tvorba produkčně připravených AI agentů s používáním nástrojů, více krokovými workflow a scénáři integrace do podniku.

Následují některé důležité klíčové koncepty Microsoft Agent Framework:

- **Agenti**. Agent je vytvořen pomocí `FoundryChatClient` a nakonfigurován se jménem, instrukcemi a nástroji. Agent může:
  - **Zpracovávat uživatelské zprávy** a generovat odpovědi pomocí Azure OpenAI modelů.
  - **Automaticky volat nástroje** na základě kontextu konverzace.
  - **Udržovat stav konverzace** přes několik interakcí.

  Zde je ukázka kódu, jak vytvořit agenta:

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

- **Nástroje**. Rámec podporuje definici nástrojů jako Python funkcí, které agent může automaticky vyvolávat. Nástroje jsou registrovány při vytváření agenta:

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

- **Koordinace více agentů**. Můžete vytvořit několik agentů se specializacemi a koordinovat jejich práci:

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

- **Integrace Azure Identity**. Rámec používá `AzureCliCredential` (nebo `DefaultAzureCredential`) pro bezpečnou autentizaci bez potřeby správy API klíčů.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dříve Azure AI Agent Service) je spravovaná platforma pro tvorbu, nasazení a škálování agentů. Podporuje prompt agenty, hlasové prompt agenty a hostované agenty s podporou modelů a nástrojů z Microsoft Foundry.

Foundry zajišťuje identitu, škálování a sledovatelnost. Volba typu agenta určuje, zda Foundry spravuje orchestraci, nebo zda provozujete vlastní agentní kód.

Tento kurz používá Microsoft Agent Framework s Foundry Agent Service V2. Nasazujte svůj kód rámce jako hostovaného agenta, když chcete hosting spravovaný Foundry.

Stav náhledu závisí na schopnosti. Microsoft Copilot harness (náhled) je volitelný runtime, nikoli stav celé služby.

Ukázky SDK a koncepty thread/run níže představují starší Agent Service API, nikoli V2 Responses API stack kurzu. Pro tento model použijte propojenou [aktuální dokumentaci prompt-agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents). Starší příklad vytváří agenta s uživatelem definovaným nástrojem:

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

### Klíčové koncepty

Microsoft Foundry Agent Service má následující klíčové koncepty:

- **Agent**. Microsoft Foundry Agent Service se integruje s Microsoft Foundry. V rámci Microsoft Foundry AI agent funguje jako „chyrá“ mikroslužba, která může odpovídat na dotazy (RAG), vykonávat akce nebo kompletně automatizovat workflow. Dosahuje toho kombinací síly generativních AI modelů s nástroji, které mu umožňují přistupovat k reálným datovým zdrojům a interagovat s nimi. Zde je příklad agenta:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    V tomto příkladu je agent vytvořen s modelem `gpt-5-mini`, jménem `my-agent` a instrukcemi `You are helpful agent`. Agent je vybaven nástroji a zdroji pro úlohy interpretace kódu.

- **Vlákno a zprávy**. Vlákno je další důležitý koncept. Reprezentuje konverzaci nebo interakci mezi agentem a uživatelem. Vlákna mohou sloužit k sledování pokroku konverzace, ukládání kontextových informací a správě stavu interakce. Zde je příklad vlákna:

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

    V předchozím kódu je vytvořeno vlákno. Následně je do vlákna odeslána zpráva. Voláním `create_and_process_run` je agent požádán, aby na vláknu vykonal práci. Nakonec jsou zprávy načteny a zaznamenány pro zobrazení odpovědi agenta. Zprávy indikují průběh konverzace mezi uživatelem a agentem. Je také důležité pochopit, že zprávy mohou být různých typů, jako je text, obrázek nebo soubor, což je výsledkem práce agenta, například obrázek nebo textová odpověď. Jako vývojář pak můžete tyto informace dále zpracovat nebo je prezentovat uživateli.

- **Integrace s Microsoft Agent Framework**. Microsoft Foundry Agent Service pracuje bezproblémově s Microsoft Agent Framework, což znamená, že můžete vytvářet agenty pomocí `FoundryChatClient` a nasazovat je přes Agent Service pro produkční scénáře.

**Případy použití**: Microsoft Foundry Agent Service je navržen pro podnikové aplikace vyžadující bezpečné, škálovatelné a flexibilní nasazení AI agentů.

## Jaký je rozdíl mezi těmito přístupy?
 
Zdá se, že se překrývají, ale existují některé klíčové rozdíly v designu, schopnostech a cílových případech použití:
 
- **Microsoft Agent Framework (MAF)**: Je produkčně připravené SDK pro vytváření AI agentů. Poskytuje zjednodušené API pro tvorbu agentů s voláním nástrojů, správou konverzace a integrací Azure identity.
- **Microsoft Foundry Agent Service**: Je platforma a nasazovací služba v Microsoft Foundry pro agenty. Nabízí vestavěnou konektivitu ke službám jako Azure OpenAI, Azure AI Search, Bing Search a spouštění kódu.
 
Stále si nejste jistí, kterou možnost zvolit?

### Případy použití
 
Podívejme se, jestli vám pomůžeme projít některé běžné případy použití:
 
> Otázka: Vytvářím produkční AI agentní aplikace a chci začít rychle
>

> Odpověď: Microsoft Agent Framework je skvělá volba. Poskytuje jednoduché, pythonické API přes `FoundryChatClient`, které vám umožní definovat agenty s nástroji a instrukcemi v několika řádcích kódu.

> Otázka: Potřebuji podnikové nasazení s integracemi Azure jako Search a spouštění kódu
>
> Odpověď: Microsoft Foundry Agent Service je nejlepší volba. Je to platformová služba, která poskytuje vestavěné schopnosti pro více modelů, Azure AI Search, Bing Search a Azure Functions. Umožňuje snadno vytvářet agenty ve Foundry Portálu a nasazovat je ve velkém měřítku.
 
> Otázka: Jsem stále zmatený, dejte mi jen jednu možnost
>
> Odpověď: Začněte s Microsoft Agent Framework k tvorbě agentů a poté použijte Microsoft Foundry Agent Service, když je potřebujete nasadit a škálovat v produkci. Tento přístup vám umožní rychle iterovat na logice agentů a mít jasnou cestu k podnikové produkci.
 
Shrňme hlavní rozdíly v tabulce:

| Rámec | Zaměření | Klíčové koncepty | Případy použití |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušené SDK agenta s voláním nástrojů | Agenti, Nástroje, Azure Identity | Tvorba AI agentů, využívání nástrojů, vícefázové pracovní postupy |
| Microsoft Foundry Agent Service | Flexibilní modely, podniková bezpečnost, generování kódu, volání nástrojů | Modularita, Spolupráce, Orchestrace procesů | Bezpečné, škálovatelné a flexibilní nasazení AI agentů |

## Rychlý přehled typů agentů Microsoft

Microsoft klasifikuje agenty podle platformy, proto stejný pojem může popisovat různé možnosti. Začněte jednou otázkou: **kdo vlastní orchestrace a runtime — Microsoft nebo vy?** Orchestrace znamená rozhodování, co se stane dále: zavolat model, použít nástroj nebo delegovat práci. Runtime je prostředí, které tyto kroky vykonává.

Tuto otázku oddělte od typů agentů založených na chování v Lekci 01. Cestovní asistent založený na cíli může používat několik různých Microsoft platforem. Zde vybíráte, jak jej vytvořit a provozovat, nikoliv měníte jeho cíl. Nejprve rozhodněte, kolik z vykonávání agenta potřebujete vlastnit, a pak porovnejte možnosti platforem.

### Microsoft 365 Copilot

Pokud vaši uživatelé pracují v Microsoft 365 Copilot, vyberte mezi rozšířením vlastní Copilot engine nebo propojením agenta s vlastním enginem. Oba přístupy mohou agenta umístit tam, kde lidé pracují; důležitý rozdíl je, kdo ovládá jeho modely a orchestraci.

| Typ | Co to je | Kdo jej provozuje | Stavba s |
| --- | --- | --- | --- |
| Deklarativní agent | Přidává vaše instrukce, znalosti a akce do Copilot orchestrátoru a modelů. Dědí bezpečnost, shodu a požadavky Responsible AI Microsoft 365. | Microsoft provozuje engine v Microsoft 365. Není potřeba další hosting agenta. | Agent Builder nebo Copilot Studio; Work IQ Dev Tools jsou aktuálně doporučeny pro podporované scénáře s pro-kódem. |
| Agent s vlastním enginem | Umožňuje zvolit modely, orchestraci, znalosti a dovednosti pro komplexní, autonomní nebo scénáře agent-agent. | Vámi zvolený engine běží mimo vestavěnou orchestraci Copilot. Vlastní řešení vyžadují hosting mimo Microsoft 365; Copilot Studio poskytuje spravovanou možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nevybírejte pouze podle aplikace, kde agent vystupuje. Zkušenost v Teams nebo Outlook automaticky neznamená deklarativního agenta. Pokud potřebujete vlastní modely a orchestraci za touto zkušeností, zvažte raději agenta s vlastním enginem. U vlastního enginu nesete i odpovědnost za zajištění bezpečnosti, shody a požadavků Responsible AI vašeho řešení.

### Microsoft Foundry Agent Service

V Azure nabízí Foundry Agent Service podobný výběr mezi konfigurací a kódem. Zvolte prompt agenta, pokud instrukce, model a nástroje popisují, co potřebujete. Zvolte hostovaného agenta, pokud vaše aplikace potřebuje dodat framework a orchestraci.

| Typ | Co to je | Kdo jej provozuje | Vyberte, když |
| --- | --- | --- | --- |
| Prompt agent | Verzionovaná konfigurace modelu, instrukcí a nástrojů, volaná přes Responses API. | Foundry provozuje orchestraci a runtime. | Chcete nejrychlejší cestu bez nasazování kódu orchestrací. |
| Hlasový prompt agent | Agent s hlasovým projevem v reálném čase připojený přes Voice Live. | Foundry řídí hlasovou orchestraci. | Potřebujete mluvené interakce bez hostování hlasové orchestrace. |
| Hostovaný agent | Váš kód a framework, například Microsoft Agent Framework nebo LangGraph, běžící v kontejneru. | Vlastníte logiku agenta; Foundry poskytuje endpoint, identitu, škálování a pozorovatelnost. | Potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů. Toto je cesta nasazení kódu Agent Framework kurzu. |

Volání Foundry nevyžaduje uloženého agenta. Zavolejte přímo Responses API, pokud vaše aplikace dodává model, instrukce a nástroje v každém požadavku. Tuto možnost oddělte od uloženého prompt agenta: definice agenta žije ve vaší aplikaci, nikoliv ve verzovaném Foundry zdroji agenta.

> [!NOTE]
> Deklarativní workflowy Foundry (preview) byly ukončeny 1. prosince 2026. Místo nich použijte kódovou orchestraci s Microsoft Agent Frameworkem. Toto ukončení neovlivňuje kódovou orchestraci v hostovaných agentech. Viz [guidance pro migraci workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, ne nový typ agenta

Harness je engine kolem modelu, který řídí agentní smyčku. **Microsoft Copilot harness (preview)** rozhoduje o dalším kroku za běhu, volá nástroje, aplikuje dovednosti, pracuje se soubory v sandboxu a deleguje úkoly subagentům. Microsoft provozuje tuto smyčku a sandbox; vy dodáváte znalosti, dovednosti a nástroje.

**Ve Foundry (veřejné preview)**, oznámené 28. října 2026, je harness nepovinný runtime pro prompt agenty. Váš zdroj zůstává prompt agentem a stále jej voláte přes Responses API. Volba tohoto runtime agentovi nemění ho na hostovaného agenta.

Přidává zabudované nástroje pro souborový systém, shell, web-fetch a subagenty, vedle podporovaných MCP nástrojů a znovupoužitelných dovedností zabalených jako složky s `SKILL.md`. Každý konverzace má oddělený sandboxovaný pracovní prostor. Toto spojte s [context engineering v Lekci 12](../12-context-engineering/README.md): dovednosti dávají agentovi znovupoužitelné postupy a podpůrný kontext pro práci.

**V Copilot Studio (preview)** je harness alternativou ke standardnímu harnessu. Popis agenta v přirozeném jazyce namísto vytváření explicitních konverzačních témat. Dovednosti nahrazují prompt nástroje, hooks nahrazují témata a zabudovaný je interpreter kódu. Memory (preview) přidává kontext z předchozích interakcí; prostudujte [Lekci 13](../13-agent-memory/README.md) pro základní koncepty paměti. Vytváření, testování, vyhodnocování a používání těchto agentů může přes využití účtování spotřebovávat Copilot Credits.

Před výběrem zkontrolujte hranice preview. Ve Foundry vyberte harness pouze při tvorbě agenta; nelze přepnout u existujícího agenta a bring-your-own-model není podporováno. V Copilot Studio také vybíráte při tvorbě, ale současná dokumentace podporuje vytvoření harness-powered agenta ze standardního harness agenta; přenos zpět není podporován. Nepředpokládejte, že obě platformy mají identické možnosti migrace. Microsoft nedoporučuje Foundry harness preview pro produkční zátěže.

### Co mám vybrat?

> Q: Můj agent žije v Teams nebo Outlook a chci, aby Microsoft provozoval vše.
>
> A: Zvolte deklarativního agenta používajícího engine Microsoft 365 Copilot.

> Q: Chci nejrychlejší spravovaného agenta v Azure.
>
> A: Začněte s prompt agentem Foundry.

> Q: Můj prompt agent potřebuje vícefázovou práci se soubory, nástroji a dovednostmi, preview je v pořádku.
>
> A: Zvažte prompt agenta s Microsoft Copilot harness (preview).

> Q: Potřebuji vlastní framework, stav, middleware nebo orchestraci více agentů.
>
> A: Zvolte hostovaného agenta Foundry.

> Q: Potřebuji vlastní modely a orchestraci, ale uživatelé potkávají agenta v Microsoft 365 Copilot.
>
> A: Zvolte agenta s vlastním enginem.

Pravidlo: **Chcete, aby Microsoft řídil "mozek"? Deklarativní nebo prompt agent. Chcete vlastnit "mozek"? Agent s vlastním enginem nebo hostovaný agent.** Zde "mozek" znamená orchestraci, ne jen výběr modelu.

### Kontrola znalostí

**1. Je Microsoft Copilot harness nový typ agenta?**

<details>
<summary>Odpověď</summary>

Ne. Je to volba runtime; Foundry prompt agent zůstává prompt agentem.
</details>

**2. Který typ agenta Foundry nasazuje kód Microsoft Agent Framework?**

<details>
<summary>Odpověď</summary>

Hostovaný agent.
</details>

**3. Který typ agenta Microsoft 365 používá vlastní orchestrátor Copilot?**

<details>
<summary>Odpověď</summary>

Deklarativní agent.
</details>

## Mohu integrovat své stávající nástroje Azure ekosystému přímo, nebo potřebuji samostatná řešení?

Odpověď je ano, můžete integrovat své stávající nástroje Azure ekosystému přímo zejména s Microsoft Foundry Agent Service, protože je navržen tak, aby plynule spolupracoval s dalšími službami Azure. Můžete například integrovat Bing, Azure AI Search a Azure Functions. Existuje také hluboká integrace s Microsoft Foundry.

Microsoft Agent Framework také integruje služby Azure přes `FoundryChatClient` a Azure identity, což umožňuje volat Azure služby přímo z nástrojů vašeho agenta.

## Ukázkové kódy

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte další otázky o AI Agent Framework?

Připojte se k [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), setkejte se s ostatními studenty, navštěvujte úřední hodiny a získejte odpovědi na otázky ohledně vašich AI agentů.

## Reference

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Přehled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porovnání deklarativních a vlastních engine agentů Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Přehled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agenti v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Použijte Microsoft Copilot harness s prompt agenty (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Oznámení Microsoft Copilot harness ve Foundry (28. října 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (preview)</a>

## Předchozí lekce

[Úvod do AI agentů a jejich případů užití](../01-intro-to-ai-agents/README.md)

## Následující lekce

[Porozumění agentním návrhovým vzorům](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->