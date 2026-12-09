# Pag-de-deploy ng mga Nasusukat na Agent gamit ang Microsoft Foundry

![Pag-de-deploy ng mga Nasusukat na Agent](../../../translated_images/tl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Sa puntong ito ng kurso, nakabuo ka na ng mga agent na tumatakbo sa laptop mo, sa loob ng isang notebook, pinapatakbo ng `az login` at ilang environment variable. Iyan mismo ang tamang paraan para matuto. Pero hindi iyan ang tamang paraan para magpatakbo ng agent na inaasahan ng libu-libong customer sa ganap na alas-3 ng madaling-araw.

Tungkol ang araling ito sa agwat sa pagitan ng "gumagana ito sa makina ko" at "maaasahan itong gumagana sa produksyon nang abot-kaya." Isinasara natin ang agwat na iyan gamit ang **Microsoft Foundry** at ang **Microsoft Foundry Agent Service**, at gagawin natin ito sa pamamagitan ng pagbuo ng totoong agent para sa suporta sa customer na may mga tool, retrieval, memory, pagsusuri, at pagsubaybay.

## Panimula

Tatalakayin sa araling ito ang:

- Ang pagkakaiba ng **prototype agent** at **deployed agent**, at kung bakit ang pagbabago ay pangunahing tungkol sa lahat ng *nakapaligid* sa modelo.
- Mga **pattern ng deployment** para sa mga agent: naka-host sa client, naka-host sa serbisyo (Hosted Agents), at ino-orchestrate ng workflow.
- Ang **siklo ng buhay ng agent** sa Microsoft Foundry — gumawa, lagyan ng bersyon, i-deploy, suriin, obserbahan, at ihinto.
- Mga **estratehiya sa pag-scale**: pagruruta ng modelo, caching, concurrency, at disenyong walang estado.
- **Observability** gamit ang OpenTelemetry at pagsubaybay ng Foundry.
- **Pag-optimize ng gastos** sa pamamagitan ng pagpili ng modelo, pagruruta, at mga gate ng pagsusuri.
- **Mga konsiderasyon para sa enterprise**: pamamahala, pag-apruba ng tao, at ligtas na pagpapatakbo ng mga MCP server sa produksyon.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Pumili ng tamang pattern ng deployment para sa partikular na workload ng agent.
- Mag-deploy ng agent sa Microsoft Foundry Agent Service para malagyan ito ng bersyon, mapamahalaan, at maobserbahan.
- Lagyan ng instrumentation ang agent para sa pagsubaybay at mag-set up ng pipeline ng pagsusuri na tatakbo bago ang bawat release.
- Maglapat ng pagruruta ng modelo at caching para makontrol ang latency at gastos habang lumalaki ang saklaw.
- Magdagdag ng gate ng pag-apruba ng tao para sa mga aksiyong may mataas na panganib at magsama ng MCP server sa paraang ligtas para sa produksyon.

## Mga Kinakailangan

Ipinapalagay sa araling ito na nakumpleto mo na ang mga naunang aralin at komportable ka sa:

- Pagbuo ng mga agent gamit ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Aralin 14).
- [Paggamit ng Tool](../04-tool-use/README.md) (Aralin 4) at [Agentic RAG](../05-agentic-rag/README.md) (Aralin 5).
- [Memory ng Agent](../13-agent-memory/README.md) (Aralin 13) at [Mga Agentic Protocol / MCP](../11-agentic-protocols/README.md) (Aralin 11).
- [Observability at Pagsusuri](../10-ai-agents-production/README.md) (Aralin 10) — tuwirang nakabatay rito ang araling ito.

Kakailanganin mo rin ang:

