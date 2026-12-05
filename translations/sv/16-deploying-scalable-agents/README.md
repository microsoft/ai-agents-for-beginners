# Distribuera skalbara agenter med Microsoft Foundry

![Distribuera skalbara agenter](../../../translated_images/sv/lesson-16-thumbnail.d78cace536bc5d50.webp)

Fram till denna punkt i kursen har du byggt agenter som körs på din bärbara dator, inuti en anteckningsbok, drivna av `az login` och några få miljövariabler. Det är precis rätt sätt att lära sig. Det är inte rätt sätt att köra en agent som tusentals kunder är beroende av klockan 3 på morgonen.

Den här lektionen handlar om gapet mellan "det fungerar på min maskin" och "det fungerar, pålitligt och prisvärt, i produktion." Vi stänger det gapet med **Microsoft Foundry** och **Microsoft Foundry Agent Service**, och vi gör det genom att bygga en verklig kundsupportagent som har verktyg, hämtning, minne, utvärdering och övervakning.

## Introduktion

Den här lektionen kommer att täcka:

- Skillnaden mellan en **prototypeagent** och en **utplacerad agent**, och varför övergången mest handlar om allt *runt* modellen.
- **Distributionsmönster** för agenter: klienthostad, servicehostad (Hosted Agents), och arbetsflödesorkestrerad.
- **Agentens livscykel** på Microsoft Foundry — skapa, versionera, distribuera, utvärdera, observera, pensionera.
- **Skaleringsstrategier**: modellroutning, caching, samtidighet och stateless design.
- **Observerbarhet** med OpenTelemetry och Foundry-tracing.
- **Kostnadsoptimering** genom modellval, routning och utvärderingsgrindar.
- **Företagsöverväganden**: styrning, mänskligt godkännande och säker drift av MCP-servrar i produktion.

## Läromål

Efter att ha slutfört denna lektion kommer du att veta hur du:

- Väljer rätt distributionsmönster för en given agentarbetsbelastning.
- Distribuerar en agent till Microsoft Foundry Agent Service så att den är versionerad, styrd och observerbar.
- Instrumenterar en agent för tracing och kopplar upp en utvärderingspipeline som körs före varje release.
- Använder modellroutning och caching för att hålla latens och kostnad under kontroll i skala.
- Lägger till en mänsklig godkännandesteg för hög-risk åtgärder och integrerar en MCP-server på ett produktionssäkert sätt.

## Förutsättningar

Den här lektionen förutsätter att du har slutfört tidigare lektioner och är bekväm med:

- Att bygga agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Verktygsanvändning](../04-tool-use/README.md) (Lektion 4) och [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentminne](../13-agent-memory/README.md) (Lektion 13) och [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Observerbarhet och utvärdering](../10-ai-agents-production/README.md) (Lektion 10) — denna lektion bygger direkt på den.

Du kommer också behöva:

- En **Azure-prenumeration** och ett **Microsoft Foundry-projekt** med minst en distribuerad chatmodell.
- **Azure CLI** autentiserad (`az login`).
- Python 3.12+ och paketen i arkivet [`requirements.txt`](../../../requirements.txt).

## Från prototyp till produktion: Vad ändras egentligen

En prototypeagent och en produktionsagent delar samma kärnloop — resonera, anropa verktyg, svara. Det som ändras är allt runt den loopen. Modellen är kanske 20 % av en produktionsagent; de övriga 80 % är den operativa skelettet.

| Bekymmer | Prototyp | Produktion |
| --- | --- | --- |
| **Hosting** | Körs i din anteckningsbok | Körs som en hostad tjänst, versionerad och utrullad |
| **Identitet** | Din `az login` token | Hanterad identitet med scoped RBAC |
| **Tillstånd** | Minnesbaserat, förloras vid omstart | Externaliserat (trådbutik, minnestjänst) |
| **Fel** | Du ser traceback | Försök igen, fallback, dead-letter, larm |
| **Kostnad** | "Det är några cent" | Spåras per förfrågan, routas, cachas, budgeteras |
| **Kvalitet** | Du granskar manuellt resultatet | Utvärderas automatiskt före varje release |
| **Förtroende** | Du godkänner varje åtgärd | Policy + mänsklig-in-loop för riskfyllda åtgärder |

