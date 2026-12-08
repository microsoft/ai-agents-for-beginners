# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

![Nasadzovanie škálovateľných agentov](../../../translated_images/sk/lesson-16-thumbnail.d78cace536bc5d50.webp)

Doteraz ste si v kurze vytvorili agentov, ktorí bežia na vašom notebooku, v poznámkovom bloku a sú riadení pomocou `az login` a niekoľkých premenných prostredia. Takto sa to treba naučiť. Takto však nemožno prevádzkovať agenta, od ktorého sú o tretej ráno závislé tisíce zákazníkov.

Táto lekcia sa zaoberá rozdielom medzi „funguje to na mojom počítači“ a „funguje to spoľahlivo a cenovo dostupne v produkcii“. Tento rozdiel preklenieme pomocou **Microsoft Foundry** a **Microsoft Foundry Agent Service**. Urobíme to tak, že vytvoríme skutočného agenta zákazníckej podpory, ktorý využíva nástroje, vyhľadávanie, pamäť, vyhodnocovanie a monitorovanie.

## Úvod

V tejto lekcii sa budeme venovať:

- Rozdielu medzi **prototypom agenta** a **nasadeným agentom** a dôvodom, prečo sa prechod týka najmä všetkého, čo model *obklopuje*.
- **Vzory nasadzovania** agentov: hosťovanie u klienta, hosťovanie v službe (Hosted Agents) a orchestrácia pracovných postupov.
- **Životnému cyklu agenta** v Microsoft Foundry — vytvorenie, verzovanie, nasadenie, vyhodnotenie, pozorovanie, vyradenie.
- **Stratégiám škálovania**: smerovanie modelov, ukladanie do vyrovnávacej pamäte, súbežnosť a bezstavový návrh.
- **Pozorovateľnosti** pomocou OpenTelemetry a sledovania vo Foundry.
- **Optimalizácii nákladov** prostredníctvom výberu modelu, smerovania a vyhodnocovacích brán.
- **Aspektom podnikového nasadenia**: správa, ľudské schvaľovanie a bezpečná prevádzka serverov MCP v produkcii.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vybrať správny vzor nasadenia pre konkrétne pracovné zaťaženie agenta.
- Nasadiť agenta do Microsoft Foundry Agent Service tak, aby mal spravované verzie, podliehal riadeniu a bolo možné ho pozorovať.
- Pridať do agenta sledovanie a nastaviť kanál vyhodnocovania, ktorý sa spustí pred každým vydaním.
- Použiť smerovanie modelov a ukladanie do vyrovnávacej pamäte na udržanie latencie a nákladov pod kontrolou aj pri veľkom rozsahu.
- Pridať bránu ľudského schválenia pre vysoko rizikové akcie a bezpečne integrovať server MCP.

## Požiadavky

Táto lekcia predpokladá, že ste absolvovali predchádzajúce lekcie a ovládate:

- Vytváranie agentov pomocou [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcia 14).
- [Používanie nástrojov](../04-tool-use/README.md) (lekcia 4) a [agentické RAG](../05-agentic-rag/README.md) (lekcia 5).
- [Pamäť agentov](../13-agent-memory/README.md) (lekcia 13) a [agentické protokoly / MCP](../11-agentic-protocols/README.md) (lekcia 11).
- [Pozorovateľnosť a vyhodnocovanie](../10-ai-agents-production/README.md) (lekcia 10) — táto lekcia na ne priamo nadväzuje.

Budete tiež potrebovať:

- **Predplatné Azure** a **projekt Microsoft Foundry** s nasadeným aspoň jedným chatovacím modelom.
- **Azure CLI** prihlásené do adresára projektu s rolou **Foundry User** v projekte. Postupujte podľa pokynov v časti [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíky uvedené v súbore [`requirements.txt`](../../../requirements.txt) v úložisku.

Na celý poznámkový blok stačí jedno nasadenie a údaje pravidiel uložené v pamäti. Ak chcete vyskúšať dve úrovne smerovania, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na skutočné názvy nasadení v tom istom projekte. Ak chcete použiť voliteľnú službu Azure AI Search, zadajte hodnoty pre `AZURE_SEARCH_SERVICE_ENDPOINT` aj kľúč iba na čítanie pre dotazy do `AZURE_SEARCH_API_KEY`. Existujúci index (`contoso-policies` alebo `AZURE_SEARCH_INDEX_NAME`) musí obsahovať vyhľadávateľný text pravidiel a vracať ho v poli `content`, ktoré možno načítať. Poznámkový blok sa na index iba dotazuje; nevytvára ho ani doň nevkladá údaje.

## Od prototypu k produkcii: čo sa skutočne mení

Prototyp agenta a produkčný agent majú rovnakú základnú slučku — uvažovanie, volanie nástrojov, odpovedanie. Mení sa všetko, čo túto slučku obklopuje. Model tvorí možno 20 % produkčného agenta; zvyšných 80 % predstavuje jeho prevádzkovú kostru.

| Oblasť | Prototyp | Produkcia |
| --- | --- | --- |
| **Hosťovanie** | Beží vo vašom poznámkovom bloku | Beží ako hosťovaná služba, má verzie a postupne sa nasadzuje |
| **Identita** | Váš token `az login` | Spravovaná identita s obmedzenými oprávneniami RBAC |
| **Stav** | V pamäti, po reštarte sa stratí | Ukladá sa externe (úložisko vlákien, služba pamäte) |
| **Zlyhanie** | Zobrazí sa vám trasovanie zásobníka | Opakovanie pokusov, náhradné riešenia, karanténny front, upozornenia |
| **Náklady** | „Je to pár centov“ | Sledujú sa pri každej požiadavke, smerujú sa, ukladajú do vyrovnávacej pamäte a rozpočtujú |
| **Kvalita** | Výstup posúdite od oka | Automaticky sa vyhodnocuje pred každým vydaním |
| **Dôveryhodnosť** | Schvaľujete každú akciu | Pravidlá + zapojenie človeka pri rizikových akciách |

Majte túto tabuľku na pamäti. Každá nasledujúca časť sa týka jedného z týchto riadkov.

## Vzory nasadzovania agentov

Budete používať tri vzory, často aj v kombinácii.

Pred výberom produkčného prostredia si pozrite [prehľad typov agentov od Microsoftu v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Ak vám stačí model, pokyny a nástroje, vyberte agenta s výzvou vo Foundry. Ak potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov, vyberte hosťovaného agenta. Agent s výzvou a prostredím Microsoft Copilot (vo verzii Preview) umožňuje spravované viacstupňové úlohy so súbormi, nástrojmi a schopnosťami, no Microsoft neodporúča používať túto verziu Preview pri produkčných pracovných zaťaženiach. Toto prostredie je voľbou pre agenta s výzvou, nie samostatným typom agenta.

### 1. Agenti hosťovaní u klienta

Objekt agenta sa nachádza vo vnútri procesu *vašej* aplikácie. Váš kód priamo volá poskytovateľa modelu; slučka uvažovania beží vo vašej službe. Takto fungovali všetky predchádzajúce lekcie.

- **Použite ho, keď** potrebujete mať úplnú kontrolu nad slučkou, používať vlastný middleware alebo vložiť agenta do existujúcej backendovej aplikácie.
- **Kompromis**: škálovanie, stav a odolnosť spravujete sami.

### 2. Hosťovaní agenti (Foundry Agent Service)

Zabaľte vlastný kód agenta a framework do kontajnera. Váš kód spravuje slučku uvažovania a orchestráciu; Foundry spúšťa kontajner a poskytuje koncový bod, identitu, škálovanie a pozorovateľnosť. To sa líši od agenta s výzvou, pri ktorom orchestráciu spravuje aj Foundry.

- **Použite ho, keď** potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov s hosťovaním spravovaným službou Foundry.
- **Kompromis**: aj keď Foundry spravuje hosťovanie, naďalej zodpovedáte za logiku agenta a jeho závislosti.

### 3. Pracovné postupy agentov

Viacerí agenti (a nástroje) sa skladajú do grafu s explicitným riadením toku — sekvenčnými krokmi, vetvením, uzlami ľudského schválenia a trvalými kontrolnými bodmi, na ktorých možno prácu pozastaviť a neskôr obnoviť. Ide o funkciu **Workflows** v Microsoft Agent Framework, použitú v rozsahu nasadzovania.

- **Použite ho, keď** jedna úloha zahŕňa niekoľko špecializovaných agentov alebo vyžaduje schvaľovací krok uprostred procesu.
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

Nasadenie agenta nie je jednorazové `push`. Je to cyklus a veľmi sa podobá cyklu vydávania softvéru, pretože presne tým aj je.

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

Kľúčová myšlienka prevzatá z [lekcie 10](../10-ai-agents-production/README.md): **offline vyhodnocovanie je brána, nie dodatočný krok.** Nová verzia agenta sa nevydá, ak nesplní vaše prahové hodnoty vyhodnotenia. Online pozorovateľnosť potom vracia zlyhania z reálneho sveta do vašej offline testovacej množiny. V tom spočíva celý cyklus.

## Stratégie škálovania

Škálovanie agenta sa líši od škálovania bezstavového webového rozhrania API, pretože každá požiadavka môže spustiť viacero nákladných volaní modelu a nástrojov. Väčšinu záťaže zvládnu štyri techniky.

**Bezstavové spracovanie požiadaviek.** Neukladajte do pamäte procesu stav jednotlivých používateľov. Konverzačné vlákna ukladajte do úložiska vlákien vo Foundry alebo do služby pamäte, aby každá inštancia mohla spracovať ľubovoľnú požiadavku. Vďaka tomu môžete škálovať horizontálne — pridať inštancie bez potreby pripnutých relácií.

**Smerovanie modelov.** Nie každá požiadavka potrebuje váš najvýkonnejší (a najdrahší) model. Jednoduché požiadavky — klasifikáciu zámeru či krátke faktické odpovede — smerujte na malý, rýchly model a veľký model si nechajte na skutočné uvažovanie. Môžete na to použiť **Model Router** vo Foundry alebo si sami vytvoriť jednoduchý klasifikátor. V laboratórnej úlohe si vytvoríte vlastnú verziu.

**Ukladanie odpovedí do vyrovnávacej pamäte.** Mnohé otázky na podporu sa takmer opakujú („ako si môžem obnoviť heslo?“). Odpovede na časté otázky ukladajte do vyrovnávacej pamäte a poskytujte ich bez volania modelu. Aj pomerne nízky podiel zásahov do vyrovnávacej pamäte výrazne znižuje náklady a latenciu.

**Súbežnosť a riadenie spätného tlaku.** Poskytovatelia modelov uplatňujú limity rýchlosti. Obmedzte súbežnosť, pri opakovaní pokusov používajte exponenciálne predlžovanie čakania a chyby zvládajte elegantne (zaradená odpoveď „už na tom pracujeme“ je lepšia než chyba 500).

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

Nemôžete prevádzkovať niečo, čo nevidíte. Ako sme uviedli v lekcii 10, Microsoft Agent Framework natívne vytvára trasovania **OpenTelemetry** — každé volanie modelu, vyvolanie nástroja a krok orchestrácie sa stáva úsekom. V produkcii tieto úseky exportujete do Microsoft Foundry (alebo ľubovoľného backendu kompatibilného s OTel), aby ste mohli:

- Sledovať jednu sťažnosť zákazníka od začiatku do konca cez každé volanie modelu a nástroja.
- Sledovať latenciu p50/p95 a náklady na požiadavku v čase.
- Dostávať upozornenia na prudký nárast chybovosti a anomálie nákladov skôr, než si ich všimnú vaši používatelia (alebo finančný tím).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribúty ako `customer.tier` a `routed.model` menia záplavu trasovaní na otázky, na ktoré možno odpovedať („smerujú sa podnikoví zákazníci príliš často na malý model?“).

## Optimalizácia nákladov

Náklady na produkčných agentov tvoria predovšetkým tokeny. Najdôležitejšie sú tri nástroje, zoradené podľa vplyvu:

1. **Vyberte správnu veľkosť modelu.** Malý model, ktorý prejde vašou vyhodnocovacou bránou, je takmer vždy lacnejší než veľký model, ktorý ňou tiež prejde. Pomocou vyhodnocovania *dokážte*, že malý model je dostatočný, namiesto toho, aby ste z opatrnosti automaticky siahli po najväčšom modeli.
2. **Smerujte podľa zložitosti.** Ako už bolo uvedené — za ceny veľkého modelu spracúvajte iba požiadavky, ktoré vyžadujú jeho schopnosť uvažovania.
3. **Intenzívne využívajte vyrovnávaciu pamäť.** Najlacnejšie volanie modelu je to, ktoré nikdy neuskutočníte.

Vyhodnocovacie brány a kontrola nákladov predstavujú tú istú disciplínu z dvoch uhlov pohľadu: vyhodnocovanie určuje *minimálnu úroveň kvality* a smerovanie s ukladaním do vyrovnávacej pamäte udržiavajú *náklady* čo najbližšie k tejto hranici.

## Aspekty podnikového nasadenia

**Správa.** Hosťovaní agenti preberajú od Foundry riadenie RBAC, bezpečnostné kontroly obsahu a protokolovanie auditov. Každému agentovi prideľte spravovanú identitu s minimálnymi potrebnými oprávneniami — prístup k databáze znalostí iba na čítanie, obmedzený prístup k rozhraniu API systému správy požiadaviek, nič navyše.

**Zapojenie človeka.** Niektoré akcie majú príliš vážne dôsledky na to, aby sa úplne automatizovali — vrátenie peňazí, odstránenie účtu, postúpenie právnemu tímu. Microsoft Agent Framework podporuje nástroje **vyžadujúce schválenie**: agent navrhne akciu, jej vykonávanie sa pozastaví, človek ju schváli alebo zamietne a pracovný postup pokračuje. Základný mechanizmus ste videli v [lekcii 6](../06-building-trustworthy-agents/README.md); tu ho nasadíte.

**MCP v produkcii.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používať externé nástroje prostredníctvom štandardného rozhrania. V produkcii považujte každý server MCP za nedôveryhodnú hranicu: pripnite verziu servera, spustite ho s obmedzenou identitou, overujte jeho výstupy a nikdy mu nesprístupňujte tajné údaje. Server MCP je závislosť a závislosti treba aktualizovať, auditovať a obmedzovať ich počet požiadaviek.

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

Tieto tri diagramy — vývoj, nasadenie a beh — zobrazujú toho istého agenta v troch etapách jeho životného cyklu. Nasledujúca laboratórna úloha vás prevedie jeho vytvorením.

## Praktická laboratórna úloha: agent zákazníckej podpory pripravený na produkciu

Otvorte [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a prejdite si ho celý. Zostavíte **agenta zákazníckej podpory Contoso**, ktorý zahŕňa všetky dôležité produkčné prvky:

1. **Volanie nástrojov** — vyhľadanie stavu objednávky a otvorenie požiadaviek na podporu.
2. **RAG** — odpovedanie na otázky o pravidlách z databázy znalostí (Azure AI Search s náhradným riešením v pamäti, vďaka ktorému možno spustiť poznámkový blok aj bez prostriedku Search).
3. **Pamäť** — zapamätanie zákazníka medzi jednotlivými ťahmi konverzácie.
4. **Smerovanie modelov** — klasifikátor zložitosti smeruje každú požiadavku na malý alebo veľký model.
5. **Ukladanie odpovedí do vyrovnávacej pamäte** — opakované otázky sa obslúžia z vyrovnávacej pamäte.
6. **Ľudské schválenie** — vrátenie peňazí nad stanovenú hranicu sa pozastaví, kým ho neschváli človek.
7. **Kanál vyhodnocovania** — malá offline testovacia množina ohodnotí agenta a slúži ako brána pre vydanie.
8. **Pozorovateľnosť** — trasovanie OpenTelemetry pri každej požiadavke.

### Postup

Poznámkový blok je usporiadaný tak, aby každá produkčná téma tvorila samostatnú, spustiteľnú časť. Jeho jadrom je obsluha požiadaviek so smerovaním a ukladaním do vyrovnávacej pamäte:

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

Vyhodnocovacia brána, ktorá chráni vydanie, vyzerá takto:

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

Prečítajte si každý riadok — v poznámkovom bloku sú základné prvky zámerne jednoduché, takže sa nič neskrýva za volaním frameworku.

## Overenie nasadeného agenta pomocou dymových testov

Vyhodnocovacia brána uvedená vyššie testuje agenta *offline*. Po nasadení agenta ako hosťovaného agenta potrebujete ešte jednu, ešte lacnejšiu kontrolu: **odpovedá nasadený koncový bod naozaj?**

Úspešné nasadenie iba dokazuje, že riadiaca rovina prijala definíciu — nedokazuje, že agent odpovedá. Chýbajúca závislosť, nesprávne smerovanie modelu alebo expirované pripojenie môžu viesť k tomu, že nasadenie bude označené zelenou farbou, ale nevráti nič. **Test dymu** to odhalí v priebehu niekoľkých sekúnd pri každom nasadení bez nákladov na úplné vyhodnotenie.

Tento repozitár obsahuje pripravený kanál testovania dymu založený na akcii GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalóg** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje výzvy a tvrdenia na overenie agenta podpory Contoso (odpovede na otázky o zásadách podložené zdrojmi, vyhľadanie objednávky, udržiavanie témy a kontinuita viacotáčkového vlákna). Katalógy pre agentov z ďalších lekcií sa nachádzajú vedľa neho — pozrite si [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) sa prihlasuje pomocou Azure OIDC a odosiela požiadavku POST s každou výzvou na koncový bod Responses agenta; pri nesplnení ktoréhokoľvek tvrdenia úlohu označí ako neúspešnú.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spustite ho na karte **Actions**, keď bude váš agent nasadený, a zadajte koncový bod projektu Foundry a názov agenta. Federovaná identita volá koncový bod bez úpravy agenta: priraďte jej rolu **Foundry Agent Consumer** pre agenta alebo pre projekt, ak chcete testovať viacerých agentov. Predstavte si jednotlivé vrstvy ako pyramídu: testy dymu (je agent dostupný a odpovedá?) sa spúšťajú pri každom nasadení, offline vyhodnotenie (je dostatočne kvalitný na vydanie?) sa spúšťa pred povýšením a online vyhodnotenie (ako sa mu darí v praxi?) prebieha nepretržite.

## Overenie znalostí

Pred prechodom k zadaniu si otestujte svoje porozumenie.

**1. Akú približnú časť produkčného agenta tvorí „model“ a čo tvorí zvyšok?**

<details>
<summary>Odpoveď</summary>

Model tvorí menšiu časť systému — často sa uvádza približne 20 %. Zvyšok predstavuje prevádzková kostra: hosťovanie a správa verzií, identita a RBAC, externe uložený stav, spracovanie zlyhaní, sledovanie nákladov, vyhodnocovanie a ovládacie prvky s účasťou človeka. Prechod do produkcie spočíva prevažne vo vybudovaní všetkého *okolo* cyklu uvažovania.
</details>

**2. Kedy by ste zvolili hosťovaného agenta namiesto agenta hosťovaného klientom?**

<details>
<summary>Odpoveď</summary>

Hosťovaného agenta zvoľte vtedy, keď si chcete ponechať vlastný framework a cyklus uvažovania, zatiaľ čo Foundry spravuje hosťovanie kontajnerov, koncový bod, škálovanie, identitu a observabilitu. Svoj kód a závislosti stále spravujete vy. Agenta hosťovaného klientom zvoľte vtedy, keď tento kód musí zostať vo vlastnom procese aplikácie; promptového agenta zvoľte vtedy, keď chcete, aby Foundry prevzalo aj orchestráciu.
</details>

**3. Prečo musí byť škálovateľný agent bezstavový vo vlastnej pamäti procesu?**

<details>
<summary>Odpoveď</summary>

Aby každá inštancia mohla spracovať ľubovoľnú požiadavku, čo umožňuje horizontálne škálovanie bez pripnutých relácií. Stav konverzácie jednotlivých používateľov sa ukladá externe, napríklad do úložiska vlákien alebo služby pamäte. Ak by sa stav nachádzal v pamäti procesu, pri reštarte by ste oň prišli a záťaž by ste nemohli voľne rozdeľovať.
</details>

**4. Aký problém rieši smerovanie modelov a ako súvisí s vyhodnocovaním?**

<details>
<summary>Odpoveď</summary>

Smerovanie odosiela jednoduché požiadavky menšiemu, lacnejšiemu a rýchlejšiemu modelu a veľký model vyhradzuje na skutočné uvažovanie, čím reguluje latenciu aj náklady. Súvisí s vyhodnocovaním, pretože práve vyhodnotenie *dokazuje*, že malý model je dostatočne dobrý pre určitú triedu požiadaviek — smerovanie bez vyhodnotenia je iba hádanie.
</details>

**5. Čo je „brána vyhodnotenia“ a kde sa nachádza v životnom cykle?**

<details>
<summary>Odpoveď</summary>

Brána vyhodnotenia spustí offline testovaciu množinu na novej verzii agenta a zablokuje nasadenie, ak miera úspešnosti neprekročí stanovený prah. V životnom cykle sa nachádza medzi krokmi „vytvorenie verzie“ a „nasadenie“ a robí z kvality podmienku vydania namiesto niečoho, čo kontrolujete až po vydaní.
</details>

**6. Prečo by sa mal server MCP v produkcii považovať za nedôveryhodnú hranicu?**

<details>
<summary>Odpoveď</summary>

Pretože ide o externú závislosť, ktorú agent volá. Mali by ste pripnúť jej verziu, spúšťať ju s identitou obmedzenou na konkrétny rozsah, overovať jej výstupy, obmedziť jej frekvenciu požiadaviek a nikdy jej nesprístupňovať tajné údaje — rovnako ako pri každej závislosti tretej strany. Jej výstupy vstupujú do uvažovania agenta, takže dôverovať im bez overenia predstavuje bezpečnostné riziko.
</details>

**7. Ktorá jediná zmena má zvyčajne najväčší vplyv na náklady produkčného agenta a prečo?**

<details>
<summary>Odpoveď</summary>

Výber správnej veľkosti modelu — používanie najmenšieho modelu, ktorý stále prejde vašou bránou vyhodnotenia. Nákladom dominujú tokeny a menší model, ktorý spĺňa požadovanú úroveň kvality, je takmer vždy lacnejší než väčší. Ukladanie do vyrovnávacej pamäte a smerovanie potom náklady ďalej znižujú, ale výber správneho základného modelu má najväčší prvotný vplyv.
</details>

**8. Akú úlohu majú atribúty rozsahu, ako sú `customer.tier` a `routed.model`, v observabilite?**

<details>
<summary>Odpoveď</summary>

Premieňajú surové trasovania na otázky o podnikaní, na ktoré možno odpovedať. Bez atribútov máte stenu rozsahov; s nimi sa môžete pýtať: „Sú zákazníci z veľkých podnikov príliš často smerovaní na malý model?“ alebo „Ktorý model spracúva naše najpomalšie požiadavky?“ Atribúty umožňujú rozčleniť telemetriu podľa dimenzií dôležitých pre vašu prevádzku.
</details>

## Zadanie

Vezmite agenta zákazníckej podpory z laboratórneho cvičenia a upravte ho pre konkrétny scenár: **agenta podpory predplatného a fakturácie pre spoločnosť SaaS.**

Vaše odovzdané riešenie má:

1. **Nahradiť nástroje** nástrojmi relevantnými pre fakturáciu: `get_subscription_status`, `get_invoice` a `issue_credit` (kredity nad 50 $ vyžadujú schválenie človekom).
2. **Pridať tri dokumenty RAG** týkajúce sa pravidiel vrátenia peňazí spoločnosti, fakturačného cyklu a pravidiel zrušenia.
3. **Rozšíriť množinu na vyhodnocovanie** aspoň na osem prípadov vrátane najmenej dvoch, ktoré *majú* spustiť proces schvaľovania človekom, a potvrdiť, že brána vyhodnotenia správne test úspešne absolvuje alebo zlyhá.
4. **Pridať jednu správu o nákladoch**: po spustení desiatich rôznorodých požiadaviek cez agenta vypísať, koľko z nich smerovalo na malý model, koľko na veľký model a koľko bolo obslúžených z vyrovnávacej pamäte.

Napíšte krátky odsek (v bunke Markdownu), v ktorom vysvetlíte, aké pravidlo smerovania modelov ste zvolili a ako by ste ho overili pomocou skutočnej prevádzky. Neexistuje jediná správna odpoveď — hodnotí sa, či ste jednotlivé produkčné požiadavky prepojili do zmysluplného celku.

## Zhrnutie

V tejto lekcii ste pomocou Microsoft Foundry previedli agenta z prototypu do produkcie:

- Prechod do produkcie sa týka najmä **prevádzkovej kostry** okolo modelu — hosťovania, identity, stavu, spracovania zlyhaní, nákladov, kvality a dôvery.
- Spoznali ste tri **vzory nasadenia** — hosťovanie klientom, Hosted Agents a Agent Workflows — a zistili ste, kedy sa ktorý hodí.
- Prešli ste si **životný cyklus agenta**, v ktorom offline **vyhodnocovanie slúži ako brána vydania** a online observabilita vracia informácie o zlyhaniach do testovacej množiny.
- Použili ste **stratégie škálovania** — bezstavový návrh, smerovanie modelov, ukladanie do vyrovnávacej pamäte a obmedzenú súbežnosť — a prepojili ich s **optimalizáciou nákladov**.
- Zaviedli ste **podnikové riadiace prvky**: RBAC, schvaľovanie s účasťou človeka a bezpečnú integráciu MCP pre produkciu.
- Vytvorili ste **agenta zákazníckej podpory pripraveného na produkciu**, ktorý spája všetky tieto požiadavky v spustiteľnom kóde.

Nasledujúca lekcia sa vydá opačným smerom: namiesto škálovania agentov do cloudu ich presuniete *nadol* na jediný vývojársky počítač a budete ich spúšťať úplne lokálne.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentácia Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prehľad služby Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Akcia AI Smoke Test pre GitHub</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Predchádzajúca lekcia

[Vytváranie agentov na ovládanie počítača (CUA)](../15-browser-use/README.md)

## Nasledujúca lekcia

[Vytváranie lokálnych agentov AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->