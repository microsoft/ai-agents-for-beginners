# Udrulning af skalerbare agenter med Microsoft Foundry

![Udrulning af skalerbare agenter](../../../translated_images/da/lesson-16-thumbnail.d78cace536bc5d50.webp)

Indtil nu i kurset har du bygget agenter, der kører på din bærbare computer, i en notesbog og styres af `az login` og en håndfuld miljøvariabler. Det er præcis den rigtige måde at lære på. Men det er ikke den rigtige måde at køre en agent på, som tusindvis af kunder er afhængige af kl. 3 om natten.

Denne lektion handler om afstanden mellem »det virker på min maskine« og »det virker pålideligt og til en overkommelig pris i produktion«. Vi bygger bro over den afstand ved hjælp af **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gør det ved at bygge en rigtig kundesupportagent med værktøjer, hentning, hukommelse, evaluering og overvågning.

## Introduktion

Denne lektion dækker:

- Forskellen mellem en **prototypeagent** og en **udrullet agent**, og hvorfor overgangen mest handler om alt det, der ligger *omkring* modellen.
- **Udrulningsmønstre** for agenter: klienthostede, servicehostede (hostede agenter), og arbejdsgangsorkestrerede.
- Agentens **livscyklus** i Microsoft Foundry — opret, versionsstyr, udrul, evaluer, observer, udfas.
- **Strategier til skalering**: modelrouting, caching, samtidighed og tilstandsløst design.
- **Observerbarhed** med OpenTelemetry og Foundry-sporing.
- **Omkostningsoptimering** gennem modelvalg, routing og evalueringsporte.
- **Virksomhedshensyn**: styring, menneskelig godkendelse og sikker kørsel af MCP-servere i produktion.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

- Vælge det rette udrulningsmønster til en given agentbelastning.
- Udrulle en agent til Microsoft Foundry Agent Service, så den versionsstyres, forvaltes og kan observeres.
- Instrumentere en agent til sporing og opsætte en evalueringspipeline, der køres før hver udgivelse.
- Anvende modelrouting og caching for at holde svartid og omkostninger under kontrol i stor skala.
- Tilføje en menneskelig godkendelsesport for handlinger med høj risiko og integrere en MCP-server på en produktionssikker måde.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- At bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Brug af værktøjer](../04-tool-use/README.md) (Lektion 4) og [Agentisk RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agenthukommelse](../13-agent-memory/README.md) (Lektion 13) og [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Observerbarhed og evaluering](../10-ai-agents-production/README.md) (Lektion 10) — denne lektion bygger direkte videre på den.

Du skal også bruge:

- Et **Azure-abonnement** og et **Microsoft Foundry-projekt** med mindst én udrullet chatmodel.
- Azure **CLI** logget ind på projektets mappe med **Foundry User** på projektet. Følg [kursets konfigurations- og logonkontroller](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkerne i lageret [`requirements.txt`](../../../requirements.txt).

Én udrulning og politikdataene i hukommelsen er nok til hele notesbogen. Hvis du vil afprøve to routingniveauer, skal du angive `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` som faktiske udrulningsnavne i samme projekt. Hvis du vil bruge Azure AI Search (valgfrit), skal du angive både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet forespørgselsnøgle i `AZURE_SEARCH_API_KEY`. Det eksisterende indeks (`contoso-policies`, eller `AZURE_SEARCH_INDEX_NAME`) skal indeholde søgbar politiktekst og returnere den i et felt, der kan hentes. `content` Notesbogen forespørger i indekset; den opretter eller udfylder det ikke.

## Fra prototype til produktion: Hvad ændrer sig egentlig?

En prototypeagent og en produktionsagent deler den samme grundlæggende løkke — ræsonner, kald værktøjer, svar. Det, der ændrer sig, er alt det, der omgiver løkken. Modellen udgør måske 20 % af en produktionsagent; de resterende 80 % er det operationelle skelet.

| Hensyn | Prototype | Produktion |
| --- | --- | --- |
| **Hosting** | Kører i din notesbog | Kører som en hostet tjeneste, versionsstyret og udrullet gradvist |
| **Identitet** | Dit `az login` token | Administreret identitet med afgrænset RBAC |
| **Tilstand** | I hukommelsen, går tabt ved genstart | Eksternaliseret (trådlager, hukommelsestjeneste) |
| **Fejl** | Du ser stacktracen | Nye forsøg, reservefunktioner, dead letter, alarmer |
| **Omkostninger** | »Det koster nogle få cent« | Registreret pr. forespørgsel, routet, cachet, budgetteret |
| **Kvalitet** | Du vurderer selv outputtet | Evalueres automatisk før hver udgivelse |
| **Tillid** | Du godkender hver handling | Politik + menneskelig involvering ved risikable handlinger |

Husk denne tabel. Hvert afsnit nedenfor svarer til en af rækkerne.

## Agentudrulningsmønstre

Der er tre mønstre, som du ofte vil bruge i kombination.

Før du vælger et produktionsruntime, kan du sammenligne [Microsoft-agenttyper på et øjeblik i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vælg en Foundry-promptagent, når modellen, instruktionerne og værktøjerne er tilstrækkelige, eller en hostet agent, når du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter. En promptagent med Microsoft Copilot-harnessen (forhåndsversion) tilføjer administreret arbejde med filer, værktøjer og færdigheder i flere trin, men Microsoft anbefaler ikke denne forhåndsversion til produktionsbelastninger. Harnessen er et runtimevalg for en promptagent, ikke en separat agenttype.

### 1. Klienthostede agenter

Agentobjektet ligger i *din* applikationsproces. Din kode kalder modeludbyderen direkte; ræsonneringsløkken kører i din tjeneste. Sådan har alle de foregående lektioner fungeret.

- **Brug den, når** du har brug for fuld kontrol over løkken, tilpasset middleware, eller når du indlejrer agenten i en eksisterende backend.
- **Ulempe**: du selv står for skalering, tilstand og robusthed.

### 2. Hostede agenter (Foundry Agent Service)

Pak din egen agentkode og dit framework i en container. Din kode håndterer ræsonneringsløkken og orkestreringen; Foundry kører containeren og leverer slutpunktet, identiteten, skaleringen og observerbarheden. Det adskiller sig fra en promptagent, hvor Foundry også håndterer orkestreringen.

- **Brug den, når** du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter med hosting, der administreres af Foundry.
- **Ulempe**: du skal stadig vedligeholde agentlogikken og afhængighederne, selvom Foundry administrerer hostingen.

### 3. Agentarbejdsgange

Flere agenter (og værktøjer) sammensættes i en graf med et eksplicit kontrolflow — sekventielle trin, forgreninger, noder til menneskelig godkendelse og vedvarende kontrolpunkter, hvor arbejdsgangen kan sættes på pause og genoptages. Dette er funktionaliteten Arbejdsgange i Microsoft Agent Framework **Workflows** anvendt i udrulningsskala.

- **Brug den, når** en enkelt opgave strækker sig over flere specialiserede agenter eller kræver et godkendelsestrin undervejs.
- **Ulempe**: flere bevægelige dele; kræver observerbarhed på orkestreringsniveau.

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

## Agentens livscyklus i Microsoft Foundry

At udrulle en agent er ikke noget, man gør én gang `push`. Det er en løkke, og den ligner en softwareudgivelsescyklus, fordi det er præcis, hvad den er.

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

Hovedidéen, videreført fra [lektion 10](../10-ai-agents-production/README.md): **offlineevaluering er en port, ikke en eftertanke.** En ny agentversion udgives ikke, medmindre den klarer dine evalueringstærskler. Onlineobserverbarhed fører derefter virkelige fejl tilbage til dit offline-testsæt. Det er hele løkken.

## Strategier til skalering

Skalering af en agent er anderledes end skalering af en tilstandsløs web-API, fordi hver forespørgsel kan udløse flere dyre model- og værktøjskald. Fire teknikker håndterer det meste af belastningen.

**Tilstandsløs håndtering af forespørgsler.** Gem ikke tilstand pr. bruger i processens hukommelse. Gem samtaletråde i Foundry-trådlageret eller en hukommelsestjeneste, så enhver instans kan håndtere enhver forespørgsel. Det gør det muligt at skalere vandret — tilføj instanser uden fast sessionsbinding.

**Modelrouting.** Ikke alle forespørgsler kræver din mest avancerede (og dyreste) model. Rout enkle forespørgsler — hensigtsklassificering, korte faktuelle svar — til en lille, hurtig model, og reserver den store model til egentlig ræsonnering. Foundrys **Model Router** kan gøre det for dig, eller du kan selv implementere en letvægtsklassifikator. Du bygger DIY-versionen i laboratorieøvelsen.

**Svarcaching.** Mange supportforespørgsler ligner hinanden meget (»hvordan nulstiller jeg min adgangskode?«). Cache svar på almindelige spørgsmål, og lever dem uden overhovedet at kontakte modellen. Selv en moderat cachetræfprocent reducerer omkostninger og svartid mærkbart.

**Samtidighed og belastningskontrol.** Modeludbydere har hastighedsbegrænsninger. Begræns samtidigheden, brug nye forsøg med eksponentiel ventetid, og håndter fejl på en kontrolleret måde (et kølagt svar som »vi er på sagen« er bedre end en 500-fejl).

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

## Observerbarhed i produktion

Du kan ikke drive noget, du ikke kan se. Som beskrevet i lektion 10 udsender Microsoft Agent Framework **OpenTelemetry** sporingsdata indbygget — hvert modelkald, værktøjskald og orkestreringstrin bliver et span. I produktion eksporterer du disse spans til Microsoft Foundry (eller en anden OTel-kompatibel backend) så du kan:

- Spore en enkelt kundeklage fra start til slut på tværs af alle model- og værktøjskald.
- Overvåge p50-/p95-svartid og omkostning pr. forespørgsel over tid.
- Udløse alarmer ved pludselige stigninger i fejlraten og uregelmæssige omkostninger, før dine brugere (eller dit økonomiteam) opdager dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gør en mur af sporingsdata til spørgsmål, man kan få svar på (»bliver virksomhedskunder for ofte routet til den lille model?«).

## Omkostningsoptimering

Omkostningerne i produktionsagenter domineres af tokens. Tre greb, ordnet efter effekt:

1. **Vælg en model med passende størrelse.** En lille model, der består din evalueringsport, er næsten altid billigere end en stor model, der også består. Brug evaluering til at *bevise* at den lille model er god nok i stedet for af forsigtighed at vælge den største model.
2. **Rout efter kompleksitet.** Som ovenfor — betal kun priserne for store modeller for forespørgsler, der kræver ræsonnering med en stor model.
3. **Brug caching aggressivt.** Det billigste modelkald er det, du aldrig foretager.

Evalueringsporte og omkostningskontrol er den samme disciplin betragtet fra to vinkler: Evaluering fortæller dig *kvalitetsgulvet*, mens routing og caching holder dig så tæt på dette gulvs *omkostning* som muligt.

## Overvejelser ved virksomhedsimplementering

**Styring.** Hostede agenter arver Foundrys RBAC, indholdssikkerhed og revisionslogning. Giv hver agent en administreret identitet med færrest mulige rettigheder — skrivebeskyttet adgang til vidensbasen, afgrænset adgang til sagsstyrings-API'en og intet derudover.

**Menneskelig involvering.** Nogle handlinger er for betydningsfulde til at automatisere fuldstændigt — udstede en refundering, slette en konto, eskalere en sag til et juridisk team. Microsoft Agent Framework understøtter **kræver godkendelse** -værktøjer: Agenten foreslår handlingen, udførelsen sættes på pause, et menneske godkender eller afviser, og arbejdsgangen genoptages. Du så den grundlæggende funktion i [lektion 6](../06-building-trustworthy-agents/README.md); her udruller du den.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) lader agenten bruge eksterne værktøjer via et standardiseret grænseflade. I produktion skal du behandle hver MCP-server som en ikke-betroet grænse: fastlås serverversionen, kør den med en afgrænset identitet, valider dens output, og eksponér aldrig hemmeligheder for den. En MCP-server er en afhængighed, og afhængigheder skal opdateres med programrettelser, revideres og hastighedsbegrænses.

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

De tre diagrammer — udvikling, udrulning, runtime — viser den samme agent på tre stadier af dens levetid. Den følgende laboratorieøvelse guider dig gennem opbygningen af den.

## Praktisk laboratorieøvelse: En produktionsklar kundesupportagent

Åbn [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og gennemgå den fra ende til anden. Du sammensætter en **Contoso-kundesupportagent** med alle produktionshensyn indbygget:

1. **Værktøjskald** — slå ordrestatus op, og opret supportsager.
2. **RAG** — besvar spørgsmål om politikker fra en vidensbase (Azure AI Search med et alternativ i hukommelsen, så notesbogen kan køre uden en Search-ressource).
3. **Hukommelse** — husk kunden på tværs af samtalens ture.
4. **Modelrouting** — en kompleksitetsklassifikator ruter hver forespørgsel til en lille eller stor model.
5. **Svarcaching** — gentagne spørgsmål besvares fra cachen.
6. **Menneskelig godkendelse** — refunderinger over en tærskel sættes på pause, indtil et menneske godkender dem.
7. **Evalueringspipeline** — et lille offline-testsæt bedømmer agenten og fungerer som udgivelsesport.
8. **Observerbarhed** — OpenTelemetry-sporing omkring hver forespørgsel.

### Gennemgang

Notesbogen er organiseret, så hvert produktionshensyn udgør et selvstændigt afsnit, der kan køres. Kernen er forespørgselshåndteringen med routing og caching:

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

Evalueringsporten, der beskytter en udgivelse, ser sådan ud:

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

Læs hver linje — notesbogen holder de grundlæggende funktioner bevidst enkle, så intet er skjult bag et frameworkkald.

## Validering af en udrullet agent med smoke tests

Evalueringsporten ovenfor kører *offline* mod dit agentobjekt. Når agenten er udrullet som en hostet agent, har du brug for endnu en, endnu billigere kontrol: **svarer det udrullede slutpunkt rent faktisk?**

At en udrulning gennemføres "med succes", beviser kun, at kontrolplanet har accepteret definitionen — det beviser ikke, at agenten svarer. En manglende afhængighed, forkert modelrouting eller en udløbet forbindelse kan resultere i en grøn udrulning, der ikke returnerer noget. En **smoketest** afslører det på få sekunder ved hver udrulning uden omkostningerne ved en fuld evaluering.

Dette repository indeholder en klar-til-brug-smoketestpipeline, der bygger på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Kataloget** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) indeholder prompts og assertions for Contoso-supportagenten (faktabaserede svar om politikker, opslag af ordrer, emnerelevans og kontinuitet på tværs af flere beskeder i en tråd). Kataloger til andre lektioners agenter findes samme sted — se [`tests/README.md`](../tests/README.md).
- **Workflowet** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger på med Azure OIDC og sender hver prompt som en POST-anmodning til agentens Responses-endpoint. Jobbet fejler, hvis en assertion ikke opfyldes.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kør den fra fanen **Actions** når agenten er udrullet, og angiv dit Foundry-projekts endpoint og agentens navn. Den federerede identitet kalder endpointet uden at ændre agenten: giv den rollen **Foundry Agent Consumer** på agenten eller på projektet, hvis du vil teste flere agenter. Tænk på lagene som en pyramide: smoketests (kan nås og svarer?) køres ved hver udrulning, offlineevaluering (god nok til at blive sendt ud?) køres før promovering, og onlineevaluering (hvordan klarer den sig i praksis?) kører løbende.

## Videnstest

Test din forståelse, før du går videre til opgaven.

**1. Hvor stor en del af en produktionsagent er omtrent "modellen", og hvad består resten af?**

<details>
<summary>Svar</summary>

Modellen udgør en mindre del af systemet — ofte anslået til omkring 20 %. Resten er det operationelle skelet: hosting og versionsstyring, identitet og RBAC, eksternaliseret tilstand, fejlhåndtering, omkostningssporing, evaluering og kontroller med menneskelig indgriben. Overgangen til produktion handler mest om at bygge alt det *omkring* ræsonneringssløjfen.
</details>

**2. Hvornår ville du vælge en Hosted Agent frem for en agent, der hostes af klienten?**

<details>
<summary>Svar</summary>

Vælg en hosted agent, når du vil beholde dit eget framework og din egen ræsonneringssløjfe, mens Foundry administrerer containerhosting, endpoint, skalering, identitet og observerbarhed. Du vedligeholder stadig din kode og dine afhængigheder. Vælg en klienthostet agent, når koden skal forblive i din egen applikationsproces; vælg en promptagent, når du også vil lade Foundry stå for orkestreringen.
</details>

**3. Hvorfor skal en skalerbar agent være tilstandsløs i sin egen proceshukommelse?**

<details>
<summary>Svar</summary>

Så enhver instans kan håndtere enhver anmodning, hvilket muliggør horisontal skalering uden sticky sessions. Samtaletilstand for hver bruger eksternaliseres til et trådlager eller en hukommelsestjeneste. Hvis tilstanden lå i proceshukommelsen, ville du miste den ved genstart og ikke frit kunne fordele belastningen.
</details>

**4. Hvilket problem løser modelrouting, og hvordan hænger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Routing sender simple anmodninger til en lille, billig og hurtig model og reserverer den store model til egentlige ræsonneringsopgaver. Det styrer både svartid og omkostninger. Det hænger sammen med evaluering, fordi evaluering er det, der *beviser* at den lille model er god nok til en bestemt type anmodninger — routing uden evaluering er gætværk.
</details>

**5. Hvad er en "evalueringsport", og hvor i livscyklussen ligger den?**

<details>
<summary>Svar</summary>

En evalueringsport kører et offline-testsæt mod en ny agentversion og blokerer udrulningen, medmindre beståelsesprocenten når en tærskel. Den ligger mellem "version" og "udrulning" i livscyklussen og gør kvalitet til en forudsætning for udgivelse i stedet for noget, man først kontrollerer efter lanceringen.
</details>

**6. Hvorfor skal en MCP-server betragtes som en ikke-betroet grænse i produktion?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern afhængighed, som agenten kalder. Du bør fastlåse dens version, køre den med en begrænset identitet, validere dens output, begrænse dens kald og aldrig give den adgang til hemmeligheder — samme praksis som for enhver tredjepartsafhængighed. Dens output indgår i agentens ræsonnering, så tillid uden validering udgør en sikkerhedsrisiko.
</details>

**7. Hvilken enkelt ændring har typisk størst betydning for en produktionsagents omkostninger, og hvorfor?**

<details>
<summary>Svar</summary>

At vælge en passende modelstørrelse — brug den mindste model, der stadig består din evalueringsport. Omkostningerne domineres af tokens, og en mindre model, der opfylder kvalitetskravene, er næsten altid billigere end en større. Caching og routing sænker derefter omkostningerne yderligere, men valget af den rette grundmodel har den største umiddelbare effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarhed?**

<details>
<summary>Svar</summary>

De gør rå traces til spørgsmål om forretningen, som du kan besvare. Uden attributter har du en mur af spans; med dem kan du spørge: "bliver virksomhedskunder for ofte sendt videre til den lille model?" eller "hvilken model håndterer vores langsomste anmodninger?" Attributter gør det muligt at opdele telemetridata efter de dimensioner, der er vigtige for driften.
</details>

## Opgave

Tag supportagenten fra laboratorieøvelsen, og gør den mere robust til et bestemt scenarie: **en supportagent til abonnementsfakturering for en SaaS-virksomhed.**

Din aflevering skal:

1. **Erstatte værktøjerne** med relevante faktureringsværktøjer: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 kræver godkendelse fra et menneske).
2. **Tilføje tre RAG-dokumenter** om virksomhedens refusionspolitik, faktureringscyklus og opsigelsespolitik.
3. **Udvide evalueringssættet** til mindst otte tilfælde, herunder mindst to, der *bør* udløse godkendelse fra et menneske, og bekræfte, at evalueringsporten består eller fejler som forventet.
4. **Tilføje én omkostningsrapport**: efter at have kørt ti blandede forespørgsler gennem agenten; udskriv, hvor mange der blev sendt til den lille model, hvor mange til den store model, og hvor mange der blev leveret fra cachen.

