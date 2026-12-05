# Het Implementeren van Schaalbare Agents met Microsoft Foundry

![Het Implementeren van Schaalbare Agents](../../../translated_images/nl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tot nu toe in de cursus heb je agents gebouwd die draaien op je laptop, binnen een notebook, aangedreven door `az login` en een handvol omgevingsvariabelen. Dat is precies de juiste manier om te leren. Het is niet de juiste manier om een agent te laten draaien waarop duizenden klanten 's nachts om 3 uur vertrouwen.

Deze les gaat over de kloof tussen "het werkt op mijn machine" en "het werkt betrouwbaar en betaalbaar in productie." We dichten die kloof met behulp van **Microsoft Foundry** en de **Microsoft Foundry Agent Service**, en doen dit door een echte klantenservice-agent te bouwen die tools, ophalen, geheugen, evaluatie en monitoring bevat.

## Inleiding

Deze les behandelt:

- Het verschil tussen een **prototype-agent** en een **geïmplementeerde agent**, en waarom de overgang vooral gaat over alles *rondom* het model.
- **Implementatiepatronen** voor agents: client-hosted, service-hosted (Hosted Agents), en workflow-georkestreerd.
- De **agent levenscyclus** op Microsoft Foundry — maken, versiebeheer, implementeren, evalueren, observeren, uitfaseren.
- **Schaalstrategieën**: modelroutering, caching, gelijktijdigheid, en stateless ontwerp.
- **Observeerbaarheid** met OpenTelemetry en Foundry-tracing.
- **Kostenoptimalisatie** door modelselectie, routering en evaluatiepoorten.
- **Enterprise overwegingen**: governance, menselijke goedkeuring, en het veilig draaien van MCP-servers in productie.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- Het juiste implementatiepatroon kiest voor een gegeven agent workload.
- Een agent implementeert naar de Microsoft Foundry Agent Service zodat deze wordt versiebeheer, beheerd, en observeerbaar is.
- Een agent instrumenteert voor tracing en een evaluatiepipeline koppelt die draait voorafgaand aan elke release.
- Modelroutering en caching toepast om latentie en kosten onder controle te houden op schaal.
- Een menselijke goedkeuringspoort toevoegt voor acties met hoog risico en een MCP-server op een productieveilige manier integreert.

## Vereisten

Deze les gaat ervan uit dat je de eerdere lessen hebt afgerond en bekend bent met:

- Het bouwen van agents met het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Les 14).
- [Toolgebruik](../04-tool-use/README.md) (Les 4) en [Agentic RAG](../05-agentic-rag/README.md) (Les 5).
- [Agentgeheugen](../13-agent-memory/README.md) (Les 13) en [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Les 11).
- [Observeerbaarheid en Evaluatie](../10-ai-agents-production/README.md) (Les 10) — deze les bouwt daar direct op voort.

Je hebt ook nodig:

- Een **Azure-abonnement** en een **Microsoft Foundry-project** met ten minste één geïmplementeerd chatmodel.
- De **Azure CLI** geauthenticeerd (`az login`).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt).

## Van Prototype naar Productie: Wat Verandert Er Echt

Een prototype-agent en een productie-agent delen dezelfde kernlus — redeneren, tools aanroepen, reageren. Wat verandert is alles dat rondom die lus gewikkeld is. Het model is misschien 20% van een productie-agent; de overige 80% is het operationele skelet.

| Aspect | Prototype | Productie |
| --- | --- | --- |
| **Hosting** | Draait in je notebook | Draait als een gehoste service, versiebeheer en uitgerold |
| **Identiteit** | Je `az login` token | Beheerde identiteit met afgebakende RBAC |
| **Toestand** | In geheugen, verloren bij herstart | Uitge_externaliseerd (thread store, geheugenservice) |
| **Fouten** | Je ziet de traceback | Opnieuw proberen, fallback, dead-letter, waarschuwingen |
| **Kosten** | "Het kost een paar cent" | Bijgehouden per aanvraag, gerouteerd, gecached, begroot |
| **Kwaliteit** | Je kijkt naar de output | Automatisch geëvalueerd vóór elke release |
| **Vertrouwen** | Je keurt elke actie goed | Beleid + mens in de lus voor risicovolle acties |

Houd deze tabel in gedachten. Elke onderstaande sectie correspondeert met een van deze rijen.

## Agent Implementatiepatronen

Er zijn drie patronen die je gebruikt, vaak in combinatie.

