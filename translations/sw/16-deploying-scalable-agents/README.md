# Kutekeleza Mawakala Wanaoweza Kupanuliwa kwa Microsoft Foundry

![Kutekeleza Mawakala Wanaoweza Kupanuliwa](../../../translated_images/sw/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hadi kufikia hatua hii ya kozi, umeunda mawakala wanaoendeshwa kwenye kompyuta yako ya mkononi, ndani ya daftari, na kuendeshwa na `az login` na vigezo vichache vya mazingira. Hiyo ndiyo njia sahihi kabisa ya kujifunza. Lakini si njia sahihi ya kuendesha wakala ambaye maelfu ya wateja wanamtegemea saa 9 alfajiri.

Somo hili linahusu pengo kati ya "inafanya kazi kwenye mashine yangu" na "inafanya kazi kwa kutegemewa na kwa gharama nafuu katika mazingira ya uzalishaji." Tunaziba pengo hilo kwa kutumia **Microsoft Foundry** na **Microsoft Foundry Agent Service**, na tunafanya hivyo kwa kujenga wakala halisi wa usaidizi kwa wateja aliye na zana, urejeshaji wa taarifa, kumbukumbu, tathmini na ufuatiliaji.

## Utangulizi

Somo hili litashughulikia:

- Tofauti kati ya **wakala wa mfano** na **wakala aliyetekelezwa**, na kwa nini mabadiliko hayo yanahusu hasa kila kitu *kinachozunguka* modeli.
- **Miundo ya utekelezaji** ya mawakala: inayopangishwa na mteja, inayopangishwa na huduma (Mawakala Waliopangishwa), na inayoratibiwa kupitia mtiririko wa kazi.
- Mzunguko wa maisha wa **wakala** kwenye Microsoft Foundry — kuunda, kuweka matoleo, kutekeleza, kutathmini, kuchunguza na kustaafisha.
- **Mikakati ya kuongeza uwezo**: uelekezaji wa modeli, akiba ya majibu, ushindani wa maombi na usanifu usiohifadhi hali.
- **Uchunguzi** kwa kutumia OpenTelemetry na ufuatiliaji wa Foundry.
- **Uboreshaji wa gharama** kupitia uteuzi wa modeli, uelekezaji na vizingiti vya tathmini.
- **Mambo ya kuzingatia katika biashara**: utawala, idhini ya binadamu na kuendesha seva za MCP kwa usalama katika mazingira ya uzalishaji.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kuchagua muundo sahihi wa utekelezaji kwa mzigo fulani wa kazi wa wakala.
- Kutekeleza wakala kwenye Microsoft Foundry Agent Service ili awe na matoleo, atawaliwe na aweze kuchunguzwa.
- Kuweka ufuatiliaji wa wakala na kuunganisha mtiririko wa tathmini unaotekelezwa kabla ya kila toleo.
- Kutumia uelekezaji wa modeli na akiba ya majibu ili kudhibiti muda wa kusubiri na gharama kadiri matumizi yanavyoongezeka.
- Kuongeza kizuizi cha idhini ya binadamu kwa vitendo vyenye hatari kubwa na kuunganisha seva ya MCP kwa njia salama kwa uzalishaji.

## Mahitaji ya Awali

Somo hili linadhania kuwa umekamilisha masomo yaliyotangulia na una ujuzi wa:

- Kujenga mawakala kwa kutumia [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Somo la 14).
- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [RAG ya Kiwakala](../05-agentic-rag/README.md) (Somo la 5).
- [Kumbukumbu ya Wakala](../13-agent-memory/README.md) (Somo la 13) na [Itifaki za Kiwakala / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- [Uchunguzi na Tathmini](../10-ai-agents-production/README.md) (Somo la 10) — somo hili linajengwa moja kwa moja juu yake.

Utahitaji pia:

- Usajili wa **Azure** na mradi wa **Microsoft Foundry** ulio na angalau modeli moja ya gumzo iliyotekelezwa.
- Azure CLI **ikiwa umeingia** kwenye saraka ya mradi, na una jukumu la **Foundry User** kwenye mradi. Fuata [maelekezo ya usanidi wa kozi na ukaguzi wa kuingia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ na vifurushi vilivyo kwenye hazina [`requirements.txt`](../../../requirements.txt).

Utekelezaji mmoja na data ya sera iliyo kwenye kumbukumbu ya muda vinatosha kwa daftari zima. Ili kujaribu viwango viwili vya uelekezaji, weka `AZURE_AI_SMALL_MODEL` na `AZURE_AI_LARGE_MODEL` kwenye majina halisi ya utekelezaji katika mradi uleule, kwa mfano `gpt-6-luna` kwa kiwango kidogo na `gpt-5-mini` kwa kiwango kikubwa. Angalia [ratiba ya kusitishwa kwa modeli za Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kabla ya kufanya uchaguzi. Kwa Azure AI Search ya hiari, toa zote mbili `AZURE_SEARCH_SERVICE_ENDPOINT` na ufunguo wa kuuliza maswali wa kusoma pekee katika `AZURE_SEARCH_API_KEY`. Faharasa iliyopo (`contoso-policies`, au `AZURE_SEARCH_INDEX_NAME`) lazima iwe na maandishi ya sera yanayoweza kutafutwa na kuyarejesha katika sehemu inayoweza kurejeshwa `content` . Daftari huuliza maswali kwenye faharasa; haliundi wala kuijaza.

## Kutoka kwa Mfano wa Awali hadi Uzalishaji: Nini Hasa Hubadilika

Wakala wa mfano wa awali na wakala wa uzalishaji hushiriki mzunguko uleule wa msingi — kufikiri, kuita zana na kujibu. Kinachobadilika ni kila kitu kinachozunguka mzunguko huo. Modeli huenda ikachangia 20% tu ya wakala wa uzalishaji; 80% iliyobaki ni muundo wa uendeshaji.

| Jambo la kuzingatia | Mfano wa awali | Uzalishaji |
| --- | --- | --- |
| **Upangishaji** | Huendeshwa kwenye daftari lako | Huendeshwa kama huduma iliyopangishwa, yenye matoleo na kutolewa kwa awamu |
| **Utambulisho** | Tokeni yako ya `az login` tokeni | Utambulisho unaosimamiwa wenye RBAC yenye upeo maalum |
| **Hali** | Huhifadhiwa kwenye kumbukumbu ya muda, hupotea mfumo unapowashwa upya | Huhamishiwa kwenye mfumo wa nje (hifadhi ya thread, huduma ya kumbukumbu) |
| **Hitilafu** | Unaona ufuatiliaji wa hitilafu | Majaribio mapya, njia mbadala, foleni ya ujumbe ulioshindwa na arifa |
| **Gharama** | "Ni senti chache tu" | Hufuatiliwa kwa kila ombi, huelekezwa, huwekwa kwenye akiba na kupangiwa bajeti |
| **Ubora** | Unakagua matokeo kwa macho | Hutathminiwa kiotomatiki kabla ya kila toleo |
| **Uaminifu** | Unaidhinisha kila kitendo | Sera + binadamu katika mzunguko kwa vitendo hatari |

Kumbuka jedwali hili. Kila sehemu hapa chini inahusiana na mojawapo ya safu hizi.

## Miundo ya Utekelezaji wa Mawakala

Kuna miundo mitatu utakayotumia, mara nyingi kwa pamoja.

Kabla ya kuchagua mazingira ya uendeshaji wa uzalishaji, linganisha [aina za mawakala wa Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Chagua wakala wa kidokezo wa Foundry ikiwa modeli, maagizo na zana vinatosha, au wakala aliyopangishwa ikiwa unahitaji mfumo wako mwenyewe, hali, programu za kati au uratibu wa mawakala wengi. Wakala wa kidokezo wenye mfumo wa uendeshaji wa Microsoft Copilot (hakikisho) huongeza usimamizi wa kazi za faili, zana na ujuzi za hatua nyingi, lakini Microsoft haipendekezi hakikisho hili kwa mizigo ya kazi ya uzalishaji. Mfumo huo wa uendeshaji ni chaguo la uendeshaji kwa wakala wa kidokezo, si aina tofauti ya wakala.

### 1. Mawakala Wanaopangishwa na Mteja

Kitu cha wakala hukaa ndani ya *mchakato wa* programu yako. Msimbo wako huita mtoa modeli moja kwa moja; mzunguko wa kufikiri huendeshwa katika huduma yako. Hivi ndivyo masomo yote yaliyotangulia yalivyofanya.

- **Itumie wakati** unapohitaji udhibiti kamili wa mzunguko, programu maalum za kati, au unapopachika wakala ndani ya mfumo wa nyuma uliopo.
- **Hasara yake**: ni kwamba unawajibika mwenyewe kwa kuongeza uwezo, hali na ustahimilivu.

### 2. Mawakala Waliopangishwa (Foundry Agent Service)

Pakia msimbo na mfumo wako wa wakala kwenye kontena. Msimbo wako unasimamia mzunguko wa kufikiri na uratibu; Foundry huendesha kontena na kutoa sehemu ya mwisho, utambulisho, kuongeza uwezo na uchunguzi. Hii ni tofauti na wakala wa kidokezo, ambapo Foundry pia husimamia uratibu.

- **Itumie wakati** unahitaji mfumo wako mwenyewe, hali, programu za kati au uratibu wa mawakala wengi huku upangishaji ukisimamiwa na Foundry.
- **Hasara yake**: ni kwamba bado unadumisha mantiki na vitegemezi vya wakala wako, ingawa Foundry inasimamia upangishaji.

### 3. Mitiririko ya Kazi ya Mawakala

Mawakala wengi (na zana) huunganishwa katika grafu yenye mtiririko wa udhibiti ulio wazi — hatua zinazofuatana, matawi, nodi za idhini ya binadamu na vituo vya ukaguzi vinavyodumu ambavyo vinaweza kusitishwa na kuendelezwa tena. Huu ni uwezo wa **Workflows** wa Microsoft Agent Framework unaotumika katika kiwango cha utekelezaji.

- **Itumie wakati** kazi moja inahusisha mawakala kadhaa waliobobea au inahitaji hatua ya idhini katikati.
- **Hasara yake**: ni vipengele vingi zaidi vinavyohusika; inahitaji uchunguzi katika kiwango cha uratibu.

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

## Mzunguko wa Maisha wa Wakala kwenye Microsoft Foundry

Kutekeleza wakala si jambo la mara moja `push`. Ni mzunguko, na unafanana sana na mzunguko wa kutolewa kwa programu kwa sababu ndivyo ulivyo hasa.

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

Wazo kuu, lililoendelezwa kutoka [Somo la 10](../10-ai-agents-production/README.md): **tathmini ya nje ya mfumo ni kizingiti, si jambo la kufikiria baadaye.** Toleo jipya la wakala halitolewi hadi litimize viwango vya tathmini yako. Kisha uchunguzi wa mtandaoni hurudisha hitilafu za ulimwengu halisi kwenye seti yako ya majaribio ya nje ya mfumo. Huo ndio mzunguko mzima.

## Mikakati ya Kuongeza Uwezo

Kuongeza uwezo wa wakala ni tofauti na kuongeza uwezo wa API ya wavuti isiyohifadhi hali, kwa sababu kila ombi linaweza kusababisha miito mingi ya modeli na zana yenye gharama kubwa. Mbinu nne ndizo hufanya kazi kubwa.

**Kushughulikia maombi bila kuhifadhi hali.** Usihifadhi hali ya kila mtumiaji kwenye kumbukumbu ya mchakato wako. Hifadhi mazungumzo ya thread kwenye hifadhi ya thread ya Foundry au huduma ya kumbukumbu ili mfano wowote uweze kushughulikia ombi lolote. Hii ndiyo inayokuwezesha kuongeza uwezo mlalo — kuongeza mifano bila kuhitaji vipindi vinavyobaki kwenye mfano uleule.

**Uelekezaji wa modeli.** Si kila ombi linahitaji modeli yako yenye uwezo mkubwa zaidi (na yenye gharama kubwa zaidi) ya modeli. Elekeza maombi rahisi — uainishaji wa dhamira, majibu mafupi ya kweli — kwenye modeli ndogo na ya haraka, na hifadhi modeli kubwa kwa hoja zinazohitaji kufikiri kwa kweli. Kipengele cha Foundry cha **Model Router** kinaweza kukufanyia hivyo, au unaweza kutekeleza kiainishaji chepesi wewe mwenyewe. Utaunda toleo la DIY kwenye maabara.

**Kuweka majibu kwenye akiba.** Maswali mengi ya usaidizi yanafanana sana ("ninawezaje kuweka upya nenosiri langu?"). Weka majibu ya maswali ya kawaida kwenye akiba na uyatoe bila kuita modeli kabisa. Hata kiwango cha wastani cha majibu yanayopatikana kwenye akiba hupunguza gharama na muda wa kusubiri kwa kiasi kikubwa.

**Ushindani wa maombi na udhibiti wa msongamano.** Watoa modeli wana vikomo vya kasi. Weka kikomo cha ushindani wa maombi, tumia majaribio mapya yenye muda wa kusubiri unaoongezeka kwa kasi ya kielelezo, na ushughulikie hitilafu kwa upole (jibu la foleni la "tunashughulikia" ni bora kuliko hitilafu ya 500).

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

## Uchunguzi katika Mazingira ya Uzalishaji

Huwezi kuendesha kitu usichoweza kuona. Kama ilivyoelezwa katika Somo la 10, Microsoft Agent Framework hutoa **OpenTelemetry** ufuatiliaji kiasili — kila mwito wa modeli, mwito wa zana na hatua ya uratibu huwa span. Katika mazingira ya uzalishaji, unasafirisha span hizo hadi Microsoft Foundry (au mfumo wowote unaooana na OTel) ili uweze:

- Kufuatilia malalamiko ya mteja mmoja kutoka mwanzo hadi mwisho kupitia kila mwito wa modeli na zana.
- Kufuatilia muda wa kusubiri wa p50/na p95 pamoja na gharama kwa kila ombi kwa muda.
- Kupokea arifa kuhusu ongezeko la kiwango cha hitilafu na hitilafu zisizo za kawaida za gharama kabla watumiaji wako (au timu yako ya fedha) hazijazigundua.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Sifa kama vile `customer.tier` na `routed.model` ndizo zinazobadilisha mkusanyiko wa ufuatiliaji kuwa maswali yanayoweza kujibiwa ("je, wateja wa biashara wanaelekezwa kwenye modeli ndogo mara nyingi mno?").

## Uboreshaji wa Gharama

Gharama katika mawakala wa uzalishaji hutokana hasa na tokeni. Kuna njia tatu kuu za kupunguza gharama, kwa mpangilio wa athari:

1. **Chagua modeli yenye ukubwa unaofaa.** Modeli ndogo inayopita kizingiti cha tathmini yako kwa kawaida huwa na gharama ndogo kuliko modeli kubwa inayopita pia. Tumia tathmini *kuthibitisha* kuwa modeli ndogo inatosha badala ya kuchagua modeli kubwa zaidi kwa tahadhari.
2. **Elekeza kulingana na utata.** Kama ilivyoelezwa hapo juu — lipa bei ya modeli kubwa kwa maombi yanayohitaji tu kufikiri kwa modeli kubwa.
3. **Tumia akiba kwa wingi.** Mwito wa modeli wa gharama nafuu zaidi ni ule usiofanyika kamwe.

Vizingiti vya tathmini na udhibiti wa gharama ni mbinu ileile inayotazamwa kwa mitazamo miwili: tathmini hukuambia kiwango cha chini cha *ubora*, na uelekezaji pamoja na akiba ya majibu hukuweka karibu iwezekanavyo na kiwango hicho cha chini cha *gharama* .

## Mambo ya Kuzingatia katika Utekelezaji wa Biashara

**Utawala.** Mawakala waliopangishwa hurithi RBAC, usalama wa maudhui na kumbukumbu za ukaguzi za Foundry. Mpe kila wakala utambulisho unaosimamiwa wenye ruhusa chache zaidi anazohitaji — ufikiaji wa kusoma pekee kwenye hazina ya maarifa, ufikiaji wenye upeo maalum kwenye API ya mfumo wa tiketi, na hakuna zaidi.

**Binadamu katika mzunguko.** Baadhi ya vitendo vina madhara makubwa mno kujiendesha kikamilifu — kutoa marejesho ya fedha, kufuta akaunti, kupeleka suala kwa timu ya sheria. Microsoft Agent Framework inasaidia zana zinazohitaji **idhini** : wakala anapendekeza kitendo, utekelezaji unasitishwa, binadamu anakubali au anakataa, kisha mtiririko wa kazi unaendelea. Uliona kipengele cha msingi katika [Somo la 6](../06-building-trustworthy-agents/README.md); hapa unakitekeleza.

**MCP katika uzalishaji.** [MCP](../11-agentic-protocols/README.md) huruhusu wakala wako kutumia zana za nje kupitia kiolesura sanifu. Katika uzalishaji, chukulia kila seva ya MCP kama mpaka usioaminika: bainisha toleo la seva, iendeshe kwa utambulisho wenye upeo maalum, thibitisha matokeo yake na usiwahi kuifichulia siri. Seva ya MCP ni tegemezi, na vitegemezi husasishwa kwa viraka, hukaguliwa na huwekewa vikomo vya kasi.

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

Michoro hiyo mitatu — ya uendelezaji, utekelezaji na uendeshaji — ni wakala yuleyule katika hatua tatu za maisha yake. Maabara inayofuata itakuongoza katika kuujenga.

## Maabara ya Vitendo: Wakala wa Usaidizi kwa Wateja Tayari kwa Uzalishaji

Fungua [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) na ufanye kazi nayo kuanzia mwanzo hadi mwisho. Utaunganisha **wakala wa usaidizi kwa wateja wa Contoso** ambaye amejumuisha vipengele vyote vya uzalishaji:

1. **Kuita zana** — kuangalia hali ya oda na kufungua tiketi za usaidizi.
2. **RAG** — kujibu maswali kuhusu sera kutoka kwenye hazina ya maarifa (Azure AI Search, pamoja na mbadala wa kumbukumbu ya muda ili daftari lifanye kazi bila rasilimali ya Search).
3. **Kumbukumbu** — kumkumbuka mteja katika zamu zote za mazungumzo.
4. **Uelekezaji wa modeli** — kiainishaji cha utata huelekeza kila ombi kwenye modeli ndogo au kubwa.
5. **Kuweka majibu kwenye akiba** — maswali yanayojirudia hujibiwa kutoka kwenye akiba.
6. **Idhini ya binadamu** — kila ombi la kurejesha fedha husitishwa ili kupata uamuzi, na marejesho yaliyo juu ya kiwango fulani hupelekwa kwa mtu ili yaidhinishwe.
7. **Mtiririko wa tathmini** — seti ndogo ya majaribio ya nje ya mfumo hupima wakala na hutumika kama kizingiti cha kutolewa.
8. **Uchunguzi** — ufuatiliaji wa OpenTelemetry kwa kila ombi.

### Mwongozo wa Hatua kwa Hatua

Daftari limepangwa ili kila kipengele cha uzalishaji kiwe sehemu inayojitegemea na inayoweza kuendeshwa. Kiini chake ni kishughulikia maombi kinachounganisha uelekezaji na akiba ya majibu:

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

Kizingiti cha tathmini kinacholinda toleo kinaonekana hivi:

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

Soma kila mstari — daftari linaweka vipengele vya msingi vidogo kimakusudi ili hakuna kitu kinachofichwa nyuma ya mwito wa mfumo.

## Kuthibitisha Wakala Aliyewekwa kwa Majaribio ya Smoke

Lango la tathmini lililo hapo juu huendesha *nje ya mtandao* dhidi ya kitu cha wakala wako. Mara tu wakala anapowekwa kama Hosted Agent, unahitaji ukaguzi mmoja zaidi, wa gharama nafuu zaidi: **je, mwisho wa huduma uliowekwa unajibu kweli?**

Kuweka wakala "kwa mafanikio" kunathibitisha tu kuwa control plane imekubali ufafanuzi — hakuthibitishi kuwa wakala anajibu. Kitegemezi kisichokuwepo, uelekezaji mbaya wa modeli, au muunganisho ulioisha muda wake unaweza kufanya deployment ionekane imefaulu huku isirudishe chochote. Jaribio la **smoke** hugundua hilo ndani ya sekunde, kwa kila deployment, bila gharama ya tathmini kamili.

Hifadhi hii ina mkondo wa majaribio ya smoke ulio tayari kutumika, uliojengwa kwa kutumia [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogi** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) ina vidokezo na madai ya uthibitisho kwa wakala wa usaidizi wa Contoso (majibu ya sera yanayotegemea vyanzo, utafutaji wa agizo, kubaki kwenye mada, na mwendelezo wa mazungumzo ya zamu nyingi). Katalogi za mawakala wa masomo mengine ziko pamoja nayo — tazama [`tests/README.md`](../tests/README.md).
- **Mtiririko wa kazi** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) huingia kwa Azure OIDC na kutuma kila kidokezo kwa POST kwenye Responses endpoint ya wakala, na husababisha kazi kushindwa ikiwa dai lolote la uthibitisho halitatimia.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Iendeshe kutoka kwenye kichupo cha **Actions** mara tu wakala wako anapowekwa, ukitoa endpoint ya mradi wako wa Foundry na jina la wakala. Utambulisho wa shirikisho hutumia endpoint bila kurekebisha wakala: mpe **Foundry Agent Consumer** kwa wakala, au kwa mradi ili kujaribu mawakala wengi. Fikiria tabaka hizi kama piramidi: majaribio ya smoke (inafikiwa na inajibu?) huendeshwa kwa kila deployment, tathmini ya nje ya mtandao (inafaa kutolewa?) hufanywa kabla ya kupandisha toleo, na tathmini ya mtandaoni (inafanyaje kazi katika matumizi halisi?) huendeshwa mfululizo.

## Jaribio la Maarifa

Jaribu uelewa wako kabla ya kuendelea na kazi uliyopewa.

**1. Kwa takriban kiasi gani cha wakala wa uzalishaji ni "modeli," na sehemu iliyobaki ni nini?**

<details>
<summary>Jibu</summary>

Modeli ni sehemu ndogo ya mfumo — mara nyingi inakadiriwa kuwa takriban 20%. Sehemu iliyobaki ni muundo wa kiutendaji: upangishaji na udhibiti wa matoleo, utambulisho na RBAC, hali iliyohamishwa nje, ushughulikiaji wa hitilafu, ufuatiliaji wa gharama, tathmini, na vidhibiti vinavyohusisha binadamu. Kuhamia uzalishaji kunahusu zaidi kujenga kila kitu *kinachozunguka* mzunguko wa kufikiri.
</details>

**2. Ni wakati gani ungechagua Hosted Agent badala ya wakala anayopangishwa na mteja?**

<details>
<summary>Jibu</summary>

Chagua Hosted Agent unapotaka kuendelea kutumia mfumo na mzunguko wako wa kufikiri huku Foundry ikisimamia upangishaji wa kontena, endpoint, upanuzi, utambulisho na uangalizi. Bado unadumisha msimbo na vitegemezi vyako. Chagua upangishaji wa mteja pale msimbo huo unapohitaji kubaki ndani ya mchakato wa programu yako; chagua prompt agent unapotaka Foundry isimamie uratibu pia.
</details>

**3. Kwa nini wakala unaoweza kupanuka lazima usihifadhi hali kwenye kumbukumbu ya mchakato wake?**

<details>
<summary>Jibu</summary>

Ili mfano wowote uweze kushughulikia ombi lolote, jambo linalowezesha upanuzi wa mlalo bila kudumisha vipindi vinavyonata. Hali ya mazungumzo ya kila mtumiaji huhamishiwa nje kwenye hifadhi ya thread au huduma ya kumbukumbu. Hali ingekuwa kwenye kumbukumbu ya mchakato, ungeipoteza mfumo unapowashwa upya na usingeweza kusambaza mzigo kwa uhuru.
</details>

**4. Uelekezaji wa modeli hutatua tatizo gani, na unahusianaje na tathmini?**

<details>
<summary>Jibu</summary>

Uelekezaji hutuma maombi rahisi kwa modeli ndogo, nafuu na ya haraka, na kuhifadhi modeli kubwa kwa hoja zinazohitaji kufikiri kweli; hivyo hudhibiti muda wa kusubiri na gharama. Unahusiana na tathmini kwa sababu tathmini ndiyo *inayothibitisha* kuwa modeli ndogo inatosha kwa aina fulani ya maombi — kuelekeza bila tathmini ni kubahatisha.
</details>

**5. "Lango la tathmini" ni nini, na liko wapi katika mzunguko wa maisha?**

<details>
<summary>Jibu</summary>

Lango la tathmini huendesha seti ya majaribio ya nje ya mtandao dhidi ya toleo jipya la wakala na huzuia deployment isipokuwa kiwango cha ufaulu kivuke kizingiti. Liko kati ya "toleo" na "deployment" katika mzunguko wa maisha, na kufanya ubora kuwa sharti la kutolewa badala ya jambo la kukagua baada ya kuzindua.
</details>

**6. Kwa nini seva ya MCP inapaswa kuchukuliwa kama mpaka usioaminika katika uzalishaji?**

<details>
<summary>Jibu</summary>

Kwa sababu ni kitegemezi cha nje ambacho wakala wako hukitumia. Unapaswa kubana toleo lake, kukiendesha kwa utambulisho wenye ruhusa finyu, kuthibitisha matokeo yake, kuweka kikomo cha kiwango cha maombi, na kamwe usifichue siri kwake — nidhamu ileile unayotumia kwa kitegemezi chochote cha mhusika mwingine. Matokeo yake huingia kwenye mchakato wa kufikiri wa wakala wako, kwa hiyo kuyaamini bila kuyathibitisha ni hatari ya usalama.
</details>

**7. Ni mabadiliko gani moja kwa kawaida huwa na athari kubwa zaidi kwa gharama ya wakala wa uzalishaji, na kwa nini?**

<details>
<summary>Jibu</summary>

Kuchagua modeli yenye ukubwa unaofaa — kutumia modeli ndogo zaidi ambayo bado inafaulu kwenye lango lako la tathmini. Gharama hutawaliwa na tokeni, na modeli ndogo inayofikia kiwango cha ubora kwa karibu kila mara huwa nafuu kuliko kubwa zaidi. Uakibishaji na uelekezaji hupunguza gharama zaidi, lakini kuchagua modeli msingi inayofaa kuna athari kubwa zaidi ya awali.
</details>

**8. Sifa za span kama `customer.tier` na `routed.model` zina jukumu gani katika uangalizi?**

<details>
<summary>Jibu</summary>

Huzigeuza trace ghafi kuwa maswali ya biashara yanayoweza kujibiwa. Bila sifa, una ukuta wa span; ukiwa nazo unaweza kuuliza "je, wateja wa biashara wanaelekezwa kwa modeli ndogo mara nyingi mno?" au "ni modeli gani inayoshughulikia maombi yetu ya polepole zaidi?" Sifa hukuwezesha kuchuja telemetry kwa vipimo muhimu kwa shughuli zako.
</details>

## Kazi Uliyopewa

Chukua wakala wa usaidizi kwa wateja kutoka kwenye maabara na uimarishe kwa hali maalum: **wakala wa usaidizi wa malipo ya usajili kwa kampuni ya SaaS.**

Uwasilishaji wako unapaswa:

1. **Badilisha zana** kwa zinazohusiana na malipo: `get_subscription_status`, `get_invoice`, na `issue_credit` (salio lililo juu ya $50 linahitaji idhini ya binadamu.).
2. **Ongeza nyaraka tatu za RAG** zinazohusu sera ya kurejesha fedha ya kampuni, mzunguko wa malipo na sera ya kughairi.
3. **Panua seti ya tathmini** iwe na angalau hali nane, zikiwemo angalau mbili ambazo *zinapaswa* kuanzisha njia ya idhini ya binadamu, na uthibitishe kuwa lango lako la tathmini linafaulu au kushindwa ipasavyo.
4. **Ongeza ripoti moja ya gharama**: baada ya kuendesha maombi kumi mchanganyiko kupitia wakala, chapisha ni mangapi yalipelekwa kwa modeli ndogo, mangapi kwa modeli kubwa, na mangapi yalihudumiwa kutoka kwenye akiba.

Andika aya fupi (kwenye kisanduku cha markdown) ikieleza kanuni ya uelekezaji wa modeli uliyochagua na jinsi utakavyoithibitisha kwa kutumia trafiki halisi. Hakuna jibu moja sahihi — tathmini itazingatia kama masuala ya uzalishaji yameunganishwa kwa njia thabiti.

## Muhtasari

Katika somo hili ulihamisha wakala kutoka kwenye mfano wa awali hadi uzalishaji kwa kutumia Microsoft Foundry:

- Hatua ya kuingia uzalishaji inahusu zaidi **muundo wa kiutendaji** unaouzunguka modeli — upangishaji, utambulisho, hali, ushughulikiaji wa hitilafu, gharama, ubora na uaminifu.
- Ulijifunza **miundo mitatu ya deployment** — upangishaji wa mteja, Hosted Agents na Agent Workflows — na wakati unaofaa kutumia kila mmoja.
- Ulipitia **mzunguko wa maisha wa wakala**, ambapo tathmini ya nje ya mtandao **hufanya kazi kama lango la kutolewa** na uangalizi wa mtandaoni hurudisha hitilafu kwenye seti ya majaribio.
- Ulitumia **mikakati ya upanuzi** — muundo usiohifadhi hali, uelekezaji wa modeli, uakibishaji na udhibiti wa idadi ya miunganisho — na kuihusisha na **uboreshaji wa gharama**.
- Uliunganisha **vidhibiti vya biashara**: RBAC, idhini inayohusisha binadamu na ujumuishaji salama wa MCP kwa uzalishaji.
- Ulijenga **wakala wa usaidizi kwa wateja ulio tayari kwa uzalishaji** unaounganisha masuala haya yote katika msimbo unaoweza kuendeshwa.

Somo linalofuata linachukua safari ya upande mwingine: badala ya kupanua mawakala hadi kwenye wingu, utawaleta *chini* kwenye mashine moja ya msanidi programu na kuwaendesha wote ndani ya mashine hiyo.

## Rasilimali za Ziada

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Muhtasari wa Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Uko tayari kuzindua?

Umeona muundo wa kiutendaji unaouzunguka wakala wa uzalishaji: miundo ya deployment, malango ya tathmini, uangalizi, vidhibiti vya gharama na ulinzi wa biashara. Masomo ya 17 na 18 yanaendeleza kozi hii kwa mawakala wa ndani na usalama wa mawakala. Kwa safari tofauti, kamili ya uzalishaji inayounganisha mbinu hizi zote kwenye wakala mmoja, tazama:

**[Kujenga Mawakala wa AI Kuanzia Sifuri Hadi Uzalishaji](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** imeundwa kufuatwa kwa mpangilio, kwa kutumia mfano mmoja: **wakala wa Kumwanzisha Msanidi Programu**. Humpitisha wakala huyo katika mzunguko mzima wa maisha:

- **Kubuni**, kisha **kujenga** kwa kutumia Microsoft Agent Framework.
- **Kutathmini** katika Microsoft Foundry, kwa kutumia wazo lilelile la lango la kutolewa ulilotumia katika somo hili.
- **Kuweka** kama wakala mwenyeji na kumwandaa kwa uzalishaji: usimamizi, kumbukumbu, kisanduku cha zana kupitia MCP na A2A.

Kozi hii inaunganisha masuala ya uzalishaji yaliyojadiliwa hapa kupitia mzunguko mzima wa maisha wa wakala mmoja.

## Somo Lililotangulia

[Kujenga Mawakala wa Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa AI wa Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->