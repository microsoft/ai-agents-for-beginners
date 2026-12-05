# Nasazení škálovatelných agentů s Microsoft Foundry

![Nasazení škálovatelných agentů](../../../translated_images/cs/lesson-16-thumbnail.d78cace536bc5d50.webp)

Až do tohoto bodu kurzu jste stavěli agenty, kteří běží na vašem laptopu, uvnitř notebooku, řízeni `az login` a několika proměnnými prostředí. To je přesně ten správný způsob, jak se učit. Není to však správný způsob, jak provozovat agenta, na kterého se spolehnou tisíce zákazníků v 3 ráno.

Tato lekce se zabývá mezerou mezi "funguje to na mém stroji" a "funguje to spolehlivě a za přijatelnou cenu v produkci." Tuto mezeru uzavíráme pomocí **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a provádíme to tvorbou skutečného zákaznického podpůrného agenta, který má nástroje, retrieval, paměť, vyhodnocování a monitorování.

## Úvod

Tato lekce bude pokrývat:

- Rozdíl mezi **prototypovým agentem** a **nasazeným agentem** a proč přechod většinou znamená vše *kolem* modelu.
- **Vzor nasazení** agentů: hostované na klientovi, hostované jako služba (Hosted Agents) a workflow-orchestrace.
- **Životní cyklus agenta** na Microsoft Foundry — vytvořit, verzovat, nasadit, vyhodnotit, pozorovat, uložit do důchodu.
- **Strategie škálování**: směrování modelu, caching, paralelnost a bezstavový design.
- **Pozorovatelnost** s OpenTelemetry a Foundry tracing.
- **Optimalizace nákladů** přes výběr modelu, směrování a vyhodnocovací brány.
- **Firemní ohledy**: správa, lidské schvalování a bezpečný provoz MCP serverů v produkci.

## Cíle učení

Po dokončení této lekce budete umět:

- Vybrat správný vzor nasazení pro daný pracovní zatížení agenta.
- Nasadit agenta do Microsoft Foundry Agent Service tak, aby byl verzován, spravován a pozorovatelný.
- Instrumentovat agenta pro tracing a propojit vyhodnocovací pipeline, která běží před každým vydáním.
- Aplikovat směrování modelu a caching, aby byla latence a náklady pod kontrolou v rozsahu.
- Přidat schvalovací bránu pro vysokorizikové operace a bezpečně integrovat MCP server v produkci.

## Předpoklady

Tato lekce předpokládá, že jste dokončili předchozí lekce a umíte:

- Stavět agenty s [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekce 14).
- [Použití nástrojů](../04-tool-use/README.md) (Lekce 4) a [Agentic RAG](../05-agentic-rag/README.md) (Lekce 5).
- [Paměť agenta](../13-agent-memory/README.md) (Lekce 13) a [Agentic protokoly / MCP](../11-agentic-protocols/README.md) (Lekce 11).
- [Pozorovatelnost a vyhodnocování](../10-ai-agents-production/README.md) (Lekce 10) — tato lekce na ni přímo navazuje.

Také budete potřebovat:

- **Azure předplatné** a **projekt Microsoft Foundry** s alespoň jedním nasazeným chatovacím modelem.
- **Azure CLI** s autentizací (`az login`).
- Python 3.12+ a balíčky v repozitáři [`requirements.txt`](../../../requirements.txt).

## Od prototypu k produkci: co se vlastně mění

Prototypový agent a produkční agent sdílejí stejnou základní smyčku — uvažovat, volat nástroje, odpovídat. Co se mění, je vše zabalené kolem této smyčky. Model tvoří asi 20 % produkčního agenta; ostatních 80 % je operační kostra.

| Oblast | Prototyp | Produkce |
| --- | --- | --- |
| **Hostování** | Běží v notebooku | Běží jako hostovaná služba, verzováno a postupně nasazováno |
| **Identita** | Váš token `az login` | Spravovaná identita s omezeným RBAC |
| **Stav** | V paměti, ztracený po restartu | Externí (thread store, memory service) |
| **Selhání** | Vidíte stacktrace | Opakování, záložní plány, dead-letter, výstrahy |
| **Náklady** | "Je to pár centů" | Sledováno na požadavek, směrováno, cachováno, rozpočtováno |
| **Kvalita** | Posuzujete výstup zrakem | Automaticky vyhodnocováno před každým vydáním |
| **Důvěra** | Schvalujete každou akci | Politika + lidské schválení pro rizikové akce |