Skrive et kort afsnit (i en Markdown-celle) der forklarer, hvilken regel for modelrouting du valgte, og hvordan du ville validere den med rigtig trafik. Der er ikke ét rigtigt svar — du vurderes på, om hensynene til produktion er sat sammen på en sammenhængende måde.

## Opsummering

I denne lektion har du flyttet en agent fra prototype til produktion med Microsoft Foundry:

- Overgangen til produktion handler mest om det **operationelle skelet** omkring modellen — hosting, identitet, tilstand, fejlhåndtering, omkostninger, kvalitet og tillid.
- Du lærte de tre **udrulningsmønstre** — klienthostede agenter, Hosted Agents og Agent Workflows — og hvornår de hver især passer.
- Du gennemgik **agentens livscyklus**, hvor offline **evaluering fungerer som en udgivelsesport** og onlineobserverbarhed fører fejl tilbage til testsættet.
- Du anvendte **strategier til skalering** — tilstandsløst design, modelrouting, caching og begrænset samtidighed — og forbandt dem med **omkostningsoptimering**.
- Du implementerede **virksomhedskontroller**: RBAC, godkendelse med menneskelig indgriben og produktionssikker MCP-integration.
- Du byggede en **produktionsklar kundesupportagent** der samler alle disse hensyn i kode, som kan køres.

