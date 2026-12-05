# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

![Nasadzovanie škálovateľných agentov](../../../translated_images/sk/lesson-16-thumbnail.d78cace536bc5d50.webp)

Doteraz ste v kurze vytvorili agentov, ktorí bežia na vašom notebooku, vo vnútri poznámkového bloku, riadení `az login` a niekoľkými premennými prostredia. To je presne správny spôsob učenia sa. Nie je to však správny spôsob, ako prevádzkovať agenta, na ktorého závisí tisíce zákazníkov o 3 ráno.

Táto lekcia sa zaoberá priepasťou medzi „funguje to na mojom stroji“ a „funguje to spoľahlivo a cenovo dostupne v produkcii.“ Túto priepasť uzatvárame pomocou **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a robíme to vytváraním skutočného zákazníckeho podporného agenta, ktorý má nástroje, získavanie, pamäť, hodnotenie a monitorovanie.

## Úvod

Táto lekcia pokryje:

- Rozdiel medzi **prototype agentom** a **nasadeným agentom** a prečo prechod závisí väčšinou na všetkom *okolo* modelu.
- **Vzory nasadzovania** pre agentov: klientom hostované, službou hostované (Hosted Agents) a orchestrácia pracovných postupov.
- **Životný cyklus agenta** na Microsoft Foundry — vytvorenie, verzia, nasadenie, hodnotenie, sledovanie, vyradenie.
- **Stratégie škálovania**: smerovanie modelu, ukladanie do vyrovnávacej pamäte, súbežnosť a bezstavový dizajn.
- **Pozorovateľnosť** s OpenTelemetry a sledovaním Foundry.
- **Optimalizácia nákladov** cez výber modelu, smerovanie a evaluačné brány.
- **Zváženia pre podniky**: governance, schválenie človekom a bezpečný chod MCP serverov v produkcii.

## Ciele učenia

Po dokončení tejto lekcie budete vedieť:

- Vybrať správny vzor nasadzovania pre danú záťaž agenta.
- Nasadiť agenta do Microsoft Foundry Agent Service tak, aby bol verzovaný, spravovaný a pozorovateľný.
- Instrumentovať agenta pre sledovanie a nastaviť evaluačný pipeline, ktorý beží pred každým vydaním.
- Použiť smerovanie modelu a ukladanie do vyrovnávacej pamäte na kontrolu latencie a nákladov vo väčšom rozsahu.
- Pridať bránu so schválením človekom pre rizikové akcie a integrovať MCP server bezpečným spôsobom v produkcii.

## Predpoklady

Táto lekcia predpokladá, že ste dokončili predchádzajúce lekcie a ste pohodlní s:

- Vytváraním agentov s [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcia 14).
- [Používaním nástrojov](../04-tool-use/README.md) (Lekcia 4) a [Agentic RAG](../05-agentic-rag/README.md) (Lekcia 5).
- [Agentovou pamäťou](../13-agent-memory/README.md) (Lekcia 13) a [Agentickými protokolmi / MCP](../11-agentic-protocols/README.md) (Lekcia 11).
- [Pozorovateľnosťou a hodnotením](../10-ai-agents-production/README.md) (Lekcia 10) — táto lekcia na to priamo nadväzuje.

Tiež budete potrebovať:

- **Azure predplatné** a **projekt Microsoft Foundry** s aspoň jedným nasadeným chat modelom.
- **Azure CLI** autentifikovaný (`az login`).
- Python 3.12+ a balíky v repozitári [`requirements.txt`](../../../requirements.txt).

## Zo prototypu do produkcie: Čo sa vlastne mení

Prototypový agent a produkčný agent majú rovnaký jadrový cyklus — uvažovanie, volanie nástrojov, odpoveď. Čo sa mení je všetko, čo je okolo tohto cyklu. Model tvorí možno 20 % produkčného agenta; zvyšných 80 % je operačný kostra.

