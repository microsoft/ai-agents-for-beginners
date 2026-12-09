# Udrulning af skalerbare agenter med Microsoft Foundry

![Udrulning af skalerbare agenter](../../../translated_images/da/lesson-16-thumbnail.d78cace536bc5d50.webp)

Indtil nu på kurset har du bygget agenter, der kører på din bærbare computer, i en notesbog, styret af `az login` og en håndfuld miljøvariabler. Det er præcis den rigtige måde at lære på. Det er ikke den rigtige måde at køre en agent på, som tusindvis af kunder er afhængige af kl. 3 om natten.

Denne lektion handler om afstanden mellem »det virker på min maskine« og »det virker pålideligt og til en overkommelig pris i produktion«. Vi lukker den afstand ved hjælp af **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gør det ved at bygge en rigtig kundesupportagent med værktøjer, informationssøgning, hukommelse, evaluering og overvågning.

## Introduktion

Denne lektion gennemgår:

- Forskellen mellem en **prototypeagent** og en **udrullet agent**, og hvorfor overgangen for det meste handler om alt det *omkring* modellen.
- **Udrulningsmønstre** for agenter: klienthostede, tjenestehostede (hostede agenter)og arbejdsprocesorkestrerede.
- Agentens **livscyklus** i Microsoft Foundry — opret, versionsstyr, udrul, evaluer, observer, udfas.
- **Strategier til skalering**: modelrouting, cachelagring, samtidighed og tilstandsløst design.
- **Observerbarhed** med OpenTelemetry og Foundry-sporing.
- **Omkostningsoptimering** gennem modelvalg, routing og evalueringsporte.
- **Overvejelser for virksomheder**: styring, menneskelig godkendelse og sikker kørsel af MCP-servere i produktion.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

- Vælge det rette udrulningsmønster til en given agentarbejdsbelastning.
- Udrulle en agent til Microsoft Foundry Agent Service, så den versionsstyres, administreres og kan observeres.
- Instrumentere en agent til sporing og opsætte en evalueringspipeline, der kører før hver udgivelse.
- Anvende modelrouting og cachelagring for at holde styr på svartid og omkostninger i stor skala.
- Tilføje en menneskelig godkendelsesport for handlinger med høj risiko og integrere en MCP-server på en produktionssikker måde.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- At bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Brug af værktøjer](../04-tool-use/README.md) (Lektion 4) og [agentisk RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agenthukommelse](../13-agent-memory/README.md) (Lektion 13) og [agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Observerbarhed og evaluering](../10-ai-agents-production/README.md) (Lektion 10) — denne lektion bygger direkte videre på den.

Du skal også bruge:

