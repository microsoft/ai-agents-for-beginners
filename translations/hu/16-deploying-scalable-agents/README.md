# Skálázható ügynökök üzembe helyezése a Microsoft Foundry használatával

![Skálázható ügynökök üzembe helyezése](../../../translated_images/hu/lesson-16-thumbnail.d78cace536bc5d50.webp)

A kurzus eddigi részében olyan ügynököket építettél, amelyek a laptopodon, egy jegyzetfüzetben futnak, és amelyeket a `az login` valamint néhány környezeti változó vezérel. Ez pontosan a megfelelő módja a tanulásnak. Viszont nem így érdemes működtetni egy ügynököt, amelytől ügyfelek ezrei függenek hajnali 3-kor.

Ez a lecke azt a különbséget járja körül, amely aközött van, hogy „az én gépemen működik”, illetve hogy „éles környezetben is megbízhatóan és megfizethetően működik”. Ezt a különbséget a **Microsoft Foundry** és a **Microsoft Foundry Agent Service**, használatával hidaljuk át: egy valódi ügyfélszolgálati ügynököt építünk, amely eszközökkel, visszakereséssel, memóriával, kiértékeléssel és monitorozással rendelkezik.

## Bevezetés

Ebben a leckében a következőket vesszük át:

- A különbség a **prototípusügynök** és az **üzembe helyezett ügynök**, között, valamint hogy az átállás miért szól nagyrészt mindenről, ami *a modellen* kívül van.
- **Üzembe helyezési minták** ügynökökhöz: ügyféloldalon futó, szolgáltatásoldalon futó (hosztolt ügynökök), valamint munkafolyamatok által vezérelt ügynökök.
- Az ügynökök **életciklusa** a Microsoft Foundryban: létrehozás, verziókezelés, üzembe helyezés, kiértékelés, megfigyelés és kivezetés.
- **Skálázási stratégiák**: modellútválasztás, gyorsítótárazás, párhuzamosság és állapot nélküli kialakítás.
- **Megfigyelhetőség** az OpenTelemetry és a Foundry nyomkövetése segítségével.
- **Költségoptimalizálás** modellválasztással, útválasztással és kiértékelési kapukkal.
- **Vállalati szempontok**: irányítás, emberi jóváhagyás és MCP-kiszolgálók biztonságos éles környezetben történő futtatása.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan:

- válaszd ki a megfelelő üzembe helyezési mintát egy adott ügynöki feladathoz.
- helyezz üzembe ügynököt a Microsoft Foundry Agent Service-ben úgy, hogy verziózott, irányított és megfigyelhető legyen.
- műszerezd fel az ügynököt nyomkövetéshez, és állíts be olyan kiértékelési folyamatot, amely minden kiadás előtt lefut.
- alkalmazz modellútválasztást és gyorsítótárazást a késleltetés és a költség kordában tartására nagy léptékben.
- adj hozzá emberi jóváhagyási kaput a nagy kockázatú műveletekhez, és integrálj MCP-kiszolgálót éles környezetben is biztonságos módon.

## Előfeltételek

Ez a lecke feltételezi, hogy elvégezted a korábbi leckéket, és magabiztosan használod a következőket:

- Ügynökök építése a [Microsoft Agent Frameworkkel](../14-microsoft-agent-framework/README.md) (14. lecke).
- [Eszközhasználat](../04-tool-use/README.md) (4. lecke) és [ügynökalapú RAG](../05-agentic-rag/README.md) (5. lecke).
- [Ügynökmemória](../13-agent-memory/README.md) (13. lecke) és [Ügynökprotokollok / MCP](../11-agentic-protocols/README.md) (11. lecke).
- [Megfigyelhetőség és kiértékelés](../10-ai-agents-production/README.md) (10. lecke) — ez a lecke közvetlenül erre épül.

Szükséged lesz továbbá a következőkre:

- Egy **Azure-előfizetés** és egy **Microsoft Foundry-projekt** legalább egy üzembe helyezett csevegőmodellel.
- Az **Azure CLI** bejelentkezve a projekt könyvtárába, a projektre érvényes **Foundry User** szerepkörrel. Kövesd a [kurzus beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ és a tárházban szereplő csomagok [`requirements.txt`](../../../requirements.txt).

Egy üzembe helyezés és a memóriában tárolt szabályzatadatok elegendők az egész jegyzetfüzethez. Két útválasztási szint kipróbálásához állítsd be a `AZURE_AI_SMALL_MODEL` és a `AZURE_AI_LARGE_MODEL` értékét ugyanabban a projektben lévő tényleges üzembehelyezési neveknek, például `gpt-6-luna` az alacsonyabb szinthez, és `gpt-5-mini` a magasabb szinthez. Választás előtt ellenőrizd a [Foundry-modellek kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Az opcionális Azure AI Search használatához add meg mindkettőt: a `AZURE_SEARCH_SERVICE_ENDPOINT` és egy csak olvasásra jogosító lekérdezési kulcsot a `AZURE_SEARCH_API_KEY`helyen. A meglévő indexnek, (`contoso-policies`vagy a `AZURE_SEARCH_INDEX_NAME`) indexnek kereshető szabályzatszöveget kell tartalmaznia, és azt egy lekérdezhető `content` mezőben kell visszaadnia. A jegyzetfüzet lekérdezi az indexet, de nem hozza létre és nem tölti fel.

## A prototípustól az éles környezetig: mi változik valójában?

A prototípusügynök és az éles ügynök ugyanazt az alapvető ciklust használja: gondolkodás, eszközhívás, válaszadás. A ciklus köré épülő minden más változik. Egy éles ügynöknek talán csak 20%-át teszi ki a modell; a fennmaradó 80% az üzemeltetési váz.

| Szempont | Prototípus | Éles környezet |
| --- | --- | --- |
| **Üzemeltetés** | A jegyzetfüzetedben fut | Hosztolt szolgáltatásként fut, verziózva és fokozatosan bevezetve |
| **Identitás** | A saját `az login` tokened | Felügyelt identitás, hatókörre korlátozott RBAC-hozzáféréssel |
| **Állapot** | Memóriában van, újraindításkor elveszik | Külső tárolóba (szálak tárolója, memóriaszolgáltatás) |
| **Hiba** | Látod a veremnyomot | Újrapróbálkozások, tartalékmegoldások, holtbetűsor, riasztások |
| **Költség** | „Csak néhány cent” | Kérésenként nyomon követve, útválasztva, gyorsítótárazva, költségkerethez kötve |
| **Minőség** | Ránézésre ellenőrzöd a kimenetet | Minden kiadás előtt automatikusan kiértékelve |
| **Bizalom** | Minden műveletet te hagysz jóvá | Szabályzat + emberi felügyelet a kockázatos műveleteknél |

Tartsd szem előtt ezt a táblázatot. Az alábbi szakaszok mindegyike a sorok egyikéhez kapcsolódik.

## Ügynökök üzembe helyezési mintái

Három mintát fogsz használni, gyakran egymással kombinálva.

Az éles környezethez használt futtatókörnyezet kiválasztása előtt hasonlítsd össze a [Microsoft ügynöktípusainak áttekintését a 2. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Válassz Foundry promptügynököt, ha elegendő a modell, az utasítások és az eszközök együttese; hosztolt ügynököt pedig akkor, ha saját keretrendszerre, állapotra, middleware-re vagy többügynökös összehangolásra van szükséged. A Microsoft Copilot-harnesszel futó promptügynök (előzetes verziója) felügyelt, többlépéses fájl-, eszköz- és készségkezelést biztosít, de a Microsoft nem javasolja ezt az előzetes verziót éles munkaterhelésekhez. A harness egy futtatókörnyezeti választás promptügynökhöz, nem különálló ügynöktípus.

### 1. Ügyféloldalon futó ügynökök

Az ügynökobjektum a *saját* alkalmazásfolyamatodban található. A kódod közvetlenül meghívja a modell szolgáltatóját; a gondolkodási ciklus a szolgáltatásodban fut. Az összes korábbi lecke így működött.

- **Akkor használd, ha** teljes irányítást szeretnél a ciklus felett, egyéni middleware-re van szükséged, vagy egy meglévő háttérrendszerbe ágyazod be az ügynököt.
- **Kompromisszum**: a skálázásról, az állapotról és a hibatűrésről neked kell gondoskodnod.

### 2. Hosztolt ügynökök (Foundry Agent Service)

Csomagold konténerbe a saját ügynökkódodat és keretrendszeredet. A kódod kezeli a gondolkodási ciklust és az összehangolást; a Foundry futtatja a konténert, és biztosítja a végpontot, az identitást, a skálázást és a megfigyelhetőséget. Ez eltér a promptügynöktől, amelynél a Foundry az összehangolást is kezeli.

- **Akkor használd, ha** saját keretrendszerre, állapotra, middleware-re vagy többügynökös összehangolásra van szükséged, Foundry által kezelt hosztolással.
- **Kompromisszum**: az ügynöklogikát és a függőségeket továbbra is neked kell karbantartanod, még ha a hosztolást a Foundry kezeli is.

### 3. Ügynöki munkafolyamatok

Több ügynök (és eszköz) épül explicit vezérlési folyamatú gráfba: szekvenciális lépések, elágazások, emberi jóváhagyási csomópontok és tartós ellenőrzőpontok, ahol a folyamat szüneteltethető és folytatható. Ez a Microsoft Agent Framework **Workflows** képessége, üzembe helyezési léptékben alkalmazva.

- **Akkor használd, ha** egy feladat több specializált ügynökre terjed ki, vagy a folyamat közben jóváhagyási lépésre van szükség.
- **Kompromisszum**: több mozgó alkatrész; az összehangolási szintű megfigyelhetőséget is meg kell oldani.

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

## Az ügynök életciklusa a Microsoft Foundryban

Az ügynök üzembe helyezése nem egyszeri `push`művelet. Ciklusról van szó, amely nagyon hasonlít egy szoftverkiadási ciklusra, mert pontosan az is.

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

A kulcsfontosságú gondolat, amelyet a [10. leckéből](../10-ai-agents-production/README.md): **hozunk át: az offline kiértékelés kapu, nem utólagos gondolat.** Az ügynök új verziója nem kerül kiadásra, amíg el nem éri a kiértékelési küszöbértékeket. Az online megfigyelhetőség ezután visszavezeti a valós hibákat az offline tesztkészletbe. Ez alkotja a teljes ciklust.

## Skálázási stratégiák

Egy ügynök skálázása eltér egy állapot nélküli webes API skálázásától, mert minden kérés több költséges modell- és eszközhívást is kiválthat. Négy technika végzi a munka nagy részét.

**Állapot nélküli kérések kezelése.** Ne tárolj felhasználónkénti állapotot a folyamat memóriájában. A beszélgetési szálakat a Foundry száltárolójában vagy egy memóriaszolgáltatásban tárold, így bármely példány kezelhet bármilyen kérést. Ez teszi lehetővé a horizontális skálázást: több példányt adhatsz hozzá anélkül, hogy munkameneteket kellene egy példányhoz kötni.

**Modellútválasztás.** Nem minden kéréshez kell a legnagyobb képességű (és legdrágább) modell. Az egyszerű kéréseket – például a szándék besorolását és a rövid, tényszerű válaszokat – irányítsd egy kicsi, gyors modellhez, a nagy modellt pedig tartsd fenn a tényleges következtetést igénylő feladatokra. A Foundry **Model Router** ezt elvégezheti helyetted, de te magad is megvalósíthatsz egy egyszerű osztályozót. A laborban a saját változatodat fogod elkészíteni.

**Válaszok gyorsítótárazása.** Sok ügyfélszolgálati kérdés csaknem azonos („Hogyan állíthatom vissza a jelszavamat?”). A gyakori kérdésekre adott válaszokat gyorsítótárazd, és szolgáld ki őket anélkül, hogy egyáltalán meghívnád a modellt. Már egy mérsékelt gyorsítótár-találati arány is érezhetően csökkenti a költséget és a késleltetést.

**Párhuzamosság és torlódáskezelés.** A modell-szolgáltatóknak sebességkorlátaik vannak. Korlátozd a párhuzamosságot, használj exponenciális várakozással végzett újrapróbálkozásokat, és kezeld elegánsan a hibákat (egy sorban álló „már dolgozunk rajta” válasz jobb, mint egy 500-as hiba).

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

## Megfigyelhetőség éles környezetben

Azt nem tudod üzemeltetni, amit nem látsz. A 10. leckében bemutatottak szerint a Microsoft Agent Framework natív módon bocsát ki **OpenTelemetry** nyomkövetéseket: minden modellhívás, eszközhívás és összehangolási lépés egy-egy spannek felel meg. Éles környezetben ezeket a spanneket a Microsoft Foundryba (vagy bármely OTel-kompatibilis háttérrendszerbe) exportálhatod, így a következőket teheted:

- Végigkövethetsz egy ügyfélpanaszt az elejétől a végéig, minden modell- és eszközhíváson keresztül.
- Nyomon követheted az időbeli p50-es/és p95-ös késleltetést, valamint a kérésenkénti költséget.
- Riasztást állíthatsz be a hibaarány megugrására és a költségek rendellenességeire, mielőtt a felhasználóid (vagy a pénzügyi csapatod) észrevenné őket.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Az olyan attribútumok, mint a `customer.tier` és a `routed.model` teszik a nyomkövetések hosszú sorát megválaszolható kérdések forrásává („Túl gyakran irányítjuk az üzleti ügyfeleket a kisebb modellhez?”).

## Költségoptimalizálás

Az éles ügynökök költségét leginkább a tokenek határozzák meg. Három eszköz áll rendelkezésre, a hatásuk szerinti sorrendben:

1. **Válassz megfelelő méretű modellt.** Egy olyan kis modell, amely átmegy a kiértékelési kapun, szinte mindig olcsóbb egy olyan nagynál, amely szintén átmegy. A kiértékeléssel *bizonyítsd be,* hogy a kis modell is elég jó, ahelyett, hogy óvatosságból automatikusan a legnagyobbat választanád.
2. **Útválasztás a feladat összetettsége alapján.** Ahogy fentebb is: csak azoknál a kéréseknél fizess nagy modellre jellemző árat, amelyekhez nagy modell szintű következtetés kell.
3. **Használj bőséges gyorsítótárazást.** A legolcsóbb modellhívás az, amelyet el sem indítasz.

A kiértékelési kapuk és a költségszabályozás ugyanannak a gyakorlatnak két nézőpontja: a kiértékelés megadja a *minőségi minimumot*, az útválasztás és a gyorsítótárazás pedig a lehető legközelebb tart ehhez a minimumhoz *költség* szempontjából.

## Vállalati üzembe helyezési szempontok

**Irányítás.** A hosztolt ügynökök öröklik a Foundry RBAC-beállításait, tartalombiztonsági funkcióit és naplózási képességét. Minden ügynöknek adj felügyelt identitást, a szükséges legkisebb jogosultsággal: csak olvasási hozzáférést a tudásbázishoz, korlátozott hozzáférést a jegykezelő API-hoz, és semmi többet.

**Emberi felügyelet.** Vannak olyan, komoly következményekkel járó műveletek, amelyeket nem szabad teljesen automatizálni: például a pénzvisszatérítés, egy fiók törlése vagy egy ügy jogi csapathoz továbbítása. A Microsoft Agent Framework támogatja a **jóváhagyást igénylő** eszközöket: az ügynök javaslatot tesz a műveletre, a végrehajtás szünetel, egy ember jóváhagyja vagy elutasítja azt, majd a munkafolyamat folytatódik. Az alapvető megoldást a [6. leckében](../06-building-trustworthy-agents/README.md)láthattad; itt üzembe helyezed.

**MCP éles környezetben.** [Az MCP](../11-agentic-protocols/README.md) lehetővé teszi, hogy az ügynököd szabványos felületen keresztül használjon külső eszközöket. Éles környezetben minden MCP-kiszolgálót kezelj nem megbízható határként: rögzítsd a kiszolgáló verzióját, korlátozott jogosultságú identitással futtasd, ellenőrizd a kimenetét, és soha ne tegyél elérhetővé számára titkokat. Az MCP-kiszolgáló függőség, a függőségeket pedig frissíteni, auditálni és sebességkorlátozni kell.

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

Ez a három diagram – fejlesztés, üzembe helyezés, futásidő – ugyanazt az ügynököt mutatja életének három szakaszában. A következő labor végigvezet a megépítésén.

## Gyakorlati labor: éles használatra kész ügyfélszolgálati ügynök

Nyisd meg a [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) jegyzetfüzetet, és haladj végig rajta az elejétől a végéig. Egy **Contoso ügyfélszolgálati ügynököt** állítasz össze, amelyben minden éles környezethez kapcsolódó szempont megvalósul:

1. **Eszközhívás** — rendelési állapot lekérdezése és támogatási jegyek megnyitása.
2. **RAG** — szabályzati kérdések megválaszolása egy tudásbázisból (Azure AI Search használatával, memóriában tárolt tartalékadatokkal, hogy a jegyzetfüzet Search-erőforrás nélkül is fusson).
3. **Memória** — az ügyfél megjegyzése a beszélgetés fordulói között.
4. **Modellútválasztás** — egy összetettséget osztályozó komponens minden kérést egy kis vagy nagy modellhez irányít.
5. **Válaszok gyorsítótárazása** — az ismétlődő kérdések kiszolgálása a gyorsítótárból.
6. **Emberi jóváhagyás** — minden pénzvisszatérítést megállít a döntésig, a küszöbérték feletti visszatérítéseket pedig egy személynek kell jóváhagynia.
7. **Kiértékelési folyamat** — egy kis offline tesztkészlet pontozza az ügynököt, és kiadási kapuként működik.
8. **Megfigyelhetőség** — OpenTelemetry-nyomkövetés minden kérés körül.

### Útmutató

A jegyzetfüzet felépítése olyan, hogy minden éles környezethez kapcsolódó szempont külön, önállóan futtatható szakaszt kapjon. A középpontjában az útválasztást és gyorsítótárazást kombináló kéréskezelő áll:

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

A kiadást védő kiértékelési kapu így néz ki:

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

Olvasd el az összes sort: a jegyzetfüzet szándékosan egyszerű alapmegoldásokat használ, hogy semmi ne rejtőzzön el egy keretrendszerhívás mögött.

## Üzembe helyezett ügynök ellenőrzése smoke tesztekkel

A fenti értékelési kapu *offline* futtatja az ügynökobjektumodon. Miután az ügynök Hosted Agentként üzembe van helyezve, még egy, ennél is olcsóbb ellenőrzésre van szükséged: **valóban válaszol-e az üzembe helyezett végpont?**

A „sikeres” üzembe helyezés csupán azt bizonyítja, hogy a vezérlősík elfogadta a definíciót — azt nem, hogy az ügynök válaszol is. Egy hiányzó függőség, hibás modellútválasztás vagy lejárt kapcsolat mellett a telepítés zöldnek látszhat, mégsem ad választ. Egy **smoke teszt** másodpercek alatt észreveszi ezt minden üzembe helyezéskor, egy teljes értékelés költsége nélkül.

Ez a tároló egy használatra kész, a következőre épülő smoke tesztelési folyamatot tartalmaz: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **A katalógus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) utasításokat és ellenőrzéseket tartalmaz a Contoso ügyfélszolgálati ügynökéhez (szabályzatokon alapuló válaszokhoz, rendeléskereséshez, a témánál maradáshoz és többfordulós beszélgetések folytonosságához). Más leckék ügynökeihez tartozó katalógusok is vannak mellette — lásd [`tests/README.md`](../tests/README.md).
- **A munkafolyamat** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC használatával jelentkezik be, majd minden utasítást POST kéréssel elküld az ügynök Responses végpontjára; ha bármely ellenőrzés sikertelen, a feladatot is sikertelenként jelöli.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Az **Actions** lapon indítsd el, miután ügynököd üzembe helyezted; add meg a Foundry-projekt végpontját és az ügynök nevét. A föderált identitás az ügynök módosítása nélkül hívja meg a végpontot: add meg neki a **Foundry Agent Consumer** szerepkört az ügynökön, vagy a projekten, ha több ügynököt szeretnél tesztelni. Gondolj a rétegekre piramisként: a smoke tesztek azt ellenőrzik, hogy (elérhető és válaszol-e;) minden üzembe helyezéskor futnak, az offline értékelés pedig arra válaszol, hogy (elég jó-e az élesítéshez;) az előléptetés előtt fut, az online értékelés pedig azt figyeli, hogy (hogyan teljesít éles környezetben;) folyamatosan fut.

## Ellenőrző kérdések

Ellenőrizd a tudásodat a feladat elvégzése előtt.

**1. Körülbelül mekkora része egy éles ügynöknek „a modell”, és miből áll a többi rész?**

<details>
<summary>Válasz</summary>

A modell a rendszer kisebb részét teszi ki — gyakran körülbelül 20%-ra becsülik. A többi az üzemeltetési váz: üzemeltetés és verziókezelés, identitás és RBAC, külső tárolású állapot, hibakezelés, költségkövetés, értékelés és emberi felügyeletet biztosító vezérlők. Az éles környezetbe lépés főként arról szól, hogy felépítsünk mindent, ami *a* következtetési ciklust körülveszi.
</details>

**2. Mikor választanál Hosted Agentet az ügyfél által üzemeltetett ügynök helyett?**

<details>
<summary>Válasz</summary>

Akkor válassz Hosted Agentet, ha meg szeretnéd tartani a saját keretrendszeredet és következtetési ciklusodat, miközben a Foundry kezeli a konténer üzemeltetését, a végpontot, a skálázást, az identitást és a megfigyelhetőséget. A kódot és a függőségeket továbbra is te tartod karban. Akkor válassz ügyfél által üzemeltetett megoldást, ha a kódnak a saját alkalmazásfolyamatodban kell maradnia; promptügynököt pedig akkor, ha azt szeretnéd, hogy a Foundry kezelje a vezénylést is.
</details>

**3. Miért kell egy skálázható ügynöknek állapotmentesnek lennie a saját folyamatmemóriájában?**

<details>
<summary>Válasz</summary>

Így bármelyik példány kezelhet bármilyen kérést, ami lehetővé teszi a horizontális skálázást rögzített munkamenetek nélkül. A felhasználónkénti beszélgetési állapot külső tárolóba, például száltárolóba vagy memóriaszolgáltatásba kerül. Ha az állapot a folyamatmemóriában lenne, újraindításkor elveszne, és a terhelést sem lehetne szabadon elosztani.
</details>

**4. Milyen problémát old meg a modellútválasztás, és hogyan kapcsolódik az értékeléshez?**

<details>
<summary>Válasz</summary>

Az útválasztás az egyszerű kéréseket egy kicsi, olcsó és gyors modellhez küldi, míg a nagy modellt valódi következtetést igénylő esetekre tartja fenn, így szabályozza a késleltetést és a költségeket. Az értékeléshez azért kapcsolódik, mert az értékelés *bizonyítja* be, hogy a kis modell megfelelő az adott kéréstípushoz — értékelés nélkül az útválasztás csak találgatás.
</details>

**5. Mi az az „értékelési kapu”, és hol helyezkedik el az életciklusban?**

<details>
<summary>Válasz</summary>

Az értékelési kapu offline tesztkészletet futtat az ügynök új verzióján, és blokkolja az üzembe helyezést, ha az átmenési arány nem éri el a küszöbértéket. Az életciklusban a „verzió” és az „üzembe helyezés” közé kerül, így a minőség a kiadás előfeltétele lesz, nem pedig olyasmi, amit csak az élesítés után ellenőrzöl.
</details>

**6. Miért kell az MCP-kiszolgálót nem megbízható határként kezelni éles környezetben?**

<details>
<summary>Válasz</summary>

Mert az ügynök által meghívott külső függőség. Rögzítened kell a verzióját, korlátozott hatókörű identitással kell futtatnod, ellenőrizned kell a kimeneteit, korlátoznod kell a hívási gyakoriságát, és soha nem szabad titkokat felfedned előtte — ugyanazt a fegyelmet kell alkalmaznod, mint bármely harmadik féltől származó függőség esetén. A kimenetei bekerülnek az ügynök következtetési folyamatába, ezért az ellenőrzés nélküli bizalom biztonsági kockázatot jelent.
</details>

**7. Melyik egyetlen változtatásnak van általában a legnagyobb hatása az éles ügynök költségére, és miért?**

<details>
<summary>Válasz</summary>

A megfelelő méretű modell kiválasztása — a legkisebb modell használata, amely még átmegy az értékelési kapun. A költséget elsősorban a tokenek határozzák meg, és a minőségi követelményt teljesítő kisebb modell szinte mindig olcsóbb egy nagyobbnál. A gyorsítótárazás és az útválasztás tovább csökkenti a költséget, de a megfelelő alapmodell kiválasztásának van a legnagyobb közvetlen hatása.
</details>

**8. Milyen szerepet töltenek be a span attribútumok, például a `customer.tier` és `routed.model` a megfigyelhetőségben?**

<details>
<summary>Válasz</summary>

A nyers trace-eket üzleti kérdésekké alakítják, amelyekre választ kaphatsz. Attribútumok nélkül csak spanek falát látod; velük viszont megkérdezheted például, hogy „túl gyakran irányítjuk-e a vállalati ügyfeleket a kis modellhez?” vagy „melyik modell kezeli a leglassabb kéréseinket?”. Az attribútumokkal a működésed szempontjából fontos dimenziók szerint bonthatod fel a telemetriai adatokat.
</details>

## Feladat

Vedd a laborban készített ügyfélszolgálati ügynököt, és tedd alkalmassá egy konkrét esetre: **egy SaaS-vállalat előfizetési számlázással foglalkozó ügyfélszolgálati ügynökéhez.**

A beadandónak a következőket kell tartalmaznia:

1. **Cseréld le az eszközöket** számlázáshoz kapcsolódó eszközökre: `get_subscription_status`, `get_invoice`, valamint `issue_credit` (az 50 feletti jóváírásokhoz $emberi jóváhagyás szükséges).
2. **Adj hozzá három RAG-dokumentumot** a vállalat visszatérítési szabályzatáról, számlázási ciklusáról és lemondási szabályzatáról.
3. **Bővítsd az értékelési készletet** legalább nyolc esetre, köztük legalább kettővel, amelyeknek *kellene* elindítaniuk az emberi jóváhagyási folyamatot, majd ellenőrizd, hogy az értékelési kapu megfelelően engedélyez vagy utasít el.
4. **Készíts egy költségjelentést**: miután tíz vegyes lekérdezést futtattál az ügynökön; írd ki, hogy hányat kezelt a kis modell, hányat a nagy modell, és hányat szolgált ki a gyorsítótár.

Írj egy rövid bekezdést (egy Markdown-cellában) amelyben elmagyarázod, milyen modellútválasztási szabályt választottál, és hogyan ellenőriznéd valódi forgalommal. Nincs egyetlen helyes válasz — azt értékeljük, hogy az éles környezet szempontjai következetesen össze vannak-e kapcsolva.

## Összefoglalás

Ebben a leckében a Microsoft Foundry segítségével prototípusból éles környezetben használható ügynökké alakítottál egy ügynököt:

- Az éles használatra való átállás főként az ügynök **üzemeltetési vázáról** szól — az üzemeltetésről, az identitásról, az állapotról, a hibakezelésről, a költségekről, a minőségről és a bizalomról.
- Megismerted a három **üzembe helyezési mintát** — az ügyfél által üzemeltetett megoldást, a Hosted Agenteket és az Agent Workflow-kat —, valamint azt, hogy mikor melyik a megfelelő.
- Végigjártad az **ügynök életciklusát**, amelyben az offline **értékelés kiadási kapuként működik** az online megfigyelhetőség pedig visszavezeti a hibákat a tesztkészletbe.
- Alkalmaztál **skálázási stratégiákat** — állapotmentes tervezést, modellútválasztást, gyorsítótárazást és korlátozott párhuzamosságot —, és összekapcsoltad őket a **költségoptimalizálással**.
- Beépítettél **nagyvállalati vezérlőket**: az RBAC-et, az emberi felügyeletű jóváhagyást és az éles használatra biztonságos MCP-integrációt.
- Létrehoztál egy **éles használatra kész ügyfélszolgálati ügynököt** amely az összes ilyen szempontot futtatható kódban egyesíti.

A következő lecke az ellenkező irányú utat járja be: az ügynökök felhőbeli felskálázása helyett a gépedre *hozod* őket, és teljes egészében helyben futtatod.

## További források

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentáció</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">A Microsoft Foundry Agent Service áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Készen állsz az élesítésre?

Megismerted az éles ügynök körüli üzemeltetési vázat: az üzembe helyezési mintákat, az értékelési kapukat, a megfigyelhetőséget, a költségszabályozást és a nagyvállalati védelmi intézkedéseket. A 17. és 18. lecke a helyi ügynökökkel és az ügynökök biztonságával folytatja a kurzust. Ha külön, elejétől a végéig tartó éles környezetbe vezető folyamatot keresel, amely egyetlen ügynökön mutatja be ezeket a gyakorlatokat, tekintsd meg ezt:

**[AI-ügynökök létrehozása a nulláról az éles használatig](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** sorrendben végigkövethető, egyetlen példán keresztül: egy **fejlesztői betanító ügynök**. amelyet végigvezet a teljes életcikluson:

- **Tervezd meg**, majd **építsd fel** a Microsoft Agent Framework használatával.
- **Értékeld** a Microsoft Foundryban — ugyanazzal a kiadási kapura épülő megközelítéssel, amelyet ebben a leckében alkalmaztál.
- **Helyezd üzembe** Hosted Agentként, és készítsd fel az éles használatra: irányítás, memória, MCP-alapú eszköztár és A2A.

A kurzus egyetlen ügynök teljes életciklusán keresztül kapcsolja össze az itt tárgyalt éles környezeti szempontokat.

## Előző lecke

[Számítógép-használó ügynökök létrehozása (CUA)](../15-browser-use/README.md)

## Következő lecke

[Helyi AI-ügynökök létrehozása](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->