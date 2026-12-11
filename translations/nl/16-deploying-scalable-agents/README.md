# Schaalbare agents implementeren met Microsoft Foundry

![Schaalbare agents implementeren](../../../translated_images/nl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tot nu toe in de cursus heb je agents gebouwd die op je laptop draaien, in een notebook, aangestuurd door `az login` en een handvol omgevingsvariabelen. Dat is precies de juiste manier om te leren. Het is niet de juiste manier om een agent te laten draaien waar duizenden klanten om 3 uur 's nachts op vertrouwen.

Deze les gaat over de kloof tussen "het werkt op mijn computer" en "het werkt betrouwbaar en betaalbaar in productie". We dichten die kloof met **Microsoft Foundry** en de **Microsoft Foundry Agent Service**, en doen dat door een echte klantenserviceagent te bouwen met tools, retrieval, geheugen, evaluatie en monitoring.

## Inleiding

In deze les behandelen we:

- Het verschil tussen een **prototype-agent** en een **geïmplementeerde agent**, en waarom de overgang vooral draait om alles *rond* het model.
- **Implementatiepatronen** voor agents: gehost op de client, gehost als service (Hosted Agents), en georkestreerd met workflows.
- De **levenscyclus van een agent** in Microsoft Foundry — maken, versies beheren, implementeren, evalueren, observeren en buiten gebruik stellen.
- **Strategieën voor schaling**: modelroutering, caching, gelijktijdigheid en stateloos ontwerp.
- **Waarneembaarheid** met OpenTelemetry en Foundry-tracering.
- **Kosten optimaliseren** met modelselectie, routering en evaluatiepoorten.
- **Overwegingen voor ondernemingen**: governance, menselijke goedkeuring en MCP-servers veilig uitvoeren in productie.

## Leerdoelen

Na afloop van deze les weet je hoe je:

- het juiste implementatiepatroon kiest voor een bepaalde agent-workload.
- een agent implementeert in de Microsoft Foundry Agent Service, zodat versies worden beheerd en de agent onder governance en observatie valt.
- een agent voorziet van tracing en een evaluatiepijplijn opzet die vóór elke release wordt uitgevoerd.
- modelroutering en caching toepast om de latentie en kosten op grote schaal beheersbaar te houden.
- een menselijke goedkeuringspoort toevoegt voor risicovolle acties en een MCP-server op een productieveilige manier integreert.

## Vereisten

Voor deze les moet je de eerdere lessen hebben afgerond en vertrouwd zijn met:

- Agents bouwen met het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Les 14).
- [Toolgebruik](../04-tool-use/README.md) (Les 4) en [Agentic RAG](../05-agentic-rag/README.md) (Les 5).
- [Agentgeheugen](../13-agent-memory/README.md) (Les 13) en [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Les 11).
- [Waarneembaarheid en evaluatie](../10-ai-agents-production/README.md) (Les 10) — deze les bouwt daar rechtstreeks op voort.

Je hebt ook het volgende nodig:

- Een **Azure-abonnement** en een **Microsoft Foundry-project** met ten minste één geïmplementeerd chatmodel.
- De **Azure CLI** aangemeld bij de directory van het project, met de rol **Foundry User** voor het project. Volg de [installatie- en aanmeldingscontroles voor de cursus](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt).

Eén implementatie en de gegevens van het in-memorybeleid volstaan voor het hele notebook. Als je twee routeringsniveaus wilt uitproberen, stel dan `AZURE_AI_SMALL_MODEL` en `AZURE_AI_LARGE_MODEL` in op bestaande implementatienamen in hetzelfde project. Voor optioneel Azure AI Search geef je beide `AZURE_SEARCH_SERVICE_ENDPOINT` op, evenals een alleen-lezen querysleutel in `AZURE_SEARCH_API_KEY`. De bestaande index (`contoso-policies`, of `AZURE_SEARCH_INDEX_NAME`) moet doorzoekbare beleidstekst bevatten en die teruggeven in een opvraagbaar `content` veld. Het notebook doorzoekt de index; het maakt of vult die niet.

## Van prototype naar productie: wat verandert er echt?

Een prototype-agent en een productieagent delen dezelfde kernlus — redeneren, tools aanroepen en reageren. Wat verandert, is alles rond die lus. Het model vormt misschien 20% van een productieagent; de overige 80% is de operationele structuur.

