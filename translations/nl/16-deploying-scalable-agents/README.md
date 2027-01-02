# Schaalbare agents implementeren met Microsoft Foundry

![Schaalbare agents implementeren](../../../translated_images/nl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tot nu toe in de cursus heb je agents gebouwd die op je laptop draaien, in een notebook, aangestuurd door `az login` en een handvol omgevingsvariabelen. Dat is precies de juiste manier om te leren. Maar zo run je geen agent waarvan duizenden klanten om 3 uur ’s nachts afhankelijk zijn.

Deze les gaat over de kloof tussen ‘het werkt op mijn machine’ en ‘het werkt betrouwbaar en betaalbaar in productie’. We dichten die kloof met **Microsoft Foundry** en de **Microsoft Foundry Agent Service**, en doen dat door een echte klantenservice-agent te bouwen met tools, retrieval, geheugen, evaluatie en monitoring.

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

- Het verschil tussen een **prototypeagent** en een **agent in productie**, en waarom de overgang vooral draait om alles *rondom* het model.
- **Implementatiepatronen** voor agents: gehost door de client, gehost door een service (gehoste agents), en georkestreerd met workflows.
- De **levenscyclus van een agent** in Microsoft Foundry — maken, versiebeheer toepassen, implementeren, evalueren, observeren en buiten gebruik stellen.
- **Strategieën voor schalen**: modelroutering, caching, gelijktijdigheid en stateless ontwerp.
- **Observeerbaarheid** met OpenTelemetry en Foundry-tracering.
- **Kostenoptimalisatie** met modelselectie, routering en evaluatiepoorten.
- **Aandachtspunten voor ondernemingen**: governance, menselijke goedkeuring en MCP-servers veilig uitvoeren in productie.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- het juiste implementatiepatroon kiest voor een bepaalde agent-workload.
- een agent implementeert in de Microsoft Foundry Agent Service, zodat deze versiebeheer, governance en observeerbaarheid heeft.
- een agent instrumenteert voor tracering en een evaluatiepipeline opzet die vóór elke release wordt uitgevoerd.
- modelroutering en caching toepast om de latentie en kosten op schaal beheersbaar te houden.
- een poort voor menselijke goedkeuring toevoegt voor acties met een hoog risico en een MCP-server op een productieveilige manier integreert.

## Vereisten

In deze les wordt ervan uitgegaan dat je de eerdere lessen hebt voltooid en vertrouwd bent met:

- Agents bouwen met het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Les 14).
- [Tools gebruiken](../04-tool-use/README.md) (Les 4) en [Agentic RAG](../05-agentic-rag/README.md) (Les 5).
- [Agentgeheugen](../13-agent-memory/README.md) (Les 13) en [Agentic-protocollen / MCP](../11-agentic-protocols/README.md) (Les 11).
- [Observeerbaarheid en evaluatie](../10-ai-agents-production/README.md) (Les 10) — deze les bouwt hier rechtstreeks op voort.

Je hebt ook het volgende nodig:

- Een **Azure-abonnement** en een **Microsoft Foundry-project** met ten minste één geïmplementeerd chatmodel.
- De **Azure CLI** aangemeld bij de directory van het project, met de rol **Foundry User** voor het project. Volg de [configuratie- en aanmeldingscontroles van de cursus](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt).

Eén implementatie en de beleidsgegevens in het geheugen zijn voldoende voor het hele notebook. Als je twee routeringsniveaus wilt uitproberen, stel dan `AZURE_AI_SMALL_MODEL` en `AZURE_AI_LARGE_MODEL` in op daadwerkelijke implementatienamen in hetzelfde project, bijvoorbeeld `gpt-6-luna` voor het kleine niveau en `gpt-5-mini` voor het grote niveau. Controleer het [overzicht van modeluitfaseringen in Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) voordat je een keuze maakt. Geef voor optioneel Azure AI Search zowel `AZURE_SEARCH_SERVICE_ENDPOINT` als een alleen-lezen querysleutel op in `AZURE_SEARCH_API_KEY`. De bestaande index (`contoso-policies`, of `AZURE_SEARCH_INDEX_NAME`) moet doorzoekbare beleidstekst bevatten en deze teruggeven in een opvraagbaar `content` veld. Het notebook doorzoekt de index; het maakt of vult deze niet.

## Van prototype naar productie: wat verandert er werkelijk?

