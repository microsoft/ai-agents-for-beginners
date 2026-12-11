# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

![Nasadzovanie škálovateľných agentov](../../../translated_images/sk/lesson-16-thumbnail.d78cace536bc5d50.webp)

Doteraz ste v kurze vytvárali agentov, ktorí bežia na vašom notebooku, v poznámkovom bloku a ktorých riadi `az login` a niekoľko premenných prostredia. Presne takto sa treba učiť. Takto však nemá bežať agent, od ktorého o tretej ráno závisia tisíce zákazníkov.

Táto lekcia sa zaoberá rozdielom medzi „u mňa to funguje“ a „v produkcii to funguje spoľahlivo a za prijateľnú cenu“. Tento rozdiel preklenieme pomocou **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a to tak, že vytvoríme skutočného agenta zákazníckej podpory s nástrojmi, vyhľadávaním, pamäťou, vyhodnocovaním a monitorovaním.

## Úvod

V tejto lekcii sa budeme venovať:

- Rozdielu medzi **prototypovým agentom** a **nasadeným agentom**, a dôvodom, prečo sa prechod týka predovšetkým všetkého, čo je *okolo* modelu.
- **Vzory nasadzovania** agentov: hostovaní na strane klienta, hostovaní ako služba (hostovaní agenti), ako aj orchestrácii pracovných postupov.
- Životnému cyklu **agenta** v Microsoft Foundry — vytváranie, verzovanie, nasadzovanie, vyhodnocovanie, sledovanie a vyradenie.
- **Stratégie škálovania**: smerovanie modelov, ukladanie do vyrovnávacej pamäte, súbežnosť a bezstavový návrh.
- **Pozorovateľnosť** pomocou OpenTelemetry a sledovania vo Foundry.
- **Optimalizácia nákladov** výberom modelov, smerovaním a vyhodnocovacími bránami.
- **Aspekty podnikového nasadenia**: správa, ľudské schvaľovanie a bezpečné spúšťanie serverov MCP v produkcii.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vybrať vhodný vzor nasadzovania pre danú záťaž agenta.
- Nasadiť agenta do Microsoft Foundry Agent Service tak, aby bol verzovaný, spravovaný a pozorovateľný.
- Pridať agentovi sledovanie a nastaviť proces vyhodnocovania, ktorý sa spustí pred každým vydaním.
- Použiť smerovanie modelov a ukladanie do vyrovnávacej pamäte na udržanie latencie a nákladov pod kontrolou aj pri škálovaní.
- Pridať bránu ľudského schválenia pre rizikové akcie a bezpečne integrovať server MCP do produkčného prostredia.

## Predpoklady

Táto lekcia predpokladá, že ste absolvovali predchádzajúce lekcie a ovládate:

- Vytváranie agentov pomocou [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcia 14).
- [Používanie nástrojov](../04-tool-use/README.md) (Lekcia 4) a [agentické RAG](../05-agentic-rag/README.md) (Lekcia 5).
- [Pamäť agentov](../13-agent-memory/README.md) (Lekcia 13) a [agentické protokoly / MCP](../11-agentic-protocols/README.md) (Lekcia 11).
- [Pozorovateľnosť a vyhodnocovanie](../10-ai-agents-production/README.md) (Lekcia 10) — táto lekcia na nej priamo stavia.

Budete tiež potrebovať:

- Predplatné **Azure** a projekt **Microsoft Foundry** s aspoň jedným nasadeným chatovacím modelom.
- Rozhranie **Azure CLI** prihlásené do adresára projektu s rolou **Používateľ Foundry** v projekte. Postupujte podľa pokynov na [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíky z úložiska [`requirements.txt`](../../../requirements.txt).

Na celý poznámkový blok stačí jedno nasadenie a údaje politiky uložené v pamäti. Ak chcete vyskúšať dve úrovne smerovania, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na názvy skutočných nasadení v tom istom projekte. Ak chcete použiť Azure AI Search, zadajte obe hodnoty `AZURE_SEARCH_SERVICE_ENDPOINT` a kľúč na vyhľadávanie iba na čítanie v `AZURE_SEARCH_API_KEY`. Existujúci index (`contoso-policies`, prípadne `AZURE_SEARCH_INDEX_NAME`) musí obsahovať vyhľadávateľný text politík a vracať ho v získateľnom `content` poli. Poznámkový blok vyhľadáva v indexe; nevytvára ho ani nenapĺňa.

## Od prototypu k produkcii: čo sa v skutočnosti mení

Prototypový a produkčný agent zdieľajú rovnakú základnú slučku — uvažovanie, volanie nástrojov, odpoveď. Mení sa všetko, čo túto slučku obklopuje. Model tvorí možno 20 % produkčného agenta; zvyšných 80 % predstavuje prevádzková kostra.

| Oblasť | Prototyp | Produkcia |
| --- | --- | --- |
| **Hostovanie** | Beží v poznámkovom bloku | Beží ako hostovaná služba, s verziami a postupným zavádzaním |
| **Identita** | Váš `az login` token | Spravovaná identita s obmedzeným prístupom RBAC |
| **Stav** | V pamäti, po reštarte sa stratí | Uložený externe (úložisko vlákien, pamäťová služba) |
| **Zlyhanie** | Vidíte trasovanie chyby | Opakovania, záložné možnosti, fronta nedoručených správ, upozornenia |
| **Náklady** | „Je to pár centov“ | Sledované pri každej požiadavke, smerované, ukladané do vyrovnávacej pamäte a rozpočtované |
| **Kvalita** | Výstup posudzujete sami | Automaticky vyhodnocovaný pred každým vydaním |
| **Dôvera** | Schvaľujete každú akciu | Politika a človek v rozhodovacom procese pri rizikových akciách |

Majte túto tabuľku na pamäti. Každá nasledujúca časť zodpovedá jednému z týchto riadkov.

## Vzory nasadzovania agentov

Budete používať tri vzory, často aj v kombinácii.

Pred výberom produkčného runtime prostredia si porovnajte [prehľad typov agentov Microsoftu v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Agenta s promptom vo Foundry vyberte, keď stačí model, pokyny a nástroje; hostovaného agenta zvoľte, keď potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov. Agent s promptom a prostredím Microsoft Copilot (vo verzii Preview) pridáva spravovanú prácu s viacerými krokmi, súbormi, nástrojmi a zručnosťami, Microsoft však túto verziu Preview neodporúča pre produkčné úlohy. Toto prostredie je voľbou runtime pre agenta s promptom, nie samostatným typom agenta.

### 1. Agenti hostovaní na strane klienta

Objekt agenta sa nachádza vo vnútri *vášho* aplikačného procesu. Váš kód priamo volá poskytovateľa modelu a slučka uvažovania beží vo vašej službe. Takto fungovali všetky predchádzajúce lekcie.

- **Použite ho, keď** potrebujete úplnú kontrolu nad slučkou, vlastný middleware alebo chcete agenta začleniť do existujúceho backendu.
- **Kompromis**: škálovanie, stav a odolnosť musíte zabezpečiť sami.

### 2. Hostovaní agenti (Foundry Agent Service)

Zabaľte vlastný kód agenta a framework do kontajnera. Váš kód riadi slučku uvažovania a orchestráciu; Foundry spúšťa kontajner a poskytuje koncový bod, identitu, škálovanie a pozorovateľnosť. Líši sa to od agenta s promptom, pri ktorom orchestráciu riadi aj Foundry.

- **Použite ho, keď** potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov s hostovaním spravovaným službou Foundry.
- **Kompromis**: logiku agenta a jeho závislosti naďalej udržiavate sami, hoci hostovanie spravuje Foundry.

### 3. Pracovné postupy agentov

Viacerí agenti (a nástroje) sa skladajú do grafu s explicitným riadením toku — sekvenčnými krokmi, vetvením, uzlami ľudského schválenia a trvalými kontrolnými bodmi, ktoré možno pozastaviť a obnoviť. Ide o funkciu Microsoft Agent Framework s názvom **Workflows** použitú v rozsahu nasadzovania.

- **Použite ho, keď** jedna úloha zahŕňa viacerých špecializovaných agentov alebo si vyžaduje schválenie v priebehu procesu.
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

## Životný cyklus agenta v Microsoft Foundry

Nasadenie agenta nie je jednorazová `push`. Je to cyklus, ktorý sa veľmi podobá cyklu vydávania softvéru, pretože presne o to ide.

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

Kľúčová myšlienka prevzatá z [lekcie 10](../10-ai-agents-production/README.md): **offline vyhodnocovanie je kontrolná brána, nie dodatočná myšlienka.** Nová verzia agenta sa nevydá, kým nesplní vaše prahové hodnoty vyhodnotenia. Online pozorovateľnosť potom prenáša zlyhania z reálnej prevádzky späť do offline testovacej množiny. O tom je celý cyklus.

## Stratégie škálovania

Škálovanie agenta sa líši od škálovania bezstavového webového rozhrania API, pretože každá požiadavka môže spustiť viacero nákladných volaní modelu a nástrojov. Väčšinu záťaže zvládnu štyri techniky.

**Bezstavové spracovanie požiadaviek.** Neuchovávajte stav jednotlivých používateľov v pamäti svojho procesu. Ukladajte konverzačné vlákna do úložiska vlákien Foundry alebo do pamäťovej služby, aby každá inštancia mohla spracovať ľubovoľnú požiadavku. Vďaka tomu môžete horizontálne škálovať — pridávať inštancie bez potreby pripútaných relácií.

**Smerovanie modelov.** Nie každá požiadavka potrebuje váš najvýkonnejší (a najdrahší) model. Jednoduché požiadavky — klasifikáciu zámeru či krátke faktické odpovede — smerujte k malému a rýchlemu modelu a veľký model si nechajte na skutočné uvažovanie. Funkcia **Model Router** to môže robiť za vás; prípadne si môžete vytvoriť jednoduchý klasifikátor. Verziu svojpomocného riešenia vytvoríte v praktickej úlohe.

**Ukladanie odpovedí do vyrovnávacej pamäte.** Mnohé otázky podpory sú takmer totožné („Ako si obnovím heslo?“). Odpovede na časté otázky ukladajte do vyrovnávacej pamäte a poskytujte ich bez volania modelu. Aj pomerne nízka miera zásahov do vyrovnávacej pamäte výrazne znižuje náklady a latenciu.

**Súbežnosť a riadenie prílevu.** Poskytovatelia modelov obmedzujú počet požiadaviek. Obmedzte súbežnosť, používajte opakovanie s exponenciálnym oneskorením a pri zlyhaní reagujte bezpečne (odpoveď „pracujeme na tom“ zaradená do frontu je lepšia než chyba 500).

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

Nemôžete prevádzkovať to, čo nevidíte. Ako sme uviedli v lekcii 10, Microsoft Agent Framework natívne vytvára **OpenTelemetry** trasovania — každé volanie modelu, vyvolanie nástroja a krok orchestrácie sa zmení na rozsah. V produkcii tieto rozsahy exportujete do Microsoft Foundry (alebo ľubovoľného backendu kompatibilného s OTel) aby ste mohli:

- Sledovať jednu sťažnosť zákazníka od začiatku do konca cez každé volanie modelu a nástroja.
- Sledovať latenciu p50/aj p95 a náklady na požiadavku v čase.
- Upozorniť na prudký nárast chybovosti a neobvyklé náklady skôr, než si ich všimnú (používatelia) alebo finančný tím.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribúty ako `customer.tier` a `routed.model` menia záplavu trasovaní na otázky, na ktoré možno odpovedať („Smerujú sa podnikoví zákazníci príliš často k malému modelu?“).

## Optimalizácia nákladov

V produkčných agentoch tvoria väčšinu nákladov tokeny. Tri páky zoradené podľa vplyvu:

1. **Zvoľte primerane výkonný model.** Malý model, ktorý prejde vašou vyhodnocovacou bránou, je takmer vždy lacnejší než veľký model, ktorý ňou tiež prejde. Pomocou vyhodnocovania *dokážte* že malý model postačuje, namiesto toho, aby ste z opatrnosti automaticky volili najväčší model.
2. **Smerujte podľa zložitosti.** Ako už bolo uvedené — za ceny veľkého modelu spracúvajte len požiadavky, ktoré vyžadujú jeho uvažovanie.
3. **Intenzívne ukladajte do vyrovnávacej pamäte.** Najlacnejšie volanie modelu je to, ktoré vôbec nevykonáte.

Vyhodnocovacie brány a kontrola nákladov sú tá istá disciplína vnímaná z dvoch uhlov: vyhodnocovanie určuje *minimálnu úroveň kvality*, a smerovanie s ukladaním do vyrovnávacej pamäte udržiavajú náklady čo najbližšie k tejto *úrovni* .

## Aspekty podnikového nasadenia

**Správa.** Hostovaní agenti preberajú RBAC, bezpečnosť obsahu a protokolovanie auditu zo služby Foundry. Každému agentovi priraďte spravovanú identitu s minimálnymi potrebnými oprávneniami — prístup iba na čítanie k znalostnej báze, obmedzený prístup k rozhraniu API na správu požiadaviek a nič navyše.

**Človek v rozhodovacom procese.** Niektoré akcie majú príliš závažné dôsledky na to, aby sa úplne automatizovali — vrátenie peňazí, odstránenie účtu či postúpenie prípadu právnemu tímu. Microsoft Agent Framework podporuje nástroje, ktoré vyžadujú **schválenie** : agent navrhne akciu, vykonávanie sa pozastaví, človek ju schváli alebo zamietne a pracovný postup pokračuje. S týmto základným mechanizmom ste sa stretli v [lekcii 6](../06-building-trustworthy-agents/README.md); tu ho nasadíte.

**MCP v produkcii.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používať externé nástroje prostredníctvom štandardného rozhrania. V produkcii považujte každý server MCP za nedôveryhodnú hranicu: pripnite verziu servera, spúšťajte ho s obmedzenou identitou, overujte jeho výstupy a nikdy mu nesprístupňujte tajné údaje. Server MCP je závislosť a závislosti sa aktualizujú opravami, auditujú a obmedzuje sa ich miera požiadaviek.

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

Tieto tri diagramy — vývoj, nasadzovanie a runtime — zobrazujú toho istého agenta v troch etapách jeho životného cyklu. Nasledujúca praktická úloha vás prevedie jeho vytvorením.

## Praktická úloha: produkčne pripravený agent zákazníckej podpory

Otvorte [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a prejdite si ho od začiatku do konca. Zostavíte **agenta zákazníckej podpory Contoso** so zapojením všetkých produkčných aspektov:

1. **Volanie nástrojov** — zistenie stavu objednávky a vytvorenie žiadostí o podporu.
2. **RAG** — odpovedanie na otázky o politikách zo znalostnej bázy (Azure AI Search s náhradným úložiskom v pamäti, aby sa poznámkový blok dal spustiť aj bez prostriedku Search).
3. **Pamäť** — zapamätanie zákazníka počas jednotlivých ťahov konverzácie.
4. **Smerovanie modelov** — klasifikátor zložitosti smeruje každú požiadavku k malému alebo veľkému modelu.
5. **Ukladanie odpovedí do vyrovnávacej pamäte** — opakované otázky sa vybavujú z vyrovnávacej pamäte.
6. **Ľudské schválenie** — vrátenie peňazí nad stanovený limit sa pozastaví a čaká na schválenie človekom.
7. **Proces vyhodnocovania** — malá offline testovacia množina vyhodnocuje agenta a slúži ako brána vydania.
8. **Pozorovateľnosť** — sledovanie OpenTelemetry pri každej požiadavke.

### Prehľad postupu

Poznámkový blok je usporiadaný tak, aby každá produkčná téma tvorila samostatnú spustiteľnú časť. Jeho jadrom je obslužná rutina požiadaviek, ktorá kombinuje smerovanie a ukladanie do vyrovnávacej pamäte:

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

Takto vyzerá vyhodnocovacia brána, ktorá stráži vydanie:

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

Prečítajte si každý riadok — v poznámkovom bloku sú základné mechanizmy zámerne jednoduché, aby nič nezakrývalo volanie frameworku.

## Overenie nasadeného agenta pomocou dymových testov

Vyššie uvedená vyhodnocovacia brána sa spúšťa *offline* voči objektu agenta. Keď je agent nasadený ako hostovaný agent, potrebujete ešte jednu, ešte lacnejšiu kontrolu: **odpovedá nasadený koncový bod naozaj??**

Úspešné nasadenie iba dokazuje, že riadiaca rovina prijala definíciu — nedokazuje však, že agent odpovedá. Chýbajúca závislosť, nesprávne smerovanie k modelu alebo vypršané pripojenie môžu spôsobiť, že nasadenie bude označené zelenou farbou, no nebude vracať žiadne výsledky. Takýto **dymový test** to odhalí za pár sekúnd pri každom nasadení, bez nákladov na úplné vyhodnotenie.

Toto úložisko obsahuje pripravenú testovaciu pipeline založenú na akcii [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) pre GitHub:

- **Katalóg** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje prompty a kontroly pre agenta podpory Contoso (odpovede podložené pravidlami, vyhľadanie objednávky, držanie sa témy a kontinuitu konverzácie vo viacerých ťahoch). Katalógy pre agentov v ďalších lekciách nájdete vedľa neho — pozrite si [`tests/README.md`](../tests/README.md).
- **Pracovný postup** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) sa prihlasuje pomocou Azure OIDC a odosiela každý prompt metódou POST na koncový bod Responses agenta; pri nesplnení ktorejkoľvek kontroly úlohu ukončí ako neúspešnú.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spustite ho na karte **Actions** po nasadení agenta a zadajte koncový bod projektu Foundry a názov agenta. Federovaná identita volá koncový bod bez úprav agenta: priraďte jej rolu **Foundry Agent Consumer** pre agenta alebo pre projekt, ak chcete testovať viacerých agentov. Jednotlivé vrstvy si predstavte ako pyramídu: dymové testy (je agent dostupný a odpovedá?) sa spúšťajú pri každom nasadení, offline vyhodnotenie (je dostatočne dobrý na vydanie?) sa spúšťa pred povýšením verzie a online vyhodnotenie (ako sa mu darí v reálnej prevádzke?) beží nepretržite.

## Kontrola vedomostí

Pred prechodom k zadaniu si overte, čomu ste porozumeli.

**1. Akú približnú časť produkčného agenta tvorí „model“ a čo tvorí zvyšok?**

<details>
<summary>Odpoveď</summary>

Model tvorí menšiu časť systému — často sa uvádza približne 20 %. Zvyšok predstavuje prevádzková kostra: hosťovanie a správa verzií, identita a RBAC, externé úložisko stavu, spracovanie zlyhaní, sledovanie nákladov, vyhodnocovanie a kontroly s účasťou človeka. Prechod do produkcie spočíva najmä vo vybudovaní všetkého *okolo* cyklu uvažovania.
</details>

**2. Kedy by ste si vybrali Hosted Agent namiesto agenta hosťovaného klientom?**

<details>
<summary>Odpoveď</summary>

Hosted Agent si vyberte, ak si chcete ponechať vlastný framework a cyklus uvažovania, zatiaľ čo Foundry spravuje hosťovanie kontajnera, koncový bod, škálovanie, identitu a pozorovateľnosť. Svoj kód a závislosti stále spravujete vy. Agenta hosťovaného klientom si zvoľte, ak tento kód musí zostať v procese vašej aplikácie; prompt agenta si vyberte, ak chcete, aby Foundry spravovalo aj orchestráciu.
</details>

**3. Prečo musí byť škálovateľný agent bezstavový vo vlastnej pamäti procesu?**

<details>
<summary>Odpoveď</summary>

Vďaka tomu môže každú požiadavku spracovať ľubovoľná inštancia, čo umožňuje horizontálne škálovanie bez pripnutých relácií. Stav konverzácie jednotlivých používateľov sa ukladá externe, do úložiska vlákien alebo služby pamäte. Ak by sa stav nachádzal v pamäti procesu, pri reštarte by ste oň prišli a záťaž by ste nemohli ľubovoľne rozdeľovať.
</details>

**4. Aký problém rieši smerovanie k modelom a ako súvisí s vyhodnocovaním?**

<details>
<summary>Odpoveď</summary>

Smerovanie odosiela jednoduché požiadavky malému, lacnému a rýchlemu modelu a veľký model vyhradzuje na skutočné uvažovanie, čím reguluje latenciu aj náklady. Súvisí s vyhodnocovaním, pretože práve vyhodnocovanie *dokazuje* že malý model je pre určitú triedu požiadaviek dostatočne dobrý — smerovať bez vyhodnocovania znamená hádať.
</details>

**5. Čo je „brána vyhodnocovania“ a kde sa nachádza v životnom cykle?**

<details>
<summary>Odpoveď</summary>

Brána vyhodnocovania spustí offline testovaciu množinu oproti novej verzii agenta a zablokuje nasadenie, ak úspešnosť nedosiahne stanovenú hranicu. V životnom cykle sa nachádza medzi „verziou“ a „nasadením“ a zabezpečuje, aby bola kvalita podmienkou vydania, nie niečím, čo kontrolujete až po vydaní.
</details>

**6. Prečo by sa mal server MCP v produkcii považovať za nedôveryhodnú hranicu?**

<details>
<summary>Odpoveď</summary>

Pretože ide o externú závislosť, ktorú váš agent volá. Mali by ste pripnúť jej verziu, spúšťať ju s identitou s obmedzenými oprávneniami, overovať jej výstupy, obmedzovať jej frekvenciu požiadaviek a nikdy jej nesprístupňovať tajné údaje — rovnako ako pri každej závislosti tretej strany. Jej výstupy vstupujú do uvažovania vášho agenta, takže dôverovať im bez overenia predstavuje bezpečnostné riziko.
</details>

**7. Ktorá jediná zmena zvyčajne najviac ovplyvní náklady produkčného agenta a prečo?**

<details>
<summary>Odpoveď</summary>

Výber modelu primeranej veľkosti — použitie najmenšieho modelu, ktorý stále prejde vašou bránou vyhodnocovania. Náklady určujú najmä tokeny a menší model, ktorý spĺňa požiadavky na kvalitu, je takmer vždy lacnejší než väčší. Ukladanie do vyrovnávacej pamäte a smerovanie potom náklady ešte znižujú, no výber správneho základného modelu má najväčší priamy vplyv.
</details>

**8. Akú úlohu majú atribúty rozsahu, ako napríklad `customer.tier` a `routed.model` pri pozorovateľnosti?**

<details>
<summary>Odpoveď</summary>

Menia nespracované trasovania na otázky o podnikaní, na ktoré možno odpovedať. Bez atribútov máte pred sebou stenu rozsahov; s nimi sa môžete pýtať: „Smerujú sa podnikoví zákazníci príliš často k malému modelu?“ alebo „Ktorý model spracúva naše najpomalšie požiadavky?“ Atribúty vám umožňujú rozčleniť telemetriu podľa dimenzií, ktoré sú pre vašu prevádzku dôležité.
</details>

## Zadanie

Vezmite agenta zákazníckej podpory z laboratórnej úlohy a upravte ho pre konkrétny scenár: **agenta podpory pre fakturáciu predplatného v spoločnosti SaaS.**

Vaše riešenie by malo:

1. **Nahradiť nástroje** nástrojmi súvisiacimi s fakturáciou: `get_subscription_status`, `get_invoice`, a `issue_credit` (kredity nad $50 vyžadujú schválenie človekom).
2. **Pridať tri dokumenty RAG** o pravidlách vrátenia peňazí, fakturačnom cykle a pravidlách zrušenia predplatného spoločnosti.
3. **Rozšíriť množinu na vyhodnocovanie** na aspoň osem prípadov vrátane aspoň dvoch, ktoré *majú* spustiť cestu schválenia človekom, a potvrdiť, že vaša brána vyhodnocovania správne vyhodnotí úspech alebo neúspech.
4. **Pridať jeden prehľad nákladov**: po spustení desiatich zmiešaných požiadaviek cez agenta vypísať, koľko z nich spracoval malý model, koľko veľký model a koľko sa vybavilo z vyrovnávacej pamäte.

Napísať krátky odsek (v bunke Markdown) s vysvetlením, ktoré pravidlo smerovania medzi modelmi ste zvolili a ako by ste ho overili na skutočnej prevádzke. Neexistuje jediná správna odpoveď — hodnotí sa, či sú jednotlivé produkčné aspekty vzájomne zmysluplne prepojené.

## Zhrnutie

V tejto lekcii ste pomocou Microsoft Foundry posunuli agenta od prototypu do produkcie:

- Prechod do produkcie sa týka najmä **prevádzkovej kostry** okolo modelu — hosťovania, identity, stavu, spracovania zlyhaní, nákladov, kvality a dôvery.
- Naučili ste sa tri **vzory nasadenia** — hosťovanie klientom, Hosted Agents a Agent Workflows — a kedy sa ktorý z nich hodí.
- Prešli ste **životný cyklus agenta**, v ktorom offline **vyhodnocovanie slúži ako brána vydania** a online pozorovateľnosť vracia informácie o zlyhaniach do testovacej množiny.
- Použili ste **stratégie škálovania** — bezstavový návrh, smerovanie medzi modelmi, ukladanie do vyrovnávacej pamäte a obmedzenú súbežnosť — a prepojili ich s **optimalizáciou nákladov**.
- Zapojili ste **podnikové kontroly**: RBAC, schvaľovanie s účasťou človeka a bezpečnú integráciu MCP pre produkciu.
- Vytvorili ste **agenta zákazníckej podpory pripraveného na produkciu** ktorý spája všetky tieto aspekty v spustiteľnom kóde.

V ďalšej lekcii sa vydáte opačným smerom: namiesto škálovania agentov do cloudu ich presuniete *späť* na počítač jedného vývojára a spustíte ich úplne lokálne.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentácia Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prehľad služby Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Akcia AI Smoke Test pre GitHub</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pripravení na vydanie?

Spoznali ste prevádzkovú kostru produkčného agenta: vzory nasadenia, brány vyhodnocovania, pozorovateľnosť, kontrolu nákladov a podnikové ochranné prvky. Lekcie 17 a 18 pokračujú lokálnymi agentmi a zabezpečením agentov. Ak chcete samostatný, ucelený postup nasadenia do produkcie, ktorý tieto postupy spája v rámci jedného agenta, pozrite si:

**[Budovanie agentov AI od nuly až po produkciu](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je navrhnutý tak, aby ste ním postupovali krok za krokom na jednom príklade: agentovi **na zaškoľovanie vývojárov**. Prevedie tohto agenta celým životným cyklom:

- **Navrhnite**, a potom **vytvorte** pomocou Microsoft Agent Framework.
- **Vyhodnoťte** v Microsoft Foundry podľa rovnakej myšlienky brány vydania, akú ste použili v tejto lekcii.
- **Nasaďte** ako hosťovaného agenta a pripravte ho na produkciu: správa, pamäť, súbor nástrojov cez MCP a A2A.

Kurz prepája produkčné aspekty, ktorým ste sa venovali, prostredníctvom celého životného cyklu jedného agenta.

## Predchádzajúca lekcia

[Vytváranie agentov na ovládanie počítača (CUA)](../15-browser-use/README.md)

## Nasledujúca lekcia

[Vytváranie lokálnych agentov AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->