# Distribuera skalbara agenter med Microsoft Foundry

![Distribuera skalbara agenter](../../../translated_images/sv/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hittills i kursen har du byggt agenter som körs på din bärbara dator, i en notebook, styrda av `az login` och en handfull miljövariabler. Det är precis rätt sätt att lära sig. Men det är inte rätt sätt att köra en agent som tusentals kunder är beroende av klockan tre på natten.

Den här lektionen handlar om skillnaden mellan ”det fungerar på min dator” och ”det fungerar tillförlitligt och kostnadseffektivt i produktion”. Vi överbryggar den skillnaden med **Microsoft Foundry** och **Microsoft Foundry Agent Service**, och gör det genom att bygga en riktig kundsupportagent med verktyg, hämtning, minne, utvärdering och övervakning.

## Introduktion

Den här lektionen tar upp:

- Skillnaden mellan en **prototypagent** och en **distribuerad agent**, och varför övergången till stor del handlar om allt *runt omkring* modellen.
- **Distributionsmönster** för agenter: klientvärdbaserade, tjänstvärdbaserade (värdbaserade agenter) och arbetsflödesorkestrerade.
- **Agentens livscykel** i Microsoft Foundry — skapa, versionshantera, distribuera, utvärdera, observera, avveckla.
- **Strategier för skalning**: modellroutning, cachelagring, samtidighet och tillståndslös design.
- **Observerbarhet** med OpenTelemetry och Foundry-spårning.
- **Kostnadsoptimering** genom modellval, routning och utvärderingsgrindar.
- **Företagsöverväganden**: styrning, mänskligt godkännande och säker körning av MCP-servrar i produktion.

## Lärandemål

När du har slutfört den här lektionen vet du hur du ska:

- Välja rätt distributionsmönster för en given agentarbetsbelastning.
- Distribuera en agent till Microsoft Foundry Agent Service så att den versionshanteras, styrs och kan observeras.
- Instrumentera en agent för spårning och koppla in en utvärderingspipeline som körs före varje release.
- Tillämpa modellroutning och cachelagring för att hålla svarstid och kostnad under kontroll i stor skala.
- Lägga till en grind för mänskligt godkännande av åtgärder med hög risk och integrera en MCP-server på ett produktionssäkert sätt.

## Förkunskaper

Den här lektionen förutsätter att du har gått igenom de tidigare lektionerna och känner dig bekväm med att:

- Bygga agenter med [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lektion 14).
- [Använda verktyg](../04-tool-use/README.md) (lektion 4) och [agentisk RAG](../05-agentic-rag/README.md) (lektion 5).
- [Agentminne](../13-agent-memory/README.md) (lektion 13) och [agentiska protokoll / MCP](../11-agentic-protocols/README.md) (lektion 11).
- [Observerbarhet och utvärdering](../10-ai-agents-production/README.md) (lektion 10) — den här lektionen bygger direkt vidare på den.

Du behöver också:

- En **Azure-prenumeration** och ett **Microsoft Foundry-projekt** med minst en distribuerad chattmodell.
- **Azure CLI** inloggat i projektets katalog, med rollen **Foundry User** i projektet. Följ [kursens konfigurations- och inloggningskontroller](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ och paketen i repots [`requirements.txt`](../../../requirements.txt).

En distribution och policydata i minnet räcker för hela notebooken. Om du vill testa två routningsnivåer anger du faktiska distributionsnamn från samma projekt i `AZURE_AI_SMALL_MODEL` och `AZURE_AI_LARGE_MODEL`. För valfri Azure AI Search anger du både `AZURE_SEARCH_SERVICE_ENDPOINT` och en skrivskyddad frågenyckel i `AZURE_SEARCH_API_KEY`. Det befintliga indexet (`contoso-policies` eller `AZURE_SEARCH_INDEX_NAME`) måste innehålla sökbar policytext och returnera den i ett hämtningsbart `content`-fält. Notebooken frågar indexet; den skapar eller fyller inte i det.

## Från prototyp till produktion: vad förändras egentligen?

En prototypagent och en produktionsagent har samma grundläggande loop — resonera, anropa verktyg, svara. Det som förändras är allt som omger den loopen. Modellen utgör kanske 20 % av en produktionsagent; de övriga 80 % är den operativa strukturen.

| Område | Prototyp | Produktion |
| --- | --- | --- |
| **Värdtjänst** | Körs i din notebook | Körs som en värdtjänst, versionshanteras och rullas ut |
| **Identitet** | Din `az login`-token | Hanterad identitet med begränsad RBAC |
| **Tillstånd** | I minnet, försvinner vid omstart | Externt lagrat (trådlager, minnestjänst) |
| **Fel** | Du ser stackspårningen | Ny försök, reservlösningar, dead-letter, aviseringar |
| **Kostnad** | ”Det kostar några cent” | Spåras per begäran, routas, cachelagras, budgeteras |
| **Kvalitet** | Du granskar resultatet själv | Utvärderas automatiskt före varje release |
| **Tillförlitlighet** | Du godkänner varje åtgärd | Policy + mänsklig medverkan för riskfyllda åtgärder |

Ha den här tabellen i åtanke. Varje avsnitt nedan motsvarar en av raderna.

## Distributionsmönster för agenter

Det finns tre mönster som du kommer att använda, ofta i kombination.

Innan du väljer en produktionskörmiljö kan du jämföra [Microsofts agenttyper i korthet i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Välj en Foundry-promptagent när modell, instruktioner och verktyg räcker, eller en värdbaserad agent när du behöver ett eget ramverk, tillstånd, middleware eller orkestrering av flera agenter. En promptagent med Microsoft Copilot-harnessen (förhandsversion) lägger till hanterat arbete med filer, verktyg och färdigheter i flera steg, men Microsoft rekommenderar inte den här förhandsversionen för produktionsarbetsbelastningar. Harnessen är ett körmiljöval för en promptagent, inte en separat agenttyp.

### 1. Klientvärdbaserade agenter

Agentobjektet finns i *din* applikationsprocess. Din kod anropar modellprovidern direkt; resonemangsloopen körs i din tjänst. Det är så alla tidigare lektioner har fungerat.

- **Använd när** du behöver full kontroll över loopen, anpassad middleware eller bäddar in agenten i en befintlig backend.
- **Avvägning**: du ansvarar själv för skalning, tillstånd och feltålighet.

### 2. Värdbaserade agenter (Foundry Agent Service)

Paketera din egen agentkod och ditt eget ramverk i en container. Din kod ansvarar för resonemangsloopen och orkestreringen; Foundry kör containern och tillhandahåller slutpunkten, identiteten, skalningen och observerbarheten. Detta skiljer sig från en promptagent, där Foundry också ansvarar för orkestreringen.

- **Använd när** du behöver ett eget ramverk, tillstånd, middleware eller orkestrering av flera agenter med Foundry-hanterad värdtjänst.
- **Avvägning**: du underhåller fortfarande agentlogiken och beroendena, även om Foundry hanterar värdtjänsten.

### 3. Agentarbetsflöden

Flera agenter (och verktyg) kombineras till en graf med explicit kontrollflöde — sekventiella steg, förgreningar, noder för mänskligt godkännande och beständiga kontrollpunkter som kan pausa och återupptas. Det här är Microsoft Agent Framework-funktionen **Workflows**, tillämpad i distributionsskala.

- **Använd när** en enskild uppgift omfattar flera specialiserade agenter eller kräver ett godkännandesteg mitt i flödet.
- **Avvägning**: fler komponenter att hantera; kräver observerbarhet på orkestreringsnivå.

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

Att distribuera en agent är inte en engångs-`push`. Det är en loop, och den liknar en programvarureleasecykel eftersom det är precis vad den är.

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

Huvudtanken, från [lektion 10](../10-ai-agents-production/README.md): **offlineutvärdering är en grind, inte något man lägger till i efterhand.** En ny agentversion släpps inte om den inte klarar dina utvärderingströsklar. Onlineobserverbarhet skickar sedan tillbaka fel från verkligheten till din offlinetestuppsättning. Det är hela loopen.

## Skalningsstrategier

Att skala en agent skiljer sig från att skala ett tillståndslöst webb-API, eftersom varje begäran kan utlösa flera kostsamma modell- och verktygsanrop. Fyra tekniker står för det mesta av belastningen.

**Tillståndslös hantering av begäranden.** Lagra inte tillstånd per användare i processminnet. Spara konversationstrådar i Foundrys trådlager eller en minnestjänst så att alla instanser kan hantera alla begäranden. Det här gör att du kan skala horisontellt — lägg till instanser utan klibbiga sessioner.

**Modellroutning.** Alla begäranden behöver inte din mest kapabla (och dyraste) modell. Styr enkla begäranden — avsiktsklassificering, korta faktasvar — till en liten, snabb modell och reservera den stora modellen för verkligt resonemang. Foundrys **Model Router** kan göra detta åt dig, eller så kan du själv implementera en enkel klassificerare. Du bygger gör-det-själv-versionen i labben.

**Svarscachelagring.** Många supportfrågor är nästan identiska (”hur återställer jag mitt lösenord?”). Cachelagra svar på vanliga frågor och leverera dem utan att anropa modellen alls. Även en måttlig träfffrekvens för cachen sänker kostnader och svarstid märkbart.

**Samtidighet och baktryck.** Modellprovidrar har hastighetsbegränsningar. Begränsa samtidigheten, använd nya försök med exponentiell backoff och hantera fel på ett smidigt sätt (ett köat svar som säger ”vi arbetar på det” är bättre än ett 500-fel).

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

Du kan inte driva något du inte kan se. Som vi gick igenom i lektion 10 genererar Microsoft Agent Framework **OpenTelemetry**-spårningar inbyggt — varje modellanrop, verktygsanrop och orkestreringssteg blir ett span. I produktion exporterar du dessa span till Microsoft Foundry (eller valfri OTel-kompatibel backend), så att du kan:

- Spåra ett enskilt kundklagomål från början till slut genom varje modell- och verktygsanrop.
- Följa p50-/p95-svarstid och kostnad per begäran över tid.
- Få aviseringar om toppar i felfrekvens och kostnadsavvikelser innan dina användare (eller ekonomiteamet) märker dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attribut som `customer.tier` och `routed.model` gör en vägg av spårningar till frågor som går att besvara (”routas företagskunder för ofta till den lilla modellen?”).

## Kostnadsoptimering

Kostnaden för produktionsagenter domineras av token. Tre reglage, i ordning efter påverkan:

1. **Välj en modell i rätt storlek.** En liten modell som klarar din utvärderingsgrind är nästan alltid billigare än en stor modell som också klarar den. Använd utvärdering för att *bevisa* att den lilla modellen räcker, i stället för att av försiktighet välja den största modellen som standard.
2. **Routa efter komplexitet.** Som ovan — betala för stora modeller endast för begäranden som kräver resonemang med en stor modell.
3. **Cachelagra frikostigt.** Det billigaste modell anropet är det du aldrig gör.

Utvärderingsgrindar och kostnadskontroll är samma disciplin betraktad ur två perspektiv: utvärderingen anger *kvalitetsgolvet*, medan routning och cachelagring håller kostnaden så nära det golvet som möjligt.

## Överväganden vid företagsdistribution

**Styrning.** Värdbaserade agenter ärver Foundrys RBAC, innehållssäkerhet och granskningsloggning. Ge varje agent en hanterad identitet med minsta möjliga behörighet — skrivskyddad åtkomst till kunskapsbasen, avgränsad åtkomst till API:et för ärendehantering och inget mer.

**Människa i loopen.** Vissa åtgärder är för betydelsefulla för att automatisera helt — utfärda en återbetalning, ta bort ett konto, eskalera till en juridisk avdelning. Microsoft Agent Framework stöder verktyg som **kräver godkännande**: agenten föreslår åtgärden, körningen pausas, en människa godkänner eller avvisar och arbetsflödet återupptas. Du såg grundfunktionen i [lektion 6](../06-building-trustworthy-agents/README.md); här distribuerar du den.

**MCP i produktion.** [MCP](../11-agentic-protocols/README.md) gör att agenten kan använda externa verktyg via ett standardgränssnitt. I produktion ska du behandla varje MCP-server som en obetrodd gräns: lås serverversionen, kör den med en avgränsad identitet, validera dess utdata och exponera aldrig hemligheter för den. En MCP-server är ett beroende, och beroenden måste uppdateras med säkerhetskorrigeringar, granskas och hastighetsbegränsas.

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

De här tre diagrammen — utveckling, distribution, körning — visar samma agent i tre skeden av dess livscykel. Labben som följer guidar dig genom bygget.

## Praktisk labb: En produktionsklar kundsupportagent

Öppna [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) och gå igenom den från början till slut. Du bygger en **Contoso-kundsupportagent** med alla produktionsaspekter inkopplade:

1. **Verktygsanrop** — slå upp orderstatus och öppna supportärenden.
2. **RAG** — besvara policyfrågor från en kunskapsbas (Azure AI Search, med en reservlösning i minnet så att notebooken kan köras utan en Search-resurs).
3. **Minne** — komma ihåg kunden genom samtalets olika turer.
4. **Modellroutning** — en komplexitetsklassificerare styr varje begäran till en liten eller stor modell.
5. **Svarscachelagring** — upprepade frågor besvaras från cachen.
6. **Mänskligt godkännande** — återbetalningar över en viss gräns pausas i väntan på mänskligt godkännande.
7. **Utvärderingspipeline** — en liten offlinetestuppsättning poängsätter agenten och fungerar som en releasegrind.
8. **Observerbarhet** — OpenTelemetry-spårning kring varje begäran.

### Genomgång

Notebooken är upplagd så att varje produktionsaspekt finns i ett fristående avsnitt som går att köra. Kärnan är hanteraren för begäranden med routning och cachelagring:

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

Läs varje rad — notebooken håller medvetet grundfunktionerna små, så att inget döljs bakom ett ramverksanrop.

## Validera en distribuerad agent med röktester

Utvärderingsgrinden ovan körs *offline* mot ditt agentobjekt. När agenten väl är distribuerad som en värdbaserad agent behöver du ytterligare en, ännu billigare kontroll: **svarar den distribuerade slutpunkten faktiskt?**

Att en distribution lyckas bevisar bara att kontrollplanet har godkänt definitionen – det bevisar inte att agenten svarar. Ett saknat beroende, felaktig modellroutning eller en utgången anslutning kan ge en grön distribution som inte returnerar något. Ett **röktest** upptäcker det på några sekunder vid varje distribution, utan kostnaden för en fullständig utvärdering.

Det här arkivet innehåller en färdig pipeline för röktester som bygger på [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) innehåller prompter och påståenden att verifiera för Contosos supportagent (policybaserade svar med förankring, en ordersökning, att hålla sig till ämnet och kontinuitet mellan meddelanden i flera turer). Kataloger för andra lektioners agenter finns bredvid den – se [`tests/README.md`](../tests/README.md).
- **Arbetsflöde** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loggar in med Azure OIDC och skickar varje prompt via POST till agentens Responses-slutpunkt. Jobbet misslyckas om något påstående inte uppfylls.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kör den från fliken **Actions** när agenten har distribuerats, och ange Foundry-projektets slutpunkt och agentens namn. Den federerade identiteten anropar slutpunkten utan att ändra agenten: tilldela den rollen **Foundry Agent Consumer** för agenten, eller för projektet om du vill testa flera agenter. Tänk på lagren som en pyramid: röktester kontrollerar (om den går att nå och svarar,) körs vid varje distribution, offlineutvärdering kontrollerar (om den är tillräckligt bra för att lanseras,) körs före befordran, och onlineutvärdering kontrollerar (hur den presterar i verkliga förhållanden) och körs kontinuerligt.

## Kunskapskontroll

Testa dina kunskaper innan du går vidare till uppgiften.

**1. Ungefär hur stor del av en produktionsagent utgörs av ”modellen”, och vad består resten av?**

<details>
<summary>Svar</summary>

Modellen är en mindre del av systemet – ofta anges den utgöra omkring 20 %. Resten är det operativa skelettet: värdskap och versionshantering, identitet och RBAC, externt lagrat tillstånd, felhantering, kostnadsspårning, utvärdering och kontroller med mänsklig inblandning. Att ta en agent till produktion handlar till största delen om att bygga allt *runt* resonemangsslingan.
</details>

**2. När skulle du välja en Hosted Agent framför en agent som körs hos klienten?**

<details>
<summary>Svar</summary>

Välj en Hosted Agent när du vill behålla ditt eget ramverk och din egen resonemangsslinga, samtidigt som Foundry hanterar containerhosting, slutpunkten, skalning, identitet och observerbarhet. Du underhåller fortfarande din kod och dina beroenden. Välj en agent som körs hos klienten när koden måste ligga kvar i din egen applikationsprocess. Välj en promptagent när du även vill att Foundry ska hantera orkestreringen.
</details>

**3. Varför måste en skalbar agent vara tillståndslös i sitt eget processminne?**

<details>
<summary>Svar</summary>

Då kan vilken instans som helst hantera vilken förfrågan som helst, vilket möjliggör horisontell skalning utan sessionsbindning. Konversationstillstånd per användare lagras externt i en trådlagring eller minnestjänst. Om tillståndet låg i processminnet skulle du förlora det vid omstart och inte kunna fördela belastningen fritt.
</details>

**4. Vilket problem löser modellroutning, och hur hänger den ihop med utvärdering?**

<details>
<summary>Svar</summary>

Routning skickar enkla förfrågningar till en liten, billig och snabb modell och reserverar den stora modellen för verkligt resonemang. Det ger kontroll över både svarstid och kostnad. Sambandet med utvärdering är att det är utvärderingen som *visar* att den lilla modellen är tillräckligt bra för en viss typ av förfrågningar – att routa utan utvärdering är att gissa.
</details>

**5. Vad är en ”utvärderingsgrind” och var i livscykeln finns den?**

<details>
<summary>Svar</summary>

En utvärderingsgrind kör en offline-testuppsättning mot en ny agentversion och blockerar distributionen om inte godkännandegraden överstiger en tröskel. Den ligger mellan ”version” och ”distribution” i livscykeln och gör kvalitet till ett villkor för lansering, i stället för något man kontrollerar efteråt.
</details>

**6. Varför bör en MCP-server betraktas som en obetrodd gräns i produktion?**

<details>
<summary>Svar</summary>

Eftersom den är ett externt beroende som agenten anropar. Du bör låsa dess version, köra den med en begränsad identitet, validera dess utdata, begränsa dess anropsfrekvens och aldrig exponera hemligheter för den – samma disciplin som du tillämpar på alla tredjepartsberoenden. Dess utdata påverkar agentens resonemang, så att lita på dem utan validering innebär en säkerhetsrisk.
</details>

**7. Vilken enskild förändring brukar ha störst påverkan på produktionsagentens kostnad, och varför?**

<details>
<summary>Svar</summary>

Välj en modell med rätt storlek – använd den minsta modellen som fortfarande klarar utvärderingsgrinden. Kostnaden domineras av token, och en mindre modell som uppfyller kvalitetskraven är nästan alltid billigare än en större. Cachelagring och routning minskar kostnaden ytterligare, men valet av rätt grundmodell har störst direkt effekt.
</details>

**8. Vilken roll spelar span-attribut som `customer.tier` och `routed.model` för observerbarheten?**

<details>
<summary>Svar</summary>

De omvandlar råa spårningar till frågor om verksamheten som går att besvara. Utan attribut har du en vägg av span. Med dem kan du fråga ”routas företagskunder för ofta till den lilla modellen?” eller ”vilken modell hanterar våra långsammaste förfrågningar?”. Attribut gör att du kan dela upp telemetrin efter de dimensioner som är viktiga för din verksamhet.
</details>

## Uppgift

Ta supportagenten från laborationen och gör den mer robust för ett specifikt scenario: **en supportagent för prenumerationsfakturering hos ett SaaS-företag.**

Din inlämning ska:

1. **Ersätt verktygen** med sådana som är relevanta för fakturering: `get_subscription_status`, `get_invoice`och `issue_credit` (krediter över $50 $ kräver mänskligt godkännande).
2. **Lägg till tre RAG-dokument** som täcker företagets återbetalningspolicy, faktureringscykel och uppsägningspolicy.
3. **Utöka utvärderingsuppsättningen** till minst åtta fall, inklusive minst två som *ska* utlösa vägen för mänskligt godkännande, och bekräfta att utvärderingsgrinden godkänner eller underkänner korrekt.
4. **Lägg till en kostnadsrapport**: som efter att tio blandade frågor har körts genom agenten visar hur många som gick till den lilla modellen, hur många som gick till den stora modellen och hur många som besvarades från cachen.

Skriv ett kort stycke (i en Markdown-cell) där du förklarar vilken regel för modellroutning du valde och hur du skulle validera den med verklig trafik. Det finns inget enda rätt svar – bedömningen gäller om produktionsaspekterna har kopplats samman på ett genomtänkt sätt.

## Sammanfattning

I den här lektionen tog du en agent från prototyp till produktion med Microsoft Foundry:

- Steget till produktion handlar till största delen om **det operativa skelettet** runt modellen – värdskap, identitet, tillstånd, felhantering, kostnad, kvalitet och förtroende.
- Du lärde dig de tre **distributionsmönstren** – klientvärdbaserade agenter, Hosted Agents och Agent Workflows – och när de passar.
- Du gick igenom **agentens livscykel**, där offline **utvärdering fungerar som en lanseringsgrind** och onlineobserverbarhet för tillbaka fel till testuppsättningen.
- Du tillämpade **skalningsstrategier** – tillståndslös utformning, modellroutning, cachelagring och begränsad samtidighet – och kopplade dem till **kostnadsoptimering.**.
- Du införde **företagskontroller**: RBAC, godkännande med mänsklig inblandning och MCP-integration som är säker för produktion.
- Du byggde en **produktionsklar kundsupportagent** som kopplar samman alla dessa aspekter i kod som går att köra.

Nästa lektion tar motsatt riktning: i stället för att skala upp agenter till molnet tar du dem *ner* till en enda utvecklardator och kör dem helt lokalt.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation för Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Översikt över Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Föregående lektion

[Bygga agenter som använder datorn (CUA)](../15-browser-use/README.md)

## Nästa lektion

[Skapa lokala AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->