| Aspect | Prototype | Productie |
| --- | --- | --- |
| **Hosting** | Draait in je notebook | Draait als gehoste service, met versiebeheer en gefaseerde uitrol |
| **Identiteit** | Je eigen `az login` token | Beheerde identiteit met afgebakende RBAC-machtigingen |
| **Status** | In het geheugen; gaat verloren bij een herstart | Extern opgeslagen (threadopslag, geheugenservice) |
| **Fouten** | Je ziet de stacktrace | Opnieuw proberen, terugvalopties, dead-letterverwerking en waarschuwingen |
| **Kosten** | "Het kost maar een paar cent" | Bijgehouden per aanvraag, gerouteerd, gecachet en gebudgetteerd |
| **Kwaliteit** | Je beoordeelt de uitvoer zelf | Automatisch geëvalueerd vóór elke release |
| **Vertrouwen** | Je keurt elke actie goed | Beleid en human-in-the-loop voor risicovolle acties |

Houd deze tabel in gedachten. Elk onderdeel hieronder komt overeen met een van deze rijen.

## Implementatiepatronen voor agents

Er zijn drie patronen die je vaak in combinatie zult gebruiken.

Vergelijk voordat je een productieruntime kiest [Microsoft-agenttypen in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Kies een Foundry-promptagent als model, instructies en tools volstaan, of een gehoste agent wanneer je je eigen framework, status, middleware of orkestratie van meerdere agents nodig hebt. Een promptagent met de Microsoft Copilot-harnas (previewversie) voegt beheerde workflows met meerdere stappen voor bestanden, tools en vaardigheden toe, maar Microsoft raadt deze preview niet aan voor productieworkloads. Het harnas is een runtimekeuze voor een promptagent, geen afzonderlijk agenttype.

### 1. Agents die op de client worden gehost

Het agentobject bevindt zich in *je* toepassingsproces. Je code roept de modelprovider rechtstreeks aan; de redeneerlus draait in je service. Dit is wat alle voorgaande lessen hebben gedaan.

- **Gebruik dit wanneer** je volledige controle over de lus of aangepaste middleware nodig hebt, of wanneer je de agent in een bestaande backend integreert.
- **Nadeel**: je beheert zelf de schaalbaarheid, status en veerkracht.

### 2. Gehoste agents (Foundry Agent Service)

Verpak je eigen agentcode en framework in een container. Je code beheert de redeneerlus en orkestratie; Foundry voert de container uit en biedt het eindpunt, de identiteit, schaalbaarheid en waarneembaarheid. Dit verschilt van een promptagent, waarbij Foundry ook de orkestratie beheert.

- **Gebruik dit wanneer** je je eigen framework, status, middleware of orkestratie van meerdere agents nodig hebt met door Foundry beheerde hosting.
- **Nadeel**: je blijft de agentlogica en afhankelijkheden onderhouden, ook al beheert Foundry de hosting.

### 3. Agentworkflows

Meerdere agents (en tools) worden samengevoegd in een graaf met expliciete controlestroom — opeenvolgende stappen, vertakkingen, knooppunten voor menselijke goedkeuring en duurzame controlepunten die kunnen pauzeren en hervatten. Dit is de mogelijkheid Workflows van het Microsoft Agent Framework **Workflows** toegepast op implementatieschaal.

- **Gebruik dit wanneer** één taak meerdere gespecialiseerde agents omvat of halverwege een goedkeuringsstap vereist.
- **Nadeel**: meer bewegende onderdelen; vereist waarneembaarheid op orkestratieniveau.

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

Een agent implementeren is geen eenmalige `push`. Het is een cyclus, die sterk lijkt op een softwarereleasecyclus omdat dat precies is wat het is.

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

Het belangrijkste idee, overgenomen uit [les 10](../10-ai-agents-production/README.md): **offline evaluatie is een poort, geen bijzaak.** Een nieuwe agentversie wordt pas uitgebracht als deze aan je evaluatiedrempels voldoet. Online waarneembaarheid voert fouten uit de praktijk vervolgens terug naar je offline testset. Dat is de volledige cyclus.

## Strategieën voor schaling

Een agent schalen is iets anders dan een stateless web-API schalen, omdat elke aanvraag meerdere dure model- en toolaanroepen kan veroorzaken. Vier technieken leveren het meeste resultaat.

**Stateless aanvraagverwerking.** Bewaar geen status per gebruiker in het geheugen van je proces. Sla gespreksthreads op in de Foundry-threadopslag of een geheugenservice, zodat elke instantie elke aanvraag kan verwerken. Zo kun je horizontaal schalen — instanties toevoegen zonder sticky sessions.

**Modelroutering.** Niet elke aanvraag heeft je meest capabele (en duurste) model nodig. Routeer eenvoudige aanvragen — intentieclassificatie, korte feitelijke antwoorden — naar een klein, snel model en reserveer het grote model voor daadwerkelijk redeneren. De **Model Router** van Foundry kan dit voor je doen, of je kunt zelf een lichtgewicht classifier implementeren. In het practicum bouw je de doe-het-zelfversie.

**Antwoordcaching.** Veel ondersteuningsvragen zijn bijna identiek ("hoe reset ik mijn wachtwoord?"). Cache antwoorden op veelgestelde vragen en geef ze weer zonder het model überhaupt aan te roepen. Zelfs een bescheiden cachetrefferpercentage verlaagt de kosten en latentie aanzienlijk.

**Gelijktijdigheid en terugdruk.** Modelproviders hanteren snelheidslimieten. Beperk de gelijktijdigheid, gebruik nieuwe pogingen met exponentiële back-off en handel fouten op een nette manier af (een in de wachtrij geplaatst antwoord als "we zijn ermee bezig" is beter dan een 500-fout).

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

## Waarneembaarheid in productie

Je kunt niet beheren wat je niet kunt zien. Zoals besproken in les 10, genereert het Microsoft Agent Framework standaard **OpenTelemetry** traces — elke modelaanroep, toolaanroep en orkestratiestap wordt een span. In productie exporteer je die spans naar Microsoft Foundry (of een andere OTel-compatibele backend) zodat je het volgende kunt:

- Eén klacht van een klant van begin tot eind volgen, via elke model- en toolaanroep.
- De p50-/en p95-latentie en de kosten per aanvraag in de loop van de tijd volgen.
- Waarschuwingen instellen voor pieken in het foutpercentage en kostenafwijkingen voordat je gebruikers (of je financiële team) ze opmerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributen zoals `customer.tier` en `routed.model` zetten een muur van traces om in vragen die je kunt beantwoorden ("worden zakelijke klanten te vaak naar het kleine model gerouteerd?").

## Kosten optimaliseren

In productie worden de kosten van agents vooral bepaald door tokens. Drie knoppen, gerangschikt naar impact:

1. **Kies het juiste formaat voor het model.** Een klein model dat je evaluatiepoort haalt, is vrijwel altijd goedkoper dan een groot model dat die ook haalt. Gebruik evaluatie om te *bewijzen* dat het kleine model goed genoeg is, in plaats van uit voorzorg standaard het grootste model te kiezen.
2. **Routeer op basis van complexiteit.** Zoals hierboven — betaal alleen de prijzen van een groot model voor aanvragen die redeneren met een groot model vereisen.
3. **Cache zo veel mogelijk.** De goedkoopste modelaanroep is de aanroep die je niet doet.

Evaluatiepoorten en kostenbeheersing zijn dezelfde discipline, bekeken vanuit twee invalshoeken: evaluatie bepaalt de *kwaliteitsdrempel*, routering en caching houden je kosten zo dicht mogelijk bij de *kosten* van die drempel.

## Overwegingen voor implementatie in ondernemingen

**Governance.** Gehoste agents nemen de RBAC, inhoudsveiligheid en auditregistratie van Foundry over. Geef elke agent een beheerde identiteit met zo weinig mogelijk machtigingen — alleen-lezen toegang tot de kennisbank, afgebakende toegang tot de ticket-API en niets meer.

**Menselijke tussenkomst.** Sommige acties zijn te ingrijpend om volledig te automatiseren — een terugbetaling uitvoeren, een account verwijderen of escaleren naar een juridisch team. Het Microsoft Agent Framework ondersteunt tools waarvoor **goedkeuring vereist is** : de agent stelt de actie voor, de uitvoering wordt gepauzeerd, een mens keurt de actie goed of af en de workflow wordt hervat. Je hebt dit basismechanisme gezien in [les 6](../06-building-trustworthy-agents/README.md); hier implementeer je het.

**MCP in productie.** [MCP](../11-agentic-protocols/README.md) stelt je agent in staat externe tools via een standaardinterface te gebruiken. Behandel in productie elke MCP-server als een niet-vertrouwde grens: leg de serverversie vast, voer de server uit met een afgebakende identiteit, valideer de uitvoer en stel er nooit geheimen aan bloot. Een MCP-server is een afhankelijkheid; afhankelijkheden worden bijgewerkt, gecontroleerd en aan snelheidslimieten onderworpen.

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

Die drie diagrammen — ontwikkeling, implementatie en runtime — tonen dezelfde agent in drie levensfasen. In het practicum hierna bouw je deze agent stap voor stap.

## Practicum: een productieklare klantenserviceagent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) en doorloop het van begin tot eind. Je bouwt een **Contoso-klantenserviceagent** waarin alle productieaspecten zijn geïntegreerd:

1. **Toolaanroepen** — bestelstatus opvragen en ondersteuningstickets openen.
2. **RAG** — beleidsvragen beantwoorden met informatie uit een kennisbank (Azure AI Search, met een in-memory terugvaloptie zodat het notebook zonder Search-resource kan worden uitgevoerd).
3. **Geheugen** — de klant tijdens de verschillende gespreksbeurten onthouden.
4. **Modelroutering** — een complexiteitsclassifier routeert elke aanvraag naar een klein of groot model.
5. **Antwoordcaching** — herhaalde vragen worden uit de cache beantwoord.
6. **Menselijke goedkeuring** — terugbetalingen boven een drempel worden gepauzeerd totdat een mens ze goedkeurt.
7. **Evaluatiepijplijn** — een kleine offline testset beoordeelt de agent en fungeert als releasepoort.
8. **Waarneembaarheid** — OpenTelemetry-tracing rond elke aanvraag.

### Stapsgewijze uitleg

Het notebook is zo georganiseerd dat elk productieaspect in een zelfstandige, uitvoerbare sectie staat. De kern is de aanvraaghandler die routering en caching combineert:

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

Lees elke regel — het notebook houdt de basisbouwstenen bewust klein, zodat er niets verborgen blijft achter een frameworkaanroep.

## Een geïmplementeerde agent valideren met rooktests

De evaluatiepoort hierboven wordt *offline* uitgevoerd op je agentobject. Zodra de agent is geïmplementeerd als Hosted Agent, heb je nog een controle nodig, die zelfs goedkoper is: **geeft het geïmplementeerde eindpunt daadwerkelijk antwoord??**

Een **rooktest** vangt dat binnen enkele seconden op, bij elke implementatie, zonder de kosten van een volledige evaluatie.

Deze repository bevat een kant-en-klare rooktestpipeline op basis van de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) bevat prompts en beweringen voor de Contoso-supportagent (antwoorden op basis van beleid, een order opzoeken, bij het onderwerp blijven en continuïteit in gesprekken met meerdere beurten). Catalogi voor agents uit andere lessen staan ernaast — zie [`tests/README.md`](../tests/README.md).
- **Werkstroom** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldt zich aan met Azure OIDC en stuurt elke prompt via POST naar het Responses-eindpunt van de agent. De taak mislukt als een bewering niet wordt gehaald.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Voer dit uit vanuit het tabblad **Acties** zodra je agent is geïmplementeerd, met het eindpunt van je Foundry-project en de naam van de agent. De federatieve identiteit roept het eindpunt aan zonder de agent aan te passen: geef deze de rol **Foundry Agent Consumer** op de agent of op het project om meerdere agents te testen. Zie de lagen als een piramide: rooktests (is het eindpunt bereikbaar en reageert het?) worden bij elke implementatie uitgevoerd, offline evaluatie (goed genoeg om uit te brengen?) wordt vóór promotie uitgevoerd en online evaluatie (hoe presteert het in de praktijk?) wordt continu uitgevoerd.

