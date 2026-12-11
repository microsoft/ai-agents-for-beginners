# Skálázható ügynökök üzembe helyezése a Microsoft Foundryval

![Skálázható ügynökök üzembe helyezése](../../../translated_images/hu/lesson-16-thumbnail.d78cace536bc5d50.webp)

A kurzus eddigi részében olyan ügynököket készítettél, amelyek a laptopodon, egy jegyzetfüzetben futnak, és a vezérlésüket ez biztosítja: `az login` és néhány környezeti változó. Tanuláshoz pontosan ez a megfelelő módszer. Viszont nem így kell futtatni egy olyan ügynököt, amelyre ügyfelek ezrei támaszkodnak hajnali háromkor.

Ez a lecke az „az én gépemen működik” és az „éles környezetben megbízhatóan és megfizethetően működik” közötti különbségről szól. Ezt a különbséget a következők használatával hidaljuk át: **Microsoft Foundry** és a **Microsoft Foundry Agent Service**, és egy valódi ügyfélszolgálati ügynököt építünk eszközökkel, adat-visszakereséssel, memóriával, kiértékeléssel és monitorozással.

## Bevezetés

Ebben a leckében a következőket vesszük át:

- A különbség a **prototípus-ügynök** és az **üzembe helyezett ügynök**, között, és hogy az átállás miért szól leginkább minden másról, ami *a* modellt körülveszi.
- **Ügynökök üzembe helyezési mintái** az ügynökökhöz: kliens által üzemeltetett, szolgáltatás által üzemeltetett (Hosted Agents)és munkafolyamatok által vezérelt.
- Az **ügynök életciklusa** a Microsoft Foundryban — létrehozás, verziókezelés, üzembe helyezés, kiértékelés, megfigyelés, kivezetés.
- **Skálázási stratégiák**: modellirányítás, gyorsítótárazás, párhuzamosság és állapot nélküli tervezés.
- **Megfigyelhetőség** OpenTelemetryvel és Foundry-nyomkövetéssel.
- **Költségoptimalizálás** modellválasztással, irányítással és kiértékelési kapukkal.
- **Vállalati szempontok**: irányítás, emberi jóváhagyás és MCP-kiszolgálók biztonságos futtatása éles környezetben.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan kell:

- Kiválasztani az adott ügynöki feladathoz megfelelő üzembe helyezési mintát.
- Ügynököt üzembe helyezni a Microsoft Foundry Agent Service-ben úgy, hogy verziókezelhető, irányított és megfigyelhető legyen.
- Nyomkövetéssel ellátni egy ügynököt, és olyan kiértékelési folyamatot bekötni, amely minden kiadás előtt lefut.
- Modellirányítást és gyorsítótárazást alkalmazni a késleltetés és a költségek kordában tartására nagy léptékben.
- Emberi jóváhagyási kaput beiktatni a magas kockázatú műveletekhez, és MCP-kiszolgálót éles környezetben biztonságosan integrálni.

## Előfeltételek

A lecke feltételezi, hogy elvégezted a korábbi leckéket, és magabiztosan használod a következőket:

- Ügynökök építése a következővel: [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lecke).
- [Eszközhasználat](../04-tool-use/README.md) (4. lecke) és [ügynökalapú RAG](../05-agentic-rag/README.md) (5. lecke).
- [Ügynökmemória](../13-agent-memory/README.md) (13. lecke) és [Ügynökprotokollok / MCP](../11-agentic-protocols/README.md) (11. lecke).
- [Megfigyelhetőség és kiértékelés](../10-ai-agents-production/README.md) (10. lecke) — ez a lecke közvetlenül erre épül.

A következőkre is szükséged lesz:

- Egy **Azure-előfizetésre** és egy **Microsoft Foundry-projektre** legalább egy üzembe helyezett csevegőmodellel.
- A **Azure CLI-re** bejelentkezve a projekt könyvtárába, valamint a projekten a következő szerepkörrel: **Foundry User** Kövesd a [kurzus beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ és a tárolóban található csomagok [`requirements.txt`](../../../requirements.txt).

Egy üzembe helyezés és a memóriában tárolt szabályadatok elegendők a teljes jegyzetfüzethez. Ha két irányítási szintet szeretnél kipróbálni, állítsd be a következőket: `AZURE_AI_SMALL_MODEL` és `AZURE_AI_LARGE_MODEL` valódi üzembe helyezési nevekre ugyanabban a projektben. Az opcionális Azure AI Search használatához add meg mindkettőt: `AZURE_SEARCH_SERVICE_ENDPOINT` és egy csak olvasásra jogosító lekérdezési kulcsot a következőben: `AZURE_SEARCH_API_KEY`. A meglévő indexnek (`contoso-policies`vagy `AZURE_SEARCH_INDEX_NAME`) kereshető szabályszöveget kell tartalmaznia, és azt lekérdezhető `content` mezőben kell visszaadnia. A jegyzetfüzet lekérdezi az indexet, de nem hozza létre és nem tölti fel.

## A prototípustól az éles környezetig: mi változik valójában?

A prototípus- és az éles ügynök ugyanazt az alapvető ciklust használja: következtetés, eszközhívás, válaszadás. Az változik, ami ezt a ciklust körülveszi. Egy éles ügynöknek talán csak a 20%-át teszi ki a modell; a fennmaradó 80% az üzemeltetési váz.

| Szempont | Prototípus | Éles környezet |
| --- | --- | --- |
| **Üzemeltetés** | A jegyzetfüzetedben fut | Üzemeltetett szolgáltatásként fut, verziózva és fokozatosan bevezetve |
| **Identitás** | A te `az login` tokened | Hatókörökkel korlátozott RBAC-ot használó felügyelt identitás |
| **Állapot** | Memóriában tárolódik, újraindításkor elvész | Külső tárolóban (beszélgetésszál-tároló, memóriaszolgáltatás) |
| **Hiba** | Te látod a veremkiírást | Újrapróbálkozások, tartalékmegoldások, holtbetűsor, riasztások |
| **Költség** | „Csak néhány cent” | Kérésenként nyomon követve, irányítva, gyorsítótárazva, költségkerethez kötve |
| **Minőség** | Szemre ellenőrzöd a kimenetet | Minden kiadás előtt automatikusan kiértékelve |
| **Bizalom** | Minden műveletet jóváhagysz | Szabályzat és emberi felügyelet a kockázatos műveleteknél |

Tartsd észben ezt a táblázatot. Az alábbi szakaszok mindegyike ezen sorok egyikéhez kapcsolódik.

## Ügynökök üzembe helyezési mintái

Három mintát fogsz használni, gyakran egymással kombinálva.

Éles futtatókörnyezet választása előtt hasonlítsd össze a következőket: [A Microsoft ügynöktípusai röviden a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Válassz Foundry promptügynököt, ha elegendő a modell, az utasítások és az eszközök használata; válassz üzemeltetett ügynököt, ha saját keretrendszerre, állapotra, middleware-re vagy többügynökös vezénylésre van szükséged. A Microsoft Copilot harness-szel használt promptügynök (előzetes verziója) felügyelt, többlépéses fájl-, eszköz- és készségműveleteket tesz lehetővé, de a Microsoft nem javasolja ezt az előzetes verziót éles számítási feladatokhoz. A harness egy promptügynök futtatókörnyezeti választása, nem külön ügynöktípus.

### 1. Kliens által üzemeltetett ügynökök

Az ügynökobjektum a *saját* alkalmazásfolyamatodban él. A kódod közvetlenül hívja a modellszolgáltatót; a következtetési ciklus a szolgáltatásodban fut. Ezt csináltuk az összes korábbi leckében.

- **Akkor használd, ha** teljes irányítást szeretnél a ciklus felett, egyéni middleware-re van szükséged, vagy az ügynököt egy meglévő háttérrendszerbe ágyazod.
- **Hátránya**: hogy a skálázásról, az állapotról és a rugalmasságról neked kell gondoskodnod.

### 2. Üzemeltetett ügynökök (Foundry Agent Service)

Csomagold konténerbe a saját ügynökkódodat és keretrendszeredet. A kódod kezeli a következtetési ciklust és a vezénylést; a Foundry futtatja a konténert, és biztosítja a végpontot, az identitást, a skálázást és a megfigyelhetőséget. Ez eltér a promptügynöktől, amelynél a Foundry a vezénylést is kezeli.

- **Akkor használd, ha** saját keretrendszerre, állapotra, middleware-re vagy többügynökös vezénylésre van szükséged Foundry által felügyelt üzemeltetéssel.
- **Hátránya**: hogy az ügynök logikáját és függőségeit továbbra is neked kell karbantartanod, még akkor is, ha a Foundry kezeli az üzemeltetést.

### 3. Ügynöki munkafolyamatok

Több ügynök (és eszköz) alkot egy gráfot, amelynek explicit vezérlési folyamata van — egymást követő lépések, elágazások, emberi jóváhagyási csomópontok, valamint tartós ellenőrzőpontok, amelyeknél a folyamat szüneteltethető és folytatható. Ez a Microsoft Agent Framework **Workflows** képessége, éles üzembe helyezési léptékben alkalmazva.

- **Akkor használd, ha** egy feladat több specializált ügynököt érint, vagy közben jóváhagyási lépésre van szükség.
- **Hátránya**: hogy több az összetevő, és a vezénylés szintjén is megfigyelhetőségre van szükség.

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

Az ügynök üzembe helyezése nem egyszeri `push`. Ez egy ciklus, amely nagyon hasonlít egy szoftverkiadási ciklusra, mert pontosan erről van szó.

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

A 10. leckéből átvett legfontosabb gondolat: [10. lecke](../10-ai-agents-production/README.md): **az offline kiértékelés kapu, nem utólagos teendő.** Az ügynök új verziója csak akkor kerül kiadásra, ha teljesíti a kiértékelési küszöbértékeket. Az online megfigyelhetőség ezután visszacsatolja a valós hibákat az offline tesztkészletbe. Ez a teljes ciklus.

## Skálázási stratégiák

Az ügynök skálázása eltér egy állapot nélküli webes API skálázásától, mert minden kérés több költséges modell- és eszközhívást is kiválthat. A terhelés nagy részét négy technika kezeli.

**Állapot nélküli kérések kezelése.** Ne tárolj felhasználónkénti állapotot a folyamatod memóriájában. A beszélgetésszálakat tárold a Foundry száltárolójában vagy egy memóriaszolgáltatásban, hogy bármelyik példány bármelyik kérést kezelhesse. Ez teszi lehetővé a horizontális skálázást — több példány hozzáadását, ragadós munkamenetek nélkül.

**Modellirányítás.** Nem minden kéréshez kell a legnagyobb képességű (és legdrágább) modell. Az egyszerű kéréseket — például a szándék besorolását és a rövid, tényszerű válaszokat — irányítsd egy kicsi, gyors modellhez, a nagy modellt pedig tartsd fenn a valódi következtetést igénylő feladatokra. A Foundry **Model Router** ezt elvégezheti helyetted, vagy magad is megvalósíthatsz egy egyszerű osztályozót. A laborban elkészíted a saját változatodat.

**Válaszok gyorsítótárazása.** Sok ügyfélszolgálati kérdés majdnem azonos („Hogyan állíthatom vissza a jelszavamat?”). A gyakori kérdésekre adott válaszokat tárold gyorsítótárban, és szolgáld ki őket anélkül, hogy egyáltalán meghívnád a modellt. Már egy mérsékelt gyorsítótár-találati arány is érezhetően csökkenti a költségeket és a késleltetést.

**Párhuzamosság és visszanyomás.** A modellszolgáltatók sebességkorlátokat alkalmaznak. Korlátozd a párhuzamosságot, használj exponenciális késleltetésű újrapróbálkozásokat, és kezeld elegánsan a hibákat (egy sorba állított „már dolgozunk rajta” válasz jobb, mint egy 500-as hibakód).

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

Azt nem tudod üzemeltetni, amit nem látsz. A 10. leckében bemutatottak szerint a Microsoft Agent Framework natív módon bocsát ki **OpenTelemetry** nyomkövetéseket — minden modellhívás, eszközhívás és vezénylési lépés egy-egy span lesz. Éles környezetben ezeket a spaneket a Microsoft Foundryba (vagy bármely OTel-kompatibilis háttérrendszerbe) exportálod, így a következőket teheted:

- Végigkövethetsz egyetlen ügyfélpanaszt az összes modell- és eszközhíváson keresztül.
- Nyomon követheted a p50-es/és p95-ös késleltetést, valamint a kérésenkénti költséget az idő függvényében.
- Riasztást kaphatsz a hibaarány hirtelen növekedéséről és a költségek rendellenes alakulásáról, mielőtt a felhasználók (vagy a pénzügyi csapatod) észrevennék.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Az olyan attribútumok, mint a `customer.tier` és a `routed.model` teszik a nyomkövetések hosszú listáját megválaszolható kérdésekké („Túl gyakran irányítjuk a vállalati ügyfeleket a kisebb modellhez?”).

## Költségoptimalizálás

Az éles ügynökök költségét leginkább a tokenek határozzák meg. Három beavatkozási lehetőség van, hatásuk szerinti sorrendben:

1. **Válassz a feladathoz illő modellt.** Egy kiértékelési kapun átjutó kis modell szinte mindig olcsóbb, mint egy ugyanígy átjutó nagy modell. A kiértékeléssel *bizonyítsd be,* hogy a kis modell elég jó, ahelyett, hogy óvatosságból alapértelmezés szerint a legnagyobb modellt választanád.
2. **Irányíts a feladat összetettsége szerint.** A fentiek szerint — csak azoknál a kéréseknél fizess nagy modellre jellemző árat, amelyek nagy modell általi következtetést igényelnek.
3. **Gyorsítótárazz, ahol csak lehet.** A legolcsóbb modellhívás az, amelyet el sem indítasz.

A kiértékelési kapuk és a költségszabályozás ugyanannak a gyakorlatnak két nézete: a kiértékelés megmondja a *minőségi alsó határt,*, az irányítás és a gyorsítótárazás pedig segít, hogy a lehető legközelebb maradj ehhez az alsó határhoz a *költség* tekintetében.

## Vállalati üzembe helyezési szempontok

**Irányítás.** Az üzemeltetett ügynökök öröklik a Foundry RBAC-beállításait, tartalombiztonságát és naplózási funkcióit. Minden ügynöknek a szükséges legkisebb jogosultságot biztosító felügyelt identitást adj — csak olvasási hozzáférést a tudásbázishoz, korlátozott hozzáférést a jegykezelő API-hoz, és semmi többet.

**Emberi felügyelet.** Egyes műveletek túlságosan jelentősek ahhoz, hogy teljesen automatizáljuk őket — például a visszatérítés kiadása, egy fiók törlése vagy egy ügy jogi csapathoz továbbítása. A Microsoft Agent Framework támogatja a következőket: **jóváhagyást igénylő** eszközök: az ügynök javaslatot tesz a műveletre, a végrehajtás szünetel, egy ember jóváhagyja vagy elutasítja, majd a munkafolyamat folytatódik. Az alapvető megoldással a [6. leckében](../06-building-trustworthy-agents/README.md)ismerkedtél meg; itt üzembe helyezed.

**MCP éles környezetben.** [Az MCP](../11-agentic-protocols/README.md) lehetővé teszi az ügynök számára, hogy szabványos felületen keresztül használjon külső eszközöket. Éles környezetben minden MCP-kiszolgálót kezelj nem megbízható határfelületként: rögzítsd a kiszolgáló verzióját, futtasd korlátozott jogosultságú identitással, ellenőrizd a kimeneteit, és soha ne tegyél elérhetővé számára titkos adatokat. Az MCP-kiszolgáló függőség, a függőségeket pedig frissíteni, auditálni és sebességkorlátozni kell.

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

Ez a három ábra — a fejlesztés, az üzembe helyezés és a futás — ugyanazt az ügynököt mutatja életének három szakaszában. A következő labor végigvezet a felépítésén.

## Gyakorlati labor: éles használatra kész ügyfélszolgálati ügynök

Nyisd meg a következőt: [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) és dolgozd végig az elejétől a végéig. Összeállítasz egy **Contoso ügyfélszolgálati ügynököt,** amelybe minden éles környezeti szempont be van kötve:

1. **Eszközhívás** — rendelési állapot lekérdezése és támogatási jegyek megnyitása.
2. **RAG** — szabályzattal kapcsolatos kérdések megválaszolása egy tudásbázisból (Azure AI Search használatával, memóriában tárolt tartalékmegoldással, így a jegyzetfüzet Search-erőforrás nélkül is fut).
3. **Memória** — az ügyfél megjegyzése a beszélgetés fordulói között.
4. **Modellirányítás** — egy összetettségi osztályozó kis vagy nagy modellhez irányítja az egyes kéréseket.
5. **Válaszok gyorsítótárazása** — az ismétlődő kérdések kiszolgálása a gyorsítótárból.
6. **Emberi jóváhagyás** — egy küszöbérték feletti visszatérítésnél a folyamat emberi jóváhagyásra vár.
7. **Kiértékelési folyamat** — egy kis offline tesztkészlet pontozza az ügynököt, és kiadási kapuként működik.
8. **Megfigyelhetőség** — OpenTelemetry-nyomkövetés minden kérés körül.

### Végigvezetés

A jegyzetfüzet úgy van felépítve, hogy minden éles környezeti szempontot külön, futtatható szakasz mutasson be. A középpontjában az irányítást és a gyorsítótárazást egyesítő kéréskezelő áll:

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

Olvass el minden sort — a jegyzetfüzet szándékosan egyszerűen tartja az alapvető elemeket, hogy semmi ne rejtőzzön el egy keretrendszerhívás mögött.

## Üzembe helyezett ügynök ellenőrzése füsttesztekkel

A fenti kiértékelési kapu *offline* futtatja az ügynökobjektumon. Miután az ügynököt Hosted Agentként üzembe helyezted, még egy, ennél is olcsóbb ellenőrzésre van szükséged: **valóban válaszol az üzembe helyezett végpont??**

A „sikeres” telepítés csak azt bizonyítja, hogy a vezérlősík elfogadta a definíciót — azt nem, hogy az ügynök válaszol is. Egy hiányzó függőség, egy hibás modellútválasztás vagy egy lejárt kapcsolat olyan zöld telepítést eredményezhet, amely semmit sem ad vissza. Egy **füstteszt** ezt másodpercek alatt észleli minden telepítéskor, egy teljes körű kiértékelés költsége nélkül.

Ez a tárház egy azonnal használható füstteszt-folyamatot tartalmaz, amely erre épül: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **A katalógus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) a Contoso ügyfélszolgálati ügynökéhez tartalmaz promptokat és állításokat (szakpolitikai kérdésekre adott, megalapozott válaszokhoz, rendeléslekérdezéshez, a témánál maradáshoz és a többfordulós beszélgetések folytonosságához). A többi lecke ügynökeihez tartozó katalógusok is mellette találhatók — lásd a [`tests/README.md`](../tests/README.md).
- **Munkafolyamat** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC-vel jelentkezik be, majd minden promptot POST-kéréssel elküld az ügynök Responses végpontjára, és bármelyik ellenőrzés sikertelensége esetén meghiúsítja a feladatot.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Az **Actions** lapon futtasd, miután telepítetted az ügynököt, és add meg a Foundry-projekt végpontját és az ügynök nevét. A federált identitás az ügynök módosítása nélkül hívja meg a végpontot: rendeld hozzá ezt: **Foundry Agent Consumer** az ügynökhöz, vagy a projekthez, ha több ügynököt szeretnél tesztelni. A rétegeket piramisként képzeld el: a füsttesztek azt vizsgálják, hogy (elérhető és válaszol-e?) minden telepítéskor futnak, az offline kiértékelés azt vizsgálja, hogy (elég jó-e az éles használathoz?) az élesítés előtt fut, az online kiértékelés pedig azt vizsgálja, hogy (hogyan teljesít a való életben?) folyamatosan fut.

## Ellenőrző kérdések

Mielőtt továbblépnél a feladatra, ellenőrizd, mennyire értetted meg az anyagot.

**1. Nagyjából mekkora része egy éles ügynöknek „maga a modell”, és miből áll a többi rész?**

<details>
<summary>Válasz</summary>

A modell a rendszer kisebbik részét alkotja — gyakran körülbelül 20%-ra teszik. A többi az üzemeltetési váz: az üzemeltetés és a verziókezelés, az identitás és az RBAC, a külső tárolású állapot, a hibakezelés, a költségkövetés, a kiértékelés, valamint az emberi felügyeletet biztosító vezérlők. Az éles üzemre való áttérés leginkább arról szól, hogy kiépítsük mindazt, ami *a* következtetési ciklust körülveszi.
</details>

**2. Mikor választanál Hosted Agentet a kliens által üzemeltetett ügynök helyett?**

<details>
<summary>Válasz</summary>

Akkor válassz hosztolt ügynököt, ha meg szeretnéd tartani a saját keretrendszeredet és következtetési ciklusodat, miközben a Foundry kezeli a konténeres üzemeltetést, a végpontot, a skálázást, az identitást és a megfigyelhetőséget. A kódot és a függőségeket továbbra is te tartod karban. Kliens által üzemeltetett megoldást válassz, ha a kódnak a saját alkalmazásfolyamatodban kell maradnia; promptalapú ügynököt pedig akkor, ha azt szeretnéd, hogy a Foundry a vezénylést is kezelje.
</details>

**3. Miért kell egy skálázható ügynöknek állapotmentesnek lennie a saját folyamatmemóriájában?**

<details>
<summary>Válasz</summary>

Így bármelyik példány bármelyik kérést kezelheti, ami lehetővé teszi a horizontális skálázást ragadós munkamenetek nélkül. A felhasználónkénti beszélgetési állapot külső tárolóba, például egy szálakat kezelő tárolóba vagy memóriaszolgáltatásba kerül. Ha az állapot a folyamat memóriájában lenne, újraindításkor elveszne, és a terhelést sem lehetne szabadon elosztani.
</details>

**4. Milyen problémát old meg a modellútválasztás, és hogyan kapcsolódik a kiértékeléshez?**

<details>
<summary>Válasz</summary>

Az útválasztás az egyszerű kéréseket egy kicsi, olcsó és gyors modellhez küldi, a nagyobb modellt pedig a valódi következtetést igénylő feladatokra tartja fenn, így a késleltetést és a költséget is kordában tartja. A kiértékelés azért kapcsolódik hozzá, mert az bizonyítja, hogy *megfelelő* a kis modell egy adott kéréstípushoz — kiértékelés nélkül az útválasztás csak találgatás.
</details>

**5. Mi az a „kiértékelési kapu”, és hol helyezkedik el az életciklusban?**

<details>
<summary>Válasz</summary>

A kiértékelési kapu egy új ügynökverzión futtat egy offline tesztkészletet, és megakadályozza a telepítést, ha a sikeres tesztek aránya nem éri el a küszöbértéket. Az életciklusban a „verzió” és a „telepítés” közé kerül, így a minőség a kiadás előfeltételévé válik, nem pedig olyasmivé, amit csak az élesítés után ellenőrzöl.
</details>

**6. Miért kell az MCP-kiszolgálót éles környezetben nem megbízható határként kezelni?**

<details>
<summary>Válasz</summary>

Mert olyan külső függőség, amelyet az ügynököd meghív. Rögzítened kell a verzióját, korlátozott jogosultságú identitással kell futtatnod, ellenőrizned kell a kimeneteit, korlátoznod kell a hívási gyakoriságát, és soha nem szabad titkokat felfedned előtte — ugyanazokat az óvintézkedéseket kell alkalmaznod, mint bármely külső függőség esetén. A kimenetei bekerülnek az ügynök következtetési folyamatába, ezért az ellenőrizetlen bizalom biztonsági kockázatot jelent.
</details>

**7. Melyik egyetlen változtatásnak van általában a legnagyobb hatása az éles ügynök költségére, és miért?**

<details>
<summary>Válasz</summary>

A modell megfelelő méretűre választása — a legkisebb olyan modell használata, amely még megfelel a kiértékelési kapu követelményeinek. A költséget főként a tokenek határozzák meg, és a minőségi elvárásokat teljesítő kisebb modell szinte mindig olcsóbb egy nagyobbnál. A gyorsítótárazás és az útválasztás tovább csökkenti a költségeket, de a megfelelő alapmodell kiválasztásának van a legnagyobb közvetlen hatása.
</details>

**8. Milyen szerepet töltenek be a span attribútumok, például a `customer.tier` és a `routed.model` a megfigyelhetőségben??**

<details>
<summary>Válasz</summary>

A nyers nyomkövetési adatokat megválaszolható üzleti kérdésekké alakítják. Attribútumok nélkül csak egy falnyi span áll rendelkezésedre; velük viszont felteheted például azt, hogy „túl gyakran irányítjuk-e a nagyvállalati ügyfeleket a kis modellhez?”, vagy hogy „melyik modell kezeli a leglassabb kéréseinket?”. Az attribútumok segítségével a működésed szempontjából fontos dimenziók szerint bonthatod fel a telemetriai adatokat.
</details>

## Feladat

Vedd a laborban készített ügyfélszolgálati ügynököt, és alakítsd át egy konkrét helyzetre: **egy SaaS-vállalat előfizetési számlázással foglalkozó ügyfélszolgálati ügynöke.**

A megoldásodnak a következőket kell tartalmaznia:

1. **Cseréld le az eszközöket** számlázással kapcsolatosakra: `get_subscription_status`, `get_invoice`, valamint `issue_credit` (az 50 dollár feletti jóváírásokhoz $emberi jóváhagyás szükséges).
2. **Adj hozzá három RAG-dokumentumot** a vállalat visszatérítési szabályzatáról, számlázási ciklusáról és lemondási szabályzatáról.
3. **Bővítsd a kiértékelési készletet** legalább nyolc esetre, köztük legalább kettőre, amelyeknek *kellene* emberi jóváhagyást igénylő folyamatot elindítaniuk, majd ellenőrizd, hogy a kiértékelési kapu helyesen engedélyezi vagy akadályozza meg a folyamatot.
4. **Adj hozzá egy költségjelentést**: amely tíz vegyes lekérdezés ügynökön keresztüli futtatása után kiírja, hogy hány került a kis modellhez, hány a nagy modellhez, és hányat szolgált ki a gyorsítótár.

Írj egy rövid bekezdést (egy Markdown-cellába) arról, hogy melyik modellútválasztási szabályt választottad, és hogyan ellenőriznéd valódi forgalommal. Nincs egyetlen helyes válasz — azt értékeljük, hogy az éles üzemi szempontokat mennyire kapcsoltad össze koherens módon.

## Összefoglalás

Ebben a leckében a Microsoft Foundry segítségével prototípusból éles üzemre kész ügynökké alakítottál egy ügynököt:

- Az éles üzemre való áttérés leginkább arról szól, hogy kiépítsd a modell körüli **üzemeltetési vázat** — az üzemeltetést, az identitást, az állapotkezelést, a hibakezelést, a költségeket, a minőséget és a bizalmat.
- Megismerted a három **telepítési mintát** — a kliens által üzemeltetett ügynököt, a Hosted Agentet és az Agent Workflowst —, valamint azt, hogy mikor melyik a megfelelő.
- Végigjártad az **ügynök életciklusát**, amelyben az offline **kiértékelés kiadási kapuként működik** az online megfigyelhetőség pedig visszacsatolja a hibákat a tesztkészletbe.
- Alkalmaztál **skálázási stratégiákat** — állapotmentes kialakítást, modellútválasztást, gyorsítótárazást és korlátozott párhuzamosságot —, és összekapcsoltad ezeket a **költségoptimalizálással**.
- Beépítettél **vállalati vezérlőket**: : RBAC-t, emberi jóváhagyást és éles környezetben biztonságosan használható MCP-integrációt.
- Felépítettél egy **éles üzemre kész ügyfélszolgálati ügynököt** amely futtatható kódban kapcsolja össze az összes említett szempontot.

A következő lecke az ellenkező irányú utat járja be: ahelyett, hogy felhőben skáláznád az ügynököket, lehozod őket *vissza* egyetlen fejlesztői gépre, és teljes egészében helyben futtatod őket.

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

Megismerted az éles ügynökök körüli üzemeltetési vázat: a telepítési mintákat, a kiértékelési kapukat, a megfigyelhetőséget, a költségszabályozást és a vállalati védelmi intézkedéseket. A 17. és 18. lecke helyi ügynökökkel és az ügynökök biztonságával folytatja a tanfolyamot. Ha egy különálló, elejétől a végéig tartó éles üzemi útmutatót keresel, amely egyetlen ügynökön mutatja be ezeket a gyakorlatokat, nézd meg ezt:

**[MI-ügynökök fejlesztése a nulláról az éles üzemig](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** a lépések sorrendjét követve mutat be egy példát: egy **fejlesztői betanítási ügynököt**. az ügynök teljes életciklusán keresztül vezet végig:

- **Tervezés**, majd **megvalósítás** a Microsoft Agent Frameworkkel.
- **Kiértékelés** a Microsoft Foundryban, az ebben a leckében használt kiadási kapu elvével.
- **Telepítés** hosztolt ügynökként, és felkészítés az éles üzemre: irányítás, memória, MCP-alapú eszköztár és A2A.

A tanfolyam az itt tárgyalt éles üzemi szempontokat egyetlen ügynök teljes életciklusán keresztül kapcsolja össze.

## Előző lecke

[Számítógép-használó ügynökök fejlesztése (CUA)](../15-browser-use/README.md)

## Következő lecke

[Helyi MI-ügynökök létrehozása](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->