# Kupeleka Wakala Zinazoweza Kupima Kazi kwa Microsoft Foundry

![Kupeleka Wakala Zinazoweza Kupima Kazi](../../../translated_images/sw/lesson-16-thumbnail.d78cace536bc5d50.webp)

Mpaka hatua hii katika kozi umejenga mawakala wanaokwenda kwenye kompyuta yako ya mkononi, ndani ya daftari, yanayoendeshwa na `az login` na baadhi ya vigezo vya mazingira. Hiyo ndio njia sahihi kabisa ya kujifunza. Si njia sahihi ya kuendesha wakala ambao maelfu ya wateja wanategemea saa 3 alfajiri.

Somo hili linaelezea pengo kati ya "inafanya kazi kwenye mashine yangu" na "inafanya kazi, kwa uhakika na kwa gharama nafuu, katika uzalishaji." Tunafunga pengo hilo kwa kutumia **Microsoft Foundry** na **Huduma ya Wakala wa Microsoft Foundry**, na tunafanya hivyo kwa kujenga wakala halisi wa msaada wa mteja ambaye ana zana, urejeshaji, kumbukumbu, tathmini, na ufuatiliaji.

## Utangulizi

Somo hili litatayarisha:

- Tofauti kati ya **wakala mfano** na **wakala aliyepelekwa**, na kwa nini mabadiliko ni hasa kuhusu kila kitu kinachozunguka *mfanano*.
- **Mifumo ya upelelezi** kwa mawakala: yanayoshikiliwa na mteja, yanayoshikiliwa na huduma (Mawakala Wenyeji), na yanayoendeshwa na mtiririko wa kazi.
- **Mzunguko wa maisha wa wakala** kwenye Microsoft Foundry — tengeneza, toleo, peleka, tathmini, angalia, staafu.
- **Mikakati ya kupanua**: usambazaji wa mfano, uhifadhi wa data, usindikaji wa wakati mmoja, na muundo usio na hali.
- **Ufuatiliaji** kwa OpenTelemetry na ufuatiliaji wa Foundry.
- **Uboreshaji wa gharama** kupitia uteuzi wa mfano, usambazaji, na lango za tathmini.
- **Mazingira ya biashara**: usimamizi, idhini ya binadamu, na kuendesha seva za MCP salama katika uzalishaji.

## Malengo ya Kujifunza

Baada ya kumaliza somo hili, utajua jinsi ya:

- Kuchagua mfumo sahihi wa upelelezi kwa mzigo fulani wa wakala.
- Kuweka wakala kwenye Huduma ya Wakala ya Microsoft Foundry ili ipatikane na toleo, uendeshaji, na ufuatiliaji.
- Kuweka alama wakala kwa ufuatiliaji na kuunganisha mtiririko wa tathmini unaoendeshwa kabla ya kila utolewaji.
- Kutumia usambazaji wa mfano na uhifadhi wa data kudhibiti ucheleweshaji na gharama kwa kiwango kikubwa.
- Kuongeza lango la idhini ya binadamu kwa vitendo vyenye hatari kubwa na kuunganisha seva ya MCP kwa njia salama kwa uzalishaji.

## Masharti ya Msingi

Somo hili linadhani umetimiza masomo ya awali na uko tayari na:

- Kujenga mawakala kwa kutumia [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Somo 14).
- [Matumizi ya Zana](../04-tool-use/README.md) (Somo 4) na [Agentic RAG](../05-agentic-rag/README.md) (Somo 5).
- [Kumbukumbu ya Wakala](../13-agent-memory/README.md) (Somo 13) na [Protokoli za Agentic / MCP](../11-agentic-protocols/README.md) (Somo 11).
- [Ufuatiliaji na Tathmini](../10-ai-agents-production/README.md) (Somo 10) — somo hili linajenga moja kwa moja juu yake.

Pia utahitaji:

- **Usajili wa Azure** na **mradi wa Microsoft Foundry** ulio na angalau mfano mmoja wa mazungumzo uliowekwa.
- **Azure CLI** iliyothibitishwa (`az login`).
- Python 3.12+ na vifurushi vyo kwenye hifadhidata [`requirements.txt`](../../../requirements.txt).

