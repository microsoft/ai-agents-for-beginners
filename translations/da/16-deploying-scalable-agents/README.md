# Udrulning af Skalerbare Agenter med Microsoft Foundry

![Udrulning af Skalerbare Agenter](../../../translated_images/da/lesson-16-thumbnail.d78cace536bc5d50.webp)

Indtil dette punkt i kurset har du opbygget agenter, der kører på din bærbare computer, inde i en notesbog, styret af `az login` og en håndfuld miljøvariabler. Det er præcis den rigtige måde at lære på. Det er ikke den rigtige måde at køre en agent, som tusindvis af kunder er afhængige af kl. 3 om natten.

Denne lektion handler om kløften mellem "det virker på min maskine" og "det virker, pålideligt og overkommeligt, i produktion." Vi lukker den kløft ved hjælp af **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og vi gør det ved at bygge en rigtig kundesupportagent, der har værktøjer, opslag, hukommelse, evaluering og overvågning.

## Introduktion

Denne lektion vil dække:

- Forskellen mellem en **prototypeagent** og en **udrullet agent**, og hvorfor overgangen primært handler om alt *omkring* modellen.
- **Udrulningsmønstre** for agenter: klient-hostede, service-hostede (Hosted Agents) og workflow-orchestrerede.
- **Agentlivscyklus** på Microsoft Foundry — opret, versioner, deployer, evaluér, observer, pensioner.
- **Skaleringsstrategier**: modelrouting, caching, samtidighed og stateless design.
- **Observabilitet** med OpenTelemetry og Foundry-tracering.
- **Omkostningsoptimering** gennem modelvalg, routing og evalueringsporte.
- **Virksomhedsovervejelser**: styring, menneskelig godkendelse og sikker drift af MCP-servere i produktion.

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

- Vælge det rette udrulningsmønster til en given agentarbejdsbyrde.
- Udrulle en agent til Microsoft Foundry Agent Service, så den er versioneret, styret og observerbar.
- Instrumentere en agent til tracering og koble en evalueringspipeline, der kører før hver udgivelse.
- Anvende modelrouting og caching for at holde latenstid og omkostninger under kontrol i stor skala.
- Tilføje en menneskelig godkendelsesport for handlinger med høj risiko og integrere en MCP-server på en produktion-sikker måde.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er komfortabel med:

- At bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Værktøjsbrug](../04-tool-use/README.md) (Lektion 4) og [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agenthukommelse](../13-agent-memory/README.md) (Lektion 13) og [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Observabilitet og evaluering](../10-ai-agents-production/README.md) (Lektion 10) — denne lektion bygger direkte videre på den.

Du vil også have brug for:

- Et **Azure-abonnement** og et **Microsoft Foundry-projekt** med mindst én udrullet chatmodel.
- Den **Azure CLI** autentificeret (`az login`).
- Python 3.12+ og pakkerne i repository [`requirements.txt`](../../../requirements.txt).

## Fra Prototype til Produktion: Hvad Ændrer Sig Egentlig

En prototypeagent og en produktionsagent deler den samme kerne-løkke — ræsonnere, kalde værktøjer, svare tilbage. Det, der ændrer sig, er alt, der er pakket omkring den løkke. Modellen udgør måske 20% af en produktionsagent; de øvrige 80% er den operationelle skelet.

| Bekymring | Prototype | Produktion |
| --- | --- | --- |
| **Hosting** | Kører i din notesbog | Kører som en hostet service, versioneret og udrullet |
| **Identitet** | Din `az login` token | Administreret identitet med scoped RBAC |
| **Tilstand** | I hukommelsen, mistet ved genstart | Eksternaliseret (thread store, hukommelsestjeneste) |
| **Fejl** | Du ser fejlsporingen | Forsøg igen, fallback, dead-letter, alarmer |
| **Omkostning** | "Det er få cent" | Sporet per forespørgsel, rutet, cachet, budgetteret |
| **Kvalitet** | Du vurderer output visuelt | Evalueret automatisk før hver udgivelse |
| **Tillid** | Du godkender hver handling | Politik + menneske-i-løkken for risikable handlinger |

Husk denne tabel. Hvert afsnit nedenfor svarer til en af disse rækker.

## Agentudrulningsmønstre

