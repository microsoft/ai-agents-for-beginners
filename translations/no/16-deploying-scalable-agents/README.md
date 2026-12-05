# Distribuere skalerbare agenter med Microsoft Foundry

![Distribuere skalerbare agenter](../../../translated_images/no/lesson-16-thumbnail.d78cace536bc5d50.webp)

Frem til dette punktet i kurset har du bygget agenter som kjører på din egen bærbare datamaskin, inne i en notatbok, styrt av `az login` og en håndfull miljøvariabler. Det er akkurat den riktige måten å lære på. Det er ikke den riktige måten å kjøre en agent som tusenvis av kunder er avhengige av klokken 3 på natten.

Denne leksjonen handler om gapet mellom «det fungerer på min maskin» og «det fungerer, pålitelig og rimelig, i produksjon.» Vi lukker dette gapet ved å bruke **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og vi gjør det ved å bygge en ekte kundesupport-agent som har verktøy, henting, minne, evaluering og overvåkning.

## Introduksjon

Denne leksjonen vil dekke:

- Forskjellen mellom en **prototype-agent** og en **distribuert agent**, og hvorfor overgangen hovedsakelig handler om alt *rundt* modellen.
- **Distribusjonsmønstre** for agenter: klient-hostet, tjeneste-hostet (Hosted Agents), og arbeidsflyt-orchestrert.
- **Agentens livssyklus** på Microsoft Foundry — opprett, versjoner, distribuer, evaluer, observer, pensjoner.
- **Skaleringsstrategier**: modellruting, caching, samtidighet og statsløs design.
- **Observerbarhet** med OpenTelemetry og Foundry-tracing.
- **Kostnadsoptimalisering** gjennom modellvalg, ruting og evalueringsporter.
- **Virksomhetsvurderinger**: styring, menneskelig godkjenning, og sikker kjøring av MCP-servere i produksjon.

## Læringsmål

Etter å ha fullført denne leksjonen vil du vite hvordan du:

- Velger riktig distribusjonsmønster for en gitt agent-arbeidsmengde.
- Distribuerer en agent til Microsoft Foundry Agent Service slik at den versjoneres, styres og kan observeres.
- Instrumenterer en agent for sporing og kobler en evaluerings-pipeline som kjører før hver utgivelse.
- Anvender modellruting og caching for å holde ventetid og kostnad under kontroll i skala.
- Legger til en menneskelig godkjenningsport for høyrisiko handlinger og integrerer en MCP-server på en produksjonssikker måte.

## Forutsetninger

Denne leksjonen forutsetter at du har fullført tidligere leksjoner og er komfortabel med:

- Å bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leksjon 14).
- [Verktøybruk](../04-tool-use/README.md) (Leksjon 4) og [Agentic RAG](../05-agentic-rag/README.md) (Leksjon 5).
- [Agentminne](../13-agent-memory/README.md) (Leksjon 13) og [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Leksjon 11).
- [Observerbarhet og evaluering](../10-ai-agents-production/README.md) (Leksjon 10) — denne leksjonen bygger direkte på den.

Du vil også trenge:

- Et **Azure-abonnement** og et **Microsoft Foundry-prosjekt** med minst én distribuert chat-modell.
- **Azure CLI** autentisert (`az login`).
- Python 3.12+ og pakkene i depotet [`requirements.txt`](../../../requirements.txt).

## Fra prototype til produksjon: Hva faktisk endres

En prototype-agent og en produksjonsagent deler samme kjerneløkke — tenke, kalle verktøy, svare. Det som endres er alt rundt den løkken. Modellen er kanskje 20 % av en produksjonsagent; de andre 80 % er det operative skjelettet.

| Bekymring | Prototype | Produksjon |
| --- | --- | --- |
| **Hosting** | Kjører i notatboken din | Kjører som en hostet tjeneste, versjonert og utrullet |
| **Identitet** | Din `az login` token | Administrert identitet med scopet RBAC |
| **Tilstand** | I minnet, går tapt ved omstart | Eksternalisert (trådlagring, minnetjeneste) |
| **Feil** | Du ser tracebacken | Retry, fallback, dead-letter, varsler |
| **Kostnad** | «Det er noen få cent» | Sporet per forespørsel, rutet, cachet, budgettert |
| **Kvalitet** | Du vurderer utdataen visuelt | Evaluert automatisk før hver utgivelse |
| **Tillitt** | Du godkjenner hver handling | Policy + menneskelig i løkken for risikofylte handlinger |