Voordat je een productie-runtime kiest, vergelijk [Microsoft agenttypes in één oogopslag in Les 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttypes-in-één-oogopslag). Kies een Foundry prompt-agent wanneer model, instructies en tools voldoende zijn, of een gehoste agent als je je eigen framework, staat, middleware of multi-agent orkestratie nodig hebt. Een prompt-agent met de Microsoft Copilot harness (preview) voegt beheerd multi-step bestand-, tool- en skillwerk toe, maar Microsoft raadt deze preview niet aan voor productie-belasting. De harness is een runtime-keuze voor een prompt-agent, geen apart agenttype.

### 1. Client-Hosted Agents

Het agent-object woont in *jouw* applicatieproces. Je code roept direct de modelprovider aan; de redeneringslus draait in jouw service. Dit is wat elke vorige les heeft gedaan.

- **Gebruik het wanneer** je volledige controle nodig hebt over de lus, aangepaste middleware, of de agent insluit binnen een bestaand backend.
- **Nadeel**: je bent zelf verantwoordelijk voor schaling, toestand, en veerkracht.

### 2. Hosted Agents (Foundry Agent Service)

Verpak je eigen agent code en framework in een container. Je code beheert de redeneringslus en orkestratie; Foundry runt de container en levert de endpoint, identiteit, schaling en observeerbaarheid. Dit is anders dan een prompt-agent, waarbij Foundry ook de orkestratie beheert.

- **Gebruik het wanneer** je je eigen framework, staat, middleware, of multi-agent orkestratie met Foundry-beheerde hosting nodig hebt.
- **Nadeel**: je onderhoudt nog steeds je agentlogica en afhankelijkheden, hoewel Foundry de hosting beheert.

### 3. Agent Workflows

Meerdere agents (en tools) worden samengevoegd in een graaf met expliciete controleflow — sequentiële stappen, vertakkingen, goedkeuringsknopen door mensen, en duurzame checkpoints die kunnen pauzeren en hervatten. Dit is de Microsoft Agent Framework **Workflows** functie toegepast op productieschaal.

- **Gebruik het wanneer** een enkele taak meerdere gespecialiseerde agents omvat of een goedkeuringsstap in het midden vereist.
- **Nadeel**: meer bewegende onderdelen; vereist observeerbaarheid op orkestratieniveau.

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

## De Levenscyclus van een Agent op Microsoft Foundry

Het implementeren van een agent is geen eenmalige `push`. Het is een lus, en het lijkt erg op een software release-cyclus omdat het dat ook is.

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

Het sleutelidee, overgenomen van [Les 10](../10-ai-agents-production/README.md): **offline evaluatie is een poort, geen bijzaak.** Een nieuwe agentversie wordt niet vrijgegeven tenzij deze door je evaluatiedrempels komt. Online observeerbaarheid voedt vervolgens echte fouten terug in je offline testset. Dat is de hele lus.

## Schaalstrategieën

Het schalen van een agent verschilt van het schalen van een stateless web-API, omdat elke aanvraag meerdere dure model- en toolaanroepen kan triggeren. Vier technieken dragen het meeste gewicht.

**Stateless verzoekafhandeling.** Houd geen per-gebruiker status in het geheugen van je proces. Bewaar conversatiedraden in de Foundry thread store of een geheugenservice zodat elke instantie elk verzoek kan afhandelen. Dit stelt je in staat horizontaal te schalen — voeg instanties toe, geen sticky sessions.

**Modelroutering.** Niet elk verzoek heeft je meest capabele (en duurste) model nodig. Router eenvoudige verzoeken — intentieclassificatie, korte feitelijke antwoorden — naar een klein, snel model, en reserveer het grote model voor echte redenering. Foundry's **Model Router** kan dit voor je doen, of je kunt zelf een lichte classifier implementeren. Je bouwt de doe-het-zelf versie in het lab.

**Response caching.** Veel supportvragen zijn bijna duplicaten ("hoe reset ik mijn wachtwoord?"). Cache antwoorden op veelgestelde vragen en serveer die zonder het model te belasten. Zelfs een bescheiden cache hit rate snijdt kosten en latentie aanzienlijk.

**Gelijktijdigheid en backpressure.** Modelproviders hebben snelheidslimieten. Beperk je gelijktijdigheid, gebruik herhalingen met exponentiële backoff en faal gracieus (een wachtrij-antwoord "we zijn ermee bezig" verslaat een 500 fout).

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

