# Nasazování škálovatelných agentů pomocí Microsoft Foundry

![Nasazování škálovatelných agentů](../../../translated_images/cs/lesson-16-thumbnail.d78cace536bc5d50.webp)

V této fázi kurzu jste vytvořili agenty, kteří běží na vašem notebooku, uvnitř notebooku, řízeni pomocí `az login` a několika proměnných prostředí. Přesně tak je správné se to učit. Takto ale není správné provozovat agenta, na kterém tisíce zákazníků závisejí ve tři ráno.

Tato lekce se zabývá rozdílem mezi „funguje to na mém počítači“ a „funguje to spolehlivě a cenově dostupně v produkčním prostředí“. Tento rozdíl překleneme pomocí **Microsoft Foundry** a **Microsoft Foundry Agent Service** a uděláme to tak, že vytvoříme skutečného agenta zákaznické podpory s nástroji, vyhledáváním, pamětí, vyhodnocováním a monitorováním.

## Úvod

Tato lekce se bude věnovat:

- Rozdílu mezi **prototypovým agentem** a **nasazeným agentem** a tomu, proč se přechod týká hlavně všeho *okolo* modelu.
- **Vzorcům nasazení** agentů: hostování na straně klienta, hostování jako služba (Hosted Agents) a orchestrace pracovních postupů.
- **Životnímu cyklu agenta** v Microsoft Foundry — vytvoření, verzování, nasazení, vyhodnocení, sledování, vyřazení.
- **Strategiím škálování**: směrování modelů, ukládání do mezipaměti, souběžnost a bezstavový návrh.
- **Pozorovatelnosti** pomocí OpenTelemetry a trasování Foundry.
- **Optimalizaci nákladů** prostřednictvím výběru modelů, směrování a bran pro vyhodnocování.
- **Aspektům podnikového nasazení**: řízení, schvalování člověkem a bezpečný provoz serverů MCP v produkčním prostředí.

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Zvolit vhodný vzorec nasazení pro danou úlohu agenta.
- Nasadit agenta do Microsoft Foundry Agent Service tak, aby měl verze, podléhal řízení a byl pozorovatelný.
- Instrumentovat agenta pro trasování a nastavit kanál vyhodnocování, který se spustí před každým vydáním.
- Použít směrování modelů a ukládání do mezipaměti, abyste udrželi latenci a náklady pod kontrolou i při velkém zatížení.
- Přidat bránu pro schválení člověkem u vysoce rizikových akcí a bezpečně integrovat server MCP do produkčního prostředí.

## Požadavky

Tato lekce předpokládá, že jste dokončili předchozí lekce a že se dobře orientujete v následujících tématech:

- Vytváření agentů pomocí [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekce 14).
- [Použití nástrojů](../04-tool-use/README.md) (lekce 4) a [Agentic RAG](../05-agentic-rag/README.md) (lekce 5).
- [Paměť agentů](../13-agent-memory/README.md) (lekce 13) a [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (lekce 11).
- [Pozorovatelnost a vyhodnocování](../10-ai-agents-production/README.md) (lekce 10) — tato lekce na ni přímo navazuje.

Budete také potřebovat:

- **Předplatné Azure** a **projekt Microsoft Foundry** s alespoň jedním nasazeným chatovacím modelem.
- **Azure CLI** přihlášené k adresáři projektu, s rolí **Foundry User** v projektu. Postupujte podle pokynů k [nastavení kurzu a ověření přihlášení](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíčky z úložiště [`requirements.txt`](../../../requirements.txt).

Pro celý notebook stačí jedno nasazení a data zásad v paměti. Chcete-li vyzkoušet dvě úrovně směrování, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na skutečné názvy nasazení ve stejném projektu. Pokud chcete použít Azure AI Search, zadejte `AZURE_SEARCH_SERVICE_ENDPOINT` i klíč pro dotazování pouze pro čtení v `AZURE_SEARCH_API_KEY`. Existující index (`contoso-policies` nebo `AZURE_SEARCH_INDEX_NAME`) musí obsahovat prohledávatelný text zásad a vracet ho v načitatelném poli `content`. Notebook index prohledává; nevytváří ho ani neplní daty.

## Od prototypu k produkčnímu prostředí: co se skutečně mění

Prototypový agent a produkční agent sdílejí stejnou základní smyčku — uvažovat, volat nástroje, odpovídat. Mění se vše, co tuto smyčku obklopuje. Model tvoří možná 20 % produkčního agenta; zbývajících 80 % představuje jeho provozní kostra.

| Aspekt | Prototyp | Produkční prostředí |
| --- | --- | --- |
| **Hostování** | Běží ve vašem notebooku | Běží jako hostovaná služba, která je verzovaná a postupně nasazovaná |
| **Identita** | Váš token `az login` | Spravovaná identita s omezenými oprávněními RBAC |
| **Stav** | V paměti, při restartu se ztratí | Ukládá se externě (úložiště vláken, služba paměti) |
| **Selhání** | Zobrazí se vám trasování zásobníku | Opakované pokusy, náhradní řešení, fronta nedoručených zpráv, výstrahy |
| **Náklady** | „Stojí to pár centů“ | Sledují se pro každý požadavek, směrují se, ukládají do mezipaměti a řídí se rozpočtem |
| **Kvalita** | Výstup posoudíte od oka | Před každým vydáním se automaticky vyhodnocuje |
| **Důvěra** | Každou akci schvalujete vy | Zásady + člověk v procesu u rizikových akcí |

Mějte tuto tabulku na paměti. Každá z následujících částí odpovídá jednomu z těchto řádků.

## Vzorce nasazení agentů

Budete používat tři vzorce, často v kombinaci.

Než zvolíte produkční prostředí pro běh, porovnejte [typy agentů Microsoftu v kostce v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Zvolte promptového agenta Foundry, pokud vám stačí model, pokyny a nástroje, nebo hostovaného agenta, pokud potřebujete vlastní framework, stav, middleware či orchestraci více agentů. Promptový agent s prostředím Microsoft Copilot (verze Preview) umožňuje spravované vícekrokové zpracování souborů a nástrojů a práci se schopnostmi, ale Microsoft tuto verzi Preview pro produkční úlohy nedoporučuje. Toto prostředí je volbou běhového prostředí pro promptového agenta, nikoli samostatným typem agenta.

### 1. Agenti hostovaní na straně klienta

Objekt agenta se nachází přímo v procesu *vaší* aplikace. Váš kód volá poskytovatele modelu přímo; smyčka uvažování běží ve vaší službě. Takto pracovaly všechny předchozí lekce.

- **Použijte, když** potřebujete úplnou kontrolu nad smyčkou, vlastní middleware nebo když agenta vkládáte do existujícího back-endu.
- **Kompromis**: škálování, stav a odolnost zajišťujete sami.

### 2. Hostovaní agenti (Foundry Agent Service)

Zabalte vlastní kód agenta a framework do kontejneru. Váš kód zajišťuje smyčku uvažování a orchestraci; Foundry spouští kontejner a poskytuje koncový bod, identitu, škálování a pozorovatelnost. To se liší od promptového agenta, u kterého orchestraci zajišťuje také Foundry.

- **Použijte, když** potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů s hostováním spravovaným službou Foundry.
- **Kompromis**: i když hostování spravuje Foundry, stále udržujete logiku agenta a jeho závislosti.

### 3. Pracovní postupy agentů

Více agentů (a nástrojů) se skládá do grafu s explicitním tokem řízení — sekvenční kroky, větvení, uzly schvalování člověkem a trvalé kontrolní body, které mohou běh pozastavit a obnovit. Jde o funkci **Workflows** v Microsoft Agent Framework použitou při nasazení ve velkém měřítku.

- **Použijte, když** jeden úkol zahrnuje několik specializovaných agentů nebo vyžaduje schvalovací krok uprostřed.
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

Nasazení agenta není jednorázový `push`. Je to cyklus a připomíná cyklus vydávání softwaru, protože přesně tím také je.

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

Klíčová myšlenka převzatá z [lekce 10](../10-ai-agents-production/README.md): **offline vyhodnocování je podmínkou vydání, nikoli dodatečnou úvahou.** Nová verze agenta se nevydá, pokud nesplní vaše prahové hodnoty vyhodnocení. Online pozorovatelnost pak vrací skutečná selhání z praxe do vaší offline testovací sady. To je celý cyklus.

## Strategie škálování

Škálování agenta se liší od škálování bezstavového webového rozhraní API, protože každý požadavek může vyvolat několik nákladných volání modelu a nástrojů. Většinu zátěže pokryjí čtyři techniky.

**Bezstavové zpracování požadavků.** Neukládejte do paměti procesu žádný stav jednotlivých uživatelů. Ukládejte konverzační vlákna do úložiště vláken Foundry nebo do služby paměti, aby libovolná instance mohla zpracovat libovolný požadavek. Díky tomu můžete horizontálně škálovat — přidávat instance bez připoutání relací ke konkrétní instanci.

**Směrování modelů.** Ne každý požadavek potřebuje váš nejschopnější (a nejdražší) model. Jednoduché požadavky — klasifikaci záměru, krátké faktické odpovědi — směrujte na malý, rychlý model a velký model ponechte pro skutečné uvažování. To za vás může dělat **Model Router** ve Foundry, případně můžete sami vytvořit jednoduchý klasifikátor. Verzi vytvořenou vlastními silami si sestavíte v laboratorním cvičení.

**Ukládání odpovědí do mezipaměti.** Mnoho dotazů na podporu se téměř opakuje („jak si resetuji heslo?“). Odpovědi na časté otázky ukládejte do mezipaměti a poskytujte je bez volání modelu. I poměrně nízká míra zásahů do mezipaměti znatelně snižuje náklady a latenci.

**Souběžnost a řízení zpětného tlaku.** Poskytovatelé modelů mají limity rychlosti. Omezte souběžnost, používejte opakované pokusy s exponenciálním prodlužováním prodlev a při selhání reagujte elegantně (odpověď „pracujeme na tom“, zařazená do fronty, je lepší než chyba 500).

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

## Pozorovatelnost v produkčním prostředí

Nemůžete provozovat něco, co nevidíte. Jak jsme probrali v lekci 10, Microsoft Agent Framework nativně vytváří trasování **OpenTelemetry** — každé volání modelu, vyvolání nástroje a krok orchestrace se stane rozsahem. V produkčním prostředí tyto rozsahy exportujete do Microsoft Foundry (nebo libovolného backendu kompatibilního s OTel), abyste mohli:

- Sledovat jedinou stížnost zákazníka od začátku do konce napříč všemi voláními modelů a nástrojů.
- Sledovat latenci p50/p95 a náklady na požadavek v čase.
- Upozornit na nárůst četnosti chyb a neobvyklé náklady dříve, než si toho všimnou vaši uživatelé (nebo finanční tým).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributy jako `customer.tier` a `routed.model` mění záplavu trasování na otázky, na které lze odpovědět („nejsou podnikoví zákazníci příliš často směrováni na malý model?“).

## Optimalizace nákladů

V produkčních agentech tvoří největší část nákladů tokeny. Tři možnosti, seřazené podle dopadu:

1. **Zvolte správnou velikost modelu.** Malý model, který splní vaši podmínku vyhodnocení, je téměř vždy levnější než velký model, který ji také splní. Pomocí vyhodnocování *dokažte*, že malý model dostačuje, místo abyste z opatrnosti automaticky volili ten největší.
2. **Směrujte podle složitosti.** Jak už bylo uvedeno — cenu velkého modelu plaťte pouze u požadavků, které vyžadují uvažování velkého modelu.
3. **Důsledně ukládejte do mezipaměti.** Nejlevnější volání modelu je to, které vůbec neprovedete.

Brány pro vyhodnocování a řízení nákladů představují tutéž disciplínu ze dvou úhlů: vyhodnocování určuje *minimální úroveň kvality*, směrování a ukládání do mezipaměti pak udržují *náklady* co nejblíže této hranici.

## Aspekty podnikového nasazení

**Řízení.** Hostovaní agenti dědí řízení přístupu RBAC, bezpečnost obsahu a protokolování auditu služby Foundry. Každému agentovi přidělte spravovanou identitu s nejnižšími potřebnými oprávněními — přístup pouze pro čtení ke znalostní bázi, přístup s omezeným rozsahem k rozhraní API pro správu požadavků na podporu, nic víc.

**Člověk v procesu.** Některé akce mají příliš závažné důsledky na to, aby se plně automatizovaly — vystavení refundace, smazání účtu, předání právnímu týmu. Microsoft Agent Framework podporuje nástroje vyžadující **schválení**: agent navrhne akci, provádění se pozastaví, člověk ji schválí nebo zamítne a pracovní postup pokračuje. Základní mechanismus jste viděli v [lekci 6](../06-building-trustworthy-agents/README.md); zde ho nasadíte.

**MCP v produkčním prostředí.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používat externí nástroje prostřednictvím standardního rozhraní. V produkčním prostředí považujte každý server MCP za nedůvěryhodnou hranici: připněte verzi serveru, spusťte ho s identitou s omezenými oprávněními, ověřujte jeho výstupy a nikdy mu nezpřístupňujte tajné údaje. Server MCP je závislost a závislosti se aktualizují, auditují a omezují se u nich četnosti požadavků.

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

Tato tři schémata — vývoj, nasazení, běh — představují téhož agenta ve třech etapách jeho životního cyklu. Následující laboratorní cvičení vás provede jeho vytvořením.

## Praktické laboratorní cvičení: agent zákaznické podpory připravený pro produkci

Otevřete [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a projděte ho od začátku do konce. Sestavíte **agenta zákaznické podpory Contoso**, do kterého budou zapojeny všechny aspekty produkčního prostředí:

1. **Volání nástrojů** — zjišťování stavu objednávek a zakládání požadavků na podporu.
2. **RAG** — odpovídání na otázky o zásadách z znalostní báze (Azure AI Search s náhradním řešením v paměti, takže notebook běží i bez prostředku Search).
3. **Paměť** — zapamatování zákazníka napříč jednotlivými zprávami konverzace.
4. **Směrování modelů** — klasifikátor složitosti směruje každý požadavek na malý nebo velký model.
5. **Ukládání odpovědí do mezipaměti** — opakované otázky se vyřizují z mezipaměti.
6. **Schválení člověkem** — refundace přesahující stanovený limit se pozastaví a vyžadují schválení člověkem.
7. **Kanál vyhodnocování** — malá offline testovací sada ohodnotí agenta a slouží jako podmínka vydání.
8. **Pozorovatelnost** — trasování OpenTelemetry kolem každého požadavku.

### Průvodce

Notebook je uspořádaný tak, aby každá záležitost týkající se produkčního prostředí tvořila samostatnou, spustitelnou část. Jeho jádrem je obsluha požadavků se směrováním a ukládáním do mezipaměti:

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

Brána vyhodnocování, která kontroluje vydání, vypadá takto:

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

Přečtěte si každý řádek — v notebooku jsou základní mechanismy záměrně jednoduché, aby se nic neskrývalo za voláním frameworku.

## Ověření nasazeného agenta pomocí testů funkčnosti

Výše uvedená brána vyhodnocování běží *offline* proti vašemu objektu agenta. Jakmile agenta nasadíte jako hostovaného agenta, potřebujete ještě jednu, ještě levnější kontrolu: **odpovídá nasazený koncový bod skutečně?**

„Úspěšné“ nasazení pouze dokazuje, že řídicí rovina přijala definici — nedokazuje, že agent odpovídá. Chybějící závislost, nesprávné směrování modelu nebo vypršené připojení mohou způsobit, že nasazení zůstane označené zeleně, ale nevrátí nic. **Kouřový test** to odhalí během několika sekund při každém nasazení, aniž by bylo nutné platit za úplné vyhodnocení.

Toto úložiště obsahuje připravený kanál pro kouřové testy postavený na akci GitHubu [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje výzvy a kontroly pro agenta podpory Contoso (odpovědi na dotazy ohledně zásad podložené fakty, vyhledání objednávky, držení se tématu a kontinuitu konverzace napříč více tahy). Katalogy pro agenty z dalších lekcí jsou uloženy vedle něj — viz [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se přihlásí pomocí Azure OIDC a odešle každou výzvu metodou POST na koncový bod Responses agenta; pokud některá kontrola neprojde, úloha selže.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spusťte ho na kartě **Actions**, jakmile bude váš agent nasazený, a zadejte koncový bod projektu Foundry a název agenta. Federovaná identita volá koncový bod, aniž by agenta upravovala: udělte jí roli **Foundry Agent Consumer** pro agenta nebo pro projekt, pokud chcete testovat více agentů. Přemýšlejte o vrstvách jako o pyramidě: kouřové testy (je agent dostupný a odpovídá?) se spouštějí při každém nasazení, offline vyhodnocení (je dost dobrý na vydání?) se spouští před povýšením a online vyhodnocení (jak si vede v praxi?) běží nepřetržitě.

## Ověření znalostí

Ověřte si své znalosti, než přejdete k zadání.

**1. Přibližně jakou část produkčního agenta tvoří „model“ a co tvoří zbytek?**

<details>
<summary>Odpověď</summary>

Model je jen menší část systému — často se uvádí přibližně 20 %. Zbytek tvoří provozní kostra: hostování a správa verzí, identita a RBAC, externě uložený stav, zpracování selhání, sledování nákladů, vyhodnocování a kontroly se zapojením člověka. Přechod do produkce spočívá především ve vybudování všeho *kolem* smyčky uvažování.
</details>

**2. Kdy byste zvolili hostovaného agenta místo agenta hostovaného klientem?**

<details>
<summary>Odpověď</summary>

Hostovaného agenta zvolte, pokud chcete používat vlastní framework a smyčku uvažování, zatímco Foundry spravuje hostování kontejneru, koncový bod, škálování, identitu a observabilitu. Svůj kód a závislosti stále spravujete vy. Agenta hostovaného klientem zvolte, pokud tento kód musí zůstat ve vlastním procesu aplikace; agenta založeného na výzvě zvolte, pokud chcete, aby Foundry spravovalo i orchestraci.
</details>

**3. Proč musí být škálovatelný agent ve své vlastní paměti procesu bezstavový?**

<details>
<summary>Odpověď</summary>

Aby každá instance mohla zpracovat jakýkoli požadavek, což umožňuje horizontální škálování bez trvalých relací. Stav konverzace jednotlivých uživatelů se ukládá externě do úložiště vláken nebo služby paměti. Pokud by stav zůstal v paměti procesu, při restartu byste o něj přišli a nemohli byste volně rozdělovat zátěž.
</details>

**4. Jaký problém řeší směrování modelů a jak souvisí s vyhodnocováním?**

<details>
<summary>Odpověď</summary>

Směrování posílá jednoduché požadavky menšímu, levnému a rychlému modelu a velký model vyhrazuje pro skutečné uvažování, čímž řídí latenci i náklady. Souvisí s vyhodnocováním, protože právě vyhodnocení *prokazuje*, že menší model je pro určitou kategorii požadavků dost dobrý — směrovat bez vyhodnocení znamená hádat.
</details>

**5. Co je „brána vyhodnocení“ a kam v životním cyklu patří?**

<details>
<summary>Odpověď</summary>

Brána vyhodnocení spustí offline testovací sadu proti nové verzi agenta a zablokuje nasazení, pokud míra úspěšnosti nepřekročí stanovenou hranici. V životním cyklu se nachází mezi kroky „verze“ a „nasazení“ a zajišťuje, že kvalita je podmínkou vydání, nikoli něčím, co se kontroluje až po vydání.
</details>

**6. Proč by se server MCP měl v produkci považovat za nedůvěryhodnou hranici?**

<details>
<summary>Odpověď</summary>

Protože jde o externí závislost, kterou váš agent volá. Měli byste připnout její verzi, spouštět ji s omezenou identitou, ověřovat její výstupy, omezovat počet požadavků a nikdy jí nevystavovat tajné údaje — uplatňujte stejná pravidla jako u jakékoli závislosti třetí strany. Její výstupy vstupují do uvažování agenta, takže důvěra bez ověření představuje bezpečnostní riziko.
</details>

**7. Která jediná změna má obvykle největší dopad na náklady produkčního agenta a proč?**

<details>
<summary>Odpověď</summary>

Správná volba velikosti modelu — používejte nejmenší model, který stále projde vaší branou vyhodnocení. Náklady určují především tokeny a menší model, který splňuje požadovanou úroveň kvality, je téměř vždy levnější než větší. Ukládání do mezipaměti a směrování pak náklady dále snižují, ale výběr správného základního modelu má největší přímý dopad.
</details>

**8. Jakou roli hrají atributy rozsahů, jako jsou `customer.tier` a `routed.model`, v observabilitě?**

<details>
<summary>Odpověď</summary>

Mění nezpracované trasování na otázky, na které lze odpovědět z obchodního hlediska. Bez atributů máte před sebou zeď rozsahů; s nimi se můžete ptát například „Jsou podnikoví zákazníci příliš často směrováni k malému modelu?“ nebo „Který model zpracovává naše nejpomalejší požadavky?“ Atributy umožňují rozdělit telemetrii podle hledisek důležitých pro váš provoz.
</details>

## Zadání

Upravte agenta zákaznické podpory z laboratorního cvičení a připravte ho pro konkrétní scénář: **agenta podpory předplatného a fakturace pro společnost SaaS.**

Vaše řešení by mělo:

1. **Nahradit nástroje** nástroji relevantními pro fakturaci: `get_subscription_status`, `get_invoice` a `issue_credit` (kredity nad 50 $ vyžadují schválení člověkem).
2. **Přidat tři dokumenty RAG** týkající se zásad vracení peněz, fakturačního cyklu a zásad rušení předplatného společnosti.
3. **Rozšířit sadu pro vyhodnocení** alespoň na osm případů, včetně nejméně dvou případů, které by *měly* spustit cestu vyžadující schválení člověkem, a ověřit, že vaše brána vyhodnocení správně projde nebo selže.
4. **Přidat jeden přehled nákladů**: po spuštění deseti různorodých dotazů přes agenta vypište, kolik jich bylo zpracováno malým modelem, kolik velkým modelem a kolik z nich bylo vyřízeno z mezipaměti.

Napište krátký odstavec (v buňce Markdownu), ve kterém vysvětlíte, jaké pravidlo směrování modelů jste zvolili a jak byste je ověřili na skutečném provozu. Neexistuje jediná správná odpověď — hodnoceno bude, zda jsou jednotlivé provozní aspekty smysluplně propojené.

## Shrnutí

V této lekci jste s Microsoft Foundry převedli agenta z prototypu do produkce:

- Přechod do produkce se týká především **provozní kostry** kolem modelu — hostování, identity, stavu, zpracování selhání, nákladů, kvality a důvěry.
- Seznámili jste se se třemi **vzory nasazení** — hostováním klientem, hostovanými agenty a workflow agenta — a s tím, kdy se který hodí.
- Prošli jste **životní cyklus agenta**, v němž offline **vyhodnocení slouží jako brána vydání** a online observabilita vrací informace o selháních zpět do testovací sady.
- Použili jste **strategie škálování** — bezstavový návrh, směrování modelů, ukládání do mezipaměti a omezení souběžnosti — a propojili je s **optimalizací nákladů**.
- Začlenili jste **podnikové kontroly**: RBAC, schvalování se zapojením člověka a bezpečnou integraci MCP pro produkční prostředí.
- Vytvořili jste **produkčně připraveného agenta zákaznické podpory**, který všechny tyto aspekty propojuje ve spustitelném kódu.

Následující lekce se vydává opačným směrem: místo škálování agentů do cloudu je přenesete *dolů* na jediný počítač vývojáře a spustíte je zcela lokálně.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentace Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Přehled služby Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Akce AI Smoke Test pro GitHub</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Předchozí lekce

[Tvorba agentů pro ovládání počítače (CUA)](../15-browser-use/README.md)

## Následující lekce

[Tvorba lokálních agentů AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->