# Distribuere skalerbare agenter med Microsoft Foundry

![Distribuere skalerbare agenter](../../../translated_images/no/lesson-16-thumbnail.d78cace536bc5d50.webp)

Frem til nå i kurset har du laget agenter som kjører på den bærbare datamaskinen din, inne i en notatbok, styrt av `az login` og en håndfull miljøvariabler. Det er akkurat slik man bør lære. Men det er ikke slik man bør kjøre en agent som tusenvis av kunder er avhengige av kl. 03 om natten.

Denne leksjonen handler om avstanden mellom «det fungerer på maskinen min» og «det fungerer pålitelig og rimelig i produksjon». Vi tetter dette gapet ved hjelp av **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gjør det ved å bygge en ekte kundestøtteagent med verktøy, informasjonsinnhenting, minne, evaluering og overvåking.

## Introduksjon

Denne leksjonen dekker:

- Forskjellen mellom en **prototypeagent** og en **distribuert agent**, og hvorfor overgangen stort sett handler om alt *rundt* modellen.
- **Distribusjonsmønstre** for agenter: klientvertet, tjenestevertet (Hosted Agents), og arbeidsflytorkestrert.
- Agentens **livssyklus** i Microsoft Foundry – opprett, versjoner, distribuer, evaluer, observer og avvikle.
- **Skaleringsstrategier**: modellruting, hurtigbufring, samtidighet og tilstandsløs utforming.
- **Observerbarhet** med OpenTelemetry og Foundry-sporing.
- **Kostnadsoptimalisering** gjennom modellvalg, ruting og evalueringsporter.
- **Hensyn for virksomheter**: styring, menneskelig godkjenning og sikker kjøring av MCP-servere i produksjon.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Velge riktig distribusjonsmønster for en gitt agentarbeidsbelastning.
- Distribuere en agent til Microsoft Foundry Agent Service slik at den er versjonert, styrt og observerbar.
- Instrumentere en agent for sporing og sette opp en evalueringspipeline som kjøres før hver utgivelse.
- Bruke modellruting og hurtigbufring for å holde ventetid og kostnader under kontroll i stor skala.
- Legge til en menneskelig godkjenningsport for handlinger med høy risiko og integrere en MCP-server på en produksjonssikker måte.

## Forutsetninger

Denne leksjonen forutsetter at du har fullført de tidligere leksjonene og er komfortabel med:

- Å bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leksjon 14).
- [Verktøybruk](../04-tool-use/README.md) (Leksjon 4) og [agentisk RAG](../05-agentic-rag/README.md) (Leksjon 5).
- [Agentminne](../13-agent-memory/README.md) (Leksjon 13) og [agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Leksjon 11).
- [Observerbarhet og evaluering](../10-ai-agents-production/README.md) (Leksjon 10) – denne leksjonen bygger direkte videre på den.

Du trenger også:

- Et **Azure-abonnement** og et **Microsoft Foundry-prosjekt** med minst én distribuert chatmodell.
- Azure **CLI** logget på prosjektets katalog, med **Foundry User** på prosjektet. Følg [instruksjonene for oppsett og pålogging i kurset](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkene i repositoriet [`requirements.txt`](../../../requirements.txt).

Én distribusjon og policydataene i minnet er nok for hele notatboken. Hvis du vil prøve to rutingnivåer, angir du `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` til faktiske distribusjonsnavn i samme prosjekt, for eksempel `gpt-6-luna` for det lille nivået og `gpt-5-mini` for det store nivået. Sjekk [planen for utfasing av Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) før du velger. Hvis du vil bruke Azure AI Search (valgfritt), oppgir du både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet spørringsnøkkel i `AZURE_SEARCH_API_KEY`. Den eksisterende indeksen (`contoso-policies`eller `AZURE_SEARCH_INDEX_NAME`) må inneholde søkbar policytekst og returnere den i et felt som kan hentes `content` . Notatboken spør i indeksen; den oppretter eller fyller den ikke.

## Fra prototype til produksjon: Hva endrer seg egentlig?

En prototypeagent og en produksjonsagent har den samme kjernesløyfen – resonnere, kalle verktøy og svare. Det som endrer seg, er alt som omgir denne sløyfen. Modellen utgjør kanskje 20 % av en produksjonsagent; de resterende 80 % er den operative grunnstrukturen.

| Hensyn | Prototype | Produksjon |
| --- | --- | --- |
| **Drift** | Kjører i notatboken din | Kjører som en vertet tjeneste, med versjoner og trinnvis utrulling |
| **Identitet** | Din `az login` token | Administrert identitet med avgrenset RBAC |
| **Tilstand** | I minnet, går tapt ved omstart | Eksternalisert (trådlager, minnetjeneste) |
| **Feil** | Du ser sporingsinformasjonen | Nye forsøk, reservealternativer, kø for mislykkede meldinger, varsler |
| **Kostnad** | «Det koster bare noen cent» | Sporing per forespørsel, ruting, hurtigbufring og budsjettering |
| **Kvalitet** | Du vurderer resultatet med egne øyne | Evalueres automatisk før hver utgivelse |
| **Tillit** | Du godkjenner hver handling | Policy + menneskelig involvering for risikofylte handlinger |

Ha denne tabellen i mente. Hvert avsnitt nedenfor svarer til én av radene.

## Mønstre for agentdistribusjon

Det finnes tre mønstre du kommer til å bruke, ofte i kombinasjon.

Før du velger et produksjonskjøremiljø, kan du sammenligne [Microsoft-agenttyper ved første øyekast i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Velg en Foundry prompt agent når modell, instruksjoner og verktøy er tilstrekkelig, eller en hosted agent når du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter. En prompt agent med Microsoft Copilot-harnessen (forhåndsvisning) legger til administrert arbeid med filer, verktøy og ferdigheter i flere trinn, men Microsoft anbefaler ikke denne forhåndsvisningen for produksjonsarbeidsbelastninger. Harnessen er et valg av kjøremiljø for en prompt agent, ikke en egen agenttype.

### 1. Klientvertede agenter

Agentobjektet ligger inne i *din* applikasjonsprosess. Koden din kaller modelltilbyderen direkte; resonneringssløyfen kjører i tjenesten din. Dette har alle tidligere leksjoner gjort.

- **Bruk dette når** du trenger full kontroll over sløyfen, tilpasset mellomvare, eller når du bygger inn agenten i en eksisterende backend.
- **Avveining**: du har selv ansvar for skalering, tilstand og robusthet.

### 2. Vertede agenter (Foundry Agent Service)

Pakk din egen agentkode og ditt eget rammeverk i en container. Koden din styrer resonneringssløyfen og orkestreringen; Foundry kjører containeren og tilbyr endepunkt, identitet, skalering og observerbarhet. Dette skiller seg fra en prompt agent, der Foundry også styrer orkestreringen.

- **Bruk dette når** du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter med Foundry-administrert drift.
- **Avveining**: du vedlikeholder fortsatt agentlogikken og avhengighetene dine, selv om Foundry administrerer driften.

### 3. Agentarbeidsflyter

Flere agenter (og verktøy) settes sammen til en graf med eksplisitt kontrollflyt – sekvensielle trinn, forgreninger, noder for menneskelig godkjenning og varige kontrollpunkter som kan settes på pause og gjenopptas. Dette er Microsoft Agent Frameworks **Workflows** funksjonalitet brukt i distribusjonsskala.

- **Bruk dette når** én enkelt oppgave omfatter flere spesialiserte agenter eller krever et godkjenningstrinn underveis.
- **Avveining**: flere bevegelige deler; krever observerbarhet på orkestreringsnivå.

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

## Agentens livssyklus i Microsoft Foundry

Å distribuere en agent er ikke noe man gjør én gang `push`. Det er en sløyfe, og den ligner mye på en programvareutgivelsessyklus fordi det er akkurat det den er.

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

Hovedideen, videreført fra [Leksjon 10](../10-ai-agents-production/README.md): **Frakoblet evaluering er en port, ikke noe man legger til i etterkant.** En ny agentversjon lanseres ikke med mindre den oppfyller evalueringstersklene dine. Observerbarhet på nett gir deretter tilbakemeldinger om feil fra den virkelige verden til det frakoblede testsettet. Det er hele sløyfen.

## Skaleringsstrategier

Skalering av en agent skiller seg fra skalering av et tilstandsløst web-API, fordi hver forespørsel kan utløse flere kostbare modell- og verktøykall. Fire teknikker gjør det meste av arbeidet.

**Tilstandsløs håndtering av forespørsler.** Ikke lagre tilstand per bruker i prosessminnet. Lagre samtaletråder i Foundry-trådlageret eller en minnetjeneste, slik at enhver instans kan håndtere enhver forespørsel. Det er dette som gjør horisontal skalering mulig – legg til instanser uten klebrige økter.

**Modellruting.** Ikke alle forespørsler trenger den mest kapable (og dyreste) modellen. Send enkle forespørsler – intensjonsklassifisering og korte faktasvar – til en liten, rask modell, og reserver den store modellen for reell resonnering. Foundrys **Model Router** kan gjøre dette for deg, eller du kan implementere en enkel klassifikator selv. Du skal bygge den egenutviklede versjonen i øvingen.

**Bufring av svar.** Mange kundestøttespørsmål er nesten identiske («hvordan tilbakestiller jeg passordet mitt?»). Bufre svar på vanlige spørsmål og lever dem uten å kalle modellen i det hele tatt. Selv en moderat treffrate i hurtigbufferen reduserer kostnader og ventetid merkbart.

**Samtidighet og trykkavlastning.** Modelltilbydere har hastighetsbegrensninger. Sett grenser for samtidighet, bruk nye forsøk med eksponentiell ventetid mellom forsøkene, og håndter feil på en kontrollert måte (et kølagt svar av typen «vi jobber med saken» er bedre enn en 500-feil).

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

## Observerbarhet i produksjon

Du kan ikke drifte det du ikke kan se. Som omtalt i leksjon 10, sender Microsoft Agent Framework ut **OpenTelemetry** spor innebygd – hvert modellkall, verktøykall og orkestreringstrinn blir et spenn. I produksjon eksporterer du disse spennene til Microsoft Foundry (eller en hvilken som helst OTel-kompatibel backend) slik at du kan:

- Spore én kundeklage fra start til slutt på tvers av alle modell- og verktøykall.
- Følge med på p50/p95-ventetid og kostnad per forespørsel over tid.
- Varsle om økning i feilrate og unormale kostnader før brukerne dine (eller økonomiavdelingen) legger merke til det.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gjør en vegg av spor om til spørsmål du kan besvare («blir bedriftskunder for ofte sendt til den lille modellen?»).

## Kostnadsoptimalisering

Kostnadene for produksjonsagenter domineres av tokenbruk. Tre virkemidler, rangert etter effekt:

1. **Velg en modell med riktig størrelse.** En liten modell som består evalueringsporten din, er nesten alltid billigere enn en stor modell som også består. Bruk evaluering til å *bevise* at den lille modellen er god nok, i stedet for å velge den største modellen som standard av forsiktighet.
2. **Ruting etter kompleksitet.** Som nevnt ovenfor – betal for store modeller bare for forespørsler som trenger resonnering på stort modellnivå.
3. **Bufre aggressivt.** Det billigste modellkallet er det du aldri foretar.

Evalueringsporter og kostnadskontroll er samme disiplin sett fra to vinkler: Evaluering forteller deg *kvalitetsgulvet*, ruting og hurtigbufring holder deg så nær dette gulvets *kostnad* som mulig.

## Hensyn ved distribusjon i virksomheter

**Styring.** Hosted Agents arver Foundrys RBAC, innholdssikkerhet og revisjonslogging. Gi hver agent en administrert identitet med minst mulig nødvendige rettigheter – skrivebeskyttet tilgang til kunnskapsbasen, avgrenset tilgang til API-et for saksbehandling, og ikke noe mer.

**Menneskelig involvering.** Noen handlinger er for viktige til å automatiseres fullt ut – utbetaling av refusjon, sletting av en konto eller eskalering til juridisk avdeling. Microsoft Agent Framework støtter verktøy som krever **godkjenning** : agenten foreslår handlingen, utføringen settes på pause, et menneske godkjenner eller avviser, og arbeidsflyten fortsetter. Du så grunnmekanismen i [Leksjon 6](../06-building-trustworthy-agents/README.md); her distribuerer du den.

**MCP i produksjon.** [MCP](../11-agentic-protocols/README.md) lar agenten bruke eksterne verktøy gjennom et standardgrensesnitt. I produksjon må du behandle hver MCP-server som en grense du ikke kan stole på: lås serverversjonen, kjør den med en avgrenset identitet, valider resultatene, og la den aldri få tilgang til hemmeligheter. En MCP-server er en avhengighet, og avhengigheter må oppdateres, revideres og hastighetsbegrenses.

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

Disse tre diagrammene – utvikling, distribusjon og kjøretid – viser den samme agenten på tre stadier i livsløpet. Øvingen som følger, veileder deg gjennom byggingen.

## Praktisk øving: En produksjonsklar kundestøtteagent

Åpne [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og gå gjennom den fra start til slutt. Du setter sammen en **Contoso-kundestøtteagent** med alle hensyn til produksjon på plass:

1. **Verktøykall** – slå opp ordrestatus og opprett kundestøttesaker.
2. **RAG** – svar på policyspørsmål fra en kunnskapsbase (Azure AI Search, med en reserve i minnet slik at notatboken kan kjøres uten en Search-ressurs).
3. **Minne** – husk kunden gjennom samtalens ulike meldinger.
4. **Modellruting** – en kompleksitetsklassifikator sender hver forespørsel til en liten eller stor modell.
5. **Bufring av svar** – gjentatte spørsmål besvares fra hurtigbufferen.
6. **Menneskelig godkjenning** – hver refusjon settes på pause for en avgjørelse, og refusjoner over en terskel sendes til en person for godkjenning.
7. **Evalueringspipeline** – et lite frakoblet testsett evaluerer agenten og fungerer som en utgivelsesport.
8. **Observerbarhet** – OpenTelemetry-sporing rundt hver forespørsel.

### Gjennomgang

Notatboken er organisert slik at hvert hensyn til produksjon er en selvstendig, kjørbar del. Kjernen er forespørselshåndtereren som kombinerer ruting og hurtigbufring:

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

Evalueringsporten som beskytter en utgivelse, ser slik ut:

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

Les hver linje – notatboken holder grunnmekanismene bevisst enkle, slik at ingenting skjules bak et rammeverkskall.

## Validering av en distribuert agent med røykprøver

Evalueringsporten ovenfor kjører *frakoblet* mot agentobjektet ditt. Når agenten er distribuert som en Hosted Agent, trenger du én ekstra, enda rimeligere kontroll: **svarer det distribuerte endepunktet faktisk?**

At distribusjonen er «vellykket», beviser bare at kontrollplanet godtok definisjonen – det beviser ikke at agenten svarer. En manglende avhengighet, feil ruting til en modell eller en utløpt tilkobling kan føre til en grønn distribusjon som ikke returnerer noe. En **røykprøve** oppdager dette på sekunder ved hver distribusjon, uten kostnadene ved en full evaluering.

Dette repositoriet inneholder en ferdig røykprøve-pipeline basert på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogen** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) inneholder ledetekster og påstander for Contoso-støtteagenten (forankrede policy-svar, et ordresøk, å holde seg til temaet og kontinuitet i samtaletråder over flere turer). Kataloger for andre leksjoners agenter ligger ved siden av – se [`tests/README.md`](../tests/README.md).
- **Arbeidsflyten** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger på med Azure OIDC og sender hver ledetekst med en POST-forespørsel til agentens Responses-endepunkt. Jobben feiler hvis en påstand ikke består.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kjør den fra **Handlinger** -fanen når agenten er distribuert, og oppgi Foundry-prosjektendepunktet og agentnavnet. Den fødererte identiteten kaller endepunktet uten å endre agenten: gi den **Foundry Agent Consumer** på agenten, eller på prosjektet hvis du vil teste flere agenter. Tenk på lagene som en pyramide: røykprøver (er endepunktet tilgjengelig og svarer det?) kjøres ved hver distribusjon, frakoblet evaluering (er det godt nok til å sendes ut?) kjøres før utrulling, og nettbasert evaluering (hvordan fungerer det i praksis?) kjøres kontinuerlig.

## Kunnskapstest

Test hva du har forstått før du går videre til oppgaven.

**1. Omtrent hvor stor del av en produksjonsagent er «modellen», og hva utgjør resten?**

<details>
<summary>Svar</summary>

Modellen utgjør en mindre del av systemet – ofte anslått til rundt 20 %. Resten er det operasjonelle skjelettet: drift og versjonering, identitet og RBAC, ekstern lagring av tilstand, feilhåndtering, kostnadssporing, evaluering og kontroller med menneskelig medvirkning. Å sette systemet i produksjon handler først og fremst om å bygge alt *rundt* resonneringssløyfen.
</details>

**2. Når bør du velge en Hosted Agent fremfor en agent som driftes av klienten?**

<details>
<summary>Svar</summary>

Velg en driftet agent når du vil beholde ditt eget rammeverk og din egen resonneringssløyfe, mens Foundry håndterer containerdrift, endepunkt, skalering, identitet og observerbarhet. Du vedlikeholder fortsatt koden og avhengighetene dine. Velg en klientdriftet agent når koden må bli i din egen applikasjonsprosess; velg en prompt-agent når du også vil at Foundry skal håndtere orkestreringen.
</details>

**3. Hvorfor må en skalerbar agent være tilstandsløs i sitt eget prosessminne?**

<details>
<summary>Svar</summary>

Da kan enhver instans håndtere enhver forespørsel, noe som gjør horisontal skalering mulig uten sesjonsbinding. Samtaletilstanden for hver bruker lagres eksternt i et trådlager eller en minnetjeneste. Hvis tilstanden lå i prosessminnet, ville du mistet den ved omstart og ikke kunne fordele belastningen fritt.
</details>

**4. Hvilket problem løser ruting mellom modeller, og hvordan henger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Ruting sender enkle forespørsler til en liten, rimelig og rask modell, og reserverer den store modellen for oppgaver som faktisk krever resonnering. Slik kontrolleres både ventetid og kostnader. Dette henger sammen med evaluering fordi evaluering *beviser* at den lille modellen er god nok for en bestemt type forespørsler – ruting uten evaluering er gjetting.
</details>

**5. Hva er en «evalueringsport», og hvor i livssyklusen befinner den seg?**

<details>
<summary>Svar</summary>

En evalueringsport kjører et frakoblet testsett mot en ny agentversjon og blokkerer distribusjonen hvis beståttandelen ikke når en fastsatt terskel. Den ligger mellom «versjoner» og «distribuer» i livssyklusen, slik at kvalitet blir en forutsetning for utgivelse i stedet for noe du kontrollerer etter lansering.
</details>

**6. Hvorfor bør en MCP-server behandles som en grense mot en upålitelig part i produksjon?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern avhengighet som agenten din kaller. Du bør låse versjonen, kjøre den med en begrenset identitet, validere utdataene, begrense forespørselsfrekvensen og aldri eksponere hemmeligheter for den – samme praksis som for enhver tredjepartsavhengighet. Utdataene påvirker agentens resonnering, så tillit uten validering utgjør en sikkerhetsrisiko.
</details>

**7. Hvilken enkeltendring har vanligvis størst innvirkning på kostnadene for en produksjonsagent, og hvorfor?**

<details>
<summary>Svar</summary>

Å tilpasse modellstørrelsen – bruke den minste modellen som fortsatt består evalueringsporten. Kostnadene domineres av tokenbruk, og en mindre modell som oppfyller kvalitetskravet, er nesten alltid rimeligere enn en større modell. Bufring og ruting reduserer kostnadene ytterligere, men valg av riktig grunnmodell har størst umiddelbar effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarhet?**

<details>
<summary>Svar</summary>

De gjør rå spor om til spørsmål om virksomheten som kan besvares. Uten attributter ser du en vegg av spenn; med dem kan du spørre «blir bedriftskunder for ofte rutet til den lille modellen?» eller «hvilken modell håndterer de tregeste forespørslene våre?» Attributter gjør det mulig å dele opp telemetrien etter dimensjonene som er viktige for driften.
</details>

## Oppgave

Ta kundestøtteagenten fra laboratorieøvelsen og gjør den robust for et bestemt scenario: **en kundestøtteagent for abonnementsfakturering i et SaaS-selskap.**

Besvarelsen skal:

1. **Bytte ut verktøyene** med verktøy som er relevante for fakturering: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 krever godkjenning fra et menneske).
2. **Legg til tre RAG-dokumenter** som dekker selskapets retningslinjer for refusjon, faktureringssyklus og oppsigelse.
3. **Utvid evalueringssettet** til minst åtte tilfeller, inkludert minst to som *skal* utløse godkjenningsløpet med menneskelig medvirkning, og bekreft at evalueringsporten består eller feiler som forventet.
4. **Legg til én kostnadsrapport**: etter at du har kjørt ti blandede forespørsler gjennom agenten. Skriv ut hvor mange som ble sendt til den lille modellen, hvor mange til den store modellen, og hvor mange som ble besvart fra hurtigbufferen.

Skriv et kort avsnitt (i en Markdown-celle) der du forklarer hvilken regel for ruting mellom modeller du valgte, og hvordan du ville validert den med reell trafikk. Det finnes ikke ett riktig svar – vurderingen handler om hvorvidt produksjonshensynene er satt sammen på en helhetlig måte.

## Sammendrag

I denne leksjonen tok du en agent fra prototype til produksjon med Microsoft Foundry:

- Overgangen til produksjon handler først og fremst om det **operasjonelle skjelettet** rundt modellen – drift, identitet, tilstand, feilhåndtering, kostnader, kvalitet og tillit.
- Du lærte om de tre **distribusjonsmønstrene** – klientdriftede agenter, Hosted Agents og Agent Workflows – og når hvert av dem passer.
- Du gikk gjennom **agentens livssyklus**, der frakoblet **evaluering fungerer som en utgivelsesport** og nettbasert observerbarhet fører feil tilbake til testsettet.
- Du tok i bruk **skaleringsstrategier** – tilstandsløs utforming, ruting mellom modeller, bufring og begrenset samtidighet – og knyttet dem til **kostnadsoptimalisering**.
- Du innførte **virksomhetskontroller**: RBAC, godkjenning med menneskelig medvirkning og sikker MCP-integrasjon for produksjon.
- Du bygget en **produksjonsklar kundestøtteagent** som samler alle disse hensynene i kjørbar kode.

Neste leksjon tar den motsatte reisen: I stedet for å skalere agenter opp i skyen, tar du dem *ned* til én enkelt utviklermaskin og kjører dem helt lokalt.

## Flere ressurser

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasjon for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klar til å sette den i produksjon?

Du har sett det operasjonelle skjelettet rundt en produksjonsagent: distribusjonsmønstre, evalueringsporter, observerbarhet, kostnadskontroller og sikkerhetstiltak for virksomheter. Leksjon 17 og 18 fortsetter kurset med lokale agenter og agentsikkerhet. Hvis du vil følge en separat, helhetlig reise mot produksjon som samler denne praksisen i én agent, kan du utforske:

**[Bygging av AI-agenter fra grunnen av til produksjon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er utformet for å følges i rekkefølge, med ett eksempel: en **agent for introduksjon av utviklere**. Den tar agenten gjennom hele livssyklusen:

- **Utforming**, og deretter **bygging** med Microsoft Agent Framework.
- **Evaluering** i Microsoft Foundry, med samme idé om en utgivelsesport som du brukte i denne leksjonen.
- **Distribusjon** som en driftet agent, klar for produksjon: styring, minne, en verktøykasse via MCP og A2A.

Kurset knytter produksjonshensynene som er omtalt her, sammen gjennom én agents fulle livssyklus.

## Forrige leksjon

[Bygging av agenter som kan bruke datamaskiner (CUA)](../15-browser-use/README.md)

## Neste leksjon

[Oppretting av lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->