Ha dette tabellen i tankene. Hver seksjon nedenfor svarer til en av disse radene.

## Agentdistribusjonsmønstre

Det er tre mønstre du vil bruke, ofte i kombinasjon.

Før du velger et produksjons-runtime, sammenlign [Microsoft agenttyper på et øyeblikk i Leksjon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Velg en Foundry prompt-agent når modell, instruksjoner og verktøy er tilstrekkelig, eller en hostet agent når du trenger ditt eget rammeverk, tilstand, mellomvare, eller multi-agent orkestrering. En prompt-agent med Microsoft Copilot-harness (forhåndsvisning) legger til administrert flertrinns fil-, verktøy- og ferdighetsarbeid, men Microsoft anbefaler ikke denne forhåndsvisningen for produksjonsarbeidsmengder. Harness er et runtime-valg for en prompt-agent, ikke en separat agenttype.

### 1. Klient-hostede agenter

Agent-objektet lever inne i *din* applikasjonsprosess. Koden din kaller modelltilbyderen direkte; tenkeløkken kjører i din tjeneste. Dette er det alle tidligere leksjoner har gjort.

- **Bruk det når** du trenger full kontroll over løkka, tilpasset mellomvare, eller du integrerer agenten inne i et eksisterende backend.
- **Avveining**: du eier skalering, tilstand og robusthet selv.

### 2. Hostede agenter (Foundry Agent Service)

Pakker din egen agentkode og rammeverk i en beholder. Koden din eier tenkeløkken og orkestrering; Foundry kjører beholderen og tilbyr endepunkt, identitet, skalering og observerbarhet. Dette er annerledes enn en prompt-agent, hvor Foundry også eier orkestreringen.

- **Bruk det når** du trenger ditt eget rammeverk, tilstand, mellomvare, eller multi-agent orkestrering med Foundry-administrert hosting.
- **Avveining**: du vedlikeholder fortsatt agentlogikk og avhengigheter selv om Foundry administrerer hosting.

### 3. Agent-arbeidsflyter

Flere agenter (og verktøy) settes sammen i en graf med eksplisitt kontrollflyt — sekvensielle steg, grenvalg, menneskelig godkjenningsnoder, og varige sjekkpunkter som kan pause og gjenoppta. Dette er Microsoft Agent Framework **Workflows**-funksjonalitet anvendt i produksjonsskala.

- **Bruk det når** en enkelt oppgave strekker seg over flere spesialiserte agenter eller krever et godkjenningssteg midt i.
- **Avveining**: flere bevegelige deler; trenger orkestreringsnivå observerbarhet.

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

## Agentens livssyklus på Microsoft Foundry

Å distribuere en agent er ikke en engangs `push`. Det er en løkke, og den ligner mye på en programvareutgivelsessyklus fordi det er akkurat det det er.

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

Hovedideen, overført fra [Leksjon 10](../10-ai-agents-production/README.md): **offline evaluering er en port, ikke en ettertanke.** En ny agentversjon sendes ikke ut med mindre den klarer dine evalueringsgrenser. Online observerbarhet mater deretter virkelige feil tilbake til ditt offline testsett. Det er hele løkka.

## Skaleringsstrategier

Å skalere en agent er annerledes enn å skalere en statsløs web-API, fordi hver forespørsel kan trigge flere kostbare modell- og verktøykall. Fire teknikker bærer mesteparten av belastningen.

**Statsløs håndtering av forespørsler.** Oppbevar ingen per-bruker tilstand i prosessminnet ditt. Persister samtaletråder i Foundry trådlagring eller en minnetjeneste slik at enhver instans kan håndtere enhver forespørsel. Dette er det som lar deg skalere horisontalt — legg til instanser, ingen sticky sessions.

**Modellruting.** Ikke alle forespørsler trenger din mest kapable (og dyreste) modell. Rute enkle forespørsler — intensjonsklassifisering, korte faktasvar — til en liten, rask modell, og reserver den store modellen for ekte resonnering. Foundrys **Model Router** kan gjøre dette for deg, eller du kan implementere en lettvektsklassifisierer selv. Du vil bygge DIY-versjonen i laben.

**Caching av svar.** Mange supportspørsmål er nesten duplikater («hvordan tilbakestiller jeg passordet mitt?»). Cache svar på vanlige spørsmål og tjen dem uten å treffe modellen i det hele tatt. Selv en beskjeden cache-hit-rate kutter kostnad og ventetid betydelig.

**Samtidighet og backpressure.** Modelltilbydere har ratelimits. Begrens samtidighet, bruk retries med eksponentiell tilbakeoff, og feile grasiøst (et kølagt «vi jobber med det»-svar er bedre enn en 500).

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

Du kan ikke drifte det du ikke kan se. Som dekket i Leksjon 10, emitterer Microsoft Agent Framework **OpenTelemetry** traces nativt — hvert modellkall, verktøysvingning og orkestreringssteg blir til en spenning. I produksjon eksporterer du disse spenningene til Microsoft Foundry (eller hvilken som helst OTel-kompatibel backend) slik at du kan:

- Spore en enkelt kundeklage fra start til slutt over hvert modell- og verktøys kall.
- Overvåke p50/p95 ventetid og kostnad per forespørsel over tid.
- Varsle om feilrateøkninger og kostnadsavvik før dine brukere (eller økonomiteamet ditt) legger merke til det.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` er det som forvandler en vegg av traces til besvarbare spørsmål («blir bedriftskunder for ofte rutet til den lille modellen?»).

## Kostnadsoptimalisering

Kostnader i produksjonsagenter domineres av tokens. Tre spaker, i rekkefølge etter innvirkning:

1. **Gi modellen riktig størrelse.** En liten modell som passerer evalueringsporten din er nesten alltid billigere enn en stor som også passerer. Bruk evaluering for å *bevise* at den lille modellen er god nok i stedet for å som standard velge den største modellen av forsiktighet.
2. **Rut etter kompleksitet.** Som over — betal stor-modellpris bare for forespørsler som trenger resonnering med stor modell.
3. **Cache aggressivt.** Det billigste modellkallet er det du aldri gjør.

Evalueringsporter og kostnadskontroll er samme disiplin sett fra to vinkler: evaluering forteller deg *kvalitetsgulvet*, ruting og caching holder deg så nær gulvets *kostnad* som mulig.

## Virksomhetsdistribusjonsvurderinger

**Styring.** Hosted Agents arver Foundrys RBAC, innholdssikkerhet og revisjonslogging. Gi hver agent en administrert identitet med minst privilegier den trenger — skrivebeskyttet tilgang til kunnskapsbasen, scoped tilgang til billett-API, ikke mer.

**Menneskelig i løkken.** Noen handlinger er for alvorlige til å automatiseres direkte — utstede refusjon, slette konto, eskalere til juridisk team. Microsoft Agent Framework støtter **godkjenning-påkrevd** verktøy: agenten foreslår handlingen, utførelse pauses, et menneske godkjenner eller avviser, og arbeidsflyten gjenopptas. Du så primitivet i [Leksjon 6](../06-building-trustworthy-agents/README.md); her distribuerer du det.

**MCP i produksjon.** [MCP](../11-agentic-protocols/README.md) lar agenten din konsumere eksterne verktøy gjennom en standard grensesnitt. I produksjon behandles hver MCP-server som en ikke-tillitssone: fest serverversjonen, kjør den med scoped identitet, valider utdata, og eksponer aldri hemmeligheter til den. En MCP-server er en avhengighet, og avhengigheter blir patch'et, revidert og rate-begrenset.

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

De tre diagrammene — utvikling, distribusjon, runtime — er samme agent i tre stadier av livet. Laben som følger tar deg gjennom å bygge den.

## Praktisk lab: En produksjonsklar kundesupport-agent

Åpne [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og gå gjennom den fra start til slutt. Du vil sette sammen en **Contoso kundesupport-agent** med alle produksjonshensyn koblet inn:

1. **Verktøysamtaler** — slå opp ordrestatus og åpne supportbilletter.
2. **RAG** — svar på policyspørsmål fra en kunnskapsbase (Azure AI Search, med en minnefallback så notatboken kjører uten en Search-ressurs).
3. **Minne** — husk kunden gjennom samtaleomganger.
4. **Modellruting** — en kompleksitetsklassifisierer ruter hver forespørsel til liten eller stor modell.
5. **Cachesvar** — gjentatte spørsmål serveres fra cache.
6. **Menneskelig godkjenning** — refusjoner over en terskel pause for menneskelig sign-off.
7. **Evalueringspipeline** — et lite offline testsett scorer agenten og fungerer som en utgivelsesport.
8. **Observerbarhet** — OpenTelemetry-sporing rundt hver forespørsel.

### Gjennomgang

Notatboken er organisert slik at hvert produksjonshensyn er en selvstendig, kjørbar seksjon. Hjertet av den er ruting-pluss-caching forespørselshåndtereren:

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

Evalueringsporten som vokter en utgivelse ser slik ut:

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

Les hver linje — notatboken holder primitivene bevisst små så ingenting skjules bak et rammeverkskall.

## Validere en distribuert agent med røyktester

Evalueringsporten ovenfor kjører *offline* mot agentobjektet ditt. Når agenten er distribuert som Hosted Agent, trenger du en sjekk til, enda billigere: **svarer det distribuerte endepunktet faktisk?**

Å distribuere «suksessfullt» beviser bare at kontrollplanet aksepterte definisjonen — det beviser ikke at agenten svarer. En manglende avhengighet, dårlig modellruting, eller en utløpt forbindelse kan gi en grønn distribusjon som ikke returnerer noe. En **røyktest** fanger dette på sekunder, ved hver distribusjon, uten kostnaden av full evaluering.

Dette depotet leverer en klar-til-bruk røyktest-pipeline bygget på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) inneholder prompts og utsagn for Contoso supportagenten (grunnlagte policy-svar, en ordreoppslag, hold deg til tema, og kontinuitet i flere runder). Kataloger for andre leksjoners agenter lever ved siden av den — se [`tests/README.md`](../tests/README.md).
- **Arbeidsflyt** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger inn med Azure OIDC og POST-er hver prompt til agentens Responses-endepunkt, og feiler jobben ved ethvert utsagn som ikke holder.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kjør den fra **Actions**-fanen når agenten din er distribuert, og oppgi ditt Foundry prosjekt-endepunkt og agentnavn. Den fødererte identiteten trenger **Azure AI User**-rollen på Foundry prosjektomfang. Tenk på lagene som en pyramide: røyktester (er den tilgjengelig og svarer?) kjøres ved hver deploy, offline evaluering (godt nok til å sende?) kjøres før promotering, og online evaluering (hvordan klarer den seg i felt?) kjøres kontinuerlig.

## Kunnskapstest

Test din forståelse før du går videre til oppgaven.

**1. Ca hvor mye av en produksjonsagent er "modellen," og hva er resten?**

<details>
<summary>Svar</summary>

Modellen er en minoritet av systemet — ofte nevnt som rundt 20 %. Resten er det operative skjelettet: hosting og versjonering, identitet og RBAC, ekstern tilstand, feilbehandling, kostnadssporing, evaluering og menneske-i-løkken-kontroller. Overgangen til produksjon handler mest om å bygge *rundt* resonnementsløkken.
</details>

**2. Når ville du valgt en Hosted Agent fremfor en klient-hostet agent?**

<details>
<summary>Svar</summary>

Velg en hosted agent når du ønsker å beholde ditt eget rammeverk og resonnementsløkke mens Foundry håndterer container-hosting, endepunkt, skalering, identitet og observabilitet. Du vedlikeholder fortsatt din kode og avhengigheter. Velg klient-hostet når koden må forbli i din egen applikasjonsprosess; velg en prompt-agent når du vil at Foundry også skal eie orkestreringen.
</details>

**3. Hvorfor må en skalerbar agent være stateless i sin egen prosessminne?**

<details>
<summary>Svar</summary>

Slik at hvilken som helst instans kan håndtere hvilken som helst forespørsel, noe som muliggjør horisontal skalering uten sticky sessions. Per-brukersamtaletilstand blir eksternalisert til en tråd-lagring eller minnetjeneste. Hvis tilstanden bodde i prosessminnet, ville du mistet den ved omstart og kunne ikke distribuere last fritt.
</details>

**4. Hvilket problem løser modellruting, og hvordan henger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Ruting sender enkle forespørsler til en liten, billig, rask modell og reserverer den store modellen for genuin resonnering, som kontrollerer både ventetid og kostnad. Det henger sammen med evaluering fordi evaluering er det som *beviser* at den lille modellen er god nok for en klasse av forespørsler — ruting uten evaluering er gjetting.
</details>

**5. Hva er en "evalueringport" og hvor i livssyklusen sitter den?**

<details>
<summary>Svar</summary>

En evalueringport kjører et offline testsett mot en ny agentversjon og blokkerer distribusjon med mindre gjennomføringsgraden klarer en terskel. Den sitter mellom "versjon" og "deploy" i livssyklusen, og gjør kvalitet til en forutsetning for utgivelse fremfor noe du sjekker etter levering.
</details>

**6. Hvorfor bør en MCP-server behandles som en uautorisert grense i produksjon?**

<details>
<summary>Svar</summary>

Fordi det er en ekstern avhengighet agenten din kaller inn i. Du bør fastlåse dens versjon, kjøre den med en avgrenset identitet, validere dens utdata, rate-limitere den, og aldri eksponere hemmeligheter for den — samme disiplin som du bruker på enhver tredjepartsavhengighet. Dens utdata flyter inn i agentens resonnering, så uvalidert tillit er en sikkerhetsrisiko.
</details>

**7. Hvilken enkelt endring har vanligvis størst påvirkning på kostnaden for en produksjonsagent, og hvorfor?**

<details>
<summary>Svar</summary>

Å dimensjonere modellen riktig — bruke den minste modellen som fortsatt passerer evalueringsporten din. Kostnaden domineres av tokens, og en mindre modell som møter kvalitetskravet er nesten alltid billigere enn en større. Caching og ruting reduserer kostnadene ytterligere, men valg av riktig basismodell har den største førsteordenseffekten.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` i observabilitet?**

<details>
<summary>Svar</summary>

De forvandler rå sporinger til svarbare forretningsspørsmål. Uten attributter har du en vegg av spans; med dem kan du spørre "blir bedriftskunder routet til den lille modellen for ofte?" eller "hvilken modell håndterer våre tregeste forespørsler?" Attributter er hvordan du skjærer telemetri etter dimensjonene som betyr noe for driften.
</details>

## Oppgave

Ta kundesupportagenten fra laben og gjør den robust for et spesifikt scenario: **en abonnementsfaktureringssupportagent for et SaaS-selskap.**

Din innlevering skal:

1. **Erstatte verktøyene** med faktureringsrelevante: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 krever menneskelig godkjenning).
2. **Legge til tre RAG-dokumenter** som dekker selskapets refusjonspolicy, faktureringssyklus og avbestillingspolicy.
3. **Utvide evalueringssettet** til minst åtte tilfeller, inkludert minst to som *bør* utløse menneskelig godkjenningsvei, og bekreft at evalueringsporten din riktig godkjenner eller feiler.
4. **Legge til én kostnadsrapport**: etter å ha kjørt ti blandede forespørsler gjennom agenten, skriv ut hvor mange gikk til den lille modellen, hvor mange til den store modellen, og hvor mange som ble servert fra cache.