Een prototypeagent en een agent in productie hebben dezelfde kernlus — redeneren, tools aanroepen, reageren. Wat verandert, is alles wat om die lus heen zit. Het model vormt misschien 20% van een agent in productie; de overige 80% is de operationele structuur.

| Aspect | Prototype | Productie |
| --- | --- | --- |
| **Hosting** | Draait in je notebook | Draait als gehoste service, met versiebeheer en gefaseerde uitrol |
| **Identiteit** | Je eigen `az login` token | Beheerde identiteit met beperkte RBAC-machtigingen |
| **Status** | In het geheugen, gaat verloren bij opnieuw opstarten | Extern opgeslagen (threadopslag, geheugendienst) |
| **Fouten** | Je ziet de stacktrace | Pogingen opnieuw, terugvalopties, dead-letterafhandeling, waarschuwingen |
| **Kosten** | ‘Het kost maar een paar cent’ | Per aanvraag bijgehouden, gerouteerd, gecachet, gebudgetteerd |
| **Kwaliteit** | Je bekijkt de uitvoer zelf | Automatisch geëvalueerd vóór elke release |
| **Vertrouwen** | Je keurt elke actie goed | Beleid + human-in-the-loop voor risicovolle acties |

Houd deze tabel in gedachten. Elke sectie hieronder komt overeen met een van deze rijen.

## Implementatiepatronen voor agents

Er zijn drie patronen die je vaak in combinatie zult gebruiken.