## Kennistoets

Test je kennis voordat je aan de opdracht begint.

**1. Welk deel van een productieagent is ongeveer ‘het model’ en wat is de rest?**

<details>
<summary>Antwoord</summary>

Het model vormt maar een klein deel van het systeem — vaak wordt ongeveer 20% genoemd. De rest is het operationele geraamte: hosting en versiebeheer, identiteit en RBAC, externe opslag van status, foutafhandeling, kostenregistratie, evaluatie en controles waarbij een mens betrokken is. Naar productie gaan draait grotendeels om het bouwen van alles *rond* de redeneerloop.
</details>

**2. Wanneer kies je voor een Hosted Agent in plaats van een client-gehoste agent?**

<details>
<summary>Antwoord</summary>

Kies een hosted agent wanneer je je eigen framework en redeneerloop wilt behouden, terwijl Foundry het hosten van containers, het eindpunt, schaling, identiteit en observability beheert. Je blijft zelf verantwoordelijk voor je code en afhankelijkheden. Kies voor client-hosting wanneer die code in het proces van je eigen applicatie moet blijven; kies een promptagent wanneer je ook de orkestratie aan Foundry wilt overlaten.
</details>

**3. Waarom moet een schaalbare agent stateless zijn in het eigen procesgeheugen?**

