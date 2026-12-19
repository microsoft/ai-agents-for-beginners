---
name: deploying-scalable-agents
license: MIT
---
# Pag-de-deploy ng mga Scalable Agent gamit ang Microsoft Foundry

> Kasamang gabay para sa [Aralin 16 – Pag-de-deploy ng mga Scalable Agent](../../../16-deploying-scalable-agents/README.md).
> Gamitin ito para tulungan ang mag-aaral na ilipat ang isang agent mula sa prototype tungo sa isang scalable at nasusubaybayang
> production deployment. Ibatay ang bawat rekomendasyon sa nilalaman ng aralin at sa
> notebook na maaaring patakbuhin; huwag mag-imbento ng mga Foundry API.

## Mga Trigger

I-activate ang skill na ito kapag nais ng mag-aaral na:
- Mag-deploy ng agent sa Microsoft Foundry bilang isang **naka-host na agent** at bigyan ito ng bersyon at/kakayahang masubaybayan.
- Pumili sa pagitan ng mga pattern ng deployment na **naka-host sa client, naka-host na agent, at workflow ng agent** .
- Magdagdag ng **pag-route ng modelo**, **pag-cache ng tugon**, o **limitadong concurrency** para kontrolin ang latency at gastos.
- Magdagdag ng **evaluation gate** para hindi maipadala ang mahinang bersyon ng agent.
- Magdagdag ng hakbang para sa **pag-apruba ng tao sa proseso** para sa mga pagkilos na mataas ang panganib.
- Lagyan ng instrumentation ang agent gamit ang **OpenTelemetry** tracing para masubaybayan ito sa production.
- **Magsagawa ng smoke test** sa na-deploy na agent bilang mabilis na pagsusuri pagkatapos ng deployment.

## Pangunahing mental na modelo

Kadalasan, ang production agent ay binubuo ng operational skeleton *na nakapalibot* sa modelo (~80%),
hindi ng modelo mismo. Iugnay ang bawat rekomendasyon sa isa sa mga sumusunod na usapin:

| Usapin | Prototype → Production |
|---------|------------------------|
| Pagho-host | notebook → naka-bersyong naka-host na serbisyo |
| Pagkakakilanlan | sa iyo `az login` → managed identity + RBAC na may limitadong saklaw |
| Estado | nasa memorya → panlabas na thread/memory store |
| Pagkabigo | traceback → mga retry, fallback, alerto |
| Gastos | “ilang sentimo” → sinusubaybayan, niruruta, naka-cache, at binabadyetan |
| Kalidad | tantiyahan lang → awtomatikong evaluation gate |
| Tiwala | ikaw ang nag-aapruba → patakaran + pag-apruba ng tao sa proseso |

## Mga pattern ng deployment (pumili ng isa o pagsamahin ang mga ito)

1. **Naka-host sa client** — tumatakbo ang reasoning loop sa proseso mo. Pinakamalaki ang kontrol; ikaw ang namamahala sa pag-scale ng/estado.
2. **Naka-host na agent (Foundry Agent Service)** — ang Foundry ang nagho-host ng loop, nag-iimbak ng mga thread, nagpapatupad ng RBAC at/kaligtasan ng content, at nagpapakita ng agent sa portal. Mas kaunti ang kontrol, ngunit mas maliit nang malaki ang bahaging kailangan mong patakbuhin.
3. **Workflow ng agent** — binubuo ang maraming agent/at tool bilang graph na may mga sangay, node ng pag-apruba, at matitibay na checkpoint.

## Lifecycle (ang siklong naghahatid ng agent sa production)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Ang offline evaluation ay isang gate, hindi isang bagay na isinasaisip lang pagkatapos** — hindi inilalabas ang isang bersyon
hangga't hindi nito naaabot ang threshold. Ipinapasok ng online observability ang mga totoong pagkabigo pabalik
sa offline test set.

## Mga paraan para mag-scale at magbawas ng gastos (ayon sa prayoridad)

1. **Pumili ng modelong akma ang laki** — gamitin ang pinakamaliit na modelong pumapasa sa evaluation gate.
2. **I-route ayon sa pagiging kumplikado** — maliit at/mabilis na modelo para sa mga simpleng kahilingan, malaking modelo para sa tunay na pangangatwiran (DIY classifier o Foundry Model Router).
3. **Mag-cache** — tugunan ang halos magkakaparehong kahilingan nang hindi tumatawag sa modelo.
4. **Walang-estadong disenyo + limitadong concurrency** — ilipat ang estado sa panlabas na imbakan; mag-retry nang may backoff.

## Mahahalagang pattern na dapat gayahin

Ituro sa mag-aaral ang mga ito mula sa notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Handler ng kahilingan**: cache → i-route ayon sa pagiging kumplikado → trace span → patakbuhin → cache.
- **Evaluation gate**: bigyan ng score ang offline test set; ibalik ang `pass_rate >= threshold` at mag-deploy lamang kung true.
- **Pag-apruba ng tao**: `@tool(approval_mode="always_require")` para sa mga pagkilos tulad ng malalaking refund.
- **Tracing**: balutin ang bawat kahilingan ng `tracer.start_as_current_span(...)` at magtakda ng mga attribute gaya ng `routed.model`, `customer.id`.

## Pagsubok sa na-deploy na agent gamit ang smoke test

Pagkatapos mag-deploy, tiyaking sumasagot talaga ang endpoint (maaaring matagumpay ang deploy ngunit
hindi pa rin tumutugon ang endpoint). Gamitin ang [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
na aksyon sa pamamagitan ng [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
gamit ang catalog sa [`tests/`](../../../tests/README.md). Nagpapadala ang runner ng POST sa bawat
prompt sa `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
at sinusuri ang teksto ng tugon. Gamitin ang **Foundry Agent Consumer** sa agent, o
sa project para sa maraming agent. Humiling ng token para sa Foundry audience.

Isaayos ang mga gate: **smoke test** (maa-access/tumutugon; sa bawat deployment) → **offline
evaluation** (sapat ang kalidad para maipadala, bago i-promote) → **online evaluation** (kung
kumusta ang takbo nito sa aktuwal na paggamit, tuloy-tuloy).

## Mga kontrol para sa enterprise

- **RBAC**: bigyan ang bawat naka-host na agent ng managed identity na may pinakamababang kinakailangang pahintulot.
- **MCP sa production**: ituring na hindi pinagkakatiwalaang hangganan ang bawat MCP server — i-pin ang bersyon, limitahan ang saklaw ng identity nito, patunayan ang mga output, magtakda ng rate limit, at huwag kailanman ilantad ang mga lihim.

## Mga pananggalang para sa assistant

- Mas piliin ang kanonikal na `FoundryChatClient(...)` + `provider.as_agent(...)` pattern na ginagamit sa buong kurso.
- Huwag mangako ng mga resulta mula sa live na Azure na hindi mo pa nabeberipika; imungkahi ang smoke-test workflow para kumpirmahin ang deployment.
- Panatilihing magkaugnay ang payo tungkol sa evaluation at gastos: itinatakda ng evaluation ang pinakamababang antas ng kalidad, samantalang ang pag-route/at pag-cache ay nagpapanatili sa gastos na malapit sa antas na iyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->