# Distribuere skalerbare agenter med Microsoft Foundry

![Distribuere skalerbare agenter](../../../translated_images/no/lesson-16-thumbnail.d78cace536bc5d50.webp)

Så langt i kurset har du bygget agenter som kjører på den bærbare datamaskinen din, i en notatbok, drevet av `az login` og en håndfull miljøvariabler. Det er akkurat slik man bør lære. Men det er ikke slik man bør kjøre en agent som tusenvis av kunder er avhengige av klokken tre om natten.

Denne leksjonen handler om avstanden mellom «det fungerer på maskinen min» og «det fungerer pålitelig og rimelig i produksjon». Vi lukker dette gapet ved hjelp av **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gjør det ved å bygge en ekte kundestøtteagent med verktøy, gjenfinning, minne, evaluering og overvåking.

## Innledning

Denne leksjonen tar for seg:

- Forskjellen mellom en **prototypeagent** og en **distribuert agent**, og hvorfor overgangen først og fremst handler om alt *rundt* modellen.
- **Distribusjonsmønstre** for agenter: klientvertet, tjenestevertet (Hosted Agents) og arbeidsflytorkestrert.
- **Agentens livssyklus** i Microsoft Foundry — opprette, versjonere, distribuere, evaluere, observere og avvikle.
- **Skaleringsstrategier**: ruting av modeller, mellomlagring, samtidighet og tilstandsløst design.
- **Observerbarhet** med OpenTelemetry og sporing i Foundry.
- **Kostnadsoptimalisering** gjennom modellvalg, ruting og evalueringsporter.
- **Hensyn for bedrifter**: styring, menneskelig godkjenning og sikker drift av MCP-servere i produksjon.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Velge riktig distribusjonsmønster for en gitt agentarbeidsbelastning.
- Distribuere en agent til Microsoft Foundry Agent Service slik at den er versjonert, styrt og observerbar.
- Instrumentere en agent for sporing og sette opp en evalueringspipeline som kjøres før hver utgivelse.
- Bruke modellruting og mellomlagring for å holde styr på ventetid og kostnader i stor skala.
- Legge til en menneskelig godkjenningsport for handlinger med høy risiko og integrere en MCP-server på en produksjonssikker måte.

## Forutsetninger

Denne leksjonen forutsetter at du har fullført de tidligere leksjonene og er fortrolig med:

- Å bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (leksjon 14).
- [Bruk av verktøy](../04-tool-use/README.md) (leksjon 4) og [agentisk RAG](../05-agentic-rag/README.md) (leksjon 5).
- [Agentminne](../13-agent-memory/README.md) (leksjon 13) og [agentprotokoller / MCP](../11-agentic-protocols/README.md) (leksjon 11).
- [Observerbarhet og evaluering](../10-ai-agents-production/README.md) (leksjon 10) — denne leksjonen bygger direkte videre på det.

Du trenger også:

- Et **Azure-abonnement** og et **Microsoft Foundry-prosjekt** med minst én distribuert chatmodell.
- **Azure CLI** logget på prosjektets katalog, med **Foundry User** på prosjektet. Følg [kursets oppsett- og påloggingskontroller](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkene i repositoriets [`requirements.txt`](../../../requirements.txt).

Én distribusjon og policydataene i minnet er nok for hele notatboken. Hvis du vil prøve to rutingnivåer, angir du `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` som faktiske distribusjonsnavn i samme prosjekt. Hvis du vil bruke Azure AI Search som et valgfritt tillegg, angir du både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet spørringsnøkkel i `AZURE_SEARCH_API_KEY`. Den eksisterende indeksen (`contoso-policies` eller `AZURE_SEARCH_INDEX_NAME`) må inneholde søkbar policytekst og returnere den i et felt som kan hentes, `content`. Notatboken spør i indeksen; den oppretter eller fyller ikke ut indeksen.

## Fra prototype til produksjon: Hva endres egentlig?

En prototypeagent og en produksjonsagent har samme kjerneløkke — resonnere, kalle verktøy, svare. Det som endres, er alt som omgir denne løkken. Modellen utgjør kanskje 20 % av en produksjonsagent; de resterende 80 % er det operative skjelettet.

| Hensyn | Prototype | Produksjon |
| --- | --- | --- |
| **Vertstjeneste** | Kjører i notatboken din | Kjører som en vertstjeneste, versjonert og rullet ut |
| **Identitet** | `az login`-tokenet ditt | Administrert identitet med avgrenset RBAC |
| **Tilstand** | I minnet, går tapt ved omstart | Ekstern lagring (trådlagring, minnetjeneste) |
| **Feil** | Du ser sporingsinformasjonen | Ny forsøk, reservealternativer, dead-letter-kø og varsler |
| **Kostnad** | «Det koster bare noen øre» | Sporingsført per forespørsel, rutet, mellomlagret og budsjettert |
| **Kvalitet** | Du vurderer resultatet selv | Evalueres automatisk før hver utgivelse |
| **Tillit** | Du godkjenner hver handling | Policy + menneskelig kontroll for risikofylte handlinger |

Ha denne tabellen i bakhodet. Hver del nedenfor tilsvarer én av radene.

## Distribusjonsmønstre for agenter

Det finnes tre mønstre du kommer til å bruke, ofte i kombinasjon.

Før du velger et produksjonskjøremiljø, bør du sammenligne [Microsoft-agenttypene i korte trekk i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Velg en Foundry-promptagent når modell, instruksjoner og verktøy er tilstrekkelig, eller en vertet agent når du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter. En promptagent med Microsoft Copilot-harnessen (forhåndsversjon) legger til administrert flertrinnsarbeid med filer, verktøy og ferdigheter, men Microsoft anbefaler ikke denne forhåndsversjonen for produksjonsarbeidsbelastninger. Harnessen er et valg av kjøremiljø for en promptagent, ikke en separat agenttype.

### 1. Klientvertede agenter

Agentobjektet ligger inne i prosessen til *din* applikasjon. Koden din kaller modelltilbyderen direkte; resonnementsløkken kjører i tjenesten din. Dette er fremgangsmåten i alle de foregående leksjonene.

- **Bruk når** du trenger full kontroll over løkken, tilpasset mellomvare, eller bygger inn agenten i en eksisterende backend.
- **Avveining**: Du er selv ansvarlig for skalering, tilstand og robusthet.

### 2. Vertede agenter (Foundry Agent Service)

Pakk din egen agentkode og ditt eget rammeverk i en container. Koden din eier resonnementsløkken og orkestreringen; Foundry kjører containeren og tilbyr endepunkt, identitet, skalering og observerbarhet. Dette er annerledes enn en promptagent, der Foundry også eier orkestreringen.

- **Bruk når** du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter med Foundry-administrert vertstjeneste.
- **Avveining**: Du vedlikeholder fortsatt agentlogikken og avhengighetene dine, selv om Foundry administrerer vertstjenesten.

### 3. Agentarbeidsflyter

Flere agenter (og verktøy) settes sammen i en graf med eksplisitt kontrollflyt — sekvensielle trinn, forgreninger, noder for menneskelig godkjenning og varige kontrollpunkter som kan stanse og gjenoppta kjøringen. Dette er Microsoft Agent Framework-funksjonen **Workflows**, brukt i distribusjonsskala.

- **Bruk når** én oppgave omfatter flere spesialiserte agenter eller krever et godkjenningstrinn underveis.
- **Avveining**: Flere bevegelige deler; krever observerbarhet på orkestreringsnivå.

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

Å distribuere en agent er ikke en engangsoperasjon av typen `push`. Det er en løkke, og den ligner mye på en programvareutgivelsessyklus fordi det er akkurat det den er.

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

Hovedideen, videreført fra [leksjon 10](../10-ai-agents-production/README.md): **Offline-evaluering er en port, ikke noe man tar seg av i etterkant.** En ny agentversjon utgis ikke med mindre den oppfyller evalueringsgrensene dine. Observerbarhet på nett sender deretter feil fra den virkelige verden tilbake til det frakoblede testsettet ditt. Det er hele løkken.

## Skaleringsstrategier

Skalering av en agent skiller seg fra skalering av et tilstandsløst web-API, fordi hver forespørsel kan utløse flere kostbare modell- og verktøykall. Fire teknikker gjør det meste av jobben.

**Tilstandsløs håndtering av forespørsler.** Ikke lagre tilstand per bruker i prosessminnet. Lagre samtaletråder i Foundry-trådlageret eller en minnetjeneste, slik at enhver forekomst kan håndtere enhver forespørsel. Dette gjør horisontal skalering mulig — legg til forekomster uten klebrige økter.

**Modellruting.** Ikke alle forespørsler trenger den mest kapable (og dyreste) modellen din. Ruting av enkle forespørsler — intensjonsklassifisering, korte faktasvar — til en liten, rask modell gjør at du kan reservere den store modellen for reell resonnering. Foundrys **Model Router** kan gjøre dette for deg, eller du kan implementere en enkel klassifikator selv. Du bygger DIY-versjonen i laboratorieoppgaven.

**Mellomlagring av svar.** Mange støtteforespørsler ligner hverandre svært mye («hvordan tilbakestiller jeg passordet mitt?»). Mellomlagre svar på vanlige spørsmål og lever dem uten å kalle modellen i det hele tatt. Selv en moderat treffrate i mellomlageret reduserer kostnader og ventetid merkbart.

**Samtidighet og tilbakestrømningskontroll.** Modelltilbydere har hastighetsbegrensninger. Begrens samtidigheten, bruk nye forsøk med eksponentiell tilbakekobling, og håndter feil på en kontrollert måte (et køsvar som «vi jobber med saken» er bedre enn en 500-feil).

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

Du kan ikke drifte noe du ikke kan se. Som omtalt i leksjon 10 sender Microsoft Agent Framework **OpenTelemetry**-spor naturlig — hvert modellkall, verktøykall og orkestreringstrinn blir et spenn. I produksjon eksporterer du disse spennene til Microsoft Foundry (eller en hvilken som helst OTel-kompatibel backend) slik at du kan:

- Spore én enkelt kundeklage fra start til slutt gjennom hvert modell- og verktøykall.
- Følge med på p50-/p95-ventetid og kostnad per forespørsel over tid.
- Varsles om økning i feilrate og kostnadsavvik før brukerne (eller økonomiavdelingen) oppdager dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gjør at du kan stille konkrete spørsmål i stedet for å måtte lete gjennom en vegg av spor («rutes bedriftskunder for ofte til den lille modellen?»).

## Kostnadsoptimalisering

I produksjonsagenter drives kostnadene først og fremst av antall tokener. Tre virkemidler, rangert etter effekt:

1. **Velg en modell med riktig størrelse.** En liten modell som består evalueringsporten din, er nesten alltid billigere enn en stor modell som også består. Bruk evaluering til å *bevise* at den lille modellen er god nok, i stedet for å velge den største modellen av forsiktighet.
2. **Ruting etter kompleksitet.** Som nevnt ovenfor — betal for store modeller bare for forespørsler som trenger resonnering med en stor modell.
3. **Bruk mellomlagring aktivt.** Det billigste modellkallet er det du aldri foretar.

Evalueringsporter og kostnadskontroll er den samme disiplinen sett fra to vinkler: evaluering forteller deg *kvalitetsgulvet*, mens ruting og mellomlagring holder kostnaden så nær dette gulvet som mulig.

## Hensyn ved distribusjon i bedrifter

**Styring.** Vertede agenter arver Foundrys RBAC, innholdssikkerhet og revisjonslogging. Gi hver agent en administrert identitet med minst mulig tilgang — skrivebeskyttet tilgang til kunnskapsbasen, avgrenset tilgang til API-et for saksbehandling, og ikke noe mer.

**Menneskelig kontroll.** Noen handlinger er for betydningsfulle til å automatiseres fullstendig — utstede en refusjon, slette en konto eller eskalere til juridisk avdeling. Microsoft Agent Framework støtter verktøy som **krever godkjenning**: agenten foreslår handlingen, kjøringen settes på pause, et menneske godkjenner eller avviser, og arbeidsflyten fortsetter. Du så grunnfunksjonen i [leksjon 6](../06-building-trustworthy-agents/README.md); her distribuerer du den.

**MCP i produksjon.** [MCP](../11-agentic-protocols/README.md) lar agenten bruke eksterne verktøy gjennom et standardgrensesnitt. I produksjon må du behandle hver MCP-server som en ikke-klarert grense: lås serverversjonen, kjør den med en avgrenset identitet, valider utdataene, og eksponer den aldri for hemmeligheter. En MCP-server er en avhengighet, og avhengigheter må oppdateres, revideres og få hastigheten begrenset.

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

Disse tre diagrammene — utvikling, distribusjon og kjøretid — viser den samme agenten på tre stadier av livssyklusen. Laboratorieoppgaven som følger, veileder deg gjennom byggingen.

## Praktisk laboratorieoppgave: En produksjonsklar kundestøtteagent

Åpne [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og arbeid deg gjennom den fra start til slutt. Du setter sammen en **Contoso-kundestøtteagent** med alle produksjonshensynene på plass:

1. **Verktøykall** — slå opp ordrestatus og opprett kundestøttesaker.
2. **RAG** — svar på policyspørsmål fra en kunnskapsbase (Azure AI Search, med et reservealternativ i minnet slik at notatboken kjører uten en Search-ressurs).
3. **Minne** — husk kunden gjennom flere turer i samtalen.
4. **Modellruting** — en kompleksitetsklassifikator ruter hver forespørsel til en liten eller stor modell.
5. **Mellomlagring av svar** — gjentatte spørsmål besvares fra mellomlageret.
6. **Menneskelig godkjenning** — refusjoner over en terskel settes på pause til et menneske har godkjent dem.
7. **Evalueringspipeline** — et lite frakoblet testsett vurderer agenten og fungerer som en utgivelsesport.
8. **Observerbarhet** — OpenTelemetry-sporing rundt hver forespørsel.

### Gjennomgang

Notatboken er organisert slik at hvert produksjonshensyn behandles i en egen, kjørbar del. Kjernen er forespørselshåndtereren som kombinerer ruting og mellomlagring:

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

Les hver linje — notatboken holder grunnfunksjonene med vilje små, slik at ingenting er skjult bak et rammeverkskall.

## Validering av en distribuert agent med røyktester

Evalueringsporten ovenfor kjøres *frakoblet* mot agentobjektet ditt. Når agenten er distribuert som en vertet agent, trenger du én kontroll til, som er enda billigere: **svarer det distribuerte endepunktet faktisk?**

Å distribuere «vellykket» beviser bare at kontrollplanet godtok definisjonen — det beviser ikke at agenten svarer. En manglende avhengighet, feil ruting av modellen eller en utløpt tilkobling kan føre til en grønn distribusjon som ikke returnerer noe. En **røyketest** avslører dette på få sekunder ved hver distribusjon, uten kostnaden ved en full evaluering.

Dette repositoriet inneholder en ferdig røyketestpipeline bygget på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogen** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) inneholder ledetekster og påstander for Contoso-støtteagenten (policybaserte svar, oppslag av bestillinger, å holde seg til temaet og kontinuitet på tvers av flere meldinger i en tråd). Kataloger for agentene i andre leksjoner ligger ved siden av den — se [`tests/README.md`](../tests/README.md).
- **Arbeidsflyten** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger på med Azure OIDC og sender en POST-forespørsel med hver ledetekst til agentens Responses-endepunkt. Jobben mislykkes hvis en påstand ikke holder.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kjør den fra **Actions** -fanen når agenten er distribuert, og oppgi Foundry-prosjektendepunktet og agentnavnet. Den federerte identiteten kaller endepunktet uten å endre agenten: gi den rollen **Foundry Agent Consumer** for agenten, eller for prosjektet hvis du vil teste flere agenter. Tenk på lagene som en pyramide: røyktester (er den tilgjengelig og svarer?) kjøres ved hver distribusjon, offline-evaluering (er den god nok til å sendes ut?) kjøres før godkjenning, og online-evaluering (hvordan fungerer den i praksis?) kjøres kontinuerlig.

## Kunnskapstest

Test forståelsen din før du går videre til oppgaven.

**1. Omtrent hvor stor del av en produksjonsagent er «modellen», og hva består resten av?**

<details>
<summary>Svar</summary>

Modellen utgjør en mindre del av systemet — ofte anslått til rundt 20 %. Resten er det operasjonelle rammeverket: hosting og versjonering, identitet og RBAC, eksternlagret tilstand, feilhåndtering, kostnadssporing, evaluering og kontroller med menneskelig medvirkning. Å ta løsningen i produksjon handler for det meste om å bygge alt *rundt* resonneringssløyfen.
</details>

**2. Når bør du velge en Hosted Agent fremfor en agent som driftes av klienten?**

<details>
<summary>Svar</summary>

Velg en Hosted Agent når du vil beholde ditt eget rammeverk og din egen resonneringssløyfe, mens Foundry håndterer containerhosting, endepunktet, skalering, identitet og observerbarhet. Du vedlikeholder fortsatt koden og avhengighetene dine. Velg en agent som driftes av klienten når koden må bli i din egen applikasjonsprosess. Velg en promptagent når du også vil at Foundry skal håndtere orkestreringen.
</details>

**3. Hvorfor må en skalerbar agent være tilstandsløs i prosessminnet sitt?**

<details>
<summary>Svar</summary>

Da kan enhver instans håndtere enhver forespørsel, noe som gjør horisontal skalering mulig uten sesjonsbinding. Samtalestatus per bruker lagres eksternt i en trådlagring eller minnetjeneste. Hvis tilstanden lå i prosessminnet, ville du mistet den ved omstart og ikke kunnet fordele belastningen fritt.
</details>

**4. Hvilket problem løser ruting av modeller, og hvordan henger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Ruting sender enkle forespørsler til en liten, billig og rask modell, og reserverer den store modellen for reelle resonneringsoppgaver. Slik kontrolleres både forsinkelse og kostnad. Dette henger sammen med evaluering fordi evalueringen *beviser* at den lille modellen er god nok for en bestemt klasse forespørsler — ruting uten evaluering er gjetting.
</details>

**5. Hva er en «evalueringsport», og hvor i livssyklusen befinner den seg?**

<details>
<summary>Svar</summary>

En evalueringsport kjører et offline-testsett mot en ny versjon av agenten og blokkerer distribusjonen med mindre beståttandelen overskrider en terskel. Den ligger mellom «versjon» og «distribuer» i livssyklusen, slik at kvalitet blir et krav før utgivelse i stedet for noe du kontrollerer etter lansering.
</details>

**6. Hvorfor bør en MCP-server behandles som en ikke-klarert grense i produksjon?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern avhengighet som agenten kaller. Du bør låse versjonen, kjøre den med en begrenset identitet, validere resultatene, begrense forespørselsraten og aldri eksponere hemmeligheter for den — samme praksis som du bruker for alle tredjepartsavhengigheter. Resultatene påvirker agentens resonnering, så tillit uten validering utgjør en sikkerhetsrisiko.
</details>

**7. Hvilken enkeltendring har vanligvis størst innvirkning på kostnadene for en produksjonsagent, og hvorfor?**

<details>
<summary>Svar</summary>

Velg en modell med riktig størrelse — bruk den minste modellen som fortsatt består evalueringsporten. Kostnadene domineres av antall tokener, og en mindre modell som oppfyller kvalitetskravene, er nesten alltid billigere enn en større. Bufring og ruting reduserer kostnadene ytterligere, men valg av riktig grunnmodell har størst umiddelbar effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarhet?**

<details>
<summary>Svar</summary>

De gjør rå spor om til spørsmål om virksomheten som kan besvares. Uten attributter har du en vegg av spans. Med dem kan du spørre «blir bedriftskunder for ofte rutet til den lille modellen?» eller «hvilken modell håndterer de tregeste forespørslene våre?» Attributter lar deg dele opp telemetridata etter dimensjonene som er viktige for driften.
</details>

## Oppgave

Ta kundestøtteagenten fra laboratorieøvelsen og gjør den robust for et bestemt scenario: **en agent for abonnementsfakturering hos et SaaS-selskap.**

Innleveringen skal:

1. **Bytte ut verktøyene** med verktøy som er relevante for fakturering: `get_subscription_status`, `get_invoice`, og `issue_credit` (kreditter over $50 krever godkjenning fra et menneske).
2. **Legge til tre RAG-dokumenter** som dekker selskapets retningslinjer for refusjon, faktureringssyklus og kansellering.
3. **Utvide evalueringssettet** til minst åtte tilfeller, inkludert minst to som *skal* utløse godkjenningsløpet med menneskelig medvirkning, og bekrefte at evalueringsporten består eller feiler som forventet.
4. **Legge til én kostnadsrapport**: etter at du har kjørt ti ulike forespørsler gjennom agenten. Skriv ut hvor mange som ble sendt til den lille modellen, hvor mange til den store modellen, og hvor mange som ble besvart fra hurtigbufferen.

Skriv et kort avsnitt (i en Markdown-celle) som forklarer hvilken regel for modellruting du valgte, og hvordan du ville validert den med ekte trafikk. Det finnes ikke ett riktig svar — vurderingen handler om hvorvidt produksjonshensynene er koblet sammen på en gjennomtenkt måte.

## Sammendrag

I denne leksjonen tok du en agent fra prototype til produksjon med Microsoft Foundry:

- Overgangen til produksjon handler for det meste om **det operasjonelle rammeverket** rundt modellen — hosting, identitet, tilstand, feilhåndtering, kostnad, kvalitet og tillit.
- Du lærte om de tre **distribusjonsmønstrene** — klientdriftede agenter, Hosted Agents og Agent Workflows — og når hvert av dem passer.
- Du gikk gjennom **agentens livssyklus**, der offline- **evaluering fungerer som en utgivelsesport** og online-observerbarhet fører feil tilbake til testsettet.
- Du tok i bruk **skaleringsstrategier** — tilstandsløst design, ruting av modeller, bufring og begrenset samtidighet — og knyttet dem til **kostnadsoptimalisering**.
- Du la inn **kontroller for virksomhetsbruk**: RBAC, godkjenning med menneskelig medvirkning og produksjonssikker MCP-integrasjon.
- Du bygde en **produksjonsklar kundestøtteagent** som samler alle disse hensynene i kjørbar kode.

I neste leksjon går du motsatt vei: I stedet for å skalere agenter opp i skyen, tar du dem *ned* til én enkelt utviklermaskin og kjører dem helt lokalt.

## Flere ressurser

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasjon for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Forrige leksjon

[Bygge agenter som kan bruke datamaskinen (CUA)](../15-browser-use/README.md)

## Neste leksjon

[Opprette lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->