<details>
<summary>Antwoord</summary>

Zo kan elke instantie elk verzoek afhandelen, wat horizontaal schalen zonder sticky sessions mogelijk maakt. Gespreksstatus per gebruiker wordt extern opgeslagen in een threadopslag of geheugendienst. Als de status in het procesgeheugen stond, zou je die bij een herstart kwijtraken en de belasting niet vrij kunnen verdelen.
</details>

**4. Welk probleem lost modelroutering op en hoe houdt die verband met evaluatie?**

<details>
<summary>Antwoord</summary>

Routering stuurt eenvoudige verzoeken naar een klein, goedkoop en snel model en reserveert het grote model voor echt redeneerwerk. Zo worden zowel de latentie als de kosten beheerst. Dit houdt verband met evaluatie, omdat evaluatie aantoont dat *bewezen wordt* dat het kleine model goed genoeg is voor een categorie verzoeken — routeren zonder evaluatie is giswerk.
</details>

**5. Wat is een ‘evaluatiepoort’ en waar bevindt die zich in de levenscyclus?**

<details>
<summary>Antwoord</summary>

Een evaluatiepoort voert een offline testset uit op een nieuwe agentversie en blokkeert de implementatie tenzij het slagingspercentage een drempelwaarde haalt. De poort bevindt zich in de levenscyclus tussen ‘version’ en ‘deploy’. Zo wordt kwaliteit een voorwaarde voor uitgave in plaats van iets wat je pas na de release controleert.
</details>