Ha denna tabell i åtanke. Varje sektion nedan motsvarar en av dessa rader.

## Agentdistributionsmönster

Det finns tre mönster du kommer att använda, ofta i kombination.

Innan du väljer en produktionskörning, jämför [Microsoft agenttyper översiktligt i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Välj en Foundry prompt-agent när modell, instruktioner och verktyg räcker, eller en hostad agent när du behöver din egen ram, tillstånd, middleware eller multi-agent orkestrering. En prompt-agent med Microsoft Copilot-harneset (förhandsvisning) tillför hanterad flerstegsfil, verktyg och kompetensarbete, men Microsoft rekommenderar inte denna förhandsvisning för produktionsarbetsbelastningar. Harneset är ett runtimeval för prompt-agent, inte en separat agenttyp.

### 1. Klienthostade agenter

Agentobjektet lever inuti *din* applikationsprocess. Din kod anropar modellleverantören direkt; resonemangsloopen körs i din tjänst. Detta är vad varje tidigare lektion har gjort.

- **Använd det när** du behöver full kontroll över loopen, egen middleware, eller när du bäddar in agenten i en befintlig back-end.
- **Nackdel**: du ansvarar själv för skalning, tillstånd och motståndskraft.

### 2. Hostade agenter (Foundry Agent Service)

Paketera din egen agentkod och ramverk i en container. Din kod äger resonemangsloopen och orkestreringen; Foundry kör containern och tillhandahåller slutpunkten, identitet, skalning och observerbarhet. Detta skiljer sig från en prompt-agent, där Foundry även äger orkestreringen.

- **Använd det när** du behöver egen ram, tillstånd, middleware eller multi-agent orkestrering med Foundry-hanterad hosting.
- **Nackdel**: du underhåller fortfarande din agentlogik och beroenden, även om Foundry hanterar hosting.

### 3. Agentarbetsflöden

Flera agenter (och verktyg) sammansätts till en graf med uttryckligt kontrollflöde — sekventiella steg, grenar, mänskliga godkännandenoder och hållbara checkpoints som kan pausa och återupptas. Detta är Microsoft Agent Frameworks **Workflows**-funktionalitet tillämpad i distributionsskala.

- **Använd det när** en enda uppgift spänner över flera specialiserade agenter eller kräver ett godkännandesteg i mitten.
- **Nackdel**: fler rörliga delar; kräver orkestreringsnivå av observerbarhet.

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

## Agentens livscykel på Microsoft Foundry

Att distribuera en agent är inte en engångshändelse `push`. Det är en loop, och det liknar starkt en mjukvarureleasecykel eftersom det är precis vad det är.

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

Den centrala idén, hämtad från [Lektion 10](../10-ai-agents-production/README.md): **offlineutvärdering är en grind, inte en eftertanke.** En ny agentversion skickas inte ut om den inte klarar dina utvärderingströsklar. Onlineobserverbarhet matar sedan tillbaka verkliga fel till din offline testuppsättning. Det är hela loopen.

## Skaleringsstrategier

Att skala en agent skiljer sig från att skala en stateless webb-API, eftersom varje förfrågan kan trigga flera dyra modell- och verktygsanrop. Fyra tekniker bär huvuddelen av belastningen.

**Stateless förfrågningshantering.** Behåll inget användarspecifikt tillstånd i processminnet. Spara konversationstrådar i Foundrys trådbutik eller en minnestjänst så att vilken instans som helst kan hantera varje förfrågan. Detta låter dig skala horisontellt — lägg till instanser, inga klibbiga sessioner.

**Modellroutning.** Inte varje förfrågan behöver din mest kapabla (och dyraste) modell. Rutta enkla förfrågningar — avsiktsklassificering, korta faktabaserade svar — till en liten, snabb modell, och reservera den stora modellen för äkta resonemang. Foundrys **Model Router** kan göra detta åt dig, eller så implementerar du en lättviktig klassificerare själv. Du bygger DIY-versionen i labbet.

**Svarscaching.** Många supportfrågor är nästan dubbletter ("hur återställer jag mitt lösenord?"). Cachera svar till vanliga frågor och servera dem utan att träffa modellen alls. Även en måttlig cacheträfffrekvens minskar kostnad och latens meningsfullt.

**Samtidighet och tryckavlastning.** Modellleverantörer har hastighetsgränser. Begränsa din samtidighet, använd omförsök med exponentiell backoff, och misslyckas graciöst (ett köat "vi jobbar på det"-svar är bättre än ett 500-fel).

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

## Observerbarhet i produktion

Du kan inte driva vad du inte kan se. Som behandlats i Lektion 10, emitterar Microsoft Agent Framework **OpenTelemetry**-spårningar inbyggt — varje modellanrop, verktygsanrop och orkestreringssteg blir ett spann. I produktion exporterar du dessa spann till Microsoft Foundry (eller valfri OTel-kompatibel backend) så att du kan:

- Spåra ett enskilt kundklagomål från början till slut över varje modell- och verktygsanrop.
- Bevaka p50/p95 latens och kostnad per förfrågan över tid.
- Larma vid felratiobaserade toppar och kostnadsavvikelser innan dina användare (eller din ekonomiavdelning) märker det.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attribut som `customer.tier` och `routed.model` är vad som förvandlar en vägg av spår till möjliga frågor ("blir företagskunder routade till den lilla modellen för ofta?").

## Kostnadsoptimering

Kostnader i produktionsagenter domineras av tokens. Tre spakar, i ordning av påverkan:

1. **Anpassa modellstorleken.** En liten modell som klarar din utvärderingsgrind är nästan alltid billigare än en stor som också klarar den. Använd utvärdering för att *bevisa* att den lilla modellen är tillräckligt bra istället för att som standard välja den största modellen av försiktighet.
2. **Rutta efter komplexitet.** Som ovan — betala stor-modell-pris endast för förfrågningar som behöver stor-modell-resonemang.
3. **Cache aggressivt.** Det billigaste modellanropet är det du aldrig gör.

Utvärderingsgrindar och kostnadskontroll är samma disciplin betraktad från två vinklar: utvärdering talar om *kvalitetsgolvet*, routning och caching håller dig så nära golvets *kostnad* som möjligt.

## Företagsdistributionsöverväganden

**Styrning.** Hostade agenter ärv resultat av Foundrys RBAC, innehållssäkerhet och revisionsloggning. Ge varje agent en hanterad identitet med minsta privilegium den behöver — läsbehörighet till kunskapsbasen, scoped åtkomst till ticket-API:et, inget mer.

**Mänsklig-i-loop.** Vissa åtgärder är för viktiga för att automatiseras rakt av — utfärda återbetalning, ta bort ett konto, eskalera till en juridisk avdelning. Microsoft Agent Framework stödjer **verktyg som kräver godkännande**: agenten föreslår åtgärden, exekvering pausar, en människa godkänner eller avvisar, och arbetsflödet återupptas. Du såg detta primitiv i [Lektion 6](../06-building-trustworthy-agents/README.md); här distribuerar du det.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) låter din agent konsumera externa verktyg via ett standardgränssnitt. I produktion behandlar du varje MCP-server som en opålitlig gräns: fixera serverversionen, kör den med scoped identitet, validera dess output och exponer aldrig hemligheter för den. En MCP-server är ett beroende, och beroenden patchas, granskas och har hastighetsbegränsning.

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