Der er tre mønstre, du vil bruge, ofte i kombination.

Før du vælger en produktionsruntime, sammenlign [Microsoft agenttyper ved et blik i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttyper-på-et-øjeblik). Vælg en Foundry prompt agent, når model, instruktioner og værktøjer er nok, eller en hostet agent, når du har brug for dit eget framework, tilstand, middleware eller multi-agent orkestrering. En prompt agent med Microsoft Copilot-harnes (preview) tilføjer styret multi-trins fil-, værktøjs- og færdighedsarbejde, men Microsoft anbefaler ikke denne preview til produktionsarbejdsbelastninger. Harnesen er et runtimevalg for en prompt agent, ikke en separat agenttype.

### 1. Klient-Hostede Agenter

Agentobjektet lever inde i *din* applikationsproces. Din kode kalder modeludbyderen direkte; ræsonneringsløkken kører i din service. Det er, hvad alle tidligere lektioner har gjort.

- **Brug det når** du har brug for fuld kontrol over løkken, tilpasset middleware, eller du indlejrer agenten inde i en eksisterende backend.
- **Afvejning**: du ejer skalerbarhed, tilstand og robusthed selv.

### 2. Hostede Agenter (Foundry Agent Service)

Pak din egen agentkode og framework i en container. Din kode ejer ræsonneringsløkken og orkestreringen; Foundry kører containeren og stiller endpoint, identitet, skalerbarhed og observabilitet til rådighed. Dette adskiller sig fra en prompt agent, hvor Foundry også ejer orkestreringen.

- **Brug det når** du har brug for dit eget framework, tilstand, middleware eller multi-agent orkestrering med Foundry-styret hosting.
- **Afvejning**: du opretholder stadig din agentlogik og afhængigheder, selvom Foundry styrer hosting.

### 3. Agent Workflows

Flere agenter (og værktøjer) sammensættes til en graf med eksplicit kontrolflow — sekventielle trin, forgrening, menneskelig godkendelsesnoder og holdbare checkpoints, der kan pause og genoptage. Dette er Microsoft Agent Frameworks **Workflows**-funktion anvendt i produktionsskala.

- **Brug det når** en enkelt opgave spænder over flere specialiserede agenter eller kræver et godkendelsestrin midtvejs.
- **Afvejning**: flere bevægelige dele; kræver orkestreringsniveau observabilitet.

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

## Agentlivscyklus på Microsoft Foundry

At udrulle en agent er ikke en engangs`push`. Det er en løkke, og den ligner meget en softwareudgivelsescyklus, fordi det netop er det.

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

Hovedideen, overført fra [Lektion 10](../10-ai-agents-production/README.md): **offline evaluering er en port, ikke en eftertanke.** En ny agentversion sendes ikke ud, medmindre den opfylder dine evalueringsgrænser. Online observabilitet fodrer så reel verdensfejl tilbage i dit offline testsæt. Det er hele løkken.

## Skaleringsstrategier

Skalering af en agent er anderledes end skalering af en stateless web-API, fordi hver forespørgsel kan udløse flere dyre model- og værktøjsopkald. Fire teknikker bærer det meste af belastningen.

**Stateless forespørgselsbehandling.** Gem ingen per-bruger tilstand i din processhukommelse. Gem samtaletråde i Foundrys thread store eller en hukommelsestjeneste, så enhver instans kan håndtere enhver forespørgsel. Det er det, der lader dig skalere horisontalt — tilføj instanser, ingen sticky sessions.

**Modelrouting.** Ikke alle forespørgsler behøver din mest kapable (og dyreste) model. Router simple forespørgsler — intentklassifikation, korte faktuelle svar — til en lille, hurtig model, og reservér den store model til ægte ræsonnering. Foundrys **Model Router** kan gøre det for dig, eller du kan implementere en letvægtsklassificerer selv. Du vil bygge DIY-versionen i laboratoriet.

**Responscaching.** Mange supportforespørgsler er næsten duplikater ("hvordan nulstiller jeg mit kodeord?"). Cache svar på almindelige spørgsmål og lever dem uden overhovedet at ramme modellen. Selv en beskeden cache-hit-rate reducerer betydeligt omkostning og latenstid.

