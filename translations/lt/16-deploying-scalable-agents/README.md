# Scaliuojamų agentų diegimas su Microsoft Foundry

![Scaliuojamų agentų diegimas](../../../translated_images/lt/lesson-16-thumbnail.d78cace536bc5d50.webp)

Iki šiol kurse jūs sukūrėte agentus, kurie veikia jūsų nešiojamajame kompiuteryje, užrašų knygelėje, valdomi `az login` ir kelių aplinkos kintamųjų. Tai tikrai tinkamas būdas mokytis. Tačiau tai nėra tinkamas būdas paleisti agentą, nuo kurio 3 val. nakties priklauso tūkstančiai klientų.

Ši pamoka apie spragą tarp "tai veikia mano kompiuteryje" ir "tai veikia patikimai ir ekonomiškai gamybos aplinkoje." Mes užpildome šią spragą naudodami **Microsoft Foundry** ir **Microsoft Foundry Agent Service**, ir darome tai kurdami tikrą klientų aptarnavimo agentą, turintį įrankius, atkūrimą, atmintį, vertinimą ir stebėjimą.

## Įvadas

Ši pamoka apims:

- Skirtumą tarp **prototipinio agento** ir **įdiegto agento**, ir kodėl perėjimas daugiausia yra apie viską *aplink* modelį.
- **Diegimo modelius** agentams: kliento talpinimas, paslaugos talpinimas (Hosted Agents) ir darbo srautų valdymas.
- **Agento gyvenimo ciklą** Microsoft Foundry — kurti, versijuoti, diegti, vertinti, stebėti, pensijuoti.
- **Mastelio didinimo strategijas**: modelio maršrutizavimas, talpyklavimas, lygiagretumas ir bevalmiškas dizainas.
- **Stebimumą** su OpenTelemetry ir Foundry sekimu.
- **Sąnaudų optimizavimą** per modelio pasirinkimą, maršrutizavimą ir vertinimo vartus.
- **Įmonių svarstymus**: valdymą, žmogaus patvirtinimą ir MCP serverių saugų paleidimą gamyboje.

## Mokymosi tikslai

Baigę šią pamoką, jūs sužinosite, kaip:

- Pasirinkti tinkamą diegimo modelį konkrečiam agento darbo krūviui.
- Įdiegti agentą į Microsoft Foundry Agent Service, kad jis būtų versijuojamas, valdomas ir stebimas.
- Instrumentuoti agentą sekimui ir sukurti vertinimo nutekėjimą, kuris veikia prieš kiekvieną leidimą.
- Taikyti modelio maršrutizavimą ir talpyklavimą, kad mastelio atžvilgiu būtų kontroliuojamas delsimas ir sąnaudos.
- Įdiegti žmogaus patvirtinimo vartus rizikingoms operacijoms ir integruoti MCP serverį gamybai saugiu būdu.

## Priešmokymai

Ši pamoka prielaida, kad jūs baigėte ankstesnes pamokas ir esate įgudę:

- Kurti agentus naudojant [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14 pamoka).
- [Įrankių naudojimą](../04-tool-use/README.md) (4 pamoka) ir [Agentic RAG](../05-agentic-rag/README.md) (5 pamoka).
- [Agento atmintį](../13-agent-memory/README.md) (13 pamoka) ir [Agentic protokolus / MCP](../11-agentic-protocols/README.md) (11 pamoka).
- [Stebimumą ir vertinimą](../10-ai-agents-production/README.md) (10 pamoka) — ši pamoka tiesiogiai remiasi ja.

Taip pat jums reikės:

- **Azure prenumeratos** ir **Microsoft Foundry projekto** su bent vienu įdiegtu pokalbių modeliu.
- **Azure CLI** autentifikuotas (`az login`).
- Python 3.12+ ir paketus saugykloje [`requirements.txt`](../../../requirements.txt).

## Nuo prototipo iki gamybos: kas iš tikrųjų keičiasi

Prototipo agentas ir gamybos agentas dalijasi ta pačia pagrindine ciklo struktūra — apmąstymas, įrankių iškvietimas, atsakymas. Kas keičiasi, yra visa, kas supa tą ciklą. Modelis galbūt sudaro apie 20% gamybos agento; likę 80% yra operacinė struktūra.

