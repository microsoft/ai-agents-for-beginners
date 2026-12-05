# Pag-deploy ng Scalable Agents gamit ang Microsoft Foundry

![Deploying Scalable Agents](../../../translated_images/tl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hanggang sa puntong ito ng kurso ay nakabuo ka na ng mga agent na tumatakbo sa iyong laptop, sa loob ng isang notebook, na pinapagana ng `az login` at ilang environment variables. Ito ang tamang paraan ng pag-aaral. Hindi ito ang tamang paraan para magpatakbo ng agent na umaasa ang libu-libong customer sa alas-3 ng umaga.

Ang araling ito ay tungkol sa agwat sa pagitan ng "gumagana ito sa aking makina" at "gumagana ito, nang maaasahan at abot-kaya, sa produksyon." Isinasara namin ang agwat na iyon gamit ang **Microsoft Foundry** at ang **Microsoft Foundry Agent Service**, at ginagawa namin ito sa pamamagitan ng pagbuo ng isang totoong customer support agent na may mga kasangkapan, retrieval, memorya, pagsusuri, at pagmamanman.

## Panimula

Saklaw ng araling ito ang:

- Ang kaibahan sa pagitan ng **prototype agent** at **deployed agent**, at kung bakit ang transisyon ay karamihang tungkol sa lahat ng bagay *sa paligid* ng modelo.
- **Mga pattern sa pag-deploy** para sa mga agent: client-hosted, service-hosted (Hosted Agents), at workflow-orchestrated.
- Ang **lifecycle ng agent** sa Microsoft Foundry — gumawa, version, deploy, suriin, obserbahan, iretire.
- **Mga estratehiya sa scaling**: model routing, caching, concurrency, at disenyo na walang estado.
- **Observability** gamit ang OpenTelemetry at Foundry tracing.
- **Pag-optimize ng gastos** sa pamamagitan ng pagpili ng modelo, routing, at mga evaluation gate.
- **Mga pagsasaalang-alang sa enterprise**: pamamahala, pag-apruba ng tao, at ligtas na pagpapatakbo ng mga MCP server sa produksyon.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Piliin ang tamang deployment pattern para sa isang tiyak na workload ng agent.
- I-deploy ang isang agent sa Microsoft Foundry Agent Service upang ito ay ma-version, mapamahalaan, at mai-obserbahan.
- Mag-instrument ng isang agent para sa tracing at i-wire ang evaluation pipeline na tumatakbo bago ang bawat release.
- Mag-apply ng model routing at caching upang mapanatiling kontrolado ang latency at gastos sa malakihang sukat.
- Magdagdag ng human approval gate para sa mga aksyong may mataas na panganib at i-integrate ang MCP server sa ligtas na paraan para sa produksyon.

## Mga Kinakailangan

Ipinapalagay ng araling ito na nakumpleto mo na ang mga naunang aralin at kumportable ka sa:

- Pagbuo ng mga agent gamit ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Paggamit ng Tool](../04-tool-use/README.md) (Lesson 4) at [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) at [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability at Pagsusuri](../10-ai-agents-production/README.md) (Lesson 10) — direktang nakabatay ang araling ito dito.

Kailangan mo rin:

- Isang **Azure subscription** at isang **Microsoft Foundry project** na may hindi bababa sa isang deployed chat model.
- Ang **Azure CLI** ay authenticated (`az login`).
- Python 3.12+ at ang mga package sa repositoryo [`requirements.txt`](../../../requirements.txt).

## Mula Prototype hanggang Produksyon: Ano ang Talagang Nagbabago

Ang prototype agent at production agent ay may parehong pangunahing loop — mag-isip, tumawag ng mga tool, sumagot. Ang nagbabago ay lahat ng nakapaligid sa loop na iyon. Ang modelo ay maaaring 20% lamang ng production agent; ang natitirang 80% ay ang operational skeleton.

