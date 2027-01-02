# Distribuera skalbara agenter med Microsoft Foundry

![Distribuera skalbara agenter](../../../translated_images/sv/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hittills i kursen har du byggt agenter som körs på din laptop, i en notebook, och styrs av `az login` och en handfull miljövariabler. Det är precis rätt sätt att lära sig. Men det är inte rätt sätt att köra en agent som tusentals kunder är beroende av klockan 03.00.

Den här lektionen handlar om gapet mellan ”det fungerar på min dator” och ”det fungerar tillförlitligt och kostnadseffektivt i produktion”. Vi överbryggar gapet med hjälp av **Microsoft Foundry** och **Microsoft Foundry Agent Service**, och gör det genom att bygga en riktig kundsupportagent med verktyg, informationshämtning, minne, utvärdering och övervakning.

## Introduktion

Den här lektionen tar upp:

- Skillnaden mellan en **prototypagent** och en **distribuerad agent**, och varför övergången främst handlar om allt *runt* modellen.
- **Distributionsmönster** för agenter: klientvärdbaserade, tjänstevärdbaserade (värdbaserade agenter), och arbetsflödesorkestrerade.
- Agentens **livscykel** i Microsoft Foundry – skapa, versionshantera, distribuera, utvärdera, observera och avveckla.
- **Skalningsstrategier**: modellrouting, cachelagring, samtidighet och tillståndslös design.
- **Observerbarhet** med OpenTelemetry och Foundry-spårning.
- **Kostnadsoptimering** genom modellval, routing och utvärderingsgrindar.
- **Företagsöverväganden**: styrning, mänskligt godkännande och säker drift av MCP-servrar i produktion.

## Lärandemål

När du har gått igenom den här lektionen vet du hur du ska:

- Välja rätt distributionsmönster för en viss agentarbetsbelastning.
- Distribuera en agent till Microsoft Foundry Agent Service så att den versionshanteras, styrs och går att observera.
- Instrumentera en agent för spårning och koppla in en utvärderingspipeline som körs före varje release.
- Använda modellrouting och cachelagring för att hålla svarstider och kostnader under kontroll i stor skala.
- Lägga till en grind för mänskligt godkännande av åtgärder med hög risk och integrera en MCP-server på ett produktionssäkert sätt.

## Förkunskaper

Den här lektionen förutsätter att du har genomfört de tidigare lektionerna och känner dig bekväm med att:

- Bygga agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lektion 14).
- [Användning av verktyg](../04-tool-use/README.md) (lektion 4) och [agentisk RAG](../05-agentic-rag/README.md) (lektion 5).
- [Agentminne](../13-agent-memory/README.md) (lektion 13) och [agentiska protokoll / MCP](../11-agentic-protocols/README.md) (lektion 11).
- [Observerbarhet och utvärdering](../10-ai-agents-production/README.md) (lektion 10) – den här lektionen bygger direkt vidare på den.

Du behöver också:

- En **Azure-prenumeration** och ett **Microsoft Foundry-projekt** med minst en distribuerad chattmodell.
- Azure **CLI** inloggad i projektets katalog, med rollen **Foundry User** för projektet. Följ [kursens installations- och inloggningskontroller](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ och paketen i arkivet [`requirements.txt`](../../../requirements.txt).

En distribution och policydata i minnet räcker för hela notebooken. Om du vill prova två routingnivåer anger du `AZURE_AI_SMALL_MODEL` och `AZURE_AI_LARGE_MODEL` som faktiska distributionsnamn i samma projekt, till exempel `gpt-6-luna` för den mindre nivån och `gpt-5-mini` för den större nivån. Kontrollera [Foundrys schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) innan du väljer. Om du vill använda Azure AI Search (valfritt) anger du både `AZURE_SEARCH_SERVICE_ENDPOINT` och en skrivskyddad frågenyckel i `AZURE_SEARCH_API_KEY`. Det befintliga indexet (`contoso-policies`, eller `AZURE_SEARCH_INDEX_NAME`) måste innehålla sökbar policytext och returnera den i ett fält som går att hämta `content` . Notebooken frågar indexet; den skapar eller fyller inte i det.

## Från prototyp till produktion: vad förändras egentligen?

En prototypagent och en produktionsagent delar samma grundläggande loop – resonera, anropa verktyg, svara. Det som förändras är allt som omger loopen. Modellen utgör kanske 20 % av en produktionsagent; de övriga 80 % är den operativa strukturen.

| Aspekt | Prototyp | Produktion |
| --- | --- | --- |
| **Driftmiljö** | Körs i din notebook | Körs som en värdbaserad tjänst, versionshanterad och utrullad |
| **Identitet** | Din `az login` token | Hanterad identitet med avgränsad RBAC |
| **Tillstånd** | I minnet, går förlorat vid omstart | Externt lagrat (trådlager, minnestjänst) |
| **Fel** | Du ser stackspårningen | Nya försök, reservlösningar, karantänkö, aviseringar |
| **Kostnad** | ”Det kostar några cent” | Spåras per begäran, routas, cachelagras och budgeteras |
| **Kvalitet** | Du granskar resultatet själv | Utvärderas automatiskt före varje release |
| **Förtroende** | Du godkänner varje åtgärd | Policy + människa i loopen för riskfyllda åtgärder |

Ha den här tabellen i åtanke. Varje avsnitt nedan motsvarar en av raderna.

## Mönster för agentdistribution

Det finns tre mönster som du kommer att använda, ofta i kombination.

Innan du väljer en produktionskörmiljö kan du jämföra [Microsofts agenttyper i korthet i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Välj en Foundry-promptagent när modell, instruktioner och verktyg räcker, eller en värdbaserad agent när du behöver ett eget ramverk, tillstånd, mellanprogramvara eller orkestrering med flera agenter. En promptagent med Microsoft Copilot-harnessen (förhandsversion) lägger till hanterat flerstegsarbete med filer, verktyg och färdigheter, men Microsoft rekommenderar inte den här förhandsversionen för produktionsarbetsbelastningar. Harnessen är ett körmiljöval för en promptagent, inte en separat agenttyp.

### 1. Klientvärdbaserade agenter

Agentobjektet finns i *din* applikationsprocess. Koden anropar modellprovidern direkt; resonemangsloopen körs i din tjänst. Det är så alla tidigare lektioner har fungerat.

- **Använd detta när** du behöver full kontroll över loopen, anpassad mellanprogramvara eller bäddar in agenten i en befintlig backend.
- **Avvägning**: du ansvarar själv för skalning, tillstånd och motståndskraft.

### 2. Värdbaserade agenter (Foundry Agent Service)

Paketera din egen agentkod och ditt ramverk i en container. Din kod ansvarar för resonemangsloopen och orkestreringen; Foundry kör containern och tillhandahåller slutpunkten, identiteten, skalningen och observerbarheten. Detta skiljer sig från en promptagent, där Foundry även ansvarar för orkestreringen.

- **Använd detta när** du behöver ett eget ramverk, tillstånd, mellanprogramvara eller orkestrering med flera agenter, med värddrift som hanteras av Foundry.
- **Avvägning**: du underhåller fortfarande agentlogiken och beroendena, även om Foundry hanterar värddriften.

### 3. Agentarbetsflöden

Flera agenter (och verktyg) kombineras till en graf med ett uttryckligt kontrollflöde – sekventiella steg, förgreningar, noder för mänskligt godkännande och beständiga kontrollpunkter som kan pausa och återupptas. Detta är Microsoft Agent Frameworks **Workflows** funktionalitet, tillämpad vid distribution i stor skala.

- **Använd detta när** en enda uppgift omfattar flera specialiserade agenter eller kräver ett godkännandesteg mitt i flödet.
- **Avvägning**: fler rörliga delar; kräver observerbarhet på orkestreringsnivå.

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

## Agentens livscykel i Microsoft Foundry

Att distribuera en agent är inte något man gör en gång `push`. Det är en loop, och den liknar en programvarureleasecykel eftersom det är precis vad den är.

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

Grundidén, hämtad från [lektion 10](../10-ai-agents-production/README.md): **offlineutvärdering är en grind, inte något man lägger till i efterhand.** En ny agentversion släpps inte om den inte klarar dina utvärderingströsklar. Observerbarhet online för sedan tillbaka verkliga fel till din offline-testuppsättning. Det är hela loopen.

## Skalningsstrategier

Att skala en agent skiljer sig från att skala ett tillståndslöst webb-API, eftersom varje begäran kan utlösa flera kostsamma modell- och verktygsanrop. Fyra tekniker gör det mesta av jobbet.

**Tillståndslös hantering av begäranden.** Lagra inget användarspecifikt tillstånd i processens minne. Spara konversationstrådar i Foundrys trådlager eller en minnestjänst så att alla instanser kan hantera alla begäranden. Det är detta som gör horisontell skalning möjlig – lägg till instanser utan klibbiga sessioner.

**Modellrouting.** Alla begäranden behöver inte din mest kapabla (och dyraste) modell. Routa enkla begäranden – avsiktsklassificering, korta faktasvar – till en liten, snabb modell och reservera den stora modellen för verkligt resonemang. Foundrys **Model Router** kan göra detta åt dig, eller så kan du själv implementera en lättviktsklassificerare. Du bygger DIY-versionen i labben.

**Cachelagring av svar.** Många supportfrågor är nästan identiska (”hur återställer jag mitt lösenord?”). Cachelagra svar på vanliga frågor och leverera dem utan att anropa modellen alls. Även en måttlig cacheträfffrekvens minskar kostnader och svarstider märkbart.

**Samtidighet och mottryck.** Modellprovidrar har hastighetsbegränsningar. Begränsa samtidigheten, använd nya försök med exponentiell väntetid och hantera fel på ett kontrollerat sätt (ett köat svar av typen ”vi hanterar det” är bättre än ett 500-fel).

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

Du kan inte driva något som du inte kan se. Som beskrivs i lektion 10 avger Microsoft Agent Framework **OpenTelemetry** spårningar inbyggt – varje modellanrop, verktygsanrop och orkestreringssteg blir ett span. I produktion exporterar du dessa span till Microsoft Foundry (eller valfri OTel-kompatibel backend) så att du kan:

- Spåra ett enskilt kundklagomål från början till slut genom varje modell- och verktygsanrop.
- Följa p50-/och p95-svarstider och kostnad per begäran över tid.
- Få aviseringar om ökningar i felfrekvens och kostnadsavvikelser innan dina användare (eller ekonomiteamet) märker dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attribut som `customer.tier` och `routed.model` förvandlar en vägg av spårningar till frågor som går att besvara (”routas företagskunder för ofta till den lilla modellen?”).

## Kostnadsoptimering

Kostnaderna för agenter i produktion domineras av tokenförbrukningen. Tre hävstänger, i fallande effektordning:

1. **Välj en modell av rätt storlek.** En liten modell som klarar din utvärderingsgrind är nästan alltid billigare än en stor modell som också klarar den. Använd utvärdering för att *bevisa* att den lilla modellen är tillräckligt bra, i stället för att av försiktighet välja den största modellen som standard.
2. **Routa efter komplexitet.** Som ovan – betala bara för priserna för en stor modell när begäranden kräver resonemang med en stor modell.
3. **Cachelagra så mycket som möjligt.** Det billigaste modell anropet är det som aldrig görs.

Utvärderingsgrindar och kostnadskontroll är samma disciplin betraktad ur två vinklar: utvärdering talar om för dig vilken *lägstanivå för kvalitet*, routing och cachelagring hjälper dig att hålla dig så nära den nivåns *kostnad* som möjligt.

## Företagsöverväganden vid distribution

**Styrning.** Värdbaserade agenter ärver Foundrys RBAC, innehållssäkerhet och granskningsloggning. Ge varje agent en hanterad identitet med minsta möjliga behörighet – skrivskyddad åtkomst till kunskapsbasen, begränsad åtkomst till API:et för ärendehantering och inget mer.

**Människa i loopen.** Vissa åtgärder får för stora konsekvenser för att automatiseras helt – att utfärda en återbetalning, ta bort ett konto eller eskalera till en juridisk avdelning. Microsoft Agent Framework stöder **godkännande krävs** -verktyg: agenten föreslår åtgärden, körningen pausas, en människa godkänner eller avvisar den och arbetsflödet återupptas. Du såg grundfunktionen i [lektion 6](../06-building-trustworthy-agents/README.md); här distribuerar du den.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) låter agenten använda externa verktyg via ett standardgränssnitt. I produktion ska du behandla varje MCP-server som en obetrodd gräns: lås serverversionen, kör den med en begränsad identitet, validera dess utdata och exponera aldrig hemligheter för den. En MCP-server är ett beroende, och beroenden behöver uppdateras, granskas och hastighetsbegränsas.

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

De tre diagrammen – utveckling, distribution och körning – visar samma agent i tre skeden av dess liv. Labben som följer guidar dig genom att bygga den.

## Praktisk labb: en produktionsklar kundsupportagent

Öppna [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) och arbeta dig igenom den från början till slut. Du sätter samman en **Contoso-kundsupportagent** med alla produktionsaspekter inkopplade:

1. **Verktygsanrop** – slå upp orderstatus och öppna supportärenden.
2. **RAG** – besvara policyfrågor utifrån en kunskapsbas (Azure AI Search, med en reservlösning i minnet så att notebooken fungerar utan en Search-resurs).
3. **Minne** – kom ihåg kunden under konversationens olika turer.
4. **Modellrouting** – en komplexitetsklassificerare routar varje begäran till en liten eller stor modell.
5. **Cachelagring av svar** – upprepade frågor besvaras från cacheminnet.
6. **Mänskligt godkännande** – varje återbetalning pausas i väntan på ett beslut, och återbetalningar över en viss gräns skickas till en person för godkännande.
7. **Utvärderingspipeline** – en liten offline-testuppsättning poängsätter agenten och fungerar som releasegrind.
8. **Observerbarhet** – OpenTelemetry-spårning kring varje begäran.

### Genomgång

Notebooken är upplagd så att varje produktionsaspekt finns i ett fristående avsnitt som går att köra. Kärnan är hanteraren för begäranden med routing och cachelagring:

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

Läs varje rad – notebooken håller grundfunktionerna avsiktligt små så att inget döljs bakom ett ramverksanrop.

## Validera en driftsatt agent med smoketester

Utvärderingsgrinden ovan körs *offline* mot ditt agentobjekt. När agenten har driftsatts som Hosted Agent behöver du ytterligare en, ännu billigare kontroll: **svarar den driftsatta slutpunkten faktiskt?**

En ”lyckad” driftsättning visar bara att kontrollplanet har godkänt definitionen – den bevisar inte att agenten svarar. Ett saknat beroende, felaktig modellroutning eller en utgången anslutning kan ge en grön driftsättning som inte returnerar något. Ett **smoketest** upptäcker det på några sekunder vid varje driftsättning, utan kostnaden för en fullständig utvärdering.

Det här kodarkivet innehåller en färdig pipeline för smoketester som bygger på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogen** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) innehåller prompter och påståenden för Contosos supportagent (grundade policysvar, en ordersökning, att hålla sig till ämnet och kontinuitet i trådar med flera turer). Kataloger för andra agenters lektioner finns bredvid den – se [`tests/README.md`](../tests/README.md).
- **Arbetsflödet** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loggar in med Azure OIDC och skickar varje prompt med POST till agentens Responses-slutpunkt. Jobbet misslyckas om något påstående inte uppfylls.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kör det från fliken **Actions** när agenten har driftsatts, och ange Foundry-projektets slutpunkt och agentens namn. Den federerade identiteten anropar slutpunkten utan att ändra agenten: ge den **Foundry Agent Consumer** för agenten, eller för projektet om du vill testa flera agenter. Tänk på lagren som en pyramid: smoketesterna (är den nåbar och svarar den?) körs vid varje driftsättning, offlineutvärderingen (är den tillräckligt bra för att lanseras?) körs före befordran, och onlineutvärderingen (hur fungerar den i verkligheten?) körs kontinuerligt.

