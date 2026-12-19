# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

![Nasadzovanie škálovateľných agentov](../../../translated_images/sk/lesson-16-thumbnail.d78cace536bc5d50.webp)

Doteraz ste v kurze vytvárali agentov, ktorí bežia na vašom notebooku, v notebooku, riadených pomocou `az login` a niekoľkých premenných prostredia. To je presne správny spôsob učenia. Nie je to však správny spôsob prevádzky agenta, od ktorého závisia tisíce zákazníkov o tretej ráno.

Táto lekcia sa zaoberá rozdielom medzi „funguje to na mojom počítači“ a „funguje to spoľahlivo a cenovo dostupne v produkcii“. Túto medzeru preklenieme pomocou **Microsoft Foundry** a **Microsoft Foundry Agent Service**, a urobíme to vytvorením skutočného agenta zákazníckej podpory, ktorý využíva nástroje, vyhľadávanie, pamäť, vyhodnocovanie a monitorovanie.

## Úvod

V tejto lekcii sa budeme venovať:

- rozdielu medzi **prototypovým agentom** a **nasadeným agentom**, a dôvodu, prečo sa prechod týka najmä všetkého *okolo* modelu.
- **Vzory nasadzovania** agentov: hosťované u klienta, hosťované ako služba (hosťovaní agenti), a orchestrácia pracovných postupov.
- životnému cyklu **agenta** v Microsoft Foundry — vytvorenie, verzovanie, nasadenie, vyhodnotenie, pozorovanie, vyradenie.
- **Stratégie škálovania**: smerovanie modelov, ukladanie do vyrovnávacej pamäte, súbežnosť a bezstavový návrh.
- **Pozorovateľnosť** pomocou OpenTelemetry a sledovania vo Foundry.
- **Optimalizácia nákladov** výberom modelu, smerovaním a bránami vyhodnocovania.
- **Aspekty podnikového nasadenia**: správa, schvaľovanie človekom a bezpečná prevádzka serverov MCP v produkcii.

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť:

- Vybrať správny vzor nasadenia pre danú záťaž agenta.
- Nasadiť agenta do Microsoft Foundry Agent Service tak, aby bol verzovaný, spravovaný a pozorovateľný.
- Pridať agentovi trasovanie a nastaviť kanál vyhodnocovania, ktorý sa spúšťa pred každým vydaním.
- Používať smerovanie modelov a ukladanie do vyrovnávacej pamäte na udržanie latencie a nákladov pod kontrolou pri škálovaní.
- Pridať schvaľovaciu bránu človekom pre rizikové akcie a bezpečne integrovať server MCP do produkčného prostredia.

## Predpoklady

Táto lekcia predpokladá, že ste dokončili predchádzajúce lekcie a ovládate:

- vytváranie agentov pomocou [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcia 14).
- [používanie nástrojov](../04-tool-use/README.md) (Lekcia 4) a [agentické RAG](../05-agentic-rag/README.md) (Lekcia 5).
- [pamäť agentov](../13-agent-memory/README.md) (Lekcia 13) a [agentické protokoly / MCP](../11-agentic-protocols/README.md) (Lekcia 11).
- [pozorovateľnosť a vyhodnocovanie](../10-ai-agents-production/README.md) (Lekcia 10) — táto lekcia na nej priamo nadväzuje.

Budete tiež potrebovať:

- predplatné **Azure** a projekt **Microsoft Foundry** s aspoň jedným nasadeným chatovacím modelom.
- Rozhranie **Azure CLI** prihlásené do adresára projektu a s rolou **Foundry User** v projekte. Postupujte podľa pokynov na [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ a balíky z úložiska [`requirements.txt`](../../../requirements.txt).

Na celý notebook stačí jedno nasadenie a údaje pravidiel v pamäti. Ak chcete vyskúšať dve úrovne smerovania, nastavte `AZURE_AI_SMALL_MODEL` a `AZURE_AI_LARGE_MODEL` na skutočné názvy nasadení v tom istom projekte, napríklad `gpt-6-luna` pre menšiu úroveň a `gpt-5-mini` pre väčšiu úroveň. Pred výberom si pozrite [harmonogram vyradenia modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Ak chcete použiť Azure AI Search, zadajte obe hodnoty: `AZURE_SEARCH_SERVICE_ENDPOINT` a kľúč na čítanie dotazov v `AZURE_SEARCH_API_KEY`. Existujúci index (`contoso-policies`alebo `AZURE_SEARCH_INDEX_NAME`) musí obsahovať vyhľadávateľný text pravidiel a vrátiť ho v poli `content` . Notebook posiela dotazy do indexu; nevytvára ho ani doň nepridáva údaje.

## Od prototypu k produkcii: čo sa v skutočnosti mení

Prototypový agent a produkčný agent zdieľajú rovnakú základnú slučku — uvažovať, volať nástroje, odpovedať. Mení sa všetko, čo túto slučku obklopuje. Model tvorí možno 20 % produkčného agenta; zvyšných 80 % predstavuje jeho prevádzková kostra.

| Oblasť | Prototyp | Produkcia |
| --- | --- | --- |
| **Hosťovanie** | Beží vo vašom notebooku | Beží ako hosťovaná služba, je verzovaný a postupne nasadzovaný |
| **Identita** | Váš `az login` token | Spravovaná identita s obmedzenými oprávneniami RBAC |
| **Stav** | V pamäti, po reštarte sa stratí | Ukladá sa externe (úložisko vlákien, služba pamäte) |
| **Zlyhanie** | Vidíte trasovanie zásobníka | Opakovania, záložné možnosti, fronta nedoručených správ, upozornenia |
| **Náklady** | „Je to len pár centov“ | Sledujú sa pri každej požiadavke, smerujú sa, ukladajú do vyrovnávacej pamäte a rozpočtujú |
| **Kvalita** | Výstup kontrolujete od oka | Automaticky sa vyhodnocuje pred každým vydaním |
| **Dôvera** | Schvaľujete každú akciu | Pravidlá + človek v slučke pri rizikových akciách |

Majte túto tabuľku na pamäti. Každá z nasledujúcich častí zodpovedá jednému z týchto riadkov.

## Vzory nasadzovania agentov

Budete používať tri vzory, často aj v kombinácii.

Pred výberom produkčného prostredia porovnajte [prehľad typov agentov Microsoft v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vyberte agenta promptu vo Foundry, keď stačí model, pokyny a nástroje, alebo hosťovaného agenta, ak potrebujete vlastný framework, stav, middleware či orchestráciu viacerých agentov. Agent promptu s prostredím Microsoft Copilot (vo verzii Preview) umožňuje spravované viacstupňové operácie so súbormi, nástrojmi a zručnosťami, ale Microsoft túto verziu Preview neodporúča pre produkčné úlohy. Toto prostredie je voľbou runtime pre agenta promptu, nie samostatným typom agenta.

### 1. Agenti hostovaní klientom

Objekt agenta sa nachádza vo vnútri *vašej* aplikácie. Váš kód priamo volá poskytovateľa modelu; slučka uvažovania beží vo vašej službe. Takto fungovali všetky predchádzajúce lekcie.

- **Použite ho, keď** potrebujete úplnú kontrolu nad slučkou, vlastný middleware alebo vkladáte agenta do existujúceho backendu.
- **Nevýhoda**: škálovanie, stav a odolnosť spravujete sami.

### 2. Hosťovaní agenti (Foundry Agent Service)

Zabaľte vlastný kód agenta a framework do kontajnera. Váš kód riadi slučku uvažovania a orchestráciu; Foundry spúšťa kontajner a poskytuje koncový bod, identitu, škálovanie a pozorovateľnosť. To sa líši od agenta promptu, pri ktorom orchestráciu riadi aj Foundry.

- **Použite ho, keď** potrebujete vlastný framework, stav, middleware alebo orchestráciu viacerých agentov s hosťovaním spravovaným službou Foundry.
- **Nevýhoda**: stále udržiavate logiku agenta a jeho závislosti, hoci Foundry spravuje hosťovanie.

### 3. Pracovné postupy agentov

Viacerí agenti (a nástroje) sa skladajú do grafu s explicitným riadením toku — sekvenčnými krokmi, vetvením, uzlami schvaľovania človekom a trvalými kontrolnými bodmi, ktoré možno pozastaviť a obnoviť. Ide o funkciu **Workflows** v Microsoft Agent Framework, využitú pri nasadzovaní vo veľkom rozsahu.

- **Použite ich, keď** jedna úloha zahŕňa viacero špecializovaných agentov alebo vyžaduje schvaľovací krok uprostred procesu.
- **Nevýhoda**: viac pohyblivých častí; vyžaduje pozorovateľnosť na úrovni orchestrácie.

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

Nasadenie agenta nie je jednorazová `push`. Je to cyklus a veľmi sa podobá cyklu vydávania softvéru, pretože presne tým aj je.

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

Kľúčová myšlienka prevzatá z [lekcie 10](../10-ai-agents-production/README.md): **offline vyhodnocovanie je kontrolná brána, nie dodatočná úvaha.** Nová verzia agenta sa nevydá, kým nesplní vaše prahové hodnoty vyhodnocovania. Online pozorovateľnosť potom prenáša zlyhania z reálneho sveta späť do vašej offline testovacej sady. Taký je celý cyklus.

## Stratégie škálovania

Škálovanie agenta sa líši od škálovania bezstavového webového rozhrania API, pretože každá požiadavka môže spustiť viacero nákladných volaní modelov a nástrojov. Väčšinu záťaže zvládnu štyri techniky.

**Bezstavové spracovanie požiadaviek.** Neuchovávajte vo svojej pamäti stav jednotlivých používateľov. Konverzačné vlákna ukladajte do úložiska vlákien Foundry alebo do služby pamäte, aby mohla ľubovoľná inštancia spracovať ľubovoľnú požiadavku. Vďaka tomu môžete škálovať horizontálne — pridávať inštancie bez potreby pripnutých relácií.

**Smerovanie modelov.** Nie každá požiadavka potrebuje váš najvýkonnejší (a najdrahší) model. Jednoduché požiadavky — klasifikáciu zámeru či krátke faktické odpovede — smerujte na malý, rýchly model a veľký model si nechajte na skutočné uvažovanie. Funkcia **Model Router** to môže urobiť za vás, prípadne si môžete vytvoriť jednoduchý klasifikátor. Verziu vytvorenú svojpomocne si zostavíte v praktickej úlohe.

**Ukladanie odpovedí do vyrovnávacej pamäte.** Mnohé otázky zákazníkov sú takmer totožné („Ako si môžem obnoviť heslo?“). Odpovede na bežné otázky ukladajte do vyrovnávacej pamäte a poskytujte ich bez volania modelu. Aj pomerne nízka miera zásahov z vyrovnávacej pamäte výrazne znižuje náklady a latenciu.

**Súbežnosť a spätný tlak.** Poskytovatelia modelov majú obmedzenia miery požiadaviek. Obmedzte súbežnosť, používajte opakovania s exponenciálnym oneskorením a pri zlyhaní reagujte elegantne (správa „zaradili sme to do frontu“ je lepšia než chyba 500).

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

Nemôžete prevádzkovať niečo, čo nevidíte. Ako bolo uvedené v lekcii 10, Microsoft Agent Framework natívne generuje **OpenTelemetry** trasovania — každé volanie modelu, vyvolanie nástroja a krok orchestrácie sa zmení na rozsah. V produkcii tieto rozsahy exportujete do Microsoft Foundry (alebo ľubovoľného backendu kompatibilného s OTel) aby ste mohli:

- Sledovať jednu sťažnosť zákazníka od začiatku do konca naprieč všetkými volaniami modelov a nástrojov.
- Sledovať latenciu p50/a p95, ako aj náklady na požiadavku v čase.
- Upozorniť na prudký nárast miery chýb a anomálie nákladov skôr, než si ich (všimnú používatelia) alebo finančný tím.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atribúty ako `customer.tier` a `routed.model` menia záplavu trasovaní na otázky, na ktoré možno odpovedať („Smerujú sa podnikové požiadavky príliš často na malý model?“).

## Optimalizácia nákladov

V produkčných agentoch tvoria najväčšiu časť nákladov tokeny. Tri hlavné páky zoradené podľa vplyvu:

1. **Vyberte model primeranej veľkosti.** Malý model, ktorý prejde vašou hodnotiacou bránou, je takmer vždy lacnejší než veľký model, ktorý tiež prejde. Pomocou vyhodnocovania *dokážte* že malý model je dostatočný, namiesto toho, aby ste z opatrnosti automaticky siahli po najväčšom modeli.
2. **Smerujte podľa zložitosti.** Ako už bolo uvedené — ceny veľkého modelu plaťte len za požiadavky, ktoré vyžadujú jeho schopnosti uvažovania.
3. **Intenzívne využívajte vyrovnávaciu pamäť.** Najlacnejšie volanie modelu je také, ktoré vôbec nemusíte vykonať.

Hodnotiace brány a kontrola nákladov sú tá istá disciplína vnímaná z dvoch uhlov: vyhodnocovanie určuje *minimálnu úroveň kvality*, smerovanie a ukladanie do vyrovnávacej pamäte udržiavajú vaše *náklady* čo najbližšie k tejto hranici.

## Aspekty podnikového nasadenia

**Správa.** Hosťovaní agenti dedia nastavenia RBAC, bezpečnostné pravidlá obsahu a protokolovanie auditu služby Foundry. Každému agentovi priraďte spravovanú identitu s minimálnymi potrebnými oprávneniami — prístup iba na čítanie ku znalostnej báze, obmedzený prístup k rozhraniu API na správu tiketov a nič navyše.

**Človek v slučke.** Niektoré akcie sú príliš závažné na to, aby sa úplne automatizovali — vydanie refundácie, odstránenie účtu, eskalácia právnemu tímu. Microsoft Agent Framework podporuje nástroje **vyžadujúce schválenie** : agent navrhne akciu, jej vykonávanie sa pozastaví, človek ju schváli alebo zamietne a pracovný postup pokračuje. S týmto základným prvkom ste sa stretli v [lekcii 6](../06-building-trustworthy-agents/README.md); tu ho nasadíte.

**MCP v produkcii.** [MCP](../11-agentic-protocols/README.md) umožňuje agentovi používať externé nástroje cez štandardné rozhranie. V produkcii považujte každý server MCP za nedôveryhodnú hranicu: pripnite verziu servera, spúšťajte ho s obmedzenou identitou, overujte jeho výstupy a nikdy mu nesprístupňujte tajné údaje. Server MCP je závislosť a závislosti sa aktualizujú bezpečnostnými opravami, auditujú a obmedzuje sa ich miera požiadaviek.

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

Tieto tri diagramy — vývoj, nasadenie, runtime — znázorňujú toho istého agenta v troch etapách jeho životného cyklu. Nasledujúca praktická úloha vás prevedie jeho vytvorením.

## Praktická úloha: Agent zákazníckej podpory pripravený na produkciu

Otvorte [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) a prejdite si ho od začiatku do konca. Zostavíte **agenta zákazníckej podpory Contoso** so zapojením všetkých produkčných požiadaviek:

1. **Volanie nástrojov** — zistenie stavu objednávky a vytvorenie tiketov podpory.
2. **RAG** — odpovede na otázky o pravidlách zo znalostnej bázy (Azure AI Search, so záložným riešením využívajúcim pamäť, aby notebook fungoval aj bez prostriedku Search).
3. **Pamäť** — zapamätanie zákazníka počas viacerých kôl konverzácie.
4. **Smerovanie modelov** — klasifikátor zložitosti smeruje každú požiadavku na malý alebo veľký model.
5. **Ukladanie odpovedí do vyrovnávacej pamäte** — opakované otázky sa obslúžia z vyrovnávacej pamäte.
6. **Schválenie človekom** — každá refundácia sa pozastaví a čaká na rozhodnutie; refundácie nad stanovený limit musí schváliť človek.
7. **Kanál vyhodnocovania** — malá offline testovacia sada ohodnotí agenta a slúži ako brána pred vydaním.
8. **Pozorovateľnosť** — trasovanie OpenTelemetry pri každej požiadavke.

### Postup

Notebook je usporiadaný tak, aby každá produkčná požiadavka tvorila samostatnú spustiteľnú časť. Jeho jadrom je obslužná rutina požiadaviek, ktorá kombinuje smerovanie a ukladanie do vyrovnávacej pamäte:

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

Hodnotiaca brána, ktorá chráni vydanie, vyzerá takto:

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

Prečítajte si každý riadok — základné prvky sú v notebooku zámerne jednoduché, aby nič nezostalo skryté za volaním frameworku.

## Overenie nasadeného agenta pomocou dymových testov

Vyššie uvedená evaluačná brána spúšťa *offline* voči objektu agenta. Keď je agent nasadený ako Hosted Agent, potrebujete ešte jednu, ešte lacnejšiu kontrolu: **či nasadený koncový bod skutočne odpovedá?**

Úspešné nasadenie dokazuje iba to, že riadiaca rovina prijala definíciu — nedokazuje, že agent odpovedá. Chýbajúca závislosť, nesprávne smerovanie modelu alebo vypršané pripojenie môžu spôsobiť, že nasadenie bude označené ako úspešné, ale nebude nič vracať. **dymový test** to odhalí v priebehu niekoľkých sekúnd pri každom nasadení a bez nákladov na úplné vyhodnotenie.

Toto úložisko obsahuje pripravenú pipeline dymových testov postavenú na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalóg** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) obsahuje prompty a asercie pre agenta podpory spoločnosti Contoso (odpovede na otázky o zásadách podložené zdrojmi, vyhľadanie objednávky, udržiavanie témy a kontinuitu viacťahového vlákna). Katalógy pre agentov v ostatných lekciách sú uložené vedľa neho — pozrite si [`tests/README.md`](../tests/README.md).
- **Pracovný postup** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) sa prihlasuje pomocou Azure OIDC a odosiela každý prompt cez POST na koncový bod Responses agenta; úloha zlyhá, ak niektorá asercia neprejde.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Spustite ho na karte **Actions** po nasadení agenta a zadajte koncový bod projektu Foundry a názov agenta. Federovaná identita volá koncový bod bez úprav agenta: priraďte jej rolu **Foundry Agent Consumer** agentovi alebo projektu, ak chcete testovať viacerých agentov. Predstavte si jednotlivé vrstvy ako pyramídu: dymové testy (je agent dostupný a odpovedá?) sa spúšťajú pri každom nasadení, offline vyhodnotenie (je dosť dobré na nasadenie?) sa spúšťa pred povýšením verzie a online vyhodnotenie (ako sa mu darí v praxi?) prebieha nepretržite.

## Overenie znalostí

Pred prechodom k zadaniu si overte, čo ste sa naučili.

**1. Približne akú časť produkčného agenta tvorí „model“ a čo tvorí zvyšok?**

<details>
<summary>Odpoveď</summary>

Model tvorí iba menšiu časť systému — často sa uvádza približne 20 %. Zvyšok predstavuje prevádzková kostra: hosting a správa verzií, identita a RBAC, externé úložisko stavu, spracovanie zlyhaní, sledovanie nákladov, vyhodnocovanie a mechanizmy s účasťou človeka. Prechod do produkcie spočíva najmä vo vybudovaní všetkého *okolo* cyklu uvažovania.
</details>

**2. Kedy by ste si vybrali Hosted Agent namiesto agenta hostovaného klientom?**

<details>
<summary>Odpoveď</summary>

Hosted Agent si vyberte, keď chcete zachovať vlastný framework a cyklus uvažovania, zatiaľ čo Foundry spravuje hosting kontajnera, koncový bod, škálovanie, identitu a observabilitu. Svoj kód a závislosti naďalej spravujete vy. Agenta hostovaného klientom zvoľte, keď tento kód musí zostať v procese vašej vlastnej aplikácie; promptového agenta zvoľte, keď chcete, aby Foundry spravovalo aj orchestráciu.
</details>

**3. Prečo musí byť škálovateľný agent bezstavový z hľadiska pamäte vlastného procesu?**

<details>
<summary>Odpoveď</summary>

Aby každá inštancia mohla spracovať ľubovoľnú požiadavku, čo umožňuje horizontálne škálovanie bez pripútania relácií ku konkrétnej inštancii. Stav konverzácie jednotlivých používateľov sa ukladá externe do úložiska vlákien alebo pamäťovej služby. Ak by sa stav nachádzal v pamäti procesu, pri reštarte by ste oň prišli a nemohli by ste voľne rozdeľovať záťaž.
</details>

**4. Aký problém rieši smerovanie modelov a ako súvisí s vyhodnocovaním?**

<details>
<summary>Odpoveď</summary>

Smerovanie odosiela jednoduché požiadavky malému, lacnému a rýchlemu modelu a veľký model vyhradzuje na skutočné uvažovanie, čím riadi latenciu aj náklady. Súvisí s vyhodnocovaním, pretože práve vyhodnocovanie *dokazuje* že malý model je dostatočne dobrý pre určitú triedu požiadaviek — smerovanie bez vyhodnocovania je iba hádanie.
</details>

**5. Čo je „evaluačná brána“ a kde sa nachádza v životnom cykle?**

<details>
<summary>Odpoveď</summary>

Evaluačná brána spúšťa offline testovaciu množinu voči novej verzii agenta a blokuje nasadenie, ak miera úspešnosti nedosiahne stanovený prah. V životnom cykle sa nachádza medzi krokmi „verzia“ a „nasadenie“, takže kvalita je podmienkou vydania namiesto niečoho, čo kontrolujete až po nasadení.
</details>

**6. Prečo by sa mal server MCP v produkcii považovať za nedôveryhodnú hranicu?**

<details>
<summary>Odpoveď</summary>

Pretože ide o externú závislosť, ktorú váš agent volá. Mali by ste pripnúť jej verziu, spúšťať ju s obmedzenou identitou, overovať jej výstupy, obmedzovať jej počet požiadaviek a nikdy jej nesprístupňovať tajomstvá — uplatňujte rovnaké zásady ako pri akejkoľvek závislosti od tretej strany. Jej výstupy vstupujú do uvažovania agenta, preto je dôvera bez overenia bezpečnostným rizikom.
</details>

**7. Ktorá jediná zmena má zvyčajne najväčší vplyv na náklady produkčného agenta a prečo?**

<details>
<summary>Odpoveď</summary>

Výber modelu primeranej veľkosti — použitie najmenšieho modelu, ktorý stále prejde evaluačnou bránou. Náklady určujú najmä tokeny a menší model, ktorý spĺňa požadovanú úroveň kvality, je takmer vždy lacnejší než väčší. Ukladanie do vyrovnávacej pamäte a smerovanie potom náklady ďalej znižujú, no výber správneho základného modelu má najväčší prvotný účinok.
</details>

**8. Akú úlohu zohrávajú atribúty rozsahu, napríklad `customer.tier` a `routed.model` pri observabilite?**

<details>
<summary>Odpoveď</summary>

Menia nespracované trasovania na otázky o podnikaní, na ktoré možno odpovedať. Bez atribútov máte stenu rozsahov; s nimi sa môžete pýtať: „Smerujú sa podnikoví zákazníci k malému modelu príliš často?“ alebo „Ktorý model spracúva naše najpomalšie požiadavky?“ Atribúty umožňujú filtrovať telemetriu podľa dimenzií dôležitých pre vašu prevádzku.
</details>

## Zadanie

Vezmite agenta podpory zákazníkov z laboratórneho cvičenia a upravte ho pre konkrétny scenár: **agenta podpory predplatného a fakturácie pre spoločnosť poskytujúcu SaaS.**

Vaše riešenie musí:

1. **Nahradiť nástroje** nástrojmi relevantnými pre fakturáciu: `get_subscription_status`, `get_invoice`, a `issue_credit` (kredity nad $50 vyžadujú schválenie človekom).
2. **Pridať tri dokumenty RAG** o zásadách vrátenia peňazí, fakturačnom cykle a zrušení predplatného spoločnosti.
3. **Rozšíriť evaluačnú množinu** na najmenej osem prípadov vrátane aspoň dvoch, ktoré *by mali* spustiť proces schválenia človekom, a potvrdiť, že vaša evaluačná brána správne vyhodnotí úspech alebo zlyhanie.
4. **Pridať jeden prehľad nákladov**: po spustení desiatich rôznorodých požiadaviek cez agenta vypísať, koľko z nich smerovalo k malému modelu, koľko k veľkému modelu a koľko bolo obslúžených z vyrovnávacej pamäte.

Napísať krátky odsek (do bunky Markdown) s vysvetlením, aké pravidlo smerovania modelov ste zvolili a ako by ste ho overili na skutočnej prevádzke. Neexistuje jediná správna odpoveď — hodnotí sa, či sú prevádzkové hľadiská prepojené zmysluplným spôsobom.

## Zhrnutie

V tejto lekcii ste pomocou Microsoft Foundry previedli agenta z prototypu do produkcie:

- Prechod do produkcie sa týka najmä **prevádzkovej kostry** okolo modelu — hostingu, identity, stavu, spracovania zlyhaní, nákladov, kvality a dôvery.
- Naučili ste sa tri **vzory nasadenia** — hosting na strane klienta, Hosted Agents a Agent Workflows — a kedy je ktorý vhodný.
- Prešli ste si **životný cyklus agenta**, v ktorom offline **vyhodnocovanie funguje ako brána vydania** a online observabilita vracia informácie o zlyhaniach do testovacej množiny.
- Uplatnili ste **stratégie škálovania** — bezstavový návrh, smerovanie modelov, ukladanie do vyrovnávacej pamäte a obmedzenie súbežnosti — a prepojili ich s **optimalizáciou nákladov**.
- Nastavili ste **podnikové kontroly**: RBAC, schvaľovanie s účasťou človeka a bezpečnú integráciu MCP pre produkčné prostredie.
- Vytvorili ste **agenta podpory zákazníkov pripraveného na produkciu** ktorý prepája všetky tieto oblasti v spustiteľnom kóde.

V nasledujúcej lekcii sa vydáte opačným smerom: namiesto škálovania agentov do cloudu ich prenesiete *späť* na jediný vývojársky počítač a budete ich spúšťať výlučne lokálne.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentácia Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prehľad služby Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Ste pripravení na nasadenie?

Spoznali ste prevádzkovú kostru produkčného agenta: vzory nasadenia, evaluačné brány, observabilitu, kontrolu nákladov a podnikové ochranné opatrenia. Lekcie 17 a 18 pokračujú v kurze lokálnymi agentmi a zabezpečením agentov. Ak chcete absolvovať samostatnú kompletnú cestu do produkcie, ktorá tieto postupy spája na jednom agentovi, pozrite si:

**[Budovanie AI agentov od nuly až po produkciu](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je navrhnutý tak, aby ste ním prechádzali postupne, pričom používa jeden príklad: agenta **na zaškoľovanie vývojárov**. Prevedie tohto agenta celým životným cyklom:

- **Návrh**, a potom **vytvorenie** pomocou Microsoft Agent Framework.
- **Vyhodnotenie** v Microsoft Foundry, s rovnakým konceptom brány vydania, ktorý ste použili v tejto lekcii.
- **Nasadenie** ako hostovaného agenta a jeho príprava na produkciu: riadenie, pamäť, súbor nástrojov cez MCP a A2A.

Kurz prepája prevádzkové témy, ktorým sme sa venovali, prostredníctvom celého životného cyklu jedného agenta.

## Predchádzajúca lekcia

[Vytváranie agentov na ovládanie počítača (CUA)](../15-browser-use/README.md)

## Nasledujúca lekcia

[Vytváranie lokálnych AI agentov](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->