| Paksa | Prototype | Produksyon |
| --- | --- | --- |
| **Hosting** | Tumatakbo sa iyong notebook | Tumatakbo bilang hosted service, may version at inilalabas |
| **Pagkakakilanlan** | Iyong `az login` token | Managed identity na may scoped RBAC |
| **Estado** | In-memory, nawawala kapag nirestart | Externalised (thread store, memory service) |
| **Pagkabigo** | Nakikita mo ang traceback | May retries, fallbacks, dead-letter, alerts |
| **Gastos** | "Ilang sentimos lang" | Tinatrack kada request, niruruta, kinakache, may budget |
| **Kalidad** | Tinitingnan mo lang ang output | Awtomatikong sinusuri bago ang bawat release |
| **Pagtitiwala** | Inaaprubahan mo ang bawat aksyon | Polisiya + human-in-the-loop para sa mga panganib na aksyon |

Tandaan ang talahanayang ito. Bawat seksyon sa ibaba ay tumutugma sa isa sa mga hilera nito.

## Mga Pattern ng Pag-deploy ng Agent

May tatlong pattern na madalas mong gagamitin, madalas na kombinasyon.

Bago pumili ng production runtime, ihambing ang [mga uri ng Microsoft agent sa Lesson 02](../02-explore-agentic-frameworks/README.md#mga-uri-ng-microsoft-agent-sa-isang-tingin). Pumili ng Foundry prompt agent kung sapat na ang modelo, mga instruksyon, at mga tool, o isang hosted agent kung kailangan mo ng sarili mong framework, estado, middleware, o multi-agent orchestration. Ang prompt agent na may Microsoft Copilot harness (preview) ay nagdadagdag ng managed multi-step file, tool, at skill work, ngunit hindi inirerekomenda ng Microsoft ang preview na ito para sa mga production workload. Ang harness ay isang runtime choice para sa prompt agent, hindi isang hiwalay na uri ng agent.

### 1. Client-Hosted Agents

Ang agent object ay nasa loob ng proseso ng iyong aplikasyon. Direktang tinatawagan ng iyong code ang model provider; ang reasoning loop ay tumatakbo sa iyong serbisyo. Ito ang ginawa ng bawat naunang aralin.

- **Gamitin ito kapag** kailangan mo ng buong kontrol sa loop, custom middleware, o ini-embed mo ang agent sa loob ng umiiral na backend.
- **Sakripisyo**: ikaw ang may responsibilidad sa scaling, estado, at resilience.

### 2. Hosted Agents (Foundry Agent Service)

I-package ang sarili mong agent code at framework sa isang container. Ang iyong code ang may kontrol sa reasoning loop at orchestration; pinapatakbo ng Foundry ang container at nagbibigay ng endpoint, pagkakakilanlan, scaling, at observability. Ito ay naiiba sa prompt agent, kung saan ang Foundry din ang may kontrol sa orchestration.

- **Gamitin ito kapag** kailangan mo ng sarili mong framework, estado, middleware, o multi-agent orchestration na may Foundry-managed hosting.
- **Sakripisyo**: ikaw pa rin ang nagmementena ng iyong agent logic at mga dependencies, kahit na pinangangasiwaan ng Foundry ang hosting.

### 3. Agent Workflows

Maraming agent (at mga tool) ang pinagsama sa isang graph na may malinaw na control flow — sunud-sunod na mga hakbang, branching, node para sa human approval, at durable checkpoints na puwedeng mag-pause at mag-resume. Ito ang kakayahan ng Microsoft Agent Framework **Workflows** na inilalapat sa antas ng deployment.

- **Gamitin ito kapag** ang isang gawain ay sumasaklaw sa maraming specialized agent o nangangailangan ng hakbang ng pag-apruba sa gitna.
- **Sakripisyo**: mas maraming bahagi ang gumagalaw; nangangailangan ng pagmamanman sa antas ng orchestration.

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

## Ang Lifecycle ng Agent sa Microsoft Foundry

Ang pag-deploy ng isang agent ay hindi isang beses lang na pangyayari `push`. Ito ay isang loop, at mukhang isang software release cycle dahil iyon nga ito.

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

Ang pangunahing ideya, mula sa [Lesson 10](../10-ai-agents-production/README.md): **ang offline evaluation ay isang gate, hindi isang afterthought.** Hindi ilalabas ang bagong version ng agent maliban kung ito ay pumasa sa iyong mga threshold ng pagsusuri. Ang online observability ay nagpapakain ng mga tunay na pagkabigo na nangyari sa mundo sa iyong offline test set. Iyan ang buong loop.

## Mga Estratehiya sa Scaling

Iba ang pag-scale ng isang agent kumpara sa pag-scale ng isang stateless web API, dahil bawat request ay maaaring mag-trigger ng maraming magastos na tawag sa modelo at tool. Apat na teknik ang nagdadala ng karamihan ng load.

**Stateless request handling.** Huwag magtago ng per-user na estado sa iyong process memory. Itago ang mga conversation thread sa Foundry thread store o memory service upang kahit anong instance ay makakayanan ang anumang request. Ito ang nagpapahintulot sa horizontal scaling — dagdagan ang mga instance, walang sticky sessions.

**Model routing.** Hindi kailangan ang pinakamakapangyarihang (at pinakamahal) na modelo sa bawat request. I-ruta ang mga simpleng request — pag-uuri ng layunin, maiikling factual na sagot — sa maliit at mabilis na modelo, at ireserba ang malaking modelo para sa tunay na pag-iisip. Kayang gawin ito ng Foundry's **Model Router** para sa iyo, o maaari kang gumawa ng sarili mong magaan na classifier. Gagawa ka ng bersyong DIY sa lab.

**Response caching.** Maraming mga query sa suporta ang halos magkalapit ("paano ko i-reset ang aking password?"). I-cache ang mga sagot sa mga karaniwang tanong at ihatid ang mga ito nang hindi na kailangang tawagan ang modelo. Kahit na katamtaman lang ang pagka-hit ng cache ay makabuluhang nagpapababa ng gastos at latency.

**Concurrency at backpressure.** May mga rate limit ang mga model provider. I-bounding ang concurrency mo, gumamit ng retries na may exponential backoff, at mag-fail nang maayos (ang naka-queue na sagot na "ginagawa namin ito" ay mas mainam kaysa 500).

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

Hindi mo mapapatakbo ang isang bagay kung hindi mo ito nakikita. Tulad ng tinalakay sa Lesson 10, ang Microsoft Agent Framework ay naglalabas ng mga **OpenTelemetry** trace nang native — bawat pagtawag sa modelo, pag-invoke ng tool, at hakbang ng orchestration ay nagiging span. Sa produksyon, ie-export mo ang mga span na ito sa Microsoft Foundry (o anumang OTel-compatible backend) para maaari mong:

- I-trace ang isang reklamo ng customer mula simula hanggang dulo sa bawat pagtawag sa modelo at tool.
- Bantayan ang p50/p95 latency at gastos kada request sa paglipas ng panahon.
- Mag-alerto sa mga spike sa error-rate at kakaibang gastos bago pa man mapansin ng iyong mga user (o ng iyong finance team).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Ang mga attribute tulad ng `customer.tier` at `routed.model` ang nagbabago ng mga trace wall sa mga tanong na masagot ("madalas bang ginagawa ang routing ng mga enterprise customer sa maliit na modelo?").

## Pag-optimize ng Gastos

Ang gastos sa mga production agent ay pinakaproblema ang mga token. Tatlong levers, ayon sa epekto:

1. **I-right-size ang modelo.** Ang maliit na modelo na pumasa sa iyong evaluation gate ay halos palaging mas mura kaysa sa malaking modelo na pumasa rin. Gamitin ang evaluation para *patunayan* na sapat na ang maliit na modelo sa halip na awtomatikong piliin ang pinakamalaki bilang pag-iingat.
2. **I-ruta ayon sa komplikasyon.** Tulad ng nasa itaas — magbayad lamang ng presyo ng malaking modelo para sa mga request na kailangan ng malalim na pag-iisip ng malaking modelo.
3. **Mag-cache nang agresibo.** Ang pinakamurang pagtawag sa modelo ay yung hindi mo kailanman ginagawa.

Ang evaluation gate at pagkontrol sa gastos ay parehong disiplina na tinitingnan mula sa dalawang anggulo: sinasabi ng evaluation ang *quality floor*, pinananatiling malapit sa *gastos* ng floor iyon ang routing at caching.

## Mga Pagsasaalang-alang sa Enterprise Deployment

**Pamamahala.** Ang Hosted Agents ay nagmamana ng Foundry's RBAC, content safety, at audit logging. Bigyan ang bawat agent ng managed identity na may pinakamababang pribilehiyo na kailangan — read-only access sa knowledge base, scoped access sa ticketing API, walang iba pa.

**Human-in-the-loop.** May ilang aksyon na masyadong mahalaga para awtomatikong gawin — pagbibigay refund, pagtanggal ng account, pag-escalate sa legal team. Sinusuportahan ng Microsoft Agent Framework ang mga tool na **kailangan ng pag-apruba**: ang agent ang nagmumungkahi ng aksyon, humihinto ang gawain, isang tao ang nagpapatibay o tumatanggihan, at nagpapatuloy ang workflow. Nakita mo ang primitive sa [Lesson 6](../06-building-trustworthy-agents/README.md); dito mo ito ide-deploy.

**MCP sa produksyon.** [MCP](../11-agentic-protocols/README.md) ay nagpapahintulot sa iyong ahente na gumamit ng mga panlabas na kasangkapan sa pamamagitan ng isang karaniwang interface. Sa produksyon, ituring ang bawat MCP server bilang hindi pinagkakatiwalaang hangganan: i-pin ang bersyon ng server, patakbuhin ito gamit ang isang nakatalagang pagkakakilanlan, i-validate ang mga output nito, at huwag kailanman ihayag ang mga lihim sa ito. Ang MCP server ay isang dependency, at ang mga dependency ay pinapatch, sinusuri, at nililimitahan ang rate.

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

Ang tatlong diagrama na iyon — development, deployment, runtime — ay ang parehong ahente sa tatlong yugto ng kanyang buhay. Ang laboratoryo na sumusunod ay gagabayan ka sa paggawa nito.

## Hands-On Lab: Isang Production-Ready Customer Support Agent

Buksan ang [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) at sundan ito mula simula hanggang dulo. Bubuuin mo ang isang **Contoso customer support agent** na may bawat alalahanin sa produksyon na nakaayos:

1. **Tool calling** — tingnan ang status ng order at magbukas ng support tickets.
2. **RAG** — sagutin ang mga tanong tungkol sa patakaran mula sa isang knowledge base (Azure AI Search, na may in-memory fallback para tumakbo ang notebook kahit walang Search resource).
3. **Memory** — tandaan ang customer sa bawat pag-ikot ng pag-uusap.
4. **Model routing** — isang complexity classifier ang nagruruta ng bawat kahilingan sa maliit o malaking modelo.
5. **Response caching** — ang mga paulit-ulit na tanong ay sinasagot mula sa cache.
6. **Human approval** — ang mga refund na lampas sa isang threshold ay hihinto para sa pag-apruba ng tao.
7. **Evaluation pipeline** — isang maliit na offline test set ang nag-sascore sa ahente at nagsisilbing release gate.
8. **Observability** — OpenTelemetry tracing sa bawat kahilingan.

### Paglalahad

Ang notebook ay inayos upang bawat alalahanin sa produksyon ay isang self-contained, runnable na seksyon. Ang puso nito ay ang routing-plus-caching request handler:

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

Ganito ang hitsura ng evaluation gate na nagbabantay sa isang release:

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

Basahin ang bawat linya — pinananatiling maliit ng notebook ang mga primitives para walang anumang nakatago sa likod ng isang framework call.

## Pag-validate ng Isang Na-deploy na Ahente gamit ang Smoke Tests

Ang evaluation gate sa itaas ay tumatakbo *offline* laban sa iyong agent object. Kapag na-deploy na ang ahente bilang isang Hosted Agent, kailangan mo pa ng isa pang mas mura pang pagsubok: **totoo bang sumasagot ang na-deploy na endpoint?**

Ang matagumpay na deployment ay nagpapakita lamang na tinanggap ng control plane ang depinisyon — hindi nito pinatutunayan na ang ahente ay sumasagot. Ang nawawalang dependency, maling model routing, o expired na koneksyon ay maaaring mag-iwan ng berdeng deployment na walang ibinabalik. Ang **smoke test** ay nakakahuli nito sa loob ng ilang segundo, sa bawat deployment, nang hindi na kailangang gumastos sa isang buong evaluation.

Ang repositoryong ito ay may kasamang handang-gamitin na smoke-test pipeline na itinayo sa [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) naglalaman ng mga prompt at mga pahayag para sa Contoso support agent (nakabatay na sagot sa patakaran, isang order lookup, pananatili sa paksa, at multi-turn thread continuity). Ang mga katalogo para sa iba pang mga ahente ng mga aralin ay nakatira katabi nito — tingnan ang [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) nag-log in gamit ang Azure OIDC at POSTs bawat prompt sa Responses endpoint ng ahente, pinapalya ang trabaho sa anumang maling pahayag.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Patakbuhin ito mula sa tab na **Actions** kapag na-deploy na ang iyong ahente, ibibigay ang iyong Foundry project endpoint at pangalan ng ahente. Ang federated identity ay nangangailangan ng **Azure AI User** na papel sa saklaw ng Foundry project. Isipin ang mga layer bilang isang pyramid: smoke tests (naabot ba at tumutugon?) ay tumatakbo sa bawat deploy, offline evaluation (ayos na ba para ipadala?) tumatakbo bago ang promotion, at online evaluation (paano ito gumaganap sa aktwal na paggamit?) ay patuloy na tumatakbo.

## Knowledge Check

Subukan ang iyong pag-unawa bago lumipat sa takdang-aralin.

**1. Humigit-kumulang gaano kalaki ang bahagi ng isang production agent na "ang modelo," at ano ang iba pa?**

<details>
<summary>Sagot</summary>

Ang modelo ay isang minoridad ng sistema — madalas na binabanggit na mga 20%. Ang iba pa ay ang operational skeleton: hosting at versioning, identity at RBAC, externalised state, failure handling, cost tracking, evaluation, at human-in-the-loop controls. Ang paglipat sa production ay mostly tungkol sa pagbuo ng lahat *paligid* sa reasoning loop.
</details>

**2. Kailan mo pipiliin ang Hosted Agent kaysa sa client-hosted agent?**

<details>
<summary>Sagot</summary>

Piliin ang hosted agent kung nais mong panatilihin ang sarili mong framework at reasoning loop habang ang Foundry ang nagma-manage ng container hosting, endpoint, scaling, identity, at observability. Nananatili mong hawak ang iyong code at dependencies. Piliin ang client-hosted kapag kailangan manatili ang code na iyon sa sarili mong application process; piliin ang prompt agent kung nais mong ang Foundry ang may-ari rin ng orchestration.
</details>

**3. Bakit kailangang maging stateless ang scalable agent sa sarili nitong process memory?**

<details>
<summary>Sagot</summary>

Para anumang instance ay maaaring humawak ng anumang request, na siyang nagpapahintulot ng horizontal scaling nang walang sticky sessions. Ang per-user na estado ng pag-uusap ay inilalabas sa isang thread store o memory service. Kung ang estado ay naninirahan sa process memory, mawawala ito kapag nirestart at hindi mo malayang maipamahagi ang load.
</details>

**4. Anong problema ang nilulutas ng model routing, at paano ito nauugnay sa evaluation?**

<details>
<summary>Sagot</summary>

Pinapadala ng routing ang mga simpleng request sa isang maliit, mura, at mabilis na modelo at iniireserba ang malaking modelo para sa tunay na reasoning, kinokontrol ang latency at cost. Nauugnay ito sa evaluation dahil ang evaluation ang *nagpapatunay* na ang maliit na modelo ay sapat na para sa isang klase ng mga request — ang routing nang walang evaluation ay panghuhula lamang.
</details>

**5. Ano ang "evaluation gate" at saan ito naroroon sa lifecycle?**

<details>
<summary>Sagot</summary>

Ang evaluation gate ay nagpapatakbo ng offline test set laban sa bagong bersyon ng ahente at hinaharang ang deployment maliban kung ang pass rate ay lampas sa threshold. Ito ay nasa pagitan ng "version" at "deploy" sa lifecycle, ginagawang isang precondition ang kalidad para sa release sa halip na isang bagay na sine-check pagkatapos ipadala.
</details>

**6. Bakit dapat tratuhin ang MCP server bilang isang hindi pinagkakatiwalaang boundary sa production?**

<details>
<summary>Sagot</summary>

Dahil ito ay isang external dependency na tinatawag ng iyong ahente. Dapat mong i-pin ang bersyon nito, patakbuhin ito gamit ang scoped identity, i-validate ang mga output, i-rate-limit ito, at huwag kailanman ipakita ang mga sikreto dito — parehas na disiplina na inilalapat mo sa anumang third-party dependency. Ang mga output nito ay pumapasok sa reasoning ng iyong ahente, kaya ang hindi na-validate na pagtitiwala ay panganib sa seguridad.
</details>

**7. Anong nag-iisang pagbabago ang karaniwang may pinakamalaking epekto sa gastos ng production agent, at bakit?**

<details>
<summary>Sagot</summary>

Ang tamang pagsukat ng modelo — paggamit ng pinakamaliit na modelo na pumapasa pa rin sa iyong evaluation gate. Ang gastos ay dominado ng tokens, at ang mas maliit na modelo na nakakatugon sa kalidad ay halos palaging mas mura kaysa sa mas malaking modelo. Ang caching at routing ay lalo pang nagpapababa ng gastos, ngunit ang pagpili ng tamang base model ang may pinakamalaking direktang epekto.
</details>

**8. Anong papel ang ginagampanan ng mga span attribute tulad ng `customer.tier` at `routed.model` sa observability?**

<details>
<summary>Sagot</summary>

Ginagawa nilang mga sagot na business questions ang mga raw traces. Kung walang attributes, mayroon kang isang pader ng mga spans; gamit ang mga ito, maaari mong itanong "na-reroute ba ang mga enterprise customers sa maliit na modelo ng masyadong madalas?" o "alin sa mga modelo ang humahawak sa pinakamabagal nating mga request?" Ang mga attribute ang paraan kung paano mo hinahati ang telemetry ayon sa mga dimension na mahalaga sa iyong operasyon.
</details>

## Takdang-Aralin

Kunin ang customer support agent mula sa lab at palakasin ito para sa isang partikular na senaryo: **isang subscription billing support agent para sa isang SaaS company.**

Ang iyong isusumite ay dapat:

1. **Palitan ang mga tools** ng mga may kaugnayan sa billing: `get_subscription_status`, `get_invoice`, at `issue_credit` (ang mga credits na higit sa $50 ay nangangailangan ng pag-apruba ng tao).
2. **Magdagdag ng tatlong RAG documents** na sumasaklaw sa patakaran ng refund ng kumpanya, billing cycle, at cancellation policy.
3. **Palawakin ang evaluation set** sa hindi bababa sa walong kaso, kabilang ang hindi bababa sa dalawang dapat mag-trigger ng human-approval path, at tiyakin na tama ang resulta ng evaluation gate.
4. **Magdagdag ng isang cost report**: pagkatapos patakbuhin ang sampung halo-halong query sa ahente, ipakita kung ilan ang napunta sa maliit na modelo, ilan sa malaking modelo, at ilan ang na-serve mula sa cache.

Sumulat ng maikling talata (sa isang markdown cell) na nagpapaliwanag kung aling model-routing rule ang pinili mo at paano mo ito ivavalidate gamit ang totoong trapiko. Walang iisang tamang sagot — sinusuri ka batay sa kung ang mga production concerns ay maganda ang pagkakasunod-sunod at pagkakaugnay.

## Buod

Sa araling ito, inilipat mo ang isang ahente mula prototype patungo sa production gamit ang Microsoft Foundry:

- Ang paglukso sa production ay naiinip tungkol sa **operational skeleton** sa paligid ng modelo — hosting, identity, estado, failure handling, gastos, kalidad, at pagtitiwala.
- Natutunan mo ang tatlong **deployment patterns** — client-hosted, Hosted Agents, at Agent Workflows — at kung kailan ang bawat isa ay angkop.
- Tinahak mo ang **agent lifecycle**, kung saan ang offline **evaluation ay nagsisilbing release gate** at ang online observability ay bumabalik sa mga pagkabigo sa test set.
- Inilapat mo ang **scaling strategies** — stateless design, model routing, caching, at bounded concurrency — at inugnay ang mga ito sa **cost optimisation**.
- Inilapat mo ang **enterprise controls**: RBAC, human-in-the-loop approval, at production-safe MCP integration.
- Naitayo mo ang isang **production-ready customer support agent** na nagdudugtong sa lahat ng mga concern na ito sa isang tumatakbong code.

Sa susunod na aralin, tatahakin ang kabaligtarang paglalakbay: sa halip na i-scale ang mga ahente pataas sa cloud, iaaabot mo ang mga ito *pababa* sa isang developer machine at patatakbuhin nang lokal nang buo.

## Karagdagang Mga Mapagkukunan

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Nakaraang Aralin

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Susunod na Aralin

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->