[![Skúmanie rámcov pre AI agentov](../../../translated_images/sk/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknutím na obrázok vyššie si pozrite video k tejto lekcii)_

# Preskúmajte rámce pre AI agentov

Rámce pre AI agentov sú softvérové platformy navrhnuté na zjednodušenie tvorby, nasadzovania a správy AI agentov. Poskytujú vývojárom vopred pripravené komponenty, abstrakcie a nástroje, ktoré zefektívňujú vývoj komplexných systémov AI.

Tieto rámce pomáhajú vývojárom sústrediť sa na jedinečné aspekty ich aplikácií tým, že poskytujú štandardizované prístupy k bežným výzvam pri vývoji AI agentov. Zlepšujú škálovateľnosť, dostupnosť a efektivitu tvorby systémov AI.

## Úvod 

Táto lekcia sa bude venovať týmto témam:

- Čo sú rámce pre AI agentov a čo umožňujú vývojárom dosiahnuť?
- Ako ich môžu tímy využiť na rýchle vytváranie prototypov, iterovanie a zlepšovanie schopností svojich agentov?
- Aké sú rozdiely medzi rámcami a nástrojmi vytvorenými spoločnosťou Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Môžem priamo integrovať svoje existujúce nástroje z ekosystému Azure, alebo potrebujem samostatné riešenia?
- Čo je Microsoft Foundry Agent Service a ako mi pomáha?
- Ktoré typy agentov Microsoft vyhovujú vašim potrebám a ako nástrojové prostredie Microsoft Copilot (ukážková verzia) mení behové prostredie?

## Vzdelávacie ciele

Cieľom tejto lekcie je pomôcť vám pochopiť:

- Úlohu rámcov pre AI agentov pri vývoji AI.
- Ako využívať rámce pre AI agentov na tvorbu inteligentných agentov.
- Kľúčové schopnosti, ktoré umožňujú rámce pre AI agentov.
- Rozdiely medzi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Ako vyberať typy agentov Microsoft podľa toho, kto spravuje orchestráciu a behové prostredie, a ako odlíšiť typ agenta od nástrojového prostredia Microsoft Copilot (ukážková verzia).

## Čo sú rámce pre AI agentov a čo umožňujú vývojárom robiť?

Tradičné rámce pre AI vám môžu pomôcť integrovať AI do aplikácií a zlepšiť ich nasledujúcimi spôsobmi:

- **Personalizácia**: AI dokáže analyzovať správanie a preferencie používateľov a poskytovať prispôsobené odporúčania, obsah a zážitky.
Príklad: Streamovacie služby ako Netflix používajú AI na odporúčanie filmov a seriálov na základe histórie sledovania, čím zvyšujú zapojenie a spokojnosť používateľov.
- **Automatizácia a efektivita**: AI dokáže automatizovať opakujúce sa úlohy, zefektívniť pracovné postupy a zvýšiť prevádzkovú efektivitu.
Príklad: Aplikácie zákazníckeho servisu používajú chatboty využívajúce AI na vybavovanie bežných otázok, čím skracujú čas odozvy a uvoľňujú pracovníkov na riešenie zložitejších problémov.
- **Lepší používateľský zážitok**: AI dokáže zlepšiť celkový používateľský zážitok poskytovaním inteligentných funkcií, ako sú rozpoznávanie hlasu, spracovanie prirodzeného jazyka a prediktívne zadávanie textu.
Príklad: Virtuálni asistenti ako Siri a Google Assistant používajú AI na porozumenie hlasovým príkazom a reakciu na ne, čím používateľom uľahčujú interakciu so zariadeniami.

### To všetko znie skvele, však? Prečo teda potrebujeme rámec pre AI agentov?

Rámce pre AI agentov predstavujú viac než len rámce pre AI. Sú navrhnuté tak, aby umožňovali tvorbu inteligentných agentov, ktorí dokážu komunikovať s používateľmi, inými agentmi a prostredím s cieľom dosiahnuť konkrétne ciele. Títo agenti sa môžu správať autonómne, rozhodovať sa a prispôsobovať sa meniacim podmienkam. Pozrime sa na niektoré kľúčové schopnosti, ktoré rámce pre AI agentov umožňujú:

- **Spolupráca a koordinácia agentov**: Umožňujú vytvoriť viacerých AI agentov, ktorí dokážu spolupracovať, komunikovať a koordinovať sa pri riešení zložitých úloh.
- **Automatizácia a správa úloh**: Poskytujú mechanizmy na automatizáciu viackrokových pracovných postupov, delegovanie úloh a dynamickú správu úloh medzi agentmi.
- **Porozumenie kontextu a prispôsobovanie**: Vybavujú agentov schopnosťou chápať kontext, prispôsobovať sa meniacemu prostrediu a rozhodovať sa na základe informácií v reálnom čase.

Stručne povedané, agenti vám umožňujú robiť viac, posunúť automatizáciu na vyššiu úroveň a vytvárať inteligentnejšie systémy, ktoré sa dokážu prispôsobovať prostrediu a učiť sa z neho.

## Ako rýchlo vytvárať prototypy, iterovať a zlepšovať schopnosti agenta?

Táto oblasť sa rýchlo vyvíja, no väčšina rámcov pre AI agentov má spoločné prvky, ktoré vám môžu pomôcť rýchlo vytvárať prototypy a iterovať: modulárne komponenty, nástroje na spoluprácu a učenie v reálnom čase. Pozrime sa na ne bližšie:

- **Používajte modulárne komponenty**: Súpravy SDK pre AI ponúkajú vopred pripravené komponenty, ako sú konektory k AI a pamäti, volanie funkcií pomocou prirodzeného jazyka alebo zásuvných modulov s kódom, šablóny promptov a ďalšie.
- **Využívajte nástroje na spoluprácu**: Navrhujte agentov s konkrétnymi rolami a úlohami, aby mohli testovať a zdokonaľovať spoločné pracovné postupy.
- **Učte sa v reálnom čase**: Implementujte slučky spätnej väzby, v ktorých sa agenti učia z interakcií a dynamicky upravujú svoje správanie.

### Používajte modulárne komponenty

Súpravy SDK ako Microsoft Agent Framework ponúkajú vopred pripravené komponenty, napríklad konektory k AI, definície nástrojov a správu agentov.

**Ako ich môžu tímy využiť**: Tímy môžu tieto komponenty rýchlo zostaviť do funkčného prototypu bez toho, aby začínali od nuly, čo umožňuje rýchle experimentovanie a iterácie.

**Ako to funguje v praxi**: Môžete použiť vopred pripravený analyzátor na extrakciu informácií zo vstupu používateľa, pamäťový modul na ukladanie a načítavanie údajov a generátor promptov na interakciu s používateľmi, a to všetko bez toho, aby ste tieto komponenty museli vytvárať od nuly.

**Príklad kódu**. Pozrime sa na príklad, ako môžete použiť Microsoft Agent Framework s `FoundryChatClient` tak, aby model reagoval na vstup používateľa pomocou volania nástrojov:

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

Tento príklad ukazuje, ako môžete využiť vopred pripravený analyzátor na extrakciu kľúčových informácií zo vstupu používateľa, ako sú miesto odletu, destinácia a dátum požadovanej rezervácie letu. Tento modulárny prístup vám umožňuje sústrediť sa na logiku vyššej úrovne.

### Využívajte nástroje na spoluprácu

Rámce ako Microsoft Agent Framework uľahčujú tvorbu viacerých agentov, ktorí môžu spolupracovať.

**Ako ich môžu tímy využiť**: Tímy môžu navrhovať agentov s konkrétnymi rolami a úlohami, čo im umožňuje testovať a zdokonaľovať spoločné pracovné postupy a zvyšovať celkovú efektivitu systému.

**Ako to funguje v praxi**: Môžete vytvoriť tím agentov, v ktorom má každý agent špecializovanú funkciu, napríklad získavanie údajov, analýzu alebo rozhodovanie. Títo agenti môžu komunikovať a zdieľať informácie na dosiahnutie spoločného cieľa, napríklad odpovedať na otázku používateľa alebo dokončiť úlohu.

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

Predchádzajúci kód ukazuje, ako môžete vytvoriť úlohu, na ktorej spolupracujú viacerí agenti pri analýze údajov. Každý agent vykonáva konkrétnu funkciu a úloha sa vykonáva koordináciou agentov tak, aby sa dosiahol požadovaný výsledok. Vytvorením samostatných agentov so špecializovanými rolami môžete zvýšiť efektivitu a výkonnosť pri plnení úloh.

### Učte sa v reálnom čase

Pokročilé rámce poskytujú schopnosti na porozumenie kontextu a prispôsobovanie sa v reálnom čase.

**Ako ich môžu tímy využiť**: Tímy môžu implementovať slučky spätnej väzby, v ktorých sa agenti učia z interakcií a dynamicky upravujú svoje správanie, čo vedie k neustálemu zlepšovaniu a zdokonaľovaniu schopností.

**Ako to funguje v praxi**: Agenti môžu analyzovať spätnú väzbu od používateľov, údaje o prostredí a výsledky úloh, aby aktualizovali svoju znalostnú bázu, upravovali rozhodovacie algoritmy a postupne zlepšovali svoj výkon. Tento iteratívny proces učenia umožňuje agentom prispôsobovať sa meniacim podmienkam a preferenciám používateľov, čím zvyšuje celkovú účinnosť systému.

## Aké sú rozdiely medzi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Tieto prístupy možno porovnať mnohými spôsobmi, ale pozrime sa na niektoré kľúčové rozdiely v ich návrhu, schopnostiach a cieľových prípadoch použitia:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje súpravy SDK na tvorbu agentov a pracovných postupov s viacerými agentmi. `FoundryChatClient` pripája vašu aplikáciu k nasadenému modelu v projekte Foundry; nevytvára ani nepublikuje agenta spravovaného službou Foundry. Kód a nástroje sa spúšťajú vo volajúcom procese a Azure identity poskytuje prístup bez kľúčov.

**Prípady použitia**: Tvorba AI agentov pripravených na produkčné nasadenie, ktorí používajú nástroje, viackrokové pracovné postupy a podporujú scenáre podnikovej integrácie.

Tu sú niektoré dôležité základné koncepty Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klient modelu. Volanie `provider.as_agent()` vytvorí vo vašej aplikácii agenta Agent Framework nakonfigurovaného s názvom, inštrukciami a nástrojmi. Agent dokáže:
  - **Spracúvať správy používateľa** a generovať odpovede pomocou nasadeného modelu vo vašom projekte Foundry.
  - **Volať nástroje** automaticky na základe kontextu konverzácie.
  - **Pokračovať v konverzácii** keď vaša aplikácia opätovne použije to isté vlákno.

  Tu je ukážka kódu, ktorá ukazuje, ako vytvoriť agenta:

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

- **Nástroje**. Rámec podporuje definovanie nástrojov ako funkcií Python, ktoré agent môže automaticky vyvolať. Nástroje sa registrujú pri vytváraní agenta:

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

- **Integrácia Azure Identity**. Rámec používa `AzureCliCredential` (alebo `DefaultAzureCredential`) na bezpečné overovanie bez kľúčov, čím odpadá potreba priamo spravovať kľúče API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (predtým Azure AI Agent Service) je spravovaná platforma na tvorbu, nasadzovanie a škálovanie agentov. Podporuje promptových agentov, hlasových promptových agentov a hostovaných agentov s podporovanými modelmi a nástrojmi zo služby Microsoft Foundry.

Foundry poskytuje identitu, škálovanie a pozorovateľnosť. Výber typu agenta určuje, či Foundry spravuje orchestráciu alebo spúšťa váš vlastný kód agenta.

Hlavný notebook Python spúšťa agenta vo vašom jadre a odosiela požiadavky do rozhrania Responses API projektu. Ak chcete agenta namiesto toho spustiť vo Foundry, vytvorte spravovaného promptového agenta alebo nasaďte kód svojho rámca ako hostovaného agenta.

### Vytvorenie spravovaného promptového agenta

Na rozdiel od `provider.as_agent()`, `project.agents.create_version()` ukladá verzovanú definíciu vo vašom projekte. Tento príklad používa konfiguráciu z [nastavenia kurzu](../00-course-setup/README.md). Asistentovi pre menu položí dve otázky v rámci jednej konverzácie a potom odstráni konverzáciu a vytvorenú verziu.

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

### Vytvorenie promptového agenta s nástrojovým prostredím Microsoft Copilot (ukážková verzia)

Nástrojové prostredie je voliteľné behové prostredie pre **nového promptového agenta**, nie ďalší typ agenta. Spustite [ukážku vytvorenia a vyvolania nástrojového prostredia](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) z koreňového adresára repozitára po dokončení [nastavenia kurzu](../00-course-setup/README.md). Používa koncový bod projektu a nasadený model v `.env`, vytvorí promptového agenta s jedinečným názvom, vyvolá ho prostredníctvom klienta Responses viazaného na agenta a potom odstráni konverzáciu aj agenta.

Ukážka požiada nástrojové prostredie, aby vo svojom izolovanom pracovnom priestore vytvorilo a prečítalo fiktívny itinerár. Vstavané nástroje pracovného priestoru sú predvolene zapnuté, dostupnosť modelov a nástrojov však závisí od oblasti projektu a pravidiel služby. Projekt vyžaduje rolu **Foundry User**, a model musí podporovať uvažovanie a volanie nástrojov v oblasti, ktorá podporuje nástrojové prostredie. Funkcie v ukážkovej verzii sa môžu meniť a Microsoft neodporúča používať ukážkovú verziu nástrojového prostredia Foundry v produkcii. Nástrojové prostredie vyžaduje explicitnú konverzáciu a koncový bod viazaný na agenta; nenahrádzajte ho koncovým bodom Responses na úrovni projektu ani `previous_response_id`.

### Nasadenie hostovaného agenta

Hostovaný agent spúšťa kód vášho rámca vo Foundry. Na rozdiel od príkladu promptového agenta vyššie tento postup zabalí a nasadí kód aplikácie a vyžaduje rolu **Foundry Project Manager** , kompatibilný projekt/model a predpoklady pre hostovaného agenta, ako napríklad Application Insights. Postupujte podľa [rýchleho sprievodcu hostovaným agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukážky Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) , kde nájdete aktuálny kompletný postup vytvorenia, nasadenia, vyvolania a vyčistenia.

Existujúci [hostiteľ LangGraph Responses z lekcie 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ukazuje, ako môže kód rámca lokálne obsluhovať protokol Responses; sám osebe však nepredstavuje nasadenie vo Foundry. Pozrite si [lekciu 16](../16-deploying-scalable-agents/README.md) , kde nájdete vzory produkčného nasadenia.

### Základné koncepty

- **Verzia agenta**: model, inštrukcie a nástroje uložené vo Foundry. Odkazovanie na agenta podľa názvu umožňuje službe použiť túto definíciu v každom ťahu.
- **Konverzácia**: história na strane služby zdieľaná oboma volaniami. Opätovné použitie jej ID umožňuje asistentovi pre menu pochopiť, na čo sa zámeno „to“ vzťahuje.
- **Odpoveď**: výsledok jedného ťahu, ktorý môže obsahovať text a volania nástrojov. Prečítajte `output_text` na získanie textovej odpovede.

Pozrite si [rýchly sprievodca promptovým agentom Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) , kde nájdete životný cyklus služby a príklady v ďalších jazykoch.

**Prípady použitia**: Microsoft Foundry Agent Service je navrhnutá pre podnikové aplikácie, ktoré vyžadujú bezpečné, škálovateľné a flexibilné nasadzovanie AI agentov.

## Aký je rozdiel medzi týmito prístupmi?
 
Znie to, akoby sa prekrývali, no existujú medzi nimi niektoré kľúčové rozdiely v návrhu, schopnostiach a cieľových prípadoch použitia:
 
- **Microsoft Agent Framework (MAF)**: Je súprava SDK pripravená na produkčné použitie na tvorbu AI agentov. Poskytuje zjednodušené API na vytváranie agentov s volaním nástrojov, správou konverzácií a integráciou Azure identity.
- **Microsoft Foundry Agent Service**: Je platforma a služba na nasadzovanie agentov v Microsoft Foundry. Ponúka vstavané pripojenie k službám ako Azure OpenAI, Azure AI Search, Bing Search a k spúšťaniu kódu.
 
Stále si nie ste istí, ktorý z nich si vybrať?

### Prípady použitia
 
Pokúsime sa vám pomôcť tým, že si prejdeme niekoľko bežných prípadov použitia:
 
> Otázka: Vytváram produkčné aplikácie s AI agentmi a chcem rýchlo začať
>

>Odpoveď: Microsoft Agent Framework je skvelá voľba. Poskytuje jednoduché API v štýle Python prostredníctvom `FoundryChatClient` , ktoré vám umožňuje definovať agentov s nástrojmi a inštrukciami len v niekoľkých riadkoch kódu.

>Otázka: Potrebujem nasadenie na podnikovej úrovni s integráciami Azure, ako sú Search a spúšťanie kódu
>
> A: Microsoft Foundry Agent Service je najvhodnejšou voľbou. Je to platformová služba, ktorá poskytuje vstavané funkcie pre viacero modelov, Azure AI Search, Bing Search a Azure Functions. Umožňuje jednoducho vytvárať agentov na portáli Foundry Portal a nasadzovať ich vo veľkom rozsahu.
 
> Q: Stále tomu nerozumiem, dajte mi jednoducho jednu možnosť
>
> A: Začnite vytvárať agentov pomocou Microsoft Agent Framework a potom použite Microsoft Foundry Agent Service, keď ich budete potrebovať nasadiť a škálovať v produkčnom prostredí. Tento prístup vám umožní rýchlo iterovať logiku agenta a zároveň mať jasnú cestu k podnikovému nasadeniu.
 
Zhrňme si kľúčové rozdiely v tabuľke:

| Framework | Zameranie | Základné koncepty | Prípady použitia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušená súprava SDK pre agentov s volaním nástrojov | Agenti, nástroje, Azure Identity | Vytváranie agentov AI, používanie nástrojov, viacstupňové pracovné postupy |
| Microsoft Foundry Agent Service | Flexibilné modely, podnikové zabezpečenie, generovanie kódu, volanie nástrojov | Modularita, spolupráca, orchestrácia procesov | Bezpečné, škálovateľné a flexibilné nasadzovanie agentov AI |

## Stručný prehľad typov agentov Microsoft

Microsoft klasifikuje agentov podľa platformy, takže rovnaké slovo môže označovať rôzne možnosti. Začnite jednou otázkou: **kto spravuje orchestráciu a prostredie runtime — Microsoft alebo vy?** Orchestrácia znamená rozhodovanie o tom, čo sa stane ďalej: zavolať model, použiť nástroj alebo delegovať prácu. Prostredie runtime je prostredie, ktoré vykonáva tieto kroky.

Túto otázku oddeľte od typov agentov založených na správaní z lekcie 01. Cestovný asistent založený na cieľoch môže využívať niekoľko rôznych platforiem Microsoft. Tu si vyberáte, ako agenta vytvoriť a spustiť, nie ako zmeniť jeho cieľ. Najprv sa rozhodnite, akú časť vykonávania agenta potrebujete spravovať, a potom porovnajte možnosti platforiem.

### Microsoft 365 Copilot

Ak vaši používatelia pracujú v Microsoft 365 Copilot, vyberte si medzi rozšírením vlastného nástroja Copilot a pripojením agenta s vlastným nástrojom. Oba prístupy môžu umiestniť agenta tam, kde ľudia pracujú; dôležitý rozdiel spočíva v tom, kto riadi jeho modely a orchestráciu.

| Typ | Čo to je | Kto ho spúšťa | Vytvárajte pomocou |
| --- | --- | --- | --- |
| Deklaratívny agent | Pridáva vaše pokyny, znalosti a akcie do nástroja orchestrácie a modelov Copilota. Preberá požiadavky Microsoft 365 na zabezpečenie, súlad a zodpovednú AI. | Nástroj Microsoftu spúšťa prostredie v Microsoft 365. Nie je potrebné žiadne ďalšie hosťovanie agenta. | Agent Builder alebo Copilot Studio; Work IQ Dev Tools je aktuálne odporúčanie pre podporované scenáre profesionálneho vývoja. |
| Agent s vlastným nástrojom | Umožňuje vybrať modely, orchestráciu, znalosti a zručnosti pre komplexné, autonómne scenáre alebo scenáre komunikácie medzi agentmi. | Vami zvolený nástroj sa spúšťa mimo vstavanej orchestrácie Copilota. Vlastné riešenia vyžadujú hosťovanie mimo Microsoft 365; Copilot Studio poskytuje spravovanú možnosť. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nevyberajte si iba podľa aplikácie, v ktorej sa agent zobrazuje. Prostredie v Teams alebo Outlook automaticky neznamená, že ide o deklaratívneho agenta. Ak za týmto prostredím potrebujete vlastné modely a orchestráciu, zvážte namiesto toho agenta s vlastným nástrojom. Pri vlastnom nástroji zodpovedáte aj za zabezpečenie toho, aby vaše riešenie spĺňalo požiadavky na zabezpečenie, súlad a zodpovednú AI.

### Microsoft Foundry Agent Service

V Azure ponúka Foundry Agent Service podobnú voľbu medzi konfiguráciou a kódom. Vyberte si prompt agenta, ak vaše potreby vystihujú pokyny, model a nástroje. Vyberte si hostovaného agenta, ak vaša aplikácia potrebuje poskytnúť framework a orchestráciu.

| Typ | Čo to je | Kto ho spúšťa | Vyberte si ho, keď |
| --- | --- | --- | --- |
| Prompt agent | Verziovaná konfigurácia modelu, pokynov a nástrojov, ktorá sa vyvoláva prostredníctvom rozhrania Responses API. | Foundry zabezpečuje orchestráciu a prostredie runtime. | Chcete najrýchlejšiu cestu bez nasadzovania kódu orchestrácie. |
| Prompt agent s nástrojom Microsoft Copilot harness (ukážková verzia) | Rovnaký typ prompt agenta s voliteľným spravovaným prostredím runtime harness. | Foundry spúšťa harness a jeho izolovaný pracovný priestor. | Potrebujete podporované viacstupňové spracovanie súborov, nástrojov alebo zručností a akceptujete obmedzenia ukážkovej verzie. |
| Prompt agent založený na hlasovom ovládaní | Hlasový agent v reálnom čase pripojený cez Voice Live. | Foundry spravuje hlasovú orchestráciu. | Potrebujete hlasové interakcie bez hosťovania hlasovej orchestrácie. |
| Hostovaný agent | Váš kód a framework, napríklad Microsoft Agent Framework alebo LangGraph, spustený v kontajneri. | Vy spravujete logiku agenta; Foundry poskytuje koncový bod, identitu, škálovanie a pozorovateľnosť. | Potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov. Toto je cesta nasadenia pre kód Agent Framework v kurze. |

Volanie Foundry nevyžaduje uloženého agenta. Ak vaša aplikácia pri každej požiadavke poskytuje model, pokyny a nástroje, zavolajte priamo rozhranie Responses API. Túto možnosť odlišujte od uloženého prompt agenta: definícia agenta sa nachádza vo vašej aplikácii, nie vo verziovanom prostriedku agenta Foundry.

> [!NOTE]
> Deklaratívne pracovné postupy Foundry (ukážková verzia) boli ukončené 1. decembra 2026. Namiesto toho používajte orchestráciu založenú na kóde pomocou Microsoft Agent Framework. Toto ukončenie nemá vplyv na orchestráciu založenú na kóde v hostovaných agentoch. Pozrite si [pokyny na migráciu pracovných postupov](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — prostredie runtime, nie nový typ agenta

Harness je nástroj okolo modelu, ktorý spúšťa cyklus agenta. **Microsoft Copilot harness (ukážková verzia)** rozhoduje o ďalšom kroku počas behu, volá nástroje, uplatňuje zručnosti, pracuje so súbormi v izolovanom prostredí a deleguje úlohy na podagentov. Microsoft spúšťa tento cyklus a izolované prostredie; vy poskytujete znalosti, zručnosti a nástroje.

**Vo Foundry (verejná ukážková verzia)** bol harness oznámený 28. októbra 2026 ako voliteľné prostredie runtime pre prompt agentov. Váš prostriedok zostáva prompt agentom a stále ho vyvolávate prostredníctvom rozhrania Responses API. Výberom tohto prostredia runtime sa váš agent nestane hostovaným agentom.

Pridáva vstavané nástroje pre súborový systém, shell, načítanie webového obsahu a podagentov, ako aj podporované nástroje MCP a opakovane použiteľné zručnosti zabalené ako priečinky s `SKILL.md`. Každá konverzácia má samostatný pracovný priestor v izolovanom prostredí. Prepojte túto myšlienku s [inžinierstvom kontextu v lekcii 12](../12-context-engineering/README.md): zručnosti poskytujú agentovi opakovane použiteľné postupy a podporný kontext na jeho prácu.

**V Copilot Studio (ukážková verzia)** je harness alternatívou k štandardnému harnessu. Agenta opíšete prirodzeným jazykom namiesto vytvárania explicitných tém konverzácie. Zručnosti nahrádzajú nástroje promptov, hooky nahrádzajú témy a interpret kódu je vstavaný. Pamäť (ukážková verzia) dopĺňa kontext z predchádzajúcich interakcií; základné koncepty pamäte nájdete v [lekcii 13](../13-agent-memory/README.md). Vytváranie, testovanie, vyhodnocovanie a používanie týchto agentov môže spotrebovávať kredity Copilot prostredníctvom fakturácie založenej na používaní.

Pred výberom si overte obmedzenia ukážkovej verzie. Vo Foundry vyberte harness iba pri vytváraní agenta; existujúceho agenta nemožno prepnúť a použitie vlastného modelu nie je podporované. V Copilot Studio sa tiež rozhodujete pri vytváraní, ale aktuálna dokumentácia podporuje vytvorenie agenta s harnessom zo štandardného agenta s harnessom; spätný prevod nie je podporovaný. Nepredpokladajte, že obe platformy majú rovnaké možnosti migrácie. Microsoft neodporúča ukážkovú verziu harnessu Foundry pre produkčné úlohy.

### Ktorý si mám vybrať?

> Q: Môj agent funguje v Teams alebo Outlook a chcem, aby všetko spúšťal Microsoft.
>
> A: Vyberte si deklaratívneho agenta, ktorý používa nástroj Microsoft 365 Copilot.

> Q: Chcem najrýchlejšie vytvoriť agenta v Azure podliehajúceho riadeniu.
>
> A: Začnite s prompt agentom Foundry.

> Q: Môj prompt agent potrebuje viacstupňové spracovanie súborov, nástrojov a zručností a ukážková verzia mi vyhovuje.
>
> A: Zvážte prompt agenta s Microsoft Copilot harness (ukážková verzia).

> Q: Potrebujem vlastný framework, stav, middleware alebo orchestráciu viacerých agentov.
>
> A: Vyberte si hostovaného agenta Foundry.

> Q: Potrebujem vlastné modely a orchestráciu, ale používatelia pracujú s agentom v Microsoft 365 Copilot.
>
> A: Vyberte si agenta s vlastným nástrojom.

Praktické pravidlo: **Chcete, aby mozog agenta spravoval Microsoft? Deklaratívny alebo prompt agent. Potrebujete mozog spravovať sami? Agent s vlastným nástrojom alebo hostovaný agent.** „Mozgom“ sa tu myslí orchestrácia, nielen výber modelu.

### Overenie znalostí

**1. Je Microsoft Copilot harness nový typ agenta?**

<details>
<summary>Odpoveď</summary>

Nie. Ide o voľbu prostredia runtime; prompt agent Foundry zostáva prompt agentom.
</details>

**2. Ktorý typ agenta Foundry nasadzuje kód Microsoft Agent Framework?**

<details>
<summary>Odpoveď</summary>

Hostovaný agent.
</details>

**3. Ktorý typ agenta Microsoft 365 používa vlastný nástroj orchestrácie Copilota?**

<details>
<summary>Odpoveď</summary>

Deklaratívny agent.
</details>

## Môžem priamo integrovať existujúce nástroje z ekosystému Azure alebo potrebujem samostatné riešenia?

Odpoveď je áno, existujúce nástroje z ekosystému Azure môžete integrovať priamo, najmä s Microsoft Foundry Agent Service, pretože bol vytvorený tak, aby bezproblémovo spolupracoval s ďalšími službami Azure. Môžete napríklad integrovať Bing, Azure AI Search a Azure Functions. K dispozícii je aj hlboká integrácia s Microsoft Foundry.

Microsoft Agent Framework sa integruje so službami Azure aj prostredníctvom `FoundryChatClient` a Azure identity, čo vám umožňuje volať služby Azure priamo z nástrojov agenta.

## Ukážkový kód

V prípade poznámkového bloku Foundry dokončite [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup). Samostatný poznámkový blok Azure OpenAI volá model priamo; úspešné spustenie v ňom neoveruje prístup k vášmu projektu Foundry.

- Cvičenie na portáli: [Vytvorenie agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Vytvorenie a vyvolanie prompt agenta Foundry s Copilot harness (ukážková verzia)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Nasadenie hostovaného agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte ďalšie otázky o frameworkoch agentov AI?

Pripojte sa k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.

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

[Úvod do agentov AI a prípadov ich použitia](../01-intro-to-ai-agents/README.md)

## Nasledujúca lekcia

[Porozumenie vzorom agentického návrhu](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->