# Nasazování škálovatelných agentů pomocí Microsoft Foundry

![Nasazování škálovatelných agentů](../../../translated_images/cs/lesson-16-thumbnail.d78cace536bc5d50.webp)

V této části kurzu jste zatím vytvářeli agenty, kteří běží na vašem notebooku, uvnitř notebooku a jsou řízeni pomocí `az login` a několika proměnných prostředí. Přesně takhle je správné se to učit. Není to ale správný způsob, jak provozovat agenta, na kterém tisíce zákazníků závisejí ve tři ráno.

Tato lekce se zabývá rozdílem mezi „u mě na počítači to funguje“ a „v produkci to funguje spolehlivě a za přijatelnou cenu“. Tento rozdíl překleneme pomocí **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a to tak, že vytvoříme skutečného agenta zákaznické podpory s nástroji, vyhledáváním, pamětí, vyhodnocováním a monitorováním.

## Úvod

V této lekci se budeme věnovat těmto tématům:

- Rozdílu mezi **prototypovým agentem** a **nasazeným agentem**, a tomu, proč tato změna spočívá především ve všem, co je *kolem* modelu.
- **Vzory nasazení** agentů: hostovaní klientem, hostovaní službou (hostovaní agenti)a řízení pomocí pracovních postupů.
- Životní cyklus **agenta** v Microsoft Foundry — vytvoření, verzování, nasazení, vyhodnocení, sledování a vyřazení.
- **Strategie škálování**: směrování modelů, ukládání do mezipaměti, souběžnost a bezstavový návrh.
- **Pozorovatelnost** pomocí OpenTelemetry a trasování ve Foundry.
- **Optimalizace nákladů** výběrem modelu, směrováním a branami vyhodnocování.
- **Podniková hlediska**: správa, schvalování člověkem a bezpečný provoz serverů MCP v produkci.

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Zvolit správný vzor nasazení pro danou zátěž agenta.
- Nasadit agenta do Microsoft Foundry Agent Service tak, aby byl verzovaný, spravovaný a pozorovatelný.
- Instrumentovat agenta pro trasování a nastavit kanál vyhodnocování, který se spouští před každým vydáním.
- Používat směrování modelů a ukládání do mezipaměti, abyste při škálování udrželi latenci a náklady pod kontrolou.
- Přidat schvalovací bránu člověkem pro vysoce rizikové akce a bezpečně integrovat server MCP v produkci.

## Předpoklady

Tato lekce předpokládá, že jste absolvovali předchozí lekce a dobře se orientujete v těchto tématech:

- Vytváření agentů pomocí [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekce 14).
- [Používání nástrojů](../04-tool-use/README.md) (Lekce 4) a [agentického RAG](../05-agentic-rag/README.md) (Lekce 5).
- [Paměť agentů](../13-agent-memory/README.md) (Lekce 13) a [agentických protokolů / MCP](../11-agentic-protocols/README.md) (Lekce 11).
- [Pozorovatelnost a vyhodnocování](../10-ai-agents-production/README.md) (Lekce 10) — tato lekce na ni přímo navazuje.

Budete také potřebovat:

- Předplatné **Azure** a projekt **Microsoft Foundry** s alespoň jedním nasazeným chatovacím modelem.
- Přihlášené **Azure CLI** v adresáři projektu a přiřazenou roli **Foundry User** v projektu. Postupujte podle pokynů k [nastavení kurzu a ověření přihlášení](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíčky z úložiště [`requirements.txt`](../../../requirements.txt).

Pro celý notebook stačí jedno nasazení a data zásad uložená v paměti. Chcete-li vyzkoušet dvě úrovně směrování, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na skutečné názvy nasazení ve stejném projektu. Pokud chcete použít Azure AI Search, zadejte obojí: `AZURE_SEARCH_SERVICE_ENDPOINT` a klíč pro dotazy pouze pro čtení v `AZURE_SEARCH_API_KEY`. Existující index (`contoso-policies`, nebo `AZURE_SEARCH_INDEX_NAME`) musí obsahovat prohledávatelný text zásad a vracet jej v poli `content` . Notebook se dotazuje na index; nevytváří jej ani do něj nevkládá data.

## Od prototypu k produkci: co se skutečně mění

Prototypový a produkční agent sdílejí stejnou základní smyčku — uvažování, volání nástrojů, odpovídání. Mění se vše, co tuto smyčku obklopuje. Model tvoří možná 20 % produkčního agenta; zbývajících 80 % představuje jeho provozní kostra.

| Oblast | Prototyp | Produkce |
| --- | --- | --- |
| **Hostování** | Běží v notebooku | Běží jako hostovaná služba, je verzovaný a postupně zaváděný |
| **Identita** | Váš `az login` token | Spravovaná identita s omezenými oprávněními RBAC |
| **Stav** | Uložený v paměti, při restartu se ztratí | Ukládá se externě (úložiště vláken, služba paměti) |
| **Selhání** | Vidíte výpis zásobníku | Opakování pokusů, záložní řešení, fronta nedoručených zpráv, výstrahy |
| **Náklady** | „Je to pár centů“ | Sledují se u každého požadavku, směrují se, ukládají do mezipaměti a plánují |
| **Kvalita** | Výstup kontrolujete od oka | Automaticky se vyhodnocuje před každým vydáním |
| **Důvěryhodnost** | Schvalujete každou akci | Zásady + zapojení člověka u rizikových akcí |

Mějte tuto tabulku na paměti. Každá následující část odpovídá jednomu z těchto řádků.

## Vzory nasazení agentů

Budete používat tři vzory, často v kombinaci.

Než zvolíte produkční běhové prostředí, porovnejte si [typy agentů Microsoftu v kostce v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Promptového agenta ve Foundry zvolte, pokud vám stačí model, pokyny a nástroje; hostovaného agenta zvolte, pokud potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů. Promptový agent s prostředím Microsoft Copilot (verze Preview) přidává spravované vícekrokové zpracování souborů, nástrojů a dovedností, ale Microsoft tuto verzi Preview nedoporučuje pro produkční zátěž. Toto prostředí je volbou běhového prostředí pro promptového agenta, nikoli samostatným typem agenta.

### 1. Agenti hostovaní klientem

Objekt agenta je součástí *vašeho* aplikačního procesu. Váš kód volá přímo poskytovatele modelu; smyčka uvažování běží ve vaší službě. Takto postupovaly všechny předchozí lekce.

- **Použijte, když** potřebujete plnou kontrolu nad smyčkou, vlastní middleware nebo agenta vkládáte do existujícího backendu.
- **Kompromis**: škálování, stav a odolnost zajišťujete sami.

### 2. Hostovaní agenti (Foundry Agent Service)

Zabalte vlastní kód agenta a framework do kontejneru. Váš kód řídí smyčku uvažování a orchestraci; Foundry spouští kontejner a poskytuje koncový bod, identitu, škálování a pozorovatelnost. To se liší od promptového agenta, u něhož Foundry řídí také orchestraci.

- **Použijte, když** potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů s hostováním spravovaným Foundry.
- **Kompromis**: stále spravujete logiku agenta a jeho závislosti, přestože hostování zajišťuje Foundry.

### 3. Pracovní postupy agentů

Více agentů (a nástrojů) se skládá do grafu s explicitním řízením toku — sekvenčními kroky, větvením, uzly schvalování člověkem a trvalými kontrolními body, které lze pozastavit a obnovit. Jde o funkci Microsoft Agent Framework **Workflows** využitou v měřítku nasazení.

- **Použijte, když** jeden úkol zahrnuje několik specializovaných agentů nebo vyžaduje schválení v průběhu procesu.
- **Kompromis**: více pohyblivých částí; vyžaduje pozorovatelnost na úrovni orchestrace.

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

## Životní cyklus agenta v Microsoft Foundry

Nasazení agenta není jednorázová `push`. Je to cyklus a velmi připomíná cyklus vydávání softwaru, protože přesně tím je.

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

Základní myšlenka převzatá z [lekce 10](../10-ai-agents-production/README.md): **offline vyhodnocování je kontrolní brána, nikoli něco, co se řeší až dodatečně.** Nová verze agenta se nevydá, dokud nesplní vaše prahové hodnoty vyhodnocení. Online pozorovatelnost pak přenáší skutečná selhání zpět do vaší offline testovací sady. To je celý cyklus.

## Strategie škálování

Škálování agenta se liší od škálování bezstavového webového rozhraní API, protože každý požadavek může vyvolat několik nákladných volání modelu a nástrojů. Většinu zátěže zvládnou čtyři techniky.

**Bezstavové zpracování požadavků.** Neukládejte ve své procesní paměti stav jednotlivých uživatelů. Ukládejte konverzační vlákna do úložiště vláken Foundry nebo do služby paměti, aby kterýkoli požadavek mohla zpracovat kterákoli instance. Díky tomu můžete škálovat horizontálně — přidávat instance bez nutnosti trvalých relací.

**Směrování modelů.** Ne každý požadavek vyžaduje váš nejvýkonnější (a nejdražší) model. Jednoduché požadavky — klasifikaci záměrů či krátké faktické odpovědi — směrujte do malého, rychlého modelu a velký model si nechte pro skutečně náročné uvažování. Funkce Foundry **Model Router** to může dělat za vás, případně si můžete sami vytvořit jednoduchý klasifikátor. V laboratoři vytvoříte vlastní verzi.

**Ukládání odpovědí do mezipaměti.** Mnohé dotazy na podporu jsou téměř totožné („Jak si resetuji heslo?“). Ukládejte odpovědi na časté otázky do mezipaměti a poskytujte je bez volání modelu. I poměrně nízká míra zásahů do mezipaměti výrazně snižuje náklady a latenci.

**Souběžnost a řízení zahlcení.** Poskytovatelé modelů mají limity rychlosti. Omezte souběžnost, používejte opakování pokusů s exponenciálním prodlužováním prodlev a při selhání reagujte elegantně (fronta se zprávou „pracujeme na tom“ je lepší než chyba 500).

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

## Pozorovatelnost v produkci

Nemůžete provozovat něco, co nevidíte. Jak jsme probírali v lekci 10, Microsoft Agent Framework nativně generuje trasování **OpenTelemetry** — z každého volání modelu, vyvolání nástroje a kroku orchestrace se stane úsek. V produkci tyto úseky exportujete do Microsoft Foundry (nebo jiného backendu kompatibilního s OTel) abyste mohli:

- Sledovat jednu stížnost zákazníka od začátku do konce napříč všemi voláními modelu a nástrojů.
- Sledovat latenci p50/a p95 a náklady na požadavek v čase.
- Upozornit na nárůst četnosti chyb a neobvyklé náklady dříve, než si jich (všimnou vaši uživatelé) nebo finanční tým.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributy jako `customer.tier` a `routed.model` mění záplavu tras na otázky, na které lze odpovědět („Směrují se podnikoví zákazníci příliš často do malého modelu?“).

## Optimalizace nákladů

Náklady produkčních agentů určují především tokeny. Tři páky seřazené podle dopadu:

1. **Zvolte model odpovídající potřebám.** Malý model, který splní vaši vyhodnocovací bránu, je téměř vždy levnější než velký model, který ji také splní. Pomocí vyhodnocování *prokažte* že malý model stačí, místo abyste z opatrnosti automaticky volili ten největší.
2. **Směrujte podle složitosti.** Jak už bylo řečeno — ceny velkého modelu plaťte jen za požadavky, které vyžadují jeho schopnosti uvažování.
3. **Agresivně využívejte mezipaměť.** Nejlevnější volání modelu je to, které vůbec neprovedete.

Vyhodnocovací brány a řízení nákladů jsou táž disciplína nahlížená ze dvou úhlů: vyhodnocování určuje *minimální úroveň kvality*, směrování a ukládání do mezipaměti vás udržují co nejblíže této hranici z hlediska *nákladů* .

## Hlediska podnikového nasazení

**Správa.** Hostovaní agenti přebírají z Foundry řízení přístupu na základě rolí (RBAC), zabezpečení obsahu a protokolování auditu. Každému agentovi přidělte spravovanou identitu s minimálními potřebnými oprávněními — přístup ke znalostní bázi pouze pro čtení, omezený přístup k rozhraní API systému pro správu požadavků a nic navíc.

**Zapojení člověka.** Některé akce jsou příliš závažné na to, abyste je plně automatizovali — například vydání refundace, smazání účtu nebo eskalaci právnímu týmu. Microsoft Agent Framework podporuje nástroje vyžadující **schválení** : agent navrhne akci, její provedení se pozastaví, člověk ji schválí nebo zamítne a pracovní postup pokračuje. S tímto mechanismem jste se seznámili v [lekci 6](../06-building-trustworthy-agents/README.md); nyní jej nasadíte.

**MCP v produkci.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používat externí nástroje prostřednictvím standardního rozhraní. V produkci považujte každý server MCP za nedůvěryhodnou hranici: pevně určete verzi serveru, spouštějte jej s omezenou identitou, ověřujte jeho výstupy a nikdy mu nezpřístupňujte tajné údaje. Server MCP je závislost a závislosti je třeba aktualizovat, auditovat a omezovat jejich četnost požadavků.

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

Tyto tři diagramy — vývoj, nasazení a běh — znázorňují téhož agenta ve třech etapách jeho života. Následující laboratorní cvičení vás provede jeho vytvořením.

## Praktické cvičení: produkčně připravený agent zákaznické podpory

Otevřete [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a projděte si ho od začátku do konce. Sestavíte **agenta zákaznické podpory Contoso** se všemi zapojenými aspekty produkčního provozu:

1. **Volání nástrojů** — zjišťování stavu objednávek a zakládání žádostí o podporu.
2. **RAG** — odpovídání na dotazy ohledně zásad na základě znalostní báze (Azure AI Search, se záložním řešením využívajícím data v paměti, takže notebook poběží i bez prostředku Search).
3. **Paměť** — zapamatování zákazníka v průběhu konverzace.
4. **Směrování modelů** — klasifikátor složitosti směruje každý požadavek do malého nebo velkého modelu.
5. **Ukládání odpovědí do mezipaměti** — opakované dotazy se obslouží z mezipaměti.
6. **Schvalování člověkem** — refundace nad stanovenou hranici se pozastaví a čekají na schválení člověkem.
7. **Kanál vyhodnocování** — malá offline testovací sada hodnotí agenta a slouží jako kontrolní brána před vydáním.
8. **Pozorovatelnost** — trasování OpenTelemetry kolem každého požadavku.

### Průvodce

Notebook je uspořádán tak, že každý aspekt produkčního provozu tvoří samostatnou, spustitelnou část. Jeho jádrem je obslužná rutina požadavků kombinující směrování a ukládání do mezipaměti:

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

Kontrolní brána vyhodnocování, která chrání vydání, vypadá takto:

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

Přečtěte si každý řádek — notebook záměrně udržuje základní prvky jednoduché, aby nic nebylo skryté za voláním frameworku.

## Ověření nasazeného agenta pomocí testů smoke

Výše uvedená vyhodnocovací brána běží *offline* proti objektu agenta. Jakmile agenta nasadíte jako hostovaného agenta, budete potřebovat ještě jednu, ještě levnější kontrolu: **odpovídá nasazený koncový bod skutečně?**

Úspěšné nasazení pouze dokazuje, že řídicí rovina přijala definici — nedokazuje, že agent odpovídá. Chybějící závislost, nesprávné směrování modelu nebo vypršené připojení mohou způsobit, že nasazení svítí zeleně, ale nevrací žádné výsledky. Rychlý **kouřový test** to odhalí během několika sekund při každém nasazení, aniž by vyžadoval náklady na úplné vyhodnocení.

Toto úložiště obsahuje připravenou pipeline pro kouřové testy, která využívá [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje prompty a aserce pro agenta podpory Contoso (odpovědi na otázky týkající se zásad podložené zdroji, vyhledání objednávky, udržení tématu a návaznost konverzace napříč více tahy). Katalogy pro agenty v dalších lekcích jsou uloženy vedle něj — viz [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se přihlásí pomocí Azure OIDC a odešle každý prompt metodou POST na endpoint Responses agenta; při nesplnění kterékoli aserce úlohu ukončí chybou.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spusťte ho na kartě **Actions** po nasazení agenta a zadejte endpoint projektu Foundry a název agenta. Federovaná identita volá endpoint, aniž by agenta upravovala: udělte jí roli **Foundry Agent Consumer** pro agenta, nebo pro projekt, chcete-li testovat více agentů. Jednotlivé vrstvy si představte jako pyramidu: kouřové testy (je agent dostupný a odpovídá?) se spouštějí při každém nasazení, offline vyhodnocení (je dostatečně dobrý pro vydání?) se spouští před povýšením a online vyhodnocení (jak si vede v reálném provozu?) běží nepřetržitě.

## Ověření znalostí

Než přejdete k zadání, ověřte si, co jste se naučili.

**1. Přibližně jakou část produkčního agenta tvoří „model“ a co tvoří zbytek?**

<details>
<summary>Odpověď</summary>

Model je jen menší část systému — často se uvádí přibližně 20 %. Zbytek tvoří provozní kostra: hostování a verzování, identita a RBAC, externě uložený stav, zpracování chyb, sledování nákladů, vyhodnocování a řízení s účastí člověka. Přechod do produkce spočívá především ve vybudování všeho *kolem* smyčky uvažování.
</details>

**2. Kdy byste zvolili Hosted Agent namísto agenta hostovaného klientem?**

<details>
<summary>Odpověď</summary>

Hosted Agent zvolte, pokud chcete zachovat vlastní framework a smyčku uvažování a přitom nechat Foundry spravovat hostování kontejneru, endpoint, škálování, identitu a observabilitu. Svůj kód a závislosti stále spravujete sami. Agenta hostovaného klientem zvolte, když daný kód musí zůstat ve vlastním aplikačním procesu; prompt agenta zvolte, chcete-li, aby Foundry spravovalo i orchestrace.
</details>

**3. Proč musí být škálovatelný agent ve vlastní paměti procesu bezstavový?**

<details>
<summary>Odpověď</summary>

Díky tomu může libovolná instance zpracovat libovolný požadavek, což umožňuje horizontální škálování bez připoutaných relací. Stav konverzace jednotlivých uživatelů se ukládá externě do úložiště vláken nebo služby paměti. Pokud by stav zůstával v paměti procesu, při restartu byste o něj přišli a nemohli byste volně rozdělovat zátěž.
</details>

**4. Jaký problém řeší směrování modelů a jak souvisí s vyhodnocováním?**

<details>
<summary>Odpověď</summary>

Směrování posílá jednoduché požadavky malému, levnému a rychlému modelu a velký model vyhrazuje pro skutečné uvažování, čímž řídí latenci i náklady. Souvisí s vyhodnocováním, protože právě vyhodnocování *prokazuje* že malý model stačí pro určitou skupinu požadavků — směrování bez vyhodnocování je pouhé hádání.
</details>

**5. Co je „brána vyhodnocení“ a kde se nachází v životním cyklu?**

<details>
<summary>Odpověď</summary>

Brána vyhodnocení spustí offline testovací sadu proti nové verzi agenta a zablokuje nasazení, pokud míra úspěšnosti nepřekročí stanovený práh. V životním cyklu se nachází mezi kroky „verze“ a „nasazení“ a činí z kvality podmínku vydání, nikoli něco, co kontrolujete až po vydání.
</details>

**6. Proč by se měl server MCP v produkci považovat za nedůvěryhodnou hranici?**

<details>
<summary>Odpověď</summary>

Protože jde o externí závislost, kterou váš agent volá. Měli byste připnout její verzi, spouštět ji s identitou omezenou na potřebná oprávnění, ověřovat její výstupy, omezovat její rychlost a nikdy jí nevystavovat tajné údaje — stejně jako u každé závislosti třetí strany. Její výstupy vstupují do uvažování agenta, takže důvěřovat jim bez ověření představuje bezpečnostní riziko.
</details>

**7. Která jediná změna má obvykle největší vliv na náklady produkčního agenta a proč?**

<details>
<summary>Odpověď</summary>

Správná volba velikosti modelu — použití nejmenšího modelu, který stále projde vaší branou vyhodnocení. Nákladům dominují tokeny a menší model splňující požadovanou úroveň kvality je téměř vždy levnější než větší model. Ukládání do mezipaměti a směrování pak náklady dále snižují, ale výběr správného základního modelu má největší prvotní dopad.
</details>

**8. Jakou roli hrají atributy spanů, jako jsou `customer.tier` a `routed.model` v observabilitě?**

<details>
<summary>Odpověď</summary>

Proměňují surové trasování v otázky týkající se provozu, na které lze získat odpověď. Bez atributů máte před sebou zeď spanů; s nimi se můžete zeptat: „Směrujeme podnikové zákazníky příliš často na malý model?“ nebo „Který model zpracovává naše nejpomalejší požadavky?“ Atributy umožňují členit telemetrii podle hledisek důležitých pro váš provoz.
</details>

## Zadání

Vezměte agenta zákaznické podpory z praktického cvičení a přizpůsobte ho konkrétnímu scénáři: **agent podpory pro fakturaci předplatného ve společnosti SaaS.**

Vaše řešení by mělo:

1. **Nahradit nástroje** nástroji pro fakturaci: `get_subscription_status`, `get_invoice`, a `issue_credit` (kredity nad $50 vyžadují schválení člověkem).
2. **Přidat tři dokumenty RAG** pokrývající zásady vracení peněz, fakturační cyklus a zásady rušení předplatného společnosti.
3. **Rozšířit sadu vyhodnocení** alespoň na osm případů, včetně alespoň dvou, které *mají* spustit cestu vyžadující schválení člověkem, a ověřit, že vaše brána vyhodnocení správně povolí, nebo zamítne nasazení.
4. **Přidat jeden přehled nákladů**: po spuštění deseti různých dotazů přes agenta vypište, kolik jich bylo směrováno na malý model, kolik na velký model a kolik bylo obslouženo z mezipaměti.

Napište krátký odstavec (v buňce Markdown) a vysvětlete, jaké pravidlo směrování modelů jste zvolili a jak byste ho ověřili na skutečném provozu. Neexistuje jediná správná odpověď — hodnotí se, zda jsou jednotlivé aspekty produkčního provozu smysluplně propojené.

## Shrnutí

V této lekci jste pomocí Microsoft Foundry převedli agenta z prototypu do produkce:

- Přechod do produkce spočívá především ve vybudování **provozní kostry** kolem modelu — hostování, identita, stav, zpracování chyb, náklady, kvalita a důvěra.
- Naučili jste se tři **vzory nasazení** — hostování klientem, Hosted Agents a Agent Workflows — a kdy se který hodí.
- Prošli jste **životní cyklus agenta**, v němž offline **vyhodnocení slouží jako brána pro vydání** a online observabilita vrací informace o chybách do testovací sady.
- Použili jste **strategie škálování** — bezstavový návrh, směrování modelů, ukládání do mezipaměti a omezenou souběžnost — a propojili je s **optimalizací nákladů**.
- Zapojili jste **podnikové kontroly**: RBAC, schvalování s účastí člověka a bezpečnou integraci MCP pro produkční prostředí.
- Vytvořili jste **agenta zákaznické podpory připraveného pro produkci** který propojuje všechny tyto aspekty v kódu, jenž lze spustit.

V další lekci se vydáte opačným směrem: místo škálování agentů do cloudu je přenesete *zpět* na jeden vývojářský počítač a spustíte je zcela lokálně.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentace Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Přehled služby Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Jste připraveni na vydání?

Seznámili jste se s provozní kostrou produkčního agenta: vzory nasazení, brány vyhodnocení, observabilita, řízení nákladů a podnikové ochranné prvky. Lekce 17 a 18 pokračují v kurzu tématy lokálních agentů a zabezpečení agentů. Chcete-li projít samostatnou cestu k produkci od začátku do konce, která tyto postupy propojí na jednom agentovi, podívejte se na:

**[Budování AI agentů od nuly až do produkce](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je určen k postupnému studiu a využívá jeden příklad: agenta pro **zaškolování vývojářů**. Provede tohoto agenta celým životním cyklem:

- **Návrh**, a poté **vytvoření** pomocí Microsoft Agent Framework.
- **Vyhodnocení** v Microsoft Foundry, se stejnou myšlenkou brány pro vydání jako v této lekci.
- **Nasazení** jako hostovaného agenta a jeho příprava pro produkci: správa, paměť, sada nástrojů přes MCP a A2A.

Kurz propojuje produkční témata probíraná zde prostřednictvím celého životního cyklu jednoho agenta.

## Předchozí lekce

[Vytváření agentů pro práci s počítačem (CUA)](../15-browser-use/README.md)

## Další lekce

[Vytváření lokálních AI agentů](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->