Vergelijk voordat je een runtime voor productie kiest [de Microsoft-agenttypen in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Kies een Foundry-promptagent wanneer het model, de instructies en de tools volstaan, of een gehoste agent wanneer je je eigen framework, status, middleware of orkestratie van meerdere agents nodig hebt. Een promptagent met de Microsoft Copilot-harness (preview) voegt beheerde meerstapsbewerkingen met bestanden, tools en vaardigheden toe, maar Microsoft raadt deze preview niet aan voor workloads in productie. De harness is een runtimekeuze voor een promptagent, geen afzonderlijk agenttype.

### 1. Door de client gehoste agents

Het agentobject bevindt zich in *je* applicatieproces. Je code roept de modelprovider rechtstreeks aan; de redeneerloop draait in je service. Dit is wat alle voorgaande lessen hebben gedaan.

- **Gebruik dit wanneer** je volledige controle over de lus of aangepaste middleware nodig hebt, of wanneer je de agent in een bestaande backend insluit.
- **Afweging**: je beheert zelf de schaalbaarheid, status en foutbestendigheid.

### 2. Gehoste agents (Foundry Agent Service)

Verpak je eigen agentcode en framework in een container. Je code beheert de redeneerloop en orkestratie; Foundry voert de container uit en biedt het eindpunt, de identiteit, schaalbaarheid en observeerbaarheid. Dit verschilt van een promptagent, waarbij Foundry ook de orkestratie beheert.

- **Gebruik dit wanneer** je je eigen framework, status, middleware of orkestratie van meerdere agents nodig hebt met door Foundry beheerde hosting.
- **Afweging**: je blijft je agentlogica en afhankelijkheden onderhouden, ook al beheert Foundry de hosting.

### 3. Agentworkflows

Meerdere agents (en tools) worden samengesteld tot een graaf met een expliciete controlestroom — opeenvolgende stappen, vertakkingen, knooppunten voor menselijke goedkeuring en duurzame controlepunten waar de workflow kan pauzeren en hervatten. Dit is de mogelijkheid Workflows van het Microsoft Agent Framework **Workflows** toegepast op implementatieschaal.

- **Gebruik dit wanneer** één taak meerdere gespecialiseerde agents omvat of halverwege een goedkeuringsstap vereist.
- **Afweging**: meer bewegende delen; vereist observeerbaarheid op orkestratieniveau.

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

Een agent implementeren is geen eenmalige `push`. Het is een cyclus, die veel lijkt op een software-releasecyclus, omdat dat precies is wat het is.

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

Het belangrijkste idee, overgenomen uit [les 10](../10-ai-agents-production/README.md): **offline-evaluatie is een poort, geen bijzaak.** Een nieuwe agentversie wordt pas uitgebracht als deze aan je evaluatiedrempels voldoet. Online observeerbaarheid voert fouten uit de praktijk vervolgens terug naar je offline testset. Dat is de hele cyclus.

## Strategieën voor schalen

Een agent schalen is anders dan een stateless web-API schalen, omdat elk verzoek meerdere dure aanroepen van modellen en tools kan veroorzaken. Vier technieken leveren het meeste resultaat.

**Stateless verzoekafhandeling.** Bewaar geen status per gebruiker in het geheugen van je proces. Sla conversatiethreads op in de Foundry-threadopslag of een geheugendienst, zodat elke instantie elk verzoek kan afhandelen. Zo kun je horizontaal schalen — instanties toevoegen zonder sticky sessions.

**Modelroutering.** Niet elk verzoek heeft je krachtigste (en duurste) model nodig. Stuur eenvoudige verzoeken — intentieclassificatie, korte feitelijke antwoorden — naar een klein, snel model en reserveer het grote model voor daadwerkelijk redeneren. Foundry's **Model Router** kan dit voor je doen, of je kunt zelf een eenvoudige classifier implementeren. In de practicumopdracht bouw je de doe-het-zelfversie.

**Antwoorden cachen.** Veel ondersteuningsvragen zijn bijna identiek (‘hoe reset ik mijn wachtwoord?’). Cache antwoorden op veelgestelde vragen en geef die terug zonder het model aan te roepen. Zelfs een bescheiden cache-hitpercentage verlaagt de kosten en latentie aanzienlijk.

**Gelijktijdigheid en backpressure.** Modelproviders hanteren snelheidslimieten. Beperk de gelijktijdigheid, gebruik opnieuw proberen met exponentiële back-off en handel fouten op een nette manier af (een in de wachtrij geplaatst antwoord als ‘we zijn ermee bezig’ is beter dan een 500-fout).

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

Je kunt niet beheren wat je niet kunt zien. Zoals besproken in les 10, genereert het Microsoft Agent Framework standaard **OpenTelemetry** traces — elke modelaanroep, toolaanroep en orkestratiestap wordt een span. In productie exporteer je die spans naar Microsoft Foundry (of een andere OTel-compatibele backend) zodat je het volgende kunt:

- Eén klantklacht van begin tot eind traceren, over elke model- en toolaanroep heen.
- De p50-/p95-latentie en kosten per verzoek in de loop van de tijd volgen.
- Waarschuwen bij pieken in foutpercentages en kostenafwijkingen voordat je gebruikers (of je financiële team) ze opmerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributen zoals `customer.tier` en `routed.model` zetten een muur vol traces om in vragen die je kunt beantwoorden (‘worden zakelijke klanten te vaak naar het kleine model gerouteerd?’).

## Kostenoptimalisatie

Bij agents in productie worden de kosten vooral bepaald door tokens. Drie knoppen, in volgorde van impact:

1. **Kies een passend model.** Een klein model dat je evaluatiepoort haalt, is vrijwel altijd goedkoper dan een groot model dat daar ook voor slaagt. Gebruik evaluatie om te *bewijzen* dat het kleine model goed genoeg is, in plaats van uit voorzichtigheid standaard het grootste model te kiezen.
2. **Routeer op complexiteit.** Zoals hierboven — betaal alleen de prijzen van een groot model voor verzoeken die redeneren met een groot model vereisen.
3. **Cache zo veel mogelijk.** De goedkoopste modelaanroep is de aanroep die je niet doet.

Evaluatiepoorten en kostenbeheersing zijn dezelfde discipline, vanuit twee invalshoeken bekeken: evaluatie vertelt je wat de *minimale kwaliteitsnorm*, routering en caching helpen je zo dicht mogelijk bij die norm te blijven qua *kosten* .

## Aandachtspunten voor implementatie in ondernemingen

**Governance.** Gehoste agents nemen Foundry's RBAC, inhoudsveiligheid en auditregistratie over. Geef elke agent een beheerde identiteit met alleen de minimaal benodigde machtigingen — alleen-lezen toegang tot de kennisbank, beperkte toegang tot de ticket-API, en niets meer.

**Human-in-the-loop.** Sommige acties zijn te ingrijpend om volledig te automatiseren — een terugbetaling doen, een account verwijderen of een zaak naar een juridisch team escaleren. Het Microsoft Agent Framework ondersteunt tools waarvoor **goedkeuring vereist is** : de agent stelt de actie voor, de uitvoering wordt gepauzeerd, een mens keurt de actie goed of af en de workflow wordt hervat. Je hebt dit basismechanisme gezien in [les 6](../06-building-trustworthy-agents/README.md); hier implementeer je het.

**MCP in productie.** [MCP](../11-agentic-protocols/README.md) stelt je agent in staat externe tools te gebruiken via een standaardinterface. Behandel in productie elke MCP-server als een niet-vertrouwde grens: leg de serverversie vast, voer de server uit met een beperkte identiteit, valideer de uitvoer en stel er nooit geheimen aan bloot. Een MCP-server is een afhankelijkheid, en afhankelijkheden moeten worden bijgewerkt, gecontroleerd en begrensd met snelheidslimieten.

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

Die drie diagrammen — ontwikkeling, implementatie, runtime — tonen dezelfde agent in drie fasen van zijn levenscyclus. In het practicum hierna bouw je deze agent.

## Practicum: een productieklaar klantenservice-agent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) en doorloop het van begin tot eind. Je bouwt een **Contoso-klantenservice-agent** waarin alle aandachtspunten voor productie zijn geïntegreerd:

1. **Toolaanroepen** — bestelstatus opzoeken en ondersteuningstickets openen.
2. **RAG** — beleidsvragen beantwoorden met informatie uit een kennisbank (Azure AI Search, met een fallback in het geheugen zodat het notebook zonder een Search-resource kan draaien).
3. **Geheugen** — de klant onthouden tijdens de conversatie.
4. **Modelroutering** — een complexiteitsclassifier routeert elk verzoek naar een klein of groot model.
5. **Antwoorden cachen** — herhaalde vragen worden uit de cache beantwoord.
6. **Menselijke goedkeuring** — elke terugbetaling wordt gepauzeerd voor een beslissing; terugbetalingen boven een drempel moeten door iemand worden goedgekeurd.
7. **Evaluatiepipeline** — een kleine offline testset beoordeelt de agent en fungeert als releasepoort.
8. **Observeerbaarheid** — OpenTelemetry-tracering rond elk verzoek.

### Stapsgewijze uitleg

Het notebook is zo ingedeeld dat elk aandachtspunt voor productie een zelfstandige, uitvoerbare sectie is. De kern ervan is de verzoekafhandeling met routering en caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Zo ziet de evaluatiepoort eruit die een release bewaakt:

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

Lees elke regel — de basismechanismen in het notebook zijn bewust klein gehouden, zodat niets achter een frameworkaanroep verborgen blijft.

## Een geïmplementeerde agent valideren met rooktests

De bovenstaande evaluatiepoort wordt *offline* uitgevoerd op je agentobject. Zodra de agent is geïmplementeerd als Hosted Agent, is er nog één extra, veel goedkopere controle nodig: **antwoordt het geïmplementeerde endpoint daadwerkelijk?**

Een geslaagde implementatie bewijst alleen dat het control plane de definitie heeft geaccepteerd — niet dat de agent reageert. Een ontbrekende afhankelijkheid, een onjuiste modelroutering of een verlopen verbinding kan ervoor zorgen dat een geslaagde implementatie niets teruggeeft. Een **rooktest** vangt dat binnen enkele seconden op, bij elke implementatie en zonder de kosten van een volledige evaluatie.

Deze repository bevat een kant-en-klare pipeline voor rooktests, gebaseerd op de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) bevat prompts en beweringen voor de Contoso-supportagent (op beleid gebaseerde antwoorden, een bestelling opzoeken, bij het onderwerp blijven en de continuïteit van gesprekken met meerdere beurten). Catalogi voor agents uit andere lessen staan ernaast — zie [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldt zich aan met Azure OIDC en stuurt elke prompt met POST naar het Responses-endpoint van de agent. De taak mislukt als een bewering niet wordt gehaald.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Voer deze uit vanuit het tabblad **Acties** nadat je agent is geïmplementeerd en geef het endpoint van je Foundry-project en de naam van de agent op. De federatieve identiteit roept het endpoint aan zonder de agent te wijzigen: geef deze **Foundry Agent Consumer** voor de agent, of voor het project om meerdere agents te testen. Zie de lagen als een piramide: rooktests controleren of de agent (bereikbaar is en reageert?) worden bij elke implementatie uitgevoerd, offline evaluatie controleert of de agent (goed genoeg is om uit te brengen?) wordt vóór promotie uitgevoerd en online evaluatie controleert (hoe de agent het in de praktijk doet?) en wordt continu uitgevoerd.

## Kennischeck

Test je kennis voordat je aan de opdracht begint.

**1. Welk deel van een productieagent is ongeveer ‘het model’ en waaruit bestaat de rest?**

<details>
<summary>Antwoord</summary>

Het model is maar een klein deel van het systeem — vaak wordt ongeveer 20% genoemd. De rest is de operationele ruggengraat: hosting en versiebeheer, identiteit en RBAC, externe status, foutafhandeling, kostentracking, evaluatie en controles met een mens in de lus. De overstap naar productie draait vooral om het bouwen van alles *rondom* de redeneerloop.
</details>

**2. Wanneer kies je voor een Hosted Agent in plaats van een door de client gehoste agent?**

<details>
<summary>Antwoord</summary>

Kies een gehoste agent als je je eigen framework en redeneerloop wilt behouden, terwijl Foundry de containerhosting, het endpoint, de schaalbaarheid, identiteit en observability beheert. Je blijft je code en afhankelijkheden onderhouden. Kies voor hosting door de client als die code in het proces van je eigen applicatie moet blijven; kies een promptagent als je ook de orkestratie aan Foundry wilt overlaten.
</details>

**3. Waarom moet een schaalbare agent statusloos zijn in het geheugen van zijn eigen proces?**

<details>
<summary>Antwoord</summary>

Zo kan elke instantie elk verzoek afhandelen, wat horizontale schaalbaarheid zonder sticky sessions mogelijk maakt. Gespreksstatus per gebruiker wordt extern opgeslagen in een threadopslag of geheugendienst. Als de status in het procesgeheugen zou staan, zou je die bij een herstart kwijtraken en de belasting niet vrij kunnen verdelen.
</details>

**4. Welk probleem lost modelroutering op en hoe hangt dit samen met evaluatie?**

<details>
<summary>Antwoord</summary>

Routering stuurt eenvoudige verzoeken naar een klein, goedkoop en snel model en reserveert het grote model voor echte redeneertaken. Zo beheers je zowel de latentie als de kosten. Dit hangt samen met evaluatie, omdat evaluatie *bewijst* dat het kleine model goed genoeg is voor een bepaalde categorie verzoeken — routeren zonder evaluatie is giswerk.
</details>

**5. Wat is een ‘evaluatiepoort’ en waar bevindt die zich in de levenscyclus?**

<details>
<summary>Antwoord</summary>

Een evaluatiepoort voert een offline testset uit op een nieuwe agentversie en blokkeert de implementatie tenzij het slagingspercentage boven een drempelwaarde uitkomt. De poort bevindt zich in de levenscyclus tussen ‘versie’ en ‘implementatie’. Zo wordt kwaliteit een voorwaarde voor uitbrengen, in plaats van iets wat je pas controleert nadat je de agent hebt uitgebracht.
</details>

**6. Waarom moet je een MCP-server in productie behandelen als een niet-vertrouwde grens?**

<details>
<summary>Antwoord</summary>

Omdat het een externe afhankelijkheid is die door je agent wordt aangeroepen. Je moet de versie vastzetten, de server uitvoeren met een beperkte identiteit, de uitvoer valideren, het aantal verzoeken beperken en er nooit geheimen aan blootstellen — dezelfde zorgvuldigheid die je toepast op elke afhankelijkheid van derden. De uitvoer ervan beïnvloedt de redenering van je agent, dus vertrouwen zonder validatie vormt een beveiligingsrisico.
</details>

**7. Welke enkele wijziging heeft doorgaans de grootste invloed op de kosten van een productieagent, en waarom?**

<details>
<summary>Antwoord</summary>

Het model op de juiste grootte kiezen — het kleinste model gebruiken dat nog steeds slaagt voor je evaluatiepoort. De kosten worden vooral bepaald door tokens, en een kleiner model dat aan de kwaliteitseisen voldoet, is vrijwel altijd goedkoper dan een groter model. Caching en routering verlagen de kosten vervolgens verder, maar het juiste basismodel kiezen heeft het grootste directe effect.
</details>

**8. Welke rol spelen span-attributen zoals `customer.tier` en `routed.model` bij observability?**

<details>
<summary>Antwoord</summary>

Ze maken van ruwe traces bruikbare antwoorden op zakelijke vragen. Zonder attributen zie je een muur van spans; met attributen kun je vragen stellen als ‘worden zakelijke klanten te vaak naar het kleine model gerouteerd?’ of ‘welk model verwerkt onze traagste verzoeken?’ Met attributen kun je telemetrie uitsplitsen op basis van de dimensies die voor je organisatie van belang zijn.
</details>

## Opdracht

Pas de klantenserviceagent uit het practicum aan en maak deze robuuster voor een specifieke situatie: **een agent voor abonnements- en factureringsondersteuning bij een SaaS-bedrijf.**

Je inzending moet het volgende bevatten:

1. **Vervang de tools** door relevante factureringstools: `get_subscription_status`, `get_invoice`, en `issue_credit` (tegoed boven $50 vereist menselijke goedkeuring).
2. **Voeg drie RAG-documenten toe** over het restitutiebeleid, de factureringscyclus en het annuleringsbeleid van het bedrijf.
3. **Breid de evaluatieset uit** tot minstens acht gevallen, waaronder minstens twee gevallen die *de* route voor menselijke goedkeuring moeten activeren, en bevestig dat je evaluatiepoort correct slaagt of faalt.
4. **Voeg één kostenrapport toe**: Druk na tien gemengde query's via de agent af hoeveel ervan naar het kleine model gingen, hoeveel naar het grote model en hoeveel uit de cache werden geleverd.

Schrijf een korte alinea (in een Markdown-cel) waarin je uitlegt welke regel voor modelroutering je hebt gekozen en hoe je die met echt verkeer zou valideren. Er is geen eenduidig juist antwoord — je wordt beoordeeld op de samenhang waarmee je de productievereisten met elkaar verbindt.

## Samenvatting

In deze les heb je met Microsoft Foundry een agent van prototype naar productie gebracht:

- De stap naar productie draait vooral om de **operationele ruggengraat** rondom het model — hosting, identiteit, status, foutafhandeling, kosten, kwaliteit en vertrouwen.
- Je hebt de drie **implementatiepatronen** geleerd — hosting door de client, Hosted Agents en Agent Workflows — en wanneer elk patroon geschikt is.
- Je hebt de **levenscyclus van agents**, doorlopen, waarin offline **evaluatie als vrijgavepoort fungeert** en online observability fouten terugvoert naar de testset.
- Je hebt **schaalstrategieën** toegepast — een statusloos ontwerp, modelroutering, caching en begrensde gelijktijdigheid — en deze gekoppeld aan **kostenoptimalisatie**.
- Je hebt **bedrijfsbrede controles**: ingebouwd: RBAC, goedkeuring met een mens in de lus en een MCP-integratie die veilig is voor productie.
- Je hebt een **productieklare klantenserviceagent** gebouwd die al deze aandachtspunten samenbrengt in uitvoerbare code.

De volgende les volgt de tegenovergestelde route: in plaats van agents op te schalen naar de cloud, breng je ze *terug* naar één ontwikkelaarsmachine en voer je ze volledig lokaal uit.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry-documentatie</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Overzicht van Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klaar om uit te brengen?

Je hebt de operationele ruggengraat van een productieagent gezien: implementatiepatronen, evaluatiepoorten, observability, kostenbeheersing en bedrijfsbrede beveiligingsmaatregelen. Les 17 en 18 vervolgen deze cursus met lokale agents en agentbeveiliging. Wil je een afzonderlijk, volledig productietraject volgen waarin deze werkwijzen samenkomen in één agent? Bekijk dan:

**[AI-agents bouwen: van nul tot productie](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** is bedoeld om stap voor stap te volgen aan de hand van één voorbeeld: een **agent voor onboarding van ontwikkelaars**. Deze agent doorloopt de volledige levenscyclus:

- **Ontwerpen**, en vervolgens **bouwen** met Microsoft Agent Framework.
- **Evalueren** in Microsoft Foundry, volgens hetzelfde idee van een vrijgavepoort dat je in deze les hebt toegepast.
- **Implementeren** als gehoste agent en klaarmaken voor productie: governance, geheugen, een toolbox via MCP en A2A.

De cursus verbindt de productievereisten uit deze les aan de volledige levenscyclus van één agent.

## Vorige les

[Agents voor computergebruik bouwen (CUA)](../15-browser-use/README.md)

## Volgende les

[Lokale AI-agents maken](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->