De tre diagrammen — utveckling, distribution, runtime — är samma agent i tre stadier av dess liv. Labbet som följer leder dig genom att bygga den.

## Hands-on lab: En produktionsklar kundsupportagent

Öppna [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) och arbeta igenom hela. Du kommer att sätta ihop en **Contoso kundsupportagent** med alla produktionsaspekter inkopplade:

1. **Verktygsanrop** — slå upp orderstatus och öppna supportsamtal.
2. **RAG** — svara på policyfrågor från en kunskapsbas (Azure AI Search, med en in-memory fallback så att anteckningsboken körs utan en Search-resurs).
3. **Minne** — kom ihåg kunden över samtalsturer.
4. **Modellroutning** — en komplexitetsklassificerare ruttar varje förfrågan till en liten eller stor modell.
5. **Svarscaching** — upprepade frågor serveras från cache.
6. **Mänskligt godkännande** — återbetalningar över en tröskel pausar för manuell signering.
7. **Utvärderingspipeline** — en liten offline testuppsättning utvärderar agenten och fungerar som releasegrind.
8. **Observerbarhet** — OpenTelemetry-tracing kring varje förfrågan.

### Genomgång

Anteckningsboken är organiserad så att varje produktionsaspekt är en självständig, körbar sektion. Hjärtat i den är routning-plus-caching-förfrågningshanteraren:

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

