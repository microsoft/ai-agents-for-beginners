# Geheugen voor AI-agenten 
[![Agentgeheugen](../../../translated_images/nl/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Bij het bespreken van de unieke voordelen van het bouwen van AI-agenten komen vooral twee dingen aan bod: de mogelijkheid om tools aan te roepen om taken uit te voeren en de mogelijkheid om na verloop van tijd beter te worden. Geheugen vormt de basis voor het bouwen van zelfverbeterende agenten die betere ervaringen voor onze gebruikers kunnen creëren.

In deze les bekijken we wat geheugen voor AI-agenten is, hoe we het kunnen beheren en hoe we het kunnen inzetten ten behoeve van onze toepassingen.

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

• **AI-agentgeheugen begrijpen**: Wat geheugen is en waarom het essentieel is voor agenten.

• **Geheugen implementeren en opslaan**: Praktische methoden om geheugenmogelijkheden aan je AI-agenten toe te voegen, met de nadruk op kortetermijn- en langetermijngeheugen.

• **AI-agenten zelfverbeterend maken**: Hoe geheugen agenten in staat stelt te leren van eerdere interacties en zich in de loop der tijd te verbeteren.

## Beschikbare implementaties

Deze les bevat twee uitgebreide notebook-tutorials:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementeert geheugen met Mem0 en Azure AI Search in combinatie met Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementeert gestructureerd geheugen met Cognee, bouwt automatisch een kennisgrafiek op basis van embeddings, visualiseert de grafiek en haalt informatie intelligent op

## Leerdoelen

Na afloop van deze les weet je hoe je:

• **onderscheid maakt tussen verschillende soorten AI-agentgeheugen**, waaronder werkgeheugen, kortetermijn- en langetermijngeheugen, en gespecialiseerde vormen zoals persona- en episodisch geheugen.

• **kortetermijn- en langetermijngeheugen voor AI-agenten implementeert en beheert** met Microsoft Agent Framework, met behulp van tools zoals Mem0, Cognee en Whiteboard-geheugen, en door integratie met Azure AI Search.

• **de principes achter zelfverbeterende AI-agenten begrijpt** en begrijpt hoe robuuste geheugenbeheersystemen bijdragen aan continu leren en aanpassen.

## AI-agentgeheugen begrijpen

In de kern **verwijst geheugen voor AI-agenten naar de mechanismen waarmee ze informatie kunnen onthouden en zich die weer kunnen herinneren**. Deze informatie kan bestaan uit specifieke details van een gesprek, gebruikersvoorkeuren, eerdere acties of zelfs aangeleerde patronen.

Zonder geheugen zijn AI-toepassingen vaak stateless: elke interactie begint dan helemaal opnieuw. Dit leidt tot een repetitieve en frustrerende gebruikerservaring waarbij de agent de eerdere context of voorkeuren 'vergeet'.

### Waarom is geheugen belangrijk?

de intelligentie van een agent hangt sterk samen met zijn vermogen om informatie uit het verleden te onthouden en te benutten. Dankzij geheugen kunnen agenten:

• **Reflectief zijn**: Leren van eerdere acties en resultaten.

• **Interactief zijn**: De context gedurende een lopend gesprek behouden.

• **Proactief en reactief zijn**: Behoeften voorzien of op basis van historische gegevens gepast reageren.

• **Autonoom zijn**: Zelfstandiger functioneren door gebruik te maken van opgeslagen kennis.

Het doel van geheugenimplementatie is agenten betrouwbaarder en **capabeler**.

### Soorten geheugen

#### Werkgeheugen

Zie dit als een kladpapiertje dat een agent gebruikt tijdens één doorlopende taak of gedachtegang. Het bevat direct beschikbare informatie die nodig is om de volgende stap te berekenen.

Bij AI-agenten bevat het werkgeheugen vaak de meest relevante informatie uit een gesprek, zelfs als de volledige chatgeschiedenis lang is of is afgekapt. Het richt zich op het ophalen van belangrijke elementen, zoals vereisten, voorstellen, beslissingen en acties.

**Voorbeeld van werkgeheugen**

Bij een reisboekingsagent kan het werkgeheugen het huidige verzoek van de gebruiker vastleggen, zoals 'Ik wil een reis naar Parijs boeken'. Deze specifieke vereiste wordt in de directe context van de agent bewaard om de huidige interactie richting te geven.

#### Kortetermijngeheugen

Dit type geheugen bewaart informatie gedurende één gesprek of sessie. Het vormt de context van de huidige chat, zodat de agent kan terugverwijzen naar eerdere beurten in de dialoog.

In de [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK-voorbeelden komt dit overeen met `AgentSession`, aangemaakt met `agent.create_session()`. De sessie is het ingebouwde kortetermijngeheugen van het framework: de gesprekscontext blijft beschikbaar zolang dezelfde sessie opnieuw wordt gebruikt, maar wordt niet bewaard wanneer de sessie eindigt of de toepassing opnieuw wordt gestart. Gebruik langetermijngeheugen voor feiten en voorkeuren die sessies moeten overleven, meestal via een database, vectorindex of een andere permanente opslag.

**Voorbeeld van kortetermijngeheugen**

Als een gebruiker vraagt: 'Hoeveel zou een vlucht naar Parijs kosten?' en daarna vraagt: 'En wat kost accommodatie daar?', zorgt het kortetermijngeheugen ervoor dat de agent weet dat 'daar' in hetzelfde gesprek naar 'Parijs' verwijst.

#### Langetermijngeheugen

Dit is informatie die behouden blijft gedurende meerdere gesprekken of sessies. Hierdoor kunnen agenten gebruikersvoorkeuren, eerdere interacties of algemene kennis langere tijd onthouden. Dit is belangrijk voor personalisatie.

**Voorbeeld van langetermijngeheugen**

In langetermijngeheugen kan worden opgeslagen dat 'Ben van skiën en buitenactiviteiten houdt, koffie met uitzicht op de bergen lekker vindt en vanwege een eerdere blessure moeilijke skipistes wil vermijden'. Deze informatie, geleerd uit eerdere interacties, beïnvloedt aanbevelingen tijdens toekomstige reisplanningssessies en maakt ze zeer persoonlijk.

#### Personageheugen

Dit gespecialiseerde geheugentype helpt een agent een consistent 'karakter' of een consistente 'persona' te ontwikkelen. Hierdoor kan de agent details over zichzelf of zijn beoogde rol onthouden, wat interacties vloeiender en gerichter maakt.

**Voorbeeld van personageheugen**
Als de reisagent is ontworpen als een 'expert in skivakanties', kan personagegeheugen deze rol versterken en de antwoorden laten aansluiten bij de toon en kennis van een expert.

#### Werkstroom/Episodisch geheugen

Dit geheugen slaat de reeks stappen op die een agent tijdens een complexe taak uitvoert, inclusief successen en mislukkingen. Het is alsof de agent specifieke 'episodes' of ervaringen uit het verleden onthoudt om ervan te leren.

**Voorbeeld van episodisch geheugen**

Als de agent heeft geprobeerd een specifieke vlucht te boeken, maar dit door onbeschikbaarheid niet is gelukt, kan het episodisch geheugen deze mislukking vastleggen. Zo kan de agent tijdens een volgende poging alternatieve vluchten proberen of de gebruiker beter geïnformeerd over het probleem vertellen.

#### Entiteitsgeheugen

Dit houdt in dat specifieke entiteiten worden geëxtraheerd en onthouden, (zoals mensen, plaatsen of dingen,) en gebeurtenissen uit gesprekken. Zo kan de agent een gestructureerd beeld opbouwen van belangrijke besproken elementen.

**Voorbeeld van entiteitsgeheugen**

Uit een gesprek over een eerdere reis kan de agent 'Parijs', 'Eiffeltoren' en 'dineren bij restaurant Le Chat Noir' als entiteiten halen. Bij een toekomstige interactie kan de agent 'Le Chat Noir' terughalen en aanbieden om daar een nieuwe reservering te maken.

#### Gestructureerde RAG (Retrieval-Augmented Generation)

Hoewel RAG een bredere techniek is, wordt 'Gestructureerde RAG' benadrukt als een krachtige geheugentechnologie. Deze haalt uitgebreide, gestructureerde informatie uit verschillende bronnen, (zoals gesprekken, e-mails en afbeeldingen,) en gebruikt die om de nauwkeurigheid, het terugvindvermogen en de snelheid van antwoorden te verbeteren. In tegenstelling tot klassieke RAG, die uitsluitend op semantische gelijkenis berust, werkt Gestructureerde RAG met de inherente structuur van informatie.

**Voorbeeld van Gestructureerde RAG**

In plaats van alleen trefwoorden te matchen, kan Gestructureerde RAG vluchtgegevens uitlezen, (zoals bestemming, datum, tijd en luchtvaartmaatschappij,) uit een e-mail en deze gestructureerd opslaan. Hierdoor zijn precieze vragen mogelijk, zoals 'Welke vlucht naar Parijs heb ik dinsdag geboekt?'

## Geheugen implementeren en opslaan

Het implementeren van geheugen voor AI-agenten omvat een systematisch proces van **geheugenbeheer,**, waaronder het genereren, opslaan, ophalen, integreren, bijwerken en zelfs 'vergeten' (of verwijderen van) informatie. Het ophalen van informatie is daarbij bijzonder belangrijk.

### Gespecialiseerde geheugentools

#### Mem0

Een manier om agentgeheugen op te slaan en te beheren is met gespecialiseerde tools zoals Mem0. Mem0 fungeert als een permanente geheugenlaag, waardoor agenten relevante interacties kunnen terughalen, gebruikersvoorkeuren en feitelijke context kunnen opslaan en in de loop der tijd kunnen leren van successen en mislukkingen. Het idee is dat stateless agenten stateful worden.

Dit werkt via een **geheugenpijplijn in twee fasen: extractie en bijwerking**. Eerst worden berichten die aan de thread van een agent zijn toegevoegd naar de Mem0-service gestuurd. Die gebruikt een groot taalmodel (LLM) om de gespreksgeschiedenis samen te vatten en nieuwe herinneringen te extraheren. Vervolgens bepaalt een door een LLM aangestuurde bijwerkfase of deze herinneringen moeten worden toegevoegd, aangepast of verwijderd. Ze worden opgeslagen in een hybride gegevensopslag, die vector-, grafiek- en sleutel-waardedatabases kan omvatten. Dit systeem ondersteunt ook verschillende geheugentypen en kan grafiekgeheugen gebruiken om relaties tussen entiteiten te beheren.

#### Cognee

Een andere krachtige aanpak is het gebruik van **Cognee,**, een opensource semantisch geheugen voor AI-agenten dat gestructureerde en ongestructureerde gegevens omzet in door embeddings ondersteunde, doorzoekbare kennisgrafieken. Cognee biedt een **architectuur met twee opslagtypen,** waarin zoeken op vectorovereenkomst wordt gecombineerd met relaties in een grafiek. Hierdoor kunnen agenten niet alleen begrijpen welke informatie overeenkomt, maar ook hoe concepten met elkaar samenhangen.

Het blinkt uit in **hybride informatieophaling,** waarbij vectorovereenkomst, grafiekstructuur en LLM-redenering worden gecombineerd, van het opzoeken van ruwe fragmenten tot vraagbeantwoording met inzicht in de grafiek. Het systeem onderhoudt **een levend geheugen** dat zich ontwikkelt en uitbreidt, terwijl het als één verbonden grafiek doorzoekbaar blijft. Het ondersteunt zowel context voor kortetermijnsessies als permanent langetermijngeheugen.

De Cognee-notebooktutorial ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) laat zien hoe je deze verenigde geheugenlaag bouwt, met praktische voorbeelden van het opnemen van uiteenlopende gegevensbronnen, het visualiseren van de kennisgrafiek en het uitvoeren van zoekopdrachten met verschillende zoekstrategieën die zijn afgestemd op specifieke behoeften van agenten.

### Geheugen opslaan met RAG

Naast gespecialiseerde geheugentools zoals Mem0 kun je robuuste zoekservices inzetten, zoals **Azure AI Search als backend voor het opslaan en ophalen van herinneringen,**, vooral voor gestructureerde RAG.

Zo kun je de antwoorden van je agent baseren op je eigen gegevens, zodat ze relevanter en nauwkeuriger zijn. Azure AI Search kan worden gebruikt om reisherinneringen van specifieke gebruikers, productcatalogi of andere domeinspecifieke kennis op te slaan.

Azure AI Search ondersteunt mogelijkheden zoals **Gestructureerde RAG,**, die uitblinkt in het extraheren en ophalen van uitgebreide, gestructureerde informatie uit grote datasets, zoals gespreksgeschiedenissen, e-mails en zelfs afbeeldingen. Dit levert vergeleken met traditionele methoden voor het opdelen van tekst in fragmenten en het maken van embeddings een 'bovenmenselijke precisie en een bovenmenselijk terugvindvermogen' op.

## AI-agenten zelfverbeterend maken

Een veelgebruikt patroon voor zelfverbeterende agenten is het introduceren van een **"kennisagent."**. Deze afzonderlijke agent observeert het hoofdgesprek tussen de gebruiker en de primaire agent. Zijn rol is om:

1. **waardevolle informatie te identificeren**: te bepalen of een deel van het gesprek de moeite waard is om op te slaan als algemene kennis of als een specifieke gebruikersvoorkeur.

2. **informatie te extraheren en samen te vatten**: de belangrijkste les of voorkeur uit het gesprek te destilleren.

3. **informatie in een kennisbank op te slaan**: de geëxtraheerde informatie op te slaan, vaak in een vectordatabase, zodat deze later kan worden opgehaald.

4. **toekomstige query's aan te vullen**: Wanneer de gebruiker een nieuwe query start, haalt de kennisagent relevante opgeslagen informatie op en voegt die toe aan de prompt van de gebruiker, zodat de primaire agent over cruciale context beschikt (vergelijkbaar met RAG).

### Geheugen optimaliseren

• **Latentie beheren**: Om te voorkomen dat gebruikersinteracties trager worden, kan in eerste instantie een goedkoper, sneller model worden gebruikt om snel te controleren of informatie de moeite waard is om op te slaan of op te halen. Alleen wanneer nodig wordt het complexere extractie-/en ophaalproces aangeroepen.

• **De kennisbank onderhouden**: Bij een groeiende kennisbank kan minder vaak gebruikte informatie naar 'koude opslag' worden verplaatst om de kosten te beheersen.

## Meer vragen over agentgeheugen?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoorden op je vragen over AI-agenten te krijgen.
## Vorige les

[Contextengineering voor AI-agenten](../12-context-engineering/README.md)

## Volgende les

[Microsoft Agent Framework verkennen](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->