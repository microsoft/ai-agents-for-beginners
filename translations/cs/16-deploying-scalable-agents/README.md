# Nasazení škálovatelných agentů pomocí Microsoft Foundry

![Nasazení škálovatelných agentů](../../../translated_images/cs/lesson-16-thumbnail.d78cace536bc5d50.webp)

Až dosud jste v kurzu vytvořili agenty, kteří běží na vašem notebooku, uvnitř notebooku a jejichž činnost řídí `az login` a několik proměnných prostředí. Přesně tak je správné se to naučit. Takto ale není správné provozovat agenta, na kterém tisíce zákazníků závisejí ve tři ráno.

Tato lekce se zabývá rozdílem mezi „u mě na počítači to funguje“ a „v produkčním prostředí to funguje spolehlivě a za přijatelnou cenu“. Tento rozdíl překonáme pomocí **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a to tak, že vytvoříme skutečného agenta zákaznické podpory, který používá nástroje, vyhledávání, paměť, vyhodnocování a monitorování.

## Úvod

V této lekci se budeme věnovat:

- Rozdílu mezi **prototypovým agentem** a **nasazeným agentem**, a tomu, proč se přechod týká hlavně všeho, co je *kolem* modelu.
- **Vzorům nasazení** agentů: hostované klientem, hostované službou (hostovaní agenti)a orchestrace pracovních postupů.
- Životnímu cyklu **agenta** v Microsoft Foundry — vytvoření, verzování, nasazení, vyhodnocování, sledování a vyřazení.
- **Strategiím škálování**: směrování modelů, ukládání do mezipaměti, souběžnosti a bezstavovému návrhu.
- **Pozorovatelnosti** pomocí OpenTelemetry a trasování Foundry.
- **Optimalizaci nákladů** výběrem modelu, směrováním a branami vyhodnocování.
- **Podnikovým aspektům**: správě, schvalování lidmi a bezpečnému provozování serverů MCP v produkčním prostředí.

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Vybrat správný vzor nasazení pro danou úlohu agenta.
- Nasadit agenta do Microsoft Foundry Agent Service tak, aby byl verzovaný, spravovaný a pozorovatelný.
- Instrumentovat agenta pro trasování a nastavit kanál vyhodnocování, který se spouští před každým vydáním.
- Použít směrování modelů a ukládání do mezipaměti, abyste při škálování udrželi latenci a náklady pod kontrolou.
- Přidat schvalovací bránu člověkem pro vysoce rizikové akce a bezpečně integrovat server MCP do produkčního prostředí.

## Předpoklady

Tato lekce předpokládá, že jste dokončili předchozí lekce a dobře se orientujete v těchto tématech:

- Vytváření agentů pomocí [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekce 14).
- [Používání nástrojů](../04-tool-use/README.md) (Lekce 4) a [Agentic RAG](../05-agentic-rag/README.md) (Lekce 5).
- [Paměť agentů](../13-agent-memory/README.md) (Lekce 13) a [Protokoly agentů / MCP](../11-agentic-protocols/README.md) (Lekce 11).
- [Pozorovatelnost a vyhodnocování](../10-ai-agents-production/README.md) (Lekce 10) — tato lekce na ni přímo navazuje.

Budete také potřebovat:

- Předplatné **Azure** a projekt **Microsoft Foundry** s alespoň jedním nasazeným chatovacím modelem.
- Přihlášené **Azure CLI** v adresáři projektu a přiřazenou roli **Foundry User** v projektu. Postupujte podle pokynů k [nastavení kurzu a ověření přihlášení](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíčky z úložiště [`requirements.txt`](../../../requirements.txt).

Pro celý notebook stačí jedno nasazení a data zásad uložená v paměti. Chcete-li vyzkoušet dvě úrovně směrování, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na názvy skutečných nasazení ve stejném projektu, například `gpt-6-luna` pro nižší úroveň a `gpt-5-mini` pro vyšší úroveň. Než se rozhodnete, zkontrolujte [plán vyřazování modelů Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Pro volitelné Azure AI Search zadejte obě hodnoty `AZURE_SEARCH_SERVICE_ENDPOINT` a klíč pouze pro čtení dotazů v `AZURE_SEARCH_API_KEY`. Existující index (`contoso-policies`nebo `AZURE_SEARCH_INDEX_NAME`) musí obsahovat prohledávatelný text zásad a vracet jej v poli `content` . Notebook se dotazuje na index, ale nevytváří ho ani neplní.

## Od prototypu k produkci: co se skutečně mění

Prototypový a produkční agent sdílejí stejnou základní smyčku — uvažovat, volat nástroje, odpovídat. Mění se všechno, co tuto smyčku obklopuje. Model tvoří možná 20 % produkčního agenta; zbývajících 80 % představuje provozní kostra.

| Oblast | Prototyp | Produkce |
| --- | --- | --- |
| **Hostování** | Běží v notebooku | Běží jako hostovaná služba, s verzováním a postupným zaváděním |
| **Identita** | Váš `az login` token | Spravovaná identita s omezenými oprávněními RBAC |
| **Stav** | Uložen v paměti, při restartu se ztratí | Externě (úložiště vláken, paměťová služba) |
| **Selhání** | Zobrazí se vám výpis zásobníku volání | Opakování pokusů, záložní řešení, fronta nedoručených zpráv, upozornění |
| **Náklady** | „Je to pár centů“ | Sledované pro každý požadavek, směrované, ukládané do mezipaměti a rozpočtované |
| **Kvalita** | Výstup kontrolujete pohledem | Automaticky vyhodnocená před každým vydáním |
| **Důvěra** | Schvalujete každou akci | Zásady a zapojení člověka pro rizikové akce |

Mějte tuto tabulku na paměti. Každá následující část odpovídá jednomu z těchto řádků.

## Vzory nasazení agentů

Budete používat tři vzory, často v kombinaci.

Než zvolíte produkční běhové prostředí, porovnejte [typy agentů Microsoftu v kostce v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Zvolte promptového agenta Foundry, pokud stačí model, instrukce a nástroje, nebo hostovaného agenta, pokud potřebujete vlastní framework, stav, middleware či orchestraci více agentů. Promptový agent s prostředím Microsoft Copilot (ve verzi Preview) přidává spravované vícekrokové zpracování souborů, nástrojů a dovedností, ale Microsoft tuto verzi Preview pro produkční úlohy nedoporučuje. Toto prostředí je volbou běhového prostředí promptového agenta, nikoli samostatným typem agenta.

### 1. Agenti hostovaní klientem

Objekt agenta se nachází uvnitř *procesu* vaší aplikace. Váš kód volá přímo poskytovatele modelu; smyčka uvažování běží ve vaší službě. Takto postupovaly všechny předchozí lekce.

- **Použijte, když** potřebujete mít nad smyčkou plnou kontrolu, používat vlastní middleware nebo agenta začleňujete do existujícího backendu.
- **Nevýhoda**: škálování, stav a odolnost zajišťujete sami.

### 2. Hostovaní agenti (Foundry Agent Service)

Zabalte vlastní kód agenta a framework do kontejneru. Váš kód zajišťuje smyčku uvažování a orchestraci; Foundry spouští kontejner a poskytuje koncový bod, identitu, škálování a pozorovatelnost. To se liší od promptového agenta, u kterého orchestraci zajišťuje také Foundry.

- **Použijte, když** potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů s hostováním spravovaným službou Foundry.
- **Nevýhoda**: stále udržujete logiku agenta a jeho závislosti, přestože hostování spravuje Foundry.

### 3. Pracovní postupy agentů

Více agentů (a nástrojů) se skládá do grafu s explicitním řízením toku — sekvenční kroky, větvení, uzly pro schválení člověkem a trvalé kontrolní body, u kterých lze práci pozastavit a obnovit. Jde o schopnost **Workflows** platformy Microsoft Agent Framework používanou při nasazení ve velkém měřítku.

- **Použijte, když** jeden úkol zahrnuje několik specializovaných agentů nebo vyžaduje schválení v průběhu zpracování.
- **Nevýhoda**: více součástí; vyžaduje pozorovatelnost na úrovni orchestrace.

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

Nasazení agenta není jednorázová `push`záležitost. Jde o cyklus, který se velmi podobá cyklu vydávání softwaru, protože přesně o to jde.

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

Klíčová myšlenka převzatá z [lekce 10](../10-ai-agents-production/README.md): **offline vyhodnocování je kontrolní brána, nikoli dodatečná myšlenka.** Nová verze agenta se nevydá, dokud nesplní vaše prahové hodnoty vyhodnocení. Online pozorovatelnost pak vrací selhání z reálného provozu do offline testovací sady. O tom celý cyklus je.

## Strategie škálování

Škálování agenta se liší od škálování bezstavového webového rozhraní API, protože každý požadavek může vyvolat několik nákladných volání modelu a nástrojů. Většinu zátěže zvládnou čtyři techniky.

**Bezstavové zpracování požadavků.** Neuchovávejte ve své paměti procesu stav jednotlivých uživatelů. Ukládejte vlákna konverzací v úložišti vláken Foundry nebo v paměťové službě, aby libovolná instance mohla zpracovat libovolný požadavek. To umožňuje horizontální škálování — přidávání instancí bez nutnosti trvalých relací.

**Směrování modelů.** Ne každý požadavek vyžaduje váš nejvýkonnější (a nejdražší) model. Směrujte jednoduché požadavky — klasifikaci záměru, krátké faktické odpovědi — na malý, rychlý model a velký model vyhraďte pro skutečné uvažování. Funkce Foundry **Model Router** to může udělat za vás, případně si můžete vytvořit jednoduchý klasifikátor. V laboratorní úloze vytvoříte vlastní verzi.

**Ukládání odpovědí do mezipaměti.** Mnoho dotazů na podporu se téměř opakuje („Jak si obnovím heslo?“). Ukládejte odpovědi na běžné otázky do mezipaměti a poskytujte je bez volání modelu. I poměrně nízká míra zásahů z mezipaměti výrazně snižuje náklady a latenci.

**Souběžnost a řízení tlaku.** Poskytovatelé modelů omezují rychlost požadavků. Omezte souběžnost, používejte opakování s exponenciálním prodlužováním prodlev a při selhání reagujte řízeně (zařazená odpověď „pracujeme na tom“ je lepší než chyba 500).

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

Nemůžete provozovat něco, co nevidíte. Jak bylo popsáno v lekci 10, Microsoft Agent Framework nativně vytváří **OpenTelemetry** trasování — každé volání modelu, vyvolání nástroje a krok orchestrace se stává rozsahem. V produkčním prostředí exportujete tyto rozsahy do Microsoft Foundry (nebo jiného backendu kompatibilního s OTel) abyste mohli:

- Sledovat jednu stížnost zákazníka od začátku do konce napříč všemi voláními modelů a nástrojů.
- Sledovat latenci p50/a p95 i náklady na požadavek v čase.
- Upozornit na nárůst chybovosti a anomálie v nákladech dříve, než si jich (všimnou vaši uživatelé) nebo finanční tým.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributy jako `customer.tier` a `routed.model` promění záplavu trasování v otázky, na které lze odpovědět („Jsou podnikoví zákazníci příliš často směrováni na malý model?“).

## Optimalizace nákladů

Náklady produkčních agentů určují především tokeny. Tři páky seřazené podle dopadu:

1. **Zvolte správnou velikost modelu.** Malý model, který splní vaši kontrolní bránu vyhodnocení, je téměř vždy levnější než velký model, který ji splní také. Pomocí vyhodnocování *prokažte* že malý model stačí, místo abyste z opatrnosti automaticky volili největší model.
2. **Směrujte podle složitosti.** Jak už bylo řečeno — cenu velkého modelu plaťte pouze za požadavky, které vyžadují uvažování velkého modelu.
3. **Intenzivně ukládejte do mezipaměti.** Nejlevnější volání modelu je to, které vůbec neuskutečníte.

Kontrolní brány vyhodnocování a řízení nákladů jsou dvěma pohledy na stejnou disciplínu: vyhodnocování určuje *minimální úroveň kvality*, a směrování s ukládáním do mezipaměti vás udržují co nejblíže této hranici *náklady* .

## Aspekty podnikového nasazení

**Správa.** Hostovaní agenti dědí nastavení RBAC, zabezpečení obsahu a protokolování auditu služby Foundry. Každému agentovi přiřaďte spravovanou identitu s nejmenšími potřebnými oprávněními — přístupem jen pro čtení ke znalostní bázi, omezeným přístupem k rozhraní API systému pro správu požadavků a ničím navíc.

**Zapojení člověka.** Některé akce mají příliš závažné důsledky na to, aby se plně automatizovaly — vystavení refundace, odstranění účtu nebo eskalace právnímu týmu. Microsoft Agent Framework podporuje nástroje vyžadující **schválení** : agent navrhne akci, její provádění se pozastaví, člověk ji schválí nebo zamítne a pracovní postup pokračuje. S tímto základním principem jste se setkali v [lekci 6](../06-building-trustworthy-agents/README.md); zde jej nasadíte.

**MCP v produkčním prostředí.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používat externí nástroje prostřednictvím standardního rozhraní. V produkčním prostředí považujte každý server MCP za nedůvěryhodnou hranici: připněte verzi serveru, spusťte jej s omezenou identitou, ověřujte jeho výstupy a nikdy mu nezpřístupňujte tajné údaje. Server MCP je závislost a závislosti se aktualizují, auditují a omezují se u nich rychlost požadavků.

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

Tato tři schémata — vývoj, nasazení a běh — zobrazují stejného agenta ve třech fázích jeho života. Následující laboratorní úloha vás provede jeho vytvořením.

## Praktická laboratorní úloha: Agent zákaznické podpory připravený pro produkci

Otevřete [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a projděte ji od začátku do konce. Sestavíte **agenta zákaznické podpory společnosti Contoso** se všemi zapojenými produkčními aspekty:

1. **Volání nástrojů** — vyhledání stavu objednávky a založení požadavků na podporu.
2. **RAG** — odpovídání na otázky ohledně zásad z znalostní báze (Azure AI Search s náhradním řešením v paměti, takže lze notebook spustit bez prostředku Search).
3. **Paměť** — zapamatování zákazníka v průběhu konverzace.
4. **Směrování modelů** — klasifikátor složitosti směruje každý požadavek na malý nebo velký model.
5. **Ukládání odpovědí do mezipaměti** — opakované dotazy se obslouží z mezipaměti.
6. **Schválení člověkem** — každá refundace se pozastaví a čeká na rozhodnutí; refundace nad stanovenou hranici musí schválit konkrétní osoba.
7. **Kanál vyhodnocování** — malá offline testovací sada ohodnotí agenta a slouží jako kontrolní brána před vydáním.
8. **Pozorovatelnost** — trasování OpenTelemetry kolem každého požadavku.

### Průvodce

Notebook je uspořádán tak, aby každý produkční aspekt tvořil samostatnou spustitelnou část. Jeho jádrem je obslužná rutina požadavků kombinující směrování a ukládání do mezipaměti:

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

Kontrolní brána vyhodnocování, která hlídá vydání, vypadá takto:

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

Přečtěte si každý řádek — notebook záměrně zachovává základní prvky jednoduché, aby nic nebylo skryto za voláním frameworku.

## Ověření nasazeného agenta pomocí kouřových testů

Výše uvedená evaluační brána spouští *offline* nad objektem vašeho agenta. Jakmile je agent nasazen jako Hosted Agent, potřebujete ještě jednu, ještě levnější kontrolu: **zda nasazený koncový bod skutečně odpovídá?**

Úspěšné nasazení pouze dokazuje, že řídicí rovina přijala definici — nedokazuje, že agent odpovídá. Chybějící závislost, nesprávné směrování modelu nebo vypršené připojení mohou způsobit, že nasazení vypadá úspěšně, ale nic nevrací. Jeden **kouřový test** to odhalí během několika sekund při každém nasazení, aniž byste museli platit za úplné vyhodnocení.

Toto úložiště obsahuje připravenou pipeline pro kouřové testy postavenou na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) akci GitHub Actions:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje výzvy a kontrolní tvrzení pro agenta podpory Contoso (odpovědi na základě zásad, vyhledávání objednávek, držení se tématu a návaznost více zpráv ve vlákně). Vedle něj najdete i katalogy pro agenty z dalších lekcí — viz [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se přihlásí pomocí Azure OIDC a odešle metodou POST každou výzvu do koncového bodu Responses agenta; při nesplnění kteréhokoli kontrolního tvrzení úloha skončí chybou.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spusťte ji z karty **Akce** po nasazení agenta a zadejte koncový bod projektu Foundry a název agenta. Federovaná identita volá koncový bod, aniž by agenta upravovala: udělte jí oprávnění **Foundry Agent Consumer** pro agenta nebo pro projekt, pokud chcete testovat více agentů. Jednotlivé vrstvy si představte jako pyramidu: kouřové testy ověřují, zda je agent (dostupný a odpovídá?) spouštějí se při každém nasazení, offline vyhodnocení ověřuje (je dostatečně dobrý pro vydání?) spouští se před povýšením verze a online vyhodnocení průběžně sleduje, (jak si vede v praxi?) probíhá nepřetržitě.

## Ověření znalostí

Než přejdete k zadání, ověřte si, že látce rozumíte.

**1. Jakou část produkčního agenta přibližně tvoří „model“ a z čeho se skládá zbytek?**

<details>
<summary>Odpověď</summary>

Model tvoří jen menší část systému — často se uvádí přibližně 20 %. Zbytek představuje provozní kostra: hostování a správa verzí, identita a RBAC, externí stav, zpracování selhání, sledování nákladů, vyhodnocování a mechanismy zapojení člověka do rozhodování. Přechod do produkce spočívá především ve vybudování všeho, co je *kolem* cyklu uvažování.
</details>

**2. Kdy byste zvolili Hosted Agent namísto agenta hostovaného klientem?**

<details>
<summary>Odpověď</summary>

Hosted Agent zvolte, pokud chcete zachovat vlastní framework a cyklus uvažování, zatímco Foundry spravuje hostování kontejneru, koncový bod, škálování, identitu a pozorovatelnost. Svůj kód a závislosti přesto spravujete sami. Agenta hostovaného klientem zvolte, pokud tento kód musí zůstat v procesu vaší vlastní aplikace; prompt agenta zvolte, pokud chcete, aby Foundry spravovalo i orchestrace.
</details>

**3. Proč musí být škálovatelný agent ve vlastní paměti procesu bezstavový?**

<details>
<summary>Odpověď</summary>

Díky tomu může kterákoli instance obsloužit kterýkoli požadavek, což umožňuje horizontální škálování bez připoutaných relací. Stav konverzace jednotlivých uživatelů se ukládá externě, například do úložiště vláken nebo služby paměti. Pokud by stav zůstal v paměti procesu, při restartu byste o něj přišli a nemohli byste volně rozdělovat zátěž.
</details>

**4. Jaký problém řeší směrování modelů a jak souvisí s vyhodnocováním?**

<details>
<summary>Odpověď</summary>

Směrování odesílá jednoduché požadavky malému, levnému a rychlému modelu a větší model vyhrazuje pro skutečné uvažování, čímž řídí latenci i náklady. Souvisí s vyhodnocováním, protože právě vyhodnocení *prokazuje* že malý model je pro danou třídu požadavků dostatečný — směrování bez vyhodnocení je pouhé hádání.
</details>

**5. Co je „evaluační brána“ a kam v životním cyklu patří?**

<details>
<summary>Odpověď</summary>

Evaluační brána spouští offline testovací sadu nad novou verzí agenta a blokuje nasazení, dokud míra úspěšnosti nepřekročí stanovený práh. V životním cyklu se nachází mezi „vytvořením verze“ a „nasazením“ a zajišťuje, že kvalita je podmínkou vydání, nikoli něčím, co kontrolujete až po vydání.
</details>

**6. Proč by se server MCP měl v produkci považovat za nedůvěryhodnou hranici?**

<details>
<summary>Odpověď</summary>

Protože jde o externí závislost, kterou váš agent volá. Měli byste připnout její verzi, spouštět ji s identitou s omezenými oprávněními, ověřovat její výstupy, omezovat počet požadavků a nikdy jí nezpřístupňovat tajné údaje — stejně jako postupujete u jakékoli závislosti třetí strany. Její výstupy vstupují do uvažování vašeho agenta, takže důvěra bez ověření představuje bezpečnostní riziko.
</details>

**7. Která jediná změna má obvykle největší dopad na náklady produkčního agenta a proč?**

<details>
<summary>Odpověď</summary>

Zvolit model odpovídající potřebám — tedy použít nejmenší model, který stále projde vaší evaluační bránou. Náklady určují především tokeny a menší model splňující požadovanou úroveň kvality je téměř vždy levnější než větší model. Ukládání do mezipaměti a směrování náklady dále snižují, ale výběr správného základního modelu má největší prvotní dopad.
</details>

**8. Jakou roli hrají atributy rozsahů, například `customer.tier` a `routed.model` v pozorovatelnosti?**

<details>
<summary>Odpověď</summary>

Díky nim lze z nezpracovaných tras získat odpovědi na obchodní otázky. Bez atributů vidíte jen stěnu rozsahů; s nimi se můžete ptát například „Jsou podnikoví zákazníci příliš často směrováni k malému modelu?“ nebo „Který model obsluhuje naše nejpomalejší požadavky?“ Atributy umožňují rozdělit telemetrická data podle dimenzí důležitých pro váš provoz.
</details>

## Zadání

Vezměte agenta zákaznické podpory z praktického cvičení a připravte ho pro konkrétní scénář: **agenta podpory pro fakturaci předplatného ve společnosti SaaS.**

Vaše řešení by mělo:

1. **Nahradit nástroje** takovými, které se týkají fakturace: `get_subscription_status`, `get_invoice`, a `issue_credit` (kredity nad $50 musí vyžadovat schválení člověkem).
2. **Přidat tři dokumenty RAG** o zásadách vracení peněz, fakturačním cyklu a rušení předplatného společnosti.
3. **Rozšířit evaluační sadu** alespoň na osm případů, včetně alespoň dvou, které *by měly* vyvolat proces schválení člověkem, a ověřit, že vaše evaluační brána správně uspěje nebo selže.
4. **Přidat jeden přehled nákladů**: Po spuštění deseti různorodých dotazů přes agenta vypište, kolik jich bylo směrováno k malému modelu, kolik k velkému modelu a kolik bylo obslouženo z mezipaměti.

Napište krátký odstavec (do buňky Markdownu) a vysvětlete v něm, jaké pravidlo směrování modelů jste zvolili a jak byste ho ověřili na skutečném provozu. Neexistuje jediná správná odpověď — hodnotí se, zda jsou produkční aspekty smysluplně propojené.

## Shrnutí

V této lekci jste pomocí Microsoft Foundry převedli agenta z prototypu do produkce:

- Přechod do produkce spočívá především ve vytvoření **provozní kostry** kolem modelu — hostování, identita, stav, zpracování selhání, náklady, kvalita a důvěra.
- Seznámili jste se se třemi **vzory nasazení** — hostováním klientem, Hosted Agents a Agent Workflows — a zjistili jste, kdy se který hodí.
- Prošli jste **životní cyklus agenta**, a zjistili, jak offline **vyhodnocení funguje jako brána pro vydání** a jak online pozorovatelnost vrací informace o selháních do testovací sady.
- Použili jste **strategie škálování** — bezstavový návrh, směrování modelů, ukládání do mezipaměti a omezený souběh — a propojili je s **optimalizací nákladů**.
- Zapojili jste **podnikové kontroly**: RBAC, schvalování se zapojením člověka a bezpečnou integraci MCP pro produkční prostředí.
- Vytvořili jste **agenta zákaznické podpory připraveného pro produkci** který propojuje všechny tyto oblasti ve spustitelném kódu.

V další lekci se vydáte opačným směrem: místo škálování agentů do cloudu je přenesete *zpět* na jeden vývojářský počítač a spustíte je zcela lokálně.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentace Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Přehled služby Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Akce AI Smoke Test pro GitHub</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Připraveni k vydání?

Poznali jste provozní kostru produkčního agenta: vzory nasazení, evaluační brány, pozorovatelnost, řízení nákladů a podniková ochranná opatření. Lekce 17 a 18 pokračují v tomto kurzu tématy lokálních agentů a zabezpečení agentů. Pokud chcete samostatný, ucelený postup, který tyto postupy propojuje na jednom agentovi od začátku do konce, podívejte se na:

**[Vytváření AI agentů od nuly až po produkci](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je navržený tak, abyste jím procházeli postupně a používali jeden příklad: agenta pro **zaškolování vývojářů**. Provede tohoto agenta celým životním cyklem:

- **Návrh**, a poté **sestavení** pomocí Microsoft Agent Framework.
- **Vyhodnocení** v Microsoft Foundry podle stejného principu brány pro vydání, který jste použili v této lekci.
- **Nasazení** jako hostovaného agenta a příprava na produkci: správa, paměť, sada nástrojů přes MCP a A2A.

Kurz propojuje produkční aspekty probírané zde prostřednictvím celého životního cyklu jednoho agenta.

## Předchozí lekce

[Vytváření agentů pro ovládání počítače (CUA)](../15-browser-use/README.md)

## Další lekce

[Vytváření lokálních agentů AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->