**6. Waarom moet een MCP-server in productie worden behandeld als een niet-vertrouwde grens?**

<details>
<summary>Antwoord</summary>

Omdat het een externe afhankelijkheid is die door je agent wordt aangeroepen. Je moet de versie vastzetten, de server uitvoeren met een identiteit met beperkte rechten, de uitvoer valideren, het aantal verzoeken beperken en er nooit geheimen aan blootstellen — dezelfde discipline die je toepast op elke externe afhankelijkheid. De uitvoer komt terecht in de redeneerloop van je agent, dus vertrouwen zonder validatie vormt een beveiligingsrisico.
</details>

**7. Welke enkele wijziging heeft meestal de grootste impact op de kosten van een productieagent, en waarom?**

<details>
<summary>Antwoord</summary>

Het model de juiste omvang geven — het kleinste model gebruiken dat nog steeds slaagt voor je evaluatiepoort. De kosten worden grotendeels bepaald door tokens, en een kleiner model dat aan de kwaliteitseisen voldoet, is vrijwel altijd goedkoper dan een groter model. Caching en routering verlagen de kosten verder, maar de keuze van het juiste basismodel heeft het grootste directe effect.
</details>

**8. Welke rol spelen span-attributen zoals `customer.tier` en `routed.model` bij observability?**

<details>
<summary>Antwoord</summary>

