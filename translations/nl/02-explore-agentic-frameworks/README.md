[![AI-agentframeworks verkennen](../../../translated_images/nl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# AI-agentframeworks verkennen

AI-agentframeworks zijn softwareplatforms die zijn ontworpen om het maken, implementeren en beheren van AI-agents te vereenvoudigen. Deze frameworks bieden ontwikkelaars vooraf gebouwde componenten, abstracties en tools die de ontwikkeling van complexe AI-systemen stroomlijnen.

Met deze frameworks kunnen ontwikkelaars zich richten op de unieke aspecten van hun toepassingen, dankzij gestandaardiseerde oplossingen voor veelvoorkomende uitdagingen bij de ontwikkeling van AI-agents. Ze vergroten de schaalbaarheid, toegankelijkheid en efficiëntie bij het bouwen van AI-systemen.

## Inleiding 

In deze les behandelen we:

- Wat zijn AI-agentframeworks en wat kunnen ontwikkelaars ermee bereiken?
- Hoe kunnen teams deze gebruiken om snel prototypes te maken, te itereren en de mogelijkheden van hun agent te verbeteren?
- Wat zijn de verschillen tussen de frameworks en tools die zijn gemaakt door Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> en de <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan ik mijn bestaande Azure-ecosysteemtools rechtstreeks integreren, of heb ik zelfstandige oplossingen nodig?
- Wat is Microsoft Foundry Agent Service en hoe helpt dit mij?
- Welke Microsoft-agenttypen passen bij jouw behoeften, en hoe verandert de Microsoft Copilot-harnas (previewversie) de runtime?

## Leerdoelen

De doelen van deze les zijn je inzicht te geven in:

- De rol van AI-agentframeworks bij AI-ontwikkeling.
- Hoe je AI-agentframeworks kunt gebruiken om intelligente agents te bouwen.
- Belangrijke mogelijkheden die AI-agentframeworks bieden.
- De verschillen tussen Microsoft Agent Framework en Microsoft Foundry Agent Service.
- Hoe je Microsoft-agenttypen kiest op basis van wie de orkestratie en runtime beheert, en hoe je een agenttype onderscheidt van het Microsoft Copilot-harnas (previewversie).

## Wat zijn AI-agentframeworks en wat kunnen ontwikkelaars ermee doen?

Traditionele AI-frameworks kunnen je helpen AI in je apps te integreren en deze apps op de volgende manieren te verbeteren:

- **Personalisatie**: AI kan gebruikersgedrag en -voorkeuren analyseren om gepersonaliseerde aanbevelingen, content en ervaringen aan te bieden.
Voorbeeld: Streamingdiensten zoals Netflix gebruiken AI om films en series aan te bevelen op basis van de kijkgeschiedenis, wat de betrokkenheid en tevredenheid van gebruikers vergroot.
- **Automatisering en efficiëntie**: AI kan repetitieve taken automatiseren, workflows stroomlijnen en de operationele efficiëntie verbeteren.
Voorbeeld: Klantenservice-apps gebruiken AI-chatbots om veelvoorkomende vragen af te handelen. Zo worden reactietijden verkort en krijgen menselijke medewerkers meer ruimte voor complexere zaken.
- **Verbeterde gebruikerservaring**: AI kan de algehele gebruikerservaring verbeteren met intelligente functies zoals spraakherkenning, natuurlijke taalverwerking en voorspellende tekst.
Voorbeeld: Virtuele assistenten zoals Siri en Google Assistant gebruiken AI om spraakopdrachten te begrijpen en erop te reageren, zodat gebruikers gemakkelijker met hun apparaten kunnen werken.

### Dat klinkt allemaal geweldig, toch? Waarom hebben we dan AI-agentframeworks nodig?

AI-agentframeworks bieden meer dan alleen AI-frameworks. Ze zijn ontworpen om intelligente agents te maken die kunnen communiceren met gebruikers, andere agents en hun omgeving om specifieke doelen te bereiken. Deze agents kunnen zelfstandig gedrag vertonen, beslissingen nemen en zich aanpassen aan veranderende omstandigheden. Laten we enkele belangrijke mogelijkheden bekijken die AI-agentframeworks bieden:

- **Samenwerking en coördinatie tussen agents**: Maken het mogelijk meerdere AI-agents te creëren die kunnen samenwerken, communiceren en hun inspanningen coördineren om complexe taken op te lossen.
- **Taakautomatisering en -beheer**: Bieden mogelijkheden om workflows met meerdere stappen te automatiseren, taken te delegeren en taken tussen agents dynamisch te beheren.
- **Contextueel begrip en aanpassing**: Geven agents de mogelijkheid om context te begrijpen, zich aan veranderende omgevingen aan te passen en beslissingen te nemen op basis van realtime-informatie.

Kortom, met agents kun je meer doen: automatisering naar een hoger niveau tillen en intelligentere systemen maken die zich aan hun omgeving kunnen aanpassen en daarvan kunnen leren.

## Hoe maak je snel prototypes, itereer je en verbeter je de mogelijkheden van de agent?

Dit landschap ontwikkelt zich snel, maar de meeste AI-agentframeworks hebben een aantal gemeenschappelijke elementen die je kunnen helpen snel prototypes te maken en te itereren, namelijk modulaire componenten, samenwerkingstools en realtime leren. Laten we deze eens bekijken:

- **Gebruik modulaire componenten**: AI-SDK's bieden vooraf gebouwde componenten, zoals AI- en geheugenconnectors, functieaanroepen met natuurlijke taal of codeplug-ins, promptsjablonen en meer.
- **Maak gebruik van samenwerkingstools**: Ontwerp agents met specifieke rollen en taken, zodat ze samenwerkingsworkflows kunnen testen en verfijnen.
- **Leer in realtime**: Implementeer feedbackloops waarin agents leren van interacties en hun gedrag dynamisch aanpassen.

### Gebruik modulaire componenten

SDK's zoals Microsoft Agent Framework bieden vooraf gebouwde componenten, zoals AI-connectors, tooldefinities en agentbeheer.

**Hoe teams deze kunnen gebruiken**: Teams kunnen deze componenten snel samenstellen om een functioneel prototype te maken zonder helemaal opnieuw te beginnen. Zo kunnen ze snel experimenteren en itereren.

**Hoe het in de praktijk werkt**: Je kunt een vooraf gebouwde parser gebruiken om informatie uit gebruikersinvoer te halen, een geheugenmodule om gegevens op te slaan en op te halen, en een promptgenerator om met gebruikers te communiceren. Je hoeft deze componenten dus niet helemaal zelf te bouwen.

**Voorbeeldcode**. Laten we een voorbeeld bekijken van hoe je Microsoft Agent Framework kunt gebruiken met `FoundryChatClient` om het model met toolaanroepen te laten reageren op gebruikersinvoer:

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

In dit voorbeeld zie je hoe je een vooraf gebouwde parser kunt gebruiken om belangrijke informatie uit gebruikersinvoer te halen, zoals de vertrekplaats, bestemming en datum van een vluchtboeking. Dankzij deze modulaire aanpak kun je je richten op de logica op hoofdlijnen.

### Maak gebruik van samenwerkingstools

Frameworks zoals Microsoft Agent Framework maken het eenvoudiger om meerdere agents te creëren die kunnen samenwerken.

**Hoe teams deze kunnen gebruiken**: Teams kunnen agents met specifieke rollen en taken ontwerpen, zodat ze samenwerkingsworkflows kunnen testen en verfijnen en de algehele efficiëntie van het systeem kunnen verbeteren.

**Hoe het in de praktijk werkt**: Je kunt een team van agents maken waarin elke agent een gespecialiseerde functie heeft, zoals gegevens ophalen, analyseren of beslissingen nemen. Deze agents kunnen communiceren en informatie delen om een gemeenschappelijk doel te bereiken, bijvoorbeeld een gebruikersvraag beantwoorden of een taak uitvoeren.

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

In de voorgaande code zie je hoe je een taak kunt maken waarbij meerdere agents samenwerken om gegevens te analyseren. Elke agent voert een specifieke functie uit en de taak wordt uitgevoerd door de agents te coördineren om het gewenste resultaat te bereiken. Door gespecialiseerde agents met specifieke rollen te maken, kun je de efficiëntie en prestaties van taken verbeteren.

### Leer in realtime

Geavanceerde frameworks bieden mogelijkheden om context in realtime te begrijpen en je eraan aan te passen.

**Hoe teams deze kunnen gebruiken**: Teams kunnen feedbackloops implementeren waarin agents leren van interacties en hun gedrag dynamisch aanpassen. Zo worden hun mogelijkheden voortdurend verbeterd en verfijnd.

**Hoe het in de praktijk werkt**: Agents kunnen feedback van gebruikers, omgevingsgegevens en taakresultaten analyseren om hun kennisbank bij te werken, besluitvormingsalgoritmen aan te passen en hun prestaties na verloop van tijd te verbeteren. Dankzij dit iteratieve leerproces kunnen agents zich aanpassen aan veranderende omstandigheden en gebruikersvoorkeuren, waardoor het systeem als geheel effectiever wordt.

## Wat zijn de verschillen tussen Microsoft Agent Framework en Microsoft Foundry Agent Service?

Er zijn veel manieren om deze benaderingen te vergelijken. Laten we enkele belangrijke verschillen bekijken op het gebied van ontwerp, mogelijkheden en beoogde gebruiksscenario's:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework biedt SDK's om agents en workflows met meerdere agents te bouwen. `FoundryChatClient` verbindt je toepassing met een modelimplementatie in een Foundry-project; het maakt geen door Foundry beheerde agent aan en publiceert die ook niet. De code en tools worden uitgevoerd in het aanroepende proces, en Azure-identiteit biedt toegang zonder sleutels.

**Gebruiksscenario's**: Productieklare AI-agents bouwen met toolgebruik, workflows met meerdere stappen en integratiescenario's voor ondernemingen.

Hier volgen enkele belangrijke kernconcepten van Microsoft Agent Framework:

- **Agents**. `FoundryChatClient` is de modelclient. Door `provider.as_agent()` aan te roepen, maak je in je toepassing een Agent Framework-agent aan die is geconfigureerd met een naam, instructies en tools. De agent kan:
  - **Gebruikersberichten verwerken** en antwoorden genereren met een modelimplementatie in je Foundry-project.
  - **Tools aanroepen** automatisch op basis van de gesprekscontext.
  - **Een gesprek voortzetten** wanneer je toepassing dezelfde thread opnieuw gebruikt.

  Hier volgt een codefragment dat laat zien hoe je een agent maakt:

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

- **Tools**. Met het framework kun je tools definiëren als Python-functies die de agent automatisch kan aanroepen. Tools worden geregistreerd wanneer de agent wordt aangemaakt:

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

- **Coördinatie van meerdere agents**. Je kunt meerdere agents met verschillende specialisaties maken en hun werk coördineren:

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

- **Integratie met Azure Identity**. Het framework gebruikt `AzureCliCredential` (of `DefaultAzureCredential`) voor veilige verificatie zonder sleutels, zodat je API-sleutels niet rechtstreeks hoeft te beheren.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (voorheen Azure AI Agent Service) is een beheerd platform voor het bouwen, implementeren en schalen van agents. Het ondersteunt promptagents, spraakgestuurde promptagents en gehoste agents, met ondersteunde modellen en tools van Microsoft Foundry.

Foundry biedt identiteit, schaalbaarheid en waarneembaarheid. Het gekozen agenttype bepaalt of Foundry de orkestratie beheert of je eigen agentcode uitvoert.

Het belangrijkste Python-notebook voert de agent uit in je kernel en verstuurt aanvragen naar de Responses API van het project. Als je de agent in plaats daarvan in Foundry wilt uitvoeren, maak je een beheerde promptagent aan of implementeer je je frameworkcode als gehoste agent.

### Een beheerde promptagent maken

In tegenstelling tot `provider.as_agent()`, `project.agents.create_version()` slaat dit een versiebeheerdefinitie op in je project. Dit voorbeeld gebruikt de configuratie uit [Cursusinstelling](../00-course-setup/README.md). Het stelt een menuassistent twee vragen binnen hetzelfde gesprek en verwijdert daarna het gesprek en de versie die het heeft gemaakt.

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

### Een promptagent maken met het Microsoft Copilot-harnas (previewversie)

Het harnas is een optionele runtime voor een **nieuwe promptagent**, en geen ander agenttype. Voer het [voorbeeld voor het maken en aanroepen van het harnas](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) uit vanuit de hoofdmap van de repository nadat je [Cursusinstelling](../00-course-setup/README.md)hebt voltooid. Het gebruikt het projecteindpunt en de modelimplementatie in `.env`, maakt een promptagent met een unieke naam aan, roept deze aan via een agentgebonden Responses-client en verwijdert daarna het gesprek en de agent.

In het voorbeeld wordt het harnas gevraagd een fictief reisschema te maken en te lezen in de geïsoleerde werkruimte. De ingebouwde werkruimtetools zijn standaard ingeschakeld, maar de beschikbaarheid van modellen en tools is afhankelijk van de projectregio en het servicebeleid. Het project heeft **Foundry User**, nodig en het model moet redeneren en tools aanroepen ondersteunen in een regio waar het harnas beschikbaar is. Previewfuncties kunnen veranderen en Microsoft raadt de Foundry-harnaspreview niet aan voor productie. Het harnas vereist een expliciet gesprek en het agentgebonden eindpunt; vervang dit niet door het Responses-eindpunt op projectniveau of `previous_response_id`.

### Een gehoste agent implementeren

Een gehoste agent voert je frameworkcode uit in Foundry. Anders dan in het bovenstaande promptagentvoorbeeld worden bij deze aanpak toepassingscode verpakt en geïmplementeerd. Hiervoor zijn de rol **Foundry Project Manager** een compatibel project/model en vereisten voor gehoste agents nodig, zoals Application Insights. Volg de [quickstart voor gehoste agents](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) en het bijbehorende [Responses-voorbeeld van Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) voor een actuele end-to-endworkflow voor het maken, implementeren, aanroepen en opruimen.

De bestaande [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) laat zien hoe frameworkcode lokaal het Responses-protocol kan aanbieden; op zichzelf is dit geen Foundry-implementatie. Zie [Lesson 16](../16-deploying-scalable-agents/README.md) voor patronen voor productie-implementaties.

### Kernconcepten

- **Agentversie**: het model, de instructies en de tools die in Foundry zijn opgeslagen. Als je naar de agent verwijst met de naam, kan de service die definitie bij elke beurt gebruiken.
- **Gesprek**: de geschiedenis aan de servicekant die door beide aanroepen wordt gedeeld. Als je de ID opnieuw gebruikt, begrijpt de menuassistent waar 'het' naar verwijst.
- **Antwoord**: het resultaat van één beurt, dat tekst en toolaanroepen kan bevatten. Lees `output_text` voor een tekstantwoord.

Raadpleeg de [quickstart voor promptagents van Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) voor de levenscyclus van de service en voorbeelden in andere talen.

**Gebruiksscenario's**: Microsoft Foundry Agent Service is ontworpen voor bedrijfstoepassingen die een veilige, schaalbare en flexibele implementatie van AI-agents vereisen.

## Wat is het verschil tussen deze benaderingen?
 
Er lijkt inderdaad overlap te zijn, maar er zijn enkele belangrijke verschillen op het gebied van ontwerp, mogelijkheden en beoogde gebruiksscenario's:
 
- **Microsoft Agent Framework (MAF)**: Is een productieklare SDK voor het bouwen van AI-agents. Deze biedt een gestroomlijnde API om agents te maken met toolaanroepen, gespreksbeheer en integratie met Azure Identity.
- **Microsoft Foundry Agent Service**: Is een platform en implementatieservice voor agents in Microsoft Foundry. Het biedt ingebouwde connectiviteit met services zoals Azure OpenAI, Azure AI Search, Bing Search en code-uitvoering.
 
Weet je nog steeds niet welke je moet kiezen?

### Gebruiksscenario's
 
Laten we bekijken of we je kunnen helpen door enkele veelvoorkomende gebruiksscenario's te bespreken:
 
> V: Ik bouw productie-AI-agenttoepassingen en wil snel aan de slag
>

>A: Microsoft Agent Framework is een uitstekende keuze. Het biedt een eenvoudige, Pythonische API via `FoundryChatClient` waarmee je in slechts enkele regels code agents met tools en instructies kunt definiëren.

>V: Ik heb een implementatie op bedrijfsniveau nodig, met Azure-integraties zoals Search en code-uitvoering
>
> A: Microsoft Foundry Agent Service is de beste keuze. Het is een platformservice met ingebouwde mogelijkheden voor meerdere modellen, Azure AI Search, Bing Search en Azure Functions. Hiermee bouw je eenvoudig agents in de Foundry-portal en implementeer je ze op schaal.
 
> V: Ik ben nog steeds in de war. Geef me gewoon één optie.
>
> A: Begin met Microsoft Agent Framework om je agents te bouwen en gebruik vervolgens Microsoft Foundry Agent Service wanneer je ze in productie wilt implementeren en opschalen. Zo kun je je agentlogica snel aanpassen, terwijl je een duidelijk pad naar implementatie op bedrijfsniveau hebt.
 
Laten we de belangrijkste verschillen samenvatten in een tabel:

| Framework | Focus | Kernconcepten | Toepassingen |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Gestroomlijnde agent-SDK met toolaanroepen | Agents, tools, Azure Identity | AI-agents bouwen, tools gebruiken, workflows met meerdere stappen |
| Microsoft Foundry Agent Service | Flexibele modellen, beveiliging op bedrijfsniveau, codegeneratie, toolaanroepen | Modulariteit, samenwerking, procesorkestratie | Veilige, schaalbare en flexibele implementatie van AI-agents |

## Microsoft-agenttypen in één oogopslag

Microsoft deelt agents in op basis van platform, waardoor hetzelfde woord verschillende keuzes kan aanduiden. Begin met één vraag: **wie beheert de orkestratie en runtime — Microsoft of jij?** Orkestratie betekent bepalen wat er hierna gebeurt: een model aanroepen, een tool gebruiken of werk delegeren. De runtime is de omgeving waarin die stappen worden uitgevoerd.

Houd die vraag gescheiden van de op gedrag gebaseerde agenttypen in Les 01. Een doelgerichte reisassistent kan verschillende Microsoft-platforms gebruiken. Hier kies je hoe je de agent bouwt en uitvoert, niet wat het doel ervan is. Bepaal eerst in hoeverre je zelf verantwoordelijk wilt zijn voor de uitvoering van de agent en vergelijk daarna de platformopties.

### Microsoft 365 Copilot

Als je gebruikers met Microsoft 365 Copilot werken, kies je tussen het uitbreiden van de eigen engine van Copilot en het koppelen van een agent met een eigen engine. Beide benaderingen kunnen een agent beschikbaar maken op de plek waar mensen werken; het belangrijkste verschil is wie de modellen en orkestratie beheert.

| Type | Wat het is | Wie voert het uit | Bouwen met |
| --- | --- | --- | --- |
| Declaratieve agent | Voegt je instructies, kennis en acties toe aan de orkestrator en modellen van Copilot. Neemt de beveiligings-, nalevings- en Responsible AI-vereisten van Microsoft 365 over. | Microsoft voert de engine uit in Microsoft 365. Geen extra hosting voor agents nodig. | Agent Builder of Copilot Studio; Work IQ Dev Tools is de huidige aanbeveling voor ondersteunde scenario's met pro-code. |
| Agent met aangepaste engine | Hiermee kun je modellen, orkestratie, kennis en vaardigheden kiezen voor complexe, autonome of agent-tot-agentscenario's. | De engine van je keuze draait buiten de ingebouwde orkestratie van Copilot. Aangepaste oplossingen moeten buiten Microsoft 365 worden gehost; Copilot Studio biedt een beheerde optie. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Kies niet alleen op basis van de app waarin de agent verschijnt. Een Teams- of Outlook-ervaring betekent niet automatisch dat het om een declaratieve agent gaat. Als je achter die ervaring je eigen modellen en orkestratie nodig hebt, overweeg dan een agent met aangepaste engine. Met een aangepaste engine ben je ook zelf verantwoordelijk om ervoor te zorgen dat je oplossing voldoet aan de vereisten voor beveiliging, naleving en Responsible AI.

### Microsoft Foundry Agent Service

In Azure biedt Foundry Agent Service een vergelijkbare keuze tussen configuratie en code. Kies een promptagent als instructies, een model en tools beschrijven wat je nodig hebt. Kies een gehoste agent als je toepassing het framework en de orkestratie moet leveren.

| Type | Wat het is | Wie voert het uit | Kies dit wanneer |
| --- | --- | --- | --- |
| Promptagent | Een versiebeheerbare configuratie van een model, instructies en tools, aangeroepen via de Responses API. | Foundry voert de orkestratie en runtime uit. | Je wilt de snelste route zonder orkestratiecode te implementeren. |
| Promptagent met Microsoft Copilot-harnas (preview) | Hetzelfde type promptagent, met een optionele beheerde harnas-runtime. | Foundry voert het harnas en de geïsoleerde werkruimte uit. | Je hebt ondersteunde taken met meerdere stappen nodig waarbij bestanden, tools of vaardigheden worden gebruikt, en je accepteert de beperkingen van de preview. |
| Spraakgestuurde promptagent | Een realtime spraakagent die is verbonden via Voice Live. | Foundry beheert de spraakorkestratie. | Je hebt gesproken interacties nodig zonder zelf spraakorkestratie te hosten. |
| Gehoste agent | Je eigen code en framework, zoals Microsoft Agent Framework of LangGraph, uitgevoerd in een container. | Je beheert de agentlogica; Foundry levert het endpoint, de identiteit, schaalbaarheid en waarneembaarheid. | Je hebt je eigen framework, status, middleware of orkestratie van meerdere agents nodig. Dit is het implementatiepad voor de Agent Framework-code in de cursus. |

Voor het aanroepen van Foundry hoef je geen opgeslagen agent te gebruiken. Roep de Responses API rechtstreeks aan als je toepassing het model, de instructies en tools bij elk verzoek aanlevert. Houd deze optie apart van een opgeslagen promptagent: de agentdefinitie staat in je toepassing en niet in een versiebeheerbare Foundry-agentresource.

> [!NOTE]
> Declaratieve workflows van Foundry (preview) worden op 1 december 2026 buiten gebruik gesteld. Gebruik in plaats daarvan codegebaseerde orkestratie met Microsoft Agent Framework. Deze uitfasering heeft geen invloed op codegebaseerde orkestratie in gehoste agents. Zie de [richtlijnen voor de migratie van workflows](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-harnas — een runtime, geen nieuw agenttype

Een harnas is de engine rond het model die de agentlus uitvoert. Het **Microsoft Copilot-harnas (preview)** bepaalt tijdens runtime de volgende stap, roept tools aan, past vaardigheden toe, werkt met bestanden in een sandbox en delegeert taken aan subagents. Microsoft voert die lus en sandbox uit; jij levert de kennis, vaardigheden en tools.

**In Foundry (openbare preview)**, aangekondigd op 28 oktober 2026, is het harnas een optionele runtime voor promptagents. Je resource blijft een promptagent en je roept deze nog steeds aan via de Responses API. Als je deze runtime selecteert, wordt je agent geen gehoste agent.

Het bevat ingebouwde tools voor bestandssystemen, shells, webophalen en subagents, naast ondersteunde MCP-tools en herbruikbare vaardigheden die als mappen zijn verpakt met `SKILL.md`. Elke conversatie krijgt een afzonderlijke sandboxwerkruimte. Koppel dit aan [contextengineering in Les 12](../12-context-engineering/README.md): vaardigheden geven de agent herbruikbare procedures en ondersteunende context voor zijn werk.

**In Copilot Studio (preview)**, is het harnas een alternatief voor het standaardharnas. Beschrijf de agent in natuurlijke taal in plaats van expliciete gespreksonderwerpen te schrijven. Vaardigheden vervangen prompttools, hooks vervangen onderwerpen en de code-interpreter is ingebouwd. Geheugen (preview) voegt context uit eerdere interacties toe; raadpleeg [Les 13](../13-agent-memory/README.md) voor de onderliggende geheugenconcepten. Het bouwen, testen, evalueren en gebruiken van deze agents kan Copilot Credits verbruiken via facturering op basis van gebruik.

Controleer de beperkingen van de preview voordat je hiervoor kiest. Selecteer in Foundry het harnas alleen bij het maken van de agent; je kunt een bestaande agent niet omschakelen en je eigen model meenemen wordt niet ondersteund. In Copilot Studio kies je het ook bij het maken, maar de huidige documentatie ondersteunt het maken van een agent met harnas op basis van een agent met een standaardharnas; terugschakelen wordt niet ondersteund. Ga er niet van uit dat de migratiemogelijkheden op beide platforms hetzelfde zijn. Microsoft raadt de Foundry-harnaspreview niet aan voor productieworkloads.

### Welke moet ik kiezen?

> V: Mijn agent staat in Teams of Outlook en ik wil dat Microsoft alles uitvoert.
>
> A: Kies een declaratieve agent met de engine van Microsoft 365 Copilot.

> V: Ik wil de snelste agent in Azure die aan governance-eisen voldoet.
>
> A: Begin met een Foundry-promptagent.

> V: Mijn promptagent heeft taken met meerdere stappen nodig waarbij bestanden, tools en vaardigheden worden gebruikt, en een preview is prima.
>
> A: Overweeg een promptagent met het Microsoft Copilot-harnas (preview).

> V: Ik heb mijn eigen framework, status, middleware of orkestratie van meerdere agents nodig.
>
> A: Kies een gehoste Foundry-agent.

> V: Ik heb mijn eigen modellen en orkestratie nodig, maar gebruikers moeten de agent tegenkomen in Microsoft 365 Copilot.
>
> A: Kies een agent met aangepaste engine.

Vuistregel: **Wil je dat Microsoft het brein uitvoert? Kies een declaratieve agent of promptagent. Wil je zelf het brein beheren? Kies een agent met aangepaste engine of een gehoste agent.** Hier betekent 'brein' orkestratie, niet alleen de keuze van het model.

### Kennischeck

**1. Is het Microsoft Copilot-harnas een nieuw agenttype?**

<details>
<summary>Antwoord</summary>

Nee. Het is een runtimekeuze; een Foundry-promptagent blijft een promptagent.
</details>

**2. Welk Foundry-agenttype implementeert Microsoft Agent Framework-code?**

<details>
<summary>Antwoord</summary>

Een gehoste agent.
</details>

**3. Welk Microsoft 365-agenttype gebruikt de eigen orkestrator van Copilot?**

<details>
<summary>Antwoord</summary>

Een declaratieve agent.
</details>

## Kan ik mijn bestaande tools uit het Azure-ecosysteem rechtstreeks integreren, of heb ik zelfstandige oplossingen nodig?

Het antwoord is ja: je kunt je bestaande tools uit het Azure-ecosysteem rechtstreeks integreren, met name met Microsoft Foundry Agent Service, omdat deze is gebouwd om naadloos met andere Azure-services samen te werken. Je kunt bijvoorbeeld Bing, Azure AI Search en Azure Functions integreren. Er is ook een diepe integratie met Microsoft Foundry.

Microsoft Agent Framework kan ook met Azure-services worden geïntegreerd via `FoundryChatClient` en Azure Identity, zodat je Azure-services rechtstreeks vanuit je agenttools kunt aanroepen.

## Voorbeeldcode

Voltooi voor het Foundry-notebook de [cursusinstallatie en aanmeldingscontroles](../00-course-setup/README.md#verify-your-setup). Het afzonderlijke Azure OpenAI-notebook roept rechtstreeks een model aan; een geslaagde uitvoering daarvan controleert niet of je toegang hebt tot je Foundry-project.

- Portaloefening: [Een agent maken in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Een Foundry-promptagent met het Copilot-harnas maken en aanroepen (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Een gehoste Agent Framework-agent implementeren](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Heb je nog vragen over AI-agentframeworks?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Verwijzingen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Overzicht van Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Declaratieve agents en agents met aangepaste engine in Microsoft 365 Copilot vergelijken</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Overzicht van Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptagents in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Een gehoste agent implementeren</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Voorbeeld van een gehoste agent met Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Het Microsoft Copilot-harnas gebruiken met promptagents (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Aankondiging van het Microsoft Copilot-harnas in Foundry (28 oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-harnas in Copilot Studio (preview)</a>

## Vorige les

[Inleiding tot AI-agents en gebruiksscenario's voor agents](../01-intro-to-ai-agents/README.md)

## Volgende les

[Inzicht in agentische ontwerppatronen](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->