# Pag-de-deploy ng Mga Scalable na Agent gamit ang Microsoft Foundry

![Pag-de-deploy ng Mga Scalable na Agent](../../../translated_images/tl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hanggang sa puntong ito ng kurso, nakabuo ka na ng mga agent na tumatakbo sa laptop mo, sa loob ng notebook, at pinapagana ng `az login` at ilang environment variable. Iyan mismo ang tamang paraan para matuto. Pero hindi iyan ang tamang paraan para magpatakbo ng agent na pinagkakatiwalaan ng libo-libong customer pagsapit ng alas-tres ng madaling-araw.

Tungkol ang araling ito sa agwat sa pagitan ng “gumagana ito sa makina ko” at “maaasahan at abot-kaya itong gumagana sa production.” Isinasara natin ang agwat na iyon gamit ang **Microsoft Foundry** at ang **Microsoft Foundry Agent Service**, at gagawin natin ito sa pamamagitan ng pagbuo ng totoong agent para sa suporta sa customer na may mga tool, retrieval, memory, evaluation, at monitoring.

## Panimula

Tatalakayin sa araling ito ang:

- Ang pagkakaiba ng **prototype na agent** at **na-deploy na agent**, at kung bakit pangunahing tungkol sa lahat ng bagay ang paglipat *sa paligid* ng modelo.
- **Mga pattern ng deployment** para sa mga agent: naka-host sa client, naka-host sa serbisyo (Hosted Agents)at isinasaayos ng workflow.
- Ang **siklo ng buhay ng agent** sa Microsoft Foundry — gumawa, magtakda ng bersyon, mag-deploy, magsuri, magmasid, at magretiro.
- **Mga estratehiya sa pag-scale**: pagruruta ng modelo, caching, concurrency, at walang estadong disenyo.
- **Observability** gamit ang OpenTelemetry at pagsubaybay ng Foundry.
- **Pag-optimize ng gastos** sa pamamagitan ng pagpili ng modelo, pagruruta, at mga gate ng evaluation.
- **Mga konsiderasyon para sa enterprise**: pamamahala, pag-apruba ng tao, at ligtas na pagpapatakbo ng mga MCP server sa production.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Piliin ang tamang pattern ng deployment para sa isang partikular na workload ng agent.
- Mag-deploy ng agent sa Microsoft Foundry Agent Service upang magkaroon ito ng bersyon, mapamahalaan, at mamonitor.
- Lagyan ng instrumentation ang agent para sa tracing at ikonekta ang pipeline ng evaluation na tumatakbo bago ang bawat release.
- Gumamit ng pagruruta ng modelo at caching upang makontrol ang latency at gastos habang lumalaki ang saklaw.
- Magdagdag ng gate para sa pag-apruba ng tao sa mga aksiyong may mataas na panganib at ligtas na isama sa production ang isang MCP server.

## Mga Kinakailangan

Ipinapalagay sa araling ito na natapos mo na ang mga naunang aralin at komportable ka sa:

- Pagbuo ng mga agent gamit ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Aralin 14).
- [Paggamit ng mga Tool](../04-tool-use/README.md) (Aralin 4) at [Agentic RAG](../05-agentic-rag/README.md) (Aralin 5).
- [Memory ng Agent](../13-agent-memory/README.md) (Aralin 13) at [Mga Agentic Protocol / MCP](../11-agentic-protocols/README.md) (Aralin 11).
- [Observability at Evaluation](../10-ai-agents-production/README.md) (Aralin 10) — direktang nakabatay rito ang araling ito.

Kakailanganin mo rin ang:

- Isang **subscription sa Azure** at isang **proyekto sa Microsoft Foundry** na may kahit isang na-deploy na chat model.
- Ang **Azure CLI** nakalagda sa direktoryo ng proyekto, na may **Foundry User** sa proyekto. Sundin ang [mga pagsusuri sa setup at pag-sign in ng kurso](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ at ang mga package sa repository [`requirements.txt`](../../../requirements.txt).

Sapat na ang isang deployment at ang data ng patakaran na nasa memory para sa buong notebook. Para subukan ang dalawang antas ng pagruruta, itakda ang `AZURE_AI_SMALL_MODEL` at `AZURE_AI_LARGE_MODEL` sa mga aktuwal na pangalan ng deployment sa iisang proyekto, halimbawa `gpt-6-luna` para sa maliit na antas at `gpt-5-mini` para sa malaking antas. Tingnan ang [iskedyul ng pagretiro ng mga modelo sa Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) bago pumili. Kung gagamit ng Azure AI Search, ibigay ang dalawa: `AZURE_SEARCH_SERVICE_ENDPOINT` at isang read-only na query key sa `AZURE_SEARCH_API_KEY`. Dapat maglaman ang kasalukuyang index (`contoso-policies`, o `AZURE_SEARCH_INDEX_NAME`) ng mahahanap na teksto ng patakaran at ibalik ito sa isang mababawi na `content` field. Nagku-query ang notebook sa index; hindi ito gumagawa o naglalagay ng laman dito.

## Mula Prototype tungo sa Production: Ano Talaga ang Nagbabago

Magkapareho ang pangunahing loop ng prototype agent at production agent — mangatwiran, tumawag ng mga tool, sumagot. Ang nagbabago ay ang lahat ng nakapalibot sa loop na iyon. Maaaring 20% lang ng production agent ang modelo; ang natitirang 80% ay ang balangkas ng pagpapatakbo.

| Usapin | Prototype | Production |
| --- | --- | --- |
| **Pagho-host** | Tumatakbo sa notebook mo | Tumatakbo bilang naka-host na serbisyo, may bersyon at unti-unting inilulunsad |
| **Pagkakakilanlan** | Ang `az login` token mo | Managed identity na may limitadong saklaw ng RBAC |
| **Estado** | Nasa memory lang at nawawala kapag nag-restart | Inililipat sa panlabas na sistema (imbakan ng thread, serbisyo ng memory) |
| **Pagkabigo** | Ikaw ang nakakakita sa traceback | Mga retry, fallback, dead-letter, at alerto |
| **Gastos** | “Ilang sentimo lang naman” | Sinusubaybayan bawat request, niruruta, naka-cache, at may takdang badyet |
| **Kalidad** | Sinusuri mo mismo ang output | Awtomatikong sinusuri bago ang bawat release |
| **Pagtitiwala** | Ikaw ang nag-aapruba sa bawat aksiyon | Patakaran + pakikilahok ng tao para sa mga mapanganib na aksiyon |

Tandaan ang talahanayang ito. Tumutugma ang bawat seksiyon sa ibaba sa isa sa mga row na ito.

## Mga Pattern ng Deployment ng Agent

May tatlong pattern kang gagamitin, at madalas ay pinagsasama-sama ang mga ito.

Bago pumili ng production runtime, ihambing ang [mga uri ng Microsoft agent sa isang sulyap sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pumili ng Foundry prompt agent kung sapat na ang modelo, mga tagubilin, at mga tool; o ng hosted agent kung kailangan mo ng sarili mong framework, estado, middleware, o orkestrasyon ng maraming agent. Ang prompt agent na may Microsoft Copilot harness (preview) ay nagdaragdag ng pinamamahalaang multi-step na paghawak sa mga file, tool, at skill, pero hindi inirerekomenda ng Microsoft ang preview na ito para sa mga workload sa production. Pagpili ng runtime para sa prompt agent ang harness, hindi ito hiwalay na uri ng agent.

### 1. Mga Agent na Naka-host sa Client

Nasa loob ng *proseso ng application mo* ang object ng agent. Direktang tinatawagan ng code mo ang provider ng modelo; tumatakbo sa serbisyo mo ang loop ng pangangatwiran. Ganito ginawa sa bawat naunang aralin.

- **Gamitin ito kapag** kailangan mo ng ganap na kontrol sa loop, custom na middleware, o isinasama mo ang agent sa isang umiiral na backend.
- **Kapalit nito**: ikaw mismo ang mamamahala sa pag-scale, estado, at katatagan.

### 2. Mga Naka-host na Agent (Foundry Agent Service)

I-package ang sarili mong code at framework ng agent sa isang container. Ikaw ang namamahala sa loop ng pangangatwiran at orkestrasyon; pinapatakbo ng Foundry ang container at ibinibigay ang endpoint, pagkakakilanlan, pag-scale, at observability. Naiiba ito sa prompt agent, kung saan Foundry rin ang namamahala sa orkestrasyon.

- **Gamitin ito kapag** kailangan mo ng sarili mong framework, estado, middleware, o orkestrasyon ng maraming agent na may hosting na pinamamahalaan ng Foundry.
- **Kapalit nito**: ikaw pa rin ang mamamahala sa lohika at mga dependency ng agent mo, kahit Foundry ang namamahala sa hosting.

### 3. Mga Workflow ng Agent

Binubuo ang maraming agent (at tool) bilang isang graph na may tahasang daloy ng kontrol — sunud-sunod na hakbang, pagsasanga, mga node para sa pag-apruba ng tao, at matibay na checkpoint na maaaring huminto at magpatuloy. Ito ang kakayahang **Workflows** ng Microsoft Agent Framework na ginagamit sa saklaw ng deployment.

- **Gamitin ito kapag** saklaw ng isang gawain ang ilang espesyalisadong agent o nangangailangan ito ng hakbang ng pag-apruba sa gitna.
- **Kapalit nito**: mas maraming bahaging gagalaw; nangangailangan ng observability sa antas ng orkestrasyon.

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

## Siklo ng Buhay ng Agent sa Microsoft Foundry

Hindi minsanang gawain ang pag-deploy ng agent `push`. Isa itong loop, at kahawig ito ng siklo ng release ng software dahil iyon mismo ang ginagawa rito.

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

Ang pangunahing ideya, na ipinagpatuloy mula sa [Aralin 10](../10-ai-agents-production/README.md): **ang offline evaluation ay isang gate, hindi isang pahabol na pag-iisip.** Hindi inilalabas ang bagong bersyon ng agent hangga't hindi nito naaabot ang mga threshold ng evaluation mo. Pagkatapos, ibinabalik ng online observability ang mga totoong pagkabigo sa offline na test set mo. Iyan ang buong loop.

## Mga Estratehiya sa Pag-scale

Iba ang pag-scale ng agent sa pag-scale ng isang stateless na web API dahil maaaring mag-trigger ang bawat request ng maraming magastos na pagtawag sa modelo at mga tool. Apat na pamamaraan ang sumasagot sa karamihan ng pangangailangan.

**Pangangasiwa sa mga stateless na request.** Huwag mag-imbak ng estadong partikular sa user sa memory ng proseso mo. Itago ang mga thread ng pag-uusap sa Foundry thread store o sa isang memory service upang mapangasiwaan ng anumang instance ang anumang request. Dahil dito, maaari kang mag-scale nang pahalang — magdagdag ng mga instance nang walang sticky session.

**Pagruruta ng modelo.** Hindi kailangan ng bawat request ang pinakamakapangyarihan (at pinakamahal mong) modelo. Iruta ang mga simpleng request — pag-uuri ng layunin, maiikling sagot na batay sa katotohanan — sa isang maliit at mabilis na modelo, at gamitin lang ang malaking modelo para sa tunay na pangangatwiran. Kayang gawin ito ng **Model Router** ng Foundry para sa iyo, o maaari kang gumawa ng sarili mong magaang classifier. Gagawa ka ng DIY na bersyon sa lab.

**Pag-cache ng mga sagot.** Magkakahawig ang maraming query para sa suporta (“paano ko ire-reset ang password ko?”). I-cache ang mga sagot sa karaniwang tanong at ibigay ang mga ito nang hindi na tinatawag ang modelo. Kahit katamtaman lang ang dami ng cache hit, malaki na ang naibabawas nito sa gastos at latency.

**Concurrency at backpressure.** May mga rate limit ang mga provider ng modelo. Limitahan ang concurrency, gumamit ng mga retry na may exponential backoff, at maayos na pangasiwaan ang mga pagkabigo (mas mabuti ang nakapilang sagot na “inaasikaso na namin” kaysa sa 500).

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

## Observability sa Production

Hindi mo mapapatakbo ang hindi mo nakikita. Gaya ng tinalakay sa Aralin 10, likas na naglalabas ang Microsoft Agent Framework ng mga **trace ng OpenTelemetry** — nagiging span ang bawat pagtawag sa modelo, paggamit ng tool, at hakbang ng orkestrasyon. Sa production, ine-export mo ang mga span na iyon sa Microsoft Foundry (o sa anumang backend na tugma sa OTel) para magawa mong:

- Subaybayan ang isang reklamo ng customer mula simula hanggang dulo sa bawat pagtawag sa modelo at tool.
- Subaybayan ang p50/latency ng p95 at gastos bawat request sa paglipas ng panahon.
- Magpaalerto sa biglaang pagtaas ng rate ng error at kakaibang gastos bago ito mapansin ng mga user mo (o ng pangkat mo sa pananalapi) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Ang mga attribute gaya ng `customer.tier` at `routed.model` ang nagbibigay-daan para makasagot ng mga tanong gamit ang napakaraming trace (“masyado bang madalas iruta sa maliit na modelo ang mga customer na enterprise?”).

## Pag-optimize ng Gastos

Mga token ang pangunahing pinagmumulan ng gastos sa mga production agent. Tatlong paraan para mabawasan ito, ayon sa laki ng epekto:

1. **Piliin ang modelong angkop sa pangangailangan.** Halos palaging mas mura ang maliit na modelong pumapasa sa evaluation gate mo kaysa sa malaking modelong pumapasa rin. Gamitin ang evaluation para *patunayan* na sapat ang husay ng maliit na modelo, sa halip na awtomatikong piliin ang pinakamalaking modelo dahil sa pag-iingat.
2. **Iruta batay sa pagiging komplikado.** Gaya ng nabanggit — magbayad sa presyo ng malaking modelo lamang para sa mga request na nangangailangan ng pangangatwiran nito.
3. **Gumamit nang husto ng caching.** Ang pinakamurang pagtawag sa modelo ay ang hindi mo kailanman ginawa.

Iisang disiplina ang mga gate ng evaluation at pagkontrol sa gastos, na tinitingnan mula sa dalawang anggulo: sinasabi sa iyo ng evaluation ang *pinakamababang katanggap-tanggap na kalidad*, at inilalapit ka ng pagruruta at caching hangga't maaari sa *gastos* na tumutugma sa pinakamababang antas ng kalidad na iyon.

## Mga Konsiderasyon sa Enterprise Deployment

**Pamamahala.** Namamana ng Hosted Agents ang RBAC, kaligtasan ng nilalaman, at audit logging ng Foundry. Bigyan ang bawat agent ng managed identity na may pinakamababang pribilehiyong kailangan nito — read-only na access sa knowledge base, limitadong access sa ticketing API, at wala nang iba.

**Pakikilahok ng tao.** Masyadong mabigat ang ilang aksiyon para ganap na i-automate — pagbibigay ng refund, pagbura ng account, o pag-escalate sa pangkat legal. Sinusuportahan ng Microsoft Agent Framework ang mga tool na **nangangailangan ng pag-apruba** : iminumungkahi ng agent ang aksiyon, humihinto ang pagpapatupad, nag-aapruba o tumatanggi ang isang tao, at nagpapatuloy ang workflow. Nakita mo ang batayang mekanismo sa [Aralin 6](../06-building-trustworthy-agents/README.md); dito mo ito ide-deploy.

**MCP sa production.** [Hinahayaan ng MCP](../11-agentic-protocols/README.md) na gumamit ang agent mo ng mga panlabas na tool sa pamamagitan ng karaniwang interface. Sa production, ituring ang bawat MCP server bilang hangganang hindi mapagkakatiwalaan: tukuyin ang bersyon ng server, patakbuhin ito gamit ang limitadong pagkakakilanlan, beripikahin ang mga output nito, at huwag kailanman maglantad ng mga lihim dito. Dependency ang MCP server, at kailangang maglagay ng patch, magsagawa ng audit, at magtakda ng rate limit sa mga dependency.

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

Ipinapakita ng tatlong diagram na iyon — development, deployment, runtime — ang iisang agent sa tatlong yugto ng buhay nito. Gagabayan ka ng kasunod na lab sa pagbuo nito.

## Praktikal na Lab: Agent para sa Suporta sa Customer na Handa sa Production

Buksan ang [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) at sundan ito mula simula hanggang dulo. Bubuuin mo ang isang **agent ng suporta sa customer ng Contoso** na nakaayos para matugunan ang bawat pangangailangan sa production:

1. **Pagtawag sa mga tool** — hanapin ang status ng order at gumawa ng mga support ticket.
2. **RAG** — sumagot sa mga tanong tungkol sa patakaran mula sa knowledge base (Azure AI Search, na may fallback na nasa memory upang tumakbo ang notebook nang walang Search resource).
3. **Memory** — tandaan ang customer sa bawat palitan ng mensahe sa pag-uusap.
4. **Pagruruta ng modelo** — niruruta ng classifier ng pagiging komplikado ang bawat request sa maliit o malaking modelo.
5. **Pag-cache ng mga sagot** — kinukuha sa cache ang mga paulit-ulit na tanong.
6. **Pag-apruba ng tao** — humihinto ang bawat refund para sa pagpapasya, at ipinapasa sa isang tao para aprubahan ang mga refund na lampas sa itinakdang limitasyon.
7. **Pipeline ng evaluation** — sinusuri ng maliit na offline test set ang agent at nagsisilbing gate para sa release.
8. **Observability** — pagsubaybay gamit ang OpenTelemetry sa bawat request.

### Gabay sa Hakbang-hakbang

Inayos ang notebook upang maging sariling seksiyon na puwedeng patakbuhin ang bawat usapin sa production. Ang pinakapuso nito ay ang request handler na pinagsasama ang pagruruta at caching:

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

Ganito ang hitsura ng evaluation gate na nagbabantay sa release:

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

Basahin ang bawat linya — sadyang pinananatiling simple ng notebook ang mga batayang mekanismo upang walang nakatago sa likod ng tawag sa framework.

## Pagpapatunay sa Na-deploy na Agent Gamit ang mga Smoke Test

Pinapatakbo ng evaluation gate sa itaas ang *offline* laban sa object ng iyong agent. Kapag na-deploy na ang agent bilang Hosted Agent, kailangan mo pa ng isa pang mas murang pagsusuri: **talaga bang sumasagot ang na-deploy na endpoint?**

Pinatutunayan lang ng matagumpay na deployment na tinanggap ng control plane ang depinisyon — hindi nito pinatutunayang tumutugon ang agent. Maaaring magresulta sa berdeng deployment na walang ibinabalik ang nawawalang dependency, maling pag-route sa modelo, o nag-expire na koneksyon. Isang **smoke test** ang nakakakita nito sa loob lang ng ilang segundo, sa bawat deployment, nang hindi gumagastos para sa buong evaluation.

May handa nang gamitin na pipeline para sa smoke test ang repository na ito, na binuo gamit ang [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) naglalaman ng mga prompt at assertion para sa Contoso support agent (mga sagot sa patakaran na nakabatay sa pinagmulan, paghahanap ng order, pananatili sa paksa, at pagpapatuloy ng thread sa maraming palitan ng mensahe). Nasa tabi nito ang mga catalog para sa mga agent ng iba pang aralin — tingnan ang [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) na nagla-log in gamit ang Azure OIDC at nagpapadala ng POST para sa bawat prompt sa Responses endpoint ng agent, at pinapabagsak ang trabaho kapag may hindi natugunang assertion.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Patakbuhin ito mula sa tab na **Actions** kapag na-deploy na ang agent mo; ibigay ang endpoint ng proyekto mo sa Foundry at ang pangalan ng agent. Tinatawagan ng federated identity ang endpoint nang hindi binabago ang agent: bigyan ito ng pahintulot na **Foundry Agent Consumer** sa agent, o sa proyekto para masubukan ang maraming agent. Isipin ang mga layer bilang isang piramide: sinasagot ng smoke test ang tanong na (maaabot ba ito at tumutugon?) na pinapatakbo sa bawat deployment; sinasagot ng offline evaluation ang tanong na (sapat ba ang kalidad nito para ilabas?) na pinapatakbo bago ang pag-promote; at sinasagot ng online evaluation ang tanong na (kumusta ang takbo nito sa aktuwal na paggamit?) na patuloy na tumatakbo.

## Pagsusuri ng Kaalaman

Subukin ang iyong pagkaunawa bago magpatuloy sa takdang-gawain.

**1. Humigit-kumulang gaano kalaking bahagi ng isang production agent ang “modelo,” at ano ang natitira?**

<details>
<summary>Sagot</summary>

Maliit na bahagi lang ng sistema ang modelo — madalas sabihing nasa 20% ito. Ang natitira ay ang balangkas ng pagpapatakbo: pagho-host at paglalagay ng bersyon, pagkakakilanlan at RBAC, panlabas na estado, pangangasiwa ng mga pagkabigo, pagsubaybay sa gastos, evaluation, at mga kontrol na may pakikilahok ng tao. Kadalasang tungkol sa pagbuo ng lahat ng bagay *sa paligid ng* paikot ng pangangatwiran.
</details>

**2. Kailan mo pipiliin ang Hosted Agent sa halip na agent na naka-host sa client?**

<details>
<summary>Sagot</summary>

Pumili ng hosted agent kapag gusto mong panatilihin ang sarili mong framework at paikot ng pangangatwiran, habang pinamamahalaan naman ng Foundry ang pagho-host ng container, endpoint, pag-scale, pagkakakilanlan, at observability. Ikaw pa rin ang nagpapanatili ng code at mga dependency mo. Piliin ang client-hosted kapag kailangang manatili ang code sa loob ng proseso ng sarili mong application; piliin naman ang prompt agent kung gusto mo ring ipaubaya sa Foundry ang orchestration.
</details>

**3. Bakit kailangang walang state sa sarili nitong process memory ang isang agent na kayang mag-scale?**

<details>
<summary>Sagot</summary>

Para kayang humawak ng kahit anong request ang alinmang instance, na siyang nagpapahintulot sa horizontal scaling nang walang sticky session. Inilalagay sa labas ang state ng pag-uusap ng bawat user, sa thread store o memory service. Kung nasa process memory ang state, mawawala ito kapag nag-restart at hindi mo malayang maipapamahagi ang load.
</details>

**4. Anong problema ang nilulutas ng model routing, at paano ito nauugnay sa evaluation?**

<details>
<summary>Sagot</summary>

Ipinapadala ng routing ang mga simpleng request sa maliit, mura, at mabilis na modelo, at inilalaan ang malaking modelo para sa mga request na talagang nangangailangan ng pangangatwiran; sa gayon, nakokontrol ang latency at gastos. Nauugnay ito sa evaluation dahil evaluation ang *nagpapatunay* na sapat ang husay ng maliit na modelo para sa isang kategorya ng mga request — panghuhula lang ang routing kung walang evaluation.
</details>

**5. Ano ang “evaluation gate” at saan ito matatagpuan sa lifecycle?**

<details>
<summary>Sagot</summary>

Sinusubukan ng evaluation gate ang isang bagong bersyon ng agent gamit ang offline test set at hinaharang ang deployment maliban kung lampas sa itinakdang threshold ang pass rate. Nasa pagitan ito ng “bersyon” at “deployment” sa lifecycle, kaya nagiging paunang kondisyon sa paglalabas ang kalidad sa halip na isang bagay na susuriin pagkatapos maglabas.
</details>

**6. Bakit dapat ituring na hindi pinagkakatiwalaang hangganan ang MCP server sa production?**

<details>
<summary>Sagot</summary>

Dahil isa itong panlabas na dependency na tinatawagan ng agent mo. Dapat mong i-pin ang bersyon nito, patakbuhin ito gamit ang may limitasyong pagkakakilanlan, patunayan ang mga output nito, limitahan ang rate nito, at huwag kailanman maglantad ng mga lihim dito — kaparehong pag-iingat na ginagamit mo sa anumang dependency ng third party. Dumadaloy ang mga output nito papunta sa pangangatwiran ng agent mo, kaya panganib sa seguridad ang pagtitiwala rito nang walang validation.
</details>

**7. Aling iisang pagbabago ang karaniwang may pinakamalaking epekto sa gastos ng production agent, at bakit?**

<details>
<summary>Sagot</summary>

Pagpili ng modelong akma sa pangangailangan — paggamit sa pinakamaliit na modelong pumapasa pa rin sa evaluation gate mo. Mga token ang pangunahing pinagmumulan ng gastos, at halos palaging mas mura ang mas maliit na modelong nakatutugon sa pamantayan ng kalidad kaysa sa mas malaking modelo. Lalo pang nagpapababa ng gastos ang caching at routing, pero ang pagpili ng tamang batayang modelo ang may pinakamalaking pangunahing epekto.
</details>

**8. Ano ang papel ng mga span attribute gaya ng `customer.tier` at `routed.model` sa observability?**

<details>
<summary>Sagot</summary>

Ginagawa nilang mga tanong sa negosyo na masasagot ang mga hilaw na trace. Kung walang attribute, pader lang ng mga span ang makikita mo; kapag mayroon nito, maaari mong itanong kung “masyado bang madalas i-route ang mga enterprise customer sa maliit na modelo?” o “aling modelo ang humahawak sa pinakamabagal naming mga request?” Sa pamamagitan ng mga attribute, naihihiwa-hiwalay mo ang telemetry ayon sa mga dimensyong mahalaga sa pagpapatakbo mo.
</details>

## Takdang-gawain

Kunin ang customer support agent mula sa lab at patibayin ito para sa isang partikular na sitwasyon: **isang subscription billing support agent para sa isang SaaS company.**

Dapat kasama sa isusumite mo ang:

1. **Palitan ang mga tool** ng mga tool na angkop sa billing: `get_subscription_status`, `get_invoice`, at `issue_credit` (mga credit na lampas sa $50 ay mangangailangan ng pag-apruba ng tao).
2. **Magdagdag ng tatlong RAG na dokumento** na sumasaklaw sa patakaran ng kumpanya tungkol sa refund, billing cycle, at pagkansela.
3. **Palawakin ang evaluation set** hanggang sa hindi bababa sa walong kaso, kasama ang hindi bababa sa dalawang kasong *dapat* magpasimula sa proseso ng pag-apruba ng tao, at tiyaking tama ang pagpasa o pagbagsak ng evaluation gate mo.
4. **Magdagdag ng isang ulat sa gastos**: pagkatapos magpatakbo ng sampung magkakahalong query sa agent; ilimbag kung ilan ang napunta sa maliit na modelo, ilan sa malaking modelo, at ilan ang nasagot mula sa cache.

Sumulat ng maikling talata (sa isang markdown cell) na nagpapaliwanag kung anong tuntunin sa model routing ang pinili mo at kung paano mo ito susuriin gamit ang totoong trapiko. Walang iisang tamang sagot — susuriin kung magkakaugnay na naipatupad ang mga usaping pang-production.

## Buod

Sa araling ito, inilipat mo ang isang agent mula prototype tungo sa production gamit ang Microsoft Foundry:

- Pangunahing binubuo ang paglipat tungo sa production ng **balangkas ng pagpapatakbo** sa paligid ng modelo — pagho-host, pagkakakilanlan, state, pangangasiwa ng mga pagkabigo, gastos, kalidad, at tiwala.
- Natutuhan mo ang tatlong **pattern ng deployment** — client-hosted, Hosted Agents, at Agent Workflows — at kung kailan angkop ang bawat isa.
- Tinahak mo ang **lifecycle ng agent**, kung saan ang offline **evaluation ang nagsisilbing hadlang bago ilabas** at ibinabalik ng online observability sa test set ang mga pagkabigo.
- Ginamit mo ang mga **estratehiya sa pag-scale** — disenyong walang state, model routing, caching, at concurrency na may takda — at iniugnay mo ang mga ito sa **pag-optimize ng gastos**.
- Nagpatupad ka ng **mga kontrol para sa enterprise**: RBAC, pag-apruba na may pakikilahok ng tao, at ligtas sa production na integrasyon ng MCP.
- Bumuo ka ng **customer support agent na handa para sa production** na pinagsasama-sama ang lahat ng usaping ito sa code na maaaring patakbuhin.

Kabaligtaran naman ang direksiyon ng susunod na aralin: sa halip na palakihin ang mga agent sa cloud, ibabalik mo ang mga ito *pababa* sa iisang makina ng developer at patatakbuhin nang lokal ang mga ito.

## Mga Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasyon ng Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pangkalahatang-ideya ng Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Handa ka na bang ilabas ito?

Nakita mo na ang balangkas ng pagpapatakbo sa paligid ng production agent: mga pattern ng deployment, evaluation gate, observability, mga kontrol sa gastos, at mga pananggalang para sa enterprise. Ipinagpapatuloy ng Aralin 17 at 18 ang kursong ito sa pamamagitan ng mga lokal na agent at seguridad ng agent. Para sa hiwalay at kumpletong paglalakbay tungo sa production na pinagsasama-sama ang mga gawaing ito sa iisang agent, tingnan ang:

**[Pagbuo ng mga AI Agent Mula Simula Hanggang Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** idinisenyong sundan nang sunod-sunod gamit ang iisang halimbawa: isang **agent para sa onboarding ng developer**. Dadalhin nito ang agent na iyon sa buong lifecycle:

- **Idisenyo**, at pagkatapos ay **buuin** gamit ang Microsoft Agent Framework.
- **Suriin** sa Microsoft Foundry, gamit ang kaparehong ideya ng hadlang bago ilabas na ginamit mo sa araling ito.
- **I-deploy** bilang hosted agent at ihanda ito para sa production: pamamahala, memorya, toolbox sa MCP, at A2A.

Pinag-uugnay ng kurso ang mga usaping pang-production na tinalakay rito sa buong lifecycle ng iisang agent.

## Nakaraang Aralin

[Pagbuo ng mga Agent na Gumagamit ng Computer (CUA)](../15-browser-use/README.md)

## Susunod na Aralin

[Paglikha ng mga Lokal na AI Agent](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->