## Kutoka Mfano hadi Uzalishaji: Nini Kinabadilika Kweli

Wakala mfano na wakala wa uzalishaji wanashiriki mzunguko huo wa msingi — hoja, ita zana, jibu. Kinachobadilika ni kila kitu kilichozungukwa na mzunguko huo. Mfano ni takriban 20% ya wakala wa uzalishaji; 80% nyingine ni miundo ya uendeshaji.

| Mambo | Mfano | Uzalishaji |
| --- | --- | --- |
| **Uwekaji mwenyeji** | Inaendesha ndani ya daftari lako | Inaendesha kama huduma iliyoshikiliwa, na toleo limewekwa na kueneza |
| **Utambulisho** | Tokeni yako ya `az login` | Utambulisho ulioendeshwa na RBAC iliyopangwa |
| **Hali** | Kumbukumbu ya ndani, hupotea ukianza tena | Iliyotolewa nje (hifadhidata ya thread, huduma ya kumbukumbu) |
| **Kukosekana** | Unaona taarifa za kosa | Jaribu tena, njia mbadala, barua za makosa, arifu |
| **Gharama** | "Ni senti chache" | Inafuatiliwa kwa kila ombi, inasambazwa, huhifadhiwa, hufuatilia bajeti |
| **Ubora** | Unatazama matokeo mwenyewe | Inatathminiwa moja kwa moja kabla ya kila utolewaji |
| **Imani** | Unakubali kila hatua | Sera + binadamu katika mzunguko kwa vitendo hatarishi |

Kumbuka jedwali hili. Kila sehemu hapa chini inalingana na safu moja ya hizi.

## Mifumo ya Uwekaji Wakala

Kuna mifumo mitatu utakayotumia, mara nyingi kwa pamoja.