## Kunskapskontroll

Testa dina kunskaper innan du går vidare till uppgiften.

**1. Ungefär hur stor del av en produktionsagent är ”modellen”, och vad utgör resten?**

<details>
<summary>Svar</summary>

Modellen är en mindre del av systemet – ofta anges den utgöra omkring 20 %. Resten är den operativa stommen: värdtjänst och versionshantering, identitet och RBAC, externiserat tillstånd, felhantering, kostnadsspårning, utvärdering och kontroller med människa i loopen. Att gå över till produktion handlar till största delen om att bygga allt *runt* resonemangsslingan.
</details>

**2. När skulle du välja en Hosted Agent framför en agent som körs på klienten?**

<details>
<summary>Svar</summary>

Välj en värdtjänstad agent när du vill behålla ditt eget ramverk och din resonemangsslinga medan Foundry hanterar containerdrift, slutpunkt, skalning, identitet och observerbarhet. Du ansvarar fortfarande för din kod och dina beroenden. Välj en klientvärdtjänstad agent när koden behöver stanna i din egen applikationsprocess. Välj en promptagent när du även vill att Foundry ska sköta orkestreringen.
</details>

**3. Varför måste en skalbar agent vara tillståndslös i sin egen processminnesyta?**

<details>
<summary>Svar</summary>