- Isang **Azure subscription** at **Microsoft Foundry project** na may kahit isang naka-deploy na chat model.
- Naka-sign in ang **Azure CLI** sa direktoryo ng proyekto, at may **Foundry User** sa proyekto. Sundin ang [mga hakbang sa pag-set up at pagsuri ng pag-sign in sa kurso](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ at ang mga package sa repositoryo [`requirements.txt`](../../../requirements.txt).

Sapat na para sa buong notebook ang isang deployment at ang policy data na nasa memorya. Para subukan ang dalawang routing tier, itakda ang `AZURE_AI_SMALL_MODEL` at `AZURE_AI_LARGE_MODEL` sa mga aktuwal na pangalan ng deployment sa iisang proyekto. Para sa opsyonal na Azure AI Search, ibigay ang parehong `AZURE_SEARCH_SERVICE_ENDPOINT` at isang read-only na query key sa `AZURE_SEARCH_API_KEY`. Dapat maglaman ang kasalukuyang index (`contoso-policies`, o `AZURE_SEARCH_INDEX_NAME`) ng nahahanap na policy text at ibalik ito sa isang nare-retrieve na field na `content`. Nagku-query ang notebook sa index; hindi ito gumagawa o naglalagay ng laman dito.

## Mula Prototype tungo sa Produksyon: Ano Talaga ang Nagbabago

Magkapareho ang pangunahing loop ng prototype agent at production agent — mangatwiran, tumawag ng mga tool, tumugon. Ang nagbabago ay ang lahat ng nakabalot sa loop na iyon. Maaaring 20% lang ng production agent ang modelo; ang natitirang 80% ay ang balangkas ng pagpapatakbo.

| Alalahanin | Prototype | Produksyon |
| --- | --- | --- |
| **Pagho-host** | Tumatakbo sa notebook mo | Tumatakbo bilang naka-host na serbisyo, nilagyan ng bersyon at inilulunsad |
| **Pagkakakilanlan** | Token mong `az login` | Pinamamahalaang pagkakakilanlan na may saklaw na RBAC |
| **Estado** | Nasa memorya, nawawala kapag nag-restart | Naka-externalize (thread store, serbisyo ng memorya) |
| **Pagkabigo** | Ikaw ang nakakakita sa traceback | Mga retry, fallback, dead-letter, at alerto |
| **Gastos** | "Ilang sentimo lang ito" | Sinusubaybayan bawat kahilingan, niruruta, kini-cache, at binabadyetan |
| **Kalidad** | Ikaw ang sumusuri sa output | Awtomatikong sinusuri bago ang bawat release |
| **Tiwala** | Ikaw ang nag-aapruba sa bawat aksiyon | Policy + tao-sa-loop para sa mga mapanganib na aksiyon |

Isaisip ang talahanayang ito. Iniuugnay ng bawat seksiyon sa ibaba ang sarili nito sa isa sa mga hanay na ito.

## Mga Pattern ng Deployment ng Agent

May tatlong pattern kang gagamitin, kadalasan nang pinagsasama-sama.

Bago pumili ng runtime para sa produksyon, ikumpara ang [iba't ibang uri ng Microsoft agent sa isang tingin sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pumili ng Foundry prompt agent kapag sapat na ang modelo, mga tagubilin, at mga tool, o hosted agent kung kailangan mo ng sarili mong framework, estado, middleware, o orkestrasyon ng maraming agent. Nagdaragdag ang prompt agent na may Microsoft Copilot harness (preview) ng pinamamahalaang gawaing may maraming hakbang para sa mga file, tool, at skill, pero hindi inirerekomenda ng Microsoft ang preview na ito para sa mga workload sa produksyon. Isa itong pagpili ng runtime para sa prompt agent, hindi hiwalay na uri ng agent.

### 1. Mga Agent na Naka-host sa Client

Nasa proseso ng *iyong* application ang object ng agent. Direktang tinatawag ng code mo ang provider ng modelo; tumatakbo ang loop ng pangangatwiran sa serbisyo mo. Ito ang ginawa sa bawat naunang aralin.

- **Gamitin ito kapag** kailangan mo ng ganap na kontrol sa loop, custom na middleware, o isinasama mo ang agent sa kasalukuyan nang backend.
- **Kapalit**: ikaw mismo ang bahala sa pag-scale, estado, at katatagan.

### 2. Mga Hosted Agent (Foundry Agent Service)

I-package ang sarili mong code at framework ng agent sa isang container. Ikaw ang may kontrol sa loop ng pangangatwiran at orkestrasyon sa code mo; pinapatakbo ng Foundry ang container at ibinibigay ang endpoint, pagkakakilanlan, pag-scale, at observability. Naiiba ito sa prompt agent, kung saan Foundry rin ang may kontrol sa orkestrasyon.

- **Gamitin ito kapag** kailangan mo ng sarili mong framework, estado, middleware, o orkestrasyon ng maraming agent na may hosting na pinamamahalaan ng Foundry.
- **Kapalit**: ikaw pa rin ang nagpapanatili ng lohika at mga dependency ng agent mo, kahit pinamamahalaan ng Foundry ang hosting.

### 3. Mga Workflow ng Agent

Binubuo ang maraming agent (at tool) bilang graph na may tahasang daloy ng kontrol — sunod-sunod na hakbang, pagsasanga, mga node ng pag-apruba ng tao, at mga checkpoint na nagpapanatili ng estado para makapag-pause at makapagpatuloy. Ito ang kakayahang **Workflows** ng Microsoft Agent Framework na inilalapat sa antas ng deployment.

- **Gamitin ito kapag** sumasaklaw ang iisang gawain sa ilang espesyalisadong agent o nangangailangan ng hakbang ng pag-apruba sa gitna.
- **Kapalit**: mas maraming gumagalaw na bahagi; kailangan ng observability sa antas ng orkestrasyon.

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

Hindi minsanang `push` ang pag-de-deploy ng agent. Isa itong siklo, at kahawig ito ng siklo ng paglalabas ng software dahil iyon mismo ang proseso nito.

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

Ang pangunahing ideya, na ipinagpatuloy mula sa [Aralin 10](../10-ai-agents-production/README.md): **gate ang offline na pagsusuri, hindi pahabol lang.** Hindi ilalabas ang bagong bersyon ng agent hangga't hindi nito naaabot ang mga threshold ng pagsusuri mo. Pagkatapos, ipinapasa ng online na observability ang mga totoong pagkabigo pabalik sa offline na test set mo. Iyan ang buong siklo.

## Mga Estratehiya sa Pag-scale

Naiiba ang pag-scale ng agent sa pag-scale ng stateless web API dahil maaaring mag-trigger ang bawat kahilingan ng maraming magastos na tawag sa modelo at tool. Apat na pamamaraan ang sumasagot sa halos lahat ng pangangailangan.

**Paghawak sa mga kahilingang walang estado.** Huwag mag-imbak ng estado ng bawat user sa memorya ng proseso mo. Panatilihin ang mga thread ng pag-uusap sa Foundry thread store o sa isang serbisyo ng memorya para kayang hawakan ng anumang instance ang anumang kahilingan. Ito ang nagpapahintulot sa pahalang na pag-scale — magdagdag ng mga instance nang walang sticky session.

**Pagruruta ng modelo.** Hindi kailangan ng bawat kahilingan ang pinakamagaling (at pinakamahal) mong modelo. Iruta ang mga simpleng kahilingan — pag-uuri ng layunin, maiikling sagot na batay sa katotohanan — sa maliit at mabilis na modelo, at itabi ang malaking modelo para sa tunay na pangangatwiran. Magagawa ito para sa iyo ng **Model Router** ng Foundry, o maaari kang gumawa ng sarili mong magaan na classifier. Gagawa ka ng bersiyong DIY sa lab.

**Pag-cache ng mga tugon.** Maraming tanong sa suporta ang halos magkakapareho ("paano ko ire-reset ang password ko?"). I-cache ang mga sagot sa mga karaniwang tanong at ibigay ang mga ito nang hindi tinatawag ang modelo. Kahit katamtamang porsiyento ng cache hit ay makabuluhang nagpapababa sa gastos at latency.

**Concurrency at backpressure.** May mga limitasyon sa rate ang mga provider ng modelo. Limitahan ang concurrency, gumamit ng mga retry na may exponential backoff, at maayos na humawak ng mga pagkabigo (mas mainam ang naka-queue na tugong "inaasikaso na namin ito" kaysa sa 500).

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

## Observability sa Produksyon

Hindi mo mapapatakbo ang hindi mo nakikita. Gaya ng tinalakay sa Aralin 10, likas na naglalabas ang Microsoft Agent Framework ng mga trace ng **OpenTelemetry** — nagiging span ang bawat tawag sa modelo, pagtawag sa tool, at hakbang ng orkestrasyon. Sa produksyon, ine-export mo ang mga span na iyon sa Microsoft Foundry (o anumang backend na tugma sa OTel) para magawa mong:

- Subaybayan mula simula hanggang dulo ang iisang reklamo ng customer sa lahat ng tawag sa modelo at tool.
- Bantayan ang latency na p50/p95 at gastos bawat kahilingan sa paglipas ng panahon.
- Magpadala ng alerto tungkol sa biglang pagtaas ng error rate at mga iregularidad sa gastos bago pa ito mapansin ng mga user mo (o ng finance team mo).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Ang mga katangian gaya ng `customer.tier` at `routed.model` ang nagiging daan para maging masasagot ang mga tanong mula sa napakaraming trace ("masyado bang madalas na niruruta ang mga customer ng enterprise sa maliit na modelo?").

## Pag-optimize ng Gastos

Mga token ang pangunahing pinagmumulan ng gastos sa mga production agent. Tatlong paraan, ayon sa laki ng epekto:

1. **Pumili ng modelong akma sa pangangailangan.** Halos palaging mas mura ang maliit na modelong nakapapasa sa gate ng pagsusuri mo kaysa sa malaking modelong nakapapasa rin. Gamitin ang pagsusuri para *patunayang* sapat ang husay ng maliit na modelo sa halip na awtomatikong piliin ang pinakamalaking modelo dahil sa pag-iingat.
2. **Magruta batay sa pagiging komplikado.** Gaya ng nabanggit — magbayad lang ng presyo ng malaking modelo para sa mga kahilingang nangangailangan ng pangangatwiran nito.
3. **Mag-cache nang husto.** Ang pinakamurang tawag sa modelo ay ang hindi mo kailanman ginawa.

Iisang disiplina ang mga gate ng pagsusuri at pagkontrol sa gastos na tinitingnan mula sa dalawang anggulo: sinasabi sa iyo ng pagsusuri ang *pinakamababang antas ng kalidad*, at inilalapit ka ng pagruruta at caching sa *gastos* na pinakamalapit sa antas na iyon.

## Mga Konsiderasyon sa Pag-de-deploy para sa Enterprise

**Pamamahala.** Minamana ng Hosted Agents ang RBAC, kaligtasan ng nilalaman, at pag-log ng audit ng Foundry. Bigyan ang bawat agent ng pinamamahalaang pagkakakilanlan na may pinakamababang pribilehiyong kailangan nito — read-only na access sa knowledge base, may-saklaw na access sa ticketing API, at wala nang iba.

**Tao-sa-loop.** Napakahalaga ng ilang aksiyon para lubusang i-automate — pagbibigay ng refund, pagtanggal ng account, o pag-escalate sa legal team. Sinusuportahan ng Microsoft Agent Framework ang mga tool na **nangangailangan ng pag-apruba**: iminumungkahi ng agent ang aksiyon, naka-pause ang pagpapatupad, inaaprubahan o tinatanggihan ito ng tao, at nagpapatuloy ang workflow. Nakita mo ang batayang mekanismo sa [Aralin 6](../06-building-trustworthy-agents/README.md); dito mo ito ide-deploy.

**MCP sa produksyon.** Hinahayaan ng [MCP](../11-agentic-protocols/README.md) na gumamit ang agent mo ng mga panlabas na tool sa pamamagitan ng pamantayang interface. Sa produksyon, ituring ang bawat MCP server bilang hangganang hindi mapagkakatiwalaan: itakda nang permanente ang bersyon ng server, patakbuhin ito gamit ang may-saklaw na pagkakakilanlan, tiyakin ang bisa ng mga output nito, at huwag kailanman maglantad ng mga lihim dito. Dependency ang isang MCP server, at ina-update, ina-audit, at nililimitahan sa rate ang mga dependency.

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

Ipinapakita ng tatlong diagram na iyon — pagbuo, deployment, runtime — ang iisang agent sa tatlong yugto ng buhay nito. Gagabayan ka ng kasunod na lab sa pagbuo nito.

## Praktikal na Lab: Agent para sa Suporta sa Customer na Handa sa Produksyon

Buksan ang [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) at gawin ito mula simula hanggang dulo. Bubuuin mo ang **Contoso customer support agent** na nakapaloob na rito ang lahat ng konsiderasyon para sa produksyon:

1. **Pagtawag sa tool** — tingnan ang status ng order at magbukas ng mga support ticket.
2. **RAG** — sagutin ang mga tanong tungkol sa policy mula sa knowledge base (Azure AI Search, na may fallback na nasa memorya para tumakbo ang notebook nang walang Search resource).
3. **Memory** — alalahanin ang customer sa mga palitan ng mensahe.
4. **Pagruruta ng modelo** — niruruta ng classifier ng pagiging komplikado ang bawat kahilingan sa maliit o malaking modelo.
5. **Pag-cache ng mga tugon** — kinukuha sa cache ang mga paulit-ulit na tanong.
6. **Pag-apruba ng tao** — naka-pause at naghihintay ng pag-apruba ng tao ang mga refund na lampas sa itinakdang threshold.
7. **Pipeline ng pagsusuri** — sinusukat ng maliit na offline na test set ang agent at nagsisilbi itong gate bago ang release.
8. **Observability** — pagsubaybay ng OpenTelemetry sa bawat kahilingan.

### Gabay sa Pagsunod

Nakaayos ang notebook upang maging sariling seksiyong maaaring patakbuhin ang bawat konsiderasyon para sa produksyon. Ang pinakapuso nito ay ang handler ng kahilingan na pinagsasama ang pagruruta at caching:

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

Ganito ang hitsura ng gate ng pagsusuri na nagsasanggalang sa isang release:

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

Basahin ang bawat linya — sadyang pinananatiling maliit ng notebook ang mga batayang mekanismo para walang nakatago sa likod ng tawag sa framework.

## Pagpapatunay sa Naka-deploy na Agent Gamit ang mga Smoke Test

Tumatakbo *offline* ang gate ng pagsusuri sa itaas laban sa object ng agent mo. Kapag na-deploy na ang agent bilang Hosted Agent, kailangan mo pa ng isang pagsusuring mas mura pa: **sumasagot nga ba ang naka-deploy na endpoint?**

Ang matagumpay na pag-deploy ay nagpapatunay lamang na tinanggap ng control plane ang depinisyon — hindi nito pinatutunayang tumutugon ang agent. Maaaring magresulta ang nawawalang dependency, maling pagruruta ng modelo, o nag-expire na koneksyon sa isang deployment na berde ang status pero walang ibinabalik. Natutukoy ito ng **smoke test** sa loob ng ilang segundo, sa bawat deployment, nang hindi gumagastos para sa isang buong evaluation.

May handa nang gamitin na pipeline para sa smoke test ang repositoryong ito, na binuo gamit ang [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — Naglalaman ang [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) ng mga prompt at assertion para sa Contoso support agent (mga sagot sa patakarang nakabatay sa mga source, paghahanap ng order, pananatili sa paksa, at pagpapatuloy ng thread sa maraming turn). Nasa tabi nito ang mga catalog para sa mga agent ng iba pang lesson — tingnan ang [`tests/README.md`](../tests/README.md).
- **Workflow** — Nagla-log in ang [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) gamit ang Azure OIDC at nagpo-POST ng bawat prompt sa Responses endpoint ng agent, at minamarkahang failed ang job kapag may hindi natugunang assertion.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Patakbuhin ito mula sa tab na **Actions** kapag na-deploy na ang agent mo, at ibigay ang endpoint ng Foundry project at pangalan ng agent. Tumatawag sa endpoint ang federated identity nang hindi binabago ang agent: bigyan ito ng **Foundry Agent Consumer** sa agent, o sa project para makapagsubok ng maraming agent. Isipin ang mga layer bilang isang pyramid: tumatakbo ang mga smoke test (naaabot at tumutugon ba ito?) sa bawat deployment, tumatakbo ang offline evaluation (sapat ba itong mahusay para maipadala?) bago ang pag-promote, at tuloy-tuloy na tumatakbo ang online evaluation (kumusta ang performance nito sa aktuwal na paggamit?).

## Pagsusuri ng Kaalaman

Subukin ang iyong pagkaunawa bago magpatuloy sa takdang-aralin.

**1. Humigit-kumulang gaano kalaking bahagi ng isang production agent ang "modelo," at ano ang natitira?**

<details>
<summary>Sagot</summary>

Maliit na bahagi lamang ng system ang modelo — madalas na tinatayang nasa 20%. Ang natitira ay ang operasyonal na balangkas: pagho-host at pag-bersyon, pagkakakilanlan at RBAC, externalized na state, pangangasiwa ng mga pagkabigo, pagsubaybay sa gastos, evaluation, at mga kontrol na may human-in-the-loop. Pangunahing tungkol sa pagbuo ng lahat ng bagay *sa paligid* ng reasoning loop ang paglipat sa production.
</details>

**2. Kailan mo pipiliin ang Hosted Agent sa halip na agent na naka-host sa client?**

<details>
<summary>Sagot</summary>

Pumili ng hosted agent kung gusto mong panatilihin ang sarili mong framework at reasoning loop habang pinamamahalaan ng Foundry ang container hosting, endpoint, scaling, identity, at observability. Ikaw pa rin ang mamamahala sa code at mga dependency mo. Pumili ng agent na naka-host sa client kapag kailangang manatili ang code sa proseso ng sarili mong application; pumili naman ng prompt agent kung gusto mong Foundry rin ang mamahala sa orchestration.
</details>

**3. Bakit dapat walang state sa sariling memorya ng proseso ang isang scalable agent?**

<details>
<summary>Sagot</summary>

Para kayang pangasiwaan ng alinmang instance ang anumang request, na nagbibigay-daan sa horizontal scaling nang hindi nangangailangan ng sticky session. Inilalagay sa labas ang state ng pag-uusap ng bawat user, sa isang thread store o memory service. Kung nasa memorya ng proseso ang state, mawawala ito kapag nag-restart at hindi mo maipapamahagi nang malaya ang load.
</details>

**4. Anong problema ang nilulutas ng model routing, at paano ito nauugnay sa evaluation?**

<details>
<summary>Sagot</summary>

Ipinapadala ng routing ang mga simpleng request sa maliit, mura, at mabilis na modelo at inilalaan ang malaking modelo para sa tunay na pangangatwiran, kaya nakokontrol ang latency at gastos. Nauugnay ito sa evaluation dahil *pinatutunayan* ng evaluation na sapat ang husay ng maliit na modelo para sa isang klase ng mga request — panghuhula lamang ang routing kung walang evaluation.
</details>

**5. Ano ang "evaluation gate" at saan ito inilalagay sa lifecycle?**

<details>
<summary>Sagot</summary>

Nagpapatakbo ang evaluation gate ng offline test set laban sa bagong bersyon ng agent at hinaharang ang deployment maliban kung lumampas sa itinakdang threshold ang pass rate. Nasa pagitan ito ng "bersyon" at "pag-deploy" sa lifecycle, kaya nagiging kondisyon sa pag-release ang kalidad sa halip na isang bagay na susuriin lamang pagkatapos maipadala.
</details>

**6. Bakit dapat ituring na hindi pinagkakatiwalaang boundary ang isang MCP server sa production?**

<details>
<summary>Sagot</summary>

Dahil isa itong external dependency na tinatawagan ng agent mo. Dapat mong i-pin ang bersyon nito, patakbuhin ito gamit ang may limitadong saklaw na identity, beripikahin ang mga output nito, limitahan ang rate nito, at huwag kailanman maglantad dito ng mga lihim — katulad ng pag-iingat na ginagamit mo sa anumang third-party dependency. Dumadaloy ang mga output nito papunta sa pangangatwiran ng agent mo, kaya panganib sa seguridad ang pagtitiwala rito nang walang beripikasyon.
</details>

**7. Aling iisang pagbabago ang karaniwang may pinakamalaking epekto sa gastos ng production agent, at bakit?**

<details>
<summary>Sagot</summary>

Ang pagpili ng tamang laki ng modelo — paggamit sa pinakamaliit na modelong pumapasa pa rin sa evaluation gate mo. Mga token ang pangunahing pinagmumulan ng gastos, at halos palaging mas mura ang mas maliit na modelong nakatutugon sa pamantayan ng kalidad kaysa sa mas malaking modelo. Lalong nagpapababa ng gastos ang caching at routing, pero ang pagpili ng tamang batayang modelo ang may pinakamalaking direktang epekto.
</details>

**8. Ano ang papel ng mga span attribute gaya ng `customer.tier` at `routed.model` sa observability?**

<details>
<summary>Sagot</summary>

Ginagawa nitong masasagot na mga tanong sa negosyo ang mga raw trace. Kung walang mga attribute, puro span lang ang makikita mo; kapag mayroon, maituturo mo ang mga tanong na "masyado bang madalas niruruta sa maliit na modelo ang mga enterprise customer?" o "aling modelo ang humahawak sa pinakamabagal naming mga request?" Sa pamamagitan ng mga attribute, nahahati-hati mo ang telemetry batay sa mga dimensyong mahalaga sa operasyon mo.
</details>

## Takdang-aralin

Kunin ang customer support agent mula sa lab at patibayin ito para sa isang partikular na sitwasyon: **isang subscription billing support agent para sa isang SaaS company.**

Dapat kasama sa isusumite mo ang:

1. **Palitan ang mga tool** ng mga angkop sa billing: `get_subscription_status`, `get_invoice`, at `issue_credit` (kailangan ng pag-apruba ng tao para sa mga credit na lampas sa $50).
2. **Magdagdag ng tatlong RAG document** tungkol sa patakaran ng kumpanya sa refund, billing cycle, at pagkansela.
3. **Palawakin ang evaluation set** nang hindi bababa sa walong kaso, kabilang ang hindi bababa sa dalawang kasong *dapat* mag-trigger ng proseso ng pag-apruba ng tao, at tiyaking tama ang pagpasa o pagbagsak ng iyong evaluation gate.
4. **Magdagdag ng isang ulat sa gastos**: pagkatapos magpatakbo ng sampung magkakaibang query sa agent, i-print kung ilan ang napunta sa maliit na modelo, ilan ang napunta sa malaking modelo, at ilan ang naihatid mula sa cache.

Sumulat ng maikling talata (sa isang markdown cell) na nagpapaliwanag kung aling tuntunin sa model routing ang pinili mo at kung paano mo ito ibeberipika gamit ang totoong traffic. Walang iisang tamang sagot — susuriin kung magkakaugnay mong naiuugnay ang mga konsiderasyon sa production.

## Buod

Sa lesson na ito, inilipat mo ang isang agent mula prototype tungo sa production gamit ang Microsoft Foundry:

- Pangunahing tungkol sa **operasyonal na balangkas** sa paligid ng modelo ang paglipat sa production — pagho-host, identity, state, pangangasiwa ng mga pagkabigo, gastos, kalidad, at tiwala.
- Natutuhan mo ang tatlong **pattern ng deployment** — client-hosted, Hosted Agents, at Agent Workflows — at kung kailan angkop ang bawat isa.
- Sinundan mo ang **lifecycle ng agent**, kung saan nagsisilbing **release gate ang offline evaluation** at ibinabalik ng online observability sa test set ang mga pagkabigo.
- Inilapat mo ang mga **estratehiya sa scaling** — disenyong walang state, model routing, caching, at concurrency na may hangganan — at iniugnay ang mga ito sa **pag-optimize ng gastos**.
- Isinama mo ang mga **kontrol para sa enterprise**: RBAC, pag-apruba na may human-in-the-loop, at MCP integration na ligtas para sa production.
- Binuo mo ang isang **customer support agent na handa para sa production** na pinagsasama-sama ang lahat ng konsiderasyong ito sa code na maaaring patakbuhin.

Kabaligtaran naman ang tatahakin sa susunod na lesson: sa halip na palakihin ang mga agent papunta sa cloud, ibababa mo ang mga ito *papunta* sa iisang makina ng developer at patatakbuhin nang buo roon.

## Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasyon ng Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pangkalahatang-ideya ng Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Nakaraang Lesson

[Pagbuo ng mga Computer Use Agent (CUA)](../15-browser-use/README.md)

## Susunod na Lesson

[Paglikha ng mga Lokal na AI Agent](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->