Utvärderingsgrinden som skyddar en release ser ut så här:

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

Läs varje rad — anteckningsboken håller primitivt små medvetet så att inget döljs bakom ett ramverkssamtal.

## Validera en distribuerad agent med smoketester

Utvärderingsgrinden ovan körs *offline* mot ditt agentobjekt. När agenten är distribuerad som en Hosted Agent behöver du en sista, ännu billigare kontroll: **svarar den distribuerade slutpunkten faktiskt?**

Att distribuera "framgångsrikt" visar bara att kontrollplanet accepterade definitionen — det bevisar inte att agenten svarar. Ett saknat beroende, en dålig modellroutning eller en utgången anslutning kan ge en grön distribution som inte returnerar något. Ett **smoketest** fångar detta på sekunder, vid varje distribution, utan kostnaden för en full utvärdering.

Detta arkiv levererar en redo att använda smoketestpipeline byggd på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) innehåller prompts och påståenden för Contoso supportagenten (grundade policy-svar, orderuppslag, hålla sig till ämnet och flera turer i tråden). Kataloger för andra lektioners agenter finns bredvid den — se [`tests/README.md`](../tests/README.md).
- **Arbetsflöde** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loggar in med Azure OIDC och POSTar varje prompt till agentens svar-endpoint, misslyckas med jobbet vid varje påståendemiss.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kör den från fliken **Actions** när din agent är distribuerad, och ange din Foundry-projektsendpoint och agentnamn. Den federerade identiteten behöver rollen **Azure AI User** på Foundry-projektets nivå. Tänk på lagren som en pyramid: röktest (är den nåbar och svarar?) körs vid varje distribution, offlineutvärdering (är den tillräckligt bra för att släppas?) körs före promotion, och onlineutvärdering (hur presterar den i verkligheten?) körs kontinuerligt.

## Kunskapskontroll

Testa din förståelse innan du går vidare till uppgiften.

**1. Ungefär hur stor del av en produktionsagent utgör "modellen," och vad är resten?**

<details>
<summary>Svar</summary>

Modellen är en minoritet av systemet — ofta anges omkring 20 %. Resten utgör den operativa skelettet: hosting och versionshantering, identitet och RBAC, externaliserat tillstånd, felhantering, kostnadsspårning, utvärdering och mänskliga kontrollmekanismer. Att gå till produktion handlar mest om att bygga allt *runt* resonemangsslingan.
</details>

**2. När skulle du välja en Hosted Agent över en klienthostad agent?**

<details>
<summary>Svar</summary>

Välj en hosted agent när du vill behålla din egen ramverk och resonemangsslinga medan Foundry hanterar container-hosting, endpoint, skalning, identitet och observerbarhet. Du behåller fortfarande din kod och beroenden. Välj klienthostad när den koden måste vara kvar i din egen applikationsprocess; välj en promptagent när du vill att Foundry också ska ta hand om orkestreringen.
</details>

**3. Varför måste en skalbar agent vara stateless i sin egna processminne?**

<details>
<summary>Svar</summary>

Så att vilken instans som helst kan hantera vilken förfrågan som helst, vilket möjliggör horisontell skalning utan kopplade sessioner. Per-användarsamtalets tillstånd externaliseras till en trådlagring eller minnestjänst. Om tillståndet fanns i processminnet skulle du förlora det vid omstart och inte kunna distribuera belastning fritt.
</details>

**4. Vilket problem löser modellroutning och hur relaterar det till utvärdering?**

<details>
<summary>Svar</summary>

Routning skickar enkla förfrågningar till en liten, billig, snabb modell och reserverar den stora modellen för äkta resonemang, vilket kontrollerar både latens och kostnad. Det relaterar till utvärdering eftersom utvärdering *bevisar* att den lilla modellen är tillräckligt bra för en viss typ av förfrågningar — routning utan utvärdering är gissning.
</details>

**5. Vad är en "utvärderingsgrind" och var finns den i livscykeln?**

<details>
<summary>Svar</summary>