Kabla ya kuchagua runtime ya uzalishaji, linganisha [aina za mawakala wa Microsoft kwa haraka katika Somo 02](../02-explore-agentic-frameworks/README.md#aina-za-maajenti-za-microsoft-kwa-muhtasari). Chagua wakala wa Foundry wa prompt wakati mfano, maagizo, na zana ni za kutosha, au wakala mwenyeji wakati unahitaji mfumo wako mwenyewe, hali, middleware, au uendeshaji wa mawakala wengi. Wakala wa prompt na mhasibu wa Microsoft Copilot (preview) huongeza kazi za faili, zana, na ujuzi zilizoendeshwa, lakini Microsoft haishauri preview hii kwa mzigo wa uzalishaji. Mhasibu ni chaguo la runtime la wakala wa prompt, si aina tofauti ya wakala.

### 1. Mawakala Wenyeji wa Mteja

Kitu cha wakala kinaishi ndani ya mchakato wa programu *yako*. Kodi yako inaita mtoa mfano moja kwa moja; mzunguko wa hoja unafanya kazi katika huduma yako. Hii ndiyo iliyofanyika katika masomo yote ya awali.

- **Tumia wakati** unahitaji udhibiti kamili wa mzunguko, middleware maalum, au unachanganya wakala ndani ya backend inayopo.
- **Tofauti**: wewe ndiye mwenye kuendesha upanuzi, hali, na uimara yenyewe.

### 2. Mawakala Wenyeji (Huduma ya Wakala wa Foundry)

Pakua msimbo wako wa wakala na mfumo katika kontena. Kodi yako ndiye mwenye mzunguko wa hoja na uandaaji; Foundry inaendesha kontena na hutoa kiungo, utambulisho, upanuzi, na ufuatiliaji. Hii ni tofauti na wakala wa prompt, ambapo Foundry pia ni mmiliki wa uandaaji.

- **Tumia wakati** unahitaji mfumo wako mwenyewe, hali, middleware, au uandaaji wa mawakala wengi na uwekaji wenyeji unaodhibitiwa na Foundry.
- **Tofauti**: bado unasimamia mantiki na utegemezi wa wakala wako, ingawa Foundry inasimamia uwekaji mwenyeji.

### 3. Mitiririko ya Kazi ya Wakala

Mawakala wengi (na zana) huunganishwa katika grafu yenye mtiririko wa udhibiti wazi — hatua za mfululizo, matawi, nodi za idhini ya binadamu, na alama za kudumu zinazoweza kusimama na kuendelea. Hii ni uwezo wa Microsoft Agent Framework **Workflows** unaotumika kwa kiwango cha upelelezi.

- **Tumia wakati** kazi moja inagusa mawakala maalum kadhaa au inahitaji hatua ya idhini katikati.
- **Tofauti**: sehemu nyingi zinazoendelea; inahitaji ufuatiliaji wa ngazi ya uandaaji.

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

Kuweka wakala si tukio la Mara Moja `push`. Ni mzunguko, na inaonekana kama mzunguko wa utoaji wa programu kwa sababu hiyo ndio ilivyo.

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

Wazo kuu, lililozuliwa kutoka [Somo 10](../10-ai-agents-production/README.md): **tathmini isiyo mtandaoni ni lango, si wazo la baada.** Toleo jipya la wakala halitoi hadi lifikishe vizingiti vyako vya tathmini. Ufuatiliaji mtandaoni utasababisha makosa halisi kurudishwa kwenye seti yako ya majaribio isiyo mtandaoni. Hilo ndilo mzunguko mzima.

## Mikakati ya Kupanua

Kupanua wakala ni tofauti na kupanua API ya mtandao isiyo na hali, kwa sababu kila ombi linaweza kusababisha miito mingi ya mfano na zana ghali. Mbinu nne huchukua mzigo mkubwa.

**Usimamizi wa maombi usio na hali.** Usihifadhi hali kwa kila mtumiaji kwenye kumbukumbu ya mchakato wako. Hifadhi mihadhala ya mazungumzo katika hifadhidata ya Foundry au huduma ya kumbukumbu ili mfano wowote uweze kushughulikia ombi lolote. Hii ndiyo inayoifanya uene katika wima — ongeza mifano, hakuna vikao vinatwama.

**Usambazaji wa mfano.** Siyo kila ombi linahitaji mfano wako wenye uwezo mkubwa (na gharama kubwa zaidi). Elekeza maombi rahisi — uainishaji wa nia, majibu mafupi ya ukweli — kwa mfano mdogo, haraka, na hifadhi mfano mkubwa kwa hoja halisi. **Model Router** ya Foundry inaweza kufanya hivi kwa niaba yako, au unaweza kutekeleza mchujo mwepesi mwenyewe. Utajenga toleo la DIY katika maabara.

**Uhifadhi majibu.** Maswali mengi ya msaada ni ya karibu-kurudia ("ninawezaje kuweka upya nenosiri langu?"). Hifadhi majibu kwa maswali ya kawaida na uyatumie bila kuhitaji kugonga mfano kabisa. Hata kiwango kidogo cha mafanikio ya uhifadhi kinapunguza gharama na ucheleweshaji kwa maana.

**Mchakato wa wakati mmoja na shinikizo la nyuma.** Watoa mfano wana mipaka ya viwango. Tandaza vuguvugu lako, tumia jaribu tena kwa usanidi wa kupanda, na tofautisha kwa heshima (majibu ya "tunaendelea" yaliyowekwa kwenye foleni yanapita kosa la 500).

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

## Ufuatiliaji katika Uzalishaji

Huwezi kuendesha usipoona. Kama ilivyoelezwa katika Somo 10, Microsoft Agent Framework hutolea **OpenTelemetry** alama kikaboni — kila mwito wa mfano, utumaji wa zana, na hatua ya uandaaji hubadilika kuwa kipande. Katika uzalishaji unahifadhi vipande hivyo kwa Microsoft Foundry (au backend yoyote inayoungwa mkono na OTel) ili uweze:

- Fuatilia malalamiko moja la mteja kutoka mwanzo hadi mwisho kupitia kila mwito wa mfano na zana.
- Tazama ucheleweshaji p50/p95 na gharama kwa kila ombi kwa muda.
- Arifu juu ya kuongezeka kwa makosa na upungufu wa gharama kabla ya watumiaji wako (au timu yako ya fedha) kugundua.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Sifa kama `customer.tier` na `routed.model` ndizo zinazobadilisha ukuta wa alama kuwa maswali yanayojibiwa ("je, wateja wa biashara wanapelekwa kwa mfano mdogo sana mara nyingi?").

## Uboreshaji wa Gharama

Gharama katika mawakala wa uzalishaji hutawaliwa na tokeni. Kifaa/viungo vitatu, kwa mtiririko wa athari:

1. **Kipimo sahihi cha mfano.** Mfano mdogo unaopita lango lako la tathmini karibu kila wakati ni nafuu kuliko mkubwa pia anayeenda. Tumia tathmini kuthibitisha mfano mdogo ni mzuri badala ya kuchagua mfano mkubwa zaidi kwa tahadhari.
2. **Tumia usambazaji wa msingi wa ugumu.** Kama ilivyo hapo juu — lipa bei ya mfano mkubwa kwa maombi yanayohitaji hoja ya mfano mkubwa.
3. **Hifadhi majibu kwa nguvu.** Mwito wa bei rahisi zaidi wa mfano ni ule usioufanya kamwe.

Malango ya tathmini na udhibiti wa gharama ni nidhamu zile zile zinazoangaliwa kutoka pembe mbili: tathmini inakuambia *gadi ya ubora*, usambazaji na uhifadhi unakuweka karibu na *gharama* ya gadi hiyo iwezekanavyo.

## Mazingira ya Uwekaji Biashara

**Usimamizi.** Mawakala Wenyeji wanarithi RBAC, usalama wa maudhui, na kumbukumbu za ukaguzi za Foundry. Mpa kila wakala utambulisho ulioendeshwa na dhamana ndogo inayohitajika — ufikiaji wa kusoma pekee kwenye hifadhidata ya maarifa, ufikiaji wa eneo la API ya tiketi, hakuna zaidi.

**Binadamu katika mzunguko.** Vitendo vingine ni muhimu sana kutiwa moja kwa moja — kutoa marejesho fedha, kufuta akaunti, kuwasilisha kwa timu ya sheria. Microsoft Agent Framework inaunga mkono zana za **idhamu inahitajika**: wakala hupendekeza kitendo, utekelezaji unasimama, binadamu anakubali au anakataa, na mtiririko wa kazi unaendelea. Umeona primitive hii katika [Somo 6](../06-building-trustworthy-agents/README.md); hapa unaweka.

**MCP katika uzalishaji.** [MCP](../11-agentic-protocols/README.md) huruhusu wakala wako kutumia zana za nje kupitia interface ya kawaida. Katika uzalishaji, chukulia kila seva ya MCP kama kikomo kisichotegemewa: weka toleo la seva, iendeshe kwa utambulisho uliodhibitiwa, hakiki matokeo yake, na usimwonyeshe siri kamwe. Seva ya MCP ni utegemezi, na utegemezi hupata maboresho, ukaguzi, na mipaka ya asilimia.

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

Mchoro ule ule tatu — maendeleo, upelelezi, runtime — ni wakala mmoja katika hatua tatu za maisha yake. Maabara inayofuata inakuandaa kujijenga mwenyewe.

## Maabara ya Vitendo: Wakala wa Msaada wa Wateja Tayari kwa Uzalishaji

Fungua [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) na fanyia kazi kutoka mwanzo hadi mwisho. Utafanya wakala wa msaada wa mteja **Contoso** na kila jambo la uzalishaji limeunganishwa:

1. **Kuitia zana** — angalia hali ya agizo na fungua tiketi za msaada.
2. **RAG** — jibu maswali ya sera kutoka kwenye hifadhidata ya maarifa (Azure AI Search, na upendeleo wa kumbukumbu ndani ili daftari lifanye kazi bila rasilimali ya Search).
3. **Kumbukumbu** — kumbuka mteja kupitia mizunguko ya mazungumzo.
4. **Usambazaji wa mfano** — kielekezi cha ugumu huelekeza kila ombi kwa mfano mdogo au mkubwa.
5. **Uhifadhi majibu** — maswali yaliyoulizwa mara kwa mara yanapelekwa kutoka hifadhi.
6. **Idhini ya binadamu** — marejesho ya pesa juu ya kikomo husimamishwa kwa kusainiwa na binadamu.
7. **Mtiririko wa tathmini** — seti ndogo ya majaribio ya nje inapatia alama wakala na hutumika kama lango la utolewaji.
8. **Ufuatiliaji** — ufuatiliaji wa OpenTelemetry juu ya kila ombi.

### Mwongozo

Daftari limeandaliwa ili kila jambo la uzalishaji liwe sehemu inayoweza kutekelezwa peke yake. Msingi wake ni mtekelezaji wa ombi unaoambatana na usambazaji na uhifadhi:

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

Lango la tathmini linalolinda utolewaji linaonekana hivi:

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

Soma kila mstari — daftari linahifadhi primitives kwa makusudi kwa saizi ndogo ili hakuna kitu kilichofichwa nyuma ya mwito wa mfumo.

## Kuhakiki Wakala Aliyewekwa kwa Mtihani wa Moshi

Lango la tathmini lililoko juu linaendesha *offiline* dhidi ya kitu cha wakala wako. Mara wakala anapowekwa kama Mwakala Mwenyeji, unahitaji ukaguzi mmoja zaidi, hata wa gharama nafuu zaidi: **je, kiungo kilichopelekwa kina jibu kweli?**

Kupelekwa "kwa mafanikio" kunaonyesha tu kuwa usimamizi umekubali ufafanuzi — hakiwezi kuthibitisha wakala anajibu. Ukosefu wa utegemezi, usambazaji mbaya wa mfano, au muunganisho uliotumiwa unaweza kuacha uwekaji mzuri usiolipatia chochote. **Mtihani wa moshi** unachukua hiyo kwa sekunde, kila unapoweka, bila gharama ya tathmini kamili.

Hifadhidata hii inaleta mtiririko wa mtihani wa moshi tayari wa matumizi uliojengwa kwa kutumia Kitendo cha GitHub cha [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalogi** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) ina prompts na madai kwa wakala wa msaada wa Contoso (majibu ya sera zilizo msingi, utafutaji wa agizo, kubaki kwenye mada, na uendelevu wa mzunguko wa mazungumzo wa mizunguko mingi). Katalogi za mawakala wa masomo mengine huishi pamoja nayo — ona [`tests/README.md`](../tests/README.md).
- **Mtiririko wa Kazi** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) hutiwa saini kwa Azure OIDC na hutuma kila prompt kwa kiungo cha Majibu cha wakala, kushindwa kwa kazi yoyote pale masharti yanapokosekana.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Iendeshe kutoka kwenye kichupo cha **Actions** mara wakala wako anapoanzishwa, ukitoa kiungo cha mradi wa Foundry na jina la wakala wako. Utambulisho uliounganishwa unahitaji cheo cha **Azure AI User** katika upeo wa mradi wa Foundry. Fikiria tabaka kama piramidi: vipimo vya moshi (inafikiwa na inajibu?) hufanywa kila kuanzisha, tathmini ya nje ya mtandao (ni ya kutosha kusafirisha?) hufanywa kabla ya kuhamishwa, na tathmini ya mtandao (inafanya vipi kwa mazingira halisi?) hufanywa kwa mfululizo.