Då kan vilken instans som helst hantera vilken begäran som helst, vilket möjliggör horisontell skalning utan klistriga sessioner. Samtalstillstånd per användare externiseras till ett trådlager eller en minnestjänst. Om tillståndet låg i processminnet skulle du förlora det vid omstart och inte kunna fördela belastningen fritt.
</details>

**4. Vilket problem löser modellroutning, och hur hänger det ihop med utvärdering?**

<details>
<summary>Svar</summary>

Routning skickar enkla förfrågningar till en liten, billig och snabb modell och reserverar den stora modellen för verkliga resonemangsuppgifter, vilket gör det möjligt att styra både svarstid och kostnad. Det hänger ihop med utvärdering eftersom utvärderingen *visar* att den lilla modellen är tillräckligt bra för en viss typ av förfrågningar – att routa utan utvärdering är att gissa.
</details>

**5. Vad är en ”utvärderingsgrind” och var i livscykeln finns den?**

<details>
<summary>Svar</summary>

En utvärderingsgrind kör en offline-testuppsättning mot en ny agentversion och blockerar driftsättningen om inte andelen godkända tester överstiger en tröskel. Den ligger mellan ”version” och ”driftsätt” i livscykeln och gör kvalitet till ett villkor för lansering i stället för något du kontrollerar efteråt.
</details>