Mějte tuto tabulku na paměti. Každá sekce níže odpovídá jednomu z těchto řádků.

## Vzory nasazení agentů

Existují tři vzory, které budete často používat, někdy i v kombinaci.

Před výběrem runtime pro produkci porovnejte [Microsoft typy agentů přehledně v Lekci 02](../02-explore-agentic-frameworks/README.md#rychlý-přehled-typů-agentů-microsoft). Vyberte Foundry prompt agenta, pokud stačí model, instrukce a nástroje, nebo hostovaného agenta, pokud potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů. Prompt agent s Microsoft Copilot harness (preview) přidává spravovanou multi-krokovou práci s soubory, nástroji a dovednostmi, ale Microsoft nedoporučuje toto preview pro produkční zatížení. Harness je runtime volba pro prompt agenta, ne samostatný typ agenta.

### 1. Klientsky hostovaní agenti

Objekt agenta žije uvnitř *vašeho* aplikačního procesu. Váš kód volá poskytovatele modelu přímo; rozhodovací smyčka běží ve vaší službě. To je to, co dělala každá předchozí lekce.

- **Použijte, když** potřebujete plnou kontrolu nad smyčkou, vlastní middleware nebo vkládáte agenta do existujícího backendu.
- **Kompromis**: sami spravujete škálování, stav a odolnost.

### 2. Hostovaní agenti (Foundry Agent Service)

Zabalíte svůj vlastní kód agenta a framework do kontejneru. Váš kód ovládá rozhodovací smyčku a orchestraci; Foundry spouští kontejner a poskytuje endpoint, identitu, škálování a pozorovatelnost. Toto se liší od prompt agenta, kde Foundry také řídí orchestraci.

- **Použijte, když** potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů s Foundry-hostingem.
- **Kompromis**: stále spravujete logiku agenta a závislosti, i když hostování spravuje Foundry.

### 3. Workflow agentů

Více agentů (a nástrojů) je složeno do grafu s explicitním řídícím tokem — sekvenční kroky, větvení, uzly pro lidské schválení a trvalé kontrolní body, které mohou pauznout a obnovit průběh. Toto je schopnost Microsoft Agent Framework **Workflows** aplikovaná ve velkém měřítku nasazení.

- **Použijte, když** jedna úloha zahrnuje několik specializovaných agentů nebo vyžaduje uprostřed schvalovací krok.
- **Kompromis**: více pohyblivých částí; potřebuje orchestraci a pozorovatelnost na úrovni orchestrace.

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

## Životní cyklus agenta na Microsoft Foundry

Nasazení agenta není jednorázové `push`. Je to smyčka a vypadá hodně jako cyklus vydávání softwaru, protože to přesně je.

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

Klíčová myšlenka převzatá z [Lekce 10](../10-ai-agents-production/README.md): **offline vyhodnocení je brána, ne pozdější myšlenka.** Nová verze agenta není vydána, pokud nesplní vaše vyhodnocovací prahové hodnoty. Online pozorovatelnost pak posílá reálné chyby zpět do offline testovací sady. To je celý cyklus.

## Strategie škálování

Škálování agenta se liší od škálování bezstavového webového API, protože každý požadavek může vyvolat více nákladných volání modelu a nástrojů. Čtyři techniky nesou většinu zátěže.

**Bezstavové zpracování požadavků.** Neponechávejte žádný stav uživatele v paměti procesu. Ukládejte konverzační vlákna do Foundry thread store nebo paměťové služby tak, aby jakákoliv instance mohla zpracovat jakýkoliv požadavek. To umožňuje horizontální škálování — přidávejte instance, bez sticky sessions.

**Směrování modelu.** Ne každý požadavek potřebuje váš nejvýkonnější (a nejdražší) model. Směrujte jednoduché požadavky — klasifikaci záměru, krátké faktické odpovědi — na malý, rychlý model a rezervujte velký model pro skutečné uvažování. Foundry **Model Router** to může udělat za vás, nebo můžete implementovat lehký klasifikátor sami. DIY verzi sestavíte v labu.

**Caching odpovědí.** Mnoho podpůrných dotazů jsou téměř duplicitní ("jak resetovat heslo?"). Ukládejte odpovědi na běžné otázky a podávejte je bez volání modelu vůbec. Dokonce i umírněná míra zásahu cache významně snižuje náklady a latenci.

**Paralelnost a zpětný tlak.** Poskytovatelé modelu mají limity rychlosti. Omezte paralelnost, používejte opakování s exponenciálním odstupem a selhávejte elegantně (zařazená odpověď "pracujeme na tom" je lepší než chyba 500).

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

Nemůžete provozovat, co nevidíte. Jak bylo pokryto v Lekci 10, Microsoft Agent Framework nativně generuje **OpenTelemetry** trace — každé volání modelu, nástroje a orchestrací se stává spanem. V produkci exportujete tyto spany do Microsoft Foundry (nebo jiného OTel-kompatibilního backendu), abyste mohli:

- Sledovat jednu zákaznickou stížnost od začátku do konce přes všechna volání modelu a nástroje.
- Sledovat latenci p50/p95 a náklady na požadavek v čase.
- Upozorňovat na nárůsty chybovosti a anomálie nákladů dříve, než je zaznamenají vaši uživatelé (nebo váš finanční tým).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributy jako `customer.tier` a `routed.model` přemění ze stěny traceovaní odpovědné otázky ("jsou podnikový zákazníci příliš často směrováni na malý model?").

## Optimalizace nákladů

Náklady v produkčních agentech dominují tokeny. Tři páky v pořadí dopadu:

1. **Správná velikost modelu.** Malý model, který projde vyhodnocovací bránou, je téměř vždy levnější než velký model, který také projde. Použijte vyhodnocení k *dokázání*, že malý model je dost dobrý, místo aby jste z opatrnosti volili největší model.
2. **Směrování podle složitosti.** Jak výše — platíte za velký model jen u požadavků, které skutečně vyžadují uvažování velkého modelu.
3. **Agresivní caching.** Nejlevnější volání modelu je to, které vůbec neprovedete.

Vyhodnocovací brány a kontrola nákladů jsou stejná disciplína z pohledu dvou stran: vyhodnocení říká *minimální kvalitu*, směrování a caching vás drží co nejblíže tomu minimálnímu *nákladu*.

## Firemní ohledy při nasazení

**Správa.** Hosted Agents dědí RBAC Foundry, bezpečnost obsahu a auditní logování. Každému agentovi nastavte spravovanou identitu s nejmenšími právy, které potřebuje — přístup jen ke čtení znalostní báze, omezený přístup k API ticketů, nic víc.

**Lidské schválení.** Některé akce nesmí být automatizovány — vystavení refundace, vymazání účtu, eskalace právnímu týmu. Microsoft Agent Framework podporuje nástroje vyžadující **schválení**: agent navrhne akci, provedení pauzuje, člověk schválí či odmítne a workflow pokračuje. Tuto primitivní funkci jste viděli v [Lekci 6](../06-building-trustworthy-agents/README.md); zde ji nasadíte.

**MCP v produkci.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používat externí nástroje přes standardní rozhraní. V produkci považujte každý MCP server za nedůvěryhodnou hranici: připněte verzi serveru, běžte s omezenou identitou, validujte výstupy a nikdy nesdělujte tajné údaje serveru. MCP server je závislost a závislosti se patchují, auditují a omezují rychlost.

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

Tyto tři diagramy — vývoj, nasazení, runtime — jsou stejný agent ve třech fázích života. Následující lab vás provede jeho stavbou.

## Praktický lab: Produkčně připravený zákaznický podpora agent

Otevřete [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a projděte ho celé. Sestavíte **Contoso zákaznický podpůrný agent** se všemi produkčními ohledy:

1. **Volání nástrojů** — dohledání stavu objednávky a otevření tiketů podpory.
2. **RAG** — odpovědi na otázky o politice ze znalostní báze (Azure AI Search, s fallback v paměti, aby notebook běžel bez Search zdroje).
3. **Paměť** — zapamatovat zákazníka skrz kola konverzace.
4. **Směrování modelu** — klasifikátor složitosti směruje každý požadavek na malý nebo velký model.
5. **Caching odpovědí** — opakované otázky se podávají z cache.
6. **Lidské schválení** — refundace nad práh čekají na lidské podepsání.
7. **Vyhodnocovací pipeline** — malá offline testovací sada hodnotí agenta a slouží jako brána vydání.
8. **Pozorovatelnost** — OpenTelemetry tracing kolem každého požadavku.

### Průchod

Notebook je organizován tak, že každý produkční aspekt je samostatná, spustitelná sekce. Srdcem je request handler obsahující směrování a caching:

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

Vyhodnocovací brána, která chrání vydání, vypadá takto:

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

Čtěte každý řádek — notebook drží primitivy záměrně malé, aby nic nebylo skryto za frameworkovým voláním.

## Validace nasazeného agenta smoke testy

Výše uvedená vyhodnocovací brána běží *offline* proti vašemu objektu agenta. Jakmile je agent nasazen jako Hosted Agent, potřebujete ještě jednu, ještě levnější kontrolu: **fakticky odpovídá nasazený endpoint?**

„Úspěšné“ nasazení dokazuje jen, že řídicí letoun přijal definici — nedokazuje, že agent odpovídá. Chybějící závislost, chybný model routing nebo expirované připojení může nechat zelené nasazení, které nevrací nic. **Smoke test** zachytí toto během sekund, při každém nasazení, bez nákladů na plné vyhodnocení.

Tento repozitář obsahuje připravený smoke-test pipeline postavený na GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje výzvy a tvrzení pro agenta podpory Contoso (odpovědi založené na pravidlech, vyhledávání objednávek, setrvání na tématu a kontinuita více kol konverzace). Katalogy agentů pro jiné lekce jsou vedle něj — viz [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se přihlašuje pomocí Azure OIDC a odesílá každý prompt na koncový bod Responses agenta, přičemž při jakémkoli selhání tvrzení selhává úloha.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spusťte to z karty **Actions**, jakmile je váš agent nasazen, a poskytněte konečný bod Foundry projektu a název agenta. Federovaná identita potřebuje roli **Azure AI User** v rozsahu projektu Foundry. Vrstvy si představte jako pyramidu: kouřové testy (dosažitelné a reaguje?) běží při každém nasazení, offline hodnocení (je dost dobré k odeslání?) běží před propagací a online hodnocení (jak si vede v reálu?) běží průběžně.

## Kontrola znalostí

Otestujte své porozumění před přechodem k zadání.

**1. Přibližně kolik produkčního agenta tvoří "model" a co je zbytek?**

<details>
<summary>Odpověď</summary>

Model tvoří menšinu systému — často se uvádí kolem 20 %. Zbytek tvoří provozní kostra: hostování a verzování, identita a RBAC, externí stav, zpracování chyb, sledování nákladů, hodnocení a kontrolní mechanismy s člověkem v cyklu. Přechod do produkce je hlavně o stavění všeho *kolem* smyčky uvažování.
</details>

**2. Kdy byste zvolili Hosted Agenta místo agenta hostovaného klientem?**

<details>
<summary>Odpověď</summary>

Zvolte hostovaného agenta, když chcete zachovat vlastní framework a smyčku uvažování zatímco Foundry spravuje hosting kontejneru, koncový bod, škálování, identitu a sledovatelnost. Kód a závislosti stále spravujete vy. Zvolte agenta hostovaného klientem, když ten kód musí zůstat ve vašem vlastním aplikačním procesu; zvolte agenta promptu, když chcete, aby Foundry spravovalo i orchestraci.
</details>

**3. Proč musí být škálovatelný agent bezstavový ve své vlastní paměti procesu?**

<details>
<summary>Odpověď</summary>

Aby jakákoli instance mohla vyřídit jakýkoli požadavek, což umožňuje horizontální škálování bez nutnosti sticky sessions. Stav konverzace uživatele je externí do úložiště vláken nebo paměťové služby. Kdyby stav byl v paměti procesu, ztratil by se po restartu a nemohli byste volně rozdělovat zatížení.
</details>

**4. Jaký problém řeší směrování modelů a jak souvisí s hodnocením?**

<details>
<summary>Odpověď</summary>

Směrování posílá jednoduché požadavky malému, levnému a rychlému modelu a vyhrazuje velký model pro skutečné uvažování, čímž ovládá latenci i náklady. Souvisí to s hodnocením, protože hodnocení prokazuje, že malý model je pro danou třídu požadavků dostatečný — směrování bez hodnocení je hádání.
</details>

**5. Co je to "evaluation gate" a kde se nachází v životním cyklu?**

<details>
<summary>Odpověď</summary>

Evaluation gate spustí offline testovací sadu na nové verzi agenta a zablokuje nasazení, pokud míra úspěšnosti nesplní práh. Nachází se mezi "verzí" a "nasazením" v životním cyklu, čímž dělá kvalitu podmínkou uvolnění místo něčeho, co se kontroluje až po vydání.
</details>

**6. Proč by měl být server MCP považován za nedůvěryhodnou hranici v produkci?**

<details>
<summary>Odpověď</summary>

Protože je to externí závislost, na kterou váš agent volá. Měli byste zaměřit jeho verzi, spouštět jej s omezenou identitou, ověřovat jeho výstupy, omezovat počet požadavků a nikdy mu nezveřejňovat tajemství — stejná disciplína jako u každé třetí strany. Jeho výstupy vstupují do uvažování agenta, takže neověřená důvěra představuje bezpečnostní riziko.
</details>

**7. Která jediná změna obvykle nejvíce ovlivňuje náklady na produkčního agenta a proč?**

<details>
<summary>Odpověď</summary>

Správná velikost modelu — použití nejmenšího modelu, který stále projde vaším evaluation gate. Náklady dominují tokeny, a menší model, který splňuje kvalitu, je téměř vždy levnější než větší. Cachování a směrování pak náklady snižují dále, ale výběr správného základního modelu má největší prvnířádový dopad.
</details>

**8. Jakou roli hrají atributy spanů jako `customer.tier` a `routed.model` v pozorovatelnosti?**

<details>
<summary>Odpověď</summary>

Přeměňují raw trace na zodpověditelné obchodní otázky. Bez atributů máte jen zeď spanů; s nimi můžete položit otázky typu "jsou velcí zákazníci příliš často směrováni na malý model?" nebo "který model řeší naše nejpomalejší požadavky?" Atributy jsou způsob, jak rozdělit telemetrii podle dimenzí, které jsou důležité pro vaši operaci.
</details>

## Zadání

Vezměte si agenta zákaznické podpory z laboratoře a zabezpečte jej pro konkrétní scénář: **agent podpory fakturace předplatného pro SaaS společnost.**

Vaše odevzdání by mělo:

1. **Nahraďte nástroje** nástroji relevantními pro fakturaci: `get_subscription_status`, `get_invoice` a `issue_credit` (kredity nad 50 $ vyžadují lidské schválení).
2. **Přidejte tři RAG dokumenty** pokrývající zásady společnosti ohledně vracení peněz, fakturačního cyklu a zásad zrušení.
3. **Rozšiřte hodnotící sadu** na alespoň osm případů, včetně minimálně dvou, které *by měly* spustit cestu lidského schválení, a ověřte, že vaše hodnoticí brána správně projde nebo neprojde.
4. **Přidejte jednu zprávu o nákladech**: po provedení deseti smíšených dotazů agentem vypište, kolik jich bylo zpracováno malým modelem, kolik velkým modelem a kolik bylo obslouženo z mezipaměti.

Napište krátký odstavec (v markdown buňce) vysvětlující, jaké pravidlo směrování modelu jste zvolili a jak byste ho ověřili s reálným provozem. Neexistuje jediná správná odpověď — hodnotí se, zda jsou produkční záležitosti propojeny koherentně.

## Shrnutí

V této lekci jste přesunuli agenta z prototypu do produkce s Microsoft Foundry:

- Přechod do produkce je především o **operačním jádru** kolem modelu — hostování, identitě, stavu, řešení selhání, nákladech, kvalitě a důvěře.
- Naučili jste se tři **vzory nasazení** — klientské hostování, Hosted Agents a Agent Workflows — a kdy který použít.
- Prošli jste **životním cyklem agenta**, kde offline **hodnocení funguje jako uvolňovací brána** a online sledování vrací selhání zpět do testovací sady.
- Použili jste **strategie škálování** — bezstavový design, směrování modelu, mezipaměť a omezená souběžnost — a spojili je s **optimalizací nákladů**.
- Zavedli jste **podniková řízení**: RBAC, lidské schválení a produkčně bezpečnou integraci MCP.
- Vytvořili jste **produkčně připraveného agenta zákaznické podpory**, který všechny tyto záležitosti spojuje do spustitelného kódu.

Další lekce vás vezme opačnou cestou: místo škálování agentů do cloudu je přenesete *dolů* na jedno vývojářské zařízení a spusťte je zcela lokálně.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentace Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Přehled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Předchozí lekce

[Vytváření agentů pro použití počítače (CUA)](../15-browser-use/README.md)

## Další lekce

[Vytváření lokálních AI agentů](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->