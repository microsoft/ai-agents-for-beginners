# Distribuere skalerbare agenter med Microsoft Foundry

![Distribuere skalerbare agenter](../../../translated_images/no/lesson-16-thumbnail.d78cace536bc5d50.webp)

Fram til nå i kurset har du bygget agenter som kjører på den bærbare datamaskinen din, inne i en notatbok, drevet av `az login` og en håndfull miljøvariabler. Det er akkurat slik man bør lære. Men slik bør man ikke kjøre en agent som tusenvis av kunder er avhengige av klokken tre om natten.

Denne leksjonen handler om avstanden mellom «det fungerer på maskinen min» og «det fungerer pålitelig og rimelig i produksjon». Vi tetter dette gapet ved hjelp av **Microsoft Foundry** og **Microsoft Foundry Agent Service**, og gjør det ved å bygge en ekte kundestøtteagent med verktøy, informasjonsinnhenting, minne, evaluering og overvåking.

## Introduksjon

Denne leksjonen dekker:

- Forskjellen mellom en **prototypeagent** og en **distribuert agent**, og hvorfor overgangen stort sett handler om alt *rundt* modellen.
- **Distribusjonsmønstre** for agenter: klientvertede, tjenestevertede (vertsbaserte agenter), og arbeidsflytorkestrerte.
- Agentens **livssyklus** i Microsoft Foundry – opprette, versjonere, distribuere, evaluere, observere og avvikle.
- **Strategier for skalering**: modellruting, hurtigbufring, samtidighet og tilstandsløst design.
- **Observerbarhet** med OpenTelemetry og Foundry-sporing.
- **Kostnadsoptimalisering** gjennom modellvalg, ruting og evalueringsporter.
- **Hensyn for virksomheter**: styring, menneskelig godkjenning og sikker kjøring av MCP-servere i produksjon.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Velge riktig distribusjonsmønster for en gitt agentarbeidsbelastning.
- Distribuere en agent til Microsoft Foundry Agent Service, slik at den blir versjonert, styrt og observerbar.
- Instrumentere en agent for sporing og sette opp en evalueringspipeline som kjøres før hver utgivelse.
- Bruke modellruting og hurtigbufring for å holde latenstid og kostnader under kontroll i stor skala.
- Legge til en godkjenningsport for mennesker ved handlinger med høy risiko og integrere en MCP-server på en produksjonssikker måte.

## Forutsetninger

Denne leksjonen forutsetter at du har fullført de tidligere leksjonene og er komfortabel med:

- Å bygge agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leksjon 14).
- [Bruk av verktøy](../04-tool-use/README.md) (Leksjon 4) og [agentisk RAG](../05-agentic-rag/README.md) (Leksjon 5).
- [Agentminne](../13-agent-memory/README.md) (Leksjon 13) og [agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Leksjon 11).
- [Observerbarhet og evaluering](../10-ai-agents-production/README.md) (Leksjon 10) – denne leksjonen bygger direkte videre på den.

Du trenger også:

- Et **Azure-abonnement** og et **Microsoft Foundry-prosjekt** med minst én distribuert chatmodell.
- Azure **CLI** logget på prosjektets katalog, med rollen **Foundry User** for prosjektet. Følg [instruksjonene for konfigurering av kurset og kontroller av pålogging](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ og pakkene i repositoriet [`requirements.txt`](../../../requirements.txt).

Én distribusjon og de policydataene som ligger i minnet, er nok for hele notatboken. Hvis du vil prøve to rutingnivåer, angir du `AZURE_AI_SMALL_MODEL` og `AZURE_AI_LARGE_MODEL` som faktiske distribusjonsnavn i samme prosjekt. Hvis du vil bruke Azure AI Search (valgfritt), oppgir du både `AZURE_SEARCH_SERVICE_ENDPOINT` og en skrivebeskyttet spørringsnøkkel i `AZURE_SEARCH_API_KEY`. Den eksisterende indeksen (`contoso-policies`, eller `AZURE_SEARCH_INDEX_NAME`) må inneholde søkbar policytekst og returnere den i et felt som kan hentes `content` . Notatboken spør i indeksen; den oppretter eller fyller den ikke.

## Fra prototype til produksjon: Hva endres egentlig?

En prototypeagent og en produksjonsagent deler den samme kjerneløkken – resonner, kall verktøy, svar. Det som endres, er alt som omgir denne løkken. Modellen utgjør kanskje 20 % av en produksjonsagent; de øvrige 80 % er det operative skjelettet.

| Hensyn | Prototype | Produksjon |
| --- | --- | --- |
| **Vertsdrift** | Kjører i notatboken din | Kjører som en vertsbasert tjeneste, versjonert og rullet ut |
| **Identitet** | Din `az login` token | Administrert identitet med avgrenset RBAC |
| **Tilstand** | I minnet, går tapt ved omstart | Eksternalisert (trådlager, minnetjeneste) |
| **Feil** | Du ser stack-tracen | Nye forsøk, reservealternativer, kø for feilmeldinger og varsler |
| **Kostnad** | «Det koster bare noen få cent» | Spores per forespørsel, rutes, hurtigbufres og budsjetteres |
| **Kvalitet** | Du vurderer resultatet med et raskt blikk | Evalueres automatisk før hver utgivelse |
| **Tillit** | Du godkjenner hver handling | Policy + menneskelig involvering ved risikable handlinger |

Ha denne tabellen i bakhodet. Hver del nedenfor tilsvarer én av radene.

## Mønstre for agentdistribusjon

Det finnes tre mønstre du kommer til å bruke, ofte i kombinasjon.

Før du velger et produksjonskjøremiljø, bør du sammenligne [en oversikt over Microsoft-agenttypene i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Velg en Foundry-promptagent når modell, instruksjoner og verktøy er tilstrekkelig, eller en vertsbasert agent når du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter. En promptagent med Microsoft Copilot-harnessen (forhåndsversjon) legger til administrert arbeid med filer, verktøy og ferdigheter i flere trinn, men Microsoft anbefaler ikke denne forhåndsversjonen for produksjonsarbeidsbelastninger. Harnessen er et kjøretidsvalg for en promptagent, ikke en egen agenttype.

### 1. Klientvertede agenter

Agentobjektet ligger inne i *din* applikasjonsprosess. Koden din kaller modellleverandøren direkte; resonneringsløkken kjører i tjenesten din. Slik har alle tidligere leksjoner fungert.

- **Bruk dette når** du trenger full kontroll over løkken, egendefinert mellomvare, eller når du bygger agenten inn i en eksisterende backend.
- **Avveining**: du har selv ansvaret for skalering, tilstand og robusthet.

### 2. Vertsbaserte agenter (Foundry Agent Service)

Pakk din egen agentkode og rammeverk i en container. Koden din styrer resonneringsløkken og orkestreringen; Foundry kjører containeren og tilbyr endepunkt, identitet, skalering og observerbarhet. Dette er annerledes enn en promptagent, der Foundry også styrer orkestreringen.

- **Bruk dette når** du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter med vertsdrift administrert av Foundry.
- **Avveining**: du vedlikeholder fortsatt agentlogikken og avhengighetene dine, selv om Foundry administrerer vertsdriften.

### 3. Agentarbeidsflyter

Flere agenter (og verktøy) settes sammen i en graf med eksplisitt kontrollflyt – sekvensielle trinn, forgrening, noder for menneskelig godkjenning og varige kontrollpunkter som kan settes på pause og gjenopptas. Dette er funksjonaliteten for Microsoft Agent Framework **Workflows** brukt i distribusjonsskala.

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

Å distribuere en agent er ikke noe du gjør én gang `push`. Det er en løkke, og den ligner mye på en programvareutgivelsessyklus fordi det er akkurat det den er.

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

Nøkkelideen vi tar med oss fra [Leksjon 10](../10-ai-agents-production/README.md): **er at offline-evaluering er en port, ikke noe man tar seg av i etterkant.** En ny agentversjon utgis ikke med mindre den oppfyller evalueringsgrensene dine. Observerbarhet på nett sender deretter virkelige feil tilbake til det offlinebaserte testsettet ditt. Det er hele løkken.

## Strategier for skalering

Skalering av en agent er annerledes enn skalering av et tilstandsløst web-API, fordi hver forespørsel kan utløse flere kostbare modell- og verktøykall. Fire teknikker står for det meste av arbeidet.

**Tilstandsløs håndtering av forespørsler.** Ikke lagre tilstand per bruker i prosessminnet. Lagre samtaletråder i Foundry-trådlageret eller en minnetjeneste, slik at hvilken som helst instans kan håndtere hvilken som helst forespørsel. Det er dette som gjør horisontal skalering mulig – legg til instanser uten klebrige økter.

**Modellruting.** Ikke alle forespørsler trenger den mest kapable (og dyreste) modellen din. Rute enkle forespørsler – intensjonsklassifisering, korte faktasvar – til en liten, rask modell, og reserver den store modellen for reell resonnering. Foundrys **Model Router** kan gjøre dette for deg, eller du kan implementere en enkel klassifikator selv. Du bygger gjør-det-selv-versjonen i laboratorieøvelsen.

**Hurtigbufring av svar.** Mange supportspørsmål er nesten identiske («Hvordan tilbakestiller jeg passordet mitt?»). Hurtigbufre svar på vanlige spørsmål og lever dem uten å kalle modellen i det hele tatt. Selv en moderat treffrate i hurtigbufferen reduserer kostnader og latenstid merkbart.

**Samtidighet og overbelastningskontroll.** Modellleverandører har hastighetsbegrensninger. Begrens samtidigheten, bruk nye forsøk med eksponentiell ventetid, og håndter feil på en kontrollert måte (et kølagt svar av typen «vi jobber med saken» er bedre enn en 500-feil).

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

Du kan ikke drifte noe du ikke kan se. Som omtalt i leksjon 10, genererer Microsoft Agent Framework **OpenTelemetry** sporingsdata innebygd – hvert modellkall, verktøypåkall og orkestreringstrinn blir et span. I produksjon eksporterer du disse spanene til Microsoft Foundry (eller en hvilken som helst OTel-kompatibel backend) slik at du kan:

- Spore én enkelt kundeklage fra ende til ende på tvers av alle modell- og verktøykall.
- Følge med på p50-/p95-latenstid og kostnad per forespørsel over tid.
- Varsle om økninger i feilrate og kostnadsavvik før brukerne dine (eller økonomiavdelingen) legger merke til det.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributter som `customer.tier` og `routed.model` gjør en vegg av sporingsdata om til spørsmål du kan få svar på («blir bedriftskunder for ofte rutet til den lille modellen?»).

## Kostnadsoptimalisering

I produksjonsagenter domineres kostnadene av tokener. Tre virkemidler, rangert etter effekt:

1. **Velg en modell med riktig størrelse.** En liten modell som består evalueringsporten din, er nesten alltid billigere enn en stor modell som også består. Bruk evaluering til å *bevise* at den lille modellen er god nok, i stedet for å velge den største modellen som standard av forsiktighet.
2. **Rute etter kompleksitet.** Som nevnt ovenfor – betal for store modeller bare for forespørsler som trenger resonnering på stort modellnivå.
3. **Hurtigbufre aggressivt.** Det billigste modellkallet er det du aldri gjør.

Evalueringsporter og kostnadskontroll er den samme disiplinen sett fra to vinkler: Evaluering forteller deg *kvalitetsgulvet*, mens ruting og hurtigbufring holder deg så nær dette gulvets *kostnad* som mulig.

## Hensyn ved virksomhetsdistribusjon

**Styring.** Vertsbaserte agenter arver Foundrys RBAC, innholdssikkerhet og revisjonslogging. Gi hver agent en administrert identitet med færrest mulige rettigheter – skrivebeskyttet tilgang til kunnskapsbasen, avgrenset tilgang til API-et for saksbehandling, ikke noe mer.

**Menneskelig involvering.** Noen handlinger er for viktige til å automatiseres helt – å utstede en refusjon, slette en konto eller eskalere en sak til juridisk avdeling. Microsoft Agent Framework støtter **verktøy som krever godkjenning** : agenten foreslår handlingen, utførelsen settes på pause, et menneske godkjenner eller avslår, og arbeidsflyten fortsetter. Du så den grunnleggende mekanismen i [Leksjon 6](../06-building-trustworthy-agents/README.md); her distribuerer du den.

**MCP i produksjon.** [MCP](../11-agentic-protocols/README.md) lar agenten bruke eksterne verktøy gjennom et standardgrensesnitt. I produksjon bør du behandle hver MCP-server som en upålitelig grense: lås serverversjonen, kjør den med en avgrenset identitet, valider resultatene, og eksponer aldri hemmeligheter for den. En MCP-server er en avhengighet, og avhengigheter må oppdateres, revideres og hastighetsbegrenses.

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

Disse tre diagrammene – utvikling, distribusjon og kjøretid – viser den samme agenten på tre stadier av livsløpet. Laboratorieøvelsen nedenfor tar deg gjennom byggingen.

## Praktisk laboratorieøvelse: En produksjonsklar kundestøtteagent

Åpne [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) og gå gjennom den fra start til slutt. Du setter sammen en **Contoso-kundestøtteagent** med alle produksjonshensynene på plass:

1. **Verktøykall** – slå opp ordrestatus og opprett supportsaker.
2. **RAG** – besvar spørsmål om policy fra en kunnskapsbase (Azure AI Search, med et reservealternativ i minnet slik at notatboken kjører uten en Search-ressurs).
3. **Minne** – husk kunden gjennom samtalens ulike turer.
4. **Modellruting** – en kompleksitetsklassifikator ruter hver forespørsel til en liten eller stor modell.
5. **Hurtigbufring av svar** – gjentatte spørsmål besvares fra hurtigbufferen.
6. **Menneskelig godkjenning** – refusjoner over en terskel settes på pause mens man venter på godkjenning fra et menneske.
7. **Evalueringspipeline** – et lite offlinebasert testsett måler agenten og fungerer som en utgivelsesport.
8. **Observerbarhet** – OpenTelemetry-sporing rundt hver forespørsel.

### Gjennomgang

Notatboken er organisert slik at hvert produksjonshensyn er en selvstendig, kjørbar del. Kjernen er forespørselshåndtereren som kombinerer ruting og hurtigbufring:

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

Les hver linje – notatboken holder de grunnleggende mekanismene bevisst enkle, slik at ingenting skjules bak et rammeverkskall.

## Validere en distribuert agent med røyketester

Evalueringsporten ovenfor kjører *offline* mot agentobjektet ditt. Når agenten er distribuert som en vertsbasert agent, trenger du én kontroll til som er enda rimeligere: **svarer det distribuerte endepunktet faktisk?**

En **røyketest** oppdager dette på sekunder ved hver distribusjon, uten kostnadene ved en full evaluering.

Dette repositoriet inneholder en ferdig røyketestpipeline bygget på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogen** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) inneholder ledetekster og påstander for Contoso-støtteagenten (forankrede svar basert på retningslinjer, et ordresøk, det å holde seg til temaet og kontinuitet på tvers av flere meldinger i samme tråd). Kataloger for agentene i andre leksjoner ligger ved siden av – se [`tests/README.md`](../tests/README.md).
- **Arbeidsflyten** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logger på med Azure OIDC og sender hver ledetekst til agentens Responses-endepunkt med POST, og mislykkes hvis en påstand ikke stemmer.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kjør den fra **Actions** -fanen når agenten er distribuert, og oppgi Foundry-prosjektets endepunkt og agentnavn. Den fødererte identiteten kaller endepunktet uten å endre agenten: gi den **Foundry Agent Consumer** for agenten, eller for prosjektet hvis du vil teste flere agenter. Tenk på lagene som en pyramide: røyktester (er den tilgjengelig og svarer den?) kjøres ved hver distribusjon, offline-evaluering (er den god nok til å sendes ut?) kjøres før oppgradering, og online-evaluering (hvordan fungerer den i praksis?) kjøres kontinuerlig.

## Kunnskapstest

Test hva du har lært før du går videre til oppgaven.

**1. Omtrent hvor stor del av en produksjonsagent er «modellen», og hva består resten av?**

<details>
<summary>Svar</summary>

Modellen er en mindre del av systemet – det anslås ofte at den utgjør rundt 20 %. Resten er det operative skjelettet: vertstjeneste og versjonering, identitet og RBAC, eksternalisert tilstand, feilhåndtering, kostnadssporing, evaluering og kontroller med menneskelig involvering. Å sette noe i produksjon handler for det meste om å bygge alt *rundt* resonneringssløyfen.
</details>

**2. Når ville du valgt en Hosted Agent fremfor en agent som driftes av klienten?**

<details>
<summary>Svar</summary>

Velg en Hosted Agent når du vil beholde ditt eget rammeverk og din egen resonneringssløyfe, mens Foundry håndterer containerdrift, endepunkt, skalering, identitet og observerbarhet. Du vedlikeholder fortsatt koden og avhengighetene dine. Velg klientdrift når koden må bli værende i din egen applikasjonsprosess, og velg en promptagent når du også vil at Foundry skal håndtere orkestreringen.
</details>

**3. Hvorfor må en skalerbar agent være tilstandsløs i prosessminnet sitt?**

<details>
<summary>Svar</summary>

Da kan enhver instans håndtere enhver forespørsel, noe som muliggjør horisontal skalering uten sesjonsbinding. Samtalestatus for hver bruker eksternaliseres til et trådlager eller en minnetjeneste. Hvis tilstanden lå i prosessminnet, ville du mistet den ved omstart og ikke kunnet fordele belastningen fritt.
</details>

**4. Hvilket problem løser ruting av modeller, og hvordan henger det sammen med evaluering?**

<details>
<summary>Svar</summary>

Ruting sender enkle forespørsler til en liten, rimelig og rask modell, og reserverer den store modellen for reelle resonneringsoppgaver. Slik kontrolleres både ventetid og kostnad. Dette henger sammen med evaluering fordi det er evalueringen som *viser* at den lille modellen er god nok for en bestemt type forespørsler – ruting uten evaluering er gjetting.
</details>

**5. Hva er en «evalueringsport», og hvor i livssyklusen befinner den seg?**

<details>
<summary>Svar</summary>

En evalueringsport kjører et offline-testsett mot en ny agentversjon og blokkerer distribusjonen med mindre beståttandelen når en terskel. Den ligger mellom «versjon» og «distribuer» i livssyklusen, slik at kvalitet blir en forutsetning for lansering i stedet for noe du kontrollerer etterpå.
</details>

**6. Hvorfor bør en MCP-server behandles som en ikke-betrodd grense i produksjon?**

<details>
<summary>Svar</summary>

Fordi den er en ekstern avhengighet som agenten din kaller. Du bør låse versjonen, kjøre den med en begrenset identitet, validere utdataene, begrense forespørselsfrekvensen og aldri eksponere hemmeligheter for den – samme praksis som du bruker for enhver tredjepartsavhengighet. Utdataene brukes i agentens resonnering, så tillit uten validering utgjør en sikkerhetsrisiko.
</details>

**7. Hvilken enkeltendring har vanligvis størst innvirkning på kostnadene for en produksjonsagent, og hvorfor?**

<details>
<summary>Svar</summary>

Å velge en modell med riktig størrelse – bruk den minste modellen som fortsatt består evalueringsporten. Kostnadene domineres av tokenbruk, og en mindre modell som oppfyller kvalitetskravene er nesten alltid rimeligere enn en større. Hurtigbufring og ruting reduserer kostnadene ytterligere, men valget av riktig grunnmodell har størst direkte effekt.
</details>

**8. Hvilken rolle spiller span-attributter som `customer.tier` og `routed.model` for observerbarhet?**

<details>
<summary>Svar</summary>

De gjør rå spor om til spørsmål om virksomheten som kan besvares. Uten attributter har du en vegg av spann; med dem kan du spørre «blir bedriftskunder for ofte rutet til den lille modellen?» eller «hvilken modell håndterer de tregeste forespørslene våre?». Attributter gjør det mulig å dele opp telemetrien etter dimensjonene som er viktige for driften.
</details>

## Oppgave

Ta kundestøtteagenten fra laboratorieøvelsen og gjør den mer robust for et bestemt scenario: **en kundestøtteagent for abonnementsfakturering hos et SaaS-selskap.**

Innleveringen skal:

1. **Bytte ut verktøyene** med verktøy som er relevante for fakturering: `get_subscription_status`, `get_invoice`og `issue_credit` (kreditter over $50 krever godkjenning fra et menneske).
2. **Legge til tre RAG-dokumenter** som dekker selskapets refusjonspolicy, faktureringssyklus og avbestillingspolicy.
3. **Utvide evalueringssettet** til minst åtte tilfeller, inkludert minst to som *skal* utløse godkjenningsløpet med menneskelig involvering, og bekrefte at evalueringsporten består eller feiler som forventet.
4. **Legge til én kostnadsrapport**: som etter ti blandede spørringer gjennom agenten viser hvor mange som gikk til den lille modellen, hvor mange som gikk til den store modellen, og hvor mange som ble besvart fra hurtigbufferen.

Skrive et kort avsnitt (i en Markdown-celle) som forklarer hvilken regel for modellruting du valgte, og hvordan du ville validert den med reell trafikk. Det finnes ikke ett riktig svar – vurderingen handler om hvorvidt produksjonshensynene er koblet sammen på en helhetlig måte.

## Oppsummering

I denne leksjonen tok du en agent fra prototype til produksjon med Microsoft Foundry:

- Overgangen til produksjon handler for det meste om det **operative skjelettet** rundt modellen – vertstjeneste, identitet, tilstand, feilhåndtering, kostnader, kvalitet og tillit.
- Du lærte om de tre **distribusjonsmønstrene** – klientdrift, Hosted Agents og Agent Workflows – og når hvert av dem passer.
- Du gikk gjennom **agentens livssyklus**, der offline- **evaluering fungerer som en lanseringsport** og observerbarhet på nett sender feil tilbake til testsettet.
- Du tok i bruk **skaleringsstrategier** – tilstandsløs utforming, modellruting, hurtigbufring og begrenset samtidighet – og knyttet dem til **kostnadsoptimalisering**.
- Du la inn **kontroller for virksomheter**: RBAC, godkjenning med menneskelig involvering og trygg MCP-integrering for produksjon.
- Du bygget en **produksjonsklar kundestøtteagent** som samler alle disse hensynene i kjørbar kode.

Neste leksjon tar den motsatte reisen: I stedet for å skalere agenter opp i skyen, skal du flytte dem *ned* til én enkelt utviklermaskin og kjøre dem helt lokalt.

## Flere ressurser

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry-dokumentasjon</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Klar til lansering?

Du har sett det operative skjelettet rundt en produksjonsagent: distribusjonsmønstre, evalueringsporter, observerbarhet, kostnadskontroller og sikkerhetstiltak for virksomheter. Leksjon 17 og 18 fortsetter kurset med lokale agenter og agentsikkerhet. Hvis du vil følge en separat, helhetlig reise til produksjon der denne praksisen samles rundt én agent, kan du utforske:

**[Bygg AI-agenter fra grunnen av til produksjon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er laget for å følges i rekkefølge, med ett eksempel: en **agent for introduksjon av utviklere**. Den tar agenten gjennom hele livssyklusen:

- **Utforming**, og deretter **bygging** med Microsoft Agent Framework.
- **Evaluering** i Microsoft Foundry, med den samme ideen om en lanseringsport som du brukte i denne leksjonen.
- **Distribuering** som en vertet agent, og klargjøring for produksjon: styring, minne, en verktøykasse via MCP og A2A.

Kurset knytter sammen produksjonshensynene som er gjennomgått her, ved å følge én agent gjennom hele livssyklusen.

## Forrige leksjon

[Bygging av agenter som bruker datamaskinen (CUA)](../15-browser-use/README.md)

## Neste leksjon

[Oppretting av lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->