## Kagua Maarifa

Jaribu uelewa wako kabla ya kuendelea kwenye kazi.

**1. Kwa takriban kiasi gani wakala wa uzalishaji ni "mfano," na sehemu nyingine ni nini?**

<details>
<summary>Jibu</summary>

Mfano ni sehemu ndogo ya mfumo — mara nyingi husemwa kuwa takriban 20%. Sehemu nyingine ni mfupa wa uendeshaji: kuendesha na kuweka matoleo, utambulisho na RBAC, hali iliyotolewa nje, usimamizi wa kushindwa, ufuatiliaji wa gharama, tathmini, na udhibiti wa binadamu katika mzunguko. Kuingia uzalishaji ni zaidi kuhusu kujenga kila kitu *kuzunguka* mzunguko wa hoja.
</details>

**2. Unapochagua Wakala Aliyoandaliwa (Hosted Agent) badala ya wakala aliyeandaliwa na mteja (client-hosted agent)?**

<details>
<summary>Jibu</summary>

Chagua wakala aliyeandaliwa unapotaka kudumisha mfumo wako na mzunguko wa hoja wakati Foundry inasimamia kuendesha kontena, kiungo, kuongeza kiwango, utambulisho, na uangalizi. Bado unadumisha msimbo wako na tegemezi zako. Chagua client-hosted unapohitaji msimbo huo kubaki ndani ya mchakato wa programu yako; chagua wakala wa prompt unapotaka Foundry pia imiliki usimamizi wa mchakato.
</details>