- Et **Azure-abonnement** og et **Microsoft Foundry-projekt** med mindst én udrullet chatmodel.
- Azure CLI **Azure CLI** logget på projektets mappe med **Foundry User** på projektet. Følg [kursets opsætnings- og logonstjek](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkerne i lageret [`requirements.txt`](../../../requirements.txt).

Én udrulning og politikdataene i hukommelsen er nok til hele notesbogen. Hvis du vil prøve to routingniveauer, skal du angive `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` som faktiske udrulningsnavne i det samme projekt. Hvis du vil bruge Azure AI Search (valgfrit), skal du angive både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet forespørgselsnøgle i `AZURE_SEARCH_API_KEY`. Det eksisterende indeks (`contoso-policies`, eller `AZURE_SEARCH_INDEX_NAME`) skal indeholde søgbar polit tekst og returnere den i et felt, der kan hentes. `content` Notesbogen forespørger i indekset; den opretter eller udfylder det ikke.

## Fra prototype til produktion: Hvad ændrer sig egentlig?

En prototypeagent og en produktionsagent deler den samme grundlæggende løkke — ræsonner, kald værktøjer, svar. Det, der ændrer sig, er alt det, der er bygget rundt om løkken. Modellen udgør måske 20 % af en produktionsagent; de øvrige 80 % er den driftsmæssige struktur.

| Hensyn | Prototype | Produktion |
| --- | --- | --- |
| **Hosting** | Kører i din notesbog | Kører som en hostet tjeneste, versionsstyret og rullet ud |
| **Identitet** | Dit `az login` token | Administreret identitet med afgrænset RBAC |
| **Tilstand** | I hukommelsen, går tabt ved genstart | Ekstern (trådlager, hukommelsestjeneste) |
| **Fejl** | Du ser fejlsporingen | Nye forsøg, reservefunktioner, dead-letter-kø, alarmer |
| **Omkostninger** | »Det koster kun et par cent« | Sporing pr. anmodning, routing, cachelagring, budgettering |
| **Kvalitet** | Du vurderer outputtet med øjemål | Evalueres automatisk før hver udgivelse |
| **Tillid** | Du godkender hver handling | Politik + menneskelig involvering ved risikable handlinger |

Husk denne tabel. Hvert afsnit nedenfor svarer til en af disse rækker.

## Udrulningsmønstre for agenter

Der er tre mønstre, du vil bruge, ofte i kombination.

Før du vælger et produktionsmiljø, kan du sammenligne [Microsoft-agenttyper på et øjeblik i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vælg en Foundry-promptagent, når model, instruktioner og værktøjer er nok, eller en hostet agent, når du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter. En promptagent med Microsoft Copilot-harness (forhåndsversion) tilføjer administreret arbejde i flere trin med filer, værktøjer og færdigheder, men Microsoft anbefaler ikke denne forhåndsversion til produktionsarbejdsbelastninger. Harness er et valg af kørselsmiljø for en promptagent, ikke en separat agenttype.

### 1. Klienthostede agenter

Agentobjektet findes i *din* applikationsproces. Din kode kalder modeludbyderen direkte; ræsonneringsløkken kører i din tjeneste. Det er sådan, alle tidligere lektioner har gjort det.

- **Brug det, når** du har brug for fuld kontrol over løkken, brugerdefineret middleware, eller når du indlejrer agenten i en eksisterende backend.
- **Kompromis**: du står selv for skalering, tilstand og robusthed.

### 2. Hostede agenter (Foundry Agent Service)

Pak din egen agentkode og dit eget framework i en container. Din kode styrer ræsonneringsløkken og orkestreringen; Foundry kører containeren og stiller slutpunkt, identitet, skalering og observerbarhed til rådighed. Det er anderledes end en promptagent, hvor Foundry også styrer orkestreringen.

- **Brug det, når** du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter med hosting administreret af Foundry.
- **Kompromis**: du vedligeholder stadig din agentlogik og dine afhængigheder, selvom Foundry administrerer hostingen.

### 3. Agentarbejdsforløb

Flere agenter (og værktøjer) sammensættes i en graf med eksplicit kontrolflow — sekventielle trin, forgreninger, menneskelige godkendelsesknudepunkter og permanente kontrolpunkter, der kan sætte forløbet på pause og genoptage det. Dette er funktionen i Microsoft Agent Framework **Workflows** anvendt i udrulningsskala.

- **Brug det, når** en enkelt opgave omfatter flere specialiserede agenter eller kræver et godkendelsestrin undervejs.
- **Kompromis**: flere bevægelige dele; kræver observerbarhed på orkestreringsniveau.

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

Udrulning af en agent er ikke en engangsforeteelse `push`. Det er en løkke, og den ligner meget en softwareudgivelsescyklus, fordi det netop er, hvad den er.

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

Hovedidéen, videreført fra [Lektion 10](../10-ai-agents-production/README.md): **offlineevaluering er en port, ikke noget, man tager sig af bagefter.** En ny agentversion udgives ikke, medmindre den består dine evalueringstærskler. Onlineobserverbarhed sender derefter fejl fra den virkelige verden tilbage til dit offline-testsæt. Det er hele løkken.

## Strategier til skalering

Skalering af en agent er anderledes end skalering af en tilstandsløs web-API, fordi hver anmodning kan udløse flere dyre model- og værktøjskald. Fire teknikker klarer det meste af arbejdet.

**Tilstandsløs håndtering af anmodninger.** Gem ikke tilstand pr. bruger i din proceshukommelse. Bevar samtaletråde i Foundrys trådlager eller en hukommelsestjeneste, så enhver instans kan håndtere enhver anmodning. Det gør horisontal skalering mulig — tilføj instanser uden fastklæbende sessioner.

**Modelrouting.** Ikke alle anmodninger kræver din mest kapable (og dyreste) model. Send enkle anmodninger — hensigtsklassificering, korte faktuelle svar — til en lille, hurtig model, og reserver den store model til egentlige ræsonneringsopgaver. Foundrys **Model Router** kan gøre det for dig, eller du kan selv implementere en enkel klassifikator. Du bygger gør-det-selv-versionen i øvelsen.

**Cachelagring af svar.** Mange supportforespørgsler er næsten ens (»hvordan nulstiller jeg min adgangskode?«). Cachelagr svar på almindelige spørgsmål, og lever dem uden overhovedet at kalde modellen. Selv en moderat cachetræfprocent reducerer omkostninger og svartid mærkbart.

**Samtidighed og backpressure.** Modeludbydere har hastighedsbegrænsninger. Begræns samtidigheden, brug nye forsøg med eksponentiel backoff, og håndter fejl på en kontrolleret måde (et kølagt »vi er i gang«-svar er bedre end en 500-fejl).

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

Du kan ikke drive noget, du ikke kan se. Som beskrevet i lektion 10 udsender Microsoft Agent Framework **OpenTelemetry** sporinger direkte — hvert modelkald, værktøjskald og orkestreringstrin bliver et span. I produktion eksporterer du disse spans til Microsoft Foundry (eller en hvilken som helst OTel-kompatibel backend) så du kan:

- Spore en enkelt kundeklage fra start til slut på tværs af alle model- og værktøjskald.
- Overvåge p50-/og p95-svartid samt omkostning pr. anmodning over tid.
- Få en alarm ved pludselige stigninger i fejlraten og uventede omkostninger, før dine brugere (eller dit økonomiteam) opdager dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gør en væg af sporinger til spørgsmål, der kan besvares (»bliver virksomhedskunder for ofte sendt til den lille model?«).

## Omkostningsoptimering

I produktionsagenter domineres omkostningerne af tokens. Tre håndtag, sorteret efter effekt:

1. **Vælg en model i passende størrelse.** En lille model, der består din evalueringsport, er næsten altid billigere end en stor model, der også består. Brug evaluering til at *bevise* at den lille model er god nok, i stedet for af forsigtighed at vælge den største model som standard.
2. **Route efter kompleksitet.** Som ovenfor — betal kun for store modeller ved anmodninger, der kræver ræsonnering på en stor model.
3. **Cachelagr effektivt.** Det billigste modelkald er det, du aldrig foretager.

Evalueringsporte og omkostningsstyring er den samme disciplin set fra to vinkler: Evaluering fortæller dig *kvalitetsniveauet*, routing og cachelagring holder dig så tæt som muligt på dette niveaus *omkostning* .

## Overvejelser ved virksomhedsudrulning

**Styring.** Hostede agenter arver Foundrys RBAC, indholdssikkerhed og revisionslogning. Giv hver agent en administreret identitet med mindst mulige privilegier — skrivebeskyttet adgang til vidensbasen, afgrænset adgang til API'et til håndtering af supportsager og intet mere.

**Menneskelig involvering.** Nogle handlinger har for store konsekvenser til at kunne automatiseres fuldstændigt — udstede en refundering, slette en konto, eskalere en sag til juridisk afdeling. Microsoft Agent Framework understøtter **kræver godkendelse** -værktøjer: Agenten foreslår handlingen, udførelsen sættes på pause, et menneske godkender eller afviser, og arbejdsforløbet genoptages. Du så den grundlæggende funktion i [Lektion 6](../06-building-trustworthy-agents/README.md); her udruller du den.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) lader din agent bruge eksterne værktøjer via en standardgrænseflade. I produktion skal du behandle hver MCP-server som en grænse, du ikke kan stole på: fastlås serverversionen, kør den med en afgrænset identitet, valider dens output, og giv den aldrig adgang til hemmeligheder. En MCP-server er en afhængighed, og afhængigheder skal opdateres med programrettelser, auditeres og hastighedsbegrænses.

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

De tre diagrammer — udvikling, udrulning, kørsel — viser den samme agent på tre stadier af dens liv. Den følgende øvelse guider dig gennem opbygningen.

## Praktisk øvelse: En produktionsklar kundesupportagent

Åbn [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og arbejd dig igennem den fra start til slut. Du sammensætter en **Contoso-kundesupportagent** med alle produktionshensyn indarbejdet:

1. **Værktøjskald** — slå ordrestatus op, og opret supportsager.
2. **RAG** — besvar spørgsmål om politikker ud fra en vidensbase (Azure AI Search, med et reservealternativ i hukommelsen, så notesbogen kan køre uden en Search-ressource).
3. **Hukommelse** — husk kunden gennem flere samtalerunder.
4. **Modelrouting** — en kompleksitetsklassifikator sender hver anmodning til en lille eller stor model.
5. **Cachelagring af svar** — gentagne spørgsmål besvares fra cachen.
6. **Menneskelig godkendelse** — refunderinger over en tærskel sættes på pause, indtil et menneske har godkendt dem.
7. **Evalueringspipeline** — et lille offline-testsæt bedømmer agenten og fungerer som udgivelsesport.
8. **Observerbarhed** — OpenTelemetry-sporing omkring hver anmodning.

### Gennemgang

Notesbogen er organiseret, så hvert produktionshensyn er et selvstændigt afsnit, der kan køres. Kernen er håndteringen af anmodninger med routing og cachelagring:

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

Læs hver linje — notesbogen holder bevidst de grundlæggende byggesten små, så intet skjules bag et frameworkkald.

## Validering af en udrullet agent med smoke tests

Evalueringsporten ovenfor kører *offline* mod dit agentobjekt. Når agenten er udrullet som en hostet agent, har du brug for endnu en, endnu billigere kontrol: **svarer det udrullede slutpunkt faktisk?**

En "vellykket" udrulning beviser kun, at kontrolplanet accepterede definitionen — det beviser ikke, at agenten svarer. En manglende afhængighed, forkert modelrouting eller en udløbet forbindelse kan resultere i en grøn udrulning, der ikke returnerer noget. En **smoketest** opdager det på få sekunder ved hver udrulning, uden omkostningerne ved en fuld evaluering.

Dette repository indeholder en klar-til-brug-smoketestpipeline bygget på GitHub-handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) indeholder prompts og assertioner for Contosos supportagent (forankrede politiksvar, opslag af en ordre, at holde sig til emnet og kontinuitet på tværs af flere ture i en tråd). Kataloger for andre lektioners agenter ligger ved siden af — se [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger ind med Azure OIDC og sender hver prompt med POST til agentens Responses-endpoint, og fejler jobbet, hvis en assertion ikke opfyldes.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kør det fra fanen **Actions**, når din agent er udrullet, og angiv dit Foundry-projekts endpoint og agentnavn. Den federerede identitet kalder endpointet uden at ændre agenten: giv den **Foundry Agent Consumer** på agenten eller på projektet, hvis du vil teste flere agenter. Tænk på lagene som en pyramide: smoketests (kan nås og svarer?) køres ved hver udrulning, offlineevaluering (god nok til at blive sendt ud?) køres før promovering, og onlineevaluering (hvordan klarer den sig i praksis?) køres løbende.

## Vidensprøve

Test din forståelse, før du går videre til opgaven.

**1. Hvor stor en del af en produktionsagent er omtrent "modellen", og hvad består resten af?**

<details>
<summary>Svar</summary>

Modellen udgør en mindre del af systemet — ofte angivet til omkring 20 %. Resten er det operationelle skelet: hosting og versionsstyring, identitet og RBAC, eksternaliseret tilstand, fejlhåndtering, omkostningssporing, evaluering og kontroller med mennesker i løkken. Overgangen til produktion handler mest om at bygge alt *omkring* ræsonneringsløkken.
</details>

**2. Hvornår ville du vælge en hostet agent frem for en klienthostet agent?**

<details>
<summary>Svar</summary>

Vælg en hostet agent, når du vil beholde dit eget framework og din egen ræsonneringsløkke, mens Foundry håndterer containerhosting, endpointet, skalering, identitet og observerbarhed. Du vedligeholder stadig din kode og dine afhængigheder. Vælg klienthosting, når koden skal forblive i din egen applikationsproces; vælg en promptagent, når du også vil have Foundry til at stå for orkestreringen.
</details>

**3. Hvorfor skal en skalerbar agent være tilstandsløs i sin egen proceshukommelse?**

<details>
<summary>Svar</summary>

Så enhver instans kan håndtere enhver anmodning, hvilket gør horisontal skalering mulig uden sticky sessions. Samtaletilstand pr. bruger eksternaliseres til et trådlager eller en hukommelsestjeneste. Hvis tilstanden lå i proceshukommelsen, ville du miste den ved genstart og ikke frit kunne fordele belastningen.
</details>

**4. Hvilket problem løser modelrouting, og hvordan hænger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Routing sender simple anmodninger til en lille, billig og hurtig model og reserverer den store model til egentlig ræsonnering, hvilket styrer både latenstid og omkostninger. Det hænger sammen med evaluering, fordi evalueringen *beviser*, at den lille model er god nok til en klasse af anmodninger — routing uden evaluering er gætværk.
</details>

**5. Hvad er en "evalueringsport", og hvor ligger den i livscyklussen?**

<details>
<summary>Svar</summary>

En evalueringsport kører et offline-testsæt mod en ny agentversion og blokerer udrulningen, medmindre beståelsesprocenten når en tærskel. Den ligger mellem "version" og "udrulning" i livscyklussen og gør kvalitet til en forudsætning for udgivelse i stedet for noget, man kontrollerer efter lanceringen.
</details>

**6. Hvorfor bør en MCP-server behandles som en grænse til en ikke-betroet part i produktion?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern afhængighed, som din agent kalder. Du bør fastlåse dens version, køre den med en afgrænset identitet, validere dens output, begrænse dens kaldshastighed og aldrig eksponere hemmeligheder for den — den samme disciplin, som du anvender på enhver tredjepartsafhængighed. Dens output indgår i agentens ræsonnering, så tillid uden validering udgør en sikkerhedsrisiko.
</details>

**7. Hvilken enkelt ændring har normalt størst indflydelse på en produktionsagents omkostninger, og hvorfor?**

<details>
<summary>Svar</summary>

At vælge den rette modelstørrelse — altså at bruge den mindste model, der stadig består din evalueringsport. Omkostningerne domineres af tokens, og en mindre model, der opfylder kvalitetskravet, er næsten altid billigere end en større. Caching og routing reducerer derefter omkostningerne yderligere, men valget af den rette grundmodel har den største umiddelbare effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarheden?**

<details>
<summary>Svar</summary>

De gør rå spor til grundlag for besvarbare forretningsspørgsmål. Uden attributter har du en mur af spans; med dem kan du spørge "bliver virksomhedskunder for ofte sendt til den lille model?" eller "hvilken model håndterer vores langsomste anmodninger?" Attributter gør det muligt at opdele telemetri efter de dimensioner, der er vigtige for din drift.
</details>

## Opgave

Tag kundesupportagenten fra øvelsen, og gør den robust til et specifikt scenarie: **en supportagent til abonnementsfakturering for en SaaS-virksomhed.**

Din aflevering skal:

1. **Erstatte værktøjerne** med faktureringsrelevante værktøjer: `get_subscription_status`, `get_invoice` og `issue_credit` (kreditter over $50 kræver menneskelig godkendelse).
2. **Tilføje tre RAG-dokumenter**, der dækker virksomhedens refusionspolitik, faktureringscyklus og opsigelsespolitik.
3. **Udvide evalueringssættet** til mindst otte tilfælde, herunder mindst to, der *bør* udløse stien for menneskelig godkendelse, og bekræfte, at evalueringsporten består eller fejler korrekt.
4. **Tilføje én omkostningsrapport**: Efter at have kørt ti blandede forespørgsler gennem agenten skal du udskrive, hvor mange der blev sendt til den lille model, hvor mange der blev sendt til den store model, og hvor mange der blev besvaret fra cachen.

Skriv et kort afsnit (i en markdown-celle), der forklarer, hvilken modelruteregel du valgte, og hvordan du ville validere den med reel trafik. Der er ikke ét rigtigt svar — vurderingen går på, om produktionshensynene er sat sammen på en sammenhængende måde.

## Opsummering

I denne lektion flyttede du en agent fra prototype til produktion med Microsoft Foundry:

- Overgangen til produktion handler mest om det **operationelle skelet** omkring modellen — hosting, identitet, tilstand, fejlhåndtering, omkostninger, kvalitet og tillid.
- Du lærte de tre **udrulningsmønstre** — klienthostede agenter, hostede agenter og Agent Workflows — og hvornår hvert mønster passer.
- Du gennemgik **agentens livscyklus**, hvor offline **evaluering fungerer som en udgivelsesport**, og online observerbarhed fører fejl tilbage til testsættet.
- Du anvendte **skaleringsstrategier** — tilstandsløst design, modelrouting, caching og begrænset samtidighed — og forbandt dem med **omkostningsoptimering**.
- Du indførte **kontroller til virksomheder**: RBAC, godkendelse med mennesker i løkken og MCP-integration, der er sikker til produktion.
- Du byggede en **produktionsklar kundesupportagent**, der samler alle disse hensyn i kode, som kan køres.

Den næste lektion følger den modsatte rejse: I stedet for at skalere agenter op i skyen flytter du dem *ned* på en enkelt udviklermaskine og kører dem udelukkende lokalt.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation til Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub-handlingen AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Forrige lektion

[Opbygning af agenter til computerbrug (CUA)](../15-browser-use/README.md)

## Næste lektion

[Oprettelse af lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->