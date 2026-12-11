# Keičiamo mastelio agentų diegimas naudojant Microsoft Foundry

![Keičiamo mastelio agentų diegimas](../../../translated_images/lt/lesson-16-thumbnail.d78cace536bc5d50.webp)

Iki šio kurso etapo sukūrėte agentus, veikiančius jūsų nešiojamajame kompiuteryje, bloknote ir valdomus naudojant `az login` ir kelis aplinkos kintamuosius. Taip mokytis kaip tik ir reikia. Tačiau taip nereikėtų paleisti agento, nuo kurio tūkstančiai klientų priklauso trečią valandą nakties.

Šioje pamokoje nagrinėsime atotrūkį tarp „veikia mano kompiuteryje“ ir „patikimai bei nebrangiai veikia gamybinėje aplinkoje“. Šį atotrūkį įveiksime naudodami **Microsoft Foundry** ir **Microsoft Foundry Agent Service**, ir sukursime tikrą klientų aptarnavimo agentą su įrankiais, paieška, atmintimi, vertinimu ir stebėsena.

## Įvadas

Šioje pamokoje aptarsime:

- kuo skiriasi **prototipinis agentas** nuo **įdiegto agento**, ir kodėl perėjimas daugiausia susijęs su viskuo, kas yra *aplink* modelį.
- **Agentų diegimo šablonai** : kliento valdomi, paslaugos valdomi (hostinami agentai), ir darbo eigos orkestravimas.
- Microsoft Foundry **agento gyvavimo ciklą** — kūrimą, versijavimą, diegimą, vertinimą, stebėjimą ir išjungimą.
- **Mastelio didinimo strategijos**: : modelių parinkimas, spartinimas podėliu, lygiagretumas ir būsenos neturintis dizainas.
- **Stebimumas** naudojant OpenTelemetry ir Foundry sekimo duomenis.
- **Išlaidų optimizavimas** parenkant modelį, nukreipiant užklausas ir taikant vertinimo sąlygas.
- **Įmonių poreikiai**: valdymas, žmogaus patvirtinimas ir saugus MCP serverių vykdymas gamybinėje aplinkoje.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- pasirinkti konkrečiam agento darbo krūviui tinkamą diegimo šabloną.
- diegti agentą į Microsoft Foundry Agent Service, kad jis būtų versijuojamas, valdomas ir stebimas.
- parengti agentą sekimo duomenims rinkti ir sujungti vertinimo konvejerį, kuris paleidžiamas prieš kiekvieną leidimą.
- taikyti modelių parinkimą ir spartinimą podėliu, kad dideliu mastu būtų kontroliuojami delsa ir išlaidos.
- pridėti didelės rizikos veiksmų žmogaus patvirtinimo etapą ir saugiai gamybinėje aplinkoje integruoti MCP serverį.

## Būtinos žinios

Šioje pamokoje daroma prielaida, kad baigėte ankstesnes pamokas ir gerai išmanote:

- agentų kūrimą naudojant [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14 pamoką).
- [įrankių naudojimą](../04-tool-use/README.md) (4 pamoką) ir [agentinį RAG](../05-agentic-rag/README.md) (5 pamoką).
- [agento atmintį](../13-agent-memory/README.md) (13 pamoką) ir [agentinius protokolus / MCP](../11-agentic-protocols/README.md) (11 pamoką).
- [stebimumą ir vertinimą](../10-ai-agents-production/README.md) (10 pamoką) — ši pamoka tiesiogiai remiasi jos medžiaga.

Taip pat reikės:

- „Azure“ **prenumeratos** ir **Microsoft Foundry projekto** su bent vienu įdiegtu pokalbių modeliu.
- „Azure“ **CLI** prisijungusio prie projekto katalogo, su **Foundry User** prieiga prie projekto. Vykdykite [kurso aplinkos paruošimo ir prisijungimo patikras](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ir saugykloje nurodytų paketų. [`requirements.txt`](../../../requirements.txt).

Visam bloknotui pakanka vieno diegimo ir atmintyje laikomų politikos duomenų. Jei norite išbandyti du užklausų nukreipimo lygius, nustatykite `AZURE_AI_SMALL_MODEL` ir `AZURE_AI_LARGE_MODEL` į tame pačiame projekte esančių realių diegimų pavadinimus. Jei norite naudoti „Azure AI Search“, pateikite abi reikšmes: `AZURE_SEARCH_SERVICE_ENDPOINT` ir tik skaitymo užklausų raktą faile `AZURE_SEARCH_API_KEY`. Esamame indekse (`contoso-policies`arba `AZURE_SEARCH_INDEX_NAME`) turi būti ieškomas politikos tekstas, kurį būtų galima grąžinti `content` lauke. Bloknotas pateikia užklausas indeksui, bet jo nesukuria ir neužpildo.

## Nuo prototipo iki gamybinės aplinkos: kas iš tiesų keičiasi

Prototipinis ir gamybinis agentai turi tą patį pagrindinį ciklą — samprotauti, iškviesti įrankius, atsakyti. Keičiasi viskas, kas supa šį ciklą. Modelis sudaro galbūt 20 % gamybinio agento; likę 80 % — tai eksploatacinė infrastruktūra.

| Aspektas | Prototipas | Gamybinė aplinka |
| --- | --- | --- |
| **Priegloba** | Veikia jūsų bloknote | Veikia kaip hostinama paslauga, yra versijuojama ir diegiama palaipsniui |
| **Tapatybė** | Jūsų `az login` atpažinimo ženklas | Valdoma tapatybė su ribotos apimties RBAC teisėmis |
| **Būsena** | Laikoma atmintyje, prarandama paleidus iš naujo | Perkelta į išorinę saugyklą (gijų saugykla, atminties paslauga) |
| **Gedimai** | Matote kamino pėdsaką | Pakartotiniai bandymai, atsarginiai variantai, neatliktų pranešimų eilė, įspėjimai |
| **Išlaidos** | „Kainuoja kelis centus“ | Sekamos pagal užklausą, nukreipiamos, spartinamos podėliu, ribojamos biudžetu |
| **Kokybė** | Patys peržiūrite išvestį | Automatiškai įvertinama prieš kiekvieną leidimą |
| **Pasitikėjimas** | Patvirtinate kiekvieną veiksmą | Rizikingiems veiksmams taikoma politika ir žmogaus įsitraukimas |

Turėkite šią lentelę omenyje. Kiekvienas toliau pateiktas skyrius atitinka vieną iš šių eilučių.

## Agentų diegimo šablonai

Naudosite tris šablonus, dažnai juos derindami.

Prieš pasirinkdami gamybinę vykdymo aplinką, palyginkite [„Microsoft“ agentų tipus trumpai 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Rinkitės Foundry raginimo agentą, kai pakanka modelio, instrukcijų ir įrankių, arba hostinamą agentą, kai reikia savo karkaso, būsenos, tarpinės programinės įrangos ar kelių agentų orkestravimo. Raginimo agentas su Microsoft Copilot aplinka (peržiūros versija) suteikia valdomas kelių žingsnių darbo su failais, įrankiais ir įgūdžiais galimybes, tačiau „Microsoft“ nerekomenduoja šios peržiūros versijos gamybiniams darbo krūviams. Ši aplinka yra raginimo agento vykdymo aplinkos pasirinkimas, o ne atskiras agento tipas.

### 1. Kliento valdomi agentai

Agento objektas veikia jūsų *programos* procese. Jūsų kodas tiesiogiai iškviečia modelio teikėją; samprotavimo ciklas vykdomas jūsų tarnyboje. Taip veikė visi ankstesnių pamokų pavyzdžiai.

- **Naudokite, kai** reikia visiškai valdyti ciklą, naudoti pasirinktinę tarpinę programinę įrangą arba įterpti agentą į esamą vidinę sistemą.
- **Kompromisas**: mastelį, būseną ir atsparumą turite valdyti patys.

### 2. Hostinami agentai (Foundry Agent Service)

Supakuokite savo agento kodą ir karkasą į konteinerį. Jūsų kodas valdo samprotavimo ciklą ir orkestravimą; Foundry paleidžia konteinerį ir suteikia galinį punktą, tapatybę, mastelio keitimą bei stebimumą. Tai skiriasi nuo raginimo agento, kurio orkestravimą taip pat valdo Foundry.

- **Naudokite, kai** reikia savo karkaso, būsenos, tarpinės programinės įrangos ar kelių agentų orkestravimo su Foundry valdoma priegloba.
- **Kompromisas**: agento logiką ir priklausomybes vis tiek turite prižiūrėti patys, nors prieglobą valdo Foundry.

### 3. Agentų darbo eigos

Keli agentai (ir įrankiai) sujungiami į grafą su aiškiu valdymo srautu — nuosekliais veiksmais, šakojimusi, žmogaus patvirtinimo mazgais ir patikimais kontroliniais taškais, leidžiančiais procesą pristabdyti ir tęsti. Tai Microsoft Agent Framework **darbo eigų** galimybė, pritaikyta diegimui dideliu mastu.

- **Naudokite, kai** vienai užduočiai atlikti reikia kelių specializuotų agentų arba patvirtinimo etapo proceso viduryje.
- **Kompromisas**: daugiau sudedamųjų dalių; būtinas orkestravimo lygmens stebimumas.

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

Agento diegimas nėra vienkartinis `push`. Tai ciklas, panašus į programinės įrangos leidimo ciklą, nes būtent toks jis ir yra.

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

Pagrindinė mintis, perimta iš [10 pamokos](../10-ai-agents-production/README.md): **yra ta, kad išankstinis vertinimas yra sąlyga, o ne paskesnė mintis..** Nauja agento versija neišleidžiama, kol nepasiekia jūsų vertinimo slenksčių. Tada internetinė stebėsena perduoda realaus pasaulio gedimus atgal į išankstinių bandymų rinkinį. Toks yra visas ciklas.

## Mastelio didinimo strategijos

Agento mastelio didinimas skiriasi nuo būsenos neturinčios žiniatinklio API mastelio didinimo, nes kiekviena užklausa gali sukelti kelis brangius modelio ir įrankių iškvietimus. Didžiąją apkrovos dalį padeda suvaldyti keturi metodai.

**Būsenos neturintis užklausų apdorojimas.** Nelaikykite naudotojo būsenos proceso atmintyje. Pokalbio gijas saugokite Foundry gijų saugykloje arba atminties paslaugoje, kad bet kuris egzempliorius galėtų apdoroti bet kurią užklausą. Taip galima horizontaliai didinti mastelį — pridėti egzempliorių nenaudojant lipniųjų seansų.

**Modelių parinkimas.** Ne kiekvienai užklausai reikia galingiausio (ir brangiausio) modelio. Paprastas užklausas — ketinimo klasifikavimą, trumpus faktinius atsakymus — nukreipkite į mažą, greitą modelį, o didelį modelį palikite tikram samprotavimui. Foundry **Model Router** gali tai padaryti už jus arba galite patys sukurti paprastą klasifikatorių. Laboratoriniame darbe sukursite savadarbę versiją.

**Atsakymų spartinimas podėliu.** Daugelis pagalbos užklausų yra beveik vienodos, pavyzdžiui, („kaip iš naujo nustatyti slaptažodį?“). Įprastų klausimų atsakymus laikykite podėlyje ir pateikite jų visai neiškvietę modelio. Net ir nedidelis podėlio pataikymų dažnis pastebimai sumažina išlaidas ir delsą.

**Lygiagretumas ir apkrovos ribojimas.** Modelių teikėjai taiko užklausų dažnio apribojimus. Ribokite lygiagretumą, kartokite bandymus taikydami eksponentinį laukimo laiką ir tinkamai apdorokite nesėkmes — mandagus atsakymas „jau sprendžiame“ yra geriau nei 500 klaida (kai užklausa patenka į eilę).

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

## Stebimumas gamybinėje aplinkoje

Negalite valdyti to, ko nematote. Kaip aptarta 10 pamokoje, Microsoft Agent Framework natūraliai generuoja **OpenTelemetry** sekimo duomenis — kiekvienas modelio iškvietimas, įrankio naudojimas ir orkestravimo veiksmas tampa atskiru segmentu. Gamybinėje aplinkoje šiuos segmentus eksportuojate į Microsoft Foundry (arba bet kurią su OTel suderinamą vidinę sistemą) kad galėtumėte:

- atsekti vieno kliento skundą nuo pradžios iki pabaigos, apimdami kiekvieną modelio ir įrankio iškvietimą.
- Stebėti 50-ąjį procentilį,/95-ąjį delsos procentilį ir vienos užklausos išlaidas laikui bėgant.
- Gauti įspėjimus apie klaidų dažnio šuolius ir išlaidų anomalijas, kol jų nepastebėjo (jūsų naudotojai) arba finansų komanda.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Tokie atributai kaip `customer.tier` ir `routed.model` leidžia atsakyti į konkrečius klausimus, užuot naršius po daugybę sekimo duomenų, pavyzdžiui, („ar įmonių klientų užklausos pernelyg dažnai nukreipiamos į mažąjį modelį?“).

## Išlaidų optimizavimas

Gamybinių agentų išlaidas daugiausia lemia žetonai. Trys svertai, išdėstyti pagal poveikį:

1. **Pasirinkite tinkamo dydžio modelį.** Mažas modelis, atitinkantis jūsų vertinimo sąlygas, beveik visada kainuoja mažiau nei jas taip pat atitinkantis didelis modelis. Vertinimu *įrodykite,* kad mažo modelio pakanka, užuot atsargumo dėlei pasirinkę didžiausią modelį.
2. **Nukreipkite pagal sudėtingumą.** Kaip minėta, už didelio modelio kainą apdorokite tik tas užklausas, kurioms reikia didelio modelio samprotavimo.
3. **Plačiai naudokite podėlį.** Pigiausias modelio iškvietimas yra tas, kurio nereikia atlikti.

Vertinimo sąlygos ir išlaidų kontrolė yra ta pati praktika, vertinama iš dviejų pusių: vertinimas nustato *kokybės ribą,*, o užklausų nukreipimas ir spartinimas podėliu padeda kuo labiau priartėti prie šios ribos, neviršijant *išlaidų* ribos.

## Įmonių diegimo aspektai

**Valdymas.** Hostinami agentai paveldi Foundry RBAC, turinio saugos ir audito žurnalų galimybes. Kiekvienam agentui suteikite valdomą tapatybę su tik minimaliai būtinomis teisėmis — tik skaitymo prieigą prie žinių bazės, ribotos apimties prieigą prie užklausų valdymo API ir nieko daugiau.

**Žmogaus įsitraukimas.** Kai kurių veiksmų visiškai automatizuoti pernelyg rizikinga — grąžinti pinigus, panaikinti paskyrą ar perduoti klausimą teisės skyriui. Microsoft Agent Framework palaiko įrankius, kuriems būtinas **patvirtinimas** : agentas pasiūlo veiksmą, vykdymas pristabdomas, žmogus jį patvirtina arba atmeta, o darbo eiga tęsiama. Šį pagrindinį elementą matėte [6 pamokoje](../06-building-trustworthy-agents/README.md), o čia jį įdiegsite.

**MCP gamybinėje aplinkoje.** [MCP](../11-agentic-protocols/README.md) leidžia agentui naudoti išorinius įrankius per standartinę sąsają. Gamybinėje aplinkoje kiekvieną MCP serverį laikykite nepatikima riba: fiksuokite serverio versiją, vykdykite jį su ribotos apimties tapatybe, tikrinkite jo išvestis ir niekada neatskleiskite jam paslapčių. MCP serveris yra priklausomybė, o priklausomybes reikia naujinti, audituoti ir riboti jų užklausų dažnį.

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

Šios trys diagramos — kūrimo, diegimo ir vykdymo — vaizduoja tą patį agentą trijuose jo gyvavimo etapuose. Toliau pateiktas laboratorinis darbas padės jums jį sukurti.

## Praktinis laboratorinis darbas: gamybinei aplinkai parengtas klientų aptarnavimo agentas

Atidarykite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ir atlikite visus veiksmus nuo pradžios iki pabaigos. Sukursite **„Contoso“ klientų aptarnavimo agentą,** kuriame įgyvendinti visi gamybinės aplinkos reikalavimai:

1. **Įrankių iškvietimas** — užsakymų būsenos paieška ir pagalbos užklausų kūrimas.
2. **RAG** — atsakymai į politikos klausimus pagal žinių bazę („Azure AI Search“; jei „Search“ išteklių nėra, naudojamas atmintyje veikiantis pakaitinis sprendimas, kad bloknotas galėtų veikti).
3. **Atmintis** — kliento prisiminimas per kelis pokalbio etapus.
4. **Modelių parinkimas** — sudėtingumo klasifikatorius nukreipia kiekvieną užklausą į mažą arba didelį modelį.
5. **Atsakymų spartinimas podėliu** — pasikartojantys klausimai atsakomi iš podėlio.
6. **Žmogaus patvirtinimas** — didesnės nei nustatyta riba grąžinamos sumos pristabdomos ir laukiama žmogaus patvirtinimo.
7. **Vertinimo konvejeris** — nedidelis išankstinių bandymų rinkinys įvertina agentą ir veikia kaip leidimo sąlyga.
8. **Stebimumas** — OpenTelemetry sekimo duomenys apie kiekvieną užklausą.

### Peržiūra

Bloknotas suskirstytas taip, kad kiekvienas gamybinės aplinkos aspektas būtų atskiroje, savarankiškoje ir vykdomoje dalyje. Jo esmė — užklausų apdorojimo įrankis, derinantis nukreipimą ir spartinimą podėliu:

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

Leidimą apsauganti vertinimo sąlyga atrodo taip:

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

Perskaitykite kiekvieną eilutę — bloknote pagrindiniai elementai sąmoningai pateikiami kuo paprasčiau, kad niekas nebūtų paslėpta už karkaso iškvietimo.

## Įdiegto agento tikrinimas bandomaisiais testais

Aukščiau pateikta vertinimo sąlyga vykdoma *atskirai nuo vykdymo aplinkos* su jūsų agento objektu. Įdiegus agentą kaip hostinamą agentą, reikia dar vienos, dar pigesnės patikros: **ar įdiegto agento galinis punktas iš tiesų atsako??**

Diegimas, kuris „sėkmingai“ užbaigtas, tik įrodo, kad valdymo plokštuma priėmė apibrėžtį, bet ne tai, kad agentas atsako. Trūkstama priklausomybė, netinkamas modelio maršrutizavimas ar pasibaigęs ryšys gali lemti, kad diegimas bus pažymėtas žaliai, nors nieko negrąžins. Dūmų testas **dūmų testas** tai aptinka per kelias sekundes, kiekvieno diegimo metu ir nekainuoja tiek, kiek išsamus vertinimas.

Šioje saugykloje pateikiamas paruoštas naudoti dūmų testavimo srautas, sukurtas naudojant [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogas** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) pateikiami raginimai ir tvirtinimai, skirti Contoso pagalbos agentui (atsakymai į politikos klausimus, pagrįsti šaltiniais, užsakymo paieška, temos laikymasis ir kelių pranešimų gijos tęstinumas). Kitų pamokų agentų katalogai taip pat yra šalia — žr. [`tests/README.md`](../tests/README.md).
- **Darbo eiga** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prisijungia naudodama Azure OIDC ir siunčia kiekvieną raginimą agento Responses galiniam taškui per POST; jei bent vienas tvirtinimas neįvykdomas, užduotis nepavyksta.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Paleiskite jį **Actions** skirtuke, kai agentas jau įdiegtas, nurodę Foundry projekto galinį tašką ir agento pavadinimą. Federacinė tapatybė iškviečia galinį tašką nekeisdama agento: suteikite jai vaidmenį **Foundry Agent Consumer** agentui arba projektui, jei norite išbandyti kelis agentus. Įsivaizduokite šiuos sluoksnius kaip piramidę: dūmų testai (ar galinis taškas pasiekiamas ir atsako?) vykdomi po kiekvieno diegimo, autonominis vertinimas (ar kokybė pakankama išleisti?) vykdomas prieš perkėlimą į kitą aplinką, o internetinis vertinimas (kaip agentui sekasi realiomis sąlygomis?) vykdomas nuolat.

## Žinių patikrinimas

Prieš pereidami prie užduoties, pasitikrinkite, kaip supratote medžiagą.

**1. Apytiksliai kokią gamybinio agento dalį sudaro „modelis“ ir kas sudaro likusią dalį?**

<details>
<summary>Atsakymas</summary>

Modelis sudaro tik nedidelę sistemos dalį — dažnai nurodoma, kad apie 20 %. Visa kita yra operacinis pagrindas: priegloba ir versijavimas, tapatybė ir RBAC, išorinė būsena, klaidų valdymas, išlaidų sekimas, vertinimas ir žmogaus įsitraukimo valdikliai. Perėjimas prie gamybinės aplinkos daugiausia reiškia, kad reikia sukurti visa kita *aplink* samprotavimo ciklą.
</details>

**2. Kada rinktumėtės Hosted Agent, o ne kliento priglobtą agentą?**

<details>
<summary>Atsakymas</summary>

Rinkitės Hosted Agent, kai norite naudoti savo sistemą ir samprotavimo ciklą, o Foundry palikti valdyti konteinerio prieglobą, galinį tašką, mastelio keitimą, tapatybę ir stebėseną. Savo kodą ir priklausomybes vis tiek prižiūrite patys. Kliento priglobtą agentą rinkitės, kai kodas turi veikti jūsų programos procese; raginimų agentą rinkitės, kai norite, kad Foundry valdytų ir orkestravimą.
</details>

**3. Kodėl mastelį galintis keisti agentas savo proceso atmintyje turi nelaikyti būsenos?**

<details>
<summary>Atsakymas</summary>

Taip bet kuri egzemplioriaus kopija gali apdoroti bet kurią užklausą, o tai leidžia horizontaliai keisti mastelį nepririšant seansų prie konkrečių kopijų. Kiekvieno naudotojo pokalbio būsena perkeliama į išorinę gijų saugyklą arba atminties paslaugą. Jei būsena būtų laikoma proceso atmintyje, ją prarastumėte po paleidimo iš naujo ir negalėtumėte laisvai paskirstyti apkrovos.
</details>

**4. Kokią problemą sprendžia modelių maršrutizavimas ir kaip jis susijęs su vertinimu?**

<details>
<summary>Atsakymas</summary>

Maršrutizavimas paprastas užklausas siunčia mažam, nebrangiam ir greitam modeliui, o didelį modelį pasilieka sudėtingam samprotavimui, taip valdydamas delsą ir išlaidas. Jis susijęs su vertinimu, nes būtent vertinimas *įrodo* kad mažo modelio pakanka tam tikros klasės užklausoms apdoroti — be vertinimo maršrutizavimas tėra spėjimas.
</details>

**5. Kas yra „vertinimo vartai“ ir kurioje gyvavimo ciklo vietoje jie taikomi?**

<details>
<summary>Atsakymas</summary>

Vertinimo vartai vykdo naujos agento versijos autonominių bandymų rinkinį ir blokuoja diegimą, jei išlaikytų bandymų dalis nesiekia nustatytos ribos. Jie yra tarp „versijos“ ir „diegimo“ gyvavimo cikle, todėl kokybė tampa būtina išleidimo sąlyga, o ne tuo, ką tikrinate jau išleidę.
</details>

**6. Kodėl gamybinėje aplinkoje MCP serverį reikėtų laikyti nepatikima riba?**

<details>
<summary>Atsakymas</summary>

Nes tai išorinė priklausomybė, kurią iškviečia jūsų agentas. Nurodykite tikslią jos versiją, paleiskite naudodami ribotų teisių tapatybę, tikrinkite jos išvestis, ribokite užklausų dažnį ir niekada neatskleiskite jai slaptų duomenų — laikykitės tų pačių principų kaip ir su bet kuria trečiosios šalies priklausomybe. Jos išvestys naudojamos agento samprotavimui, todėl aklas pasitikėjimas nepatikrintais duomenimis kelia saugumo riziką.
</details>

**7. Kuris vienas pakeitimas paprastai labiausiai sumažina gamybinio agento išlaidas ir kodėl?**

<details>
<summary>Atsakymas</summary>

Tinkamo dydžio modelio pasirinkimas — naudokite mažiausią modelį, kuris vis dar atitinka vertinimo vartų reikalavimus. Išlaidas daugiausia lemia žetonai, o mažesnis modelis, atitinkantis kokybės reikalavimus, beveik visada yra pigesnis už didesnį. Spartinimas podėlyje ir maršrutizavimas išlaidas dar labiau sumažina, tačiau tinkamo bazinio modelio pasirinkimas turi didžiausią tiesioginį poveikį.
</details>

**8. Kokį vaidmenį stebėsenoje atlieka intervalo atributai, tokie kaip `customer.tier` ir `routed.model` ??**

<details>
<summary>Atsakymas</summary>

Jie paverčia neapdorotus sekimo duomenis atsakymais į verslo klausimus. Be atributų matote tik ilgą intervalų sąrašą; su jais galite klausti: „Ar įmonių klientai per dažnai nukreipiami mažam modeliui?“ arba „Kuris modelis apdoroja lėčiausias mūsų užklausas?“ Atributai leidžia skaidyti telemetrijos duomenis pagal jūsų veiklai svarbius aspektus.
</details>

## Užduotis

Paimkite laboratoriniame darbe sukurtą klientų aptarnavimo agentą ir pritaikykite jį konkrečiam scenarijui: **SaaS įmonės prenumeratų atsiskaitymo pagalbos agentas.**

Jūsų pateiktas sprendimas turi:

1. **Pakeisti įrankius** atsiskaitymui aktualiais: `get_subscription_status`, `get_invoice`, ir `issue_credit` (daugiau nei $50 atveju reikalingas žmogaus patvirtinimas).
2. **Pridėti tris RAG dokumentus** apie įmonės pinigų grąžinimo politiką, atsiskaitymo ciklą ir prenumeratos atšaukimo politiką.
3. **Išplėsti vertinimo rinkinį** iki bent aštuonių atvejų, iš kurių bent du *turėtų* suaktyvinti žmogaus patvirtinimo procesą, ir patikrinti, ar vertinimo vartai teisingai patvirtina arba atmeta rezultatą.
4. **Pridėti vieną išlaidų ataskaitą**: po to, kai per agentą įvykdysite dešimt įvairių užklausų, nurodykite, kiek jų teko mažam modeliui, kiek dideliam modeliui ir kiek buvo pateikta iš podėlio.

Parašyti trumpą pastraipą (Markdown langelyje) paaiškinant, kokią modelių maršrutizavimo taisyklę pasirinkote ir kaip ją patikrintumėte naudodami realų srautą. Vieno teisingo atsakymo nėra — vertinama, ar gamybinės aplinkos aspektai nuosekliai susieti.

## Santrauka

Šioje pamokoje, naudodami Microsoft Foundry, perkėlėte agentą iš prototipo į gamybinę aplinką:

- Perėjimas prie gamybinės aplinkos daugiausia reiškia, kad reikia sukurti **operacinį pagrindą** aplink modelį — prieglobą, tapatybę, būseną, klaidų valdymą, išlaidų kontrolę, kokybės užtikrinimą ir pasitikėjimą.
- Sužinojote apie tris **diegimo šablonus** — kliento priglobtus agentus, Hosted Agents ir Agent Workflows — ir kada tinka kiekvienas iš jų.
- Perėjote per **agento gyvavimo ciklą**, — jame autonominis **vertinimas veikia kaip išleidimo vartai** o internetinės stebėsenos duomenys padeda įtraukti klaidas į bandymų rinkinį.
- Pritaikėte **mastelio keitimo strategijas** — būsenos nelaikymą procese, modelių maršrutizavimą, spartinimą podėlyje ir ribotą lygiagretumą — ir susiejote jas su **išlaidų optimizavimu**.
- Įdiegėte **įmonės valdiklius**: RBAC, žmogaus patvirtinimą ir saugią MCP integraciją gamybinėje aplinkoje.
- Sukūrėte **gamybai paruoštą klientų aptarnavimo agentą** kuris sujungia visus šiuos aspektus veikiančiame kode.

Kitoje pamokoje keliausite priešinga kryptimi: užuot didinę agentų mastelį debesyje, perkelsite juos *atgal* į vieną kūrėjo kompiuterį ir vykdysite visiškai lokaliai.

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

Susipažinote su gamybinio agento operaciniu pagrindu: diegimo šablonais, vertinimo vartais, stebėsena, išlaidų valdikliais ir įmonėms skirtais apsaugos mechanizmais. 17 ir 18 pamokose kursą tęsite nagrinėdami lokalius agentus ir agentų saugumą. Jei norite atskiros, išsamios kelionės į gamybinę aplinką, kurioje šios praktikos sujungiamos viename agente, peržiūrėkite:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** kursas skirtas eiti nuosekliai, naudojant vieną pavyzdį: **kūrėjų įvedimo į darbą agentą**. Jame šis agentas pereina visą gyvavimo ciklą:

- **Projektavimas**, ir tada **kūrimas** naudojant Microsoft Agent Framework.
- **Vertinimas** sistemoje Microsoft Foundry, taikant tą pačią išleidimo vartų idėją, kurią naudojote šioje pamokoje.
- **Diegimas** kaip priglobto agento ir paruošimas gamybai: valdymas, atmintis, MCP pagrįstas įrankių rinkinys ir A2A.

Kurse čia aptariami gamybinės aplinkos aspektai susiejami per visą vieno agento gyvavimo ciklą.

## Ankstesnė pamoka

[Kompiuteriu besinaudojančių agentų kūrimas (CUA)](../15-browser-use/README.md)

## Kita pamoka

[Vietinių AI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->