**6. Varför bör en MCP-server betraktas som en otillförlitlig gräns i produktion?**

<details>
<summary>Svar</summary>

Eftersom den är ett externt beroende som agenten anropar. Du bör låsa dess version, köra den med en avgränsad identitet, validera dess utdata, hastighetsbegränsa den och aldrig lämna ut hemligheter till den – samma försiktighet som gäller för alla tredjepartsberoenden. Dess utdata påverkar agentens resonemang, så att lita på den utan validering innebär en säkerhetsrisk.
</details>

**7. Vilken enskild ändring har vanligtvis störst inverkan på produktionsagentens kostnad, och varför?**

<details>
<summary>Svar</summary>

Välj en modell med rätt kapacitet – den minsta modellen som ändå klarar utvärderingsgrinden. Kostnaden styrs främst av antalet token, och en mindre modell som uppfyller kvalitetskraven är nästan alltid billigare än en större. Cachelagring och routning minskar sedan kostnaden ytterligare, men valet av rätt grundmodell har störst direkt effekt.
</details>

**8. Vilken roll spelar spanattribut som `customer.tier` och `routed.model` för observerbarheten?**

<details>
<summary>Svar</summary>

De omvandlar råa spårningar till affärsfrågor som går att besvara. Utan attribut har du en vägg av spann; med dem kan du fråga ”routas företagskunder för ofta till den lilla modellen?” eller ”vilken modell hanterar våra långsammaste förfrågningar?”. Attribut gör att du kan dela upp telemetrin efter de dimensioner som är viktiga för din verksamhet.
</details>

