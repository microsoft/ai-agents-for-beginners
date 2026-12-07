[![AI Agent Frameworks verkennen](../../../translated_images/nl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Verken AI Agent Frameworks

AI-agentframeworks zijn softwareplatforms die zijn ontworpen om het maken, implementeren en beheren van AI-agents te vereenvoudigen. Deze frameworks bieden ontwikkelaars vooraf gebouwde componenten, abstracties en tools die de ontwikkeling van complexe AI-systemen stroomlijnen.

Deze frameworks helpen ontwikkelaars zich te concentreren op de unieke aspecten van hun toepassingen door gestandaardiseerde benaderingen te bieden voor veelvoorkomende uitdagingen in AI-agentontwikkeling. Ze verbeteren de schaalbaarheid, toegankelijkheid en efficiëntie bij het bouwen van AI-systemen.

## Introductie 

Deze les behandelt:

- Wat zijn AI Agent Frameworks en wat kunnen ontwikkelaars hiermee bereiken?
- Hoe kunnen teams deze gebruiken om snel prototypes te maken, te itereren en de mogelijkheden van hun agent te verbeteren?
- Wat zijn de verschillen tussen de door Microsoft gemaakte frameworks en tools (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> en het <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan ik mijn bestaande Azure-ecosysteemtools direct integreren, of heb ik standalone oplossingen nodig?
- Wat is Microsoft Foundry Agent Service en hoe helpt dit mij?
- Welke Microsoft-agenttypes passen bij jouw behoeften, en hoe verandert het Microsoft Copilot-harnas (preview) de runtime?

## Leerdoelen

De doelen van deze les zijn om je te helpen begrijpen:

- De rol van AI Agent Frameworks in AI-ontwikkeling.
- Hoe AI Agent Frameworks te benutten om intelligente agents te bouwen.
- Belangrijke mogelijkheden die AI Agent Frameworks mogelijk maken.
- De verschillen tussen het Microsoft Agent Framework en Microsoft Foundry Agent Service.
- Hoe je Microsoft-agenttypes kiest op basis van wie de orkestratie en runtime beheert, en het onderscheid tussen een agenttype en het Microsoft Copilot-harnas (preview).

## Wat zijn AI Agent Frameworks en wat kunnen ontwikkelaars ermee doen?

Traditionele AI-frameworks kunnen je helpen AI in je apps te integreren en deze apps te verbeteren op de volgende manieren:

- **Personalisatie**: AI kan gebruikersgedrag en voorkeuren analyseren om gepersonaliseerde aanbevelingen, inhoud en ervaringen te bieden.
Voorbeeld: Streamingdiensten zoals Netflix gebruiken AI om films en shows aan te bevelen op basis van kijkgeschiedenis, wat de betrokkenheid en tevredenheid van gebruikers verhoogt.
- **Automatisering en efficiëntie**: AI kan repetitieve taken automatiseren, workflows stroomlijnen en operationele efficiëntie verbeteren.
Voorbeeld: Klantenservice-apps gebruiken AI-gedreven chatbots om veelvoorkomende vragen af te handelen, wat de reactietijden verkort en menselijke agenten vrijmaakt voor complexere problemen.
- **Verbeterde gebruikerservaring**: AI kan de algehele gebruikerservaring verbeteren door intelligente functies zoals spraakherkenning, natuurlijke taalverwerking en voorspellende tekst te bieden.
Voorbeeld: Virtuele assistenten zoals Siri en Google Assistant gebruiken AI om spraakopdrachten te begrijpen en te beantwoorden, waardoor het voor gebruikers gemakkelijker wordt om met hun apparaten te communiceren.

### Dat klinkt allemaal geweldig, toch? Dus waarom hebben we het AI Agent Framework nodig?

AI Agent-frameworks vertegenwoordigen meer dan alleen AI-frameworks. Ze zijn ontworpen om de creatie mogelijk te maken van intelligente agents die met gebruikers, andere agents en de omgeving kunnen communiceren om specifieke doelen te bereiken. Deze agents kunnen autonoom gedrag vertonen, beslissingen nemen en zich aanpassen aan veranderende omstandigheden. Laten we enkele belangrijke mogelijkheden bekijken die AI Agent Frameworks mogelijk maken:

- **Samenwerking en coördinatie van agents**: Mogelijkheid om meerdere AI-agents te creëren die samen kunnen werken, communiceren en coördineren om complexe taken op te lossen.
- **Taakautomatisering en beheer**: Biedt mechanismen voor het automatiseren van arbeidsstromen met meerdere stappen, taakdelegatie en dynamisch taakbeheer tussen agents.
- **Contextueel begrip en aanpassing**: Voorziet agents van het vermogen om context te begrijpen, zich aan te passen aan veranderende omgevingen en beslissingen te nemen op basis van realtime informatie.

Samengevat: agents stellen je in staat meer te doen, automatisering naar een hoger niveau te tillen en intelligentere systemen te creëren die zich kunnen aanpassen en leren van hun omgeving.

## Hoe kun je snel prototypes maken, itereren en de mogelijkheden van de agent verbeteren?

Dit is een snel veranderend landschap, maar er zijn enkele dingen die gemeenschappelijk zijn bij de meeste AI Agent Frameworks en die je kunnen helpen snel prototypes te maken en te itereren, namelijk modulecomponenten, samenwerkingsgereedschappen en realtime leren. Laten we deze nader bekijken:

- **Gebruik modulaire componenten**: AI-SDK's bieden vooraf gebouwde componenten zoals AI- en geheugenkoppelingen, functieaanroepen via natuurlijke taal of code-plugins, prompt-sjablonen en meer.
- **Benut samenwerkingsgereedschappen**: Ontwerp agents met specifieke rollen en taken waarmee ze samenwerkings-workflows kunnen testen en verfijnen.
- **Leer in realtime**: Implementeer feedbackloops waarbij agents leren van interacties en hun gedrag dynamisch aanpassen.

### Gebruik modulaire componenten

SDK's zoals het Microsoft Agent Framework bieden vooraf gebouwde componenten zoals AI-koppelingen, tooldefinities en agentbeheer.

**Hoe teams deze kunnen gebruiken**: Teams kunnen deze componenten snel samenstellen om een functioneel prototype te maken zonder helemaal opnieuw te beginnen, waardoor snelle experimenten en iteraties mogelijk zijn.

**Hoe werkt het in de praktijk**: Je kunt een vooraf gebouwde parser gebruiken om informatie uit gebruikersinvoer te halen, een geheugensmodule om gegevens op te slaan en op te halen, en een promptgenerator om met gebruikers te communiceren, allemaal zonder deze componenten zelf te hoeven bouwen.

**Voorbeeldcode**. Laten we een voorbeeld bekijken van hoe je het Microsoft Agent Framework kunt gebruiken met `FoundryChatClient` om het model te laten reageren op gebruikersinvoer met tool-aanroepen:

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

Wat je kunt zien aan dit voorbeeld is hoe je een vooraf gebouwde parser kunt gebruiken om sleutelgegevens uit gebruikersinvoer te halen, zoals de vertrekplaats, bestemming en datum van een vluchtboeking. Deze modulaire aanpak stelt je in staat je te concentreren op de logica op hoog niveau.

### Benut samenwerkingsgereedschappen

Frameworks zoals het Microsoft Agent Framework maken het mogelijk meerdere agents te creëren die samen kunnen werken.

**Hoe teams deze kunnen gebruiken**: Teams kunnen agents ontwerpen met specifieke rollen en taken, zodat ze samenwerkings-workflows kunnen testen en verfijnen en de algehele systeemefficiëntie kunnen verbeteren.

**Hoe werkt het in de praktijk**: Je kunt een team agents maken waarbij elke agent een gespecialiseerde functie heeft, zoals gegevensophaling, analyse of besluitvorming. Deze agents kunnen communiceren en informatie delen om een gemeenschappelijk doel te bereiken, zoals het beantwoorden van een gebruikersvraag of het voltooien van een taak.

**Voorbeeldcode (Microsoft Agent Framework)**:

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

Wat je ziet in de vorige code is hoe je een taak kunt creëren die meerdere agents omvat die samenwerken om data te analyseren. Elke agent voert een specifieke functie uit en de taak wordt uitgevoerd door de agents te coördineren om het gewenste resultaat te bereiken. Door toegewijde agents met gespecialiseerde rollen te creëren, kun je de efficiëntie en prestaties van taken verbeteren.

### Leer in realtime

Geavanceerde frameworks bieden mogelijkheden voor realtime contextbegrip en aanpassing.

**Hoe teams deze kunnen gebruiken**: Teams kunnen feedbackloops implementeren waarbij agents leren van interacties en hun gedrag dynamisch aanpassen, wat leidt tot voortdurende verbetering en verfijning van de mogelijkheden.

**Hoe werkt het in de praktijk**: Agents kunnen gebruikersfeedback, omgevingsgegevens en taakresultaten analyseren om hun kennisbasis bij te werken, besluitvormingsalgoritmen aan te passen en hun prestaties in de loop van de tijd te verbeteren. Dit iteratieve leerproces stelt agents in staat zich aan te passen aan veranderende omstandigheden en gebruikersvoorkeuren, waardoor de algehele systeemeffectiviteit wordt verhoogd.

## Wat zijn de verschillen tussen het Microsoft Agent Framework en Microsoft Foundry Agent Service?

Er zijn veel manieren om deze benaderingen te vergelijken, maar laten we enkele belangrijke verschillen bekijken op het gebied van ontwerp, mogelijkheden en beoogde gebruiksscenario's:

## Microsoft Agent Framework (MAF)

Het Microsoft Agent Framework biedt een gestroomlijnde SDK voor het bouwen van AI-agents met behulp van `FoundryChatClient`. Het stelt ontwikkelaars in staat agents te creëren die Azure OpenAI-modellen gebruiken met ingebouwde tool-aanroepen, gespreksbeheer en beveiliging van ondernemingsniveau via Azure-identiteit.

**Gebruiksscenario's**: Het bouwen van productieklare AI-agents met toolgebruik, meertraps workflows en integraties voor ondernemingen.

Hier zijn enkele belangrijke kernconcepten van het Microsoft Agent Framework:

- **Agents**. Een agent wordt gemaakt via `FoundryChatClient` en geconfigureerd met een naam, instructies en tools. De agent kan:
  - **Gebruikersberichten verwerken** en antwoorden genereren met Azure OpenAI-modellen.
  - **Tools automatisch aanroepen** op basis van de context van het gesprek.
  - **Gespreksstatus bijhouden** over meerdere interacties heen.

  Hier is een codevoorbeeld dat laat zien hoe je een agent maakt:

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

- **Tools**. Het framework ondersteunt het definiëren van tools als Python-functies die de agent automatisch kan aanroepen. Tools worden geregistreerd bij het aanmaken van de agent:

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

- **Multi-Agentcoördinatie**. Je kunt meerdere agents creëren met verschillende specialisaties en hun werk coördineren:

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

- **Azure-identiteitsintegratie**. Het framework gebruikt `AzureCliCredential` (of `DefaultAzureCredential`) voor veilige, sleutelloze authenticatie, waardoor het beheer van API-sleutels niet meer nodig is.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (voorheen Azure AI Agent Service) is een beheerd platform voor het bouwen, implementeren en schalen van agents. Het ondersteunt prompt-agents, spraakgebaseerde prompt-agents en gehoste agents, met ondersteunde modellen en tools vanuit Microsoft Foundry.

Foundry biedt identiteit, schaalbaarheid en observeerbaarheid. Je keuze van agenttype bepaalt of Foundry de orkestratie beheert of dat je eigen agentcode draait.

Deze cursus gebruikt Microsoft Agent Framework met Foundry Agent Service V2. Zet je frameworkcode uit als een gehoste agent wanneer je Foundry-beheerde hosting wilt.

De previewstatus is afhankelijk van de functionaliteit. Het Microsoft Copilot-harnas (preview) is een optionele runtime, niet de status van de hele service.

De SDK-fragmenten en thread-/run-concepten hieronder illustreren de oudere Agent Service API, niet de V2 Responses API-stack van de cursus. Gebruik de gelinkte [huidige prompt-agentdocumentatie](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) voor dat model. Het oudere voorbeeld maakt een agent met een door de gebruiker gedefinieerde tool:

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

### Kernconcepten

Microsoft Foundry Agent Service heeft de volgende kernconcepten:

- **Agent**. Microsoft Foundry Agent Service integreert met Microsoft Foundry. Binnen Microsoft Foundry fungeert een AI Agent als een "slimme" microservice die gebruikt kan worden om vragen te beantwoorden (RAG), acties uit te voeren of workflows volledig te automatiseren. Dit bereikt het door de kracht van generatieve AI-modellen te combineren met tools die toegang hebben tot en interactie mogelijk maken met echte databronnen. Hier is een voorbeeld van een agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    In dit voorbeeld wordt een agent gemaakt met het model `gpt-5-mini`, een naam `my-agent` en instructies `You are helpful agent`. De agent is uitgerust met tools en middelen om taken voor code-interpretatie uit te voeren.

- **Thread en berichten**. De thread is een ander belangrijk concept. Het vertegenwoordigt een gesprek of interactie tussen een agent en een gebruiker. Threads kunnen worden gebruikt om de voortgang van een gesprek bij te houden, contextinformatie op te slaan en de status van de interactie te beheren. Hier is een voorbeeld van een thread:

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

    In de vorige code wordt een thread gemaakt. Daarna wordt een bericht naar de thread gestuurd. Door aanroep van `create_and_process_run` wordt de agent gevraagd werk op de thread uit te voeren. Uiteindelijk worden de berichten opgehaald en gelogd om de reactie van de agent te zien. De berichten geven de voortgang aan van het gesprek tussen de gebruiker en de agent. Het is ook belangrijk te begrijpen dat de berichten van verschillende types kunnen zijn zoals tekst, afbeelding of bestand, dat wil zeggen dat het werk van de agent bijvoorbeeld in een afbeelding of een tekstrespons heeft geresulteerd. Als ontwikkelaar kun je deze informatie dan gebruiken om de respons verder te verwerken of aan de gebruiker te presenteren.

- **Integreert met het Microsoft Agent Framework**. Microsoft Foundry Agent Service werkt naadloos samen met het Microsoft Agent Framework, wat betekent dat je agents kunt bouwen met `FoundryChatClient` en deze kunt inzetten via de Agent Service voor productieomgevingen.

**Gebruiksscenario's**: Microsoft Foundry Agent Service is ontworpen voor enterprise-applicaties die veilige, schaalbare en flexibele AI-agentimplementatie vereisen.

## Wat is het verschil tussen deze benaderingen?
 
Het lijkt inderdaad alsof er overlap is, maar er zijn enkele belangrijke verschillen in ontwerp, mogelijkheden en beoogde gebruiksscenario's:
 
- **Microsoft Agent Framework (MAF)**: Is een productieklare SDK voor het bouwen van AI-agents. Het biedt een gestroomlijnde API voor het creëren van agents met tool-aanroepen, gespreksbeheer en Azure-identiteitsintegratie.
- **Microsoft Foundry Agent Service**: Is een platform en implementatieservice in Microsoft Foundry voor agents. Het biedt ingebouwde connectiviteit met services zoals Azure OpenAI, Azure AI Search, Bing Search en code-executie.
 
Weet je nog niet zeker welke je moet kiezen?

### Gebruiksscenario's
 
Laten we kijken of we je kunnen helpen door enkele veelvoorkomende gebruiksscenario's door te nemen:
 
> V: Ik bouw productieklare AI-agent-applicaties en wil snel aan de slag
>

>A: Het Microsoft Agent Framework is een uitstekende keuze. Het biedt een eenvoudige, Python-achtige API via `FoundryChatClient` waarmee je agents met tools en instructies kunt definiëren in slechts een paar regels code.

>V: Ik heb een implementatie van ondernemingsniveau nodig met Azure-integraties zoals Search en code-executie
>
> A: Microsoft Foundry Agent Service is hier het meest geschikt voor. Het is een platformdienst die ingebouwde mogelijkheden biedt voor meerdere modellen, Azure AI Search, Bing Search en Azure Functions. Het maakt het gemakkelijk je agents in de Foundry Portal te bouwen en op grote schaal uit te rollen.
 
> V: Ik ben nog steeds verward, geef me gewoon één optie
>
> A: Begin met het Microsoft Agent Framework om je agents te bouwen en gebruik vervolgens Microsoft Foundry Agent Service wanneer je ze wilt implementeren en opschalen in productie. Deze aanpak laat je snel itereren op je agentlogica met een duidelijk pad naar enterprise-implementatie.
 
Laten we de belangrijkste verschillen samenvatten in een tabel:

| Framework | Focus | Kernconcepten | Gebruiksscenario's |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Gestroomlijnde agent SDK met toolaanroepingen | Agenten, Tools, Azure Identity | AI-agenten bouwen, toolgebruik, multi-stap workflows |
| Microsoft Foundry Agent Service | Flexibele modellen, enterprise security, codegeneratie, toolaanroepingen | Modulariteit, samenwerking, procesorkestratie | Veilige, schaalbare en flexibele AI-agent implementatie |

## Microsoft agenttypes in één oogopslag

Microsoft classificeert agenten per platform, dus hetzelfde woord kan verschillende keuzes beschrijven. Begin met één vraag: **wie beheert de orkestratie en runtime — Microsoft of jij?** Orkestratie betekent beslissen wat er daarna gebeurt: een model aanroepen, een tool gebruiken, of werk delegeren. De runtime is de omgeving die die stappen uitvoert.

Houd die vraag gescheiden van de op gedrag gebaseerde agenttypes uit Les 01. Een doelgerichte reisassistent kan verschillende Microsoft-platforms gebruiken. Hier kies je hoe je het bouwt en runt, niet het doel zelf wijzigen. Bepaal eerst hoeveel van de uitvoering van de agent je moet beheren en vergelijk dan de platformopties.

### Microsoft 365 Copilot

Als je gebruikers werken in Microsoft 365 Copilot, kies dan tussen het uitbreiden van Copilot's eigen engine en het verbinden van een agent met een eigen engine. Beide benaderingen kunnen een agent plaatsen waar mensen werken; het belangrijke verschil is wie controle heeft over de modellen en orkestratie.

| Type | Wat het is | Wie runt het | Bouw met |
| --- | --- | --- | --- |
| Declaratieve agent | Voegt jouw instructies, kennis en acties toe aan Copilot's orchestrator en modellen. Erft Microsoft 365 beveiliging, compliance en Verantwoordelijke AI vereisten. | Microsoft runt de engine in Microsoft 365. Geen extra agenthosting. | Agent Builder of Copilot Studio; Work IQ Dev Tools is de huidige aanbeveling voor ondersteunde pro-code scenario's. |
| Custom engine agent | Laat je modellen, orkestratie, kennis en vaardigheden kiezen voor complexe, autonome of agent-tot-agent scenario's. | Jouw gekozen engine runt buiten Copilot's ingebouwde orkestratie. Maatwerkoplossingen vereisen hosting buiten Microsoft 365; Copilot Studio biedt een beheerde optie. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Kies niet alleen op basis van de app waar de agent verschijnt. Een Teams- of Outlook-ervaring betekent niet automatisch een declaratieve agent. Als je eigen modellen en orkestratie achter die ervaring nodig hebt, overweeg dan een custom engine agent. Met een custom engine ben je ook verantwoordelijk voor het waarborgen dat je oplossing voldoet aan beveiligings-, compliance- en Verantwoordelijke AI-vereisten.

### Microsoft Foundry Agent Service

In Azure biedt Foundry Agent Service een vergelijkbare keuze tussen configuratie en code. Kies een promptagent wanneer instructies, een model en tools beschrijven wat je nodig hebt. Kies een hosted agent wanneer je applicatie het framework en de orkestratie moet leveren.

| Type | Wat het is | Wie runt het | Kies het wanneer |
| --- | --- | --- | --- |
| Promptagent | Een versieconfiguratie van model, instructies en tools, opgeroepen via de Responses API. | Foundry runt orkestratie en runtime. | Je wilt de snelste weg zonder orkestratiecode uit te rollen. |
| Stemgebaseerde promptagent | Een realtime spraakagent verbonden via Voice Live. | Foundry beheert spraakorkestratie. | Je hebt gesproken interacties nodig zonder spraakorkestratie te hosten. |
| Hosted agent | Jouw code en framework, zoals Microsoft Agent Framework of LangGraph, draaiend in een container. | Jij beheert de agentlogica; Foundry levert de eindpunt, identiteit, schaalvergroting en observeerbaarheid. | Je hebt je eigen framework, status, middleware of multi-agent orkestratie nodig. Dit is het deploypad voor de cursus Agent Framework-code. |

Foundry aanroepen vereist geen opgeslagen agent. Roep de Responses API direct aan als je applicatie bij elke aanvraag het model, instructies en tools levert. Houd deze optie gescheiden van een opgeslagen promptagent: de agentdefinitie leeft in je applicatie in plaats van in een versiebeheer Foundry agent resource.

> [!NOTE]
> Foundry declaratieve workflows (preview) zijn op 1 december 2026 stopgezet. Gebruik in plaats daarvan code-gebaseerde orkestratie met Microsoft Agent Framework. Deze stopzetting heeft geen effect op code-gebaseerde orkestratie in hosted agents. Zie de [workflow migratiehandleiding](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — een runtime, geen nieuw agenttype

Een harness is de engine rond het model die de agentlus draait. De **Microsoft Copilot harness (preview)** beslist de volgende stap tijdens runtime, roept tools aan, past vaardigheden toe, werkt met bestanden in een sandbox en delegeert taken aan subagenten. Microsoft runt die lus en sandbox; jij levert de kennis, vaardigheden en tools.

**In Foundry (publieke preview)**, aangekondigd op 28 oktober 2026, is de harness een optionele runtime voor promptagents. Je resource blijft een promptagent, en je roept hem nog steeds aan via de Responses API. Het kiezen van deze runtime verandert je agent niet in een hosted agent.

Het voegt ingebouwde bestandssysteem-, shell-, web-fetch- en subagenttools toe, samen met ondersteunde MCP-tools en herbruikbare vaardigheden verpakt als mappen met `SKILL.md`. Elk gesprek krijgt een aparte sandbox workspace. Verbind dit idee met [context engineering in Les 12](../12-context-engineering/README.md): vaardigheden geven de agent herbruikbare procedures en ondersteunende context voor zijn werk.

**In Copilot Studio (preview)** is de harness een alternatief voor de standaard harness. Beschrijf de agent in natuurlijke taal in plaats van expliciete gespreksonderwerpen te schrijven. Vaardigheden vervangen prompttools, hooks vervangen topics en de code-interpreter is ingebouwd. Memory (preview) voegt context toe van voorgaande interacties; bekijk [Les 13](../13-agent-memory/README.md) voor de onderliggende geheugenconcepten. Het bouwen, testen, evalueren en gebruiken van deze agenten kan Copilot Credits verbruiken via gebruiksgebaseerde facturering.

Controleer preview-beperkingen voordat je het kiest. In Foundry selecteer je de harness alleen bij het creëren van de agent; je kunt een bestaande agent niet wisselen, en bring-your-own-model wordt niet ondersteund. In Copilot Studio kies je ook bij creatie, maar de huidige documentatie ondersteunt het maken van een harness-gestuurde agent vanuit een standaard-harness agent; terugwisselen wordt niet ondersteund. Ga er niet van uit dat de twee platforms identieke migratieopties hebben. Microsoft raadt de Foundry harness preview niet aan voor productie workloads.

### Welke moet ik kiezen?

> Q: Mijn agent leeft in Teams of Outlook, en ik wil dat Microsoft alles runt.
>
> A: Kies een declaratieve agent met de Microsoft 365 Copilot engine.

> Q: Ik wil de snelste gereguleerde agent in Azure.
>
> A: Begin met een Foundry promptagent.

> Q: Mijn promptagent heeft multi-stap werk met bestanden, tools en vaardigheden nodig, en preview is oké.
>
> A: Overweeg een promptagent met de Microsoft Copilot harness (preview).

> Q: Ik heb mijn eigen framework, status, middleware of multi-agent orkestratie nodig.
>
> A: Kies een Foundry hosted agent.

> Q: Ik heb mijn eigen modellen en orkestratie nodig, maar gebruikers ontmoeten de agent in Microsoft 365 Copilot.
>
> A: Kies een custom engine agent.

Vuistregel: **Wil je dat Microsoft de hersenen runt? Declaratieve of promptagent. Wil je de hersenen zelf beheren? Custom engine of hosted agent.** Hier betekent "hersenen" orkestratie, niet alleen modelkeuze.

### Kennischeck

**1. Is de Microsoft Copilot harness een nieuw agenttype?**

<details>
<summary>Antwoord</summary>

Nee. Het is een runtime-keuze; een Foundry promptagent blijft een promptagent.
</details>

**2. Welk Foundry agenttype implementeert Microsoft Agent Framework-code?**

<details>
<summary>Antwoord</summary>

Een hosted agent.
</details>

**3. Welk Microsoft 365 agenttype gebruikt Copilot's eigen orchestrator?**

<details>
<summary>Antwoord</summary>

Een declaratieve agent.
</details>

## Kan ik mijn bestaande Azure-ecosysteemtools direct integreren, of heb ik standalone oplossingen nodig?

Het antwoord is ja, je kunt je bestaande Azure-ecosysteemtools direct integreren met name met Microsoft Foundry Agent Service, omdat het is gebouwd om naadloos met andere Azure-diensten samen te werken. Je kunt bijvoorbeeld Bing, Azure AI Search en Azure Functions integreren. Er is ook diepe integratie met Microsoft Foundry.

Het Microsoft Agent Framework integreert ook met Azure-diensten via `FoundryChatClient` en Azure Identity, zodat je Azure-diensten direct vanuit je agenttools kunt aanroepen.

## Voorbeeldcodes

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Meer vragen over AI Agent Frameworks?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, kantooruren bij te wonen en je vragen over AI Agents beantwoord te krijgen.

## Referenties

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Overzicht Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Vergelijk Microsoft 365 Copilot declaratieve en custom engine agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Overzicht Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agents in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gebruik de Microsoft Copilot harness met prompt agents (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Aankondiging Microsoft Copilot harness in Foundry (28 oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness in Copilot Studio (preview)</a>

## Vorige les

[Inleiding tot AI Agents en Agentgebruikscasussen](../01-intro-to-ai-agents/README.md)

## Volgende les

[Begrip van Agentic Design Patterns](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->