Skriv et kort avsnitt (i en markdown-celle) som forklarer hvilken modellruterregel du valgte og hvordan du ville validere den med reell trafikk. Det finnes ikke ett riktig svar — du vurderes på om produksjonsbekymringene er sammenkoblet koherent.

## Sammendrag

I denne leksjonen flyttet du en agent fra prototype til produksjon med Microsoft Foundry:

- Overgangen til produksjon handler mest om **det operative skjelettet** rundt modellen — hosting, identitet, tilstand, feilbehandling, kostnad, kvalitet og tillit.
- Du lærte de tre **distribusjonsmønstrene** — klient-hostet, Hosted Agents, og Agent Workflows — og når hver passer.
- Du gjennomgikk **agentlivssyklusen**, hvor offline **evaluering fungerer som en utgivelsesport** og online observabilitet mater feil tilbake til testsettet.
- Du anvendte **skaleringsstrategier** — stateless design, modellruting, caching og begrenset samtidighet — og koblet dem til **kostnadsoptimalisering**.
- Du koblet inn **virksomhetskontroller**: RBAC, menneske-i-løkken-godkjenning, og produksjonssikker MCP-integrasjon.
- Du bygde en **produksjonsklar kundesupportagent** som binder alle disse bekymringene sammen i kjørbar kode.

Neste leksjon tar motsatt reise: istedenfor å skalere agenter opp i skyen, vil du ta dem *ned* på en enkelt utviklermaskin og kjøre dem helt lokalt.

## Tilleggsressurser

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry-dokumentasjon</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Forrige Leksjon

[Bygge Computer Use Agents (CUA)](../15-browser-use/README.md)

## Neste Leksjon

[Opprette Lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->