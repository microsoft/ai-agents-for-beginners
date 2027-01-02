# Udrulning af skalerbare agenter med Microsoft Foundry

![Udrulning af skalerbare agenter](../../../translated_images/da/lesson-16-thumbnail.d78cace536bc5d50.webp)

Indtil nu i kurset har du bygget agenter, der kører på din bærbare computer, i en notesbog og styres af `az login` og en håndfuld miljøvariabler. Det er præcis den rigtige måde at lære på. Det er ikke den rigtige måde at køre en agent på, som tusindvis af kunder er afhængige af klokken 3 om natten.

Denne lektion handler om afstanden mellem "det virker på min maskine" og "det virker pålideligt og omkostningseffektivt i produktion". Vi lukker dette gab ved hjælp af **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gør det ved at bygge en reel kundesupportagent med værktøjer, informationssøgning, hukommelse, evaluering og overvågning.

## Introduktion

Denne lektion gennemgår:

- Forskellen mellem en **prototypeagent** og en **udrullet agent**, og hvorfor overgangen hovedsageligt handler om alt det *omkring* modellen.
- **Udrulningsmønstre** for agenter: klienthostede, servicehostede (hostede agenter), og arbejdsgangsorkestrerede.
- Agentens **livscyklus** i Microsoft Foundry — opret, versionsstyr, udrul, evaluer, observer, udfas.
- **Skaleringsstrategier**: modelrouting, caching, samtidighed og tilstandsløst design.
- **Observerbarhed** med OpenTelemetry og Foundry-sporing.
- **Omkostningsoptimering** gennem modelvalg, routing og evalueringsporte.
- **Overvejelser for virksomheder**: styring, menneskelig godkendelse og sikker kørsel af MCP-servere i produktion.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Vælger det rette udrulningsmønster til en given agentarbejdsbelastning.
- Udruller en agent til Microsoft Foundry Agent Service, så den er versionsstyret, underlagt governance og observerbar.
- Instrumenterer en agent til sporing og opretter en evalueringspipeline, der køres før hver udgivelse.
- Anvender modelrouting og caching til at holde svartid og omkostninger under kontrol i stor skala.
- Tilføjer en godkendelsesport med menneskelig indgriben til handlinger med høj risiko og integrerer en MCP-server på en produktionssikker måde.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- At bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Brug af værktøjer](../04-tool-use/README.md) (Lektion 4) og [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agenthukommelse](../13-agent-memory/README.md) (Lektion 13) og [Agentprotokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Observerbarhed og evaluering](../10-ai-agents-production/README.md) (Lektion 10) — denne lektion bygger direkte videre på den.

Du skal også bruge:

- Et **Azure-abonnement** og et **Microsoft Foundry-projekt** med mindst én udrullet chatmodel.
- Azure **CLI** logget ind i projektets mappe med **Foundry User** på projektet. Følg [kursets konfiguration og kontroller af logon](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkerne i repositoriet [`requirements.txt`](../../../requirements.txt).

Én udrulning og politikdataene i hukommelsen er nok til hele notesbogen. Hvis du vil afprøve to routingniveauer, skal du angive `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` som faktiske udrulningsnavne i det samme projekt, for eksempel `gpt-6-luna` for det lille niveau og `gpt-5-mini` for det store niveau. Tjek [Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) inden du vælger. Hvis du vil bruge Azure AI Search, skal du angive både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet forespørgselsnøgle i `AZURE_SEARCH_API_KEY`. Det eksisterende indeks (`contoso-policies`, eller `AZURE_SEARCH_INDEX_NAME`) skal indeholde søgbar politiskst og returnere det i et felt, der kan hentes `content` . Notesbogen forespørger i indekset; den opretter eller udfylder det ikke.

## Fra prototype til produktion: Hvad ændrer sig egentlig?

En prototypeagent og en produktionsagent deler den samme grundlæggende løkke — ræsonner, kald værktøjer, svar. Det, der ændrer sig, er alt det, der omgiver løkken. Modellen udgør måske 20 % af en produktionsagent; de øvrige 80 % er den operationelle struktur.

| Hensyn | Prototype | Produktion |
| --- | --- | --- |
| **Hosting** | Kører i din notesbog | Kører som en hostet tjeneste, versionsstyret og rullet ud |
| **Identitet** | Dit `az login` token | Administreret identitet med afgrænset RBAC |
| **Tilstand** | I hukommelsen, går tabt ved genstart | Eksternaliseret (trådlager, hukommelsestjeneste) |
| **Fejl** | Du ser stacktracen | Gentagelser, reservefunktioner, dead-letter, alarmer |
| **Omkostninger** | "Det koster kun et par cent" | Sporing pr. forespørgsel, routing, caching, budgettering |
| **Kvalitet** | Du vurderer selv resultatet | Evalueres automatisk før hver udgivelse |
| **Tillid** | Du godkender hver handling | Politik + menneskelig kontrol af handlinger med høj risiko |

Husk denne tabel. Hvert afsnit nedenfor svarer til en af rækkerne.

## Udrulningsmønstre for agenter

Der er tre mønstre, du ofte vil bruge i kombination.

Før du vælger et produktionsruntime, kan du sammenligne [Microsofts agenttyper kort fortalt i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vælg en Foundry-promptagent, når model, instruktioner og værktøjer er tilstrækkelige, eller en hostet agent, når du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter. En promptagent med Microsoft Copilot-harnessen (forhåndsversion) tilføjer administreret arbejde i flere trin med filer, værktøjer og færdigheder, men Microsoft anbefaler ikke denne forhåndsversion til produktionsarbejdsbelastninger. Harnessen er et runtime-valg for en promptagent, ikke en separat agenttype.

### 1. Klienthostede agenter

Agentobjektet findes i *din* applikationsproces. Din kode kalder modeludbyderen direkte; ræsonneringsløkken kører i din tjeneste. Det er sådan, alle de tidligere lektioner har fungeret.

- **Brug det, når** du har brug for fuld kontrol over løkken, brugerdefineret middleware, eller når du indlejrer agenten i en eksisterende backend.
- **Ulempe**: du står selv for skalering, tilstand og robusthed.

### 2. Hostede agenter (Foundry Agent Service)

Pak din egen agentkode og dit framework i en container. Din kode styrer ræsonneringsløkken og orkestreringen; Foundry kører containeren og leverer endpoint, identitet, skalering og observerbarhed. Dette adskiller sig fra en promptagent, hvor Foundry også styrer orkestreringen.

- **Brug det, når** du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter med hosting administreret af Foundry.
- **Ulempe**: du vedligeholder stadig agentlogikken og afhængighederne, selvom Foundry administrerer hostingen.

### 3. Agentarbejdsgange

Flere agenter (og værktøjer) sammensættes til en graf med eksplicit kontrolflow — sekventielle trin, forgreninger, noder til menneskelig godkendelse og holdbare kontrolpunkter, der kan sættes på pause og genoptages. Dette er Microsoft Agent Frameworks **Workflows** funktionalitet anvendt i stor skala ved udrulning.

- **Brug det, når** en enkelt opgave omfatter flere specialiserede agenter eller kræver et godkendelsestrin undervejs.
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

Udrulning af en agent er ikke en engangsforestilling `push`. Det er en løkke, og den minder meget om en softwareudgivelsescyklus, fordi det netop er, hvad den er.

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

Hovedidéen, som er videreført fra [Lektion 10](../10-ai-agents-production/README.md): **offlineevaluering er en port, ikke noget, man tænker på bagefter.** En ny agentversion udgives ikke, medmindre den opfylder dine evalueringstærskler. Onlineobserverbarhed sender derefter fejl fra den virkelige verden tilbage til dit offline-testsæt. Det er hele løkken.

## Skaleringsstrategier

Skalering af en agent adskiller sig fra skalering af en tilstandsløs web-API, fordi hver forespørgsel kan udløse flere dyre model- og værktøjskald. Fire teknikker klarer det meste af arbejdet.

**Tilstandsløs håndtering af forespørgsler.** Gem ikke tilstand pr. bruger i processens hukommelse. Gem samtaletråde i Foundrys trådlager eller en hukommelsestjeneste, så enhver instans kan håndtere enhver forespørgsel. Det gør vandret skalering mulig — tilføj instanser uden fastlåste sessioner.

**Modelrouting.** Ikke alle forespørgsler kræver din mest avancerede (og dyreste) model. Send enkle forespørgsler — hensigtsklassificering, korte faktuelle svar — til en lille, hurtig model, og gem den store model til egentlige ræsonneringsopgaver. Foundrys **Model Router** kan gøre dette for dig, eller du kan selv implementere en enkel klassifikator. Du bygger gør-det-selv-versionen i øvelsen.

**Svarcaching.** Mange supportforespørgsler er næsten identiske ("hvordan nulstiller jeg min adgangskode?"). Cachelagr svar på almindelige spørgsmål, og lever dem uden overhovedet at kontakte modellen. Selv en beskeden cachetræfprocent reducerer omkostninger og svartid mærkbart.

**Samtidighed og belastningskontrol.** Modeludbydere har hastighedsgrænser. Begræns samtidigheden, brug gentagne forsøg med eksponentiel ventetid, og håndter fejl på en kontrolleret måde (et kølagt svar med teksten "vi er på sagen" er bedre end en 500-fejl).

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

Du kan ikke drive noget, du ikke kan se. Som gennemgået i lektion 10 udsender Microsoft Agent Framework **OpenTelemetry** spor indbygget — hvert modelkald, værktøjskald og orkestreringstrin bliver et span. I produktion eksporterer du disse spans til Microsoft Foundry (eller en anden OTel-kompatibel backend) så du kan:

- Spore en enkelt kundeklage fra start til slut på tværs af alle model- og værktøjskald.
- Følge p50-/p95-svartid og omkostninger pr. forespørgsel over tid.
- Udsende alarmer ved pludselige stigninger i fejlrate og omkostningsafvigelser, før dine brugere (eller dit økonomiteam) lægger mærke til dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gør en væg af spor til spørgsmål, der kan besvares ("bliver virksomhedskunder for ofte sendt til den lille model?").

## Omkostningsoptimering

Omkostningerne ved produktionsagenter domineres af tokens. Tre greb, rangeret efter effekt:

1. **Vælg en passende modelstørrelse.** En lille model, der består din evalueringsport, er næsten altid billigere end en stor model, der også består. Brug evaluering til at *bevise* at den lille model er god nok, i stedet for af forsigtighed at vælge den største model.
2. **Vælg rute efter kompleksitet.** Som nævnt ovenfor — betal kun prisen for en stor model for forespørgsler, der kræver ræsonnering med en stor model.
3. **Brug caching i vid udstrækning.** Det billigste modelkald er det, du aldrig foretager.

Evalueringsporte og omkostningskontrol er den samme disciplin set fra to vinkler: Evaluering fortæller dig *kvalitetsniveauet*, routing og caching holder dig så tæt på dette niveau *omkostningsmæssigt* som muligt.

## Overvejelser ved virksomhedsudrulning

**Governance.** Hostede agenter arver Foundrys RBAC, indholdssikkerhed og revisionslogning. Giv hver agent en administreret identitet med de mindst mulige rettigheder — skrivebeskyttet adgang til vidensbasen, afgrænset adgang til sagsstyrings-API'en og intet derudover.

**Menneskelig indgriben.** Nogle handlinger har for store konsekvenser til at blive automatiseret fuldstændigt — udstedelse af en refundering, sletning af en konto eller eskalering til et juridisk team. Microsoft Agent Framework understøtter værktøjer, der kræver **godkendelse** : Agenten foreslår handlingen, udførelsen sættes på pause, et menneske godkender eller afviser, og arbejdsgangen genoptages. Du så grundelementet i [Lektion 6](../06-building-trustworthy-agents/README.md); her udruller du det.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) lader din agent bruge eksterne værktøjer via et standardiseret grænseflade. I produktion skal du behandle hver MCP-server som en ikke-betroet grænse: fastlås serverversionen, kør den med en afgrænset identitet, valider dens output, og eksponér aldrig hemmeligheder for den. En MCP-server er en afhængighed, og afhængigheder skal opdateres, revideres og hastighedsbegrænses.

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

Disse tre diagrammer — udvikling, udrulning, runtime — viser den samme agent på tre stadier i dens liv. Den følgende øvelse guider dig gennem opbygningen.

## Praktisk øvelse: En produktionsklar kundesupportagent

Åbn [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og arbejd dig igennem den fra ende til anden. Du sammensætter en **Contoso-kundesupportagent** med alle produktionshensyn på plads:

1. **Værktøjskald** — slå ordrestatus op, og opret supportsager.
2. **RAG** — besvar spørgsmål om politikker ud fra en vidensbase (Azure AI Search, med et alternativ i hukommelsen, så notesbogen kan køre uden en Search-ressource).
3. **Hukommelse** — husk kunden på tværs af samtalens forskellige ture.
4. **Modelrouting** — en kompleksitetsklassifikator sender hver forespørgsel til en lille eller stor model.
5. **Svarcaching** — gentagne spørgsmål besvares fra cachen.
6. **Menneskelig godkendelse** — hver refundering sættes på pause for at afvente en beslutning, og refunderinger over en tærskel sendes til en person til godkendelse.
7. **Evalueringspipeline** — et lille offline-testsæt scorer agenten og fungerer som en udgivelsesport.
8. **Observerbarhed** — OpenTelemetry-sporing omkring hver forespørgsel.

### Gennemgang

Notesbogen er organiseret, så hvert produktionshensyn behandles i et selvstændigt afsnit, der kan køres. Kernen er håndteringen af forespørgsler med routing og caching:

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

Læs hver linje — notesbogen holder bevidst grundelementerne enkle, så intet skjules bag et frameworkkald.

## Validering af en implementeret agent med smoke tests

Evalueringsporten ovenfor kører *offline* mod dit agentobjekt. Når agenten er implementeret som en Hosted Agent, skal du bruge endnu et, endnu billigere tjek: **svarer det implementerede endpoint faktisk?**

En vellykket implementering beviser kun, at kontrolplanet accepterede definitionen — ikke, at agenten svarer. En manglende afhængighed, forkert modelrouting eller en udløbet forbindelse kan give en vellykket implementering, der ikke returnerer noget. En **smoke test** fanger det på få sekunder ved hver implementering uden udgiften til en fuld evaluering.

Dette repository indeholder en klar-til-brug-pipeline til smoke tests, der bygger på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Kataloget** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) indeholder prompter og påstande, der skal verificeres, for Contoso-supportagenten (forankrede svar på spørgsmål om politikker, opslag af ordrer, at holde sig til emnet og kontinuitet på tværs af flere samtalerunder). Kataloger for andre lektioners agenter ligger samme sted — se [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger ind med Azure OIDC og sender hver prompt med en POST-anmodning til agentens Responses-endpoint. Jobbet fejler, hvis en påstand ikke består.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kør det fra fanen **Actions** når agenten er implementeret, og angiv dit Foundry-projekts endpoint og agentnavn. Den fødererede identitet kalder endpointet uden at ændre agenten: giv den **Foundry Agent Consumer** på agenten eller på projektet, hvis du vil teste flere agenter. Tænk på lagene som en pyramide: smoke tests spørger, om agenten er (tilgængelig og svarer?) køres ved hver implementering, offlineevaluering spørger, om den er (god nok til at blive sendt ud?) køres før udrulning, og onlineevaluering spørger, (hvordan klarer den sig i praksis?) køres løbende.

## Videnstest

Test din forståelse, før du går videre til opgaven.

**1. Hvor stor en del af en produktionsagent er omtrent "modellen", og hvad består resten af?**

<details>
<summary>Svar</summary>

Modellen udgør en mindre del af systemet — ofte anslået til omkring 20 %. Resten er det operationelle skelet: hosting og versionsstyring, identitet og RBAC, eksternaliseret tilstand, fejlhåndtering, omkostningssporing, evaluering og kontroller med menneskelig involvering. Overgangen til produktion handler mest om at bygge alt det, der ligger *omkring* ræsonneringssløjfen.
</details>

**2. Hvornår vil du vælge en Hosted Agent frem for en klienthostet agent?**

<details>
<summary>Svar</summary>

Vælg en hosted agent, når du vil beholde dit eget framework og din egen ræsonneringssløjfe, mens Foundry administrerer containerhosting, endpoint, skalering, identitet og observerbarhed. Du vedligeholder stadig din kode og dine afhængigheder. Vælg klienthosting, når koden skal blive i din egen applikationsproces; vælg en promptagent, når du også vil lade Foundry stå for orkestreringen.
</details>

**3. Hvorfor skal en skalerbar agent være tilstandsløs i sin egen proceshukommelse?**

<details>
<summary>Svar</summary>

Så enhver instans kan håndtere enhver anmodning, hvilket muliggør horisontal skalering uden sticky sessions. Samtalestatus pr. bruger eksternaliseres til et trådlager eller en hukommelsestjeneste. Hvis tilstanden lå i proceshukommelsen, ville du miste den ved genstart og ikke kunne fordele belastningen frit.
</details>

**4. Hvilket problem løser modelrouting, og hvordan hænger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Routing sender enkle anmodninger til en lille, billig og hurtig model og reserverer den store model til egentlige ræsonneringsopgaver, så både latenstid og omkostninger styres. Det hænger sammen med evaluering, fordi evalueringen *beviser* at den lille model er god nok til en bestemt type anmodninger — routing uden evaluering er gætværk.
</details>

**5. Hvad er en "evalueringsport", og hvor indgår den i livscyklussen?**

<details>
<summary>Svar</summary>

En evalueringsport kører et offline-testsæt mod en ny agentversion og blokerer implementeringen, medmindre beståelsesprocenten overstiger en tærskel. Den ligger mellem "version" og "implementering" i livscyklussen og gør kvalitet til en forudsætning for udgivelse i stedet for noget, man kontrollerer efter lanceringen.
</details>

**6. Hvorfor skal en MCP-server betragtes som en grænse til et ikke-betroet miljø i produktion?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern afhængighed, som din agent kalder. Du bør fastlåse dens version, køre den med en afgrænset identitet, validere dens output, begrænse dens kald og aldrig eksponere hemmeligheder for den — samme disciplin som ved enhver tredjepartsafhængighed. Dens output indgår i agentens ræsonnering, så tillid uden validering udgør en sikkerhedsrisiko.
</details>

**7. Hvilken enkelt ændring har som regel størst indvirkning på produktionsagentens omkostninger, og hvorfor?**

<details>
<summary>Svar</summary>

At vælge en model i passende størrelse — brug den mindste model, der stadig består evalueringsporten. Omkostningerne domineres af tokens, og en mindre model, der opfylder kvalitetskravet, er næsten altid billigere end en større. Caching og routing reducerer derefter omkostningerne yderligere, men valget af den rette grundmodel har den største umiddelbare effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarheden?**

<details>
<summary>Svar</summary>

De gør rå traces til spørgsmål om forretningen, som man kan få svar på. Uden attributter har du en væg af spans; med dem kan du spørge: "Bliver virksomhedskunder for ofte sendt videre til den lille model?" eller "Hvilken model håndterer vores langsomste anmodninger?" Attributter gør det muligt at opdele telemetrien efter de dimensioner, der betyder noget for driften.
</details>

## Opgave

Tag kundesupportagenten fra øvelsen, og gør den robust til et konkret scenarie: **en supportagent til abonnementsfakturering for en SaaS-virksomhed.**

Din aflevering skal:

1. **Erstatte værktøjerne** med faktureringsrelevante værktøjer: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 kræver menneskelig godkendelse).
2. **Tilføje tre RAG-dokumenter** om virksomhedens refusionspolitik, faktureringscyklus og opsigelsespolitik.
3. **Udvide evalueringssættet** til mindst otte testtilfælde, herunder mindst to, der *skal* aktivere stien med menneskelig godkendelse, og bekræfte, at evalueringsporten består eller fejler korrekt.
4. **Tilføje én omkostningsrapport**: efter at have kørt ti blandede forespørgsler gennem agenten. Udskriv, hvor mange der gik til den lille model, hvor mange der gik til den store model, og hvor mange der blev betjent fra cachen.

Skrive et kort afsnit (i en Markdown-celle) med en forklaring på, hvilken regel for modelrouting du valgte, og hvordan du ville validere den med reel trafik. Der er ikke ét rigtigt svar — vurderingen bygger på, om hensynene til produktion er koblet sammen på en sammenhængende måde.

## Opsummering

I denne lektion tog du en agent fra prototype til produktion med Microsoft Foundry:

- Overgangen til produktion handler mest om det **operationelle skelet** omkring modellen — hosting, identitet, tilstand, fejlhåndtering, omkostninger, kvalitet og tillid.
- Du lærte de tre **implementeringsmønstre** — klienthostede agenter, Hosted Agents og Agent Workflows — og hvornår hvert mønster passer.
- Du gennemgik **agentens livscyklus, hvor offline**, evaluering fungerer som en udgivelsesport **og online observerbarhed sender fejl tilbage til testsættet.** Du anvendte
- strategier til skalering **— tilstandsløst design, modelrouting, caching og begrænset samtidighed — og forbandt dem med** omkostningsoptimering. **Du indførte**.
- virksomhedskontroller **RBAC, godkendelse med menneskelig involvering og produktionssikker MCP-integration.**: Du byggede en
- produktionsklar kundesupportagent **der samler alle disse hensyn i kode, som kan køres.** Den næste lektion tager den modsatte vej: I stedet for at skalere agenter op i skyen flytter du dem

ned *til én udviklermaskine og kører dem udelukkende lokalt.* Yderligere ressourcer

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation til Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klar til at sende den i produktion?

Du har set det operationelle skelet omkring en produktionsagent: implementeringsmønstre, evalueringsporte, observerbarhed, omkostningskontroller og virksomhedssikkerhedsforanstaltninger. Lektion 17 og 18 fortsætter kurset med lokale agenter og agentsikkerhed. Hvis du vil følge en separat, komplet rejse mod produktion, hvor denne praksis samles omkring én agent, kan du udforske:

**[Opbygning af AI-agenter fra bunden til produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er tilrettelagt, så du følger ét eksempel i rækkefølge: en **agent til onboarding af udviklere**. Den fører agenten gennem hele livscyklussen:

- **Design**, og derefter **byg** med Microsoft Agent Framework.
- **Evaluer** i Microsoft Foundry med den samme idé om en udgivelsesport, som du brugte i denne lektion.
- **Implementer** som en hostet agent, og gør den klar til produktion med styring, hukommelse, en værktøjskasse via MCP og A2A.

Kurset forbinder de produktionshensyn, der dækkes her, gennem én agents fulde livscyklus.

## Forrige lektion

[Opbygning af agenter, der kan bruge computeren (CUA)](../15-browser-use/README.md)

## Næste lektion

[Oprettelse af lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->