Den næste lektion tager den modsatte rejse: I stedet for at skalere agenter op i skyen skal du føre dem *ned* på én udviklermaskine og køre dem udelukkende lokalt.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation til Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klar til at sende den ud?

Du har set det operationelle skelet omkring en produktionsagent: udrulningsmønstre, evalueringsporte, observerbarhed, omkostningskontroller og sikkerhedsforanstaltninger til virksomheder. Lektion 17 og 18 fortsætter kurset med lokale agenter og agentsikkerhed. Hvis du vil følge en separat, gennemgående produktionsrejse, der samler denne praksis i én agent, kan du udforske:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er tilrettelagt, så du følger den i rækkefølge med ét eksempel: en **Developer Onboarding-agent**. Den følger agenten gennem hele livscyklussen:

- **Design**, og derefter **opbygning** med Microsoft Agent Framework.
- **Evaluering** i Microsoft Foundry med den samme idé om en udgivelsesport, som du brugte i denne lektion.
- **Udrulning** som en hosted agent, så den bliver klar til produktion: styring, hukommelse, en værktøjskasse via MCP og A2A.

Kurset samler de produktionshensyn, der er dækket her, gennem én agents fulde livscyklus.

## Forrige lektion

[Opbygning af computerbrugsagenter (CUA)](../15-browser-use/README.md)

## Næste lektion

[Oprettelse af lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->