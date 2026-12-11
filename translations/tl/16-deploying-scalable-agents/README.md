# Pag-de-deploy ng mga Scalable Agent gamit ang Microsoft Foundry

![Pag-de-deploy ng mga Scalable Agent](../../../translated_images/tl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hanggang sa puntong ito ng kurso, nakabuo ka na ng mga agent na tumatakbo sa laptop mo, sa loob ng notebook, at pinapatakbo ng `az login` at ilang environment variable. Iyan mismo ang tamang paraan para matuto. Pero hindi iyan ang tamang paraan para magpatakbo ng agent na pinagkakatiwalaan ng libo-libong customer kahit alas-tres ng madaling-araw.

Tungkol ang araling ito sa agwat sa pagitan ng “gumagana ito sa makina ko” at “maaasahan at abot-kaya itong gumagana sa production.” Isinasara natin ang agwat na iyon gamit ang **Microsoft Foundry** at ang **Microsoft Foundry Agent Service**, at gagawin natin ito sa pamamagitan ng pagbuo ng totoong customer support agent na may mga tool, retrieval, memory, evaluation, at monitoring.

## Panimula

Tatalakayin sa araling ito ang:

- Pagkakaiba ng isang **prototype agent** at isang **deployed agent**, at kung bakit pangunahing nakatuon ang paglipat sa lahat ng bagay na *nakapaligid sa* modelo.
- **Mga pattern ng deployment** para sa mga agent: client-hosted, service-hosted (Hosted Agents), at workflow-orchestrated.
- Ang **siklo ng buhay ng agent** sa Microsoft Foundry — gumawa, magtakda ng bersyon, mag-deploy, magsagawa ng evaluation, mag-obserba, at magretiro.
- **Mga estratehiya sa pag-scale**: pag-route ng modelo, caching, concurrency, at stateless na disenyo.
- **Observability** gamit ang OpenTelemetry at Foundry tracing.
- **Pag-optimize ng gastos** sa pamamagitan ng pagpili ng modelo, routing, at mga evaluation gate.
- **Mga konsiderasyon para sa enterprise**: pamamahala, pag-apruba ng tao, at ligtas na pagpapatakbo ng mga MCP server sa production.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Piliin ang angkop na pattern ng deployment para sa isang partikular na workload ng agent.
- Mag-deploy ng agent sa Microsoft Foundry Agent Service upang magkaroon ito ng bersyon, mapamahalaan, at masubaybayan.
- Lagyan ng instrumentation ang agent para sa tracing at mag-ugnay ng evaluation pipeline na tumatakbo bago ang bawat release.
- Gumamit ng model routing at caching para mapanatiling kontrolado ang latency at gastos habang lumalawak ang saklaw.
- Magdagdag ng human approval gate para sa mga aksiyong may mataas na panganib at magsama ng MCP server sa paraang ligtas para sa production.

## Mga Kinakailangan

Ipinapalagay sa araling ito na natapos mo na ang mga naunang aralin at komportable ka sa:

- Pagbuo ng mga agent gamit ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Aralin 14).
- [Paggamit ng mga Tool](../04-tool-use/README.md) (Aralin 4) at [Agentic RAG](../05-agentic-rag/README.md) (Aralin 5).
- [Agent Memory](../13-agent-memory/README.md) (Aralin 13) at [Mga Agentic Protocol / MCP](../11-agentic-protocols/README.md) (Aralin 11).
- [Observability at Evaluation](../10-ai-agents-production/README.md) (Aralin 10) — direktang nakabatay rito ang araling ito.

Kakailanganin mo rin ang:

- Isang **Azure subscription** at isang **Microsoft Foundry project** na may kahit isang naka-deploy na chat model.
- Ang **Azure CLI** na naka-sign in sa direktoryo ng project, na may **Foundry User** sa project. Sundin ang [mga pagsusuri sa pag-setup at pag-sign in ng kurso](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ at ang mga package sa repository [`requirements.txt`](../../../requirements.txt).

Sapat na para sa buong notebook ang isang deployment at ang in-memory na data ng polisiya. Para subukan ang dalawang routing tier, itakda ang `AZURE_AI_SMALL_MODEL` at `AZURE_AI_LARGE_MODEL` sa mga aktuwal na pangalan ng deployment sa iisang project. Para sa opsyonal na Azure AI Search, ibigay ang dalawa: `AZURE_SEARCH_SERVICE_ENDPOINT` at isang read-only na query key sa `AZURE_SEARCH_API_KEY`. Dapat maglaman ang umiiral na index (`contoso-policies`, o `AZURE_SEARCH_INDEX_NAME`) ng tekstong polisiya na puwedeng hanapin at maibalik bilang retrievable na `content` field. Nagku-query ang notebook sa index; hindi ito gumagawa o naglalagay ng laman dito.

## Mula Prototype tungo sa Production: Ano Talaga ang Nagbabago

Pareho ang pangunahing loop ng prototype agent at production agent — mangatwiran, tumawag ng mga tool, sumagot. Ang nagbabago ay ang lahat ng nakapalibot sa loop na iyon. Marahil 20% lang ng production agent ang modelo; ang natitirang 80% ay ang operasyonal na balangkas.

| Aspeto | Prototype | Production |
| --- | --- | --- |
| **Pagho-host** | Tumatakbo sa notebook mo | Tumatakbo bilang naka-host na serbisyo, may bersyon at unti-unting inilalabas |
| **Pagkakakilanlan** | Ang `az login` token | Managed identity na may limitadong RBAC |
| **State** | Nasa memorya lang; nawawala kapag nag-restart | Inililipat sa panlabas na imbakan (thread store, memory service) |
| **Pagkabigo** | Ikaw ang nakakakita ng traceback | Mga retry, fallback, dead-letter, alerto |
| **Gastos** | “Ilang sentimo lang naman” | Sinusubaybayan sa bawat request, niruruta, kino-cache, at nilalagyan ng budget |
| **Kalidad** | Ikaw ang tumitingin sa output | Awtomatikong sinusuri bago ang bawat release |
| **Tiwala** | Ikaw ang nag-aapruba sa bawat aksiyon | Polisiya + human-in-the-loop para sa mga mapanganib na aksiyon |

Tandaan ang talahanayang ito. Tumutugma ang bawat seksiyon sa ibaba sa isa sa mga row na ito.

## Mga Pattern ng Agent Deployment

May tatlong pattern kang gagamitin, kadalasan ay pinagsasama-sama pa.

Bago pumili ng production runtime, ikumpara ang [mga uri ng Microsoft agent sa madaling sabi sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pumili ng Foundry prompt agent kapag sapat na ang modelo, mga tagubilin, at mga tool; o pumili ng hosted agent kapag kailangan mo ng sarili mong framework, state, middleware, o orkestrasyon ng maraming agent. Ang prompt agent na may Microsoft Copilot harness (preview) ay nagdaragdag ng pinamamahalaang multi-step na pagproseso ng file, tool, at skill, pero hindi inirerekomenda ng Microsoft ang preview na ito para sa mga production workload. Runtime na pagpipilian ito para sa prompt agent, hindi hiwalay na uri ng agent.

### 1. Mga Client-Hosted Agent

Nasa loob ng proseso ng *iyong* application ang object ng agent. Direktang tinatawag ng code mo ang model provider; tumatakbo ang reasoning loop sa serbisyo mo. Ganito ang ginawa sa bawat naunang aralin.

- **Gamitin ito kapag** kailangan mo ng ganap na kontrol sa loop, custom na middleware, o isinasama mo ang agent sa isang umiiral na backend.
- **Kapalit nito**: ikaw mismo ang mamamahala sa pag-scale, state, at resilience.

### 2. Mga Hosted Agent (Foundry Agent Service)

I-package ang sarili mong agent code at framework sa isang container. Ikaw ang namamahala sa reasoning loop at orkestrasyon sa pamamagitan ng code mo; pinapatakbo ng Foundry ang container at nagbibigay ng endpoint, identity, scaling, at observability. Naiiba ito sa prompt agent, kung saan Foundry rin ang namamahala sa orkestrasyon.

- **Gamitin ito kapag** kailangan mo ng sarili mong framework, state, middleware, o orkestrasyon ng maraming agent na naka-host at pinamamahalaan ng Foundry.
- **Kapalit nito**: ikaw pa rin ang magpapanatili ng lohika at mga dependency ng agent mo, kahit Foundry ang namamahala sa pagho-host.

### 3. Mga Workflow ng Agent

Pinagsasama-sama ang maraming agent (at tool) sa isang graph na may tahasang control flow — sunud-sunod na hakbang, pagsasanga, mga node para sa pag-apruba ng tao, at mga matibay na checkpoint na puwedeng huminto at magpatuloy. Ito ang kakayahan ng Microsoft Agent Framework na tinatawag na **Workflows** na ginagamit sa deployment scale.

- **Gamitin ito kapag** umaabot sa ilang espesyalistang agent ang iisang gawain o nangangailangan ito ng hakbang para sa pag-apruba sa kalagitnaan.
- **Kapalit nito**: mas maraming bahaging kailangang pamahalaan; kailangan ng observability sa antas ng orkestrasyon.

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

## Ang Siklo ng Buhay ng Agent sa Microsoft Foundry

Hindi minsanang gawain ang pag-deploy ng agent `push`. Isa itong siklo, at kahawig ito ng siklo ng paglalabas ng software dahil iyon mismo ito.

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

Ang pangunahing ideya, na nagmula sa [Aralin 10](../10-ai-agents-production/README.md): **ang offline evaluation ay gate, hindi bagay na idinadagdag sa huli.** Hindi inilalabas ang bagong bersyon ng agent hangga't hindi nito naaabot ang mga threshold ng evaluation mo. Pagkatapos, ibinabalik ng online observability ang mga totoong pagkabigo sa offline test set mo. Iyan ang buong siklo.

## Mga Estratehiya sa Pag-scale

Iba ang pag-scale ng agent sa pag-scale ng stateless na web API, dahil maaaring magpasimula ang bawat request ng maraming mamahaling tawag sa modelo at tool. Apat na teknik ang sumasaklaw sa malaking bahagi ng pangangailangan.

**Stateless na paghawak ng request.** Huwag magtago ng state ng bawat user sa memorya ng proseso mo. I-save ang mga thread ng pag-uusap sa Foundry thread store o sa isang memory service para mahawakan ng kahit anong instance ang kahit anong request. Dahil dito, makakapag-scale ka nang pahalang — magdagdag ng mga instance nang hindi nangangailangan ng sticky session.

**Model routing.** Hindi lahat ng request ay nangangailangan ng pinakamalakas (at pinakamahal) na modelo mo. I-route ang mga simpleng request — gaya ng pag-uuri ng intent at maiikling sagot na batay sa katotohanan — sa maliit at mabilis na modelo; at ilaan ang malaking modelo para sa mga talagang nangangailangan ng pangangatwiran. Magagawa ito para sa iyo ng **Model Router** , o maaari kang gumawa ng sarili mong magaan na classifier. Gagawa ka ng DIY na bersyon sa lab.

**Response caching.** Maraming query sa support ang halos magkakapareho (“paano ko ire-reset ang password ko?”). I-cache ang mga sagot sa karaniwang tanong at ihatid ang mga ito nang hindi tinatawag ang modelo. Kahit katamtamang dalas ng cache hit ay makabuluhang nagpapababa ng gastos at latency.

**Concurrency at backpressure.** May mga rate limit ang mga model provider. Limitahan ang concurrency, gumamit ng mga retry na may exponential backoff, at maayos na humawak ng mga pagkabigo (mas mabuti ang nakapilang sagot na “inaasikaso na namin” kaysa sa 500).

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

Hindi mo mapapatakbo ang hindi mo nakikita. Gaya ng tinalakay sa Aralin 10, likas na naglalabas ang Microsoft Agent Framework ng mga **OpenTelemetry** trace — nagiging span ang bawat tawag sa modelo, pag-invoke ng tool, at hakbang sa orkestrasyon. Sa production, ine-export mo ang mga span na iyon sa Microsoft Foundry (o sa anumang backend na tugma sa OTel) para magawa mo ang mga sumusunod:

- Subaybayan ang isang reklamo ng customer mula simula hanggang dulo, sa lahat ng tawag sa modelo at tool.
- Subaybayan ang p50/latency na p95 at gastos sa bawat request sa paglipas ng panahon.
- Magpaalerto kapag dumami ang error o may kakaibang gastos bago ito mapansin ng mga user mo (o ng finance team mo) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Ang mga attribute gaya ng `customer.tier` at `routed.model` ang nagbibigay-kakayahan na makasagot ng mga tanong gamit ang sandamakmak na trace (“Masyado bang madalas i-route ang mga enterprise customer sa maliit na modelo?”).

## Pag-optimize ng Gastos

Mga token ang pangunahing pinagmumulan ng gastos sa production agent. Tatlong paraan para mabawasan ito, ayon sa laki ng epekto:

1. **Piliin ang modelong sapat ang laki.** Halos palaging mas mura ang maliit na modelong pumapasa sa evaluation gate mo kaysa sa malaking modelong pumapasa rin. Gamitin ang evaluation para *patunayan* na sapat ang maliit na modelo sa halip na piliin agad ang pinakamalaking modelo dahil sa pag-iingat.
2. **I-route batay sa pagiging komplikado.** Gaya ng nabanggit sa itaas — magbayad lang ng presyo ng malaking modelo para sa mga request na nangangailangan ng pangangatwiran ng malaking modelo.
3. **Gumamit nang masinsinan ng caching.** Ang pinakamurang tawag sa modelo ay ang tawag na hindi mo kailanman ginawa.

Iisang disiplina ang mga evaluation gate at pagkontrol sa gastos, na tinitingnan mula sa dalawang anggulo: ipinapaalam sa iyo ng evaluation ang *pinakamababang katanggap-tanggap na kalidad*, at pinananatili ka ng routing at caching hangga't maaari sa antas ng *gastos* na malapit sa minimum na iyon.

## Mga Konsiderasyon sa Enterprise Deployment

**Pamamahala.** Namamana ng Hosted Agents ang RBAC, kaligtasan ng content, at audit logging ng Foundry. Bigyan ang bawat agent ng managed identity na may pinakamababang pribilehiyong kailangan nito — read-only na access sa knowledge base, limitadong access sa ticketing API, at wala nang iba.

**Human-in-the-loop.** May mga aksiyong napakahalaga para ganap na i-automate — pagbibigay ng refund, pagtanggal ng account, o pagsasangguni sa legal team. Sinusuportahan ng Microsoft Agent Framework ang mga tool na **nangangailangan ng pag-apruba** : iminumungkahi ng agent ang aksiyon, humihinto ang pagpapatupad, inaaprubahan o tinatanggihan ito ng tao, at nagpapatuloy ang workflow. Nakita mo ang batayang mekanismong ito sa [Aralin 6](../06-building-trustworthy-agents/README.md); dito mo ito ide-deploy.

**MCP sa production.** [Hinahayaan ng MCP](../11-agentic-protocols/README.md) na gumamit ang agent mo ng mga panlabas na tool sa pamamagitan ng isang pamantayang interface. Sa production, ituring na hindi pinagkakatiwalaang hangganan ang bawat MCP server: itakda nang eksakto ang bersyon ng server, patakbuhin ito gamit ang limitadong identity, patunayan ang mga output nito, at huwag kailanman maglantad dito ng mga lihim. Dependency ang MCP server, at kailangang i-patch, i-audit, at lagyan ng rate limit ang mga dependency.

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

Iisang agent sa tatlong yugto ng buhay nito ang ipinapakita ng tatlong diagram na iyon — development, deployment, at runtime. Gagabayan ka ng kasunod na lab sa pagbuo nito.

## Praktikal na Lab: Customer Support Agent na Handa para sa Production

Buksan ang [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) at sundan ito mula simula hanggang dulo. Bubuo ka ng **customer support agent ng Contoso** na may nakahandang pagkakabit ng lahat ng konsiderasyon sa production:

1. **Pagtawag ng tool** — tingnan ang status ng order at magbukas ng mga support ticket.
2. **RAG** — sagutin ang mga tanong tungkol sa polisiya mula sa knowledge base (Azure AI Search, na may in-memory na fallback para tumakbo ang notebook kahit walang Search resource).
3. **Memory** — tandaan ang customer sa bawat palitan ng mensahe.
4. **Model routing** — niruruta ng classifier ng pagiging komplikado ang bawat request sa maliit o malaking modelo.
5. **Response caching** — inihahatid mula sa cache ang mga paulit-ulit na tanong.
6. **Pag-apruba ng tao** — ihihinto muna ang mga refund na lampas sa itinakdang halaga para makuha ang pag-apruba ng tao.
7. **Evaluation pipeline** — sinusukat ng maliit na offline test set ang agent at nagsisilbing release gate.
8. **Observability** — OpenTelemetry tracing sa paligid ng bawat request.

### Gabay sa Pagdaan

Isinaayos ang notebook upang maging hiwalay at mapapatakbo ang bawat konsiderasyon sa production. Ang sentro nito ay ang request handler na pinagsasama ang routing at caching:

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

Ganito ang evaluation gate na nagbabantay sa release:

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

Basahin ang bawat linya — sadyang simple ang mga batayang mekanismo sa notebook para walang nakatago sa likod ng tawag sa framework.

## Pagpapatunay sa Deployed Agent gamit ang mga Smoke Test

Tumatakbo ang evaluation gate sa itaas *nang offline* sa object ng agent mo. Kapag na-deploy na ang agent bilang Hosted Agent, kailangan mo pa ng isa pang mas murang pagsusuri: **sumasagot nga ba ang naka-deploy na endpoint?**

Ang matagumpay na pag-deploy ay patunay lamang na tinanggap ng control plane ang depinisyon — hindi nito pinatutunayang tumutugon ang agent. Dahil sa nawawalang dependency, maling pagruruta ng modelo, o nag-expire na koneksyon, maaaring maging berde ang deployment pero wala itong ibalik. Nakakahuli nito ang isang **smoke test** sa loob lang ng ilang segundo sa bawat deployment, nang hindi gumagastos para sa buong pagsusuri.

May kasama ang repository na handa nang gamitin na pipeline para sa smoke test na binuo gamit ang [Pagsubok ng AI](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) na naglalaman ng mga prompt at assertion para sa Contoso support agent (mga sagot sa patakarang batay sa mga sanggunian, paghahanap ng order, pananatili sa paksa, at pagpapatuloy ng thread sa maraming palitan). Nasa tabi nito ang mga catalog para sa mga agent ng iba pang aralin — tingnan ang [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) na nagla-log in gamit ang Azure OIDC at nagpapadala ng POST sa endpoint na Responses ng agent para sa bawat prompt. Nabibigo ang trabaho kapag may anumang assertion na hindi pumasa.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Patakbuhin ito mula sa tab na **Mga Aksyon** kapag na-deploy na ang iyong agent, at ibigay ang endpoint ng proyekto mo sa Foundry at ang pangalan ng agent. Tinatawag ng federated identity ang endpoint nang hindi binabago ang agent: bigyan ito ng pahintulot na **Foundry Agent Consumer** sa agent, o sa proyekto para masubukan ang maraming agent. Isipin ang mga layer bilang isang piramide: sinasagot ng mga smoke test ang tanong na (maaabot at tumutugon ba ito?) Tumatakbo ang mga ito sa bawat deployment; sinasagot ng offline evaluation ang tanong na (sapat ba itong mahusay para ilabas?) Tumatakbo ito bago ang promosyon; at sinasagot ng online evaluation ang tanong na (kumusta ang takbo nito sa aktuwal na paggamit?) Tumatakbo ito nang tuluy-tuloy.

## Pagsusuri ng Kaalaman

Subukan ang iyong pagkaunawa bago magpatuloy sa takdang-aralin.

**1. Humigit-kumulang gaano kalaking bahagi ng isang production agent ang “modelo,” at ano ang natitira?**

<details>
<summary>Sagot</summary>

Maliit na bahagi lamang ng sistema ang modelo — madalas sabihing nasa 20% ito. Ang natitira ay ang balangkas ng pagpapatakbo: pagho-host at paglalagay ng bersyon, identity at RBAC, externalized na estado, paghawak ng pagkabigo, pagsubaybay sa gastos, evaluation, at mga kontrol na may pakikilahok ng tao. Sa paglipat sa production, ang pangunahing gawain ay buuin ang lahat ng nasa *paligid ng* loop ng pangangatwiran.
</details>

**2. Kailan mo pipiliin ang Hosted Agent sa halip na agent na naka-host sa client?**

<details>
<summary>Sagot</summary>

Pumili ng hosted agent kapag gusto mong panatilihin ang sarili mong framework at loop ng pangangatwiran habang pinamamahalaan ng Foundry ang pagho-host ng container, endpoint, pag-scale, identity, at observability. Ikaw pa rin ang namamahala sa code at mga dependency mo. Piliin ang client-hosted kapag kailangang manatili ang code sa proseso ng sarili mong application; pumili naman ng prompt agent kapag gusto mong Foundry rin ang mamahala sa orchestration.
</details>

**3. Bakit kailangang walang estado sa sariling memorya ng proseso ang isang scalable na agent?**

<details>
<summary>Sagot</summary>

Para makahawak ng anumang kahilingan ang alinmang instance, na siyang nagpapahintulot sa horizontal scaling nang hindi nangangailangan ng sticky session. Inilalagay sa labas ng proseso ang estado ng pag-uusap ng bawat user, sa isang thread store o memory service. Kung nasa memorya ng proseso ang estado, mawawala ito kapag nag-restart at hindi mo malayang maipapamahagi ang load.
</details>

**4. Anong problema ang nilulutas ng pagruruta ng modelo, at paano ito nauugnay sa evaluation?**

<details>
<summary>Sagot</summary>

Ipinapadala ng pagruruta ang mga simpleng kahilingan sa maliit, mura, at mabilis na modelo, at inilalaan ang malaking modelo para sa mga kahilingang tunay na nangangailangan ng pangangatwiran. Sa gayon, nakokontrol ang latency at gastos. Nauugnay ito sa evaluation dahil ang evaluation ang *nagpapatunay na* sapat ang husay ng maliit na modelo para sa isang uri ng kahilingan — panghuhula lang ang pagruruta kung walang evaluation.
</details>

**5. Ano ang “evaluation gate” at saan ito pumapasok sa lifecycle?**

<details>
<summary>Sagot</summary>

Pinapatakbo ng evaluation gate ang isang offline na test set laban sa bagong bersyon ng agent at hinaharang ang deployment maliban kung lampas sa itinakdang threshold ang porsiyento ng mga pumasa. Nasa pagitan ito ng “bersyon” at “deployment” sa lifecycle, kaya nagiging paunang kondisyon ng paglalabas ang kalidad sa halip na bagay na susuriin lamang pagkatapos maglabas.
</details>

**6. Bakit dapat ituring na hindi pinagkakatiwalaang hangganan ang isang MCP server sa production?**

<details>
<summary>Sagot</summary>

Dahil isa itong panlabas na dependency na tinatawagan ng iyong agent. Dapat mong i-pin ang bersyon nito, patakbuhin ito gamit ang identity na limitado ang saklaw, patunayan ang mga output nito, limitahan ang bilis ng mga kahilingan dito, at huwag kailanman maglantad ng mga lihim dito — kapareho ito ng pag-iingat na ginagawa mo sa anumang dependency ng third party. Dumadaloy ang mga output nito papunta sa pangangatwiran ng agent mo, kaya panganib sa seguridad ang pagtitiwala rito nang walang pagpapatunay.
</details>

**7. Aling iisang pagbabago ang karaniwang may pinakamalaking epekto sa gastos ng production agent, at bakit?**

<details>
<summary>Sagot</summary>

Pagpili ng modelong akma ang laki — gamitin ang pinakamaliit na modelong pumapasa pa rin sa iyong evaluation gate. Mga token ang pangunahing pinagmumulan ng gastos, at halos palaging mas mura ang mas maliit na modelong nakatutugon sa pamantayan ng kalidad kaysa sa mas malaking modelo. Mas napapababa pa ng caching at pagruruta ang gastos, pero ang pagpili ng tamang batayang modelo ang may pinakamalaking agarang epekto.
</details>

**8. Ano ang papel ng mga katangian ng span gaya ng `customer.tier` at `routed.model` sa observability?**

<details>
<summary>Sagot</summary>

Ginagawa nilang mga tanong tungkol sa negosyo na masasagot ang mga hilaw na trace. Kung walang mga katangian, makikita mo lang ang pader ng mga span; kung mayroon, maaari mong itanong, “Masyado bang madalas na niruruta sa maliit na modelo ang mga customer na enterprise?” o “Aling modelo ang humahawak sa pinakamabagal naming mga kahilingan?” Sa pamamagitan ng mga katangian, nahahati-hati mo ang telemetry ayon sa mga dimensyong mahalaga sa operasyon mo.
</details>

## Takdang-aralin

Kunin ang customer support agent mula sa lab at patibayin ito para sa isang partikular na sitwasyon: **isang agent para sa suporta sa pagsingil ng subscription ng isang SaaS company.**

Dapat gawin ng iyong isusumite ang sumusunod:

1. **Palitan ang mga tool** ng mga angkop sa pagsingil: `get_subscription_status`, `get_invoice`, at `issue_credit` (mga credit na lampas sa $50 ay nangangailangan ng pag-apruba ng tao).
2. **Magdagdag ng tatlong RAG na dokumento** na sumasaklaw sa patakaran ng kumpanya sa refund, siklo ng pagsingil, at pagkansela.
3. **Palawakin ang evaluation set** para magkaroon ng hindi bababa sa walong kaso, kabilang ang hindi bababa sa dalawang kasong *dapat* magpasimula sa proseso ng pag-apruba ng tao, at tiyaking tama ang pagpasa o pagbagsak ng iyong evaluation gate.
4. **Magdagdag ng isang ulat sa gastos**: pagkatapos magpatakbo ng sampung halo-halong query sa agent. Ipakita kung ilan ang napunta sa maliit na modelo, ilan ang napunta sa malaking modelo, at ilan ang naihatid mula sa cache.

Sumulat ng maikling talata (sa isang markdown cell) na nagpapaliwanag kung aling tuntunin sa pagruruta ng modelo ang pinili mo at kung paano mo ito susuriin gamit ang totoong trapiko. Walang iisang tamang sagot — susuriin kung magkakaugnay ang pagkakabuo mo sa mga usaping pang-production.

## Buod

Sa araling ito, inilipat mo ang isang agent mula prototype tungo sa production gamit ang Microsoft Foundry:

- Karamihan sa paglipat sa production ay tungkol sa **balangkas ng pagpapatakbo** sa paligid ng modelo — pagho-host, identity, estado, paghawak ng pagkabigo, gastos, kalidad, at tiwala.
- Natutuhan mo ang tatlong **pattern ng deployment** — client-hosted, Hosted Agents, at Agent Workflows — at kung kailan angkop ang bawat isa.
- Sinundan mo ang **lifecycle ng agent**, kung saan nagsisilbing release gate ang offline **evaluation** at ipinababalik ng online observability sa test set ang mga pagkabigo.
- Inilapat mo ang mga **estratehiya sa pag-scale** — disenyong walang estado, pagruruta ng modelo, caching, at limitadong concurrency — at iniugnay ang mga ito sa **pag-optimize ng gastos**.
- Naglagay ka ng **mga kontrol para sa enterprise**: gaya ng RBAC, pag-apruba na may pakikilahok ng tao, at ligtas para sa production na integrasyon ng MCP.
- Bumuo ka ng **customer support agent na handa para sa production** na pinagsasama ang lahat ng usaping ito sa code na maaaring patakbuhin.

Kabaligtaran ang tatahakin sa susunod na aralin: sa halip na palakihin ang mga agent sa cloud, ibababa mo ang mga ito *at* patatakbuhin nang lokal sa iisang makina ng developer.

## Mga Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasyon ng Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pangkalahatang-ideya ng Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Handa ka na bang maglabas?

Nakita mo na ang balangkas ng pagpapatakbo sa paligid ng production agent: mga pattern ng deployment, evaluation gate, observability, pagkontrol sa gastos, at mga pananggalang para sa enterprise. Ipinagpapatuloy ng Aralin 17 at 18 ang kursong ito sa mga lokal na agent at seguridad ng agent. Para sa hiwalay at kumpletong paglalakbay tungo sa production na pinagsasama ang mga gawaing ito sa iisang agent, tingnan ang:

**[Pagbuo ng mga AI Agent mula Wala Hanggang Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** Dinisenyo ito para sundan nang sunod-sunod, gamit ang iisang halimbawa: isang **Developer Onboarding agent**. Dadalhin nito ang agent na iyon sa buong lifecycle:

- **Idisenyo**, at pagkatapos ay **buuin** gamit ang Microsoft Agent Framework.
- **Suriin** sa Microsoft Foundry, gamit ang kaparehong ideya ng release gate na ginamit mo sa araling ito.
- **I-deploy** bilang hosted agent at ihanda ito para sa production: pamamahala, memorya, hanay ng mga tool gamit ang MCP, at A2A.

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