**Samtidighed og backpressure.** Modeludbydere har raterestriktioner. Begræns din samtidighed, brug retries med eksponentiel backoff, og fejlfald graciøst (et kø-respons "vi er på sagen" er bedre end en 500).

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

## Observabilitet i Produktion

Du kan ikke betjene, hvad du ikke kan se. Som dækket i Lektion 10, udsender Microsoft Agent Framework **OpenTelemetry**-tracers natvist — hvert modelkald, værktøjsopkald og orkestreringstrin bliver til et span. I produktion eksporterer du de spans til Microsoft Foundry (eller enhver OTel-kompatibel backend), så du kan:

- Spore en enkelt kundeklage fra start til slut gennem hver model- og værktøjsopkald.
- Overvåge p50/p95 latenstid og omkostninger per forespørgsel over tid.
- Alarmer ved fejlrate-spidser og omkostningsanomalier inden dine brugere (eller din økonomiafdeling) bemærker det.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` er dem, der forvandler en væg af traces til svarbare spørgsmål ("bliver virksomhedskunder for ofte routeret til den lille model?").

## Omkostningsoptimering

Omkostninger i produktionsagenter domineres af tokens. Tre greb, i rækkefølge efter effekt:

1. **Rette modelstørrelse.** En lille model, der passerer din evalueringsport, er næsten altid billigere end en stor, der også passerer. Brug evaluering til at *bevise*, at den lille model er god nok i stedet for som standard at vælge den største for en sikkerheds skyld.
2. **Ruter efter kompleksitet.** Som ovenfor — betal stor-model-priser kun for forespørgsler, der kræver stor-model ræsonnering.
3. **Cache aggressivt.** Det billigste modelkald er det, du aldrig foretager.

Evalueringsporte og omkostningskontrol er den samme disciplin set fra to vinkler: evaluering fortæller dig *kvalitetsgulvet*, routing og caching holder dig så tæt som muligt på det gulvs *omkostning*.

## Overvejelser ved Virksomhedsudrulning

**Styring.** Hosted Agents arver Foundrys RBAC, indholdssikkerhed og revisionslogning. Giv hver agent en administreret identitet med mindst privilegium — læseadgang til vidensbasen, scoped adgang til tiket-API’en, ikke mere.

**Menneske-i-løkken.** Nogle handlinger er for alvorlige til at automatisere direkte — udstede en refundering, slette en konto, eskalere til et juridisk team. Microsoft Agent Framework understøtter **godkendelseskrævede** værktøjer: agenten foreslår handlingen, udførelsen pauser, en person godkender eller afviser, og workflowet genoptages. Du så primitiven i [Lektion 6](../06-building-trustworthy-agents/README.md); her udruller du den.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) lader din agent bruge eksterne værktøjer gennem et standardinterface. I produktion skal du behandle enhver MCP-server som en ikke-tillidt grænseflade: fastlåse serverversionen, køre den med scoped identitet, validere dens output og aldrig eksponere hemmeligheder mod den. En MCP-server er en afhængighed, og afhængigheder patches, auditeres og rate-begrænses.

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

De tre diagrammer — udvikling, udrulning, runtime — er den samme agent på tre stadier af dens liv. Laboratoriet, der følger, guider dig gennem at bygge den.

## Hands-On Lab: En Produktionsklar Kundesupportagent

Åbn [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og arbejd dig igennem det fra start til slut. Du vil samle en **Contoso kundesupportagent** med alle produktionsrelaterede bekymringer koblet på:

1. **Værktøjskald** — slå ordrestatus og åbne supportsager op.
2. **RAG** — svar på politikspørgsmål fra en vidensbase (Azure AI Search, med en in-memory fallback, så notesbogen kan køre uden en Search-ressource).
3. **Hukommelse** — husk kunden gennem samtalens runder.
4. **Modelrouting** — en kompleksitetsklassificerer router hver forespørgsel til en lille eller stor model.
5. **Responscaching** — gentagne spørgsmål serveres fra cache.
6. **Menneskelig godkendelse** — refunderinger over en tærskel pauseres for menneskelig godkendelse.
7. **Evalueringspipeline** — et lille offline testsæt scorer agenten og fungerer som en frigivelsesport.
8. **Observabilitet** — OpenTelemetry-tracering omkring hver forespørgsel.

### Gennemgang

Notesbogen er organiseret, så hver produktionsbekymring er et selvstændigt, kørbart afsnit. Kernen er routing-plus-caching forespørgselsbehandleren:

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

Evalueringsporten, der beskytter en frigivelse, ser sådan ud:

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

Læs hver linje — notesbogen holder primitiverne bevidst små, så intet er skjult bag et framework-kald.

## Validering af en Udrullet Agent med Smoke Tests

Evalueringsporten ovenfor kører *offline* mod dit agentobjekt. Når agenten er udrullet som Hosted Agent, har du brug for endnu et, endnu billigere tjek: **besvarer det udrullede endpoint faktisk?**

At udgive "succesfuldt" beviser kun, at kontrolplanet accepterede definitionen — det beviser ikke, at agenten svarer. En manglende afhængighed, en dårlig modelrouting eller en udløbet forbindelse kan efterlade en grøn udrulning, der ikke returnerer noget som helst. En **smoke test** opfanger det på sekunder, ved hver udrulning, uden udgifterne ved en fuld evaluering.

Dette repository leverer en klar-til-brug smoke-test pipeline bygget på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) indeholder prompts og påstande til Contoso supportagenten (grundlagte politiksvar, ordresøgning, forblive på emnet, og multi-turn trådsammenhæng). Kataloger for andre lektionsagenter findes ved siden af den — se [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger ind med Azure OIDC og POSTer hver prompt til agentens Responses-endpoint, og fejler jobbet ved enhver påstandsmiss.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kør det fra **Actions**-fanen, når din agent er deployeret, ved at angive din Foundry-projekt-endpoint og agentnavn. Den fødererede identitet skal have **Azure AI User**-rollen på Foundry projektomfang. Tænk på lagene som en pyramide: smoke tests (tilgængelig og reagerer?) kører ved hver deploy, offline evaluering (god nok til at sende ud?) kører før promotion, og online evaluering (hvordan klarer den sig i "det vilde"?) kører kontinuerligt.

## Vidensprøve

Test din forståelse før du går videre til opgaven.

**1. Hvor stor en del af en produktionsagent udgør "modellen" omtrent, og hvad er resten?**

<details>
<summary>Svar</summary>

Modellen er et mindretal af systemet — ofte angivet til omkring 20 %. Resten er den operationelle skelett: hosting og versionering, identitet og RBAC, eksternlagret tilstand, fejlhåndtering, omkostningsovervågning, evaluering og menneske-i-loop-kontroller. Overgangen til produktion handler mest om at bygge alt *rundt om* resonanssløjfen.
</details>

**2. Hvornår ville du vælge en Hosted Agent fremfor en klient-hostet agent?**

<details>
<summary>Svar</summary>

Vælg en hosted agent, når du vil bevare dit eget framework og resonanssløjfe, mens Foundry håndterer containerhosting, endpoint, skalering, identitet og observabilitet. Du bevarer stadig dit kode og afhængigheder. Vælg klient-hosted, når denne kode skal forblive i din egen applikationsproces; vælg en prompt-agent, når du også vil have Foundry til at eje orkestreringen.
</details>

**3. Hvorfor skal en skalerbar agent være stateless i sin egen processhukommelse?**

<details>
<summary>Svar</summary>

Så enhver instans kan håndtere enhver forespørgsel, hvilket muliggør horisontal skalering uden sticky sessions. Per-bruger samtaletilstand er eksternlagret i en thread store eller hukommelsestjeneste. Hvis tilstanden levede i processhukommelse, ville du miste den ved genstart og kunne ikke frit distribuere belastning.
</details>

**4. Hvilket problem løser modelruting, og hvordan relaterer det sig til evaluering?**

<details>
<summary>Svar</summary>

Ruting sender enkle forespørgsler til en lille, billig, hurtig model og reserverer den store model til ægte resonans, hvilket kontrollerer både latenstid og omkostning. Det relaterer til evaluering, fordi evaluering *beviser*, at den lille model er god nok til en klasse af forespørgsler — ruting uden evaluering er gætteri.
</details>

**5. Hvad er en "evalueringport" og hvor sidder den i livscyklussen?**

<details>
<summary>Svar</summary>

En evalueringport kører et offline testsæt mod en ny agentversion og blokerer deploy, medmindre beståelsesraten overskrider en tærskel. Den sidder mellem "version" og "deploy" i livscyklussen og gør kvalitet til en forudsætning for frigivelse fremfor noget, du tjekker efter shipping.
</details>

**6. Hvorfor skal en MCP-server behandles som en uværdig grænse i produktion?**

<details>
<summary>Svar</summary>

Fordi det er en ekstern afhængighed, som din agent kalder ind til. Du bør fastlåse dens version, køre den med en scoped identitet, validere dens output, rate-limitte den og aldrig udsætte hemmeligheder for den — samme disciplin som du anvender på enhver tredjepartsafhængighed. Dens output strømmer ind i din agents resonans, så uvalideret tillid er en sikkerhedsrisiko.
</details>

**7. Hvilken enkelt ændring har normalt størst indvirkning på produktionsagentens omkostning, og hvorfor?**

<details>
<summary>Svar</summary>

At vælge den rette modelstørrelse — bruge den mindste model, der stadig består din evalueringport. Omkostninger domineres af tokens, og en mindre model, der opfylder kvalitetsstandarden, er næsten altid billigere end en større. Caching og routing reducerer omkostningerne yderligere, men valg af den rette basismodel har den største førsteordenseffekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` i observabilitet?**

