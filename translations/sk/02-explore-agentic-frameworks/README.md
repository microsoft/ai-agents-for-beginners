[![Preskúmanie rámcov pre AI agentov](../../../translated_images/sk/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite na obrázok vyššie pre zobrazenie videa tejto lekcie)_

# Preskúmajte rámce pre AI agentov

Rámce pre AI agentov sú softvérové platformy navrhnuté na zjednodušenie tvorby, nasadenia a správy AI agentov. Tieto rámce poskytujú vývojárom predpripravené komponenty, abstrakcie a nástroje, ktoré zefektívňujú vývoj komplexných AI systémov.

Tieto rámce pomáhajú vývojárom sústrediť sa na jedinečné aspekty ich aplikácií tým, že poskytujú štandardizované prístupy k bežným výzvam pri vývoji AI agentov. Zlepšujú škálovateľnosť, dostupnosť a efektivitu pri tvorbe AI systémov.

## Úvod 

Táto lekcia pokrýva:

- Čo sú rámce pre AI agentov a čo vývojárom umožňujú dosiahnuť?
- Ako môžu tímy tieto rámce využiť na rýchlu prototypizáciu, iteráciu a zlepšovanie schopností agenta?
- Aké sú rozdiely medzi rámcami a nástrojmi vytvorenými spoločnosťou Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Môžem priamo integrovať svoje existujúce nástroje v Azure ekosystéme, alebo potrebujem samostatné riešenia?
- Čo je Microsoft Foundry Agent Service a ako mi pomáha?
- Ktoré typy Microsoft agentov vyhovujú vašim potrebám a ako Microsoft Copilot harness (preview) mení runtime?

## Ciele učenia

Ciele tejto lekcie sú pomôcť vám pochopiť:

- Úlohu rámcov AI agentov vo vývoji AI.
- Ako využiť rámce AI agentov na tvorbu inteligentných agentov.
- Kľúčové schopnosti umožnené rámcami AI agentov.
- Rozdiely medzi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Ako si vybrať typy Microsoft agentov podľa toho, kto spravuje orchestráciu a runtime, a rozlíšiť typ agenta od Microsoft Copilot harness (preview).

## Čo sú rámce AI agentov a čo umožňujú vývojárom robiť?

Tradičné AI rámce vám môžu pomôcť integrovať AI do vašich aplikácií a zlepšiť ich nasledovne:

- **Personalizácia**: AI môže analyzovať správanie používateľov a preferencie, aby poskytla personalizované odporúčania, obsah a zážitky.
Príklad: Streamingové služby ako Netflix používajú AI na odporúčanie filmov a programov na základe sledovacej histórie, čím zvyšujú angažovanosť a spokojnosť používateľov.
- **Automatizácia a efektivita**: AI môže automatizovať opakujúce sa úlohy, zefektívniť pracovné postupy a zlepšiť prevádzkovú účinnosť.
Príklad: Aplikácie zákazníckej podpory používajú chatboty s AI na riešenie bežných otázok, čím znižujú čas reakcie a uvoľňujú ľudských agentov na zložitejšie problémy.
- **Vylepšený užívateľský zážitok**: AI môže zlepšiť celkový zážitok používateľa tým, že poskytne inteligentné funkcie ako rozpoznávanie hlasu, spracovanie prirodzeného jazyka a prediktívny text.
Príklad: Virtuálni asistenti, ako Siri a Google Assistant, používajú AI na porozumenie a reagovanie na hlasové príkazy, čo uľahčuje používateľom interakciu so zariadeniami.

### To všetko znie skvele, však? Tak prečo potrebujeme rámec AI agentov?

Rámce AI agentov predstavujú niečo viac než len AI rámce. Sú navrhnuté na umožnenie tvorby inteligentných agentov, ktorí môžu interagovať s používateľmi, inými agentmi a prostredím, aby dosiahli konkrétne ciele. Títo agenti môžu vykazovať autonómne správanie, robiť rozhodnutia a prispôsobovať sa meniacim sa podmienkam. Pozrime sa na niektoré kľúčové schopnosti umožnené rámcami AI agentov:

- **Spolupráca a koordinácia agentov**: Umožňuje tvorbu viacerých AI agentov, ktorí môžu spolupracovať, komunikovať a koordinovať sa pri riešení komplexných úloh.
- **Automatizácia a riadenie úloh**: Poskytuje mechanizmy na automatizáciu viacstupňových pracovných postupov, delegovanie úloh a dynamický manažment úloh medzi agentmi.
- **Kontextuálne pochopenie a adaptácia**: Vybavuje agentov schopnosťou rozumieť kontextu, prispôsobovať sa meniacim sa prostrediam a robiť rozhodnutia na základe informácií v reálnom čase.

V skratke, agenti vám umožňujú robiť viac, posunúť automatizáciu na vyššiu úroveň, vytvoriť inteligentnejšie systémy, ktoré sa môžu adaptovať a učiť sa zo svojho prostredia.

## Ako rýchlo prototypovať, iterovať a zlepšovať schopnosti agenta?

Táto oblasť sa rýchlo vyvíja, ale existujú niektoré spoločné vlastnosti vo väčšine rámcov AI agentov, ktoré vám pomôžu rýchlo prototypovať a iterovať, a to modulárne komponenty, kolaboratívne nástroje a učenie v reálnom čase. Pozrime sa na ne bližšie:

- **Používajte modulárne komponenty**: AI SDK ponúka predpripravené komponenty ako AI a pamäťové konektory, volanie funkcií pomocou prirodzeného jazyka alebo kódových pluginov, šablóny promptov a ďalšie.
- **Využívajte kolaboratívne nástroje**: Navrhujte agentov so špecifickými rolami a úlohami, čo im umožňuje testovať a zdokonaľovať kolaboratívne pracovné postupy.
- **Učte sa v reálnom čase**: Implementujte spätné väzby, kde agenti sa učia z interakcií a dynamicky upravujú svoje správanie.

### Používajte modulárne komponenty

SDK ako Microsoft Agent Framework ponúkajú predpripravené komponenty, napríklad AI konektory, definície nástrojov a správu agentov.

**Ako môžu tímy tieto používať**: Tímy môžu rýchlo zostaviť tieto komponenty na vytvorenie funkčného prototypu bez začínania od nuly, čo umožňuje rýchle experimentovanie a iteráciu.

**Ako to funguje v praxi**: Môžete použiť predpripravený parser na extrakciu informácií zo vstupov používateľa, modul pamäte na ukladanie a načítanie dát a generátor promptov na interakciu s používateľmi, všetko bez potreby vytvárať tieto komponenty od základu.

**Príklad kódu**. Pozrime sa na príklad, ako môžete použiť Microsoft Agent Framework s `FoundryChatClient` na to, aby model reagoval na vstupy používateľa volaním nástrojov:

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

Z tohto príkladu vidíte, ako môžete využiť predpripravený parser na extrahovanie kľúčových informácií zo vstupu používateľa, ako sú miesto odletu, cieľ a dátum žiadosti o rezerváciu letu. Tento modulárny prístup vám umožňuje sústrediť sa na logiku na vyššej úrovni.

### Využívajte kolaboratívne nástroje

Rámce ako Microsoft Agent Framework uľahčujú tvorbu viacerých agentov, ktorí môžu spolupracovať.

**Ako môžu tímy tieto používať**: Tímy môžu navrhnúť agentov so špecifickými rolami a úlohami, čo im umožní testovať a zdokonaľovať kolaboratívne pracovné postupy a zvýšiť celkovú efektivitu systému.

**Ako to funguje v praxi**: Môžete vytvoriť tím agentov, kde každý agent má špecializovanú funkciu, napríklad získavanie dát, analýzu alebo rozhodovanie. Títo agenti môžu komunikovať a zdieľať informácie, aby dosiahli spoločný cieľ, napríklad odpovedať na otázku používateľa alebo dokončiť úlohu.

**Príklad kódu (Microsoft Agent Framework)**:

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

V predchádzajúcom kóde vidíte, ako môžete vytvoriť úlohu, ktorá zahŕňa viacerých agentov pracujúcich spolu na analýze dát. Každý agent vykonáva špecifickú funkciu a úloha sa realizuje koordináciou agentov na dosiahnutie želaného výsledku. Vytvorením vyhradených agentov so špecializovanými rolami môžete zlepšiť efektivitu a výkon úlohy.

### Učte sa v reálnom čase

Pokročilé rámce poskytujú schopnosti pre pochopenie kontextu a adaptáciu v reálnom čase.

**Ako môžu tímy tieto používať**: Tímy môžu implementovať spätné väzby, kde sa agenti učia z interakcií a dynamicky upravujú svoje správanie, čo vedie k neustálemu zlepšovaniu a zdokonaľovaniu schopností.

**Ako to funguje v praxi**: Agenti môžu analyzovať spätnú väzbu od používateľov, environmentálne dáta a výsledky úloh na aktualizáciu svojej databázy znalostí, úpravu algoritmov rozhodovania a zlepšovanie výkonu v čase. Tento iteratívny proces učenia umožňuje agentom prispôsobiť sa meniacim sa podmienkam a preferenciám používateľov, čím sa zvyšuje celková účinnosť systému.

## Aké sú rozdiely medzi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Existuje mnoho spôsobov, ako tieto prístupy porovnať, ale pozrime sa na niektoré kľúčové rozdiely z hľadiska ich dizajnu, schopností a cieľových prípadov použitia:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje zjednodušené SDK na tvorbu AI agentov pomocou `FoundryChatClient`. Umožňuje vývojárom vytvárať agentov, ktorí využívajú modely Azure OpenAI s vstavaným volaním nástrojov, správou konverzácií a podnikovou bezpečnosťou vďaka Azure identity.

**Použitie**: Tvorba produkčných AI agentov s použitím nástrojov, viacstupňových pracovných postupov a scenárov integrácie v podniku.

Tu sú niektoré dôležité základné koncepty Microsoft Agent Framework:

- **Agenti**. Agent sa vytvára cez `FoundryChatClient` a konfiguruje sa s menom, inštrukciami a nástrojmi. Agent môže:
  - **Spracovávať správy používateľa** a generovať odpovede pomocou modelov Azure OpenAI.
  - **Automaticky volať nástroje** na základe kontextu konverzácie.
  - **Udržiavať stav konverzácie** cez viaceré interakcie.

  Tu je ukážka kódu na vytvorenie agenta:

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

- **Nástroje**. Rámec podporuje definovanie nástrojov ako Python funkcie, ktoré môže agent automaticky vyvolať. Nástroje sa registrujú pri vytváraní agenta:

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

- **Koordinácia viacerých agentov**. Môžete vytvoriť viacerých agentov so špecializáciami a koordinovať ich prácu:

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

- **Integrácia Azure Identity**. Rámec využíva `AzureCliCredential` (alebo `DefaultAzureCredential`) na zabezpečenú autentifikáciu bez nutnosti správy API kľúčov priamo.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (predtým Azure AI Agent Service) je riadená platforma na tvorbu, nasadenie a škálovanie agentov. Podporuje prompt agentov, hlasovo aktivované prompt agentov a hostované agenti s podporovanými modelmi a nástrojmi od Microsoft Foundry.

Foundry zabezpečuje identitu, škálovanie a sledovateľnosť. Výber typu agenta určuje, či Foundry spravuje orchestráciu alebo či prevádzkujete vlastný kód agenta.

Tento kurz využíva Microsoft Agent Framework s Foundry Agent Service V2. Nasadzujte svoj framework kód ako hostovaného agenta, keď chcete hosting spravovaný Foundry.

Stav preview závisí od schopnosti. Microsoft Copilot harness (preview) je voliteľný runtime, nie stav celej služby.

Ukážky SDK a koncepty vlákien/spustení nižšie ilustrujú staršie API Agent Service, nie V2 Responses API stack kurzu. Použite prepojenú [aktuálnu dokumentáciu prompt-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) pre tento model. Starší príklad vytvára agenta s nástrojom definovaným používateľom:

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

### Základné koncepty

Microsoft Foundry Agent Service má tieto základné koncepty:

- **Agent**. Microsoft Foundry Agent Service sa integruje s Microsoft Foundry. V rámci Microsoft Foundry AI Agent funguje ako „inteligentná“ mikroslužba, ktorá môže odpovedať na otázky (RAG), vykonávať akcie alebo úplne automatizovať pracovné postupy. Dosahuje to kombinovaním sily generatívnych AI modelov s nástrojmi, ktoré mu umožňujú pristupovať a interagovať s reálnymi dátovými zdrojmi. Tu je príklad agenta:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    V tomto príklade je agent vytvorený s modelom `gpt-5-mini`, menom `my-agent` a inštrukciami `You are helpful agent`. Agent je vybavený nástrojmi a zdrojmi na vykonávanie úloh interpretácie kódu.

- **Vlákno a správy**. Vlákno je ďalší dôležitý koncept. Predstavuje konverzáciu alebo interakciu medzi agentom a používateľom. Vlákna sa môžu používať na sledovanie priebehu konverzácie, ukladanie kontextu a správu stavu interakcie. Tu je príklad vlákna:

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

    V predchádzajúcom kóde je vytvorené vlákno. Následne je do vlákna zaslaná správa. Volaním `create_and_process_run` je agent požiadaný vykonať prácu na vlákne. Nakoniec sa správy načítajú a zaznamenajú, aby sa zobrazila odpoveď agenta. Správy ukazujú priebeh konverzácie medzi používateľom a agentom. Je tiež dôležité pochopiť, že správy môžu byť rôzneho typu, ako text, obrázok alebo súbor, čo znamená, že práca agenta mohla vyústiť napríklad do obrázka alebo textovej odpovede. Ako vývojár potom môžete tieto informácie ďalej spracovať alebo prezentovať používateľovi.

- **Integruje sa s Microsoft Agent Framework**. Microsoft Foundry Agent Service funguje hladko s Microsoft Agent Framework, čo znamená, že môžete vytvárať agentov pomocou `FoundryChatClient` a nasadzovať ich cez Agent Service pre produkčné scenáre.

**Použitie**: Microsoft Foundry Agent Service je určený pre podnikové aplikácie, ktoré vyžadujú bezpečné, škálovateľné a flexibilné nasadenie AI agentov.

## Aký je rozdiel medzi týmito prístupmi?
 
Zdá sa, že existuje prekrývanie, ale existujú niektoré kľúčové rozdiely v dizajne, schopnostiach a cieľových prípadoch použitia:
 
- **Microsoft Agent Framework (MAF)**: Je produkčne pripravené SDK na tvorbu AI agentov. Poskytuje zjednodušené API na tvorbu agentov s volaním nástrojov, správou konverzácií a integráciou Azure identity.
- **Microsoft Foundry Agent Service**: Je platforma a nasadzovacia služba v Microsoft Foundry pre agentov. Poskytuje vstavané prepojenia na služby ako Azure OpenAI, Azure AI Search, Bing Search a vykonávanie kódu.
 
Stále si nie ste istí, ktorý si vybrať?

### Prípady použitia
 
Pozrime sa, či vám môžeme pomôcť prejsť niektoré bežné prípady použitia:
 
> Otázka: Vytváram produkčné AI agent aplikácie a chcem začať rýchlo
>

>Odpoveď: Microsoft Agent Framework je vynikajúca voľba. Poskytuje jednoduché, pythonické API cez `FoundryChatClient`, ktoré umožňuje definovať agentov s nástrojmi a inštrukciami len v niekoľkých riadkoch kódu.

>Otázka: Potrebujem nasadenie na podnikovej úrovni s integráciami Azure ako Search a vykonávanie kódu
>
> Odpoveď: Microsoft Foundry Agent Service je najvhodnejší. Je to platformová služba poskytujúca vstavané schopnosti pre viaceré modely, Azure AI Search, Bing Search a Azure Functions. Uľahčuje tvorbu vašich agentov v Foundry Portáli a ich škálovanie nasadenia.
 
> Otázka: Stále som zmätený, dajte mi iba jednu možnosť
>
> Odpoveď: Začnite s Microsoft Agent Framework na tvorbu svojich agentov a potom použite Microsoft Foundry Agent Service, keď ich potrebujete nasadiť a škálovať v produkcii. Tento prístup vám umožňuje rýchlo iterovať na logike agenta a zároveň mať jasnú cestu k podnikovému nasadeniu.
 
Zhrňme kľúčové rozdiely v tabuľke:

| Rámec | Zameranie | Základné koncepty | Prípady použitia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušené SDK pre agentov s volaním nástrojov | Agentmi, nástroje, Azure Identity | Tvorba AI agentov, používanie nástrojov, viacstupňové pracovné toky |
| Microsoft Foundry Agent Service | Flexibilné modely, bezpečnosť pre podniky, generovanie kódu, volanie nástrojov | Modularita, spolupráca, orchestrácia procesov | Bezpečné, škálovateľné a flexibilné nasadenie AI agentov |

## Typy Microsoft agentov na prvý pohľad

Microsoft klasifikuje agentov podľa platformy, takže rovnaké slovo môže opisovať rôzne možnosti. Začnite jednou otázkou: **kto vlastní orchestráciu a runtime — Microsoft alebo vy?** Orchestrácia znamená rozhodovať, čo sa deje ďalej: volať model, použiť nástroj alebo delegovať prácu. Runtime je prostredie, ktoré vykonáva tieto kroky.

Udržiavajte túto otázku oddelene od typov agentov založených na správaní z Lekcie 01. Asistent na cesty založený na cieľoch môže používať niekoľko rôznych Microsoft platforiem. Tu vyberáte, ako ho postaviť a spustiť, nie ako meniť jeho cieľ. Najprv sa rozhodnite, koľko vykonávania agenta potrebujete vlastniť, potom porovnajte možnosti platforiem.

### Microsoft 365 Copilot

Ak vaši používatelia pracujú v Microsoft 365 Copilot, vyberte si medzi rozšírením vlastného Copilot enginu a spojením agenta s vlastným enginom. Obe prístupy môžu umiestniť agenta tam, kde ľudia pracujú; dôležitý rozdiel je v tom, kto kontroluje jeho modely a orchestráciu.

| Typ | Čo to je | Kto to prevádzkuje | Použite na stavbu |
| --- | --- | --- | --- |
| Deklaratívny agent | Pridáva vaše inštrukcie, vedomosti a akcie do Copilot orchestrátora a modelov. Dedičí bezpečnosť, súlad a požiadavky Responsible AI Microsoft 365. | Microsoft prevádzkuje engine v Microsoft 365. Nie je potrebný extra hosting agenta. | Agent Builder alebo Copilot Studio; Work IQ Dev Tools je aktuálne odporúčanie pre podporované pro-code scenáre. |
| Agent s vlastným enginom | Umožňuje vybrať modely, orchestráciu, vedomosti a zručnosti pre komplexné, autonómne alebo agent-agent scenáre. | Vami vybraný engine beží mimo Copilot vstavanú orchestráciu. Vlastné riešenia vyžadujú hosting mimo Microsoft 365; Copilot Studio poskytuje spravovanú možnosť. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nerozhodujte iba podľa aplikácie, kde sa agent zobrazuje. Skúsenosť v Teams alebo Outlook automaticky neznamená deklaratívneho agenta. Ak potrebujete vlastné modely a orchestráciu za tou skúsenosťou, zvážte radšej agenta s vlastným enginom. Pri vlastnom engine zodpovedáte aj za zabezpečenie, súlad a požiadavky Responsible AI vášho riešenia.

### Microsoft Foundry Agent Service

V Azure ponúka Foundry Agent Service podobnú voľbu medzi konfiguráciou a kódom. Vyberte prompt agenta, keď inštrukcie, model a nástroje popisujú, čo potrebujete. Vyberte hostovaného agenta, keď vaša aplikácia musí poskytnúť rámec a orchestráciu.

| Typ | Čo to je | Kto to prevádzkuje | Vyberte, keď |
| --- | --- | --- | --- |
| Prompt agent | Verzovaná konfigurácia modelu, inštrukcií a nástrojov, volaná pomocou Responses API. | Foundry prevádzkuje orchestráciu a runtime. | Chcete najrýchlejšiu cestu bez nasadenia orchestrácie kódu. |
| Hlasový prompt agent | Hlasový agent v reálnom čase pripojený cez Voice Live. | Foundry spravuje hlasovú orchestráciu. | Potrebujete hlasové interakcie bez hostovania hlasovej orchestrácie. |
| Hostovaný agent | Váš kód a rámec, napríklad Microsoft Agent Framework alebo LangGraph, bežiaci v kontejnery. | Vlastníte logiku agenta; Foundry poskytuje endpoint, identitu, škálovanie a observabilitu. | Potrebujete vlastný rámec, stav, middleware alebo multi-agent orchestráciu. Toto je nasadzovací spôsob pre kód Agent Framework v kurze. |

Volanie Foundry nevyžaduje uloženého agenta. Zavolajte priamo Responses API, ak vaša aplikácia dodáva model, inštrukcie a nástroje pri každom požiadavku. Túto možnosť udržujte odlišnú od uloženého prompt agenta: definícia agenta žije vo vašej aplikácii, nie vo verzovanej Foundry agent zdroji.

> [!NOTE]
> Foundry deklaratívne pracovné toky (preview) boli ukončené 1. decembra 2026. Namiesto toho používajte kódovo založenú orchestráciu s Microsoft Agent Framework. Toto ukončenie neovplyvňuje kódovo založenú orchestráciu v hostovaných agentoch. Pozrite [pokyny na migráciu pracovných tokov](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, nie nový typ agenta

Harness je engine okolo modelu, ktorý riadi agentnú slučku. **Microsoft Copilot harness (preview)** rozhoduje o ďalšom kroku za behu, volá nástroje, aplikuje zručnosti, pracuje so súbormi v sandboxe a deleguje úlohy podagentom. Microsoft prevádzkuje túto slučku a sandbox; vy poskytujete vedomosti, zručnosti a nástroje.

**Vo Foundry (verejný preview)**, oznámenom 28. októbra 2026, je harness voliteľným runtime pre prompt agentov. Váš zdroj zostáva prompt agentom a stále ho voláte cez Responses API. Výber tohto runtime nepremení vášho agenta na hostovaného agenta.

Pridáva vstavané nástroje súborového systému, shellu, web-fetch a podagentov, vedľa podporovaných MCP nástrojov a znovupoužiteľných zručností zabalených ako priečinky s `SKILL.md`. Každý rozhovor má samostatný sandboxovaný pracovný priestor. Pripojte túto myšlienku k [context engineering v Lekcii 12](../12-context-engineering/README.md): zručnosti dávajú agentovi znovupoužiteľné postupy a podporný kontext jeho práce.

**V Copilot Studio (preview)** je harness alternatívou k štandardnému harnessu. Opíšte agenta prirodzeným jazykom namiesto tvorby explicitných konverzačných tém. Zručnosti nahrádzajú prompt nástroje, háčiky nahrádzajú témy a kódový interpret je zabudovaný. Pamäť (preview) pridáva kontext z predchádzajúcich interakcií; pozrite [Lekciu 13](../13-agent-memory/README.md) pre základné koncepty pamäte. Stavba, testovanie, hodnotenie a používanie týchto agentov môže spotrebovávať Copilot Kredity cez fakturáciu podľa používania.

Skontrolujte hranice preview pred výberom. Vo Foundry vyberte harness iba pri vytváraní agenta; nie je možné prepínať existujúceho agenta a režim bring-your-own-model nie je podporovaný. V Copilot Studio volíte tiež pri vytváraní, ale aktuálna dokumentácia podporuje vytvorenie harness-powered agenta z agenta so štandardným harnessom; spätný prenos nie je podporovaný. Nepredpokladajte, že obe platformy majú zhodné migračné možnosti. Microsoft neodporúča Foundry harness preview pre produkčné záťaže.

### Ktorého by som si mal vybrať?

> Otázka: Môj agent žije v Teams alebo Outlooku a chcem, aby Microsoft prevzal všetko.
>
> Odpoveď: Vyberte deklaratívneho agenta používajúceho engine Microsoft 365 Copilot.

> Otázka: Chcem najsprávnejší riadený agent v Azure.
>
> Odpoveď: Začnite s Foundry prompt agentom.

> Otázka: Môj prompt agent potrebuje viacstupňovú prácu so súbormi, nástrojmi a zručnosťami a preview je v poriadku.
>
> Odpoveď: Zvážte prompt agenta s Microsoft Copilot harness (preview).

> Otázka: Potrebujem vlastný rámec, stav, middleware alebo multi-agent orchestráciu.
>
> Odpoveď: Vyberte Foundry hostovaného agenta.

> Otázka: Potrebujem vlastné modely a orchestráciu, ale používatelia stretávajú agenta v Microsoft 365 Copilot.
>
> Odpoveď: Vyberte agenta s vlastným enginom.

Pravidlo: **Chcete, aby Microsoft riadil mozog? Deklaratívny alebo prompt agent. Potrebujete vlastniť mozog? Agent s vlastným enginom alebo hostovaný agent.** Tu "mozog" znamená orchestráciu, nie iba výber modelu.

### Kontrola vedomostí

**1. Je Microsoft Copilot harness nový typ agenta?**

<details>
<summary>Odpoveď</summary>

Nie. Je to runtime voľba; Foundry prompt agent zostáva prompt agentom.
</details>

**2. Ktorý typ Foundry agenta nasadzuje kód Microsoft Agent Frameworku?**

<details>
<summary>Odpoveď</summary>

Hostovaný agent.
</details>

**3. Ktorý typ Microsoft 365 agenta používa vlastného orchestrátora Copilota?**

<details>
<summary>Odpoveď</summary>

Deklaratívny agent.
</details>

## Môžem integrovať svoje existujúce Azure ekosystémové nástroje priamo, alebo potrebujem samostatné riešenia?

Odpoveď je áno, môžete integrovať svoje existujúce Azure ekosystémové nástroje priamo, najmä s Microsoft Foundry Agent Service, ktorý je navrhnutý na plynulú spoluprácu s inými Azure službami. Môžete napríklad integrovať Bing, Azure AI Search a Azure Functions. Existuje tiež hlboká integrácia s Microsoft Foundry.

Microsoft Agent Framework tiež integruje Azure služby cez `FoundryChatClient` a Azure identity, čo vám umožňuje volať Azure služby priamo zo svojich agentových nástrojov.

## Ukážkové kódy

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte viac otázok o AI Agent Frameworkoch?

Pridajte sa na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a stretávajte sa s ostatnými študentmi, navštevujte konzultačné hodiny a získajte odpovede na svoje otázky o AI agentoch.

## Referencie

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prehľad Microsoft Agent Frameworku</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porovnanie deklaratívnych a agentov s vlastným enginom Microsoft 365 Copilota</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Prehľad Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agenti v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Použitie Microsoft Copilot harness s prompt agentmi (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Oznámenie Microsoft Copilot harness vo Foundry (28. október 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (preview)</a>

## Predchádzajúca lekcia

[Úvod do AI agentov a použití agentov](../01-intro-to-ai-agents/README.md)

## Nasledujúca lekcia

[Porozumenie agentovým návrhovým vzorom](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->