## Observeerbaarheid in Productie

Je kunt niet bedienen wat je niet kunt zien. Zoals behandeld in Les 10 zendt het Microsoft Agent Framework **OpenTelemetry** traces native uit — elke modelaanroep, toolaanroep en orkestratiestap wordt een span. In productie exporteer je die spans naar Microsoft Foundry (of elke OTel-compatibele backend) zodat je kunt:

- Een enkele klantenklacht end-to-end traceren over elke model- en toolaanroep.
- Latentie en kosten per aanvraag over tijd volgen (p50/p95).
- Waarschuwen bij foutpercentages en kostenafwijkingen voordat je gebruikers (of je financiële team) het merken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributen zoals `customer.tier` en `routed.model` veranderen een muur aan traces in beantwoorde vragen ("worden enterpriseklanten te vaak naar het kleine model gerouteerd?").

## Kostenoptimalisatie

Kosten in productieagents worden gedomineerd door tokens. Drie hefbomen, in volgorde van impact:

1. **Model op maat.** Een klein model dat door je evaluatiepoort komt, is bijna altijd goedkoper dan een groot model dat ook doorkomt. Gebruik evaluatie om te *bewijzen* dat het kleine model goed genoeg is in plaats van standaard het grootste model te kiezen uit voorzichtigheid.
2. **Routeren op complexiteit.** Zoals hierboven — betaal grote modelprijzen alleen voor verzoeken die grote modelredenering nodig hebben.
3. **Aggressief cachen.** De goedkoopste modelaanroep is die je nooit doet.

Evaluatiepoorten en kostencontrole zijn dezelfde discipline bekeken vanuit twee hoeken: evaluatie vertelt je de *kwaliteitsbodem*, routering en caching houden je zo dicht mogelijk bij de *kosten* van die bodem.

## Enterprise Implementatieoverwegingen

**Governance.** Hosted Agents erven Foundry's RBAC, inhoudsveiligheid en auditlogging. Geef elke agent een beheerde identiteit met het minste recht dat het nodig heeft — alleen-lezen toegang tot de kennisbank, afgebakende toegang tot de ticket-API, niets meer.

**Mens in de lus.** Sommige acties zijn te ingrijpend om volledig te automatiseren — een terugbetaling doen, een account verwijderen, escaleren naar een juridische afdeling. Het Microsoft Agent Framework ondersteunt **goedkeuring-vereiste** tools: de agent stelt de actie voor, uitvoering pauzeert, een mens keurt goed of wijst af, en de workflow gaat verder. Je zag deze primitive in [Les 6](../06-building-trustworthy-agents/README.md); hier implementeer je die.

**MCP in productie.** [MCP](../11-agentic-protocols/README.md) laat je agent externe tools via een standaardinterface gebruiken. In productie behandel elke MCP-server als een onbetrouwbare grens: pin de serverversie, draai hem met een afgebakende identiteit, valideer de outputs, en geef er nooit geheimen aan bloot. Een MCP-server is een afhankelijkheid, en afhankelijkheden worden gepatcht, gecontroleerd en met snelheidslimieten beschermd.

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

Die drie diagrammen — ontwikkeling, implementatie, runtime — zijn dezelfde agent in drie levensfases. Het volgende lab leidt je door het bouwen ervan.

## Praktisch Lab: Een Productieklare Klantenservice Agent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) en werk er volledig doorheen. Je zet een **Contoso klantenservice-agent** in elkaar met elke productieoverweging erin verwerkt:

1. **Tool-aanroepen** — bestelstatus opzoeken en supporttickets openen.
2. **RAG** — beleidsvragen beantwoorden vanuit een kennisbank (Azure AI Search, met een fallback in geheugen zodat het notebook werkt zonder een Search resource).
3. **Geheugen** — onthoud de klant over meerdere gespreksbeurten heen.
4. **Modelroutering** — een complexiteitsclassifier routet elk verzoek naar een klein of groot model.
5. **Response caching** — herhaalde vragen worden vanuit cache bediend.
6. **Menselijke goedkeuring** — terugbetalingen boven een drempel pauzeren voor menselijke goedkeuring.
7. **Evaluatiepipeline** — een kleine offline testset scoort de agent en fungeert als releaseloop.
8. **Observeerbaarheid** — OpenTelemetry tracing rond elk verzoek.

### Doorloop

Het notebook is georganiseerd zodat elke productieoverweging een zelfstaande, uitvoerbare sectie is. Het hart ervan is de routering-plus-caching verzoekafhandelaar:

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