**3. Kwa nini wakala anayeweza kupanuka anapaswa kuwa asiye na hali (stateless) katika kumbukumbu ya mchakato wake?**

<details>
<summary>Jibu</summary>

Kwa hivyo mfano wowote unaweza kushughulikia ombi lolote, ambalo ndilo linaloruhusu kupanuka kwa wima bila vikao vilivyo imara (sticky sessions). Hali ya mazungumzo kwa mtumiaji huwekwa nje kwenye duka la mizunguko au huduma ya kumbukumbu. Ikiwa hali ingeishi kwenye kumbukumbu ya mchakato, ungeipoteza baada ya kuanzisha upya na usingeweza kusambaza mzigo huru.
</details>

**4. Tatizo gani routing ya mfano hutasuluhisha, na inahusiana vipi na tathmini?**

<details>
<summary>Jibu</summary>

Routing hutuma maombi rahisi kwa mfano mdogo, wa bei nafuu, na haraka na huhifadhi mfano mkubwa kwa hoja halisi, kudhibiti uchelewa na gharama. Inahusiana na tathmini kwa sababu tathmini ndiyo *inathibitisha* mfano mdogo kuwa wa kutosha kwa darasa la maombi — routing bila tathmini ni kubahatisha.
</details>

**5. Nini maana ya "mlango wa tathmini" na uko wapi katika mzunguko wa maisha?**

