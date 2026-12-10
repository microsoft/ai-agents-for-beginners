# Diegiamų keičiamo mastelio agentų kūrimas naudojant „Microsoft Foundry“

![Diegiamų keičiamo mastelio agentų kūrimas](../../../translated_images/lt/lesson-16-thumbnail.d78cace536bc5d50.webp)

Iki šiol šiame kurse kūrėte agentus, veikiančius jūsų nešiojamajame kompiuteryje, bloknote, valdomus naudojant `az login` ir keletą aplinkos kintamųjų. Taip mokytis yra visiškai teisinga. Tačiau taip nederėtų vykdyti agento, nuo kurio priklauso tūkstančiai klientų trečią valandą nakties.

Šioje pamokoje aptarsime skirtumą tarp „mano kompiuteryje veikia“ ir „gamybinėje aplinkoje veikia patikimai ir už prieinamą kainą“. Šį skirtumą sumažinsime naudodami **Microsoft Foundry** ir **Microsoft Foundry Agent Service** – kursime tikrą klientų aptarnavimo agentą, turintį įrankius, paieškos funkciją, atmintį, vertinimą ir stebėseną.

## Įvadas

Šioje pamokoje aptarsime:

- Skirtumą tarp **prototipo agento** ir **įdiegto agento** ir kodėl pereinant daugiausia dėmesio reikia skirti viskam, kas yra *aplink* modelį.
- Agentų **diegimo šablonus**: kliento aplinkoje veikiantys agentai, paslaugos aplinkoje veikiantys agentai (Hosted Agents) ir darbo eigos valdomi agentai.
- **Microsoft Foundry** agento gyvavimo ciklą — kūrimas, versijų valdymas, diegimas, vertinimas, stebėjimas, eksploatavimo nutraukimas.
- **Mastelio keitimo strategijas**: modelių parinkimą, spartinimą, lygiagretumą ir būsenos neturintį projektavimą.
- **Stebėseną** naudojant OpenTelemetry ir Foundry sekimo funkciją.
- **Išlaidų optimizavimą** parenkant modelį, jį maršrutizuojant ir naudojant vertinimo vartus.
- **Įmonių poreikius**: valdymą, žmogaus patvirtinimą ir saugų MCP serverių vykdymą gamybinėje aplinkoje.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Pasirinkti tinkamą diegimo šabloną konkrečiam agento darbo krūviui.
- Įdiegti agentą į Microsoft Foundry Agent Service, kad būtų galima valdyti jo versijas, užtikrinti valdymą ir stebėti jo veikimą.
- Parengti agentą sekimui ir sukurti vertinimo grandinę, vykdomą prieš kiekvieną leidimą.
- Taikyti modelių parinkimą ir spartinimą, kad didėjant apkrovai būtų valdomi atsako laikai ir išlaidos.
- Pridėti didelės rizikos veiksmų patvirtinimo etapą ir saugiai gamybinėje aplinkoje integruoti MCP serverį.

## Būtinosios žinios ir priemonės

Daroma prielaida, kad baigėte ankstesnes pamokas ir gerai mokate:

- Kurti agentus naudojant [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14 pamoka).
- [Naudoti įrankius](../04-tool-use/README.md) (4 pamoka) ir [kurti agentines RAG sistemas](../05-agentic-rag/README.md) (5 pamoka).
- [Agentų atmintį](../13-agent-memory/README.md) (13 pamoka) ir [agentinius protokolus / MCP](../11-agentic-protocols/README.md) (11 pamoka).
- [Stebėseną ir vertinimą](../10-ai-agents-production/README.md) (10 pamoka) — ši pamoka tiesiogiai remiasi joje išmoktais dalykais.

Taip pat reikės:

- **Azure prenumeratos** ir **Microsoft Foundry projekto**, kuriame įdiegtas bent vienas pokalbių modelis.
- **Azure CLI**, prijungtos prie projekto katalogo, ir projekte priskirto vaidmens **Foundry User**. Vadovaukitės [kurso sąrankos ir prisijungimo patikromis](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ir saugyklos paketus [`requirements.txt`](../../../requirements.txt).

Visam bloknotui pakanka vieno diegimo ir atmintyje saugomų strategijų duomenų. Jei norite išbandyti dvi maršrutizavimo pakopas, nustatykite `AZURE_AI_SMALL_MODEL` ir `AZURE_AI_LARGE_MODEL` į tikruosius to paties projekto diegimų pavadinimus. Jei norite naudoti pasirenkamą Azure AI Search, pateikite ir `AZURE_SEARCH_SERVICE_ENDPOINT`, ir tik skaitymui skirtą užklausų raktą, esantį `AZURE_SEARCH_API_KEY`. Esamame indekse (`contoso-policies` arba `AZURE_SEARCH_INDEX_NAME`) turi būti ieškomo strategijų teksto, kuris būtų pateikiamas gaunamame `content` lauke. Bloknotas atlieka užklausas indeksui, tačiau jo nesukuria ir neužpildo.

## Nuo prototipo iki gamybinės aplinkos: kas iš tikrųjų keičiasi

Prototipo agento ir gamybinio agento pagrindinis ciklas toks pat — samprotauti, iškviesti įrankius, atsakyti. Keičiasi viskas, kas apgaubia šį ciklą. Modelis sudaro gal 20 % gamybinio agento; likusius 80 % sudaro veiklos karkasas.

| Sritis | Prototipas | Gamybinė aplinka |
| --- | --- | --- |
| **Priegloba** | Veikia jūsų bloknote | Veikia kaip priglobta paslauga, kurios versijos valdomos, o naujinimai diegiami etapais |
| **Tapatybė** | Jūsų `az login` prieigos raktas | Valdoma tapatybė su ribotomis RBAC teisėmis |
| **Būsena** | Saugojama atmintyje, prarandama paleidus iš naujo | Išorinė (gijų saugykla, atminties paslauga) |
| **Gedimai** | Matote klaidos seką | Pakartotiniai bandymai, atsarginiai variantai, nepavykusių pranešimų eilė, įspėjimai |
| **Išlaidos** | „Tai vos keli centai“ | Sekamos kiekvienai užklausai, parenkamos, spartinamos, ribojamos biudžetu |
| **Kokybė** | Įvertinate rezultatą akimis | Automatiškai įvertinama prieš kiekvieną leidimą |
| **Patikimumas** | Patvirtinate kiekvieną veiksmą | Strategija ir žmogaus įtraukimas rizikingiems veiksmams |

Turėkite šią lentelę omenyje. Kiekvienas tolesnis skyrius susijęs su viena iš jos eilučių.

## Agentų diegimo šablonai

Naudosite tris šablonus, dažnai juos derindami.

Prieš pasirinkdami gamybinę vykdymo aplinką, peržiūrėkite [02 pamokoje pateiktą trumpą Microsoft agentų tipų apžvalgą](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Rinkitės Foundry raginimo agentą, jei pakanka modelio, instrukcijų ir įrankių, o priglobtą agentą – jei reikia jūsų sistemos karkaso, būsenos, tarpinės programinės įrangos ar kelių agentų orkestravimo. Raginimo agentas su Microsoft Copilot vykdymo aplinka (peržiūros versija) suteikia valdomas kelių etapų failų, įrankių ir įgūdžių funkcijas, tačiau Microsoft nerekomenduoja šios peržiūros versijos naudoti gamybiniams darbo krūviams. Vykdymo aplinka yra raginimo agento pasirinkimas, o ne atskiras agento tipas.

### 1. Kliento aplinkoje veikiantys agentai

Agento objektas veikia *jūsų* programos procese. Jūsų kodas tiesiogiai iškviečia modelio teikėją; samprotavimo ciklas vykdomas jūsų paslaugoje. Taip veikė visi ankstesnėse pamokose sukurti agentai.

- **Naudokite, kai** reikia visiškai valdyti ciklą, naudoti pasirinktinę tarpinę programinę įrangą arba įterpti agentą į esamą vidinės sistemos tarnybą.
- **Kompromisas**: mastelio didinimu, būsena ir atsparumu rūpinatės patys.

### 2. Priglobti agentai (Foundry Agent Service)

Supakuokite savo agento kodą ir sistemos karkasą į konteinerį. Jūsų kodas valdo samprotavimo ciklą ir orkestravimą; Foundry paleidžia konteinerį ir suteikia galinį punktą, tapatybę, mastelio keitimą bei stebėseną. Tai skiriasi nuo raginimo agento, kurio orkestravimą taip pat valdo Foundry.

- **Naudokite, kai** reikia savo sistemos karkaso, būsenos, tarpinės programinės įrangos ar kelių agentų orkestravimo ir norite, kad prieglobą valdytų Foundry.
- **Kompromisas**: vis tiek prižiūrite agento logiką ir priklausomybes, nors prieglobą valdo Foundry.

### 3. Agentų darbo eigos

Keli agentai (ir įrankiai) sujungiami į aiškų valdymo srautą turintį grafą — nuoseklius veiksmus, šakojimą, žmogaus patvirtinimo mazgus ir patikimus kontrolinius taškus, kuriuose procesas gali būti pristabdytas ir tęsiamas. Tai Microsoft Agent Framework **Workflows** funkcija, pritaikyta didelio masto diegimui.

- **Naudokite, kai** vienai užduočiai atlikti reikia kelių specializuotų agentų arba viduryje būtinas patvirtinimo etapas.
- **Kompromisas**: daugiau komponentų, todėl reikia orkestravimo lygmens stebėsenos.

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

Agento diegimas nėra vienkartinis `push`. Tai ciklas, labai panašus į programinės įrangos leidimo ciklą, nes būtent toks jis ir yra.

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

Pagrindinė mintis, perimta iš [10 pamokos](../10-ai-agents-production/README.md): **vertinimas neprisijungus yra privalomas etapas, o ne mintis po laiko.** Nauja agento versija išleidžiama tik tada, jei atitinka jūsų vertinimo slenksčius. Tada stebėsena prisijungus grąžina tikro pasaulio klaidas į neprisijungus atliekamų bandymų rinkinį. Štai ir visas ciklas.

## Mastelio keitimo strategijos

Agento mastelio keitimas skiriasi nuo būsenos neturinčios žiniatinklio API mastelio keitimo, nes kiekviena užklausa gali sukelti kelis brangius modelio ir įrankių iškvietimus. Didžiąją apkrovos dalį padeda suvaldyti keturi metodai.

**Būsenos neturintis užklausų apdorojimas.** Procesų atmintyje nesaugokite kiekvieno naudotojo būsenos. Pokalbių gijas saugokite Foundry gijų saugykloje arba atminties paslaugoje, kad bet kuris egzempliorius galėtų apdoroti bet kurią užklausą. Taip galima keisti mastelį horizontaliai — pridėti egzempliorių ir nenaudoti lipniųjų seansų.

**Modelių parinkimas.** Ne kiekvienai užklausai reikia pajėgiausio (ir brangiausio) modelio. Paprastas užklausas — ketinimų klasifikavimą, trumpus faktinius atsakymus — nukreipkite į mažą, greitą modelį, o didelį modelį palikite tikram samprotavimui. Foundry **Model Router** gali tuo pasirūpinti už jus arba galite patys įdiegti nesudėtingą klasifikatorių. Laboratoriniame darbe sukursite savąją versiją.

**Atsakymų spartinimas.** Daug palaikymo užklausų yra beveik vienodos („kaip iš naujo nustatyti slaptažodį?“). Dažnai užduodamų klausimų atsakymus saugokite talpykloje ir pateikite jų neteikdami užklausos modeliui. Net ir vidutinis talpyklos pataikymų dažnis reikšmingai sumažina išlaidas ir delsą.

**Lygiagretumas ir apkrovos ribojimas.** Modelių teikėjai taiko spartos apribojimus. Ribokite lygiagrečių užklausų skaičių, pakartokite bandymus didindami laukimo laiką eksponentiškai ir tvarkykite klaidas tinkamai (į eilę įtrauktas atsakymas „tuoj tuo pasirūpinsime“ geriau nei 500 klaida).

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

Negalite valdyti to, ko nematote. Kaip aptarta 10 pamokoje, Microsoft Agent Framework savaime generuoja **OpenTelemetry** sekimo duomenis — kiekvienas modelio iškvietimas, įrankio naudojimas ir orkestravimo veiksmas tampa intervalu. Gamybinėje aplinkoje eksportuokite šiuos intervalus į Microsoft Foundry (arba bet kurią su OTel suderinamą vidinę sistemą), kad galėtumėte:

- Išsamiai atsekti vieną kliento skundą per visus modelio ir įrankių iškvietimus.
- Stebėti p50/p95 delsą ir kiekvienos užklausos išlaidas laikui bėgant.
- Gauti įspėjimus apie klaidų dažnio šuolius ir neįprastas išlaidas dar prieš tai pastebint naudotojams (arba finansų komandai).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Tokie atributai kaip `customer.tier` ir `routed.model` paverčia sekimo duomenų gausą atsakomais klausimais („ar įmonių klientai pernelyg dažnai nukreipiami į mažąjį modelį?“).

## Išlaidų optimizavimas

Gamybinių agentų išlaidas daugiausia lemia žetonai. Trys svarbiausi veiksniai, išdėstyti pagal poveikį:

1. **Pasirinkite tinkamo dydžio modelį.** Mažas modelis, atitinkantis vertinimo slenkstį, beveik visada kainuoja mažiau už didelį modelį, kuris irgi jį atitinka. Vertinimu *įrodykite*, kad mažo modelio pakanka, užuot atsargumo sumetimais iškart pasirinkę didžiausią.
2. **Maršrutizuokite pagal sudėtingumą.** Kaip minėta anksčiau — už didelio modelio naudojimą mokėkite tik tada, kai užklausai reikia didelio modelio samprotavimo gebėjimų.
3. **Intensyviai naudokite talpyklą.** Pigiausias modelio iškvietimas yra tas, kurio visai neatliekate.

Vertinimo vartai ir išlaidų kontrolė yra ta pati disciplina, vertinama iš dviejų pusių: vertinimas nurodo *kokybės ribą*, o maršrutizavimas ir spartinimas padeda kiek įmanoma priartinti išlaidas prie šios ribos.

## Įmonių diegimo aspektai

**Valdymas.** Priglobti agentai paveldi Foundry RBAC, turinio saugos ir audito žurnalų funkcijas. Kiekvienam agentui priskirkite valdomą tapatybę ir tik būtiniausias teises — tik skaitymo prieigą prie žinių bazės, apribotą prieigą prie bilietų sistemos API ir nieko daugiau.

**Žmogaus įtraukimas į procesą.** Kai kurie veiksmai yra pernelyg svarbūs, kad juos būtų galima visiškai automatizuoti — pinigų grąžinimas, paskyros ištrynimas, perdavimas teisės skyriui. Microsoft Agent Framework palaiko įrankius, kuriems **reikia patvirtinimo**: agentas pasiūlo veiksmą, jo vykdymas pristabdomas, žmogus jį patvirtina arba atmeta, o darbo eiga tęsiama. Šią pagrindinę funkciją matėte [6 pamokoje](../06-building-trustworthy-agents/README.md); čia ją įdiegsite.

**MCP gamybinėje aplinkoje.** [MCP](../11-agentic-protocols/README.md) leidžia agentui naudoti išorinius įrankius per standartinę sąsają. Gamybinėje aplinkoje laikykite kiekvieną MCP serverį nepatikima riba: fiksuokite serverio versiją, vykdykite jį su apribota tapatybe, tikrinkite jo išvestį ir niekada neatskleiskite jam slaptųjų duomenų. MCP serveris yra priklausomybė, o priklausomybės atnaujinamos, audituojamos ir ribojamos.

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

Šios trys diagramos — kūrimo, diegimo ir vykdymo — vaizduoja tą patį agentą trimis jo gyvavimo etapais. Toliau pateiktame laboratoriniame darbe jį sukursite.

## Praktinis laboratorinis darbas: gamybinei aplinkai parengtas klientų aptarnavimo agentas

Atidarykite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ir atlikite užduotis nuo pradžios iki pabaigos. Sukursite **„Contoso“ klientų aptarnavimo agentą**, kuriame įdiegtos visos gamybinės aplinkos funkcijos:

1. **Įrankių iškvietimas** — užsakymo būsenos paieška ir palaikymo bilietų atidarymas.
2. **RAG** — atsakymai į klausimus apie strategijas iš žinių bazės (Azure AI Search, o jei Search išteklius nepasiekiamas, naudojama atsarginė duomenų saugykla atmintyje, kad bloknotas veiktų).
3. **Atmintis** — kliento įsiminimas per kelis pokalbio etapus.
4. **Modelių parinkimas** — sudėtingumo klasifikatorius nukreipia kiekvieną užklausą į mažą arba didelį modelį.
5. **Atsakymų spartinimas** — į pasikartojančius klausimus atsakoma iš talpyklos.
6. **Žmogaus patvirtinimas** — grąžinant sumą, viršijančią nustatytą ribą, procesas pristabdomas, kol žmogus patvirtins.
7. **Vertinimo grandinė** — nedidelis neprisijungus vykdomų bandymų rinkinys įvertina agentą ir tampa išleidimo vartais.
8. **Stebėsena** — kiekviena užklausa sekama naudojant OpenTelemetry.

### Apžvalga

Bloknotas sudarytas taip, kad kiekviena gamybinės aplinkos funkcija pateikiama atskirame, vykdyti parengtame skyriuje. Svarbiausia jo dalis — užklausų apdorojimo priemonė, jungianti maršrutizavimą ir spartinimą:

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

Išleidimą saugantys vertinimo vartai atrodo taip:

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

Atidžiai perskaitykite kiekvieną eilutę — bloknote pagrindinės funkcijos pateikiamos sąmoningai paprastai, kad niekas nebūtų paslėpta po sistemos karkaso iškvietimu.

## Įdiegto agento tikrinimas dūmų testais

Pirmiau aprašyti vertinimo vartai veikia *neprisijungus* su jūsų agento objektu. Įdiegus agentą kaip priglobtą agentą, reikia atlikti dar vieną, dar pigesnį patikrinimą: **ar įdiegtas galinis punktas iš tikrųjų atsako?**

Sėkmingas diegimas įrodo tik tai, kad valdymo plokštuma priėmė apibrėžtį — tai neįrodo, kad agentas atsako. Trūkstama priklausomybė, netinkamas modelio maršrutizavimas ar pasibaigęs ryšio galiojimo laikas gali lemti, kad diegimas bus pažymėtas žaliai, bet nieko negrąžins. **Dūmų testas** tai aptinka per kelias sekundes, atliekamas po kiekvieno diegimo ir nekainuoja tiek, kiek išsamus vertinimas.

Šioje saugykloje pateikiamas paruoštas naudoti dūmų testų konvejeris, sukurtas naudojant [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) „GitHub“ veiksmą:

- **Katalogas** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) yra pateiktos „Contoso“ palaikymo agento užklausos ir teiginiai (pagrįsti politikos atsakymai, užsakymo paieška, atsakymai į temą ir kelių ėjimų gijos nuoseklumas). Kitų pamokų agentų katalogai yra šalia — žr. [`tests/README.md`](../tests/README.md).
- **Darbo eiga** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prisijungia naudodama „Azure OIDC“ ir kiekvieną užklausą siunčia agento „Responses“ galiniam punktui, o užduotis nepavyksta, jei bent vienas teiginys nepasitvirtina.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Paleiskite ją **Actions** skirtuke, kai agentas jau bus įdiegtas, nurodydami „Foundry“ projekto galinį punktą ir agento pavadinimą. Federacinė tapatybė iškviečia galinį punktą nekeisdama agento: suteikite jai **Foundry Agent Consumer** vaidmenį agente arba projekte, jei norite išbandyti kelis agentus. Įsivaizduokite sluoksnius kaip piramidę: dūmų testai (ar pasiekiamas ir atsako?) vykdomi po kiekvieno diegimo, autonominis vertinimas (ar pakankamai geras, kad būtų galima išleisti?) — prieš perkeliant į kitą etapą, o tiesioginis vertinimas (kaip jam sekasi realiomis sąlygomis?) vykdomas nuolat.

## Žinių patikrinimas

Prieš pereidami prie užduoties, patikrinkite, ar supratote medžiagą.

**1. Apytiksliai kokią gamybinio agento dalį sudaro „modelis“ ir kas sudaro likusią dalį?**

<details>
<summary>Atsakymas</summary>

Modelis sudaro mažesniąją sistemos dalį — dažnai nurodoma, kad apie 20 %. Likusi dalis yra veikimo pagrindas: priegloba ir versijų valdymas, tapatybė ir RBAC, išorinė būsena, klaidų valdymas, sąnaudų stebėjimas, vertinimas ir žmogaus dalyvavimą užtikrinančios kontrolės priemonės. Perėjimas prie gamybinės aplinkos daugiausia reiškia visko, kas yra *aplink* samprotavimo ciklą, sukūrimą.
</details>

**2. Kada rinktumėtės priglobtą agentą, o ne kliento priglobtą agentą?**

<details>
<summary>Atsakymas</summary>

Rinkitės priglobtą agentą, jei norite naudoti savo karkasą ir samprotavimo ciklą, o „Foundry“ valdytų konteinerių prieglobą, galinį punktą, mastelio keitimą, tapatybę ir stebimumą. Savo kodą ir priklausomybes vis tiek prižiūrėsite jūs. Rinkitės kliento priglobtą agentą, kai šis kodas turi veikti jūsų programos procese; rinkitės raginimo agentą, jei norite, kad „Foundry“ valdytų ir orkestravimą.
</details>

**3. Kodėl keičiamo mastelio agentas savo proceso atmintyje turi būti be būsenos?**

<details>
<summary>Atsakymas</summary>

Kad bet kuris egzempliorius galėtų apdoroti bet kurią užklausą, o tai leidžia horizontaliai keisti mastelį nenaudojant seansų susiejimo su konkrečiu serveriu. Kiekvieno naudotojo pokalbio būsena saugoma išorėje, gijų saugykloje arba atminties tarnyboje. Jei būsena būtų proceso atmintyje, ją prarastumėte paleidę procesą iš naujo ir negalėtumėte laisvai paskirstyti apkrovos.
</details>

**4. Kokią problemą sprendžia modelio maršrutizavimas ir kaip jis susijęs su vertinimu?**

<details>
<summary>Atsakymas</summary>

Maršrutizavimas paprastas užklausas siunčia mažam, nebrangiam ir greitam modeliui, o didelį modelį pasilieka tikram samprotavimui — taip kontroliuojama ir delsa, ir sąnaudos. Jis susijęs su vertinimu, nes vertinimas *įrodo*, kad mažas modelis pakankamai gerai apdoroja tam tikros klasės užklausas — maršrutizavimas be vertinimo tėra spėlionė.
</details>

**5. Kas yra „vertinimo vartai“ ir kur jie yra gyvavimo cikle?**

<details>
<summary>Atsakymas</summary>

Vertinimo vartai vykdo autonominį testų rinkinį su nauja agento versija ir blokuoja diegimą, jei sėkmingų testų dalis nesiekia nustatytos ribos. Gyvavimo cikle jie yra tarp „versijos“ ir „diegimo“ etapų, todėl kokybė tampa būtina išleidimo sąlyga, o ne tuo, ką tikrinate jau išleidę.
</details>

**6. Kodėl gamybinėje aplinkoje MCP serverį reikia laikyti nepatikima riba?**

<details>
<summary>Atsakymas</summary>

Nes tai išorinė priklausomybė, į kurią kreipiasi jūsų agentas. Turėtumėte užfiksuoti jos versiją, vykdyti ją su ribotų teisių tapatybe, tikrinti jos išvestis, riboti užklausų dažnį ir niekada neatskleisti jai paslapčių — laikytis tokių pačių taisyklių kaip ir su bet kuria trečiosios šalies priklausomybe. Jos išvestys naudojamos agento samprotavimui, todėl nepatikrėtas pasitikėjimas kelia saugumo riziką.
</details>

**7. Kuris vienas pakeitimas paprastai labiausiai sumažina gamybinio agento sąnaudas ir kodėl?**

<details>
<summary>Atsakymas</summary>

Tinkamo dydžio modelio pasirinkimas — naudoti mažiausią modelį, kuris vis dar įveikia vertinimo vartus. Sąnaudas daugiausia lemia žetonai, o kokybės reikalavimus atitinkantis mažesnis modelis beveik visada kainuoja mažiau nei didesnis. Spartinančioji atmintinė ir maršrutizavimas dar labiau sumažina sąnaudas, tačiau tinkamo bazinio modelio pasirinkimas turi didžiausią tiesioginį poveikį.
</details>

**8. Kokį vaidmenį stebimume atlieka sekų atributai, tokie kaip `customer.tier` ir `routed.model`?**

<details>
<summary>Atsakymas</summary>

Jie paverčia neapdorotas sekas atsakomais verslo klausimais. Be atributų matote tik sekų sieną; su jais galite klausti: „Ar įmonių klientai per dažnai nukreipiami į mažąjį modelį?“ arba „Kuris modelis apdoroja lėčiausias mūsų užklausas?“ Atributai leidžia skaidyti telemetrijos duomenis pagal jūsų veiklai svarbius aspektus.
</details>

## Užduotis

Paimkite laboratoriniame darbe sukurtą klientų aptarnavimo agentą ir pritaikykite jį konkrečiam scenarijui: **SaaS bendrovės prenumeratos atsiskaitymų palaikymo agentui.**

Jūsų darbe turi būti:

1. **Pakeiskite įrankius** atsiskaitymams pritaikytais įrankiais: `get_subscription_status`, `get_invoice` ir `issue_credit` (kreditams, viršijantiems 50 $, reikia žmogaus patvirtinimo).
2. **Pridėkite tris RAG dokumentus**, kuriuose aprašyta bendrovės pinigų grąžinimo politika, atsiskaitymo ciklas ir prenumeratos atšaukimo politika.
3. **Išplėskite vertinimo rinkinį** iki bent aštuonių atvejų, įskaitant bent du atvejus, kuriuose *turėtų* būti taikomas žmogaus patvirtinimo kelias, ir patvirtinkite, kad jūsų vertinimo vartai teisingai nurodo sėkmingą arba nesėkmingą rezultatą.
4. **Pridėkite vieną sąnaudų ataskaitą**: paleidę agentą su dešimčia įvairių užklausų, išveskite, kiek jų buvo nukreipta į mažąjį modelį, kiek — į didįjį modelį ir kiek aptarnauta iš spartinančiosios atmintinės.

Parašykite trumpą pastraipą („markdown“ langelyje), paaiškindami, kokią modelio maršrutizavimo taisyklę pasirinkote ir kaip ją patikrintumėte naudodami realų srautą. Vieno teisingo atsakymo nėra — vertinama, ar gamybinės aplinkos aspektai nuosekliai susieti.

## Santrauka

Šioje pamokoje, naudodami „Microsoft Foundry“, perkėlėte agentą iš prototipo į gamybinę aplinką:

- Perėjimas prie gamybinės aplinkos daugiausia susijęs su **veikimo pagrindu**, kuris apgaubia modelį — priegloba, tapatybe, būsena, klaidų valdymu, sąnaudomis, kokybe ir pasitikėjimu.
- Susipažinote su trimis **diegimo šablonais** — kliento priglobtais agentais, priglobtais agentais ir agentų darbo eigomis — ir sužinojote, kada kiekvieną jų rinktis.
- Perėjote **agento gyvavimo ciklą**, kuriame autonominis **vertinimas veikia kaip išleidimo vartai**, o tiesioginio veikimo stebimumo duomenys grąžina informaciją apie klaidas į testų rinkinį.
- Pritaikėte **mastelio keitimo strategijas** — projektavimą be būsenos, modelių maršrutizavimą, spartinimą ir ribotą lygiagretumą — ir susiejote jas su **sąnaudų optimizavimu**.
- Integravote **įmonėms skirtas kontrolės priemones**: RBAC, žmogaus patvirtinimą ir saugų MCP integravimą gamybinėje aplinkoje.
- Sukūrėte **gamybinei aplinkai paruoštą klientų aptarnavimo agentą**, kurio vykdomas kodas susieja visus šiuos aspektus.

Kitoje pamokoje keliausite priešinga kryptimi: užuot didinę agentų mastelį debesyje, perkelsite juos *į* vieną kūrėjo kompiuterį ir vykdysite visiškai lokaliai.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">„Microsoft Foundry“ dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">„Microsoft Foundry Agent Service“ apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">„Microsoft Agent Framework“</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">„Model Router“ „Microsoft Foundry“ platformoje</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">„Azure AI Search“</a>
- <a href="https://opentelemetry.io/" target="_blank">„OpenTelemetry“</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">„AI Smoke Test“ „GitHub“ veiksmas</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Modelio konteksto protokolas (MCP)</a>

## Ankstesnė pamoka

[Kompiuterio valdymo agentų (CUA) kūrimas](../15-browser-use/README.md)

## Kita pamoka

[Lokalių DI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->