# Kupeleka Ajenti Zinazoweza Kuongezwa kwa Uwezo kwa kutumia Microsoft Foundry

![Kupeleka Ajenti Zinazoweza Kuongezwa kwa Uwezo](../../../translated_images/sw/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hadi kufikia hapa kwenye kozi, umeunda ajenti zinazoendeshwa kwenye kompyuta yako, ndani ya daftari, zikiongozwa na `az login` na vigezo vichache vya mazingira. Hiyo ndiyo njia sahihi kabisa ya kujifunza. Lakini si njia sahihi ya kuendesha ajenti ambayo maelfu ya wateja wanaitegemea saa 9 usiku.

Somo hili linahusu tofauti kati ya "inafanya kazi kwenye kompyuta yangu" na "inafanya kazi kwa kutegemewa na kwa gharama nafuu katika mazingira ya uzalishaji." Tunaziba pengo hilo kwa kutumia **Microsoft Foundry** na **Microsoft Foundry Agent Service**, na tunafanya hivyo kwa kujenga ajenti halisi ya usaidizi kwa wateja yenye zana, urejeshaji taarifa, kumbukumbu, tathmini na ufuatiliaji.

## Utangulizi

Somo hili litashughulikia:

- Tofauti kati ya **ajenti ya mfano** na **ajenti iliyowekwa**, na kwa nini mabadiliko haya yanahusu zaidi mambo yote yaliyo *kuuzunguka* muundo.
- **Miundo ya uwekaji** wa ajenti: inayoendeshwa na mteja, inayoendeshwa na huduma (Ajenti Zilizopangishwa), na inayoratibiwa kwa mtiririko wa kazi.
- Mzunguko wa **maisha ya ajenti** kwenye Microsoft Foundry — kuunda, kuweka matoleo, kupeleka, kutathmini, kuchunguza na kustaafisha.
- **Mikakati ya kuongeza uwezo**: uelekezaji wa modeli, uhifadhi wa akiba, ushughulikiaji wa maombi kwa wakati mmoja na usanifu usiohifadhi hali.
- **Uchunguzi wa utendaji** kwa kutumia OpenTelemetry na ufuatiliaji wa Foundry.
- **Uboreshaji wa gharama** kupitia uteuzi wa modeli, uelekezaji na vizingiti vya tathmini.
- **Mambo ya kuzingatia katika biashara**: utawala, idhini ya binadamu na kuendesha seva za MCP kwa usalama katika mazingira ya uzalishaji.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kuchagua muundo sahihi wa uwekaji kwa mzigo fulani wa kazi wa ajenti.
- Kupeleka ajenti kwenye Microsoft Foundry Agent Service ili iwe na matoleo, itawaliwe na ichunguzike.
- Kuweka ufuatiliaji kwa ajenti na kuunganisha mchakato wa tathmini unaoendeshwa kabla ya kila toleo.
- Kutumia uelekezaji wa modeli na uhifadhi wa akiba ili kudhibiti muda wa kusubiri na gharama kwa kiwango kikubwa.
- Kuongeza kizingiti cha idhini ya binadamu kwa vitendo vyenye hatari kubwa na kuunganisha seva ya MCP kwa njia salama katika mazingira ya uzalishaji.

## Mahitaji ya Awali

Somo hili linadhania kuwa umekamilisha masomo yaliyotangulia na una ujuzi wa:

- Kujenga ajenti kwa kutumia [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Somo la 14).
- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [RAG ya Kiajenti](../05-agentic-rag/README.md) (Somo la 5).
- [Kumbukumbu ya Ajenti](../13-agent-memory/README.md) (Somo la 13) na [Itifaki za Kiajenti / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- [Uchunguzi wa Utendaji na Tathmini](../10-ai-agents-production/README.md) (Somo la 10) — somo hili linajengwa moja kwa moja juu yake.

Pia utahitaji:

- Usajili wa **Azure** na mradi wa **Microsoft Foundry** wenye angalau modeli moja ya mazungumzo iliyowekwa.
- Azure CLI **imeingia** kwenye saraka ya mradi, ikiwa na **Foundry User** kwenye mradi. Fuata [ukaguzi wa usanidi na kuingia wa kozi](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ na vifurushi vilivyo kwenye hazina [`requirements.txt`](../../../requirements.txt).

Uwekaji mmoja na data ya sera iliyo kwenye kumbukumbu ya muda vinatosha kwa daftari lote. Ili kujaribu viwango viwili vya uelekezaji, weka `AZURE_AI_SMALL_MODEL` na `AZURE_AI_LARGE_MODEL` kuwa majina halisi ya uwekaji katika mradi huohuo. Kwa Azure AI Search ya hiari, toa zote mbili: `AZURE_SEARCH_SERVICE_ENDPOINT` na ufunguo wa hoja wa kusoma pekee kwenye `AZURE_SEARCH_API_KEY`. Faharasa iliyopo (`contoso-policies`, au `AZURE_SEARCH_INDEX_NAME`) lazima iwe na maandishi ya sera yanayoweza kutafutwa na kuyarejesha katika sehemu ya `content` . Daftari linauliza faharasa; haliundi wala kujaza faharasa hiyo.

## Kutoka kwa Mfano wa Awali hadi Uzalishaji: Nini Hubadilika Kweli

Ajenti ya mfano wa awali na ajenti ya uzalishaji zinashiriki mzunguko uleule wa msingi — kufikiri, kuita zana, kujibu. Kinachobadilika ni kila kitu kinachozunguka mzunguko huo. Huenda modeli ni asilimia 20 tu ya ajenti ya uzalishaji; asilimia 80 iliyobaki ni mifumo ya uendeshaji.

| Jambo linalozingatiwa | Mfano wa awali | Uzalishaji |
| --- | --- | --- |
| **Upangishaji** | Huendeshwa ndani ya daftari lako | Huendeshwa kama huduma iliyopangishwa, yenye matoleo na usambazaji wa hatua kwa hatua |
| **Utambulisho** | Tokeni yako `az login` tokeni | Utambulisho unaodhibitiwa wenye RBAC yenye upeo maalumu |
| **Hali** | Huhifadhiwa kwenye kumbukumbu ya muda na hupotea mfumo unapowashwa upya | Huhamishiwa kwenye hifadhi ya nje (hifadhi ya nyuzi za mazungumzo, huduma ya kumbukumbu) |
| **Hitilafu** | Unaona ufuatiliaji wa hitilafu | Majaribio tena, njia mbadala, foleni ya ujumbe ulioshindwa, arifa |
| **Gharama** | "Ni senti chache tu" | Hufuatiliwa kwa kila ombi, huelekezwa, huhifadhiwa akibani na kupangiwa bajeti |
| **Ubora** | Unakagua matokeo kwa macho | Hutathminiwa kiotomatiki kabla ya kila toleo |
| **Uaminifu** | Unaidhinisha kila kitendo | Sera + ushiriki wa binadamu kwa vitendo hatari |

Kumbuka jedwali hili. Kila sehemu iliyo hapa chini inahusiana na mojawapo ya safu hizi.

## Miundo ya Uwekaji wa Ajenti

Kuna miundo mitatu utakayotumia, mara nyingi kwa pamoja.

Kabla ya kuchagua mazingira ya uzalishaji ya kuendeshea ajenti, linganisha [aina za ajenti za Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Chagua ajenti ya prompt ya Foundry ikiwa modeli, maagizo na zana vinatosha; au ajenti iliyopangishwa ikiwa unahitaji mfumo wako mwenyewe, hali, middleware au uratibu wa ajenti nyingi. Ajenti ya prompt inayotumia kiunzi cha Microsoft Copilot (ya onyesho la kuchungulia) huongeza kazi zinazosimamiwa za faili, zana na ujuzi zenye hatua nyingi, lakini Microsoft haipendekezi onyesho hili la kuchungulia kwa mizigo ya kazi ya uzalishaji. Kiunzi ni chaguo la mazingira ya uendeshaji kwa ajenti ya prompt, si aina tofauti ya ajenti.

### 1. Ajenti Zinazoendeshwa na Mteja

Kipengee cha ajenti huishi ndani ya *mchakato wa* programu yako. Msimbo wako huiita mtoa huduma wa modeli moja kwa moja; mzunguko wa kufikiri huendeshwa kwenye huduma yako. Hivi ndivyo kila somo lililotangulia lilivyofanya.

- **Itumie wakati** unahitaji udhibiti kamili wa mzunguko, middleware maalumu, au unapopachika ajenti ndani ya mfumo wa nyuma uliopo.
- **Hasara**: unawajibika mwenyewe kwa kuongeza uwezo, hali na ustahimilivu.

### 2. Ajenti Zilizopangishwa (Foundry Agent Service)

Pakia msimbo na mfumo wako wa ajenti ndani ya kontena. Msimbo wako unadhibiti mzunguko wa kufikiri na uratibu; Foundry huendesha kontena na kutoa sehemu ya kufikia, utambulisho, kuongeza uwezo na uchunguzi wa utendaji. Hii ni tofauti na ajenti ya prompt, ambapo Foundry pia hudhibiti uratibu.

- **Itumie wakati** unahitaji mfumo wako mwenyewe, hali, middleware au uratibu wa ajenti nyingi huku upangishaji ukidhibitiwa na Foundry.
- **Hasara**: bado unadumisha mantiki na vitegemezi vya ajenti yako, ingawa Foundry inadhibiti upangishaji.

### 3. Mitiririko ya Kazi ya Ajenti

Ajenti nyingi (na zana) huunganishwa kwenye grafu yenye mtiririko wa udhibiti ulio wazi — hatua za mfululizo, matawi, nodi za idhini ya binadamu na vituo vya ukaguzi vinavyodumu na vinavyoweza kusitishwa na kuendelezwa tena. Huu ni uwezo wa **Workflows** wa Microsoft Agent Framework, unaotumika kwa kiwango cha uwekaji.

- **Itumie wakati** kazi moja inahusisha ajenti kadhaa maalumu au inahitaji hatua ya idhini katikati.
- **Hasara**: vipengele vingi zaidi vya kudhibiti; inahitaji uchunguzi wa utendaji katika kiwango cha uratibu.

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

## Mzunguko wa Maisha wa Ajenti kwenye Microsoft Foundry

Kupeleka ajenti si jambo la mara moja tu `push`. Ni mzunguko unaofanana sana na mchakato wa kutoa toleo la programu, kwa sababu hivyo ndivyo ulivyo hasa.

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

Wazo kuu, lililoendelezwa kutoka [Somo la 10](../10-ai-agents-production/README.md): **tathmini ya nje ya mtandao ni kizingiti, si jambo la baadaye.** Toleo jipya la ajenti halitolewi hadi lipite viwango vyako vya tathmini. Kisha uchunguzi wa utendaji mtandaoni hurejesha hitilafu za ulimwengu halisi kwenye seti yako ya majaribio ya nje ya mtandao. Huo ndio mzunguko wote.

## Mikakati ya Kuongeza Uwezo

Kuongeza uwezo wa ajenti ni tofauti na kuongeza uwezo wa API ya wavuti isiyohifadhi hali, kwa sababu kila ombi linaweza kusababisha miito mingi ya gharama kubwa kwa modeli na zana. Mbinu nne ndizo hushughulikia sehemu kubwa ya mzigo.

**Ushughulikiaji wa ombi usiohifadhi hali.** Usihifadhi hali ya kila mtumiaji kwenye kumbukumbu ya mchakato wako. Hifadhi nyuzi za mazungumzo kwenye hifadhi ya nyuzi za Foundry au huduma ya kumbukumbu ili tukio lolote liweze kushughulikia ombi lolote. Hili ndilo linalokuwezesha kuongeza uwezo mlalo — ongeza matukio bila kuhitaji vipindi vinavyobaki kwenye seva ileile.

**Uelekezaji wa modeli.** Si kila ombi linahitaji modeli yako yenye uwezo mkubwa zaidi (na gharama kubwa zaidi) . Elekeza maombi rahisi — uainishaji wa dhamira, majibu mafupi ya kweli — kwenye modeli ndogo na ya haraka, na hifadhi modeli kubwa kwa hoja zinazohitaji kufikiri kwa dhati. Kipengele cha Foundry cha **Model Router** kinaweza kukufanyia hivi, au unaweza kutekeleza uainishaji mwepesi mwenyewe. Utaunda toleo la kujitengenezea mwenyewe kwenye maabara.

**Uhifadhi wa majibu kwenye akiba.** Maswali mengi ya usaidizi hufanana kwa kiasi kikubwa ("nitawezaje kuweka upya nenosiri langu?"). Hifadhi majibu ya maswali ya kawaida kwenye akiba na uyatoe bila kuiita modeli kabisa. Hata kiwango cha wastani cha majibu yanayopatikana kwenye akiba hupunguza gharama na muda wa kusubiri kwa kiasi kikubwa.

**Ushughulikiaji wa maombi kwa wakati mmoja na udhibiti wa msongamano.** Watoa huduma za modeli wana vikomo vya kasi ya maombi. Weka kikomo kwa maombi yanayoshughulikiwa kwa wakati mmoja, jaribu tena huku ukiongeza muda wa kusubiri hatua kwa hatua, na ushughulikie hitilafu kwa utaratibu (jibu la foleni la "tunalifanyia kazi" ni bora kuliko hitilafu ya 500).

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

## Uchunguzi wa Utendaji katika Mazingira ya Uzalishaji

Huwezi kuendesha kitu usichoweza kukiona. Kama ilivyoelezwa kwenye Somo la 10, Microsoft Agent Framework hutoa **OpenTelemetry** ufuatiliaji wa traces moja kwa moja — kila mwito wa modeli, matumizi ya zana na hatua ya uratibu huwa span. Katika uzalishaji, unasafirisha span hizo kwenda Microsoft Foundry (au mfumo mwingine wowote wa nyuma unaooana na OTel) ili uweze:

- Kufuatilia malalamiko ya mteja mmoja kuanzia mwanzo hadi mwisho kupitia kila mwito wa modeli na zana.
- Kufuatilia p50/muda wa kusubiri wa p95 na gharama kwa kila ombi kadiri muda unavyopita.
- Kutoa tahadhari kuhusu ongezeko la viwango vya hitilafu na hitilafu zisizo za kawaida za gharama kabla watumiaji wako (au timu yako ya fedha) hawajazigundua.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Sifa kama vile `customer.tier` na `routed.model` ndizo zinazobadilisha mlolongo wa traces kuwa maswali yanayoweza kujibiwa ("je, wateja wa biashara wanaelekezwa kwenye modeli ndogo mara nyingi kupita kiasi?").

## Uboreshaji wa Gharama

Gharama za ajenti za uzalishaji husababishwa hasa na tokeni. Kuna njia tatu za kuzidhibiti, kwa mpangilio wa athari:

1. **Chagua modeli yenye ukubwa unaofaa.** Modeli ndogo inayopita kizingiti chako cha tathmini karibu kila mara huwa nafuu kuliko modeli kubwa inayopita pia. Tumia tathmini *kuthibitisha* kuwa modeli ndogo inatosha badala ya kuchagua modeli kubwa zaidi kwa tahadhari tu.
2. **Elekeza kulingana na utata.** Kama ilivyoelezwa hapo juu — lipa bei ya modeli kubwa kwa maombi yanayohitaji tu hoja za modeli kubwa.
3. **Tumia akiba kwa wingi.** Mwito wa modeli wa bei nafuu zaidi ni ule usiofanyika kamwe.

Vizingiti vya tathmini na udhibiti wa gharama ni nidhamu ileile inayoangaliwa kutoka pande mbili: tathmini hukuambia kiwango cha chini cha *ubora*, na uelekezaji pamoja na uhifadhi wa akiba hukuweka karibu kadiri iwezekanavyo na gharama ya *kiwango hicho* .

## Mambo ya Kuzingatia katika Uwekaji wa Biashara

**Utawala.** Ajenti Zilizopangishwa hurithi RBAC, usalama wa maudhui na kumbukumbu za ukaguzi za Foundry. Ipe kila ajenti utambulisho unaodhibitiwa wenye ruhusa chache zaidi inazohitaji — ufikiaji wa kusoma pekee kwenye hifadhidata ya maarifa, ufikiaji wenye upeo maalumu kwenye API ya usimamizi wa tiketi, na hakuna zaidi.

**Ushiriki wa binadamu.** Baadhi ya vitendo vina madhara makubwa mno kujiendesha kikamilifu — kurejesha fedha, kufuta akaunti, kupeleka suala kwa timu ya sheria. Microsoft Agent Framework inaunga mkono zana zinazohitaji **idhini** : ajenti hupendekeza kitendo, utekelezaji husitishwa, binadamu huidhinisha au hukataa, kisha mtiririko wa kazi huendelea. Uliona kipengele hiki cha msingi kwenye [Somo la 6](../06-building-trustworthy-agents/README.md); hapa unakiweka kwenye mazingira ya uzalishaji.

**MCP katika uzalishaji.** [MCP](../11-agentic-protocols/README.md) huiwezesha ajenti yako kutumia zana za nje kupitia kiolesura sanifu. Katika uzalishaji, ichukulie kila seva ya MCP kama mpaka usioaminika: bainisha toleo la seva, iendeshe kwa utambulisho wenye upeo maalumu, thibitisha matokeo yake, na usiwahi kuifichulia siri. Seva ya MCP ni kitegemezi, na vitegemezi husasishwa, hukaguliwa na huwekewa vikomo vya kasi.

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

Michoro hiyo mitatu — ya uendelezaji, uwekaji na wakati wa uendeshaji — inaonyesha ajenti ileile katika hatua tatu za maisha yake. Maabara inayofuata itakuongoza katika kuijenga.

## Maabara ya Vitendo: Ajenti ya Usaidizi kwa Wateja Iliyotayari kwa Uzalishaji

Fungua [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) na uifanyie kazi kuanzia mwanzo hadi mwisho. Utaunganisha **ajenti ya usaidizi kwa wateja ya Contoso** yenye kila jambo la uzalishaji lililounganishwa:

1. **Utumiaji wa zana** — angalia hali ya oda na ufungue tiketi za usaidizi.
2. **RAG** — jibu maswali kuhusu sera kutoka kwenye hifadhidata ya maarifa (Azure AI Search, ikiwa na njia mbadala inayotumia kumbukumbu ya muda ili daftari liendeshwe bila rasilimali ya Search).
3. **Kumbukumbu** — mkumbuke mteja katika zamu zote za mazungumzo.
4. **Uelekezaji wa modeli** — kiainishaji cha utata huelekeza kila ombi kwenye modeli ndogo au kubwa.
5. **Uhifadhi wa majibu kwenye akiba** — maswali yanayojirudia hujibiwa kutoka kwenye akiba.
6. **Idhini ya binadamu** — marejesho ya fedha yanayozidi kiwango fulani husitishwa hadi binadamu aidhinishe.
7. **Mchakato wa tathmini** — seti ndogo ya majaribio ya nje ya mtandao hutathmini ajenti na kutumika kama kizingiti cha kutoa toleo.
8. **Uchunguzi wa utendaji** — ufuatiliaji wa OpenTelemetry kuzunguka kila ombi.

### Mwongozo wa Hatua kwa Hatua

Daftari limepangwa ili kila jambo la uzalishaji liwe sehemu inayojitosheleza na inayoweza kuendeshwa. Kiini chake ni kidhibiti cha maombi kinachounganisha uelekezaji na uhifadhi wa akiba:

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

Kizingiti cha tathmini kinacholinda utoaji wa toleo kinaonekana hivi:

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

Soma kila mstari — daftari limeweka vipengele vya msingi kuwa vidogo kimakusudi ili hakuna kitu kilichofichwa nyuma ya mwito wa mfumo.

## Kuthibitisha Ajenti Iliyowekwa kwa Majaribio ya Haraka

Kizingiti cha tathmini kilicho hapo juu huendeshwa *nje ya mtandao* dhidi ya kipengee chako cha ajenti. Ajenti ikishapelekwa kama Ajenti Iliyopangishwa, unahitaji ukaguzi mwingine mmoja wa gharama ndogo zaidi: **je, sehemu ya mwisho iliyowekwa inajibu kweli??**

Kuweka agent kwenye mazingira ya uzalishaji kwa mafanikio kunathibitisha tu kwamba control plane imekubali ufafanuzi — hakuthibitishi kuwa agent inajibu. Kutegemea kitu kisichopatikana, kuelekeza kwenye modeli isiyofaa, au muunganisho ulioisha muda wake kunaweza kuacha uwekaji ukiwa wa kijani lakini usirudishe chochote. Jaribio **la moshi** hubaini hilo ndani ya sekunde, kwa kila uwekaji, bila gharama ya tathmini kamili.

Hifadhi hii ina pipeline ya majaribio ya moshi iliyo tayari kutumika, iliyoundwa kwa kutumia [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalogi** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) ina vidokezo na madai ya uthibitishaji kwa agent wa usaidizi wa Contoso (majibu ya sera yanayotegemea taarifa sahihi, utafutaji wa oda, kubaki kwenye mada, na mwendelezo wa mazungumzo ya zamu nyingi). Katalogi za agent za masomo mengine ziko karibu nayo — tazama [`tests/README.md`](../tests/README.md).
- **Mtiririko wa kazi** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) huingia kwa kutumia Azure OIDC na kutuma kila kidokezo kwa POST kwenye endpoint ya Responses ya agent, na kusababisha kazi ishindwe ikiwa dai lolote la uthibitishaji halitatimizwa.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Iendeshe kutoka kwenye kichupo cha **Actions** mara tu agent yako inapowekwa, ukitoa endpoint ya mradi wako wa Foundry na jina la agent. Utambulisho wa shirikisho hupiga endpoint bila kurekebisha agent: uipe **Foundry Agent Consumer** kwenye agent, au kwenye mradi ili kujaribu agent nyingi. Fikiria tabaka hizi kama piramidi: majaribio ya moshi (je, inapatikana na inajibu?) huendeshwa kwa kila uwekaji, tathmini ya nje ya mtandao (je, inatosha kutolewa?) huendeshwa kabla ya kuidhinisha toleo, na tathmini ya mtandaoni (inafanya kazi vipi katika matumizi halisi?) huendeshwa mfululizo.

## Jaribio la Maarifa

Jaribu uelewa wako kabla ya kuendelea na kazi ya kukabidhiwa.

**1. Kwa makadirio, ni sehemu gani ya agent ya uzalishaji inayohusu “modeli,” na sehemu iliyobaki ni nini?**

<details>
<summary>Jibu</summary>

Modeli ni sehemu ndogo ya mfumo — mara nyingi hukadiriwa kuwa karibu asilimia 20. Sehemu iliyobaki ni muundo msingi wa kiutendaji: upangishaji na udhibiti wa matoleo, utambulisho na RBAC, hali iliyohamishwa nje ya mfumo, ushughulikiaji wa hitilafu, ufuatiliaji wa gharama, tathmini, na vidhibiti vinavyohusisha binadamu. Kuhamia kwenye uzalishaji kunahusu zaidi kujenga kila kitu *kinachozunguka* mzunguko wa kutoa hitimisho.
</details>

**2. Ni wakati gani ungechagua Hosted Agent badala ya agent inayopangishwa na mteja?**

<details>
<summary>Jibu</summary>

Chagua agent inayopangishwa ikiwa unataka kuendelea kutumia mfumo wako mwenyewe na mzunguko wako wa kutoa hitimisho, huku Foundry ikisimamia upangishaji wa kontena, endpoint, upanuzi wa uwezo, utambulisho na ufuatiliaji. Bado unadumisha msimbo na vitegemezi vyako. Chagua upangishaji wa mteja pale msimbo huo unapohitaji kubaki ndani ya mchakato wa programu yako; chagua agent ya prompt unapotaka Foundry isimamie uratibu pia.
</details>

**3. Kwa nini agent inayoweza kupanuliwa lazima isiweke hali kwenye kumbukumbu ya mchakato wake?**

<details>
<summary>Jibu</summary>

Ili mfano wowote uweze kushughulikia ombi lolote, jambo linalowezesha upanuzi mlalo bila kufunga vipindi kwenye mfano mmoja. Hali ya mazungumzo ya kila mtumiaji huhamishwa nje ya mchakato na kuwekwa kwenye hifadhi ya thread au huduma ya kumbukumbu. Ikiwa hali ingehifadhiwa kwenye kumbukumbu ya mchakato, ungeipoteza baada ya kuwasha upya na usingeweza kusambaza mzigo kwa uhuru.
</details>

**4. Uelekezaji wa modeli hutatua tatizo gani, na unahusianaje na tathmini?**

<details>
<summary>Jibu</summary>

Uelekezaji hutuma maombi rahisi kwa modeli ndogo, nafuu na ya haraka, na kuhifadhi modeli kubwa kwa ajili ya hoja zinazohitaji kufikiri kwa kina, hivyo kudhibiti muda wa kusubiri na gharama. Unahusiana na tathmini kwa sababu tathmini ndiyo *inayothibitisha* kuwa modeli ndogo inatosha kwa aina fulani ya maombi — uelekezaji bila tathmini ni kubahatisha.
</details>

**5. “Kizingiti cha tathmini” ni nini, na kinawekwa wapi katika mzunguko wa maisha?**

<details>
<summary>Jibu</summary>

Kizingiti cha tathmini huendesha seti ya majaribio ya nje ya mtandao dhidi ya toleo jipya la agent na huzuia uwekaji isipokuwa kiwango cha ufaulu kivuke kiwango kilichowekwa. Huwa kati ya “toleo” na “uwekaji” katika mzunguko wa maisha, na kufanya ubora kuwa sharti la utoaji badala ya jambo la kukagua baada ya kutoa.
</details>

**6. Kwa nini seva ya MCP inapaswa kuchukuliwa kuwa mpaka usioaminika katika uzalishaji?**

<details>
<summary>Jibu</summary>

Kwa sababu ni kitegemezi cha nje ambacho agent yako hukitumia. Unapaswa kubainisha toleo lake, kuiendesha kwa utambulisho wenye ruhusa finyu, kuthibitisha matokeo yake, kuweka kikomo cha kiwango cha maombi, na kamwe usiifichulie siri — nidhamu ileile unayotumia kwa kitegemezi chochote cha wahusika wengine. Matokeo yake huingia katika mchakato wa kutoa hitimisho wa agent yako, kwa hiyo kuamini bila kuthibitisha ni hatari ya kiusalama.
</details>

**7. Ni mabadiliko gani moja kwa kawaida huwa na athari kubwa zaidi kwa gharama ya agent ya uzalishaji, na kwa nini?**

<details>
<summary>Jibu</summary>

Kuchagua modeli yenye ukubwa unaofaa — kutumia modeli ndogo zaidi ambayo bado inafaulu kizingiti chako cha tathmini. Gharama hutawaliwa na idadi ya tokeni, na modeli ndogo inayofikia kiwango cha ubora karibu kila mara huwa nafuu kuliko modeli kubwa. Kuweka akiba na uelekezaji hupunguza gharama zaidi, lakini kuchagua modeli msingi inayofaa kuna athari kubwa zaidi ya moja kwa moja.
</details>

**8. Sifa za span kama `customer.tier` na `routed.model` zina jukumu gani katika ufuatiliaji?**

<details>
<summary>Jibu</summary>

Hubadilisha trace ghafi kuwa maswali ya biashara yanayoweza kujibiwa. Bila sifa hizo una mkusanyiko wa span; ukiwa nazo unaweza kuuliza “je, wateja wa biashara kubwa wanaelekezwa kwa modeli ndogo mara nyingi mno?” au “ni modeli gani inayoshughulikia maombi yetu ya polepole zaidi?” Sifa ndizo zinazokuwezesha kuchuja data ya telemetry kwa vipengele vinavyojaliwa na shughuli zako.
</details>

## Kazi ya Kukabidhiwa

Chukua agent ya usaidizi kwa wateja kutoka kwenye maabara na uimarishe kwa hali mahususi: **agent wa usaidizi wa malipo ya usajili kwa kampuni ya SaaS.**

Kazi yako iliyowasilishwa inapaswa:

1. **Badilisha zana** ziwe zinazohusika na malipo: `get_subscription_status`, `get_invoice`, na `issue_credit` (salio la zaidi ya $50 lihitaji idhini ya binadamu).
2. **Ongeza hati tatu za RAG** zinazohusu sera ya kurejesha fedha, mzunguko wa malipo na sera ya kughairi ya kampuni.
3. **Panua seti ya tathmini** ifikie angalau hali nane, zikiwemo angalau mbili ambazo *zinapaswa* kuanzisha hatua ya idhini ya binadamu, na uthibitishe kuwa kizingiti chako cha tathmini kinafaulu au kinashindwa ipasavyo.
4. **Ongeza ripoti moja ya gharama**: baada ya kuendesha maulizo kumi mchanganyiko kupitia agent, chapisha ni mangapi yalipelekwa kwa modeli ndogo, mangapi kwa modeli kubwa, na mangapi yalihudumiwa kutoka kwenye akiba.

Andika aya fupi (kwenye kisanduku cha markdown) ukieleza kanuni ya uelekezaji wa modeli uliyochagua na jinsi unavyoweza kuithibitisha kwa kutumia trafiki halisi. Hakuna jibu moja sahihi — tathmini itazingatia kama masuala ya uzalishaji yameunganishwa kwa njia inayolingana.

## Muhtasari

Katika somo hili ulihamisha agent kutoka mfano wa awali hadi uzalishaji kwa kutumia Microsoft Foundry:

- Hatua ya kuhamia uzalishaji inahusu zaidi **muundo msingi wa kiutendaji** unaouzunguka modeli — upangishaji, utambulisho, hali, ushughulikiaji wa hitilafu, gharama, ubora na uaminifu.
- Ulijifunza **mifumo mitatu ya uwekaji** — inayopangishwa na mteja, Hosted Agents na Agent Workflows — na wakati unaofaa kwa kila mmoja.
- Ulipitia **mzunguko wa maisha wa agent**, ambapo tathmini ya nje ya mtandao **hutumika kama kizingiti cha utoaji** na ufuatiliaji wa mtandaoni hurudisha hitilafu kwenye seti ya majaribio.
- Ulitumia **mikakati ya upanuzi** — usanifu usiohifadhi hali, uelekezaji wa modeli, kuweka akiba na udhibiti wa wakati mmoja — na kuiunganisha na **uboreshaji wa gharama**.
- Uliunganisha **vidhibiti vya biashara**: RBAC, idhini inayohusisha binadamu, na ujumuishaji wa MCP ulio salama kwa uzalishaji.
- Uliunda **agent ya usaidizi kwa wateja iliyo tayari kwa uzalishaji** inayounganisha masuala haya yote katika msimbo unaoweza kuendeshwa.

Somo linalofuata linafuata safari iliyo kinyume: badala ya kupanua agent hadi kwenye wingu, utaileta *chini* kwenye kompyuta moja ya msanidi programu na kuiendesha yote ndani ya kifaa hicho.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Muhtasari wa Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router katika Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Uko tayari kuitoa?

Umeona muundo msingi wa kiutendaji unaozunguka agent ya uzalishaji: mifumo ya uwekaji, vizingiti vya tathmini, ufuatiliaji, vidhibiti vya gharama na ulinzi wa biashara. Masomo ya 17 na 18 yanaendelea na kozi hii kwa kujadili agent za ndani na usalama wa agent. Kwa safari tofauti ya uzalishaji ya mwanzo hadi mwisho inayounganisha mbinu hizi kwenye agent moja, angalia:

**[Kujenga Agent za AI Kuanzia Sifuri Hadi Uzalishaji](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** imeundwa kufuatwa kwa mpangilio, kwa kutumia mfano mmoja: agent ya **Kumkaribisha Msanidi Programu**. Inaiongoza agent hiyo katika mzunguko mzima wa maisha:

- **Buni**, kisha **jenga** kwa kutumia Microsoft Agent Framework.
- **Tathmini** katika Microsoft Foundry, kwa kutumia wazo lilelile la kizingiti cha utoaji ulilotumia katika somo hili.
- **Weka** kama agent inayopangishwa na uitayarishe kwa uzalishaji: usimamizi, kumbukumbu, zana mbalimbali kupitia MCP, na A2A.

Kozi hii inaunganisha masuala ya uzalishaji yaliyojadiliwa hapa katika mzunguko mzima wa maisha wa agent moja.

## Somo Lililopita

[Kujenga Agent za Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

## Somo Linalofuata

[Kuunda Agent za AI za Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->