En utvärderingsgrind kör ett offline testsats mot en ny agentversion och blockerar distributionen om passfrekvensen inte når en tröskel. Den finns mellan "version" och "deploy" i livscykeln och gör kvalitet till en förutsättning för releasen istället för något du kontrollerar efter lansering.
</details>

**6. Varför bör en MCP-server behandlas som en opålitlig gräns i produktion?**

<details>
<summary>Svar</summary>

Eftersom det är ett externt beroende som din agent anropar. Du bör låsa dess version, köra den med en scoped identity, validera dess utdata, begränsa dess anropstakt och aldrig exponera hemligheter för den — samma disciplin som du tillämpar på vilket tredjepartsberoende som helst. Dess utdata påverkar din agents resonemang, så ogrundad tillit är en säkerhetsrisk.
</details>

**7. Vilken enda ändring har oftast störst påverkan på produktionsagentens kostnad, och varför?**

<details>
<summary>Svar</summary>

Att rättdimensionera modellen — använda den minsta modellen som fortfarande klarar din utvärderingsgrind. Kostnaden domineras av tokens, och en mindre modell som uppfyller kvalitetskravet är nästan alltid billigare än en större. Cachning och routing minskar sedan kostnaden ytterligare, men valet av rätt basmodell har störst förstahands-effekt.
</details>

**8. Vilken roll spelar spanattribut som `customer.tier` och `routed.model` i observerbarhet?**

<details>
<summary>Svar</summary>

De gör råa spår till besvarbara affärsfrågor. Utan attribut har du en vägg av spans; med dem kan du fråga "blir företagskunder för ofta routade till den lilla modellen?" eller "vilken modell hanterar våra långsammaste förfrågningar?" Attribut är hur du skär telemetri efter de dimensioner som är viktiga för din verksamhet.
</details>

## Uppgift

Ta kundsupportagenten från labbet och anpassa den för ett specifikt scenario: **en supportagent för prenumerationsfakturering för ett SaaS-företag.**

Din inskickning ska:

1. **Byt ut verktygen** till faktureringsrelevanta: `get_subscription_status`, `get_invoice`, och `issue_credit` (krediter över $50 kräver mänskligt godkännande).
2. **Lägg till tre RAG-dokument** som täcker företagets återbetalningspolicy, faktureringscykel och avbokningspolicy.
3. **Utöka utvärderingsuppsättningen** till minst åtta fall, inklusive minst två som *ska* trigga den mänskliga godkännandevägen, och bekräfta att din utvärderingsgrind korrekt godkänner eller underkänner.
4. **Lägg till en kostnadsrapport**: efter att ha kört tio blandade frågor genom agenten, skriv ut hur många som gick till den lilla modellen, hur många till den stora modellen, och hur många som serverades från cache.

Skriv ett kort stycke (i en markdown-cell) som förklarar vilken modellroutningsregel du valde och hur du skulle validera den med riktig trafik. Det finns inget enskilt rätt svar — du bedöms på om produktionsaspekterna kopplas ihop koherent.

## Sammanfattning

I denna lektion flyttade du en agent från prototyp till produktion med Microsoft Foundry:

- Steget till produktion handlar mest om **det operativa skelettet** runt modellen — hosting, identitet, tillstånd, felhantering, kostnad, kvalitet och tillit.
- Du lärde dig de tre **distributionsmönster** — klienthostad, Hosted Agents och Agent Workflows — och när varje passar.
- Du gick igenom **agentens livscykel**, där offline **utvärdering fungerar som en frigöringsgrind** och onlineobserverbarhet matar tillbaka fel till testuppsättningen.
- Du tillämpade **skalningsstrategier** — stateless design, modellroutning, cachning och begränsad samtidighet — och kopplade dem till **kostnadsoptimering**.
- Du kopplade in **företagskontroller**: RBAC, mänskligt godkännande och produktionssäker MCP-integration.
- Du byggde en **produktionsklar kundsupportagent** som binder ihop alla dessa aspekter i körbar kod.

Nästa lektion tar motsatt resa: istället för att skala upp agenter i molnet, kommer du att köra dem *ner* på en enda utvecklarmaskin och köra dem helt lokalt.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry-dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Översikt Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Föregående lektion

[Bygga datoranvändaragenter (CUA)](../15-browser-use/README.md)

## Nästa lektion

[Skapa lokala AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->