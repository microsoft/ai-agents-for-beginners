# Agents op schaal implementeren met Microsoft Foundry

![Agents op schaal implementeren](../../../translated_images/nl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tot nu toe in de cursus heb je agents gebouwd die op je laptop draaien, in een notebook, aangestuurd door `az login` en een handvol omgevingsvariabelen. Dat is precies de juiste manier om te leren. Maar het is niet de juiste manier om een agent te laten draaien waarop duizenden klanten om 3 uur 's nachts vertrouwen.

Deze les gaat over de kloof tussen 'het werkt op mijn machine' en 'het werkt betrouwbaar en betaalbaar in productie'. We dichten die kloof met **Microsoft Foundry** en de **Microsoft Foundry Agent Service**. Dat doen we door een echte klantenserviceagent te bouwen met tools, retrieval, geheugen, evaluatie en monitoring.

## Inleiding

Deze les behandelt:

- Het verschil tussen een **prototype-agent** en een **geïmplementeerde agent**, en waarom de overgang vooral draait om alles *rondom* het model.
- **Implementatiepatronen** voor agents: gehost door de client, gehost als service (Hosted Agents) en georkestreerd als workflow.
- De **levenscyclus van een agent** in Microsoft Foundry — maken, versiebeheer, implementeren, evalueren, observeren en buiten gebruik stellen.
- **Schaalstrategieën**: modelroutering, caching, gelijktijdigheid en stateless ontwerp.
- **Observeerbaarheid** met OpenTelemetry en Foundry-tracering.
- **Kostenoptimalisatie** door modelselectie, routering en evaluatiepoorten.
- **Overwegingen voor ondernemingen**: governance, menselijke goedkeuring en MCP-servers veilig in productie uitvoeren.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- Het juiste implementatiepatroon kiest voor een bepaalde agentworkload.
- Een agent implementeert naar de Microsoft Foundry Agent Service, zodat deze versiebeheer, governance en observeerbaarheid heeft.
- Een agent instrumenteert voor tracering en een evaluatiepipeline instelt die vóór elke release wordt uitgevoerd.
- Modelroutering en caching toepast om de latentie en kosten op schaal onder controle te houden.
- Een goedkeuringspoort voor risicovolle acties toevoegt en een MCP-server op een productieklare manier integreert.

## Vereisten

Deze les gaat ervan uit dat je de eerdere lessen hebt voltooid en vertrouwd bent met:

- Agents bouwen met het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (les 14).
- [Toolgebruik](../04-tool-use/README.md) (les 4) en [Agentic RAG](../05-agentic-rag/README.md) (les 5).
- [Agentgeheugen](../13-agent-memory/README.md) (les 13) en [Agentprotocollen / MCP](../11-agentic-protocols/README.md) (les 11).
- [Observeerbaarheid en evaluatie](../10-ai-agents-production/README.md) (les 10) — deze les bouwt hier rechtstreeks op voort.

Je hebt ook het volgende nodig:

- Een **Azure-abonnement** en een **Microsoft Foundry-project** met ten minste één geïmplementeerd chatmodel.
- De **Azure CLI**, aangemeld bij de directory van het project, met de rol **Foundry User** voor het project. Volg de [installatie- en aanmeldingscontroles van de cursus](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt).

Eén implementatie en de beleidsgegevens in het geheugen volstaan voor het hele notebook. Als je twee routeringstiers wilt uitproberen, stel je `AZURE_AI_SMALL_MODEL` en `AZURE_AI_LARGE_MODEL` in op daadwerkelijke implementatienamen in hetzelfde project. Voor optionele Azure AI Search geef je zowel `AZURE_SEARCH_SERVICE_ENDPOINT` als een alleen-lezenquerysleutel op in `AZURE_SEARCH_API_KEY`. De bestaande index (`contoso-policies` of `AZURE_SEARCH_INDEX_NAME`) moet doorzoekbare beleidstekst bevatten en die teruggeven in een opvraagbaar veld `content`. Het notebook doorzoekt de index; het maakt of vult die niet.

## Van prototype naar productie: wat verandert er eigenlijk?

Een prototype-agent en een productieagent delen dezelfde basislus — redeneren, tools aanroepen, reageren. Wat verandert, is alles wat om die lus heen zit. Het model vormt misschien 20% van een productieagent; de overige 80% bestaat uit het operationele raamwerk.

| Aspect | Prototype | Productie |
| --- | --- | --- |
| **Hosting** | Draait in je notebook | Draait als een gehoste service, met versiebeheer en uitrol |
| **Identiteit** | Je `az login`-token | Beheerde identiteit met beperkte RBAC-rechten |
| **Status** | In het geheugen, gaat verloren bij herstart | Extern opgeslagen (threadopslag, geheugenservice) |
| **Fouten** | Je ziet de stacktrace | Nieuwe pogingen, terugvalopties, dead-letterafhandeling, waarschuwingen |
| **Kosten** | 'Het kost maar een paar cent' | Per aanvraag bijgehouden, gerouteerd, gecachet en gebudgetteerd |
| **Kwaliteit** | Je beoordeelt de uitvoer zelf | Automatisch geëvalueerd vóór elke release |
| **Vertrouwen** | Je keurt elke actie goed | Beleid + menselijke controle bij risicovolle acties |

Houd deze tabel in gedachten. Elk onderdeel hieronder komt overeen met een van deze rijen.

## Implementatiepatronen voor agents

Er zijn drie patronen die je zult gebruiken, vaak in combinatie.

Vergelijk [de Microsoft-agenttypen in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) voordat je een productieruntime kiest. Kies een Foundry-promptagent wanneer model, instructies en tools volstaan, of een gehoste agent wanneer je je eigen framework, status, middleware of orkestratie met meerdere agents nodig hebt. Een promptagent met de Microsoft Copilot-harnas (preview) voegt beheerde meerstapsbestands-, tool- en vaardigheidsverwerking toe, maar Microsoft raadt deze preview niet aan voor productieworkloads. Het harnas is een runtimekeuze voor een promptagent, geen afzonderlijk agenttype.

### 1. Door de client gehoste agents

Het agentobject bevindt zich in het proces van *jouw* applicatie. Je code roept de modelprovider rechtstreeks aan; de redeneerlus draait in je service. Dit is wat elke vorige les heeft gedaan.

- **Gebruik dit wanneer** je volledige controle over de lus nodig hebt, aangepaste middleware wilt gebruiken of de agent in een bestaande backend integreert.
- **Afweging**: je beheert zelf de schaal, status en veerkracht.

### 2. Gehoste agents (Foundry Agent Service)

Verpak je eigen agentcode en framework in een container. Je code beheert de redeneerlus en orkestratie; Foundry voert de container uit en biedt het eindpunt, de identiteit, schaalbaarheid en observeerbaarheid. Dit verschilt van een promptagent, waarbij Foundry ook de orkestratie beheert.

- **Gebruik dit wanneer** je je eigen framework, status, middleware of orkestratie met meerdere agents nodig hebt, met door Foundry beheerde hosting.
- **Afweging**: je blijft je agentlogica en afhankelijkheden onderhouden, ook al beheert Foundry de hosting.

### 3. Agentworkflows

Meerdere agents (en tools) worden samengevoegd in een graaf met expliciete control flow — opeenvolgende stappen, vertakkingen, knooppunten voor menselijke goedkeuring en duurzame controlepunten die kunnen pauzeren en hervatten. Dit is de mogelijkheid **Workflows** van het Microsoft Agent Framework, toegepast op implementatieschaal.

- **Gebruik dit wanneer** één taak meerdere gespecialiseerde agents omvat of halverwege een goedkeuringsstap vereist.
- **Afweging**: meer bewegende onderdelen; vereist observeerbaarheid op orkestratieniveau.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## De levenscyclus van een agent in Microsoft Foundry

Een agent implementeren is geen eenmalige `push`. Het is een cyclus, die veel lijkt op een software-releasecyclus omdat dat precies is wat het is.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Het belangrijkste idee, overgenomen uit [les 10](../10-ai-agents-production/README.md): **offline-evaluatie is een poort, geen bijzaak.** Een nieuwe agentversie wordt pas uitgebracht als deze aan je evaluatiedrempels voldoet. Online-observeerbaarheid voert vervolgens fouten uit de praktijk terug naar je offline testset. Dat is de hele cyclus.

## Schaalstrategieën

Een agent schalen verschilt van een stateless web-API schalen, omdat elke aanvraag meerdere dure model- en toolaanroepen kan veroorzaken. Vier technieken vangen het grootste deel van de belasting op.

**Stateless aanvraagverwerking.** Bewaar geen status per gebruiker in het geheugen van je proces. Sla gespreksthreads op in de Foundry-threadopslag of een geheugenservice, zodat elke instantie elke aanvraag kan afhandelen. Zo kun je horizontaal schalen — voeg instanties toe, zonder sticky sessions.

**Modelroutering.** Niet elke aanvraag heeft je meest capabele (en duurste) model nodig. Routeer eenvoudige aanvragen — intentieclassificatie, korte feitelijke antwoorden — naar een klein, snel model en reserveer het grote model voor echte redeneertaken. Foundry's **Model Router** kan dit voor je doen, of je kunt zelf een lichte classifier implementeren. In het lab bouw je de doe-het-zelfversie.

**Antwoordcaching.** Veel ondersteuningsvragen zijn bijna identiek ('hoe reset ik mijn wachtwoord?'). Cache antwoorden op veelgestelde vragen en verstrek ze zonder het model überhaupt aan te roepen. Zelfs een bescheiden cache-hitpercentage verlaagt de kosten en latentie aanzienlijk.

**Gelijktijdigheid en backpressure.** Modelproviders hanteren snelheidslimieten. Beperk de gelijktijdigheid, gebruik nieuwe pogingen met exponentiële back-off en handel fouten netjes af (een wachtrijreactie als 'we zijn ermee bezig' is beter dan een 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observeerbaarheid in productie

Je kunt niet beheren wat je niet kunt zien. Zoals behandeld in les 10, produceert het Microsoft Agent Framework standaard **OpenTelemetry**-traces — elke modelaanroep, toolaanroep en orkestratiestap wordt een span. In productie exporteer je die spans naar Microsoft Foundry (of een andere OTel-compatibele backend), zodat je:

- Eén klantklacht van begin tot eind kunt traceren, langs elke model- en toolaanroep.
- De p50/p95-latentie en kosten per aanvraag in de loop van de tijd kunt volgen.
- Waarschuwingen kunt instellen voor pieken in het foutenpercentage en kostenafwijkingen, voordat je gebruikers (of je financiële team) ze opmerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributen zoals `customer.tier` en `routed.model` maken van een muur vol traces vragen die je kunt beantwoorden ('worden enterprise-klanten te vaak naar het kleine model gerouteerd?').

## Kostenoptimalisatie

In productieagents worden de kosten vooral bepaald door tokens. Drie knoppen, gerangschikt naar impact:

1. **Kies een passend model.** Een klein model dat je evaluatiepoort haalt, is vrijwel altijd goedkoper dan een groot model dat ook slaagt. Gebruik evaluatie om te *bewijzen* dat het kleine model goed genoeg is, in plaats van uit voorzichtigheid standaard het grootste model te kiezen.
2. **Routeer op basis van complexiteit.** Zoals hierboven — betaal alleen de prijzen van een groot model voor aanvragen waarvoor de redeneercapaciteit van een groot model nodig is.
3. **Cache zoveel mogelijk.** De goedkoopste modelaanroep is de aanroep die je nooit doet.

Evaluatiepoorten en kostenbeheersing zijn dezelfde discipline, bekeken vanuit twee invalshoeken: evaluatie bepaalt je *kwaliteitsvloer*, routering en caching houden je kosten zo dicht mogelijk bij die *vloer*.

## Overwegingen voor implementatie bij ondernemingen

**Governance.** Gehoste Agents nemen Foundry's RBAC, inhoudsveiligheid en auditlogboek over. Geef elke agent een beheerde identiteit met de minimale rechten die nodig zijn — alleen-lezen toegang tot de kennisbank, beperkte toegang tot de ticket-API en niets meer.

**Menselijke controle.** Sommige acties zijn te ingrijpend om volledig te automatiseren — een terugbetaling uitgeven, een account verwijderen of een zaak naar een juridisch team escaleren. Het Microsoft Agent Framework ondersteunt tools waarvoor **goedkeuring vereist** is: de agent stelt de actie voor, de uitvoering pauzeert, een mens keurt de actie goed of af en de workflow wordt hervat. Je zag de basisfunctie in [les 6](../06-building-trustworthy-agents/README.md); hier implementeer je die.

**MCP in productie.** Met [MCP](../11-agentic-protocols/README.md) kan je agent externe tools via een standaardinterface gebruiken. Behandel in productie elke MCP-server als een niet-vertrouwde grens: leg de serverversie vast, voer de server uit met een beperkte identiteit, valideer de uitvoer en stel er nooit geheimen aan bloot. Een MCP-server is een afhankelijkheid, en afhankelijkheden worden bijgewerkt, gecontroleerd en aan snelheidslimieten onderworpen.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Die drie diagrammen — ontwikkeling, implementatie en runtime — tonen dezelfde agent in drie levensfasen. Het lab dat hierna volgt, leidt je door het bouwen ervan.

## Praktijklab: een productieklare klantenserviceagent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) en doorloop het van begin tot eind. Je bouwt een **Contoso-klantenserviceagent** waarin alle productieaspecten zijn geïntegreerd:

1. **Toolaanroepen** — de bestelstatus opzoeken en ondersteuningstickets openen.
2. **RAG** — beleidsvragen beantwoorden vanuit een kennisbank (Azure AI Search, met een terugvaloptie in het geheugen zodat het notebook ook zonder een Search-resource kan worden uitgevoerd).
3. **Geheugen** — de klant tijdens opeenvolgende beurten van het gesprek onthouden.
4. **Modelroutering** — een complexiteitsclassifier routeert elke aanvraag naar een klein of groot model.
5. **Antwoordcaching** — herhaalde vragen worden vanuit de cache beantwoord.
6. **Menselijke goedkeuring** — terugbetalingen boven een drempelbedrag worden gepauzeerd voor menselijke goedkeuring.
7. **Evaluatiepipeline** — een kleine offline-testset beoordeelt de agent en fungeert als releasepoort.
8. **Observeerbaarheid** — OpenTelemetry-tracering rond elke aanvraag.

### Stapsgewijze uitleg

Het notebook is zo ingedeeld dat elk productieaspect een zelfstandige, uitvoerbare sectie is. De kern ervan is de aanvraaghandler met routering en caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Zo ziet de evaluatiepoort die een release bewaakt eruit:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lees elke regel — in het notebook zijn de basisfuncties bewust klein gehouden, zodat niets verborgen zit achter een frameworkaanroep.

## Een geïmplementeerde agent valideren met rooktests

De bovenstaande evaluatiepoort wordt *offline* uitgevoerd op je agentobject. Zodra de agent als een gehoste agent is geïmplementeerd, heb je nog één extra, nog goedkopere controle nodig: geeft het geïmplementeerde eindpunt daadwerkelijk antwoord?

Een agent 'succesvol' implementeren bewijst alleen dat het besturingsvlak de definitie heeft geaccepteerd — het bewijst niet dat de agent reageert. Een ontbrekende afhankelijkheid, een verkeerde modelroutering of een verlopen verbinding kan ervoor zorgen dat een implementatie groen wordt weergegeven, maar niets retourneert. Een **smoketest** brengt dat binnen enkele seconden aan het licht, bij elke implementatie, zonder de kosten van een volledige evaluatie.

Deze repository bevat een direct bruikbare smoketestpipeline, gebouwd op de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) bevat prompts en assertions voor de Contoso-ondersteuningsagent (op beleid gebaseerde antwoorden, een bestelling opzoeken, bij het onderwerp blijven en continuïteit tussen berichten in een gesprek). Catalogi voor agents uit andere lessen staan ernaast — zie [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldt zich aan met Azure OIDC en verstuurt elke prompt via POST naar het Responses-eindpunt van de agent. De job mislukt als een assertion niet wordt gehaald.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Voer de workflow eenmaal uit vanuit het tabblad **Actions** nadat je agent is geïmplementeerd, en geef het eindpunt van je Foundry-project en de agentnaam op. De gefedereerde identiteit roept het eindpunt aan zonder de agent te wijzigen: geef deze de rol **Foundry Agent Consumer** voor de agent, of voor het project om meerdere agents te testen. Zie de lagen als een piramide: smoketests (bereikbaar en reageert de agent?) worden bij elke implementatie uitgevoerd, offline-evaluatie (goed genoeg om uit te brengen?) wordt vóór promotie uitgevoerd en online-evaluatie (hoe doet de agent het in de praktijk?) wordt continu uitgevoerd.

## Kennistoets

Test je kennis voordat je aan de opdracht begint.

**1. Hoeveel van een productieagent bestaat ongeveer uit 'het model', en wat is de rest?**

<details>
<summary>Antwoord</summary>

Het model is een minderheid van het systeem — vaak wordt gezegd dat het ongeveer 20% uitmaakt. De rest is het operationele geraamte: hosting en versiebeheer, identiteit en RBAC, externe status, foutafhandeling, kostenregistratie, evaluatie en controles met menselijke tussenkomst. Naar productie gaan draait vooral om het bouwen van alles *rondom* de redeneerlus.
</details>

**2. Wanneer kies je voor een Hosted Agent in plaats van een agent die door de client wordt gehost?**

<details>
<summary>Antwoord</summary>

Kies voor een gehoste agent als je je eigen framework en redeneerlus wilt behouden, terwijl Foundry het hosten van de container, het eindpunt, schaling, identiteit en observeerbaarheid beheert. Je blijft verantwoordelijk voor je code en afhankelijkheden. Kies voor hosting door de client als die code in het proces van je eigen applicatie moet blijven; kies een promptagent als je ook de orkestratie aan Foundry wilt overlaten.
</details>

**3. Waarom moet een schaalbare agent stateless zijn in het geheugen van zijn eigen proces?**

<details>
<summary>Antwoord</summary>

Zo kan elke instantie elk verzoek afhandelen, wat horizontaal schalen zonder sticky sessions mogelijk maakt. De gespreksstatus per gebruiker wordt extern opgeslagen in een thread-store of geheugendienst. Als de status in het procesgeheugen zou staan, raak je die kwijt bij een herstart en kun je de belasting niet vrij verdelen.
</details>

**4. Welk probleem lost modelroutering op en hoe hangt dit samen met evaluatie?**

<details>
<summary>Antwoord</summary>

Routering stuurt eenvoudige verzoeken naar een klein, goedkoop en snel model en reserveert het grote model voor echt redeneerwerk, waarmee zowel de latentie als de kosten worden beheerst. Dit hangt samen met evaluatie omdat evaluatie *aantoont* dat het kleine model goed genoeg is voor een bepaalde categorie verzoeken — routering zonder evaluatie is giswerk.
</details>

**5. Wat is een 'evaluatiepoort' en waar bevindt die zich in de levenscyclus?**

<details>
<summary>Antwoord</summary>

Een evaluatiepoort voert een offline testset uit tegen een nieuwe agentversie en blokkeert de implementatie tenzij het slagingspercentage een drempel haalt. De poort bevindt zich tussen 'versiebeheer' en 'implementatie' in de levenscyclus, waardoor kwaliteit een voorwaarde voor uitrol wordt in plaats van iets wat je pas na de release controleert.
</details>

**6. Waarom moet een MCP-server in productie worden behandeld als een niet-vertrouwde grens?**

<details>
<summary>Antwoord</summary>

Omdat het een externe afhankelijkheid is die door je agent wordt aangeroepen. Je moet de versie vastleggen, de server uitvoeren met een beperkte identiteit, de uitvoer valideren, het aantal verzoeken beperken en er nooit geheimen aan blootstellen — dezelfde zorgvuldigheid die je toepast op elke afhankelijkheid van derden. De uitvoer ervan wordt gebruikt in de redenering van je agent, dus vertrouwen zonder validatie is een beveiligingsrisico.
</details>

**7. Welke enkele wijziging heeft meestal de grootste invloed op de kosten van een productieagent, en waarom?**

<details>
<summary>Antwoord</summary>

Het model de juiste grootte geven — het kleinste model gebruiken dat nog steeds door je evaluatiepoort komt. De kosten worden grotendeels bepaald door tokens, en een kleiner model dat aan de kwaliteitsdrempel voldoet, is vrijwel altijd goedkoper dan een groter model. Caching en routering verlagen de kosten vervolgens verder, maar de keuze van het juiste basismodel heeft het grootste directe effect.
</details>

**8. Welke rol spelen span-attributen zoals `customer.tier` en `routed.model` bij observeerbaarheid?**

<details>
<summary>Antwoord</summary>

Ze maken ruwe traces bruikbaar voor het beantwoorden van zakelijke vragen. Zonder attributen heb je een muur van spans; met attributen kun je vragen: 'Worden zakelijke klanten te vaak naar het kleine model gerouteerd?' of 'Welk model verwerkt onze traagste verzoeken?' Attributen maken het mogelijk telemetrie te filteren op de dimensies die voor je bedrijfsvoering van belang zijn.
</details>

## Opdracht

Maak de klantenondersteuningsagent uit het practicum robuuster voor een specifiek scenario: **een agent voor ondersteuning bij abonnementsfacturering voor een SaaS-bedrijf.**

Je inzending moet het volgende bevatten:

1. **Vervang de tools** door tools die relevant zijn voor facturering: `get_subscription_status`, `get_invoice` en `issue_credit` (voor tegoeden van meer dan $50 is menselijke goedkeuring vereist).
2. **Voeg drie RAG-documenten toe** over het restitutiebeleid, de factureringscyclus en het annuleringsbeleid van het bedrijf.
3. **Breid de evaluatieset uit** tot minstens acht gevallen, waaronder minstens twee gevallen die het pad voor menselijke goedkeuring *zouden moeten* activeren, en bevestig dat je evaluatiepoort correct slaagt of faalt.
4. **Voeg één kostenrapport toe**: geef na het uitvoeren van tien gemengde zoekopdrachten via de agent aan hoeveel er naar het kleine model gingen, hoeveel naar het grote model en hoeveel uit de cache kwamen.

Schrijf een korte alinea (in een markdown-cel) waarin je uitlegt welke regel voor modelroutering je hebt gekozen en hoe je die met echt verkeer zou valideren. Er is geen enkel juist antwoord — je wordt beoordeeld op de vraag of de productieoverwegingen op een samenhangende manier met elkaar zijn verbonden.

## Samenvatting

In deze les heb je met Microsoft Foundry een agent van prototype naar productie gebracht:

- De stap naar productie draait vooral om het **operationele geraamte** rond het model — hosting, identiteit, status, foutafhandeling, kosten, kwaliteit en vertrouwen.
- Je hebt de drie **implementatiepatronen** geleerd — hosting door de client, Hosted Agents en Agent Workflows — en wanneer elk patroon geschikt is.
- Je hebt de **levenscyclus van een agent** doorlopen, waarin offline **evaluatie als releasepoort fungeert** en online observeerbaarheid fouten terugvoert naar de testset.
- Je hebt **schaalstrategieën** toegepast — stateless ontwerp, modelroutering, caching en begrensde gelijktijdigheid — en deze verbonden met **kostenoptimalisatie**.
- Je hebt **bedrijfscontroles** ingebouwd: RBAC, goedkeuring met menselijke tussenkomst en een MCP-integratie die veilig is voor productie.
- Je hebt een **productieklare klantenondersteuningsagent** gebouwd die al deze aandachtspunten met elkaar verbindt in uitvoerbare code.

De volgende les volgt de omgekeerde route: in plaats van agents op te schalen naar de cloud, breng je ze *terug* naar één ontwikkelaarscomputer en voer je ze volledig lokaal uit.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry-documentatie</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Overzicht van Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Vorige les

[Agents voor computergebruik bouwen (CUA)](../15-browser-use/README.md)

## Volgende les

[Lokale AI-agents maken](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->