<details>
<summary>Jibu</summary>

Mlango wa tathmini hufanya seti ya vipimo vya nje ya mtandao dhidi ya toleo jipya la wakala na kuzuiwa kuanzishwa isipokuwa kiwango cha kupitisha kimefikia kikomo. Upande kati ya "toleo" na "kuanzisha" katika mzunguko wa maisha, ukiufanya ubora kuwa sharti la kutolewa badala ya kitu unachokagua baada ya kusafirisha.
</details>

**6. Kwa nini seva ya MCP inapaswa kuheshimiwa kama mpaka usioaminika katika uzalishaji?**

<details>
<summary>Jibu</summary>

Kwa sababu ni tegemezi ya nje ambayo wakala wako huipigia simu. Unapaswa kufunga toleo lake, kuendesha na utambulisho wa upeo, kuthibitisha matokeo yake, kuzuia kwa kiwango, na kamwe usifunue siri kwa seva hii — nidhamu sawa unayotumia kwa tegemezi yoyote ya mtu wa tatu. Matokeo yake huingizwa katika hoja za wakala wako, kwa hivyo kuamini bila kuthibitisha ni hatari ya usalama.
</details>

**7. Mabadiliko gani moja kawaida huathiri gharama za wakala wa uzalishaji zaidi, na kwa nini?**

<details>
<summary>Jibu</summary>

Kuweka mfano kwa ukubwa sahihi — kutumia mfano mdogo zaidi ambao bado hupita mlango wako wa tathmini. Gharama inaongozwa na tokeni, na mfano mdogo zaidi unaokidhi kiwango cha ubora karibu kila wakati ni wa bei nafuu kuliko mkubwa. Kuweka kumbukumbu na routing hupunguza gharama zaidi, lakini kuchagua mfano wa msingi sahihi kuna athari kubwa ya daraja la kwanza.
</details>