| Sritis | Prototipas | Gamyba |
| --- | --- | --- |
| **Talpinimas** | Veikia jūsų užrašų knygoje | Veikia kaip talpinama paslauga, versijuojama ir diegiama |
| **Tapatybė** | Jūsų `az login` žetonas | Valdomoji tapatybė su apimtiniu RBAC |
| **Būsena** | Atmintyje, prarandama perkrovus | Išorinė (gijų saugykla, atminties paslauga) |
| **Klaidų valdymas** | Matote klaidų seką | Pakartotinai bandoma, atsarginiai variantai, negyvosios laiškų eilės, įspėjimai |
| **Kaina** | „Tai keli centai“ | Sekama pagal užklausą, nukreipiama, talpinama, planuojama biudžete |
| **Kokybė** | Žiūrite išvestį akimis | Automatiškai vertinama kiekvieno leidimo metu |
| **Pasitikėjimas** | Patvirtinate kiekvieną veiksmą | Politika + žmogus procese rizikingiems veiksmams |

Įsidėmėkite šią lentelę. Kiekviena žemiau pateikta skiltis atitinka vieną iš šių eilučių.

## Agentų diegimo modeliai

Yra trys dažnai derinami modeliai.

Prieš pasirinkdami gamybos vykdymo aplinką, palyginkite [Microsoft agentų tipus apžvelgiamoje 2 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pasirinkite Foundry komandų agentą, kai pakanka modelio, instrukcijų ir įrankių, arba talpinamą agentą, kai jums reikia savo sistemos, būsenos, tarpinio sluoksnio ar kelių agentų orkestravimo. Komandų agentas su Microsoft Copilot įranga (peržiūra) priduria valdomą daugiapakopį failų, įrankių ir įgūdžių darbą, bet Microsoft nerekomenduoja šios peržiūros gamybos apkrovoms. Įranga yra vykdymo pasirinkimas komandų agentui, o ne atskiras agento tipas.

### 1. Kliento talpinami agentai

Agentas egzistuoja *jūsų* programos procese. Jūsų kodas tiesiogiai iškviečia modelio tiekėją; apmąstymo ciklas vyksta jūsų paslaugoje. Tai darė kiekviena ankstesnė pamoka.

- **Naudokite, kai** jums reikia visiškos ciklo kontrolės, pasirinktino tarpinio sluoksnio arba įterpiate agentą į esamą galinį sluoksnį.
- **Compromisas**: pats rūpinatės masteliu, būsena ir atsparumu.

### 2. Talpinami agentai (Foundry Agent Service)

Supakuokite savo agento kodą ir sistemą konteineryje. Jūsų kodas valdo apmąstymo ciklą ir orkestravimą; Foundry valdo konteinerį ir suteikia galinio taško, tapatybės, mastelio ir stebėjimo funkcijas. Tai skiriasi nuo komandų agento, kur Foundry taip pat valdo orkestravimą.

- **Naudokite, kai** jums reikia savo sistemos, būsenos, tarpinio sluoksnio arba kelių agentų orkestravimo su Foundry valdomu talpinimu.
- **Compromisas**: vis tiek prižiūrite agento logiką ir priklausomybes, nors Foundry valdo talpinimą.

### 3. Agentų darbo eigų modeliai

Keli agentai (ir įrankiai) sudaromi į grafą su aiškiu valdymo srautu — sekos žingsniai, šakos, žmogaus patvirtinimo taškai ir tvarūs kontroliniai taškai, kurie gali stabdyti ir atnaujinti procesą. Tai Microsoft Agent Framework **darbo eigos** galimybė, taikoma diegimo mastu.

- **Naudokite, kai** viena užduotis apima kelis specializuotus agentus arba reikalauja patvirtinimo žingsnio viduryje.
- **Compromisas**: daugiau judančių dalių; reikalingas orkestravimo lygio stebėjimas.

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

## Agentų gyvavimo ciklas Microsoft Foundry aplinkoje

Agentą diegti yra ne vienkartinis `push`. Tai ciklas, labai panašus į programinės įrangos leidimo ciklą, nes būtent toks jis ir yra.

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

Pagrindinė idėja, perimta iš [10 pamokos](../10-ai-agents-production/README.md): **offline vertinimas yra vartai, o ne įsibraukimas vėliau.** Nauja agento versija nepasiunčiama, kol neįveikia jūsų vertinimo ribų. Tada online stebėjimas įtraukia realaus pasaulio klaidas į offline testų rinkinį. Tai yra visas ciklas.

## Mastelio keitimo strategijos

Agentų mastelio keitimas skiriasi nuo stateless žiniatinklio API mastelio keitimo, nes kiekviena užklausa gali sukelti kelis brangius modelio ir įrankio kvietimus. Keturi metodai neša didžiąją apkrovą.

**Stateless užklausų tvarkymas.** Nesaugokite kiekvieno naudotojo būsenos procese. Išsaugokite pokalbių gijas Foundry gijų saugykloje arba atminties paslaugoje, kad bet kuris egzempliorius galėtų apdoroti bet kurią užklausą. Tai leidžia horizontaliai keisti mastą — pridėti egzempliorius, nereikia pririštų sesijų.

**Modelio maršruto parinkimas.** Ne kiekviena užklausa reikalauja jūsų galingiausio (ir brangiausio) modelio. Nukreipkite paprastas užklausas — ketinimų klasifikavimą, trumpus faktinius atsakymus — į mažą, greitą modelį, o didelį modelį palikite tik sudėtingam apmąstymui. Foundry **Model Router** tai gali padaryti už jus, arba galite įgyvendinti lengvą klasifikatorių patys. Laboratorijoje sukursite DIY versiją.

**Atsakymų talpinimas į talpyklą.** Daugelis palaikymo užklausų labai panašios („kaip atstatyti slaptažodį?“). Talpinkite dažnų klausimų atsakymus ir tieikite juos be modelio kvietimo. Net vidutinis talpyklos pataikymas ženkliai sumažina kaštus ir vėlavimą.

**Konkuruojančių užklausų ir spaudimo valdymas.** Modelių tiekėjai turi kvotų ribas. Ribokite konkurenciją, naudokite pakartotinius bandymus su eksponentiniu atidėjimu ir kontroliuotai kritkite (eilėje esantis „mes jau sprendžiame“ atsakymas geriau nei 500 klaidos kodas).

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

## Stebėsena gamyboje

Negalite valdyti to, ko nematote. Kaip aptarta 10 pamokoje, Microsoft Agent Framework natūraliai leidžia **OpenTelemetry** stebėjimo įrašus — kiekvienas modelio kvietimas, įrankio iškvietimas ir orkestravimo etapas tampa spinduliu. Gamyboje eksportuojate tuos spindulius į Microsoft Foundry (ar bet kurią OTel suderinamą aplinką), kad galėtumėte:

- Sekti vienos kliento skundą nuo pradžios iki pabaigos per kiekvieną modelio ir įrankio kvietimą.
- Stebėti p50/p95 vėlavimus ir kaštus už užklausą per tam tikrą laiką.
- Įspėti apie klaidų procentų šuolius ir kaštų anomalijas prieš tai, kai jas pastebi jūsų vartotojai (ar finansų skyrius).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Tokie atributai kaip `customer.tier` ir `routed.model` paverčia daugybę stebėjimų į atsakomuosius klausimus („ar įmonių klientai per dažnai nukreipiami į mažą modelį?“).

## Kaštų optimizavimas

Gamybos agentų kaštus daugiausia lemia ženklai. Trys svirtelės, pagal poveikį:

1. **Tinkamas modelio dydis.** Mažas modelis, praėjęs jūsų vertinimo vartus, beveik visada yra pigesnis nei didelis, kuris taip pat juos praeina. Naudokite vertinimą įrodyti, kad mažas modelis yra pakankamai geras, o ne iš karto pasirinkite didžiausią modelį atsargumo vedami.
2. **Maršruto parinkimas pagal sudėtingumą.** Kaip aukščiau — mokėkite už didelio modelio kainą tik už užklausas, kurioms reikia tokio modelio apmąstymo.
3. **Agresyvus talpinimas talpykloje.** Pigučiausias modelio kvietimas yra tas, kurio niekada nepadarote.

Vertinimo vartai ir kaštų kontrolė yra ta pati disciplina, žiūrima iš dviejų pusių: vertinimas parodo *kokybės pagrindą*, o maršruto parinkimas ir talpina talpykloje palaiko jus arčiausiai to pagrindo *kaštų*.

## Įmonių diegimo svarstymai

**Valdymas.** Talpinami agentai paveldi Foundry RBAC, turinio saugą ir audito įrašus. Paskirkite kiekvienam agentui valdomą tapatybę su mažiausiomis reikalingomis teisėmis — tik skaitymo prieiga prie žinių bazės, apimtine prieiga prie bilietų API, nieko daugiau.

**Žmogus procese.** Kai kurie veiksmai yra per svarbūs, kad juos automatizuotumėte tiesiogiai — grąžinimo išdavimas, paskyros ištrynimas, eskalavimas teisiniam skyriui. Microsoft Agent Framework palaiko **reikia patvirtinimo** įrankius: agentas siūlo veiksmą, vykdymas pristabdomas, žmogus patvirtina arba atmeta, tada darbo eiga tęsiasi. Šį primityvą matėte [6 pamokoje](../06-building-trustworthy-agents/README.md); čia jį diegiate.

**MCP gamyboje.** [MCP](../11-agentic-protocols/README.md) leidžia agentui naudoti išorinius įrankius per standartinę sąsają. Gamyboje laikykite kiekvieną MCP serverį kaip nepatikimą zoną: užfiksuokite serverio versiją, paleiskite su apimtine tapatybe, tikrinkite jo išvestis ir niekada neatskleiskite jam paslapčių. MCP serveris yra priklausomybė, o priklausomybės yra taisomos, audituojamos ir ribojamos.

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

Tie trys diagramos — kūrimas, diegimas, vykdymas — yra tas pats agentas trijuose savo gyvavimo etapuose. Tolimesnė laboratorija jus ves pro jo kūrimą.

## Praktinė laboratorija: gamybai paruoštas klientų aptarnavimo agentas

Atverkite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ir pereikite iki galo. Surinksite **Contoso klientų aptarnavimo agentą** su visomis gamybos sąlygomis:

1. **Įrankių kvietimas** — sužinokite užsakymo būseną ir atverkite palaikymo bilietus.
2. **RAG** — atsakykite į politikos klausimus iš žinių bazės (Azure AI Search, su atminties atsargine, kad užrašų knyga veiktų be Search išteklių).
3. **Atmintis** — prisiminkite klientą pokalbio metu.
4. **Modelio maršrutavimas** — sudėtingumo klasifikatorius nukreipia užklausą mažam arba dideliam modeliui.
5. **Atsakymų talpinimas** — pasikartojantys klausimai aptarnaujami iš talpyklos.
6. **Žmogaus patvirtinimas** — grąžinimai virš ribos stabdo laukiamą žmogaus patvirtinimą.
7. **Vertinimo procesas** — mažas offline testų rinkinys vertina agentą ir veikia kaip leidimo vartai.
8. **Stebėjimas** — OpenTelemetry sekimas kiekvienos užklausos metu.

### Vykdymo eiga

Užrašų knyga suorganizuota taip, kad kiekviena gamybos sąlyga būtų savarankiškas, įvykdomas skyrius. Jos centre yra maršrutavimo ir talpinimo derinys užklausų tvarkytojui:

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

Leidimo vietas saugantis vertinimo vartas atrodo taip:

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

Skaitykite kiekvieną eilutę — užrašų knyga sąmoningai laikosi mažų primityvų, kad niekas nebūtų paslėpta už sistemos kvietimo.

## Diegto agento patikrinimas su dūmų testais

Aukščiau pateiktas vertinimo vartas veikia *offline* su jūsų agento objektu. Kai agentas įdiegtas kaip talpinamas agentas, reikia dar vienos, dar pigesnės patikros: **ar įdiegtas galinis taškas iš tikrųjų atsako?**

„Sėkmingas“ diegimas tik įrodo, kad valdymo sritis priėmė apibrėžimą — tai neįrodo, kad agentas atsako. Trūkstama priklausomybė, klaidingas modelio maršrutavimas ar pasibaigęs ryšys gali palikti žalią diegimą, kuris nieko negrąžina. **Dūmų testas** pagaus tai per kelias sekundes, kiekvieną kartą diegiant, be pilno vertinimo kaštų.

Ši saugykla pateikia paruoštą naudoti dūmų testų procesą, paremtą [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub veiksnu:

- **Katalogas** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) turi Contoso palaikymo agento užklausas ir teiginius (pagrįsti politikos atsakymai, užsakymo paieška, temų laikymasis, daugiainiai pokalbių tęstinumas). Kitų pamokų agentų katalogai yra kartu — žiūrėkite [`tests/README.md`](../tests/README.md).
- **Darbo eiga** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prisijungia su Azure OIDC ir POST žinutėmis siunčia kiekvieną užklausą agentui į Responses galinį tašką, nutraukdama užduotį bet kuriam teiginio nesėkmei.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Paleiskite iš **Actions** skilties, kai agentas bus įdiegtas, nurodydami savo Foundry projekto galinį tašką ir agento vardą. Federuotai tapatybei reikalinga **Azure AI User** rolė Foundry projekto ribose. Sluoksnius įsivaizduokite kaip piramidę: dūmų testai (pasiekiamas ir atsako?) vykdomi kiekvieno diegimo metu, offline vertinimas (pakankamai geras pristatymui?) vykdomas prieš perkėlimą, o online vertinimas (kaip veikia realiame pasaulyje?) vyksta nuolat.

## Žinių patikra

Išbandykite savo supratimą prieš pereinant prie užduoties.

**1. Apie kiek procentų gamybiniame agentui sudaro „modelis“, o kas yra likusi dalis?**

<details>
<summary>Atsakymas</summary>

Modelis yra mažuma sistemos — dažnai nurodoma apie 20%. Likusi dalis yra operatyvinis karkasas: priegloba ir versijų valdymas, tapatumas ir RBAC, išorinė būsena, klaidų valdymas, sąnaudų stebėjimas, vertinimas ir žmogaus įsikišimo valdymas. Pereiti į gamybą daugiausia reiškia kurti viską *aplink* mąstymo ciklą.
</details>

**2. Kada rinktumėtės talpinamą agentą vietoj kliento talpinamo agento?**

<details>
<summary>Atsakymas</summary>

Pasirinkite talpinamą agentą, kai norite išlaikyti savo pagrindinę sistemą ir mąstymo ciklą, o Foundry valdo konteinerių talpinimą, galinį tašką, mastelio keitimą, tapatybę ir stebėjimą. Jūs vis tiek valdote savo kodą ir priklausomybes. Pasirinkite kliento talpinamą, kai tas kodas turi likti jūsų programos procese; pasirinkite užklausų agentą, kai norite, kad Foundry valdytų ir orkestraciją.
</details>

**3. Kodėl skalės agentas turi būti bevalstis savo proceso atmintyje?**

<details>
<summary>Atsakymas</summary>

Kad bet kuri instancija galėtų tvarkyti bet kurią užklausą, kas leidžia horizontaliai keisti mastelį be prisirišimų sesijų. Kiekvieno naudotojo pokalbio būsena yra išorinė per temų saugyklą arba atminties tarnybą. Jei būsena būtų proceso atmintyje, ją prarastumėte paleidžiant iš naujo ir negalėtumėte laisvai paskirstyti apkrovos.
</details>

**4. Kokią problemą sprendžia modelio maršrutizavimas ir kaip jis susijęs su vertinimu?**

<details>
<summary>Atsakymas</summary>

Maršrutizavimas siunčia paprastas užklausas mažam, pigiam ir greitam modeliui, o didelį modelį palieka tik tikram mąstymui, taip valdant vėlavimą ir sąnaudas. Tai susiję su vertinimu, nes vertinimas įrodo, kad mažas modelis yra pakankamai geras tam užklausų klasifikavimui — maršrutizavimas be vertinimo yra spėjimas.
</details>

**5. Kas yra „vertinimo vartai“ ir kur jie yra gyvavimo cikle?**

<details>
<summary>Atsakymas</summary>

Vertinimo vartai vykdo offline testų rinkinį naujai agento versijai ir blokuoja diegimą, jei praėjimo procentas nepasiekia slenksčio. Jie yra tarp „versijos“ ir „diegimo“ gyvavimo cikle, tai daro kokybę išleidimo priešprieša, o ne dalyku kuris tikrinamas po pristatymo.
</details>

**6. Kodėl gamybiniame režime MCP serveris turėtų būti laikomas nepasitikinčia siena?**

<details>
<summary>Atsakymas</summary>

Nes tai yra išorinė priklausomybė, į kurią jūsų agentas kreipiasi. Jūs turėtumėte fiksuoti jo versiją, paleisti su apribota tapatybe, tikrinti jo rezultatus, riboti užklausų dažnį ir niekada neduoti jam slaptų duomenų — tokia pati disciplina, kaip ir su bet kuria trečiųjų šalių priklausomybe. Jo rezultatai patenka į jūsų agento mąstymą, todėl nepatikrintas pasitikėjimas kelia saugumo riziką.
</details>

**7. Koks vienas pakeitimas dažniausiai labiausiai veikia gamybinio agento sąnaudas ir kodėl?**

<details>
<summary>Atsakymas</summary>

Teisingas modelio dydžio parinkimas — naudoti mažiausią modelį, kuris vis dar sėkmingai pereina vertinimo vartus. Sąnaudas lemia žetonai, o mažesnis modelis, atitinkantis kokybės ribą, beveik visada yra pigesnis nei didesnis. Talpinimas ir maršrutizavimas dar labiau sumažina sąnaudas, bet pagrindinio modelio pasirinkimas turi didžiausią pirminį poveikį.
</details>

**8. Kokį vaidmenį stebimumui atlieka span atributai, tokie kaip `customer.tier` ir `routed.model`?**

<details>
<summary>Atsakymas</summary>

Jie paverčia žalius trasavimus į atsakomas verslo užklausas. Be atributų turite spindulių sieną; su atributais galite klausti „ar įmonių klientai per dažnai maršrutizuojami į mažą modelį?“ arba „kuri modelis tvarko mūsų lėčiausias užklausas?“ Atributai leidžia skaidyti telemetriją pagal jūsų veiklos svarbias dimensijas.
</details>

## Užduotis

Paimkite klientų palaikymo agentą iš laboratorijos ir patobulinkite jį konkrečiam scenarijui: **sąskaitų prenumeratos palaikymo agentui SaaS kompanijai.**

Jūsų pateikimas turėtų:

1. **Pakeiskite įrankius** į su atsiskaitymu susijusius: `get_subscription_status`, `get_invoice` ir `issue_credit` (kreditams virš $50 reikalingas žmogaus patvirtinimas).
2. **Pridėkite tris RAG dokumentus**, kuriuose būtų aprašyta įmonės pinigų gražinimo politika, atsiskaitymo ciklas ir atšaukimo politika.
3. **Išplėskite vertinimo rinkinį** iki mažiausiai aštuonių atvejų, įskaitant bent du, kurie *turėtų* sukelti žmogaus patvirtinimo kelią, ir patikrinkite, ar jūsų vertinimo vartai teisingai leidžia arba neleidžia.
4. **Pridėkite vieną sąnaudų ataskaitą**: po dešimties įvairių užklausų paleidimo per agentą, parodykite, kiek jų buvo nukreipta į mažą modelį, kiek į didelį modelį, ir kiek buvo aptarnauta iš talpyklos.

Parašykite trumpą pastraipą (markdown ląstelėje), paaiškinančią, kokią modelio nukreipimo taisyklę pasirinkote ir kaip ją patikrintumėte su realiu srautu. Nėra vienintelio teisingo atsakymo – jus vertins, ar gamybiniai aspektai yra nuosekliai sujungti.

## Santrauka

Šioje pamokoje jūs perkėlėte agentą nuo prototipo iki gamybos naudodami Microsoft Foundry:

- Pereiti prie gamybos daugiausia reiškia **operacinį karkasą** aplink modelį — talpinimą, tapatybę, būseną, gedimų valdymą, sąnaudas, kokybę ir pasitikėjimą.
- Sužinojote tris **diegties modelius** — kliento talpinamą, Hosted Agents ir Agent Workflows — ir kada kiekvienas tinka.
- Ištyrėte **agento gyvavimo ciklą**, kuriame offline **vertinimas veikia kaip leidimo vartai**, o online stebėjimas įvertina gedimus ir grąžina juos į testų rinkinį.
- Taikėte **mastos keitimo strategijas** — bevalentę architektūrą, modelių nukreipimą, talpyklavimą ir ribotą lygiagretumą — ir susiejote jas su **sąnaudų optimizavimu**.
- Sukūrėte **įmonės valdymo priemones**: RBAC, žmogaus įjungimo patvirtinimą ir gamybai saugią MCP integraciją.
- Sukūrėte **gamykloje pasirengusį klientų aptarnavimo agentą**, kuris sujungia visus šiuos aspektus veikiant kode.

Kitoje pamokoje eisi priešinga kryptimi: vietoj to, kad mastote agentus debesyje, jūs juos *perkeliate žemyn* į vieną kūrėjo kompiuterį ir paleidžiate visiškai lokaliai.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Modelių nukreipėjas Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub veiksmas</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Modelio konteksto protokolas (MCP)</a>

## Ankstesnė pamoka

[Kompiuterio naudojimo agentų kūrimas (CUA)](../15-browser-use/README.md)

## Kita pamoka

[Vietinių DI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->