<details>
<summary>Svar</summary>

De forvandler rå spor til besvarelige forretningsspørgsmål. Uden attributter har du en mur af spans; med dem kan du spørge "bliver erhvervskunder for tit rutet til den lille model?" eller "hvilken model håndterer vores langsomste forespørgsler?" Attributter er, hvordan du segmenterer telemetri efter de dimensioner, der betyder noget for din drift.
</details>

## Opgave

Tag kunde supportagenten fra labbet og gør den robust til et specifikt scenarie: **en abonnementsfaktureringssupportagent for en SaaS-virksomhed.**

Dit indleveringsarbejde skal:

1. **Erstat værktøjerne** med faktureringsrelevante: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 kræver menneskelig godkendelse).
2. **Tilføj tre RAG-dokumenter**, som dækker virksomhedens refunderingspolitik, faktureringscyklus og afbestillingspolitik.
3. **Udvid evalueringssættet** til mindst otte tilfælde, inklusive mindst to, der *skal* udløse den menneske-godkendelsessti, og bekræft at din evalueringport korrekt godkender eller afviser.
4. **Tilføj én omkostningsrapport**: efter at have kørt ti blandede forespørgsler gennem agenten, print hvor mange der gik til den lille model, hvor mange til den store model, og hvor mange der blev leveret fra cache.

