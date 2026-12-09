# Skálázható ügynökök üzembe helyezése a Microsoft Foundry használatával

![Skálázható ügynökök üzembe helyezése](../../../translated_images/hu/lesson-16-thumbnail.d78cace536bc5d50.webp)

A kurzus eddigi részében olyan ügynököket építettél, amelyek a laptopodon, egy jegyzetfüzetben futnak, és amelyeket a `az login`, valamint néhány környezeti változó vezérel. Ez pontosan a megfelelő módja a tanulásnak. Viszont nem ez a megfelelő módja egy olyan ügynök futtatásának, amelyre ügyfelek ezrei támaszkodnak hajnali 3-kor.

Ez a lecke az „az én gépemen működik” és az „éles környezetben is megbízhatóan és megfizethetően működik” közötti különbségről szól. Ezt a különbséget a **Microsoft Foundry** és a **Microsoft Foundry Agent Service** segítségével hidaljuk át, mégpedig egy valódi ügyfélszolgálati ügynök megépítésével, amely eszközökkel, visszakereséssel, memóriával, kiértékeléssel és monitorozással rendelkezik.

## Bevezetés

Ez a lecke a következőket tárgyalja:

- A **prototípusügynök** és az **üzembe helyezett ügynök** közötti különbség, és hogy az átállás miért főként a modellen *kívüli* dolgokról szól.
- Az ügynökök **üzembe helyezési mintái**: ügyféloldalon futó, szolgáltatás által üzemeltetett (Hosted Agents) és munkafolyamatok által vezérelt.
- Az ügynök **életciklusa** a Microsoft Foundryban — létrehozás, verziókezelés, üzembe helyezés, kiértékelés, megfigyelés, kivezetés.
- **Skálázási stratégiák**: modellirányítás, gyorsítótárazás, párhuzamosság és állapot nélküli kialakítás.
- **Megfigyelhetőség** OpenTelemetryvel és Foundry-követéssel.
- **Költségoptimalizálás** modellválasztással, útválasztással és kiértékelési kapukkal.
- **Vállalati szempontok**: irányítás, emberi jóváhagyás és MCP-kiszolgálók biztonságos futtatása éles környezetben.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan:

- válaszd ki a megfelelő üzembehelyezési mintát egy adott ügynöki feladathoz.
- helyezz üzembe egy ügynököt a Microsoft Foundry Agent Service-ben úgy, hogy verziózott, szabályozott és megfigyelhető legyen.
- műszerezd az ügynököt nyomkövetéshez, és állíts be olyan kiértékelési folyamatot, amely minden kiadás előtt lefut.
- alkalmazz modellirányítást és gyorsítótárazást a késleltetés és a költségek kordában tartásához nagy léptékben.
- adj hozzá emberi jóváhagyási kaput a magas kockázatú műveletekhez, és integrálj biztonságos éles működésre alkalmas módon egy MCP-kiszolgálót.

## Előfeltételek

Ez a lecke feltételezi, hogy elvégezted a korábbi leckéket, és magabiztosan tudod használni a következőket:

- Ügynökök létrehozása a [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) segítségével (14. lecke).
- [Eszközhasználat](../04-tool-use/README.md) (4. lecke) és [Agentic RAG](../05-agentic-rag/README.md) (5. lecke).
- [Ügynökmemória](../13-agent-memory/README.md) (13. lecke) és [ügynöki protokollok / MCP](../11-agentic-protocols/README.md) (11. lecke).
- [Megfigyelhetőség és kiértékelés](../10-ai-agents-production/README.md) (10. lecke) — ez a lecke közvetlenül erre épül.

A következőkre is szükséged lesz:

- Egy **Azure-előfizetésre** és egy **Microsoft Foundry-projektre**, amelyben legalább egy üzembe helyezett csevegőmodell található.
- A projekt könyvtárába bejelentkezett **Azure CLI-re**, és a projekten **Foundry User** szerepkörre. Kövesd a [kurzus beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+-ra és a tárolóban található [`requirements.txt`](../../../requirements.txt) csomagokra.

A teljes jegyzetfüzethez elegendő egy üzembe helyezés és a memóriában tárolt szabályzati adatok. Két útválasztási szint kipróbálásához állítsd be a `AZURE_AI_SMALL_MODEL` és a `AZURE_AI_LARGE_MODEL` értékét a projektben ténylegesen létező üzembehelyezési nevekre. Az opcionális Azure AI Search használatához add meg a `AZURE_SEARCH_SERVICE_ENDPOINT` értékét, valamint egy csak olvasási lekérdezési kulcsot a `AZURE_SEARCH_API_KEY` értékében. A meglévő indexnek (`contoso-policies` vagy `AZURE_SEARCH_INDEX_NAME`) kereshető szabályzati szöveget kell tartalmaznia, és azt egy visszakereshető `content` mezőben kell visszaadnia. A jegyzetfüzet lekérdezi az indexet; nem hozza létre és nem tölti fel.

## A prototípustól az éles környezetig: mi változik valójában

A prototípusügynök és az éles ügynök ugyanazt az alapvető ciklust használja — következtetés, eszközhívás, válaszadás. Az változik, ami ezt a ciklust körülveszi. Egy éles ügynöknek talán csak 20%-át teszi ki a modell; a fennmaradó 80% az üzemeltetési váz.

| Szempont | Prototípus | Éles környezet |
| --- | --- | --- |
| **Üzemeltetés** | A jegyzetfüzetedben fut | Üzemeltetett szolgáltatásként fut, verziózva és fokozatosan bevezetve |
| **Identitás** | A te `az login` tokened | Felügyelt identitás, hatókörhöz kötött RBAC-jogosultságokkal |
| **Állapot** | Memóriában tárolódik, újraindításkor elveszik | Külső tárolóban van (szálak tárolója, memóriaszolgáltatás) |
| **Hibakezelés** | Te látod a veremkiíratást | Újrapróbálkozások, tartalékmegoldások, sikertelen üzenetek tárolója, riasztások |
| **Költség** | „Ez csak néhány cent” | Kérésenként követett, irányított, gyorsítótárazott, költségkerethez igazított |
| **Minőség** | Szemrevételezed a kimenetet | Minden kiadás előtt automatikusan kiértékelt |
| **Bizalom** | Minden műveletet te hagysz jóvá | Szabályzat + emberi felügyelet a kockázatos műveleteknél |

Tartsd észben ezt a táblázatot. Az alábbi minden szakasz ezek egyikéhez kapcsolódik.

## Ügynökök üzembehelyezési mintái

Három mintát fogsz használni, gyakran egymással kombinálva.

Az éles környezet futtatókörnyezetének kiválasztása előtt tekintsd át [a Microsoft ügynöktípusainak rövid áttekintését a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Akkor válassz Foundry promptügynököt, ha elegendő a modell, az utasítások és az eszközök használata, vagy válassz üzemeltetett ügynököt, ha saját keretrendszerre, állapotra, köztes rétegre vagy többügynökös vezénylésre van szükséged. A Microsoft Copilot harness-szel (előzetes verzió) használt promptügynök felügyelt, többlépéses fájl-, eszköz- és képességkezelést biztosít, de a Microsoft ezt az előzetes verziót nem ajánlja éles munkaterhelésekhez. A harness futtatókörnyezet-választás promptügynökökhöz, nem pedig külön ügynöktípus.

### 1. Ügyféloldalon futó ügynökök

Az ügynökobjektum *a te* alkalmazásfolyamatodban található. A kódod közvetlenül hívja a modell szolgáltatóját; a következtetési ciklus a szolgáltatásodban fut. Így működött az összes korábbi lecke.

- **Akkor használd, ha** teljes ellenőrzésre van szükséged a ciklus fölött, egyéni köztes rétegre van szükséged, vagy az ügynököt egy meglévő háttérrendszerbe ágyazod.
- **Kompromisszum**: a skálázást, az állapotot és a rugalmasságot neked kell kezelned.

### 2. Üzemeltetett ügynökök (Foundry Agent Service)

Csomagold konténerbe a saját ügynökkódodat és keretrendszeredet. A következtetési ciklus és a vezénylés a te kódod feladata; a Foundry futtatja a konténert, és biztosítja a végpontot, az identitást, a skálázást és a megfigyelhetőséget. Ez eltér a promptügynöktől, amelynél a vezénylés is a Foundry feladata.

- **Akkor használd, ha** saját keretrendszerre, állapotra, köztes rétegre vagy többügynökös vezénylésre van szükséged a Foundry által felügyelt üzemeltetéssel.
- **Kompromisszum**: az ügynök logikáját és függőségeit továbbra is karban kell tartanod, még akkor is, ha az üzemeltetést a Foundry kezeli.

### 3. Ügynöki munkafolyamatok

Több ügynököt (és eszközt) egy explicit vezérlési folyamatot tartalmazó gráfba rendezel — szekvenciális lépések, elágazások, emberi jóváhagyási csomópontok, valamint tartós ellenőrzőpontok, amelyeknél a folyamat megállítható és folytatható. Ez a Microsoft Agent Framework **Workflows** képessége, nagy léptékű üzembe helyezésre alkalmazva.

- **Akkor használd, ha** egyetlen feladat több specializált ügynökre terjed ki, vagy közben jóváhagyási lépést igényel.
- **Kompromisszum**: több összetevő; szükség van a vezénylési szintű megfigyelhetőségre.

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

Egy ügynök üzembe helyezése nem egyszeri `push`. Ez egy ciklus, és nagyon hasonlít a szoftverkiadási ciklusra, mert pontosan erről van szó.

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

A [10. leckéből](../10-ai-agents-production/README.md) átvett legfontosabb gondolat: **az offline kiértékelés kapu, nem utólagos kiegészítés.** Az ügynök új verziója nem kerül kiadásra, ha nem teljesíti a kiértékelési küszöbértékeket. Az online megfigyelhetőség ezután visszacsatolja a valós hibákat az offline tesztkészletbe. Ez a teljes ciklus.

## Skálázási stratégiák

Egy ügynök skálázása eltér egy állapot nélküli webes API skálázásától, mert minden kérés több költséges modell- és eszközhívást is eredményezhet. Négy technika végzi a munka nagy részét.

**Állapot nélküli kéréskezelés.** Ne tárolj felhasználónkénti állapotot a folyamat memóriájában. Tárold a beszélgetési szálakat a Foundry száltárolójában vagy egy memóriaszolgáltatásban, hogy bármelyik példány bármilyen kérést kezelhessen. Ez teszi lehetővé a horizontális skálázást — adj hozzá példányokat, munkamenet-rögzítés nélkül.

**Modellirányítás.** Nem minden kéréshez kell a legnagyobb képességű (és legdrágább) modelled. Irányítsd az egyszerű kéréseket — például a szándékbesorolást és a rövid, tényszerű válaszokat — egy kicsi, gyors modellhez, a nagy modellt pedig tartsd fenn az érdemi következtetést igénylő feladatokra. A Foundry **Model Router** eszköze elvégezheti ezt helyetted, de te is megvalósíthatsz egy egyszerű osztályozót. A laborban elkészíted a saját változatodat.

**Válaszok gyorsítótárazása.** Sok ügyfélszolgálati kérdés szinte teljesen azonos („hogyan állíthatom vissza a jelszavamat?”). Gyorsítótárazd a gyakori kérdésekre adott válaszokat, és szolgáld ki őket anélkül, hogy egyáltalán meghívnád a modellt. Már egy mérsékelt gyorsítótár-találati arány is érdemben csökkenti a költségeket és a késleltetést.

**Párhuzamosság és háttérnyomás.** A modellszolgáltatóknak vannak sebességkorlátai. Korlátozd a párhuzamosságot, használj exponenciális várakozási idővel végzett újrapróbálkozásokat, és kezeld elegánsan a hibákat (egy sorba állított „dolgozunk rajta” válasz jobb, mint egy 500-as hiba).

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

Nem tudod üzemeltetni azt, amit nem látsz. A 10. leckében tárgyaltak szerint a Microsoft Agent Framework natív módon bocsát ki **OpenTelemetry**-nyomkövetéseket — minden modellhívás, eszközmeghívás és vezénylési lépés egy-egy nyomkövetési szakaszzá válik. Éles környezetben ezeket a szakaszokat a Microsoft Foundryba (vagy bármely OTel-kompatibilis háttérrendszerbe) exportálod, így:

- Végigkövethetsz egyetlen ügyfélpanaszt az elejétől a végéig, minden modell- és eszközhíváson át.
- Nyomon követheted az időbeli p50/p95 késleltetést és a kérésenkénti költséget.
- Még azelőtt riasztást kaphatsz a hibaarány megugrásáról és a szokatlan költségekről, hogy a felhasználók (vagy a pénzügyi csapatod) észrevennék őket.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Az olyan attribútumok, mint a `customer.tier` és a `routed.model`, teszik lehetővé, hogy a nyomkövetések hosszú listájából megválaszolható kérdéseket kapj („a nagyvállalati ügyfeleket túl gyakran irányítjuk a kis modellhez?”).

## Költségoptimalizálás

Éles ügynököknél a költségeket leginkább a tokenek határozzák meg. A három legfontosabb beavatkozási lehetőség, a hatásuk sorrendjében:

1. **Válassz megfelelő méretű modellt.** Egy, a kiértékelési kapun megfelelni képes kis modell szinte mindig olcsóbb, mint egy nagy, amely szintén megfelel. Használd a kiértékelést annak *bizonyítására*, hogy a kis modell elég jó, ne pedig óvatosságból válaszd alapértelmezésként a legnagyobb modellt.
2. **Irányítsd a kéréseket összetettségük szerint.** A fentieknek megfelelően csak azokért a kérésekért fizess nagy modellre jellemző árat, amelyek nagy modellre jellemző következtetést igényelnek.
3. **Használj agresszív gyorsítótárazást.** A legolcsóbb modellhívás az, amelyet el sem indítasz.

A kiértékelési kapuk és a költségszabályozás ugyanaz a gyakorlat két különböző nézőpontból: a kiértékelés megadja a *minimális minőségi szintet*, az útválasztás és a gyorsítótárazás pedig segít a lehető legközelebb maradni ennek a szintnek a *költségéhez*.

## Vállalati üzembehelyezési szempontok

**Irányítás.** Az üzemeltetett ügynökök öröklik a Foundry RBAC-, tartalombiztonsági és auditnaplózási képességeit. Minden ügynöknek a szükséges legkisebb jogosultságú felügyelt identitást add meg — csak olvasási hozzáférést a tudásbázishoz, hatókörhöz kötött hozzáférést a jegykezelő API-hoz, és semmi mást.

**Emberi felügyelet.** Egyes műveletek túl nagy következményekkel járnak ahhoz, hogy teljesen automatizáljuk őket — például a visszatérítés kiadása, egy fiók törlése vagy az ügy továbbítása a jogi csapatnak. A Microsoft Agent Framework támogatja a **jóváhagyást igénylő** eszközöket: az ügynök javaslatot tesz a műveletre, a végrehajtás szünetel, egy ember jóváhagyja vagy elutasítja, majd a munkafolyamat folytatódik. Az alapvető működést a [6. leckében](../06-building-trustworthy-agents/README.md) láttad; itt üzembe helyezed.

**MCP éles környezetben.** Az [MCP](../11-agentic-protocols/README.md) segítségével az ügynököd szabványos felületen keresztül használhat külső eszközöket. Éles környezetben minden MCP-kiszolgálót kezelj nem megbízható határként: rögzítsd a kiszolgáló verzióját, korlátozott hatókörű identitással futtasd, ellenőrizd a kimeneteit, és soha ne adj át neki titkos adatokat. Az MCP-kiszolgáló függőség, a függőségeket pedig frissíteni, auditálni és sebességkorlátozással védeni kell.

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

Ez a három diagram — fejlesztés, üzembe helyezés, futás — ugyanazt az ügynököt mutatja az életciklusa három különböző szakaszában. A következő labor végigvezet az ügynök megépítésén.

## Gyakorlati labor: éles használatra kész ügyfélszolgálati ügynök

Nyisd meg a [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) fájlt, és haladj végig rajta az elejétől a végéig. Egy **Contoso ügyfélszolgálati ügynököt** állítasz össze úgy, hogy minden éles környezetben szükséges szempontot bekötsz:

1. **Eszközhívás** — rendelési állapot lekérdezése és támogatási jegyek megnyitása.
2. **RAG** — szabályzati kérdések megválaszolása egy tudásbázisból (Azure AI Search használatával, valamint memóriabeli tartalékmegoldással, hogy a jegyzetfüzet Search-erőforrás nélkül is futtatható legyen).
3. **Memória** — az ügyfél megjegyzése a beszélgetés fordulói között.
4. **Modellirányítás** — egy összetettségi osztályozó kis vagy nagy modellhez irányítja az egyes kéréseket.
5. **Válaszok gyorsítótárazása** — az ismétlődő kérdésekre a gyorsítótárból érkezik válasz.
6. **Emberi jóváhagyás** — a küszöbértéket meghaladó visszatérítések emberi jóváhagyásra várva szünetelnek.
7. **Kiértékelési folyamat** — egy kis offline tesztkészlet pontozza az ügynököt, és kiadási kapuként működik.
8. **Megfigyelhetőség** — OpenTelemetry-nyomkövetés minden kérés körül.

### Végigvezetés

A jegyzetfüzet felépítése olyan, hogy minden éles környezethez kapcsolódó szempont különálló, futtatható szakaszban szerepel. A központi elem az útválasztást és a gyorsítótárazást egyesítő kéréskezelő:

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

A kiadást őrző kiértékelési kapu például így néz ki:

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

Olvass el minden sort — a jegyzetfüzet szándékosan egyszerűen tartja az alapvető elemeket, hogy semmi ne rejtőzzön keretrendszerhívások mögé.

## Üzembe helyezett ügynök ellenőrzése smoke tesztekkel

A fenti kiértékelési kapu *offline* fut az ügynökobjektumodon. Miután az ügynök üzemeltetett ügynökként üzembe került, még egy ennél is olcsóbb ellenőrzésre van szükséged: **valóban válaszol az üzembe helyezett végpont?**

A „sikeres” telepítés csak azt bizonyítja, hogy a vezérlősík elfogadta a definíciót — azt nem, hogy az ügynök válaszol is. Egy hiányzó függőség, a modell hibás útválasztása vagy egy lejárt kapcsolat miatt a telepítés zöldnek tűnhet, miközben semmit sem ad vissza. Egy **füstteszt** ezt másodpercek alatt észleli minden telepítéskor, egy teljes kiértékelés költsége nélkül.

Ez a tároló egy használatra kész füsttesztelési folyamatot tartalmaz, amely erre épül: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalógus** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) a Contoso ügyfélszolgálati ügynökéhez tartalmaz promptokat és ellenőrzéseket (szabályokon alapuló válaszok, rendelések lekérdezése, témánál maradás és a többlépéses beszélgetések folytonossága). Más leckék ügynökeihez tartozó katalógusok is megtalálhatók mellette — lásd a [`tests/README.md`](../tests/README.md).
- **Munkafolyamat** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC-vel jelentkezik be, majd minden promptot POST-kéréssel elküld az ügynök Responses-végpontjára; az ellenőrzések bármelyikének sikertelensége esetén meghiúsítja a feladatot.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Futtasd az **Actions** lapon, miután telepítetted az ügynököt. Add meg a Foundry-projekt végpontját és az ügynök nevét. A föderált identitás úgy hívja meg a végpontot, hogy közben nem módosítja az ügynököt: rendeld hozzá ezt: **Foundry Agent Consumer** az ügynökhöz, vagy a projekthez, ha több ügynököt szeretnél tesztelni. A rétegeket képzeld el piramisként: a füsttesztek (elérhető és válaszol?) minden telepítéskor futnak; az offline kiértékelés arra ad választ, hogy (elég jó-e az éles használathoz?) az előléptetés előtt fut; az online kiértékelés pedig arra, hogy (hogyan teljesít a valós használat során?) folyamatosan fut.

## Ellenőrző kérdések

Mielőtt nekilátsz a feladatnak, ellenőrizd, mennyire értetted meg az anyagot.

**1. Nagyjából mekkora része egy éles ügynöknek „a modell”, és miből áll a többi??**

<details>
<summary>Válasz</summary>

A modell a rendszer kisebb részét teszi ki — gyakran körülbelül 20%-ra becsülik. A többit az üzemeltetés vázát alkotó elemek adják: üzemeltetés és verziókezelés, identitás és RBAC, külső tárolású állapot, hibakezelés, költségkövetés, kiértékelés, valamint emberi felügyeletet biztosító vezérlők. Az éles környezetbe lépés többnyire arról szól, hogy mindent felépítsünk *a* következtetési ciklus körül.
</details>

**2. Mikor választanál hosztolt ügynököt a kliens által hosztolt helyett??**

<details>
<summary>Válasz</summary>

Akkor válassz hosztolt ügynököt, ha meg szeretnéd tartani a saját keretrendszeredet és következtetési ciklusodat, miközben a Foundry kezeli a konténerek hosztolását, a végpontot, a skálázást, az identitást és a megfigyelhetőséget. A kódot és a függőségeket továbbra is neked kell karbantartanod. Kliens által hosztolt ügynököt válassz, ha ennek a kódnak a saját alkalmazásfolyamatodban kell maradnia; promptügynököt pedig akkor, ha azt szeretnéd, hogy a Foundry a vezénylést is kezelje.
</details>

**3. Miért kell egy skálázható ügynöknek állapotmentesnek lennie a saját folyamatmemóriájában??**

<details>
<summary>Válasz</summary>

Így bármelyik példány kezelhet bármilyen kérést, ami lehetővé teszi a horizontális skálázást ragadós munkamenetek nélkül. A felhasználónkénti beszélgetési állapotot külső helyen, például egy szálakat tároló tárban vagy memóriaszolgáltatásban kell tárolni. Ha az állapot a folyamatmemóriában lenne, újraindításkor elveszne, és a terhelést sem lehetne szabadon elosztani.
</details>

**4. Milyen problémát old meg a modellútválasztás, és hogyan kapcsolódik a kiértékeléshez??**

<details>
<summary>Válasz</summary>

Az útválasztás az egyszerű kéréseket egy kicsi, olcsó és gyors modellhez küldi, míg a nagy modellt a valódi következtetést igénylő feladatokra tartogatja; ezzel a késleltetést és a költséget is szabályozza. A kiértékeléshez azért kapcsolódik, mert a kiértékelés *bizonyítja* be, hogy a kis modell elég jó-e a kérések egy adott csoportjához — kiértékelés nélkül az útválasztás csak találgatás.
</details>

**5. Mi az a „kiértékelési kapu”, és hol helyezkedik el az életciklusban??**

<details>
<summary>Válasz</summary>

A kiértékelési kapu egy offline tesztkészletet futtat az ügynök új verzióján, és blokkolja a telepítést, ha az áthaladási arány nem éri el a küszöbértéket. Az életciklusban a „verzió” és a „telepítés” közé kerül, így a minőség a kiadás előfeltétele lesz, nem pedig olyasmi, amit csak a közzététel után ellenőrzünk.
</details>

**6. Miért kell az MCP-kiszolgálót nem megbízható határként kezelni éles környezetben??**

<details>
<summary>Válasz</summary>

Mert külső függőség, amelyet az ügynököd meghív. Rögzítened kell a verzióját, korlátozott jogosultságú identitással kell futtatnod, ellenőrizned kell a kimeneteit, korlátoznod kell a hívási gyakoriságot, és soha nem szabad titkokat felfedned előtte — ugyanazokat az óvintézkedéseket kell alkalmaznod, mint bármely külső függőség esetén. A kimenetei bekerülnek az ügynök következtetési folyamatába, ezért az ellenőrzés nélküli bizalom biztonsági kockázatot jelent.
</details>

**7. Melyik egyetlen változtatásnak van általában a legnagyobb hatása az éles ügynök költségére, és miért??**

<details>
<summary>Válasz</summary>

A modell megfelelő méretezése — vagyis a legkisebb olyan modell használata, amely még átmegy a kiértékelési kapun. A költséget főként a tokenek határozzák meg, és egy minőségi elvárásokat teljesítő kisebb modell szinte mindig olcsóbb egy nagyobbnál. A gyorsítótárazás és az útválasztás tovább csökkenti a költségeket, de az alapmodell helyes kiválasztásának van a legnagyobb közvetlen hatása.
</details>

**8. Milyen szerepet töltenek be a megfigyelhetőségben az olyan spanattribútumok, mint a `customer.tier` és a `routed.model` ??**

<details>
<summary>Válasz</summary>

A nyers trace-ekből megválaszolható üzleti kérdéseket formálnak. Attribútumok nélkül csak spanok tömegét látod; velük felteheted például, hogy „túl gyakran irányítjuk-e a vállalati ügyfeleket a kis modellhez?” vagy „melyik modell kezeli a leglassabb kéréseinket?”. Az attribútumok segítségével bonthatod fel a telemetriai adatokat az üzemeltetésed szempontjából fontos dimenziók szerint.
</details>

## Feladat

A laborból ismert ügyfélszolgálati ügynököt alakítsd át egy konkrét forgatókönyvhöz: **egy SaaS-vállalat előfizetéses számlázási ügyfélszolgálati ügynökéhez.**

A megoldásodnak a következőket kell tartalmaznia:

1. **Cseréld le az eszközöket** számlázáshoz kapcsolódókra: `get_subscription_status`, `get_invoice`, valamint `issue_credit` (jóváírások $50 $ felett emberi jóváhagyást igényelnek).
2. **Adj hozzá három RAG-dokumentumot** a vállalat visszatérítési szabályzatáról, számlázási ciklusáról és lemondási szabályzatáról.
3. **Bővítsd ki a kiértékelési tesztkészletet** legalább nyolc esetre, köztük legalább kettőre, amelyeknek *kell* aktiválniuk az emberi jóváhagyási folyamatot, és ellenőrizd, hogy a kiértékelési kapu megfelelően sikeresnek vagy sikertelennek minősíti-e az eredményt.
4. **Készíts egy költségjelentést**: miután tíz vegyes lekérdezést futtattál az ügynökön; írd ki, hányat kezelt a kis modell, hányat a nagy modell, és hányat szolgált ki a gyorsítótár.

Írj egy rövid bekezdést (egy Markdown-cellába) arról, hogy melyik modellútválasztási szabályt választottad, és hogyan ellenőriznéd valós forgalommal. Nincs egyetlen helyes válasz — azt értékeljük, hogy az éles környezetre vonatkozó szempontokat összefüggően kapcsolod-e össze.

## Összefoglalás

Ebben a leckében a Microsoft Foundry használatával prototípusból éles rendszerré alakítottál egy ügynököt:

- Megtanultad, hogy az éles használatra való áttérés főként a modell körüli **üzemeltetési váz** kialakításáról szól — az üzemeltetésről, az identitásról, az állapotkezelésről, a hibakezelésről, a költségekről, a minőségről és a bizalomról.
- Megismerted a három **telepítési mintát** — a kliens által hosztolt megoldást, a hosztolt ügynököket és az ügynökmunkafolyamatokat — és azt, hogy mikor melyik a megfelelő.
- Végigjártad az **ügynök életciklusát**, amelyben az offline **kiértékelés kiadási kapuként működik** , az online megfigyelhetőség pedig visszajuttatja a hibákat a tesztkészletbe.
- Alkalmaztad a **skálázási stratégiákat** — az állapotmentes kialakítást, a modellútválasztást, a gyorsítótárazást és a korlátozott párhuzamosságot —, és összekapcsoltad őket a **költségoptimalizálással**.
- Beépítetted a **nagyvállalati vezérlőket**: az RBAC-et, az emberi jóváhagyást és az éles használatra biztonságos MCP-integrációt.
- Felépítettél egy **éles használatra kész ügyfélszolgálati ügynököt** , amely futtatható kódban kapcsolja össze mindezeket a szempontokat.

A következő lecke az ellenkező irányú utat járja be: ahelyett, hogy felhőben skáláznád az ügynököket, a *helyi* fejlesztői gépedre hozod őket, és teljes egészében helyben futtatod.

## További források

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry-dokumentáció</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">A Microsoft Foundry Agent Service áttekintése</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Előző lecke

[Számítógép-használó ügynökök készítése (CUA)](../15-browser-use/README.md)

## Következő lecke

[Helyi MI-ügynökök létrehozása](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->