Ze maken ruwe traces geschikt om zakelijke vragen te beantwoorden. Zonder attributen zie je alleen een muur van spans; met attributen kun je vragen: ‘Worden zakelijke klanten te vaak naar het kleine model gerouteerd?’ of ‘Welk model verwerkt onze traagste verzoeken?’ Met attributen kun je telemetrie uitsplitsen op basis van de dimensies die van belang zijn voor je bedrijfsvoering.
</details>

## Opdracht

Neem de klantenserviceagent uit het practicum en maak deze robuuster voor een specifieke situatie: **een klantenserviceagent voor abonnementsfacturering bij een SaaS-bedrijf.**

Je inzending moet het volgende bevatten:

1. **Vervang de tools** door tools voor facturering: `get_subscription_status`, `get_invoice`, en `issue_credit` (tegoeden boven $50 vereisen menselijke goedkeuring).
2. **Voeg drie RAG-documenten toe** over het restitutiebeleid, de factureringscyclus en het annuleringsbeleid van het bedrijf.
3. **Breid de evaluatieset uit** tot ten minste acht gevallen, waaronder ten minste twee gevallen die *moeten* leiden tot het pad voor menselijke goedkeuring. Controleer of je evaluatiepoort correct slaagt of faalt.
4. **Voeg één kostenrapport toe**: dat na tien uiteenlopende query's aan de agent laat zien hoeveel daarvan naar het kleine model gingen, hoeveel naar het grote model en hoeveel uit de cache kwamen.

Schrijf een korte alinea (in een Markdown-cel) waarin je uitlegt welke regel voor modelroutering je hebt gekozen en hoe je die met echt verkeer zou valideren. Er is geen enkel juist antwoord — je wordt beoordeeld op de samenhang waarmee je de productieaspecten op elkaar afstemt.

## Samenvatting

In deze les heb je met Microsoft Foundry een agent van prototype naar productie gebracht:

- De stap naar productie draait grotendeels om het **operationele geraamte** rond het model — hosting, identiteit, status, foutafhandeling, kosten, kwaliteit en vertrouwen.
- Je hebt de drie **implementatiepatronen** geleerd — client-gehost, Hosted Agents en Agent Workflows — en wanneer elk patroon geschikt is.
- Je hebt de **levenscyclus van agents**, doorlopen, waarin offline **evaluatie fungeert als poort voor releases** en online observability fouten terugvoert naar de testset.
- Je hebt **schaalstrategieën** toegepast — stateless ontwerp, modelroutering, caching en begrensde gelijktijdigheid — en deze gekoppeld aan **kostenoptimalisatie**.
- Je hebt **bedrijfsbrede controles**: ingebouwd: RBAC, goedkeuring door een mens en MCP-integratie die veilig is voor productie.
- Je hebt een **productierijpe klantenserviceagent** gebouwd die al deze aspecten samenbrengt in uitvoerbare code.

In de volgende les maak je de omgekeerde reis: in plaats van agents op te schalen naar de cloud, breng je ze *terug* naar één ontwikkelaarscomputer en voer je ze volledig lokaal uit.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentatie over Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Overzicht van Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klaar om uit te brengen?

Je hebt kennisgemaakt met het operationele geraamte rond een productieagent: implementatiepatronen, evaluatiepoorten, observability, kostenbeheersing en beveiligingsmaatregelen voor bedrijven. Lessen 17 en 18 zetten de cursus voort met lokale agents en agentbeveiliging. Wil je een afzonderlijk, end-to-end traject naar productie volgen waarin deze werkwijzen samenkomen in één agent, bekijk dan:

**[AI-agents bouwen van nul tot productie](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** is bedoeld om in de aangegeven volgorde te volgen, aan de hand van één voorbeeld: een **agent voor onboarding van ontwikkelaars**. Deze cursus begeleidt die agent door de volledige levenscyclus:

- **Ontwerp**, en vervolgens **bouw** met Microsoft Agent Framework.
- **Evalueer** in Microsoft Foundry, volgens hetzelfde principe van een releasepoort dat je in deze les hebt gebruikt.
- **Implementeer** als hosted agent en maak deze klaar voor productie: governance, geheugen, een toolbox via MCP en A2A.

De cursus brengt de productieaspecten uit deze les samen in de volledige levenscyclus van één agent.

## Vorige les

[Agents bouwen die de computer bedienen (CUA)](../15-browser-use/README.md)

## Volgende les

[Lokale AI-agents maken](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->