**8. Ni jukumu gani sifa za span kama `customer.tier` na `routed.model` zina katika uangalizi?**

<details>
<summary>Jibu</summary>

Zinageuza fujo mbichi kuwa maswali ya biashara yanayoweza kujibiwa. Bila sifa una ukuta wa spans; nazo unaweza kuuliza "je, wateja wa mashirika wanapelekwa kwa mfano mdogo mara nyingi sana?" au "mfano gani hushughulikia maombi yetu polepole zaidi?" Sifa ndizo unavyogawanya telemetry kwa vipimo vinavyohusiana na operesheni yako.
</details>

## Kazi

Chukua wakala wa huduma kwa wateja kutoka maabara na uboreshe kwa hali maalum: **wakala wa msaada wa bili ya usajili kwa kampuni ya SaaS.**

Kiwanda chako kinapaswa:

1. **Badilisha zana** kwa zile zinazohusiana na bili: `get_subscription_status`, `get_invoice`, na `issue_credit` (mikopo zaidi ya $50 inahitaji idhini ya binadamu).
2. **Ongeza hati tatu za RAG** zinazohusu sera ya kurejeshwa fedha, mzunguko wa bili, na sera ya kusitisha.
3. **Panua seti ya tathmini** hadi kesi nane au zaidi, zikiwemo angalau mbili *zinazopaswa* kusababisha njia ya idhini ya binadamu, na thibitisha mlango wako wa tathmini unapitisha au kushindwa ipasavyo.
4. **Ongeza ripoti moja ya gharama**: baada ya kuendesha maswali kumi mchanganyiko kupitia wakala, chapa ni mangapi yalienda kwa mfano mdogo, mangapi kwa mfano mkubwa, na mangapi yalitimizwa kwa kutoka kwenye kumbukumbu.

Andika aya fupi (katika seli ya markdown) ikielezea kanuni ya routing ya mfano uliyoiambia na jinsi ungeithibitisha kwa trafiki halisi. Hakuna jibu moja sahihi — unakaguliwa kama masuala ya uzalishaji yameunganishwa kwa usahihi.

## Muhtasari

Katika somo hili ulihamisha wakala kutoka mfano hadi uzalishaji na Microsoft Foundry:

- Kupiga hatua kuelekea uzalishaji ni zaidi kuhusu **mfupa wa uendeshaji** kuzunguka mfano — kuendesha, utambulisho, hali, usimamizi wa kushindwa, gharama, ubora, na imani.
- Ulijifunza **mifumo mitatu ya uanzishaji** — client-hosted, Hosted Agents, na Agent Workflows — na lini kila moja inafaa.
- Ulitembea katika **mzunguko wa maisha wa wakala**, ambapo tathmini ya nje ya mtandao **inutumika kama mlango wa utoaji** na uangalizi wa mtandao huleta kushindwa kurudi kwa seti ya majaribio.
- Ulitumia **mbinu za kupanua** — muundo usio na hali, routing ya mfano, kuweka kumbukumbu, na kusimamia mfululizo wenye mipaka — na kuziunganisha na **kuhusika kwa gharama**.
- Ulijiunga na **udhibiti wa mashirika**: RBAC, idhini ya binadamu katika mzunguko, na usalama wa uzalishaji MCP muunganisho.
- Ulijenga **wakala wa msaada kwa wateja tayari kwa uzalishaji** anayejumuisha kila suala hili kwa msimbo unaotumika.

Somo linalofuata linaelekea kinyume: badala ya kupanua mawakala kwenda wingu, utaibanua *chini* kwenye kifaa cha mtaalam kimoja na kuendesha kikamilifu ndani yake.

## Rasilimali Zaidi

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Muhtasari wa Huduma ya Wakala ya Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Mfumo wa Wakala wa Microsoft</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Router ya Mfano katika Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Itifaki ya Muktadha wa Mfano (MCP)</a>

## Somo Lililotangulia

[Kujenga Wakala wa Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa AI wa Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->