# Agentische protocollen gebruiken (MCP, A2A en NLWeb)

[![Agentische protocollen](../../../translated_images/nl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Naarmate het gebruik van AI-agents toeneemt, groeit ook de behoefte aan protocollen die standaardisatie en beveiliging waarborgen en open innovatie ondersteunen. In deze les behandelen we 3 protocollen die aan deze behoefte willen voldoen: Model Context Protocol (MCP), Agent to Agent (A2A) en Natural Language Web (NLWeb).

## Inleiding

In deze les behandelen we:

• Hoe **MCP** AI-agents toegang geeft tot externe tools en gegevens om gebruikerstaken uit te voeren.

•  Hoe **A2A** communicatie en samenwerking tussen verschillende AI-agents mogelijk maakt.

• Hoe **NLWeb** natuurlijke-taalinterfaces naar elke website brengt, zodat AI-agents de inhoud kunnen ontdekken en ermee kunnen communiceren.

## Leerdoelen

• **De kerndoelen en voordelen identificeren** van MCP, A2A en NLWeb in de context van AI-agents.

• **Uitleggen** hoe elk protocol communicatie en interactie tussen LLM's, tools en andere agents mogelijk maakt.

• **Herkennen** welke verschillende rollen elk protocol speelt bij het bouwen van complexe agentische systemen.

## Model Context Protocol

Het **Model Context Protocol (MCP)** is een open standaard die applicaties een gestandaardiseerde manier biedt om context en tools aan LLM's te leveren. Dit maakt een 'universele adapter' mogelijk voor verschillende gegevensbronnen en tools waarmee AI-agents op een consistente manier verbinding kunnen maken.

Laten we de onderdelen van MCP bekijken, de voordelen ervan ten opzichte van direct API-gebruik en een voorbeeld van hoe AI-agents een MCP-server kunnen gebruiken.

### Kernonderdelen van MCP

MCP werkt volgens een **client-serverarchitectuur** en bestaat uit de volgende kernonderdelen:

• **Hosts** zijn LLM-applicaties (bijvoorbeeld een code-editor zoals VSCode) die de verbindingen met een MCP-server tot stand brengen.

• **Clients** zijn onderdelen binnen de hostapplicatie die één-op-éénverbindingen met servers onderhouden.

• **Servers** zijn lichtgewicht programma's die specifieke mogelijkheden beschikbaar stellen.

Het protocol bevat drie kernprimitieven die de mogelijkheden van een MCP-server vormen:

• **Tools**: Dit zijn afzonderlijke acties of functies die een AI-agent kan aanroepen om een handeling uit te voeren. Zo kan een weerservice een tool 'weer ophalen' beschikbaar stellen, of kan een e-commerceserver een tool 'product kopen' beschikbaar stellen. MCP-servers vermelden de naam, beschrijving en invoer-/uitvoerschema's van elke tool in hun overzicht van mogelijkheden.

• **Resources**: Dit zijn alleen-lezengegevensitems of documenten die een MCP-server kan leveren en die clients op verzoek kunnen ophalen. Voorbeelden zijn bestandsinhoud, databaserecords of logbestanden. Resources kunnen tekst zijn (zoals code of JSON) of binair (zoals afbeeldingen of PDF's).

• **Prompts**: Dit zijn vooraf gedefinieerde sjablonen met voorgestelde prompts, waarmee complexere werkstromen mogelijk zijn.

### Voordelen van MCP

MCP biedt aanzienlijke voordelen voor AI-agents:

• **Dynamische ontdekking van tools**: Agents kunnen dynamisch een lijst ontvangen van beschikbare tools van een server, met beschrijvingen van hun functies. Dit verschilt van traditionele API's, waarvoor integraties vaak statisch moeten worden geprogrammeerd. Dat betekent dat elke API-wijziging codeaanpassingen vereist. MCP biedt een aanpak waarbij je maar één keer hoeft te integreren, wat leidt tot een grotere aanpasbaarheid.

• **Interoperabiliteit tussen LLM's**: MCP werkt met verschillende LLM's, waardoor je flexibel tussen kernmodellen kunt wisselen om betere prestaties te evalueren.

• **Gestandaardiseerde beveiliging**: MCP bevat een standaardmethode voor verificatie, waardoor het eenvoudiger schaalbaar is om toegang tot extra MCP-servers toe te voegen. Dit is eenvoudiger dan het beheren van verschillende sleutels en verificatiemethoden voor uiteenlopende traditionele API's.

### MCP-voorbeeld

![MCP-diagram](../../../translated_images/nl/mcp-diagram.e4ca1cbd551444a1.webp)

Stel je voor dat een gebruiker een vlucht wil boeken met een AI-assistent die door MCP wordt aangestuurd.

1. **Verbinding**: De AI-assistent (de MCP-client) maakt verbinding met een MCP-server van een luchtvaartmaatschappij.

2. **Tools ontdekken**: De client vraagt de MCP-server van de luchtvaartmaatschappij: 'Welke tools zijn beschikbaar?' De server antwoordt met tools zoals 'vluchten zoeken' en 'vluchten boeken'.

3. **Een tool aanroepen**: Vervolgens vraag je de AI-assistent: 'Zoek een vlucht van Portland naar Honolulu.' De AI-assistent gebruikt zijn LLM om vast te stellen dat de tool 'vluchten zoeken' moet worden aangeroepen en geeft de relevante parameters (vertrekpunt, bestemming) door aan de MCP-server.

4. **Uitvoering en antwoord**: De MCP-server fungeert als wrapper en voert de daadwerkelijke aanroep uit naar de interne boekings-API van de luchtvaartmaatschappij. Vervolgens ontvangt de server de vluchtgegevens (bijvoorbeeld JSON-gegevens) en stuurt die terug naar de AI-assistent.

5. **Verdere interactie**: De AI-assistent toont de vluchtopties. Zodra je een vlucht selecteert, kan de assistent de tool 'vlucht boeken' op dezelfde MCP-server aanroepen en de boeking voltooien.

## Agent-to-Agent Protocol (A2A)

Waar MCP zich richt op het verbinden van LLM's met tools, gaat het **Agent-to-Agent (A2A)-protocol** een stap verder door communicatie en samenwerking tussen verschillende AI-agents mogelijk te maken. A2A verbindt AI-agents uit verschillende organisaties, omgevingen en technologiestacks om een gedeelde taak uit te voeren.

We bekijken de onderdelen en voordelen van A2A, en een voorbeeld van hoe het kan worden toegepast in onze reisapplicatie.

Het [notebook voor de reisagent](./code_samples/11-a2a-agent-framework.ipynb) geeft berichten door tussen agents in één Python-proces. Het gebruikt de [standaardinstellingen voor de cursus](../00-course-setup/README.md), niet een A2A-client of -server.

Als je in plaats daarvan verbinding wilt maken met een externe A2A-agent, installeer je de [optionele A2A-vereisten](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) in dezelfde omgeving. Voer vanuit de hoofdmap van de repository `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` uit. Hiermee installeer je de preview-adapter van Microsoft `agent-framework-a2a` en de compatibele protocolbibliotheek `a2a-sdk`. Zie [Verbinding maken met een A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) voor een clientvoorbeeld.

### Kernonderdelen van A2A

A2A richt zich op het mogelijk maken van communicatie tussen agents en op het laten samenwerken van agents om een deeltaak van een gebruiker uit te voeren. Elk onderdeel van het protocol draagt hieraan bij:

#### Agent Card

Net zoals een MCP-server een lijst met tools deelt, bevat een Agent Card:
- De naam van de agent.
- Een **beschrijving van de algemene taken** die deze uitvoert.
- Een **lijst met specifieke vaardigheden** en beschrijvingen om andere agents (of zelfs menselijke gebruikers) te helpen begrijpen wanneer en waarom ze die agent zouden willen aanroepen.
- De **huidige eindpunt-URL** van de agent
- De **versie** en **mogelijkheden** van de agent, zoals gestreamde reacties en pushmeldingen.

#### Agent Executor

De Agent Executor is verantwoordelijk voor het **doorgeven van de context van de gebruikerschat aan de externe agent**. De externe agent heeft deze informatie nodig om de uit te voeren taak te begrijpen. Op een A2A-server gebruikt een agent zijn eigen Large Language Model (LLM) om binnenkomende verzoeken te ontleden en taken uit te voeren met behulp van zijn eigen interne tools.

#### Artifact

Zodra een externe agent de gevraagde taak heeft voltooid, wordt het resultaat ervan als artifact aangemaakt. Een artifact **bevat het resultaat van het werk van de agent**, een **beschrijving van wat is voltooid** en de **tekstuele context** die via het protocol wordt verzonden. Nadat het artifact is verzonden, wordt de verbinding met de externe agent gesloten totdat deze weer nodig is.

#### Event Queue

Dit onderdeel wordt gebruikt voor het **afhandelen van updates en het doorgeven van berichten**. Het is in productie bijzonder belangrijk voor agentische systemen om te voorkomen dat de verbinding tussen agents wordt gesloten voordat een taak is voltooid, vooral wanneer het voltooien van taken langer kan duren.

### Voordelen van A2A

• **Verbeterde samenwerking**: Agents van verschillende leveranciers en platforms kunnen met elkaar communiceren, context delen en samenwerken. Zo wordt naadloze automatisering mogelijk tussen systemen die traditioneel niet met elkaar verbonden zijn.

• **Flexibiliteit bij modelkeuze**: Elke A2A-agent kan zelf bepalen welke LLM wordt gebruikt om verzoeken af te handelen, waardoor per agent geoptimaliseerde of verfijnde modellen kunnen worden ingezet, in tegenstelling tot één LLM-verbinding in sommige MCP-scenario's.

• **Ingebouwde verificatie**: Verificatie is rechtstreeks geïntegreerd in het A2A-protocol en biedt een robuust beveiligingskader voor interacties tussen agents.

### A2A-voorbeeld

![A2A-diagram](../../../translated_images/nl/A2A-Diagram.8666928d648acc26.webp)

Laten we ons scenario voor het boeken van een reis verder uitwerken, maar deze keer met A2A.

1. **Gebruikersverzoek aan meerdere agents**: Een gebruiker communiceert met een A2A-client/-agent voor 'reizen', bijvoorbeeld door te zeggen: 'Boek volgende week een volledige reis naar Honolulu voor me, inclusief vluchten, een hotel en een huurauto'.

2. **Orkestratie door de reisagent**: De reisagent ontvangt dit complexe verzoek. De agent gebruikt zijn LLM om de taak te beredeneren en vast te stellen dat communicatie met andere gespecialiseerde agents nodig is.

3. **Communicatie tussen agents**: Vervolgens gebruikt de reisagent het A2A-protocol om verbinding te maken met downstream-agents, zoals een 'luchtvaartmaatschappijagent', een 'hotelagent' en een 'autoverhuuragent' die door verschillende bedrijven zijn ontwikkeld.

4. **Gedelegeerde taakuitvoering**: De reisagent stuurt specifieke taken naar deze gespecialiseerde agents (bijvoorbeeld 'Zoek vluchten naar Honolulu', 'Boek een hotel', 'Huur een auto'). Elk van deze gespecialiseerde agents, die hun eigen LLM's gebruiken en hun eigen tools inzetten (die zelf MCP-servers kunnen zijn), voert zijn specifieke deel van de boeking uit.

5. **Gecombineerd antwoord**: Zodra alle downstream-agents hun taken hebben voltooid, bundelt de reisagent de resultaten (vluchtgegevens, hotelbevestiging, autoverhuurboeking) en stuurt een uitgebreid antwoord in chatstijl terug naar de gebruiker.

## Natural Language Web (NLWeb)

Websites zijn al lange tijd de belangrijkste manier waarop gebruikers toegang krijgen tot informatie en gegevens op internet.

Laten we de verschillende onderdelen en voordelen van NLWeb bekijken, en aan de hand van onze reisapplicatie een voorbeeld bekijken van hoe NLWeb werkt.

### Onderdelen van NLWeb

- **NLWeb-applicatie (kerncode van de service)**: Het systeem dat vragen in natuurlijke taal verwerkt. Het verbindt de verschillende onderdelen van het platform om antwoorden te genereren. Je kunt het zien als de **motor achter de functies voor natuurlijke taal** van een website.

- **NLWeb-protocol**: Dit is een **basisset regels voor interactie met een website in natuurlijke taal**. Het stuurt antwoorden terug in JSON-indeling (vaak met Schema.org). Het doel is om een eenvoudige basis te leggen voor het 'AI-web', net zoals HTML het mogelijk maakte om documenten online te delen.

- **MCP-server (Model Context Protocol-eindpunt)**: Elke NLWeb-configuratie werkt ook als een **MCP-server**. Dit betekent dat deze **tools (zoals een 'ask'-methode) en gegevens kan delen** met andere AI-systemen. In de praktijk maakt dit de inhoud en mogelijkheden van de website bruikbaar voor AI-agents, zodat de site deel kan worden van het bredere 'agent-ecosysteem'.

- **Inbeddingsmodellen**: Deze modellen worden gebruikt om **website-inhoud om te zetten in numerieke representaties die vectoren** (embeddings) **worden genoemd**. Deze vectoren leggen betekenis vast op een manier die computers kunnen vergelijken en doorzoeken. Ze worden opgeslagen in een speciale database en gebruikers kunnen kiezen welk inbeddingsmodel ze willen gebruiken.

- **Vectordatabase (ophaalmechanisme)**: Deze database **slaat de embeddings van de website-inhoud op**. Wanneer iemand een vraag stelt, doorzoekt NLWeb de vectordatabase om snel de meest relevante informatie te vinden. De database geeft een snelle lijst met mogelijke antwoorden, gerangschikt op overeenkomst. NLWeb werkt met verschillende systemen voor vectoropslag, zoals Qdrant, Snowflake, Milvus, Azure AI Search en Elasticsearch.

### NLWeb in de praktijk

![NLWeb](../../../translated_images/nl/nlweb-diagram.c1e2390b310e5fe4.webp)

Laten we opnieuw naar onze website voor reisboekingen kijken, maar deze keer wordt die aangestuurd door NLWeb.

1. **Gegevens opnemen**: De bestaande productcatalogi van de reiswebsite (bijvoorbeeld vluchtaanbiedingen, hotelbeschrijvingen, tourpakketten) worden opgemaakt met Schema.org of ingelezen via RSS-feeds. De tools van NLWeb nemen deze gestructureerde gegevens op, maken embeddings aan en slaan deze op in een lokale of externe vectordatabase.

2. **Zoekopdracht in natuurlijke taal (mens)**: Een gebruiker bezoekt de website en typt in plaats van door menu's te navigeren een bericht in een chatinterface: 'Zoek voor volgende week een gezinsvriendelijk hotel in Honolulu met een zwembad'.

3. **NLWeb-verwerking**: De NLWeb-applicatie ontvangt deze zoekopdracht. De applicatie stuurt de zoekopdracht naar een LLM voor interpretatie en doorzoekt tegelijkertijd de vectordatabase naar relevante hotelvermeldingen.

4. **Nauwkeurige resultaten**: De LLM helpt de zoekresultaten uit de database te interpreteren, de beste overeenkomsten te identificeren op basis van de criteria 'gezinsvriendelijk', 'zwembad' en 'Honolulu', en vervolgens een antwoord in natuurlijke taal op te stellen. Belangrijk is dat het antwoord verwijst naar echte hotels uit de catalogus van de website, zodat verzonnen informatie wordt vermeden.

5. **Interactie met een AI-agent**: Omdat NLWeb als MCP-server fungeert, kan ook een externe AI-reisagent verbinding maken met de NLWeb-instantie van deze website. De AI-agent kan vervolgens de MCP-methode `ask` gebruiken om de website rechtstreeks te bevragen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. De NLWeb-instantie verwerkt dit verzoek, gebruikt daarbij de database met restaurantinformatie (indien geladen) en retourneert een gestructureerd JSON-antwoord.

### Meer vragen over MCP/A2A/NLWeb?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan vragenuurtjes en antwoorden op je vragen over AI-agents te krijgen.

## Bronnen

- [MCP voor beginners](https://aka.ms/mcp-for-beginners)  
- [MCP-hulpmiddelen van Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migreren naar MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repo](https://github.com/nlweb-ai/NLWeb)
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