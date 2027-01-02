[![Preskúmanie rámcov AI agentov](../../../translated_images/sk/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknutím na obrázok vyššie zobrazíte video k tejto lekcii)_

# Preskúmajte rámce AI agentov

Rámce AI agentov sú softvérové platformy navrhnuté na zjednodušenie vytvárania, nasadzovania a správy AI agentov. Poskytujú vývojárom vopred pripravené komponenty, abstrakcie a nástroje, ktoré zjednodušujú vývoj komplexných systémov umelej inteligencie.

Tieto rámce pomáhajú vývojárom sústrediť sa na jedinečné aspekty ich aplikácií tým, že poskytujú štandardizované prístupy k bežným výzvam pri vývoji AI agentov. Zvyšujú škálovateľnosť, dostupnosť a efektivitu pri vytváraní systémov umelej inteligencie.

## Úvod 

V tejto lekcii sa budeme venovať týmto témam:

- Čo sú rámce AI agentov a čo umožňujú vývojárom dosiahnuť?
- Ako ich môžu tímy používať na rýchle prototypovanie, opakovanie a zlepšovanie schopností svojich agentov?
- Aké sú rozdiely medzi rámcami a nástrojmi vytvorenými spoločnosťou Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Služba Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Môžem priamo integrovať svoje existujúce nástroje ekosystému Azure, alebo potrebujem samostatné riešenia?
- Čo je Microsoft Foundry Agent Service a ako mi pomáha?
- Ktoré typy agentov Microsoft vyhovujú vašim potrebám a ako prostredie Microsoft Copilot (vo verzii Preview) mení behové prostredie?

## Ciele vzdelávania

Cieľom tejto lekcie je pomôcť vám porozumieť:

- úlohe rámcov AI agentov pri vývoji umelej inteligencie.
- tomu, ako využívať rámce AI agentov na vytváranie inteligentných agentov.
- kľúčovým možnostiam, ktoré poskytujú rámce AI agentov.
- rozdielom medzi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- tomu, ako vyberať typy agentov Microsoft podľa toho, kto spravuje orchestráciu a behové prostredie, a ako odlíšiť typ agenta od prostredia Microsoft Copilot (vo verzii Preview).

## Čo sú rámce AI agentov a čo umožňujú vývojárom robiť?

Tradičné rámce umelej inteligencie vám môžu pomôcť integrovať AI do aplikácií a vylepšiť ich takto:

- **Personalizácia**: AI dokáže analyzovať správanie a preferencie používateľov a poskytovať im personalizované odporúčania, obsah a zážitky.
Príklad: Streamovacie služby, ako je Netflix, používajú AI na odporúčanie filmov a seriálov na základe histórie sledovania, čím zvyšujú zapojenie a spokojnosť používateľov.
- **Automatizácia a efektivita**: AI dokáže automatizovať opakujúce sa úlohy, zefektívniť pracovné postupy a zlepšiť prevádzkovú efektivitu.
Príklad: Aplikácie zákazníckej podpory využívajú chatboty s podporou AI na vybavovanie bežných otázok, čím skracujú čas odozvy a uvoľňujú ľudských pracovníkov na riešenie zložitejších požiadaviek.
- **Vylepšená používateľská skúsenosť**: AI dokáže zlepšiť celkovú používateľskú skúsenosť poskytovaním inteligentných funkcií, ako je rozpoznávanie hlasu, spracovanie prirodzeného jazyka a prediktívne písanie.
Príklad: Virtuálni asistenti, ako sú Siri a Google Assistant, používajú AI na porozumenie hlasovým príkazom a odpovedanie na ne, čím používateľom uľahčujú interakciu so zariadeniami.

### To všetko znie skvele, však? Prečo teda potrebujeme rámec AI agentov?

Rámce AI agentov ponúkajú viac než len samotné rámce umelej inteligencie. Sú navrhnuté tak, aby umožňovali vytvárať inteligentných agentov, ktorí dokážu komunikovať s používateľmi, inými agentmi a prostredím s cieľom dosahovať konkrétne ciele. Títo agenti sa môžu správať autonómne, rozhodovať a prispôsobovať sa meniacim sa podmienkam. Pozrime sa na niektoré kľúčové možnosti, ktoré rámce AI agentov poskytujú:

- **Spolupráca a koordinácia agentov**: Umožňujú vytvárať viacerých AI agentov, ktorí môžu spolupracovať, komunikovať a koordinovať sa pri riešení zložitých úloh.
- **Automatizácia a správa úloh**: Poskytujú mechanizmy na automatizáciu viacstupňových pracovných postupov, delegovanie úloh a dynamickú správu úloh medzi agentmi.
- **Kontextové porozumenie a prispôsobovanie**: Umožňujú agentom porozumieť kontextu, prispôsobovať sa meniacemu sa prostrediu a rozhodovať sa na základe informácií v reálnom čase.

Stručne povedané, agenti vám umožňujú dosiahnuť viac, posunúť automatizáciu na vyššiu úroveň a vytvárať inteligentnejšie systémy, ktoré sa dokážu prispôsobovať svojmu prostrediu a učiť sa z neho.

## Ako rýchlo prototypovať, opakovane vylepšovať a zdokonaľovať schopnosti agenta?

Táto oblasť sa rýchlo vyvíja, no väčšina rámcov AI agentov má niekoľko spoločných prvkov, ktoré vám pomôžu rýchlo prototypovať a opakovane vylepšovať riešenie: modulárne komponenty, nástroje na spoluprácu a učenie v reálnom čase. Pozrime sa na ne:

- **Používajte modulárne komponenty**: Súpravy SDK pre AI ponúkajú vopred pripravené komponenty, ako sú konektory AI a pamäte, volanie funkcií pomocou prirodzeného jazyka alebo doplnkov s kódom, šablóny výziev a ďalšie.
- **Využívajte nástroje na spoluprácu**: Navrhujte agentov so špecifickými úlohami a rolami, aby mohli testovať a zdokonaľovať pracovné postupy založené na spolupráci.
- **Učte sa v reálnom čase**: Zaveďte spätnoväzbové slučky, v ktorých sa agenti učia z interakcií a dynamicky upravujú svoje správanie.

### Používajte modulárne komponenty

Súpravy SDK, ako je Microsoft Agent Framework, ponúkajú vopred pripravené komponenty, napríklad konektory AI, definície nástrojov a správu agentov.

**Ako ich môžu používať tímy**: Tímy môžu tieto komponenty rýchlo poskladať do funkčného prototypu bez toho, aby museli začínať od nuly, čo umožňuje rýchle experimentovanie a opakované vylepšovanie.

**Ako to funguje v praxi**: Môžete použiť vopred vytvorený analyzátor na získavanie informácií zo vstupu používateľa, modul pamäte na ukladanie a načítavanie údajov a generátor výziev na komunikáciu s používateľmi, a to všetko bez nutnosti vytvárať tieto komponenty od začiatku.

**Príklad kódu**. Pozrime sa na príklad použitia Microsoft Agent Framework s `FoundryChatClient` aby model odpovedal na vstup používateľa pomocou volania nástrojov:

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

V tomto príklade vidíte, ako môžete využiť vopred vytvorený analyzátor na získavanie kľúčových informácií zo vstupu používateľa, napríklad miesta odletu, cieľa a dátumu požadovaného pri rezervácii letu. Tento modulárny prístup vám umožňuje sústrediť sa na logiku na vysokej úrovni.

### Využívajte nástroje na spoluprácu

Rámce, ako je Microsoft Agent Framework, uľahčujú vytváranie viacerých agentov, ktorí môžu spolupracovať.

**Ako ich môžu používať tímy**: Tímy môžu navrhovať agentov so špecifickými úlohami a rolami, aby mohli testovať a zdokonaľovať pracovné postupy založené na spolupráci a zvyšovať celkovú efektivitu systému.

**Ako to funguje v praxi**: Môžete vytvoriť tím agentov, v ktorom má každý agent špecializovanú funkciu, napríklad získavanie údajov, analýzu alebo rozhodovanie. Títo agenti môžu komunikovať a zdieľať informácie, aby dosiahli spoločný cieľ, napríklad odpovedali na otázku používateľa alebo dokončili úlohu.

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

V predchádzajúcom kóde vidíte, ako vytvoriť úlohu, pri ktorej viacerí agenti spolupracujú na analýze údajov. Každý agent vykonáva konkrétnu funkciu a úloha sa realizuje koordináciou agentov s cieľom dosiahnuť požadovaný výsledok. Vytváraním špecializovaných agentov s vyhradenými rolami môžete zvýšiť efektivitu a výkonnosť plnenia úloh.

### Učte sa v reálnom čase

Pokročilé rámce poskytujú možnosti porozumenia kontextu a prispôsobovania sa v reálnom čase.

**Ako ich môžu používať tímy**: Tímy môžu zaviesť spätnoväzbové slučky, v ktorých sa agenti učia z interakcií a dynamicky upravujú svoje správanie, čo vedie k neustálemu zlepšovaniu a zdokonaľovaniu ich schopností.

**Ako to funguje v praxi**: Agenti môžu analyzovať spätnú väzbu od používateľov, údaje o prostredí a výsledky úloh, aby aktualizovali svoju znalostnú bázu, upravovali algoritmy rozhodovania a časom zlepšovali svoju výkonnosť. Tento iteratívny proces učenia umožňuje agentom prispôsobovať sa meniacim sa podmienkam a preferenciám používateľov, čím sa zvyšuje celková efektivita systému.

## Aké sú rozdiely medzi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Tieto prístupy možno porovnávať mnohými spôsobmi, pozrime sa však na niektoré kľúčové rozdiely v ich návrhu, možnostiach a cieľových prípadoch použitia:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje súpravy SDK na vytváranie agentov a pracovných postupov s viacerými agentmi. `FoundryChatClient` prepája vašu aplikáciu s nasadeným modelom v projekte Foundry; nevytvára ani nepublikuje agenta spravovaného službou Foundry. Kód a nástroje sa spúšťajú v procese, ktorý ich volá, a identita Azure umožňuje prístup bez kľúčov.

**Prípady použitia**: Vytváranie produkčne pripravených AI agentov s používaním nástrojov, viacstupňovými pracovnými postupmi a scenármi podnikovej integrácie.

Tu sú niektoré dôležité základné koncepty Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klient modelu. Volaním `provider.as_agent()` vytvoríte vo svojej aplikácii agenta Agent Framework nakonfigurovaného názvom, pokynmi a nástrojmi. Agent môže:
  - **Spracúvať správy používateľov** a generovať odpovede pomocou nasadeného modelu v projekte Foundry.
  - **Volávať nástroje** automaticky na základe kontextu konverzácie.
  - **Pokračovať v konverzácii** keď vaša aplikácia znova použije to isté vlákno.

  Tu je úryvok kódu, ktorý ukazuje, ako vytvoriť agenta:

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

- **Nástroje**. Rámec podporuje definovanie nástrojov ako funkcií Pythonu, ktoré môže agent automaticky vyvolávať. Nástroje sa registrujú pri vytváraní agenta:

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

- **Koordinácia viacerých agentov**. Môžete vytvoriť viacerých agentov s rôznymi špecializáciami a koordinovať ich prácu:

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

- **Integrácia s Azure Identity**. Rámec používa `AzureCliCredential` (alebo `DefaultAzureCredential`) na zabezpečené overovanie bez kľúčov, čím odpadá potreba priamo spravovať kľúče API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (predtým Azure AI Agent Service) je spravovaná platforma na vytváranie, nasadzovanie a škálovanie agentov. Podporuje agentov s výzvami, agentov s hlasovými výzvami a hostovaných agentov, ako aj podporované modely a nástroje z Microsoft Foundry.

Foundry poskytuje správu identít, škálovanie a pozorovateľnosť. Výber typu agenta určuje, či Foundry spravuje orchestráciu alebo spúšťa váš vlastný kód agenta.

Hlavný poznámkový blok Pythonu spúšťa agenta vo vašom jadre a odosiela požiadavky do rozhrania Responses API projektu. Ak chcete namiesto toho spúšťať agenta vo Foundry, vytvorte spravovaného agenta s výzvou alebo nasaďte kód rámca ako hostovaného agenta.

### Vytvorenie spravovaného agenta s výzvou

Na rozdiel od `provider.as_agent()`, `project.agents.create_version()` ukladá verzovanú definíciu do vášho projektu. Tento príklad používa konfiguráciu z [Nastavenie kurzu](../00-course-setup/README.md). Asistentovi jedálne položí dve otázky v rámci tej istej konverzácie a potom odstráni vytvorenú konverzáciu aj jej verziu.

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

### Vytvorenie agenta s výzvou pomocou prostredia Microsoft Copilot (vo verzii Preview)

Toto prostredie je voliteľné behové prostredie pre **nového agenta s výzvou**, nejde o ďalší typ agenta. Spustite ukážku [vytvorenia a vyvolania prostredia](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) z koreňového adresára úložiska po dokončení [Nastavenia kurzu](../00-course-setup/README.md). Používa koncový bod projektu a nasadený model v `.env`, vytvorí jedinečne pomenovaného agenta s výzvou, vyvolá ho prostredníctvom klienta Responses určeného pre agenta a potom odstráni konverzáciu aj agenta.

Ukážka požiada prostredie, aby vytvorilo fiktívny itinerár v izolovanom pracovnom priestore a načítalo ho. Vstavané nástroje pracovného priestoru sú predvolene povolené, no dostupnosť modelov a nástrojov závisí od oblasti projektu a pravidiel služby. Projekt potrebuje rolu **Používateľ Foundry**, a model musí podporovať uvažovanie a volanie nástrojov v oblasti, ktorá podporuje toto prostredie. Funkcie vo verzii Preview sa môžu meniť a Microsoft neodporúča používať prostredie Foundry vo verzii Preview v produkcii. Prostredie vyžaduje explicitnú konverzáciu a koncový bod určený pre agenta; nenahrádzajte ho koncovým bodom Responses na úrovni projektu ani `previous_response_id`.

### Nasadenie hostovaného agenta

Hostovaný agent spúšťa váš kód rámca vo Foundry. Na rozdiel od vyššie uvedeného príkladu agenta s výzvou tento postup zabalí a nasadí kód aplikácie a vyžaduje rolu **Správca projektu Foundry** v kompatibilnom projekte/modelu a predpoklady pre hostovaného agenta, napríklad Application Insights. Postupujte podľa [stručného návodu na hostovaného agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukážky Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) s aktuálnym postupom od začiatku do konca na vytvorenie, nasadenie, vyvolanie a vyčistenie.

Existujúci [hostiteľ LangGraph Responses z lekcie 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ukazuje, ako môže kód rámca lokálne obsluhovať protokol Responses; sám osebe však nepredstavuje nasadenie do Foundry. Pozrite si [lekciu 16](../16-deploying-scalable-agents/README.md) o vzoroch produkčného nasadzovania.

### Základné koncepty

- **Verzia agenta**: model, pokyny a nástroje uložené vo Foundry. Odkazovanie na agenta podľa názvu umožňuje službe používať túto definíciu pri každom ťahu konverzácie.
- **Konverzácia**: história na strane služby zdieľaná oboma volaniami. Opätovným použitím jej ID umožníte asistentovi jedálne pochopiť, na čo odkazuje slovo „to“.
- **Odpoveď**: výsledok jedného ťahu, ktorý môže obsahovať text a volania nástrojov. Načítajte `output_text` textovú odpoveď.

Pozrite si [stručný návod na používanie agentov s výzvou v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) s opisom životného cyklu služby a príkladmi v iných jazykoch.

**Prípady použitia**: Microsoft Foundry Agent Service je navrhnutá pre podnikové aplikácie, ktoré vyžadujú bezpečné, škálovateľné a flexibilné nasadzovanie AI agentov.

## Aký je rozdiel medzi týmito prístupmi?
 
Môže sa zdať, že sa prekrývajú, no v ich návrhu, možnostiach a cieľových prípadoch použitia sú kľúčové rozdiely:
 
- **Microsoft Agent Framework (MAF)**: Je súprava SDK pripravená na produkčné použitie na vytváranie AI agentov. Poskytuje zjednodušené rozhranie API na vytváranie agentov s volaním nástrojov, správou konverzácií a integráciou s Azure Identity.
- **Microsoft Foundry Agent Service**: Je platforma a služba nasadzovania agentov v Microsoft Foundry. Ponúka vstavané pripojenie k službám, ako sú Azure OpenAI, Azure AI Search, Bing Search a vykonávanie kódu.
 
Stále si nie ste istí, ktorý z nich si vybrať?

### Prípady použitia
 
Pozrime sa, či vám pomôžeme tým, že prejdeme niekoľko bežných prípadov použitia:
 
> Otázka: Vytváram produkčné aplikácie s AI agentmi a chcem rýchlo začať
>

>Odpoveď: Microsoft Agent Framework je skvelou voľbou. Poskytuje jednoduché, idiomatické rozhranie API pre Python prostredníctvom `FoundryChatClient` ktorého môžete definovať agentov s nástrojmi a pokynmi pomocou niekoľkých riadkov kódu.

>Otázka: Potrebujem nasadenie na podnikovej úrovni s integráciami Azure, ako sú Search a vykonávanie kódu
>
> A: Microsoft Foundry Agent Service je najvhodnejšia voľba. Ide o platformovú službu, ktorá poskytuje vstavané funkcie pre viaceré modely, Azure AI Search, Bing Search a Azure Functions. Uľahčuje vytváranie agentov na portáli Foundry Portal a ich nasadzovanie vo veľkom rozsahu.
 
> Otázka: Stále tomu nerozumiem, jednoducho mi dajte jednu možnosť
>
> Odpoveď: Začnite vytvorením agentov pomocou Microsoft Agent Framework a potom použite Microsoft Foundry Agent Service, keď ich budete potrebovať nasadiť a škálovať v produkčnom prostredí. Tento prístup vám umožní rýchlo iterovať logiku agenta a zároveň mať jasnú cestu k podnikovému nasadeniu.
 
Zhrňme si hlavné rozdiely v tabuľke:

| Framework | Zameranie | Základné koncepty | Prípady použitia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušená súprava SDK pre agentov s volaním nástrojov | Agenti, nástroje, Azure Identity | Vytváranie agentov umelej inteligencie, používanie nástrojov, viacstupňové pracovné postupy |
| Microsoft Foundry Agent Service | Flexibilné modely, podnikové zabezpečenie, generovanie kódu, volanie nástrojov | Modularita, spolupráca, orchestrácia procesov | Zabezpečené, škálovateľné a flexibilné nasadzovanie agentov umelej inteligencie |

## Typy agentov Microsoft v skratke

Microsoft klasifikuje agentov podľa platformy, takže rovnaké slovo môže označovať rôzne možnosti. Začnite jednou otázkou: **kto riadi orchestráciu a runtime — Microsoft alebo vy?** Orchestrácia znamená rozhodovanie o tom, čo sa stane ďalej: zavolanie modelu, použitie nástroja alebo delegovanie práce. Runtime je prostredie, ktoré tieto kroky vykonáva.

Nezamieňajte si túto otázku s typmi agentov podľa ich správania z lekcie 01. Cestovný asistent zameraný na dosiahnutie cieľa môže využívať niekoľko rôznych platforiem Microsoftu. Tu si vyberáte, ako ho vytvoriť a spustiť, nie meníte jeho cieľ. Najprv sa rozhodnite, akú časť vykonávania agenta potrebujete riadiť vy, a potom porovnajte možnosti platforiem.

### Microsoft 365 Copilot

Ak vaši používatelia pracujú v Microsoft 365 Copilot, vyberte si medzi rozšírením vlastného nástroja Copilot a pripojením agenta s vlastným nástrojom. Oba prístupy umožňujú umiestniť agenta tam, kde ľudia pracujú; dôležitý rozdiel je v tom, kto riadi jeho modely a orchestráciu.

| Typ | Čo to je | Kto ho prevádzkuje | Vytvárajte pomocou |
| --- | --- | --- | --- |
| Deklaratívny agent | Pridáva vaše pokyny, znalosti a akcie do orchestrátora a modelov Copilotu. Využíva požiadavky Microsoft 365 na zabezpečenie, dodržiavanie predpisov a zodpovednú umelú inteligenciu. | Nástroj prevádzkuje Microsoft v Microsoft 365. Nie je potrebné ďalšie hostovanie agenta. | Agent Builder alebo Copilot Studio; pre podporované scenáre profesionálneho programovania sa v súčasnosti odporúča Work IQ Dev Tools. |
| Agent s vlastným nástrojom | Umožňuje vybrať modely, orchestráciu, znalosti a zručnosti pre komplexné, autonómne scenáre alebo scenáre spolupráce medzi agentmi. | Zvolený nástroj beží mimo vstavanej orchestrácie Copilotu. Vlastné riešenia vyžadujú hostovanie mimo Microsoft 365; Copilot Studio poskytuje spravovanú možnosť. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nevyberajte si iba podľa aplikácie, v ktorej sa agent zobrazuje. Prostredie v Teams alebo Outlook automaticky neznamená, že ide o deklaratívneho agenta. Ak za týmto prostredím potrebujete vlastné modely a orchestráciu, zvážte radšej agenta s vlastným nástrojom. Pri vlastnom nástroji zároveň zodpovedáte za to, aby vaše riešenie spĺňalo požiadavky na zabezpečenie, dodržiavanie predpisov a zodpovednú umelú inteligenciu.

### Microsoft Foundry Agent Service

V Azure ponúka Foundry Agent Service podobnú voľbu medzi konfiguráciou a kódom. Ak vaše potreby vystihujú pokyny, model a nástroje, vyberte prompt agenta. Ak vaša aplikácia potrebuje dodať framework a orchestráciu, vyberte hostovaného agenta.

| Typ | Čo to je | Kto ho prevádzkuje | Vyberte ho, keď |
| --- | --- | --- | --- |
| Prompt agent | Verziovaná konfigurácia modelu, pokynov a nástrojov, ktorá sa vyvoláva prostredníctvom Responses API. | Foundry prevádzkuje orchestráciu a runtime. | Chcete najrýchlejšiu cestu bez nasadzovania kódu orchestrácie. |
| Prompt agent s Microsoft Copilot harness (ukážková verzia) | Rovnaký typ prompt agenta s voliteľným spravovaným runtime harness. | Foundry prevádzkuje nástroj harness a jeho izolovaný pracovný priestor. | Potrebujete podporovanú viacstupňovú prácu so súbormi, nástrojmi alebo zručnosťami a akceptujete obmedzenia ukážkovej verzie. |
| Hlasový prompt agent | Hlasový agent v reálnom čase pripojený cez Voice Live. | Foundry spravuje orchestráciu hlasu. | Potrebujete hlasové interakcie bez hostovania orchestrácie hlasu. |
| Hostovaný agent | Váš kód a framework, napríklad Microsoft Agent Framework alebo LangGraph, spustený v kontajneri. | Vy vlastníte logiku agenta; Foundry poskytuje koncový bod, identitu, škálovanie a pozorovateľnosť. | Potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov. Toto je cesta nasadenia pre kód Agent Framework v kurze. |

Volanie Foundry nevyžaduje uloženého agenta. Ak vaša aplikácia pri každej požiadavke dodáva model, pokyny a nástroje, volajte priamo Responses API. Túto možnosť odlišujte od uloženého prompt agenta: definícia agenta sa nachádza vo vašej aplikácii, nie vo verziovanom prostriedku agenta Foundry.

> [!NOTE]
> Deklaratívne pracovné postupy Foundry (ukážková verzia) boli 1. decembra 2026 vyradené. Namiesto nich použite orchestráciu založenú na kóde pomocou Microsoft Agent Framework. Toto vyradenie nemá vplyv na orchestráciu založenú na kóde v hostovaných agentoch. Pozrite si [pokyny na migráciu pracovných postupov](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, nie nový typ agenta

Harness je nástroj okolo modelu, ktorý spúšťa cyklus agenta. Nástroj **Microsoft Copilot harness (ukážková verzia)** rozhoduje za behu o ďalšom kroku, volá nástroje, uplatňuje zručnosti, pracuje so súbormi v izolovanom prostredí a deleguje úlohy podagentom. Microsoft prevádzkuje tento cyklus a izolované prostredie; vy dodávate znalosti, zručnosti a nástroje.

**Vo Foundry (verejnej ukážkovej verzii)**, oznámenej 28. októbra 2026, je harness voliteľným runtime pre prompt agentov. Váš prostriedok zostáva prompt agentom a naďalej ho vyvolávate prostredníctvom Responses API. Výberom tohto runtime sa z agenta nestane hostovaný agent.

Pridáva vstavané nástroje na prácu so súborovým systémom, shellom, načítavanie webového obsahu a prácu s podagentmi, ako aj podporované nástroje MCP a opakovane použiteľné zručnosti zabalené do priečinkov s `SKILL.md`. Každá konverzácia dostane samostatný izolovaný pracovný priestor. Prepojte túto myšlienku s témou [inžinierstvo kontextu v lekcii 12](../12-context-engineering/README.md): zručnosti poskytujú agentovi opakovane použiteľné postupy a podporný kontext pre jeho prácu.

**V Copilot Studio (ukážkovej verzii)**, je harness alternatívou k štandardnému harness. Agenta opíšete prirodzeným jazykom namiesto vytvárania explicitných tém konverzácie. Zručnosti nahrádzajú nástroje promptov, hooky nahrádzajú témy a interpret kódu je vstavaný. Pamäť (v ukážkovej verzii) dopĺňa kontext z predchádzajúcich interakcií; základné koncepty pamäte nájdete v [lekcii 13](../13-agent-memory/README.md) . Vytváranie, testovanie, vyhodnocovanie a používanie týchto agentov môže spotrebúvať Copilot Credits v rámci účtovania podľa používania.

Pred výberom si overte obmedzenia ukážkovej verzie. Vo Foundry vyberte harness iba pri vytváraní agenta; existujúceho agenta nemožno prepnúť a používanie vlastného modelu sa nepodporuje. V Copilot Studio sa tiež rozhodujete pri vytváraní, no aktuálna dokumentácia podporuje vytvorenie agenta s harnessom zo štandardného agenta s harnessom; opačný prevod sa nepodporuje. Nepredpokladajte, že obe platformy ponúkajú rovnaké možnosti migrácie. Microsoft neodporúča používať ukážkovú verziu harnessu Foundry v produkčných úlohách.

### Ktorú možnosť si mám vybrať?

> Otázka: Môj agent je v Teams alebo Outlook a chcem, aby všetko prevádzkoval Microsoft.
>
> Odpoveď: Vyberte deklaratívneho agenta využívajúceho nástroj Microsoft 365 Copilot.

> Otázka: Chcem čo najrýchlejšie vytvoriť spravovaného agenta v Azure.
>
> Odpoveď: Začnite prompt agentom Foundry.

> Otázka: Môj prompt agent potrebuje viacstupňovú prácu so súbormi, nástrojmi a zručnosťami a ukážková verzia mi vyhovuje.
>
> Odpoveď: Zvážte prompt agenta s Microsoft Copilot harness (ukážková verzia).

> Otázka: Potrebujem vlastný framework, stav, middleware alebo orchestráciu viacerých agentov.
>
> Odpoveď: Vyberte hostovaného agenta Foundry.

> Otázka: Potrebujem vlastné modely a orchestráciu, ale používatelia sa s agentom stretávajú v Microsoft 365 Copilot.
>
> Odpoveď: Vyberte agenta s vlastným nástrojom.

Všeobecné pravidlo: **Chcete, aby mozog prevádzkoval Microsoft? Deklaratívny alebo prompt agent. Potrebujete riadiť mozog vy? Agent s vlastným nástrojom alebo hostovaný agent.** Tu „mozog“ znamená orchestráciu, nielen výber modelu.

### Overenie vedomostí

**1. Je Microsoft Copilot harness novým typom agenta?**

<details>
<summary>Odpoveď</summary>

Nie. Ide o voľbu runtime; prompt agent Foundry zostáva prompt agentom.
</details>

**2. Ktorý typ agenta Foundry nasadzuje kód Microsoft Agent Framework?**

<details>
<summary>Odpoveď</summary>

Hostovaný agent.
</details>

**3. Ktorý typ agenta Microsoft 365 používa vlastný orchestrátor Copilotu?**

<details>
<summary>Odpoveď</summary>

Deklaratívny agent.
</details>

## Môžem priamo integrovať existujúce nástroje z ekosystému Azure alebo potrebujem samostatné riešenia?

Odpoveď je áno: existujúce nástroje z ekosystému Azure môžete integrovať priamo, najmä s Microsoft Foundry Agent Service, ktorý bol vytvorený na bezproblémovú spoluprácu s ďalšími službami Azure. Môžete napríklad integrovať Bing, Azure AI Search a Azure Functions. K dispozícii je aj hlboká integrácia s Microsoft Foundry.

Microsoft Agent Framework sa integruje so službami Azure aj prostredníctvom `FoundryChatClient` a Azure identity, vďaka čomu môžete volať služby Azure priamo z nástrojov agenta.

## Ukážkové kódy

V prípade poznámkového bloku Foundry dokončite [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup). Samostatný poznámkový blok Azure OpenAI volá model priamo; úspešné spustenie v ňom neoveruje prístup k vášmu projektu Foundry.

- Cvičenie na portáli: [Vytvorenie agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Vytvorenie a vyvolanie prompt agenta Foundry s Copilot harness (ukážková verzia)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Nasadenie hostovaného agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte ďalšie otázky o frameworkoch agentov umelej inteligencie?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch umelej inteligencie.

## Referencie

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prehľad Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porovnanie deklaratívnych agentov a agentov s vlastným nástrojom v Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Prehľad Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agenti v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Nasadenie hostovaného agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Ukážka hostovaného agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Používanie Microsoft Copilot harness s prompt agentmi (ukážková verzia)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Oznámenie Microsoft Copilot harness vo Foundry (28. októbra 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (ukážková verzia)</a>

## Predchádzajúca lekcia

[Úvod do agentov umelej inteligencie a prípady ich použitia](../01-intro-to-ai-agents/README.md)

## Nasledujúca lekcia

[Pochopenie návrhových vzorov agentov](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->