# Werken met agentische protocollen (MCP, A2A en NLWeb)

[![Agentische protocollen](../../../translated_images/nl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Naarmate het gebruik van AI-agenten toeneemt, groeit ook de behoefte aan protocollen die standaardisatie en beveiliging waarborgen en open innovatie ondersteunen. In deze les behandelen we 3 protocollen die aan deze behoefte willen voldoen: het Model Context Protocol (MCP), Agent to Agent (A2A) en Natural Language Web (NLWeb).

## Inleiding

In deze les behandelen we:

• Hoe **MCP** AI-agenten toegang geeft tot externe tools en gegevens om gebruikerstaken uit te voeren.

• Hoe **A2A** communicatie en samenwerking tussen verschillende AI-agenten mogelijk maakt.

• Hoe **NLWeb** interfaces in natuurlijke taal naar elke website brengt, zodat AI-agenten de inhoud kunnen ontdekken en ermee kunnen interageren.

## Leerdoelen

• **De kern identificeren** van het doel en de voordelen van MCP, A2A en NLWeb in de context van AI-agenten.

• **Uitleggen** hoe elk protocol communicatie en interactie tussen LLM's, tools en andere agenten mogelijk maakt.

• **De verschillende rollen herkennen** die elk protocol speelt bij het bouwen van complexe agentische systemen.

## Model Context Protocol

Het **Model Context Protocol (MCP)** is een open standaard die applicaties een gestandaardiseerde manier biedt om context en tools aan LLM's beschikbaar te stellen. Dit fungeert als een "universele adapter" voor verschillende gegevensbronnen en tools, waarmee AI-agenten op consistente wijze verbinding kunnen maken.

Laten we de onderdelen van MCP bekijken, de voordelen ten opzichte van direct API-gebruik en een voorbeeld van hoe AI-agenten een MCP-server kunnen gebruiken.

### Kernonderdelen van MCP

MCP werkt met een **client-serverarchitectuur** en de kernonderdelen zijn:

• **Hosts** zijn LLM-applicaties (bijvoorbeeld een code-editor zoals VSCode) die verbindingen met een MCP-server tot stand brengen.

• **Clients** zijn onderdelen binnen de hostapplicatie die één-op-éénverbindingen met servers onderhouden.

• **Servers** zijn lichte programma's die specifieke mogelijkheden beschikbaar stellen.

Het protocol omvat drie kernprimitieven: de mogelijkheden van een MCP-server:

• **Tools**: Dit zijn afzonderlijke acties of functies die een AI-agent kan aanroepen om een actie uit te voeren. Een weerservice kan bijvoorbeeld een tool "get weather" aanbieden, of een e-commerceserver een tool "purchase product". MCP-servers vermelden de naam, beschrijving en het invoer-/uitvoerschema van elke tool in hun lijst met mogelijkheden.

• **Resources**: Dit zijn alleen-lezen gegevensitems of documenten die een MCP-server beschikbaar kan stellen en die clients op verzoek kunnen ophalen. Voorbeelden zijn bestandsinhoud, databasegegevens of logbestanden. Resources kunnen tekst bevatten (zoals code of JSON) of binair materiaal (zoals afbeeldingen of PDF's).

• **Prompts**: Dit zijn vooraf gedefinieerde sjablonen met voorgestelde prompts, waarmee complexere workflows mogelijk worden.

### Voordelen van MCP

MCP biedt AI-agenten aanzienlijke voordelen:

• **Dynamische ontdekking van tools**: Agenten kunnen dynamisch een lijst ontvangen van de beschikbare tools op een server, samen met beschrijvingen van hun werking. Dit verschilt van traditionele API's, waarvoor integraties vaak statisch moeten worden geprogrammeerd. Dat betekent dat elke API-wijziging codeaanpassingen vereist. MCP biedt een aanpak waarbij je maar één keer hoeft te integreren, wat de flexibiliteit vergroot.

• **Interoperabiliteit tussen LLM's**: MCP werkt met verschillende LLM's, zodat je flexibel van basismodel kunt wisselen om te bepalen welk model het beste presteert.

• **Gestandaardiseerde beveiliging**: MCP bevat een standaardmethode voor authenticatie, waardoor het eenvoudiger wordt om de toegang tot extra MCP-servers uit te breiden. Dit is eenvoudiger dan het beheren van verschillende sleutels en authenticatiemethoden voor uiteenlopende traditionele API's.

### MCP-voorbeeld

![MCP-diagram](../../../translated_images/nl/mcp-diagram.e4ca1cbd551444a1.webp)

Stel dat een gebruiker met een AI-assistent op basis van MCP een vlucht wil boeken.

1. **Verbinding**: De AI-assistent (de MCP-client) maakt verbinding met een MCP-server van een luchtvaartmaatschappij.

2. **Tools ontdekken**: De client vraagt de MCP-server van de luchtvaartmaatschappij: "Welke tools zijn beschikbaar?" De server antwoordt met tools zoals "search flights" en "book flights".

3. **Tool aanroepen**: Vervolgens vraag je de AI-assistent: "Zoek alsjeblieft een vlucht van Portland naar Honolulu." De AI-assistent gebruikt zijn LLM om vast te stellen dat de tool "search flights" moet worden aangeroepen en geeft de relevante parameters (vertrekplaats, bestemming) door aan de MCP-server.

4. **Uitvoering en antwoord**: De MCP-server fungeert als wrapper en voert de daadwerkelijke aanroep uit naar de interne boekings-API van de luchtvaartmaatschappij. Vervolgens ontvangt de server de vluchtgegevens (bijvoorbeeld JSON-gegevens) en stuurt die terug naar de AI-assistent.

5. **Verdere interactie**: De AI-assistent toont de vluchtopties. Nadat je een vlucht hebt gekozen, kan de assistent de tool "book flight" op dezelfde MCP-server aanroepen om de boeking af te ronden.

## Agent-to-Agent-protocol (A2A)

Waar MCP zich richt op het verbinden van LLM's met tools, gaat het **Agent-to-Agent- (A2A) protocol** een stap verder door communicatie en samenwerking tussen verschillende AI-agenten mogelijk te maken. A2A verbindt AI-agenten van verschillende organisaties, omgevingen en technologiestacks om een gedeelde taak uit te voeren.

We bekijken de onderdelen en voordelen van A2A, en een voorbeeld van hoe het kan worden toegepast in onze reisapplicatie.

Het [notebook travel-agent](./code_samples/11-a2a-agent-framework.ipynb) geeft berichten door tussen agenten binnen één Python-proces. Het gebruikt de [standaardconfiguratie van de cursus](../00-course-setup/README.md), geen A2A-client of -server.

Om in plaats daarvan verbinding te maken met een externe A2A-agent, installeer je de [optionele A2A-vereisten](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) in dezelfde omgeving. Voer vanuit de hoofdmap van de repository het volgende uit `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Hiermee installeer je Microsoft's preview `agent-framework-a2a` adapter en de compatibele `a2a-sdk` protoc bibliotheek. Zie [Verbinding maken met een A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) voor een clientvoorbeeld.

### Kernonderdelen van A2A

A2A richt zich op communicatie tussen agenten en samenwerking om een deeltaak van de gebruiker uit te voeren. Elk onderdeel van het protocol draagt hieraan bij:

#### Agent Card

Net zoals een MCP-server een lijst met tools deelt, bevat een Agent Card:
- De naam van de agent.
- Een **beschrijving van de algemene taken** die deze uitvoert.
- Een **lijst met specifieke vaardigheden** met beschrijvingen die andere agenten helpen (of zelfs menselijke gebruikers) te begrijpen wanneer en waarom ze die agent zouden willen aanroepen.
- De **huidige endpoint-URL** van de agent
- De **versie** en **mogelijkheden** van de agent, zoals streamingantwoorden en pushmeldingen.

#### Agent Executor

De Agent Executor is verantwoordelijk voor **het doorgeven van de context van het gebruikersgesprek aan de externe agent**, De externe agent heeft deze context nodig om de uit te voeren taak te begrijpen. In een A2A-server gebruikt een agent zijn eigen Large Language Model (LLM) om binnenkomende verzoeken te verwerken en taken uit te voeren met eigen interne tools.

#### Artifact

Zodra een externe agent de gevraagde taak heeft voltooid, wordt het resultaat als artifact aangemaakt. Een artifact **bevat het resultaat van het werk van de agent**, een **beschrijving van wat is voltooid**, en de **tekstuele context** die via het protocol wordt verstuurd. Nadat het artifact is verstuurd, wordt de verbinding met de externe agent gesloten totdat die opnieuw nodig is.

#### Event Queue

Dit onderdeel wordt gebruikt voor **het verwerken van updates en het doorgeven van berichten**. Dit is vooral belangrijk in productieomgevingen met agentische systemen, om te voorkomen dat de verbinding tussen agenten wordt gesloten voordat een taak is voltooid, met name wanneer het voltooien ervan langer kan duren.

### Voordelen van A2A

• **Betere samenwerking**: Hiermee kunnen agenten van verschillende leveranciers en platforms met elkaar communiceren, context delen en samenwerken. Zo wordt naadloze automatisering mogelijk tussen systemen die traditioneel niet met elkaar verbonden zijn.

• **Flexibele modelkeuze**: Elke A2A-agent kan zelf bepalen welke LLM wordt gebruikt om verzoeken af te handelen. Zo kan per agent een geoptimaliseerd of verfijnd model worden gebruikt, anders dan bij sommige MCP-scenario's met één LLM-verbinding.

• **Ingebouwde authenticatie**: Authenticatie is rechtstreeks geïntegreerd in het A2A-protocol en biedt zo een robuust beveiligingskader voor interacties tussen agenten.

### A2A-voorbeeld

![A2A-diagram](../../../translated_images/nl/A2A-Diagram.8666928d648acc26.webp)

Laten we ons scenario voor het boeken van reizen verder uitwerken, maar deze keer met A2A.

1. **Gebruikersverzoek aan meerdere agenten**: Een gebruiker communiceert met een A2A-client van een "Travel Agent"/-agent, bijvoorbeeld met het verzoek: "Boek alsjeblieft een complete reis naar Honolulu voor volgende week, inclusief vluchten, een hotel en een huurauto."

2. **Coördinatie door de reisagent**: De Travel Agent ontvangt dit complexe verzoek. De agent gebruikt zijn LLM om over de taak na te denken en te bepalen dat interactie met andere gespecialiseerde agenten nodig is.

3. **Communicatie tussen agenten**: Vervolgens gebruikt de Travel Agent het A2A-protocol om verbinding te maken met onderliggende agenten, zoals een "Airline Agent", een "Hotel Agent" en een "Car Rental Agent" die door verschillende bedrijven zijn ontwikkeld.

4. **Uitvoering van gedelegeerde taken**: De Travel Agent stuurt specifieke taken naar deze gespecialiseerde agenten (bijvoorbeeld: "Zoek vluchten naar Honolulu", "Boek een hotel", "Huur een auto"). Elk van deze gespecialiseerde agenten, die hun eigen LLM's gebruiken en hun eigen tools inzetten (mogelijk zelf ook MCP-servers), voert het eigen deel van de boeking uit.

5. **Samengesteld antwoord**: Zodra alle onderliggende agenten hun taken hebben voltooid, verzamelt de Travel Agent de resultaten (vluchtgegevens, hotelbevestiging, autohuurboeking) en stuurt een uitgebreid antwoord in chatstijl terug naar de gebruiker.

## Natural Language Web (NLWeb)

Websites zijn al lange tijd de belangrijkste manier waarop gebruikers toegang krijgen tot informatie en gegevens op internet.

Laten we de verschillende onderdelen en voordelen van NLWeb bekijken, en aan de hand van onze reisapplicatie zien hoe NLWeb werkt.

### Onderdelen van NLWeb

- **NLWeb-applicatie (kernservicecode)**: Het systeem dat vragen in natuurlijke taal verwerkt. Het verbindt de verschillende onderdelen van het platform om antwoorden te genereren. Je kunt het zien als de **motor achter de functies voor natuurlijke taal** van een website.

- **NLWeb-protocol**: Dit is een **basisset regels voor interactie in natuurlijke taal** met een website. Het verstuurt antwoorden in JSON-indeling (vaak met gebruik van Schema.org). Het doel is een eenvoudige basis te bieden voor het “AI-web”, net zoals HTML het mogelijk maakte om online documenten te delen.

- **MCP-server (Model Context Protocol-eindpunt)**: Elke NLWeb-configuratie werkt ook als een **MCP-server**. Dit betekent dat deze **tools kan delen (zoals een methode voor “vragen stellen”) en gegevens** met andere AI-systemen. In de praktijk maakt dit de inhoud en mogelijkheden van de website bruikbaar voor AI-agenten, zodat de site deel kan worden van het bredere “agentecosysteem”.

- **Embeddingmodellen**: Deze modellen worden gebruikt om **website-inhoud om te zetten in numerieke representaties, genaamd vectoren** (embeddings). Deze vectoren leggen betekenis vast op een manier die computers kunnen vergelijken en doorzoeken. Ze worden opgeslagen in een speciale database, en gebruikers kunnen kiezen welk embeddingmodel ze willen gebruiken.

- **Vectordatabase (Ophaalmechanisme)**: Deze database **slaat de embeddings van de website-inhoud op**. Wanneer iemand een vraag stelt, doorzoekt NLWeb de vectordatabase om snel de meest relevante informatie te vinden. De database levert een snelle lijst met mogelijke antwoorden, gerangschikt op overeenkomst. NLWeb werkt met verschillende systemen voor vectoropslag, zoals Qdrant, Snowflake, Milvus, Azure AI Search en Elasticsearch.

### NLWeb in de praktijk

![NLWeb](../../../translated_images/nl/nlweb-diagram.c1e2390b310e5fe4.webp)

Denk opnieuw aan onze reisboekingswebsite, maar deze keer aangedreven door NLWeb.

1. **Gegevens opnemen**: De bestaande productcatalogi van de reiswebsite (bijvoorbeeld vluchtaanbiedingen, hotelbeschrijvingen en reispakketten) zijn opgemaakt met Schema.org of ingeladen via RSS-feeds. De tools van NLWeb nemen deze gestructureerde gegevens op, maken embeddings en slaan ze op in een lokale of externe vectordatabase.

2. **Zoekopdracht in natuurlijke taal (Mens)**: Een gebruiker bezoekt de website en typt in plaats van door menu's te navigeren het volgende in een chatinterface: "Zoek voor volgende week een gezinsvriendelijk hotel in Honolulu met een zwembad."

3. **Verwerking door NLWeb**: De NLWeb-applicatie ontvangt deze zoekopdracht. De applicatie stuurt de opdracht naar een LLM voor interpretatie en doorzoekt tegelijkertijd de vectordatabase op relevante hotelvermeldingen.

4. **Nauwkeurige resultaten**: De LLM helpt de zoekresultaten uit de database te interpreteren, de beste overeenkomsten te vinden op basis van de criteria "gezinsvriendelijk", "zwembad" en "Honolulu", en vervolgens een antwoord in natuurlijke taal op te stellen. Belangrijk is dat het antwoord verwijst naar echte hotels uit de catalogus van de website, zodat er geen informatie wordt verzonnen.

5. **Interactie met AI-agenten**: Omdat NLWeb als MCP-server fungeert, kan ook een externe AI-reisagent verbinding maken met de NLWeb-instantie van deze website. De AI-agent kan vervolgens de `ask` MCP-methode gebruiken om de website rechtstreeks te bevragen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. De NLWeb-instantie verwerkt dit en gebruikt daarbij de database met restaurantinformatie (indien geladen), waarna een gestructureerd JSON-antwoord wordt teruggestuurd.

### Meer vragen over MCP/A2A/of NLWeb?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agenten.

## Bronnen

- [MCP voor beginners](https://aka.ms/mcp-for-beginners)  
- [MCP-tools van Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migreren naar MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repository](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Vorige les

[AI-agents in productie](../10-ai-agents-production/README.md)

## Volgende les

[Contextengineering voor AI-agents](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->