Skriv et kort afsnit (i en markdown-celle), der forklarer, hvilken model-ruteregel du valgte, og hvordan du ville validere den med reel trafik. Der findes ikke et enkelt korrekt svar — du vurderes på, om produktionshensynene er sammenhængende forbundet.

## Resumé

I denne lektion flyttede du en agent fra prototype til produktion med Microsoft Foundry:

- Springet til produktion handler mest om **det operationelle skelet** omkring modellen — hosting, identitet, tilstand, fejlhåndtering, omkostning, kvalitet og tillid.
- Du lærte de tre **deployeringmønstre** — klient-hostet, Hosted Agents og Agent Workflows — og hvornår hver passer.
- Du gik igennem **agentlivscyklussen**, hvor offline **evaluering fungerer som en frigivelsesport** og online observabilitet sender fejl tilbage til testsættet.
- Du anvendte **skaleringsstrategier** — stateless design, modelruting, caching og begrænset samtidighed — og satte dem i forbindelse med **omkostningsoptimering**.
- Du koblede på **virksomhedskontroller**: RBAC, menneske-i-loop godkendelse og produktion-sikker MCP-integration.
- Du byggede en **produktionsklar kundesupportagent**, som binder alle disse hensyn sammen i kørbar kode.

Næste lektion tager den modsatte rejse: i stedet for at skalere agenter op i skyen vil du bringe dem *ned* på en enkelt udviklermaskine og køre dem helt lokalt.

## Yderligere Ressourcer

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service oversigt</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Forrige Lektion

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Næste Lektion

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->