## Uppgift

Ta supportagenten från labben och gör den mer robust för ett specifikt scenario: **en SaaS-företags supportagent för prenumerationsfakturering.**

Din inlämning ska:

1. **Ersätta verktygen** med verktyg som är relevanta för fakturering: `get_subscription_status`, `get_invoice`, och `issue_credit` (krediter över $50 kräver godkännande av en människa).
2. **Lägga till tre RAG-dokument** som beskriver företagets återbetalningspolicy, faktureringscykel och uppsägningspolicy.
3. **Utöka utvärderingsuppsättningen** till minst åtta fall, inklusive minst två som *ska* utlösa flödet för mänskligt godkännande, och bekräfta att utvärderingsgrinden godkänner eller underkänner korrekt.
4. **Lägga till en kostnadsrapport**: som efter att tio blandade frågor har körts genom agenten visar hur många som gick till den lilla modellen, hur många som gick till den stora modellen och hur många som hanterades från cacheminnet.

Skriva ett kort stycke (i en Markdown-cell) där du förklarar vilken regel för modellroutning du valde och hur du skulle validera den med verklig trafik. Det finns inget enda rätt svar – bedömningen gäller om produktionsaspekterna har kopplats ihop på ett sammanhängande sätt.

## Sammanfattning

I den här lektionen tog du en agent från prototyp till produktion med Microsoft Foundry:

- Övergången till produktion handlar mest om den **operativa stommen** runt modellen – värdtjänst, identitet, tillstånd, felhantering, kostnad, kvalitet och tillit.
- Du lärde dig de tre **driftsättningsmönstren** – klientvärdtjänst, Hosted Agents och Agent Workflows – och när de passar.
- Du gick igenom **agentens livscykel**, där offline **utvärdering fungerar som en lanseringsgrind** och onlineobserverbarhet återför fel till testuppsättningen.
- Du tillämpade **skalningsstrategier** – tillståndslös design, modellroutning, cachelagring och begränsad samtidighet – och kopplade dem till **kostnadsoptimering**.
- Du införde **företagskontroller**: RBAC, godkännande med människa i loopen och produktionssäker MCP-integration.
- Du byggde en **produktionsklar kundsupportagent** som sammanför alla dessa aspekter i körbar kod.

Nästa lektion tar motsatt väg: i stället för att skala upp agenter till molnet tar du dem *ner* till en enda utvecklardator och kör dem helt lokalt.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation om Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Översikt över Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Redo att lansera?

Du har fått se den operativa stommen kring en produktionsagent: driftsättningsmönster, utvärderingsgrindar, observerbarhet, kostnadskontroller och skyddsåtgärder för företag. Lektion 17 och 18 fortsätter kursen med lokala agenter och agentsäkerhet. Om du vill följa en separat, heltäckande resa till produktion där de här metoderna samlas kring en enda agent kan du utforska:

**[Bygga AI-agenter från grunden till produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** är utformad för att följas i ordning, med ett enda exempel: en **agent för introduktion av utvecklare**. Den tar agenten genom hela livscykeln:

- **Designa**, och sedan **bygga** med Microsoft Agent Framework.
- **Utvärdera** i Microsoft Foundry, med samma idé om en lanseringsgrind som du använde i den här lektionen.
- **Driftsätt** som en värdtjänstad agent och gör den produktionsklar: styrning, minne, en verktygslåda via MCP och A2A.

Kursen knyter ihop produktionsaspekterna från den här lektionen genom en agents hela livscykel.

## Föregående lektion

[Bygga agenter för datoranvändning (CUA)](../15-browser-use/README.md)

## Nästa lektion

[Skapa lokala AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->