# Keičiamo mastelio agentų diegimas naudojant Microsoft Foundry

![Keičiamo mastelio agentų diegimas](../../../translated_images/lt/lesson-16-thumbnail.d78cace536bc5d50.webp)

Iki šiol kurse kūrėte agentus, kurie veikia jūsų nešiojamajame kompiuteryje, bloknote, valdomi `az login` ir keliomis aplinkos kintamųjų reikšmėmis. Tai visiškai tinkamas būdas mokytis. Tačiau taip nederėtų paleisti agento, nuo kurio trečią valandą nakties priklauso tūkstančiai klientų.

Šioje pamokoje nagrinėsime skirtumą tarp „veikia mano kompiuteryje“ ir „patikimai bei ekonomiškai veikia gamybinėje aplinkoje“. Šį atotrūkį įveiksime naudodami **Microsoft Foundry** ir **Microsoft Foundry Agent Service**, ir sukursime tikrą klientų aptarnavimo agentą, turintį įrankius, informacijos paiešką, atmintį, vertinimą ir stebėseną.

## Įvadas

Šioje pamokoje aptarsime:

- Skirtumą tarp **prototipo agento** ir **įdiegto agento**, ir kodėl pereinant dažniausiai keičiasi viskas, kas yra *aplink* modelį.
- **Agentų diegimo šablonus** : kliento aplinkoje veikiantys, paslaugos aplinkoje veikiantys (priglobti agentai)ir darbo eigos valdomi agentai.
- Agentų **gyvavimo ciklą** Microsoft Foundry aplinkoje — kūrimą, versijavimą, diegimą, vertinimą, stebėjimą ir nutraukimą.
- **Mastelio didinimo strategijas**: : modelių parinkimą, spartinimą podėlyje, lygiagretų vykdymą ir būsenos neturinčią architektūrą.
- **Stebėseną** naudojant OpenTelemetry ir Foundry sekimo funkcijas.
- **Sąnaudų optimizavimą** pasirenkant modelius, nukreipiant užklausas ir taikant vertinimo vartus.
- **Įmonėms aktualius aspektus**: : valdymą, žmogaus patvirtinimą ir saugų MCP serverių naudojimą gamybinėje aplinkoje.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Pasirinkti tinkamą diegimo šabloną konkrečiam agento darbo krūviui.
- Įdiegti agentą Microsoft Foundry Agent Service, kad jis būtų versijuojamas, valdomas ir stebimas.
- Parengti agentą sekimui ir susieti vertinimo konvejerį, kuris veikia prieš kiekvieną leidimą.
- Taikyti modelių parinkimą ir spartinimą podėlyje, kad dideliu mastu būtų valdomas delsos laikas ir sąnaudos.
- Didelės rizikos veiksmams pridėti žmogaus patvirtinimo vartus ir saugiai gamybinėje aplinkoje integruoti MCP serverį.

## Būtinosios sąlygos

Laikoma, kad baigėte ankstesnes pamokas ir mokate:

- Kurti agentus naudojant [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14 pamoka).
- [Naudojimasis įrankiais](../04-tool-use/README.md) (4 pamoka) ir [agentinį RAG](../05-agentic-rag/README.md) (5 pamoka).
- [Agentų atmintis](../13-agent-memory/README.md) (13 pamoka) ir [agentinius protokolus / MCP](../11-agentic-protocols/README.md) (11 pamoka).
- [Stebėseną ir vertinimą](../10-ai-agents-production/README.md) (10 pamoka) — ši pamoka tiesiogiai tęsia šią temą.

Taip pat reikės:

- „Azure“ **prenumeratos** ir **Microsoft Foundry projekto** su bent vienu įdiegtu pokalbių modeliu.
- „Azure“ **CLI** prisijungusio prie projekto katalogo ir turinčio **Foundry User** vaidmenį projekte. Vadovaukitės [kurso aplinkos paruošimo ir prisijungimo patikromis](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ir saugykloje nurodytais paketais [`requirements.txt`](../../../requirements.txt).

Visam bloknotui pakanka vieno diegimo ir atmintyje saugomų strategijų duomenų. Jei norite išbandyti du maršrutizavimo lygius, nustatykite `AZURE_AI_SMALL_MODEL` ir `AZURE_AI_LARGE_MODEL` kaip tikrus diegimų pavadinimus tame pačiame projekte, pavyzdžiui, `gpt-6-luna` mažo našumo lygmeniui, o `gpt-5-mini` didelio našumo lygmeniui. Prieš pasirinkdami peržiūrėkite [Foundry modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Jei pasirenkate Azure AI Search, pateikite ir `AZURE_SEARCH_SERVICE_ENDPOINT` , ir tik skaityti skirtą užklausų raktą lauke `AZURE_SEARCH_API_KEY`. Esamame indekse (`contoso-policies`arba `AZURE_SEARCH_INDEX_NAME`) turi būti ieškomo strategijų teksto, kuris pateikiamas atkuriamame `content` lauke. Bloknotas atlieka užklausas indeksui, bet jo nesukuria ir neužpildo.

## Nuo prototipo iki gamybinės aplinkos: kas iš tikrųjų keičiasi

Prototipo agento ir gamybinio agento pagrindinis ciklas yra tas pats — samprotauti, iškviesti įrankius, atsakyti. Keičiasi viskas, kas supa šį ciklą. Modelis sudaro gal tik 20 % gamybinio agento; likusius 80 % sudaro veikimui būtina infrastruktūra.

| Aspektas | Prototipas | Gamybinė aplinka |
| --- | --- | --- |
| **Priegloba** | Veikia jūsų bloknote | Veikia kaip priglobta paslauga, versijuojama ir palaipsniui diegiama |
| **Tapatybė** | Jūsų `az login` prieigos raktas | Valdoma tapatybė su ribotomis RBAC teisėmis |
| **Būsena** | Saugojama atmintyje, prarandama paleidus iš naujo | Perkelta į išorinę saugyklą: (gijų saugykla, atminties paslauga) |
| **Gedimai** | Matote dėklo seką | Pakartotiniai bandymai, atsarginiai variantai, neapdorotų pranešimų eilė, įspėjimai |
| **Sąnaudos** | „Tai kainuoja vos kelis centus“ | Stebimos pagal užklausą, nukreipiamos, spartinamos podėlyje, ribojamos biudžetu |
| **Kokybė** | Įvertinate rezultatą patys | Automatiškai įvertinama prieš kiekvieną leidimą |
| **Pasitikėjimas** | Patvirtinate kiekvieną veiksmą | Strategijos ir žmogaus dalyvavimas priimant sprendimus dėl rizikingų veiksmų |

Turėkite šią lentelę omenyje. Kiekvienas toliau pateiktas skyrius atitinka vieną jos eilutę.

## Agentų diegimo šablonai

Naudosite tris šablonus, dažnai juos derindami.

Prieš pasirinkdami gamybinę vykdymo aplinką, palyginkite [Microsoft agentų tipus trumpai, 2 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Rinkitės Foundry raginimo agentą, jei pakanka modelio, instrukcijų ir įrankių, arba priglobtą agentą, jei reikia savo sistemos, būsenos, tarpinės programinės įrangos ar kelių agentų orkestravimo. Raginimo agentas su Microsoft Copilot vykdymo aplinka (peržiūros versija) prideda valdomą kelių veiksmų darbą su failais, įrankiais ir įgūdžiais, tačiau Microsoft nerekomenduoja šios peržiūros versijos naudoti gamybiniams darbo krūviams. Vykdymo aplinka yra raginimo agento vykdymo aplinkos pasirinkimas, o ne atskiras agento tipas.

### 1. Kliento aplinkoje veikiantys agentai

Agento objektas veikia jūsų *programos* procese. Jūsų kodas tiesiogiai iškviečia modelio teikėją; samprotavimo ciklas vykdomas jūsų tarnyboje. Taip buvo daroma visose ankstesnėse pamokose.

- **Naudokite, kai** reikia visiškai valdyti ciklą, naudoti pasirinktinę tarpinę programinę įrangą arba įterpti agentą į esamą vidinę sistemą.
- **Kompromisas**: patys atsakote už mastelio didinimą, būseną ir atsparumą gedimams.

### 2. Priglobti agentai (Foundry Agent Service)

Supakuokite savo agento kodą ir karkasą į konteinerį. Jūsų kodas valdo samprotavimo ciklą ir orkestravimą; Foundry paleidžia konteinerį ir suteikia galinį punktą, tapatybę, mastelio didinimą bei stebėseną. Tai skiriasi nuo raginimo agento, kurio orkestravimą taip pat valdo Foundry.

- **Naudokite, kai** reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestravimo su Foundry valdoma priegloba.
- **Kompromisas**: vis tiek prižiūrite agento logiką ir priklausomybes, nors prieglobą valdo Foundry.

### 3. Agentų darbo eigos

Keli agentai (ir įrankiai) sujungiami į grafą su aiškiai apibrėžtu valdymo srautu — nuosekliais veiksmais, šakojimusi, žmogaus patvirtinimo mazgais ir patvariais kontroliniais taškais, kuriuose procesas gali būti pristabdytas ir vėl tęsiamas. Tai Microsoft Agent Framework galimybė **Workflows** taikoma diegiant dideliu mastu.

- **Naudokite, kai** viena užduotis apima kelis specializuotus agentus arba jai reikia tarpinio patvirtinimo veiksmo.
- **Kompromisas**: daugiau sudėtinių dalių; reikia orkestravimo lygmens stebėsenos.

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

## Agento gyvavimo ciklas Microsoft Foundry aplinkoje

Agento diegimas nėra vienkartinis `push`veiksmas. Tai ciklas, labai panašus į programinės įrangos leidimo ciklą, nes iš tikrųjų tai ir yra.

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

Pagrindinė mintis, perimta iš [10 pamokos](../10-ai-agents-production/README.md): **: autonominis vertinimas yra kontroliniai vartai, o ne vėliau atliekama užduotis.** Nauja agento versija neišleidžiama, kol nepasiekia jūsų vertinimo ribinių verčių. Tada internetinės stebėsenos duomenys apie realaus pasaulio gedimus grąžinami į autonominių bandymų rinkinį. Toks ir yra visas ciklas.

## Mastelio didinimo strategijos

Agentų mastelio didinimas skiriasi nuo būsenos neturinčios žiniatinklio API mastelio didinimo, nes kiekviena užklausa gali sukelti kelis brangius modelio ir įrankių iškvietimus. Didžiąją darbo dalį atlieka keturi metodai.

**Būsenos neturintis užklausų apdorojimas.** Nelaikykite kiekvieno naudotojo būsenos savo proceso atmintyje. Pokalbių gijas saugokite Foundry gijų saugykloje arba atminties paslaugoje, kad bet kuris egzempliorius galėtų apdoroti bet kurią užklausą. Taip galima horizontaliai didinti mastelį — pridėti egzempliorių, nenaudojant nuolatinių sesijų.

**Modelių parinkimas.** Ne kiekvienai užklausai reikia galingiausio (ir brangiausio) modelio. Paprastas užklausas — ketinimo klasifikavimą, trumpus faktinius atsakymus — nukreipkite į mažą, greitą modelį, o didelį modelį pasitelkite tik tada, kai iš tiesų reikia samprotauti. Foundry **Model Router** gali tai atlikti už jus, arba galite patys įgyvendinti nesudėtingą klasifikatorių. Laboratoriniame darbe sukursite savarankišką versiją.

**Atsakymų spartinimas podėlyje.** Daugelis klientų užklausų yra labai panašios („kaip iš naujo nustatyti slaptažodį?“). Dažniausius atsakymus išsaugokite podėlyje ir pateikite visai nekreipdami užklausos į modelį. Net ir nedidelis podėlio pataikymų dažnis pastebimai sumažina sąnaudas ir delsą.

**Lygiagretus vykdymas ir apkrovos ribojimas.** Modelių teikėjai taiko dažnio apribojimus. Apribokite lygiagrečių užklausų skaičių, taikykite pakartotinius bandymus su eksponentiniu delsos didinimu ir sklandžiai apdorokite gedimus (vietoj klaidos 500 geriau pateikti eilėje esantį atsakymą „jau sprendžiame“).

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

## Gamybinės aplinkos stebėsena

Negalite valdyti to, ko nematote. Kaip aptarta 10 pamokoje, Microsoft Agent Framework savaime generuoja **OpenTelemetry** sekimo duomenis — kiekvienas modelio iškvietimas, įrankio naudojimas ir orkestravimo veiksmas tampa atskira seka. Gamybinėje aplinkoje šias sekas eksportuojate į Microsoft Foundry (arba bet kurią su OTel suderinamą posistemę) , kad galėtumėte:

- Nuo pradžios iki galo atsekti vieno kliento skundą pagal kiekvieną modelio ir įrankio iškvietimą.
- Stebėti p50/ir p95 delsą bei vienos užklausos sąnaudas laikui bėgant.
- Įspėti apie staigius klaidų dažnio šuolius ir neįprastas sąnaudas, kol jų nepastebėjo (naudotojai) arba finansų komanda.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Tokie atributai kaip `customer.tier` ir `routed.model` leidžia iš daugybės sekimo duomenų gauti atsakymus į konkrečius klausimus („ar įmonių klientai pernelyg dažnai nukreipiami į mažą modelį?“).

## Sąnaudų optimizavimas

Gamybinių agentų sąnaudas daugiausia lemia žetonai. Trys svarbiausi svertai pagal poveikį:

1. **Pasirinkite tinkamo dydžio modelį.** Mažas modelis, atitinkantis jūsų vertinimo kriterijus, beveik visada kainuoja mažiau nei didelis modelis, kuris taip pat juos atitinka. Vertinimu *įrodykite* kad mažo modelio pakanka, užuot atsargumo dėlei pagal numatytuosius nustatymus rinkęsi didžiausią modelį.
2. **Nukreipkite pagal sudėtingumą.** Kaip minėta, už didelio modelio kainą apdorokite tik tas užklausas, kurioms reikia didelio modelio samprotavimo galimybių.
3. **Aktyviai naudokite podėlį.** Pigiausias modelio iškvietimas yra tas, kurio apskritai neatliekate.

Vertinimo vartai ir sąnaudų valdymas — ta pati disciplina, vertinama iš dviejų pusių: vertinimas apibrėžia *minimalų kokybės lygį*, o užklausų nukreipimas ir spartinimas podėlyje padeda kiek įmanoma sumažinti *sąnaudas* nepažeidžiant šio lygio.

## Įmonėms aktualūs diegimo aspektai

**Valdymas.** Priglobti agentai paveldi Foundry RBAC, turinio saugos ir audito žurnalų funkcijas. Kiekvienam agentui suteikite valdomą tapatybę su mažiausiomis būtinomis teisėmis — tik skaitymo prieigą prie žinių bazės, ribotą prieigą prie užklausų sistemos API ir nieko daugiau.

**Žmogaus dalyvavimas priimant sprendimus.** Kai kurie veiksmai yra per daug reikšmingi, kad juos būtų galima visiškai automatizuoti — grąžinti pinigus, ištrinti paskyrą, perduoti klausimą teisininkų komandai. Microsoft Agent Framework palaiko **patvirtinimo reikalaujančius** įrankius: agentas pasiūlo veiksmą, jo vykdymas sustabdomas, žmogus jį patvirtina arba atmeta, o darbo eiga tęsiama. Šį pagrindinį elementą matėte [6 pamokoje](../06-building-trustworthy-agents/README.md); čia jį įdiegsite.

**MCP gamybinėje aplinkoje.** [MCP](../11-agentic-protocols/README.md) leidžia agentui naudoti išorinius įrankius per standartinę sąsają. Gamybinėje aplinkoje kiekvieną MCP serverį laikykite nepatikima riba: užfiksuokite serverio versiją, paleiskite jį su ribotomis teisėmis, tikrinkite jo rezultatus ir niekada neatskleiskite jam slaptų duomenų. MCP serveris yra priklausomybė, o priklausomybės atnaujinamos pataisomis, audituojamos ir ribojamos pagal užklausų dažnį.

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

Šios trys diagramos — kūrimo, diegimo ir vykdymo — vaizduoja tą patį agentą trimis jo gyvavimo etapais. Tolesniame laboratoriniame darbe sužinosite, kaip jį sukurti.

## Praktinis laboratorinis darbas: gamybinei aplinkai paruoštas klientų aptarnavimo agentas

Atidarykite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ir atlikite visus veiksmus nuo pradžios iki galo. Sukursite **„Contoso“ klientų aptarnavimo agentą** su įgyvendintais visais gamybinei aplinkai svarbiais aspektais:

1. **Įrankių iškvietimas** — užsakymo būsenos paieška ir pagalbos užklausų kūrimas.
2. **RAG** — atsakymai į klausimus apie strategijas, remiantis žinių baze (Azure AI Search, su atmintyje saugomu atsarginiu variantu, kad bloknotas veiktų ir neturint Search ištekliaus).
3. **Atmintis** — kliento prisiminimas per kelis pokalbio ėjimus.
4. **Modelių parinkimas** — sudėtingumo klasifikatorius nukreipia kiekvieną užklausą į mažą arba didelį modelį.
5. **Atsakymų spartinimas podėlyje** — pasikartojantys klausimai atsakomi iš podėlio.
6. **Žmogaus patvirtinimas** — kiekvienas pinigų grąžinimo atvejis sustabdomas sprendimui priimti, o didesnės nei nustatyta riba sumos grąžinimą turi patvirtinti žmogus.
7. **Vertinimo konvejeris** — nedidelis autonominių bandymų rinkinys įvertina agentą ir veikia kaip leidimo vartai.
8. **Stebėsena** — kiekviena užklausa sekama naudojant OpenTelemetry.

### Apžvalga

Bloknotas suskirstytas taip, kad kiekvienas gamybinei aplinkai svarbus aspektas pateikiamas atskirame savarankiškame skyriuje, kurį galima vykdyti. Svarbiausia jo dalis — užklausų tvarkyklė, apjungianti nukreipimą ir spartinimą podėlyje:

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

Štai kaip atrodo vertinimo vartai, saugantys leidimą:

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

Perskaitykite kiekvieną eilutę — bloknote pagrindiniai elementai sąmoningai pateikti kuo paprasčiau, kad niekas nebūtų paslėpta už karkaso iškvietimo.

## Įdiegtos agento versijos tikrinimas dūmų testais

Aukščiau esantis vertinimo vartas vykdomas *neprisijungus* su jūsų agento objektu. Kai agentas įdiegtas kaip Hosted Agent, reikia dar vieno, dar pigesnio patikrinimo: **ar įdiegtas galinis punktas iš tiesų atsako?**

Sėkmingas įdiegimas tik patvirtina, kad valdymo plokštuma priėmė apibrėžtį — tai neįrodo, kad agentas atsako. Trūkstama priklausomybė, netinkamas modelio maršrutizavimas arba pasibaigęs ryšio galiojimas gali lemti, kad įdiegimas bus pažymėtas žaliai, bet nieko negrąžins. **dūmų testas** tai aptinka per kelias sekundes kiekvieno įdiegimo metu ir nekainuoja tiek, kiek išsamus vertinimas.

Šioje saugykloje yra paruoštas naudoti dūmų testų konvejeris, sukurtas naudojant [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Kataloge** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) pateikiamos Contoso palaikymo agento užklausos ir jų teisingumo patikros (atsakymai, pagrįsti politika, užsakymo paieška, temos laikymasis ir kelių pranešimų pokalbio tęstinumas). Kitų pamokų agentų katalogai yra šalia — žr. [`tests/README.md`](../tests/README.md).
- **Darbo eiga** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prisijungia naudodama Azure OIDC ir kiekvieną užklausą pateikia agento Responses galiniam punktui, o nepavykus bet kuriai patikrai užduotis pažymima kaip nepavykusi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Paleiskite ją iš **Actions** skirtuko, kai agentas jau įdiegtas, nurodę Foundry projekto galinį punktą ir agento pavadinimą. Federacinė tapatybė iškviečia galinį punktą nekeisdama agento: suteikite jai vaidmenį **Foundry Agent Consumer** agentui arba projektui, jei norite išbandyti kelis agentus. Sluoksnius įsivaizduokite kaip piramidę: dūmų testai (ar pasiekiamas ir atsako?) vykdomi po kiekvieno įdiegimo, vertinimas neprisijungus tikrina, ar (pakankamai geras, kad būtų galima išleisti?) vykdomas prieš perkėlimą į kitą etapą, o vertinimas internete atsako į klausimą: (kaip jam sekasi realiomis sąlygomis?) vykdomas nuolat.

## Žinių patikrinimas

Prieš pereidami prie užduoties patikrinkite, ar supratote medžiagą.

**1. Apytiksliai kokią gamybinio agento dalį sudaro „modelis“ ir kas sudaro likusią dalį?**

<details>
<summary>Atsakymas</summary>

Modelis sudaro mažesniąją sistemos dalį — dažnai nurodoma, kad apie 20 %. Likusi dalis yra operacinis karkasas: priegloba ir versijų valdymas, tapatybė ir RBAC, išorinė būsena, klaidų tvarkymas, išlaidų stebėjimas, vertinimas ir žmogaus įtraukimo į procesą valdikliai. Perėjimas prie gamybinės aplinkos daugiausia reiškia, kad reikia sukurti viską *aplink* samprotavimo ciklą.
</details>

**2. Kada rinktumėtės Hosted Agent, o ne kliento talpinamą agentą?**

<details>
<summary>Atsakymas</summary>

Rinkitės Hosted Agent, kai norite naudoti savo sistemą ir samprotavimo ciklą, o Foundry valdo konteinerių prieglobą, galinį punktą, mastelio keitimą, tapatybę ir stebimumą. Savo kodą ir priklausomybes vis tiek prižiūrite patys. Rinkitės kliento talpinamą agentą, kai tą kodą reikia vykdyti jūsų programos procese; prompt agentą rinkitės, kai norite, kad Foundry valdytų ir orkestravimą.
</details>

**3. Kodėl mastelį galintis keisti agentas savo proceso atmintyje turi būti be būsenos?**

<details>
<summary>Atsakymas</summary>

Taip bet kuris egzempliorius gali apdoroti bet kurią užklausą, todėl galima horizontaliai keisti mastelį nenaudojant lipniųjų sesijų. Kiekvieno naudotojo pokalbio būsena saugoma išorėje, gijų saugykloje arba atminties tarnyboje. Jei būsena būtų proceso atmintyje, ją prarastumėte paleidę procesą iš naujo ir negalėtumėte laisvai paskirstyti apkrovos.
</details>

**4. Kokią problemą sprendžia modelio maršrutizavimas ir kaip jis susijęs su vertinimu?**

<details>
<summary>Atsakymas</summary>

Maršrutizavimas siunčia paprastas užklausas mažam, pigiam ir greitam modeliui, o didelį modelį pasitelkia tik tada, kai reikia iš tiesų samprotauti, taip valdydamas delsą ir išlaidas. Jis susijęs su vertinimu, nes vertinimas *įrodo* kad mažasis modelis pakankamai gerai apdoroja tam tikros klasės užklausas — maršrutizuoti neatlikus vertinimo reiškia spėlioti.
</details>

**5. Kas yra „vertinimo vartas“ ir kur jis yra gyvavimo cikle?**

<details>
<summary>Atsakymas</summary>

Vertinimo vartas vykdo naujos agento versijos bandymų rinkinį neprisijungus ir neleidžia jos įdiegti, kol išlaikytų bandymų dalis nepasiekia nustatytos ribos. Jis yra tarp „versijos“ ir „įdiegimo“ gyvavimo cikle, todėl kokybė tampa būtina išleidimo sąlyga, o ne tuo, ką tikrinate jau išleidę.
</details>

**6. Kodėl gamybinėje aplinkoje MCP serverį reikėtų laikyti nepatikima riba?**

<details>
<summary>Atsakymas</summary>

Nes tai išorinė priklausomybė, į kurią kreipiasi jūsų agentas. Reikėtų užfiksuoti jos versiją, vykdyti ją naudojant ribotų teisių tapatybę, tikrinti jos išvestis, riboti užklausų dažnį ir niekada neatskleisti jai paslapčių — taikyti tokias pačias saugumo taisykles kaip bet kuriai trečiosios šalies priklausomybei. Jos išvestys naudojamos agento samprotavimui, todėl aklas pasitikėjimas nepatikrintais duomenimis kelia saugumo riziką.
</details>

**7. Kuris vienas pakeitimas paprastai labiausiai sumažina gamybinio agento išlaidas ir kodėl?**

<details>
<summary>Atsakymas</summary>

Tinkamo dydžio modelio pasirinkimas — naudokite mažiausią modelį, kuris vis dar išlaiko jūsų vertinimo vartą. Išlaidas daugiausia lemia žetonai, o mažesnis modelis, atitinkantis kokybės reikalavimus, beveik visada yra pigesnis už didesnį. Spartinančioji atmintinė ir maršrutizavimas išlaidas sumažina dar labiau, tačiau tinkamo bazinio modelio pasirinkimas turi didžiausią tiesioginį poveikį.
</details>

**8. Kokį vaidmenį stebimumui atlieka apimties atributai, tokie kaip `customer.tier` ir `routed.model` ??**

<details>
<summary>Atsakymas</summary>

Jie paverčia neapdorotus pėdsakus atsakomais verslo klausimais. Be atributų turite tik pėdsakų sieną; su jais galite klausti: „Ar įmonių klientai pernelyg dažnai nukreipiami į mažąjį modelį?“ arba „Kuris modelis apdoroja lėčiausias mūsų užklausas?“ Atributai leidžia skaidyti telemetriją pagal jūsų veiklai svarbius aspektus.
</details>

## Užduotis

Paimkite laboratoriniame darbe naudotą klientų aptarnavimo agentą ir pritaikykite jį konkrečiam scenarijui: **SaaS bendrovės prenumeratų atsiskaitymo palaikymo agentas.**

Jūsų pateiktame darbe turi būti:

1. **Pakeisti įrankiai** atsiskaitymams tinkamais: `get_subscription_status`, `get_invoice`, ir `issue_credit` (didesniems nei $50 kreditų turi reikėti žmogaus patvirtinimo).
2. **Pridėti trys RAG dokumentai** apie bendrovės pinigų grąžinimo, atsiskaitymo ciklo ir prenumeratos atšaukimo politiką.
3. **Išplėsti vertinimo rinkinį** iki bent aštuonių atvejų, įskaitant bent du, kurie *turėtų* suaktyvinti žmogaus patvirtinimo eigą, ir patvirtinti, kad vertinimo vartas tinkamai praleidžia arba atmeta agentą.
4. **Pridėti vieną išlaidų ataskaitą**: paleidus agentą su dešimčia įvairių užklausų, nurodyti, kiek jų teko mažajam modeliui, kiek — didžiajam modeliui ir kiek buvo aptarnauta iš spartinančiosios atmintinės.

Parašyti trumpą pastraipą (Markdown langelyje) paaiškinant, kokią modelio maršrutizavimo taisyklę pasirinkote ir kaip ją patikrintumėte naudodami realų srautą. Vieno teisingo atsakymo nėra — vertinama, ar gamybinės aplinkos reikalavimai nuosekliai susieti.

## Santrauka

Šioje pamokoje, naudodami Microsoft Foundry, perkėlėte agentą iš prototipo į gamybinę aplinką:

- Perėjimas į gamybinę aplinką daugiausia susijęs su **operaciniu karkasu** aplink modelį — priegloba, tapatybe, būsena, klaidų tvarkymu, išlaidomis, kokybe ir pasitikėjimu.
- Sužinojote apie tris **diegimo modelius** — kliento talpinamus agentus, Hosted Agents ir Agent Workflows — ir kada kuris tinka.
- Perėjote per **agento gyvavimo ciklą**, — vertinimas neprisijungus **veikia kaip išleidimo vartas** o stebimumas internete grąžina informaciją apie klaidas į bandymų rinkinį.
- Pritaikėte **mastelio keitimo strategijas** — būsenos neturinčią architektūrą, modelio maršrutizavimą, spartinančiąją atmintinę ir ribotą lygiagretumą — bei susiejote jas su **išlaidų optimizavimu**.
- Įdiegėte **įmonės lygmens valdiklius**: RBAC, žmogaus patvirtinimą ir saugią gamybinę MCP integraciją.
- Sukūrėte **gamybinei aplinkai paruoštą klientų aptarnavimo agentą** kuris sujungia visus šiuos aspektus į vykdomą kodą.

Kitoje pamokoje laukia priešinga kelionė: užuot plėtę agentus debesyje, perkelsite juos *į* vieną kūrėjo kompiuterį ir vykdysite juos visiškai lokaliai.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router sistemoje Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pasiruošę išleisti?

Susipažinote su gamybinio agento operaciniu karkasu: diegimo modeliais, vertinimo vartais, stebimumu, išlaidų valdikliais ir įmonės lygmens apsaugos priemonėmis. 17 ir 18 pamokose kursą tęsite nagrinėdami lokalius agentus ir agentų saugumą. Jei norite atskiro, nuoseklaus gamybinės aplinkos kūrimo proceso, kuriame šios praktikos pritaikomos vienam agentui, susipažinkite su:

**[DI agentų kūrimas nuo nulio iki gamybinės aplinkos](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** skirta nuosekliai pereiti visą kursą naudojant vieną pavyzdį: **kūrėjų įvedimo į darbą agentą**. Jis padeda šiam agentui pereiti visą gyvavimo ciklą:

- **Projektavimas**, , tada **kūrimas** su Microsoft Agent Framework.
- **Vertinimas** sistemoje Microsoft Foundry — taikant tą pačią išleidimo vartų koncepciją kaip šioje pamokoje.
- **Diegimas** kaip Hosted Agent ir paruošimas gamybinei aplinkai: valdymas, atmintis, MCP pagrįstas įrankių rinkinys ir A2A.

Kursas susieja čia aptartus gamybinės aplinkos aspektus per visą vieno agento gyvavimo ciklą.

## Ankstesnė pamoka

[Kompiuterio naudojimo agentų kūrimas (CUA)](../15-browser-use/README.md)

## Kita pamoka

[Vietinių DI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->