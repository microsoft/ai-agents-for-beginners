# Kusambaza Mawakala Wanaoweza Kupanuka kwa Microsoft Foundry

![Kusambaza Mawakala Wanaoweza Kupanuka](../../../translated_images/sw/lesson-16-thumbnail.d78cace536bc5d50.webp)

Kufikia hatua hii ya kozi, umeunda mawakala wanaoendeshwa kwenye kompyuta yako ndogo, ndani ya daftari, wakitumia `az login` na vigezo vichache vya mazingira. Hiyo ndiyo njia sahihi kabisa ya kujifunza. Lakini si njia sahihi ya kuendesha wakala ambaye maelfu ya wateja wanamtegemea saa 3 usiku.

Somo hili linahusu pengo lililo kati ya "inafanya kazi kwenye kompyuta yangu" na "inafanya kazi kwa kutegemewa na kwa gharama nafuu katika mazingira ya uzalishaji." Tunaziba pengo hilo kwa kutumia **Microsoft Foundry** na **Microsoft Foundry Agent Service**, na tunafanya hivyo kwa kujenga wakala halisi wa usaidizi kwa wateja aliye na zana, urejeshaji wa taarifa, kumbukumbu, tathmini na ufuatiliaji.

## Utangulizi

Somo hili litashughulikia:

- Tofauti kati ya **wakala wa mfano** na **wakala aliyosambazwa**, na kwa nini mabadiliko hayo yanahusu zaidi mambo yote *yanayouzunguka* modeli.
- **Miundo ya usambazaji** wa mawakala: inayopangishwa kwa mteja, inayopangishwa kwenye huduma (Mawakala Waliopangishwa), na inayoratibiwa na mtiririko wa kazi.
- **Mzunguko wa maisha wa wakala** kwenye Microsoft Foundry — kuunda, kuweka matoleo, kusambaza, kutathmini, kuchunguza, kustaafisha.
- **Mikakati ya kupanua uwezo**: uelekezaji wa modeli, uhifadhi wa akiba, utendakazi wa wakati mmoja na muundo usiohifadhi hali.
- **Uwezo wa kuchunguza** kwa kutumia OpenTelemetry na ufuatiliaji wa Foundry.
- **Uboreshaji wa gharama** kupitia uteuzi wa modeli, uelekezaji na vigezo vya tathmini.
- **Mambo ya kuzingatia katika biashara**: usimamizi, idhini ya binadamu na kuendesha seva za MCP kwa usalama katika mazingira ya uzalishaji.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kuchagua muundo sahihi wa usambazaji kwa mzigo fulani wa kazi wa wakala.
- Kusambaza wakala kwenye Microsoft Foundry Agent Service ili awekwe katika matoleo, asimamiwe na aweze kuchunguzwa.
- Kuweka zana za ufuatiliaji kwenye wakala na kuunganisha mchakato wa tathmini unaoendeshwa kabla ya kila toleo.
- Kutumia uelekezaji wa modeli na uhifadhi wa akiba ili kudhibiti muda wa kusubiri na gharama kwa kiwango kikubwa.
- Kuongeza kizuizi cha idhini ya binadamu kwa vitendo vyenye hatari kubwa na kuunganisha seva ya MCP kwa njia salama kwa mazingira ya uzalishaji.

## Mahitaji ya Awali

Somo hili linachukulia kuwa umekamilisha masomo yaliyotangulia na una ujuzi wa:

- Kujenga mawakala kwa kutumia [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Somo la 14).
- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [RAG ya Kiwakala](../05-agentic-rag/README.md) (Somo la 5).
- [Kumbukumbu ya Wakala](../13-agent-memory/README.md) (Somo la 13) na [Itifaki za Kiwakala / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- [Uwezo wa Kuchunguza na Tathmini](../10-ai-agents-production/README.md) (Somo la 10) — somo hili linajengwa moja kwa moja juu yake.

Utahitaji pia:

- **Usajili wa Azure** na **mradi wa Microsoft Foundry** wenye angalau modeli moja ya gumzo iliyosambazwa.
- **Azure CLI** iliyoingia kwenye saraka ya mradi, ikiwa na jukumu la **Foundry User** kwenye mradi. Fuata [ukaguzi wa usanidi wa kozi na kuingia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ na vifurushi vilivyo katika hazina [`requirements.txt`](../../../requirements.txt).

Usambazaji mmoja na data ya sera iliyo kwenye kumbukumbu ya muda vinatosha kwa daftari lote. Ili kujaribu viwango viwili vya uelekezaji, weka `AZURE_AI_SMALL_MODEL` na `AZURE_AI_LARGE_MODEL` kuwa majina halisi ya usambazaji katika mradi huohuo. Kwa Azure AI Search ya hiari, toa `AZURE_SEARCH_SERVICE_ENDPOINT` na pia ufunguo wa hoja wa kusoma pekee katika `AZURE_SEARCH_API_KEY`. Faharasa iliyopo (`contoso-policies`, au `AZURE_SEARCH_INDEX_NAME`) lazima iwe na maandishi ya sera yanayoweza kutafutwa na kuyarejesha katika sehemu inayoweza kurejeshwa ya `content`. Daftari linauliza faharasa; haliundi wala kuijaza.

## Kutoka Mfano hadi Mazingira ya Uzalishaji: Nini Hubadilika Kweli

Wakala wa mfano na wakala wa mazingira ya uzalishaji hushiriki mzunguko uleule mkuu — kufikiri, kuita zana, kujibu. Kinachobadilika ni kila kitu kinachozunguka mzunguko huo. Huenda modeli ikawa 20% tu ya wakala wa mazingira ya uzalishaji; 80% nyingine ni muundo wa kiutendaji.

| Jambo | Mfano | Mazingira ya uzalishaji |
| --- | --- | --- |
| **Upangishaji** | Huendeshwa kwenye daftari lako | Huendeshwa kama huduma iliyopangishwa, yenye matoleo na usambazaji wa masasisho |
| **Utambulisho** | Tokeni yako ya `az login` | Utambulisho unaosimamiwa wenye RBAC yenye mipaka |
| **Hali** | Imehifadhiwa kwenye kumbukumbu ya muda, hupotea inapoanzishwa upya | Imehamishwa nje (hifadhi ya mazungumzo, huduma ya kumbukumbu) |
| **Hitilafu** | Unaona mfuatano wa hitilafu | Majaribio upya, njia mbadala, foleni ya ujumbe ulioshindwa, arifa |
| **Gharama** | "Ni senti chache tu" | Hufuatiliwa kwa kila ombi, huelekezwa, huhifadhiwa akibani, hupangiwa bajeti |
| **Ubora** | Unakagua matokeo kwa macho | Hutathminiwa kiotomatiki kabla ya kila toleo |
| **Uaminifu** | Unaidhinisha kila kitendo | Sera + binadamu katika mchakato kwa vitendo hatari |

Kumbuka jedwali hili. Kila sehemu hapa chini inalingana na mojawapo ya safu hizi.

## Miundo ya Usambazaji wa Mawakala

Kuna miundo mitatu utakayotumia, mara nyingi kwa pamoja.

Kabla ya kuchagua mazingira ya uendeshaji wa uzalishaji, linganisha [aina za mawakala wa Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Chagua wakala wa kidokezo wa Foundry pale ambapo modeli, maagizo na zana zinatosha, au wakala aliyopangishwa pale unapohitaji mfumo wako mwenyewe, hali, middleware au uratibu wa mawakala wengi. Wakala wa kidokezo aliye na Microsoft Copilot harness (hakikisho) huongeza usimamizi wa kazi za faili, zana na ujuzi za hatua nyingi, lakini Microsoft haipendekezi hakikisho hili kwa mizigo ya kazi ya mazingira ya uzalishaji. Harness ni chaguo la mazingira ya uendeshaji kwa wakala wa kidokezo, wala si aina tofauti ya wakala.

### 1. Mawakala Wanaopangishwa na Mteja

Kipengee cha wakala huishi ndani ya mchakato wa programu *yako*. Msimbo wako huita mtoa huduma wa modeli moja kwa moja; mzunguko wa kufikiri huendeshwa katika huduma yako. Hivi ndivyo kila somo lililotangulia lilivyofanya.

- **Itumie wakati** unahitaji udhibiti kamili wa mzunguko, middleware maalum, au unapopachika wakala ndani ya mfumo wa nyuma uliopo.
- **Makubaliano**: unawajibikia mwenyewe upanuzi wa uwezo, hali na ustahimilivu.

### 2. Mawakala Waliopangishwa (Foundry Agent Service)

Funga msimbo na mfumo wako wa wakala kwenye kontena. Msimbo wako unasimamia mzunguko wa kufikiri na uratibu; Foundry huendesha kontena na kutoa sehemu ya mwisho, utambulisho, upanuzi wa uwezo na uwezo wa kuchunguza. Hii ni tofauti na wakala wa kidokezo, ambapo Foundry pia husimamia uratibu.

- **Itumie wakati** unahitaji mfumo wako mwenyewe, hali, middleware au uratibu wa mawakala wengi pamoja na upangishaji unaosimamiwa na Foundry.
- **Makubaliano**: bado unadumisha mantiki na vitegemezi vya wakala wako, ingawa Foundry inasimamia upangishaji.

### 3. Mitiririko ya Kazi ya Mawakala

Mawakala (na zana) wengi huunganishwa katika grafu yenye mtiririko wa udhibiti uliofafanuliwa wazi — hatua zinazofuatana, matawi, vifundo vya idhini ya binadamu na vituo vya ukaguzi vinavyodumu ambavyo vinaweza kusitisha na kuendelea. Huu ni uwezo wa **Workflows** wa Microsoft Agent Framework, unaotumika katika kiwango cha usambazaji.

- **Itumie wakati** kazi moja inapohusisha mawakala kadhaa waliobobea au inahitaji hatua ya idhini katikati.
- **Makubaliano**: sehemu nyingi zaidi zinazohitaji kushughulikiwa; huhitaji uwezo wa kuchunguza katika kiwango cha uratibu.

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

Kusambaza wakala si `push` ya mara moja. Ni mzunguko, na unafanana sana na mzunguko wa utoaji wa programu kwa sababu ndivyo ulivyo hasa.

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

Wazo kuu, lililotoka [Somo la 10](../10-ai-agents-production/README.md): **tathmini ya nje ya mtandao ni kigezo cha kuzuia, si jambo la kufikiria baadaye.** Toleo jipya la wakala halitolewi isipokuwa lifikie vizingiti vyako vya tathmini. Kisha uwezo wa kuchunguza ukiwa mtandaoni hurudisha hitilafu za ulimwengu halisi kwenye mkusanyiko wako wa majaribio ya nje ya mtandao. Huo ndio mzunguko mzima.

## Mikakati ya Kupanua Uwezo

Kupanua uwezo wa wakala ni tofauti na kupanua uwezo wa API ya wavuti isiyohifadhi hali, kwa sababu kila ombi linaweza kusababisha miito mingi ya modeli na zana yenye gharama kubwa. Mbinu nne ndizo zinazobeba sehemu kubwa ya mzigo.

**Ushughulikiaji wa ombi usiohifadhi hali.** Usihifadhi hali ya kila mtumiaji kwenye kumbukumbu ya mchakato wako. Hifadhi mazungumzo kwenye hifadhi ya mazungumzo ya Foundry au huduma ya kumbukumbu ili mfano wowote uweze kushughulikia ombi lolote. Hii ndiyo inayokuwezesha kupanua uwezo kwa kuongeza seva — ongeza mifano bila vipindi vya kudumu.

**Uelekezaji wa modeli.** Si kila ombi linahitaji modeli yako yenye uwezo mkubwa zaidi (na gharama kubwa zaidi). Elekeza maombi rahisi — uainishaji wa nia, majibu mafupi ya ukweli — kwa modeli ndogo na ya haraka, na uhifadhi modeli kubwa kwa hoja zinazohitaji kufikiri kwa dhati. **Model Router** ya Foundry inaweza kukufanyia hivi, au unaweza kutekeleza kiainishaji chepesi mwenyewe. Utaunda toleo la DIY kwenye maabara.

**Uhifadhi wa majibu kwenye akiba.** Maswali mengi ya usaidizi yanafanana sana ("ninawezaje kuweka upya nenosiri langu?"). Hifadhi majibu ya maswali ya kawaida kwenye akiba na uyatoe bila kuita modeli kabisa. Hata kiwango cha wastani cha vibao vya akiba hupunguza gharama na muda wa kusubiri kwa kiasi kikubwa.

**Utendakazi wa wakati mmoja na udhibiti wa shinikizo la nyuma.** Watoa huduma wa modeli wana vikomo vya kasi. Weka mipaka ya utendakazi wa wakati mmoja, tumia majaribio upya yenye muda wa kusubiri unaoongezeka kwa kasi, na ushughulikie hitilafu kwa utaratibu (jibu la foleni la "tunashughulikia" ni bora kuliko hitilafu ya 500).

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

## Uwezo wa Kuchunguza katika Mazingira ya Uzalishaji

Huwezi kuendesha kitu usichoweza kukiona. Kama ilivyoelezwa katika Somo la 10, Microsoft Agent Framework hutoa ufuatiliaji wa **OpenTelemetry** moja kwa moja — kila mwito wa modeli, utumizi wa zana na hatua ya uratibu huwa sehemu ya ufuatiliaji. Katika mazingira ya uzalishaji unahamisha sehemu hizo za ufuatiliaji hadi Microsoft Foundry (au mfumo mwingine wowote unaooana na OTel) ili uweze:

- Kufuatilia malalamiko ya mteja mmoja kutoka mwanzo hadi mwisho kupitia kila mwito wa modeli na zana.
- Kufuatilia muda wa kusubiri wa p50/p95 na gharama kwa kila ombi kadiri muda unavyopita.
- Kutoa arifa kuhusu ongezeko la kiwango cha hitilafu na hitilafu za gharama kabla watumiaji wako (au timu yako ya fedha) hawajazigundua.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Sifa kama `customer.tier` na `routed.model` ndizo zinazobadilisha ukuta wa ufuatiliaji kuwa maswali yanayoweza kujibiwa ("je, wateja wa biashara wanaelekezwa kwa modeli ndogo mara nyingi mno?").

## Uboreshaji wa Gharama

Katika mawakala wa mazingira ya uzalishaji, gharama hutokana hasa na tokeni. Kuna njia tatu za kupunguza gharama, kwa mpangilio wa athari:

1. **Chagua modeli yenye ukubwa unaofaa.** Modeli ndogo inayopita kigezo chako cha tathmini karibu kila mara huwa nafuu kuliko modeli kubwa inayopita pia. Tumia tathmini *kuthibitisha* kuwa modeli ndogo inatosha badala ya kuchagua modeli kubwa zaidi kwa tahadhari.
2. **Elekeza kulingana na utata.** Kama ilivyoelezwa hapo juu — lipia gharama za modeli kubwa tu kwa maombi yanayohitaji uwezo wa kufikiri wa modeli kubwa.
3. **Hifadhi majibu kwenye akiba kwa wingi.** Mwito wa modeli ulio nafuu zaidi ni ule ambao huupigi kamwe.

Vigezo vya tathmini na udhibiti wa gharama ni nidhamu ileile inayoangaliwa kutoka pande mbili: tathmini hukuambia *kiwango cha chini cha ubora*, huku uelekezaji na uhifadhi wa akiba vikikusaidia kuweka *gharama* karibu iwezekanavyo na kiwango hicho.

## Mambo ya Kuzingatia katika Usambazaji wa Biashara

**Usimamizi.** Mawakala Waliopangishwa hurithi RBAC, usalama wa maudhui na kumbukumbu za ukaguzi za Foundry. Mpe kila wakala utambulisho unaosimamiwa wenye ruhusa chache zaidi anazohitaji — ufikiaji wa kusoma pekee wa msingi wa maarifa, ufikiaji wenye mipaka wa API ya kushughulikia tiketi, na hakuna kingine.

**Binadamu katika mchakato.** Baadhi ya vitendo vina athari kubwa mno kuweza kujiendesha kikamilifu — kutoa marejesho ya fedha, kufuta akaunti, kupeleka suala kwa timu ya sheria. Microsoft Agent Framework hutumia zana zinazohitaji **idhini**: wakala hupendekeza kitendo, utekelezaji husitishwa, binadamu huidhinisha au kukataa, kisha mtiririko wa kazi huendelea. Uliona msingi wake katika [Somo la 6](../06-building-trustworthy-agents/README.md); hapa unausambaza.

**MCP katika mazingira ya uzalishaji.** [MCP](../11-agentic-protocols/README.md) humwezesha wakala wako kutumia zana za nje kupitia kiolesura sanifu. Katika mazingira ya uzalishaji, ichukulie kila seva ya MCP kama mpaka usioaminika: weka toleo mahususi la seva, iendeshe kwa utambulisho wenye mipaka, thibitisha matokeo yake, na usiwahi kuipa siri. Seva ya MCP ni tegemezi, na vitegemezi husasishwa kwa viraka, hukaguliwa na huwekewa vikomo vya kasi.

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

Michoro hiyo mitatu — uundaji, usambazaji, wakati wa uendeshaji — ni wakala yuleyule katika hatua tatu za maisha yake. Maabara inayofuata itakuongoza katika kumjenga.

## Maabara ya Vitendo: Wakala wa Usaidizi kwa Wateja Aliye Tayari kwa Mazingira ya Uzalishaji

Fungua [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) na uifanyie kazi kuanzia mwanzo hadi mwisho. Utaunda **wakala wa usaidizi kwa wateja wa Contoso** akiwa na vipengele vyote vya mazingira ya uzalishaji vilivyounganishwa:

1. **Kuita zana** — kutafuta hali ya agizo na kufungua tiketi za usaidizi.
2. **RAG** — kujibu maswali kuhusu sera kutoka kwenye msingi wa maarifa (Azure AI Search, pamoja na mbadala wa kumbukumbu ya muda ili daftari liendesheke bila rasilimali ya Search).
3. **Kumbukumbu** — kumkumbuka mteja katika zamu zote za mazungumzo.
4. **Uelekezaji wa modeli** — kiainishaji cha utata huelekeza kila ombi kwa modeli ndogo au kubwa.
5. **Uhifadhi wa majibu kwenye akiba** — maswali yanayorudiwa hujibiwa kutoka kwenye akiba.
6. **Idhini ya binadamu** — marejesho ya fedha yanayozidi kiwango fulani husitishwa yakisubiri idhini ya binadamu.
7. **Mchakato wa tathmini** — mkusanyiko mdogo wa majaribio ya nje ya mtandao hupima wakala na hutumika kama kigezo cha kutolewa.
8. **Uwezo wa kuchunguza** — ufuatiliaji wa OpenTelemetry kwa kila ombi.

### Mwongozo wa Hatua kwa Hatua

Daftari limepangwa ili kila jambo la mazingira ya uzalishaji liwe na sehemu yake inayojitegemea na inayoweza kuendeshwa. Kiini chake ni kidhibiti ombi kinachounganisha uelekezaji na uhifadhi wa akiba:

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

Kigezo cha tathmini kinacholinda utoaji kinaonekana hivi:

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

Soma kila mstari — daftari limeweka vipengele vya msingi kuwa vidogo kimakusudi ili kusiwe na chochote kilichofichwa nyuma ya mwito wa mfumo.

## Kuthibitisha Wakala Aliyesambazwa kwa Majaribio ya Haraka

Kigezo cha tathmini kilicho hapo juu huendeshwa *nje ya mtandao* dhidi ya kipengee cha wakala wako. Baada ya wakala kusambazwa kama Wakala Aliyopangishwa, unahitaji ukaguzi mmoja zaidi, na wa gharama ya chini zaidi: **je, sehemu ya mwisho iliyosambazwa inajibu kweli?**

Kusambaza "kwa mafanikio" kunathibitisha tu kwamba ndege ya udhibiti imekubali ufafanuzi — hakuthibitishi kwamba wakala anajibu. Kukosekana kwa utegemezi, uelekezaji mbaya wa modeli, au muunganisho ulioisha muda wake kunaweza kufanya usambazaji uonekane kuwa sawa lakini usirudishe chochote. **Jaribio la msingi** hutambua tatizo hilo ndani ya sekunde, katika kila usambazaji, bila gharama ya tathmini kamili.

Hifadhi hii inajumuisha bomba la majaribio ya msingi lililo tayari kutumika, lililojengwa kwa kutumia GitHub Action ya [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalogi** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) ina vidokezo na uthibitisho kwa wakala wa usaidizi wa Contoso (majibu ya sera yanayotegemea vyanzo, utafutaji wa oda, kubaki kwenye mada, na mwendelezo wa mazungumzo ya zamu nyingi). Katalogi za mawakala wa masomo mengine ziko pamoja nayo — tazama [`tests/README.md`](../tests/README.md).
- **Mtiririko wa kazi** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) huingia kwa kutumia Azure OIDC na kutuma POST kwa kila kidokezo kwenye sehemu ya mwisho ya Responses ya wakala, na kushindwa kwa kazi iwapo uthibitisho wowote hautafaulu.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Iendeshe kutoka kwenye kichupo cha **Actions** baada ya wakala wako kusambazwa, ukitoa sehemu ya mwisho ya mradi wako wa Foundry na jina la wakala. Utambulisho wa shirikisho huita sehemu ya mwisho bila kurekebisha wakala: mpe **Foundry Agent Consumer** kwenye wakala, au kwenye mradi ili kujaribu mawakala wengi. Fikiria tabaka hizi kama piramidi: majaribio ya msingi (inafikika na inajibu?) huendeshwa kwa kila usambazaji, tathmini ya nje ya mtandao (inatosha kusambazwa?) huendeshwa kabla ya kupandishwa daraja, na tathmini ya mtandaoni (inafanyaje kazi katika matumizi halisi?) huendeshwa mfululizo.

## Kipimo cha Maarifa

Pima uelewa wako kabla ya kuendelea na kazi.

**1. Kwa makadirio, ni kiasi gani cha wakala wa uzalishaji ambacho ni "modeli," na sehemu iliyobaki ni nini?**

<details>
<summary>Jibu</summary>

Modeli ni sehemu ndogo ya mfumo — mara nyingi hukadiriwa kuwa takriban 20%. Sehemu iliyobaki ni muundo wa kiutendaji: upangishaji na udhibiti wa matoleo, utambulisho na RBAC, hali iliyohamishwa nje ya mfumo, ushughulikiaji wa hitilafu, ufuatiliaji wa gharama, tathmini, na vidhibiti vinavyomhusisha binadamu. Kuhamisha mfumo hadi uzalishajini kunahusu hasa kujenga kila kitu *kinachozunguka* mzunguko wa kufikiri.
</details>

**2. Ni wakati gani ungechagua Hosted Agent badala ya wakala unaopangishwa na mteja?**

<details>
<summary>Jibu</summary>

Chagua wakala anayepangishwa unapotaka kuendelea kutumia mfumo wako mwenyewe na mzunguko wa kufikiri huku Foundry ikisimamia upangishaji wa kontena, sehemu ya mwisho, upanuzi, utambulisho, na uangalizi. Bado unadumisha msimbo na vitegemezi vyako. Chagua wakala anayepangishwa na mteja pale msimbo huo unapohitaji kubaki ndani ya mchakato wa programu yako; chagua wakala wa vidokezo unapotaka Foundry isimamie pia uratibu.
</details>

**3. Kwa nini wakala unaoweza kupanuliwa lazima usihifadhi hali kwenye kumbukumbu ya mchakato wake yenyewe?**

<details>
<summary>Jibu</summary>

Ili mfano wowote uweze kushughulikia ombi lolote, jambo linalowezesha upanuzi wa mlalo bila vipindi vya kuunganisha kwa uthabiti. Hali ya mazungumzo ya kila mtumiaji huhamishwa nje ya mfumo hadi kwenye hifadhi ya nyuzi za mazungumzo au huduma ya kumbukumbu. Hali ikiwa kwenye kumbukumbu ya mchakato, ungeipoteza mfumo unapowashwa upya na usingeweza kusambaza mzigo kwa uhuru.
</details>

**4. Uelekezaji wa modeli hutatua tatizo gani, na unahusianaje na tathmini?**

<details>
<summary>Jibu</summary>

Uelekezaji hutuma maombi rahisi kwa modeli ndogo, nafuu na ya haraka, na kuhifadhi modeli kubwa kwa ajili ya hoja zinazohitaji kufikiri kwa dhati; hivyo kudhibiti muda wa kusubiri na gharama. Unahusiana na tathmini kwa sababu tathmini ndiyo *inayothibitisha* kuwa modeli ndogo inatosha kwa aina fulani ya maombi — kuelekeza bila tathmini ni kubahatisha.
</details>

**5. "Lango la tathmini" ni nini, na liko wapi katika mzunguko wa maisha?**

<details>
<summary>Jibu</summary>

Lango la tathmini huendesha seti ya majaribio ya nje ya mtandao dhidi ya toleo jipya la wakala na huzuia usambazaji isipokuwa kiwango cha ufaulu kivuke kizingiti. Liko kati ya "toleo" na "usambazaji" katika mzunguko wa maisha, na kufanya ubora kuwa sharti la kutolewa badala ya kitu cha kukiangalia baada ya kusambaza.
</details>

**6. Kwa nini seva ya MCP inapaswa kuchukuliwa kama mpaka usioaminika katika uzalishaji?**

<details>
<summary>Jibu</summary>

Kwa sababu ni utegemezi wa nje ambao wakala wako huiita. Unapaswa kubana toleo lake, kuiendesha kwa utambulisho wenye ruhusa finyu, kuthibitisha matokeo yake, kuiwekea kikomo cha kiwango, na kamwe usiifichulie siri — nidhamu ileile unayotumia kwa utegemezi wowote wa mtu wa tatu. Matokeo yake huingia kwenye hoja za wakala wako, kwa hiyo kuiamini bila kuthibitisha ni hatari ya usalama.
</details>

**7. Ni mabadiliko gani moja kwa kawaida huwa na athari kubwa zaidi kwa gharama ya wakala wa uzalishaji, na kwa nini?**

<details>
<summary>Jibu</summary>

Kuchagua modeli yenye ukubwa unaofaa — kutumia modeli ndogo zaidi ambayo bado inafaulu lango lako la tathmini. Gharama hutawaliwa na tokeni, na modeli ndogo inayofikia kiwango cha ubora karibu kila mara huwa nafuu kuliko kubwa zaidi. Kuhifadhi akiba na uelekezaji hupunguza gharama zaidi, lakini kuchagua modeli msingi inayofaa kuna athari kubwa zaidi ya moja kwa moja.
</details>

**8. Sifa za span kama `customer.tier` na `routed.model` zina jukumu gani katika uangalizi?**

<details>
<summary>Jibu</summary>

Hugeuza ufuatiliaji ghafi kuwa maswali ya biashara yanayoweza kujibiwa. Bila sifa una mkusanyiko wa spans; ukiwa nazo unaweza kuuliza "je, wateja wa biashara kubwa wanaelekezwa kwa modeli ndogo mara nyingi mno?" au "ni modeli gani inayoshughulikia maombi yetu ya polepole zaidi?" Sifa ndizo zinazokuwezesha kuchanganua data ya ufuatiliaji kwa vipimo muhimu kwa utendaji wako.
</details>

## Kazi

Chukua wakala wa usaidizi kwa wateja kutoka kwenye maabara na uimarishe kwa hali mahususi: **wakala wa usaidizi wa malipo ya usajili kwa kampuni ya SaaS.**

Uwasilishaji wako unapaswa:

1. **Badilisha zana** kwa zana zinazohusiana na bili: `get_subscription_status`, `get_invoice`, na `issue_credit` (mikopo inayozidi $50 inahitaji idhini ya binadamu).
2. **Ongeza nyaraka tatu za RAG** zinazohusu sera ya kurejesha fedha ya kampuni, mzunguko wa bili, na sera ya kughairi.
3. **Panua seti ya tathmini** iwe na angalau hali nane, zikiwemo angalau mbili ambazo *zinapaswa* kuanzisha mchakato wa idhini ya binadamu, na uthibitishe kwamba lango lako la tathmini linafaulu au linashindwa ipasavyo.
4. **Ongeza ripoti moja ya gharama**: baada ya kuendesha hoja kumi mchanganyiko kupitia wakala, chapisha ni ngapi zilielekezwa kwa modeli ndogo, ngapi kwa modeli kubwa, na ngapi zilihudumiwa kutoka kwenye akiba.

Andika aya fupi (kwenye kisanduku cha markdown) ukieleza kanuni ya uelekezaji wa modeli uliyochagua na jinsi ambavyo ungeithibitisha kwa kutumia trafiki halisi. Hakuna jibu moja sahihi — utatathminiwa kwa kuangalia kama hoja za uzalishaji zimeunganishwa kwa mshikamano.

## Muhtasari

Katika somo hili ulihamisha wakala kutoka mfano wa awali hadi uzalishaji kwa kutumia Microsoft Foundry:

- Hatua ya kuingia uzalishajini inahusu hasa **muundo wa kiutendaji** unaozunguka modeli — upangishaji, utambulisho, hali, ushughulikiaji wa hitilafu, gharama, ubora, na uaminifu.
- Ulijifunza **miundo mitatu ya usambazaji** — inayopangishwa na mteja, Hosted Agents, na Agent Workflows — na wakati wa kutumia kila mmoja.
- Ulipitia **mzunguko wa maisha wa wakala**, ambapo **tathmini ya nje ya mtandao hutumika kama lango la kutolewa** na uangalizi wa mtandaoni hurejesha hitilafu kwenye seti ya majaribio.
- Ulitumia **mikakati ya upanuzi** — usanifu usiohifadhi hali, uelekezaji wa modeli, uhifadhi akiba, na udhibiti wa kiwango cha juu cha uendeshaji sawia — na kuihusisha na **uboreshaji wa gharama**.
- Uliunganisha **vidhibiti vya biashara**: RBAC, idhini inayomhusisha binadamu, na ujumuishaji salama wa MCP kwa uzalishaji.
- Uliunda **wakala wa usaidizi kwa wateja ulio tayari kwa uzalishaji** unaounganisha hoja hizi zote kwenye msimbo unaoweza kuendeshwa.

Somo linalofuata linafuata safari iliyo kinyume: badala ya kupanua mawakala hadi kwenye wingu, utawaleta *chini* kwenye mashine moja ya msanidi programu na kuwaendesha wote ndani ya mashine hiyo.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Muhtasari wa Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router katika Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action ya AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Itifaki ya Muktadha wa Modeli (MCP)</a>

## Somo Lililotangulia

[Kujenga Mawakala wa Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa AI wa Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->