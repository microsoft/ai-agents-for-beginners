---
name: deploying-scalable-agents
license: MIT
---
# Pag-deploy ng mga Nasusukat na Agent gamit ang Microsoft Foundry

> Kasamang skill para sa [Aralin 16 – Pag-de-deploy ng mga Nasusukat na Agent](../../../16-deploying-scalable-agents/README.md).
> Gamitin ito para tulungan ang isang mag-aaral na ilipat ang isang agent mula sa prototype tungo sa isang nasusukat at naoobserbahang
> deployment sa produksyon. Ibatay ang bawat rekomendasyon sa nilalaman ng aralin at
> sa notebook na maaaring patakbuhin; huwag mag-imbento ng mga Foundry API.

## Mga Trigger

I-activate ang skill na ito kapag nais ng isang mag-aaral na:
- Mag-deploy ng agent sa Microsoft Foundry bilang **naka-host na agent** at bigyan ito ng bersyon/obserbabilidad.
- Pumili sa pagitan ng mga pattern ng deployment na **naka-host sa client, naka-host na agent, at workflow ng agent**.
- Magdagdag ng **pagruruta ng modelo**, **pag-cache ng mga tugon**, o **limitadong concurrency** para kontrolin ang latency at gastos.
- Magdagdag ng **evaluation gate** para hindi mailabas ang hindi magandang bersyon ng agent.
- Magdagdag ng hakbang na **pag-apruba na may taong kasangkot** para sa mga aksyong may mataas na panganib.
- Lagyan ng instrumentasyon ang isang agent gamit ang tracing ng **OpenTelemetry** para sa obserbabilidad sa produksyon.
- **Magsagawa ng smoke test** sa isang na-deploy na agent bilang mabilis na gate pagkatapos ng deployment.

## Pangunahing mental model

Karamihan sa isang production agent ay ang operational skeleton *sa paligid* ng modelo (~80%),
hindi ang modelo mismo. Iugnay ang bawat rekomendasyon sa isa sa mga usaping ito:

| Usapin | Prototype → Produksyon |
|---------|------------------------|
| Pagho-host | notebook → naka-bersyong naka-host na serbisyo |
| Pagkakakilanlan | iyong `az login` → pinamamahalaang pagkakakilanlan + may-saklaw na RBAC |
| Estado | nasa memorya → inilabas sa panlabas na thread/memory store |
| Pagkabigo | traceback → mga retry, fallback, alerto |
| Gastos | "ilang sentimo" → sinusubaybayan, niruruta, naka-cache, binadyetan |
| Kalidad | pagsusuri ng tao → awtomatikong evaluation gate |
| Tiwala | ikaw ang nag-aapruba → patakaran + taong kasangkot sa proseso |

## Mga pattern ng deployment (pumili ng isa, o pagsamahin)

1. **Naka-host sa client** — tumatakbo ang reasoning loop sa proseso mo. Pinakamalaking kontrol; ikaw ang bahala sa pag-scale/estado.
2. **Naka-host na agent (Foundry Agent Service)** — Foundry ang nagho-host ng loop, nag-iimbak ng mga thread, nagpapatupad ng RBAC/kaligtasan ng nilalaman, at ipinapakita ang agent sa portal. Mas kaunti ang kontrol, mas maliit ang bahaging kailangang patakbuhin.
3. **Workflow ng agent** — pinagsasama-sama ang maraming agent/tool sa isang graph na may branching, mga approval node, at matitibay na checkpoint.

## Siklo ng buhay (ang loop na naglalabas ng agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Gate ang offline na pagsusuri, hindi pahabol na bagay** — hindi ilalabas ang isang bersyon
hangga't hindi nito naaabot ang threshold. Ibinabalik ng online na obserbabilidad ang mga tunay na pagkabigo
sa offline na test set.

## Mga paraan para mag-scale at magtipid (ayon sa prayoridad)

1. **Piliin ang tamang laki ng modelo** — gamitin ang pinakamaliit na modelong pumapasa sa evaluation gate.
2. **Magruta batay sa pagiging komplikado** — maliit/mabilis na modelo para sa mga simpleng kahilingan, malaking modelo para sa tunay na pangangatwiran (DIY classifier o Foundry Model Router).
3. **Mag-cache** — tugunan ang halos magkaparehong mga kahilingan nang hindi tumatawag sa modelo.
4. **Disenyong walang estado + limitadong concurrency** — ilabas ang estado sa panlabas na imbakan; mag-retry nang may backoff.

## Mahahalagang pattern na dapat gayahin

Ituro sa mag-aaral ang mga ito mula sa notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Handler ng kahilingan**: cache → ruta ayon sa pagiging komplikado → trace span → patakbuhin → cache.
- **Evaluation gate**: bigyan ng score ang offline na test set; ibalik ang `pass_rate >= threshold` at mag-deploy lamang kung true.
- **Pag-apruba ng tao**: `@tool(approval_mode="always_require")` para sa mga aksyong gaya ng malalaking refund.
- **Tracing**: balutin ang bawat kahilingan sa `tracer.start_as_current_span(...)` at magtakda ng mga attribute gaya ng `routed.model`, `customer.id`.

## Pagsasagawa ng smoke test sa na-deploy na agent

Pagkatapos mag-deploy, tiyaking talagang sumasagot ang endpoint (maaari pa ring hindi tumugon
ang isang deployment na may berdeng status). Gamitin ang aksyong [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
sa pamamagitan ng [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
kasama ang katalogo sa [`tests/`](../../../tests/README.md). Nagpapadala ang runner ng POST sa bawat
prompt papunta sa `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
at nagsusuri ng mga pahayag sa teksto ng tugon. Gamitin ang **Foundry Agent Consumer** sa agent, o
sa proyekto kung maraming agent. Humiling ng token para sa audience ng Foundry.

Ayusin ang mga gate ayon sa antas: **smoke test** (naaabot/sumasagot, sa bawat deployment) → **offline na
pagsusuri** (sapat ang ganda para ilabas, bago i-promote) → **online na pagsusuri** (kumusta
ang takbo nito sa aktuwal na paggamit, tuloy-tuloy).

## Mga kontrol para sa enterprise

- **RBAC**: bigyan ang bawat naka-host na agent ng pinamamahalaang pagkakakilanlang may pinakamababang kinakailangang pribilehiyo.
- **MCP sa produksyon**: ituring ang bawat MCP server bilang hangganang hindi pinagkakatiwalaan — i-pin ang bersyon, limitahan ang saklaw ng pagkakakilanlan nito, patunayan ang mga output, limitahan ang rate, huwag kailanman ilantad ang mga lihim.

## Mga pananggalang para sa assistant

- Mas piliin ang kanonikal na pattern na `FoundryChatClient(...)` + `provider.as_agent(...)` na ginagamit sa buong kurso.
- Huwag mangako ng mga resulta mula sa live na Azure na hindi mo pa napatutunayan; irekomenda ang workflow ng smoke test para kumpirmahin ang deployment.
- Panatilihing magkaugnay ang payo tungkol sa pagsusuri at gastos: itinatakda ng pagsusuri ang pinakamababang antas ng kalidad, habang pinananatiling malapit sa antas na iyon ang gastos sa pamamagitan ng pagruruta/pag-cache.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->