| Obava | Prototyp | Produkcia |
| --- | --- | --- |
| **Hosting** | Beží vo vašom poznámkovom bloku | Beží ako hosťovaná služba, verzovaná a zavádzaná postupne |
| **Identita** | Váš `az login` token | Spravovaná identita s rozsahovým RBAC |
| **Stav** | V pamäti, stratený pri reštarte | Externý (úložisko vlákien, pamäťová služba) |
| **Zlyhanie** | Vidíte traceback | Opakovania, záložné riešenia, dead-letter, upozornenia |
| **Náklady** | „Je to len pár centov“ | Sledované na požiadavku, smerované, ukladané do cache, rozpočtované |
| **Kvalita** | Posudzujete výstup okom | Automaticky hodnotené pred každým vydaním |
| **Dôvera** | Schvaľujete každú akciu | Politika + človek-v slučke pre rizikové akcie |

Majte túto tabuľku na pamäti. Každá nižšie uvedená sekcia zodpovedá jednému z týchto riadkov.

## Vzory nasadzovania agentov

Existujú tri vzory, ktoré budete používať, často v kombinácii.

Pred výberom produkčného runtime si porovnajte [typy Microsoft agentov na rýchly pohľad v Lekcii 02](../02-explore-agentic-frameworks/README.md#typy-microsoft-agentov-na-prvý-pohľad). Vyberte Foundry prompt agenta, keď stačí model, inštrukcie a nástroje, alebo hosťovaného agenta, keď potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov. Prompt agent s Microsoft Copilot harness (preview) pridáva riadenú viacstupňovú prácu s súbormi, nástrojmi a zručnosťami, ale Microsoft neodporúča tento preview pre produkčné záťaže. Harness je runtime voľba pre prompt agenta, nie samostatný typ agenta.

### 1. Klientom hosťovaní agenti

Agent objekt žije vo *vašom* aplikačnom procese. Váš kód volá poskytovateľa modelu priamo; rozumový cyklus beží vo vašej službe. Toto robila každá predchádzajúca lekcia.

- **Použite ho, keď** potrebujete plnú kontrolu nad cyklom, vlastný middleware alebo keď vkladáte agenta do existujúceho backendu.
- **Kompromis**: vlastníte škálovanie, stav a odolnosť sami.

### 2. Hosťovaní agenti (Foundry Agent Service)

Zabalenie vlastného kódu agenta a frameworku do kontajnera. Váš kód vlastní rozumový cyklus a orchestráciu; Foundry spúšťa kontajner a poskytuje endpoint, identitu, škálovanie a pozorovateľnosť. Toto sa líši od prompt agenta, kde Foundry vlastní aj orchestráciu.

- **Použite ho, keď** potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov s hosťovaním riadeným Foundry.
- **Kompromis**: stále spravujete logiku a závislosti agenta, aj keď Foundry spravuje hosting.

### 3. Pracovné postupy agentov

Viac agentov (a nástrojov) je zložených do grafu s explicitným riadením toku — postupné kroky, vetvenie, uzly schválenia človekom a trvalé kontrolné body, ktoré môžu pozastaviť a obnoviť proces. Toto je schopnosť Microsoft Agent Framework **Workflows** aplikovaná v rozsahu nasadenia.

- **Použite ho, keď** jedna úloha zahŕňa viacerých špecializovaných agentov alebo vyžaduje schválenie uprostred.
- **Kompromis**: viac pohyblivých častí; vyžaduje pozorovateľnosť na úrovni orchestrácie.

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

## Životný cyklus agenta na Microsoft Foundry

Nasadenie agenta nie je jednorazovou `push`. Je to slučka a veľmi pripomína cyklus vydávania softvéru, pretože presne tým je.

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

Kľúčová myšlienka, prevzatá z [Lekcie 10](../10-ai-agents-production/README.md): **offline hodnotenie je brána, nie pojem neskôr.** Nová verzia agenta nevyjde, pokiaľ neprekročí vaše hodnotiace prahy. Online pozorovateľnosť potom nasmeruje reálne zlyhania späť do vašej offline testovacej sady. To je celý cyklus.

## Stratégie škálovania

Škálovanie agenta sa líši od škálovania bezstavového web API, pretože každá požiadavka môže spustiť viacero nákladných volaní modelov a nástrojov. Štyri techniky nesú väčšinu záťaže.

**Bezstavné spracovanie požiadaviek.** Neuchovávajte žiaden stav na používateľa v pamäti vášho procesu. Ukladajte rozhovory do Foundry thread store alebo pamäťovej služby, takže ktorýkoľvek inštancia môže spracovať ktorúkoľvek požiadavku. Toto vám umožňuje horizontálne škálovanie — pridajte inštancie, bez viazaných relácií.

**Smerovanie modelu.** Nie každá požiadavka potrebuje váš najvýkonnejší (a najdrahší) model. Jednoduché požiadavky — klasifikácia zámeru, krátke faktické odpovede — smerujte na malý, rýchly model a veľký model rezervujte pre skutočné uvažovanie. Foundry **Model Router** to pre vás dokáže, alebo si môžete sami implementovať ľahký klasifikátor. Táto DIY verzia sa bude vytvárať v laboratóriu.

**Ukladanie odpovedí do cache.** Mnohé podporné otázky sú takmer duplikáty („ako si resetujem heslo?“). Ukladajte odpovede na bežné otázky a podávajte ich bez potreby volania modelu. Aj mierna miera zásahu cache výrazne znižuje náklady a latenciu.

**Súbežnosť a spätný tlak.** Poskytovatelia modelov majú limity rýchlosti. Obmedzte súbežnosť, používajte opakovania s exponenciálnym zväčšovaním čakacej doby a zlyhávajte elegantne (zaradená odpoveď „pracujeme na tom“ je lepšia než 500).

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

## Pozorovateľnosť v produkcii

Nemôžete prevádzkovať to, čo nevidíte. Ako bolo pokryté v Lekcii 10, Microsoft Agent Framework natívne vysiela **OpenTelemetry** stopy — každé volanie modelu, vyvolanie nástroja a orchestrácia sa stáva rozsahom. V produkcii exportujete tieto rozsahy do Microsoft Foundry (alebo akéhokoľvek OTel-kompatibilného backendu), takže môžete:

- Sledovať celú zákaznícku sťažnosť end-to-end cez všetky volania modelu a nástrojov.
- Pozerať na latenciu p50/p95 a náklady na požiadavku v čase.
- Upozorniť na nárasty chybovosti a nákladových anomálií skôr, než si ich všimnú vaši používatelia (alebo finančný tím).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribúty ako `customer.tier` a `routed.model` premenia múr stôp na zodpovedateľné otázky („sú podnikateľskí zákazníci príliš často smerovaní na malý model?“).

## Optimalizácia nákladov

Náklady v produkčných agentoch dominujú tokeny. Tri páky, podľa vplyvu:

1. **Správna veľkosť modelu.** Malý model, ktorý prejde vašou evaluačnou bránou, je takmer vždy lacnejší než veľký model, ktorý tiež prejde. Použite hodnotenie na *dokázanie*, že malý model je dostatočne dobrý miesto predvolenej opatrnosti voliť najväčší model.
2. **Smerovanie podľa zložitosti.** Ako vyššie — platíte cenu veľkého modelu iba za požiadavky, ktoré potrebujú uvažovanie veľkým modelom.
3. **Agresívne cacheovanie.** Najlacnejšie volanie modelu je to, ktoré nikdy neurobíte.

Evaluačné brány a kontrola nákladov sú rovnaká disciplína pozeraná z dvoch uhlov: hodnotenie vám hovorí *minimálnu kvalitu*, smerovanie a cacheovanie vás drží čo najbližšie k *nákladom* tohto minima.

## Zváženia pri podnikových nasadeniach

**Governance.** Hosted Agents dedia Foundry RBAC, bezpečnosť obsahu a auditné protokolovanie. Každému agentovi priraďte spravovanú identitu s najmenšími potrebnými oprávneniami — iba na čítanie do znalostnej bázy, obmedzený prístup k ticketing API, nič viac.

**Človek v slučke.** Niektoré akcie sú príliš závažné na úplnú automatizáciu — vydávanie refundácií, vymazávanie účtov, eskalácia na právny tím. Microsoft Agent Framework podporuje **nástroje vyžadujúce schválenie**: agent navrhne akciu, vykonanie sa pozastaví, človek schváli alebo zamietne a pracovný postup pokračuje. Túto primitívu ste videli v [Lekcii 6](../06-building-trustworthy-agents/README.md); tu ju nasadíte.

**MCP v produkcii.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používať externé nástroje cez štandardné rozhranie. V produkcii považujte každý MCP server za nedôveryhodnú hranicu: pripevnite verziu servera, spúšťajte ho so scoped identitou, overujte jeho výstupy a nikdy mu neukazujte tajomstvá. MCP server je závislosť a závislosti sa opravujú, auditujú a limitujú.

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

Tieto tri diagramy — vývoj, nasadenie, runtime — sú ten istý agent v troch fázach života. Laboratórium, ktoré nasleduje, vás tým prevedie.

## Praktické laboratórium: Produkčne pripravený zákaznícky podporný agent

Otvorte [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a prejdite ho od začiatku do konca. zostavíte **Contoso zákazníckeho podporného agenta** so všetkými produkčnými prvkami pripojenými:

1. **Volanie nástrojov** — vyhľadávanie stavu objednávky a otváranie podporných tiketov.
2. **RAG** — odpovede na otázky o politike zo znalostnej bázy (Azure AI Search, s pamäťovým záložným riešením, aby poznámkový blok bežal bez zdroja Search).
3. **Pamäť** — zapamätajte si zákazníka počas priebehu rozhovoru.
4. **Smerovanie modelu** — klasifikátor zložitosti smeruje každú požiadavku na malý alebo veľký model.
5. **Cacheovanie odpovedí** — opakované otázky sa podávajú z cache.
6. **Schválenie človekom** — refundácie nad prahom sa pozastavia na podpis človekom.
7. **Evaluačný pipeline** — malá offline testovacia sada hodnotí agenta a slúži ako brána pre vydanie.
8. **Pozorovateľnosť** — OpenTelemetry sledovanie okolo každej požiadavky.

### Prehľad

Poznámkový blok je usporiadaný tak, že každý výrobný prvok je samostatná, spustiteľná sekcia. Jadro tvorí request handler s routingom a cacheovaním:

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

Evaluačná brána, ktorá stráži vydanie, vyzerá takto:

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

Čítajte každý riadok — poznámkový blok drží primitíva úmyselne malé, aby za tým nebolo nič skryté za frameworkovým volaním.

## Validácia nasadeného agenta pomocou Smoke testov

Vyššie uvedená evaluačná brána beží *offline* na vašom agentovi. Po nasadení agenta ako Hosted Agent potrebujete ešte jednu, ešte lacnejšiu kontrolu: **odpovedá nasadený endpoint naozaj?**

„Úspešné“ nasadenie len dokazuje, že riadiaca rovina akceptovala definíciu — nepreukazuje, že agent odpovedá. Chýbajúca závislosť, nesprávne smerovanie modelu alebo vypršané spojenie môže zanechať zelené nasadenie, ktoré nič nevracia. **Smoke test** to zachytí za pár sekúnd, pri každom nasadení, bez nákladov na plné hodnotenie.

Tento repozitár obsahuje pripravený smoke-test pipeline postavený na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalóg** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje podnety a tvrdenia pre podporného agenta Contoso (odpovede založené na pravidlách, vyhľadávanie objednávky, zostávanie v téme a kontinuita viaczväzkových konverzácií). Katalógy agentov z iných lekcií žijú vedľa neho — pozri [`tests/README.md`](../tests/README.md).
- **Pracovný tok** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) sa prihlási pomocou Azure OIDC a POST-uje každý podnet na koncový bod odpovedí agenta, pričom úlohu zlyháva pri akomkoľvek nesplnení tvrdenia.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spustite ho z karty **Actions** po nasadení vášho agenta, pričom zadáte koncový bod projektu Foundry a meno agenta. Federovaná identita potrebuje rolu **Azure AI User** v rozsahu projektu Foundry. Môžete si vrstvy predstaviť ako pyramídu: dymové testy (dostupný a reaguje?) sa spúšťajú pri každom nasadení, offline hodnotenie (dostatočne dobré na odoslanie?) sa spúšťa pred povýšením a online hodnotenie (ako sa mu darí v prostredí?) sa spúšťa priebežne.

## Skontrolujte si vedomosti

Otestujte svoje porozumenie pred tým, ako prejdete na zadanie.

**1. Približne koľko produkčného agenta tvorí "model" a čo je zvyšok?**

<details>
<summary>Odpoveď</summary>

Model tvorí menšinu systému — často sa uvádza okolo 20 %. Zvyšok je operačný chrbtový systém: hosťovanie a verzovanie, identita a RBAC, externalizovaný stav, spracovanie zlyhaní, sledovanie nákladov, hodnotenie a kontrola človekom v slučke. Prechod do produkcie je väčšinou o budovaní všetkého *okolo* slučky uvažovania.
</details>

**2. Kedy by ste si vybrali hosťovaného agenta namiesto agenta hosťovaného na klientskej strane?**

<details>
<summary>Odpoveď</summary>

Vyberte si hosťovaného agenta, keď chcete zachovať vlastný rámec a slučku uvažovania, zatiaľ čo Foundry spravuje hosťovanie kontajnera, koncový bod, škálovanie, identitu a pozorovateľnosť. Kód a závislosti si stále udržiavate. Vyberte si agenta hosťovaného na klientovi, keď tento kód musí zostať vo vašom vlastnom aplikačnom procese; vyberte si podnetového agenta, keď chcete, aby Foundry riadilo aj orchestráciu.
</details>

**3. Prečo musí byť škálovateľný agent bezstavový v pamäti svojho procesu?**

<details>
<summary>Odpoveď</summary>

Aby ktorákolvek inštancia mohla vybaviť ktorúkoľvek požiadavku, čo umožňuje horizontálne škálovanie bez viazaných relácií. Stav konverzácie pre používateľa je externalizovaný do úložiska vlákna alebo pamäťovej služby. Ak by bol stav v pamäti procesu, pri reštarte by sa stratil a náklad by sa nedal voľne distribuovať.
</details>

**4. Aký problém rieši smerovanie modelov a ako súvisí s hodnotením?**

<details>
<summary>Odpoveď</summary>

Smerovanie posiela jednoduché požiadavky malému, lacnému a rýchlemu modelu a vyhradzuje veľký model na skutočné uvažovanie, čím riadi latenciu a náklady. Súvisí to s hodnotením, pretože hodnotenie *dokazuje*, že malý model je dosť dobrý pre určitú triedu požiadaviek — smerovanie bez hodnotenia je hádanie.
</details>

**5. Čo je to „evaluačná brána“ a kde sa nachádza v životnom cykle?**

<details>
<summary>Odpoveď</summary>

Evaluačná brána spúšťa offline testovaciu sadu na novej verzii agenta a blokuje nasadenie, ak miera úspešnosti neprekročí prah. Nachádza sa medzi „verziou“ a „nasadením“ v životnom cykle, čím robí kvalitu predpokladom pre vydanie namiesto niečoho, čo kontrolujete po odoslaní.
</details>

**6. Prečo by mal byť server MCP v produkcii považovaný za nedôveryhodnú hranicu?**

<details>
<summary>Odpoveď</summary>

Pretože je to externá závislosť, na ktorú váš agent volá. Mali by ste si pripnúť jeho verziu, spúšťať ho s obmedzenou identitou, validovať jeho výstupy, limitovať frekvenciu a nikdy mu nesmieť vystavovať tajomstvá — rovnaká disciplína, akú uplatňujete na akúkoľvek závislosť tretej strany. Jeho výstupy prúdia do uvažovania vášho agenta, preto nevalidovaná dôvera je bezpečnostné riziko.
</details>

**7. Ktorá jediná zmena má zvyčajne najväčší vplyv na náklady produkčného agenta a prečo?**

<details>
<summary>Odpoveď</summary>

Správne veľkostné nastavenie modelu — používanie najmenšieho modelu, ktorý stále prejde vašu evaluačnú bránu. Náklady ovplyvňujú tokeny a menší model, ktorý spĺňa kvalitatívnu úroveň, je takmer vždy lacnejší ako väčší. Ukladanie do medzipamäte a smerovanie potom ešte znížia náklady, ale výber správneho základného modelu má najväčší prvý efekt.
</details>

**8. Akú úlohu zohrávajú atribúty rozsahu, ako sú `customer.tier` a `routed.model`, v pozorovateľnosti?**

<details>
<summary>Odpoveď</summary>

Premieňajú surové stopy na zodpovedateľné obchodné otázky. Bez atribútov máte stenu rozsahov; s nimi môžete položiť otázku „smerujú sa firemní zákazníci príliš často na malý model?“ alebo „ktorý model rieši naše najslabšie požiadavky?“ Atribúty sú to, ako rozdeľujete telemetriu podľa rozmerov, ktoré sú dôležité pre váš prevádzkový proces.
</details>

## Zadanie

Vezmite agenta zákazníckej podpory z laboratória a zosilnite ho pre špecifický scenár: **agent podpory pre účtovanie predplatného pre SaaS spoločnosť.**

Váš odoslaný výsledok by mal:

1. **Nahraďte nástroje** nástrojmi relevantnými pre fakturáciu: `get_subscription_status`, `get_invoice` a `issue_credit` (kredity nad 50 $ vyžadujú schválenie človekom).
2. **Pridajte tri RAG dokumenty** pokrývajúce politiku vrátenia peňazí spoločnosti, fakturačný cyklus a politiku zrušenia.
3. **Rozšírte hodnotiaci súbor** na aspoň osem prípadov, vrátane najmenej dvoch, ktoré *by mali* spustiť schvaľovací proces človekom, a potvrďte, že váš hodnotiaci brána správne prechádza alebo zlyháva.
4. **Pridajte jednu správu o nákladoch**: po prejdení desiatich zmiešaných dopytov agentom vytlačte, koľko išlo na malý model, koľko na veľký model a koľko bolo obslúžených z cache.

Napíšte krátky odsek (v markdown bunke) vysvetľujúci, ktoré pravidlo smerovania modelov ste si vybrali a ako by ste ho validovali s reálnou prevádzkou. Neexistuje jedná správna odpoveď — hodnotí sa, či sú produkčné aspekty zrozumiteľne prepojené.

## Zhrnutie

V tejto lekcii ste presunuli agenta z prototypu do produkcie s Microsoft Foundry:

- Skok do produkcie je väčšinou o **operačnom kostre** okolo modelu — hosťovanie, identita, stav, riešenie chýb, náklady, kvalita a dôvera.
- Naučili ste sa tri **vzory nasadenia** — hosťované klientom, Hosťovaní agenti a Agent Workflow — a kedy ktorý použiť.
- Prešli ste si **životným cyklom agenta**, kde offline **hodnotenie funguje ako brána uvoľnenia** a online dohľad vracia chyby späť do testovacieho súboru.
- Použili ste **škálovacie stratégie** — bezstavový dizajn, smerovanie modelov, cacheovanie a obmedzenú súbežnosť — a spojili ich s **optimalizáciou nákladov**.
- Zapojiť ste **podnikové kontroly**: RBAC, schvaľovanie človekom a integráciu bezpečnú pre produkciu MCP.
- Vytvorili ste **produkčne pripraveného agenta zákazníckej podpory**, ktorý spája všetky tieto aspekty v spustiteľnom kóde.

Nasledujúca lekcia vedie opačnou cestou: namiesto škálovania agentov do cloudu ich *zostavíte* na jeden vývojársky stroj a budete ich spúšťať úplne lokálne.

## Dodatočné zdroje

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentácia Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Prehľad služby Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Predchádzajúca lekcia

[Budovanie agentov pre používanie počítača (CUA)](../15-browser-use/README.md)

## Nasledujúca lekcia

[Vytváranie lokálnych AI agentov](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->