De evaluatiepoort die een release bewaakt ziet er zo uit:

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

Lees elke regel — het notebook houdt de primitives bewust klein zodat niets verborgen is achter een framework-aanroep.

## Het Valideren van een Geïmplementeerde Agent met Smoke Tests

De evaluatiepoort hierboven draait *offline* tegen je agent-object. Zodra de agent geïmplementeerd is als een Hosted Agent, heb je nog een check nodig die nog goedkoper is: **beantwoordt de geïmplementeerde endpoint daadwerkelijk vragen?**

"Succesvol" implementeren bewijst alleen dat de control plane de definitie accepteerde — het bewijst niet dat de agent reageert. Een ontbrekende afhankelijkheid, een slechte modelroutering, of een verlopen verbinding kan resulteren in een groene implementatie die niets teruggeeft. Een **smoke test** vangt dat binnen enkele seconden, bij elke implementatie, zonder de kosten van een volledige evaluatie.

Deze repository bevat een kant-en-klare smoke-test pipeline gebaseerd op de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) bevat prompts en beweringen voor de Contoso-ondersteuningsagent (gegronde beleidsantwoorden, een ordercontrole, op onderwerp blijven en continuïteit in meer-ronde gesprekken). Catalogi voor de agents van andere lessen staan ernaast — zie [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logt in met Azure OIDC en stuurt elke prompt naar de Responses-endpoint van de agent, waarbij de taak faalt bij elke gemiste bewering.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Voer het uit vanaf het **Actions**-tabblad zodra je agent is uitgerold, met je Foundry-projectendpoint en agentnaam. De federatieve identiteit heeft de rol **Azure AI User** nodig op Foundry-projectniveau. Zie de lagen als een piramide: smoke tests (bereikbaar en reagerend?) draaien bij elke uitrol, offline evaluatie (goed genoeg om te leveren?) draait vóór promotie, en online evaluatie (hoe presteert het in de praktijk?) draait continu.

## Kenniscontrole

Test je begrip voordat je naar de opdracht gaat.

**1. Grofweg hoeveel procent van een productie-agent is "het model," en wat is de rest?**

<details>
<summary>Antwoord</summary>

Het model is een minderheid van het systeem — vaak wordt ongeveer 20% genoemd. De rest is het operationele skelet: hosting en versiebeheer, identiteit en RBAC, externe status, foutafhandeling, kostenbewaking, evaluatie en menselijke controle. Overgaan naar productie draait vooral om het bouwen van alles *rondom* de redeneerlus.
</details>

**2. Wanneer kies je voor een Hosted Agent in plaats van een client-gehoste agent?**

<details>
<summary>Antwoord</summary>

Kies een hosted agent wanneer je je eigen framework en redeneerlus wilt behouden terwijl Foundry containerhosting, de endpoint, schaling, identiteit en observability beheert. Je behoudt je code en afhankelijkheden. Kies client-hosted wanneer die code binnen je eigen applicatieproces moet blijven; kies een prompt-agent wanneer je wilt dat Foundry ook de orkestratie beheert.
</details>

**3. Waarom moet een schaalbare agent stateloos zijn in het eigen procesgeheugen?**

<details>
<summary>Antwoord</summary>

Zodat elke instantie elk verzoek kan afhandelen, wat horizontale schaalbaarheid zonder sticky sessions toestaat. Per-gebruiker gesprekstoestand wordt uitbesteed aan een thread store of geheugenservice. Als toestand in het procesgeheugen zou leven, zou je die bij herstart verliezen en zou je de belasting niet vrij kunnen verdelen.
</details>

**4. Welk probleem lost modelrouting op en hoe hangt het samen met evaluatie?**

<details>
<summary>Antwoord</summary>

Routing stuurt eenvoudige verzoeken naar een klein, goedkoop, snel model en reserveert het grote model voor echt redeneervermogen, zodat zowel latentie als kosten worden gecontroleerd. Het hangt samen met evaluatie omdat evaluatie bewijst dat het kleine model goed genoeg is voor een klasse verzoeken — routing zonder evaluatie is gokken.
</details>

**5. Wat is een "evaluatiepoort" en waar bevindt die zich in de levenscyclus?**

<details>
<summary>Antwoord</summary>

Een evaluatiepoort voert een offline testsuite uit op een nieuwe agentversie en blokkeert uitrol tenzij het slaagpercentage boven een drempel ligt. Het zit tussen "versie" en "deploy" in de levenscyclus, waardoor kwaliteit een voorwaarde voor release is in plaats van iets wat je pas na levering controleert.
</details>

**6. Waarom moet een MCP-server in productie als een onbetrouwbare grens worden behandeld?**

<details>
<summary>Antwoord</summary>

Omdat het een externe afhankelijkheid is waar je agent mee communiceert. Je moet de versie vastpinnen, het draaien met een beperkte identiteit, de output valideren, het rate-limiten en nooit geheimen aan tonen — dezelfde discipline als voor elke derde partij afhankelijkheid. De output stroomt in het redeneren van je agent, dus ongevalideerd vertrouwen is een beveiligingsrisico.
</details>

**7. Welke enkele wijziging heeft meestal de grootste impact op de kosten van een productie-agent, en waarom?**

<details>
<summary>Antwoord</summary>

Het model passend maken — het kleinste model gebruiken dat nog steeds door je evaluatiepoort komt. Kosten worden gedomineerd door tokens, en een kleiner model dat aan de kwaliteitsnorm voldoet is bijna altijd goedkoper dan een groter model. Caching en routing verlagen de kosten verder, maar het kiezen van het juiste basismodel heeft het grootste effect.
</details>

**8. Welke rol spelen span-attributen zoals `customer.tier` en `routed.model` in observability?**

<details>
<summary>Antwoord</summary>

Ze veranderen ruwe traces in beantwoordbare zakelijke vragen. Zonder attributen heb je een muur van spans; met attributen kun je vragen "worden zakelijke klanten te vaak naar het kleine model gestuurd?" of "welk model verwerkt onze langzaamste verzoeken?" Attributen zijn hoe je telemetrie snijdt op de dimensies die belangrijk zijn voor je operatie.
</details>

## Opdracht

Neem de klantenservice-agent uit het lab en maak deze robuust voor een specifiek scenario: **een abonnementfacturatie-ondersteuningsagent voor een SaaS-bedrijf.**

Je inzending moet:

1. **Vervang de tools** door facturatie-gerelateerde: `get_subscription_status`, `get_invoice`, en `issue_credit` (credits boven $50 vereisen menselijke goedkeuring).
2. **Voeg drie RAG-documenten toe** die het restitutiebeleid, de factureringscyclus en het annuleringsbeleid van het bedrijf behandelen.
3. **Breid de evaluatieset uit** tot minstens acht gevallen, waaronder minstens twee die *moeten* zorgen voor het menselijke goedkeuringspad, en bevestig dat je evaluatiepoort correct slaagt of faalt.
4. **Voeg een kostenrapport toe**: na het doorlopen van tien gemengde queries door de agent, toon hoeveel naar het kleine model gingen, hoeveel naar het grote model en hoeveel uit de cache kwamen.

Schrijf een korte paragraaf (in een markdown-cel) waarin je uitlegt welke model-routingregel je hebt gekozen en hoe je die zou valideren met echt verkeer. Er is geen enkel juist antwoord — je wordt beoordeeld op of de productieaspecten coherent aan elkaar zijn verbonden.

## Samenvatting

In deze les heb je een agent van prototype naar productie gebracht met Microsoft Foundry:

- De overstap naar productie gaat vooral over het **operationele skelet** rondom het model — hosting, identiteit, status, foutafhandeling, kosten, kwaliteit en vertrouwen.
- Je hebt de drie **uitrolpatronen** geleerd — client-hosted, Hosted Agents en Agent Workflows — en wanneer je welke toepast.
- Je hebt de **agentlevenscyclus** doorlopen, waarbij offline **evaluatie fungeert als releaserapport** en online observability fouten terugkoppelt naar de testset.
- Je hebt **schaalstrategieën** toegepast — stateless design, modelrouting, caching en begrensde concurrency — en ze verbonden met **kostenoptimalisatie**.
- Je hebt **enterprise controls** aangesloten: RBAC, goedkeuring door mensen in de lus en productieve, veilige MCP-integratie.
- Je hebt een **productieklaar klantenservice-agent** gebouwd die al deze aspecten samenbrengt in uitvoerbare code.

De volgende les maakt de tegenovergestelde reis: in plaats van agents op te schalen naar de cloud, breng je ze *naar beneden* naar één ontwikkelaarsmachine en draait ze volledig lokaal.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry-documentatie</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Overzicht Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Vorige les

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Volgende les

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->