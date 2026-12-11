# Mga AI Agent sa Produksyon: Observability at Pagsusuri

[![Mga AI Agent sa Produksyon](../../../translated_images/tl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Habang nagbabago ang mga AI agent mula sa mga eksperimental na prototype tungo sa mga totoong application, nagiging mahalaga ang kakayahang unawain ang kanilang gawi, subaybayan ang kanilang performance, at sistematikong suriin ang kanilang mga output.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano/unawain ang:
- Mga pangunahing konsepto ng observability at pagsusuri ng agent
- Mga teknik para mapahusay ang performance, gastos, at pagiging epektibo ng mga agent
- Ano at paano sistematikong susuriin ang iyong mga AI agent
- Paano kontrolin ang mga gastos sa pag-deploy ng mga AI agent sa produksyon
- Paano lagyan ng instrumentation ang mga agent na ginawa gamit ang Microsoft Agent Framework

Layunin ng araling ito na bigyan ka ng kaalamang kailangan para gawing transparent, napapamahalaan, at maaasahang mga sistema ang iyong mga agent na tila “black box.”

_**Tandaan:** Mahalagang mag-deploy ng mga AI Agent na ligtas at mapagkakatiwalaan. Tingnan din ang araling [Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md) .._

## Mga Trace at Span

Karaniwang ipinapakita ng mga tool sa observability gaya ng [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) ang mga pagtakbo ng agent bilang mga trace at span.

- **Trace** kumakatawan sa isang buong gawain ng agent mula simula hanggang katapusan (gaya ng pagsagot sa tanong ng user).
- **Mga span** ang mga indibidwal na hakbang sa loob ng trace (gaya ng pagtawag sa language model o pagkuha ng data).

![Puno ng trace sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Kung walang observability, maaaring magmukhang “black box” ang isang AI agent—hindi nakikita ang panloob nitong estado at pangangatwiran, kaya mahirap matukoy ang mga problema o i-optimize ang performance. Sa pamamagitan ng observability, nagiging “glass box” ang mga agent at nagiging transparent ang mga ito, na mahalaga para makabuo ng tiwala at matiyak na gumagana ang mga ito ayon sa inaasahan. 

## Bakit Mahalaga ang Observability sa mga Production Environment

Nagdadala ng bagong hanay ng mga hamon at pangangailangan ang paglipat ng mga AI agent sa mga production environment. Hindi na lamang “magandang idagdag” ang observability, kundi isang mahalagang kakayahan:

*   **Pag-debug at Pagsusuri sa Ugat ng Problema**: Kapag nagkaproblema ang isang agent o naglabas ito ng hindi inaasahang output, nagbibigay ang mga tool sa observability ng mga trace na kailangan para matukoy ang pinagmulan ng error. Lalo itong mahalaga sa mga komplikadong agent na maaaring gumamit ng maraming LLM call, pakikipag-ugnayan sa mga tool, at kondisyunal na lohika.
*   **Pamamahala sa Latency at Gastos**: Madalas umasa ang mga AI agent sa mga LLM at iba pang panlabas na API na sinisingil kada token o kada tawag. Nagbibigay-daan ang observability sa tumpak na pagsubaybay sa mga tawag na ito at tumutulong matukoy ang mga operasyong sobrang bagal o magastos. Dahil dito, maaaring i-optimize ng mga team ang mga prompt, pumili ng mas episyenteng mga modelo, o muling magdisenyo ng mga workflow para mapamahalaan ang mga gastusing pang-operasyon at matiyak ang magandang karanasan ng user.
*   **Tiwala, Kaligtasan, at Pagsunod sa mga Patakaran**: Sa maraming application, mahalagang matiyak na ligtas at etikal ang pagkilos ng mga agent. Nagbibigay ang observability ng talaan ng mga aksyon at desisyon ng agent na maaaring i-audit. Magagamit ito para matukoy at mabawasan ang mga problema gaya ng prompt injection, paglikha ng mapaminsalang content, o maling paghawak sa impormasyong nagbibigay-tukoy sa isang tao (PII). Halimbawa, maaari mong suriin ang mga trace para maunawaan kung bakit nagbigay ng partikular na sagot o gumamit ng partikular na tool ang isang agent.
*   **Mga Tuloy-tuloy na Siklo ng Pagpapahusay**: Ang data mula sa observability ang pundasyon ng paulit-ulit na proseso ng pagbuo. Sa pagsubaybay sa performance ng mga agent sa totoong mundo, matutukoy ng mga team ang mga bahaging dapat pagbutihin, makakalap ng data para sa fine-tuning ng mga modelo, at mapapatunayan ang epekto ng mga pagbabago. Lumilikha ito ng siklo ng feedback kung saan ginagamit ang mga insight mula sa online evaluation sa produksyon para gabayan ang offline na pag-eeksperimento at pagpino, na unti-unting nagpapahusay sa performance ng agent.

## Mahahalagang Metric na Dapat Subaybayan

Para masubaybayan at maunawaan ang gawi ng agent, dapat subaybayan ang iba’t ibang metric at signal. Maaaring mag-iba ang mga partikular na metric batay sa layunin ng agent, pero may ilang metric na mahalaga sa lahat.

Narito ang ilan sa mga pinakakaraniwang metric na sinusubaybayan ng mga tool sa observability:

**Latency:** Gaano kabilis sumagot ang agent? Nakaaapekto nang negatibo sa karanasan ng user ang matagal na paghihintay. Dapat mong sukatin ang latency ng mga gawain at indibidwal na hakbang sa pamamagitan ng pagsubaybay sa mga pagtakbo ng agent. Halimbawa, maaaring pabilisin ang agent na tumatagal nang 20 segundo sa lahat ng model call nito sa pamamagitan ng paggamit ng mas mabilis na modelo o pagpapatakbo nang sabay-sabay sa mga model call.

**Mga Gastos:** Magkano ang gastos sa bawat pagtakbo ng agent? Umaasa ang mga AI agent sa mga LLM call na sinisingil kada token o sa mga panlabas na API. Mabilis na mapapataas ng madalas na paggamit ng tool o maraming prompt ang mga gastos. Halimbawa, kung limang beses tumawag ang isang agent sa LLM para sa kaunting pagbuti sa kalidad, dapat mong suriin kung makatwiran ang gastos o kung maaari mong bawasan ang bilang ng mga tawag o gumamit ng mas murang modelo. Makakatulong din ang real-time na pagsubaybay na matukoy ang mga hindi inaasahang pagtaas (hal., mga bug na nagdudulot ng labis na pag-uulit ng mga API call).

**Mga Error sa Kahilingan:** Ilang kahilingan ang hindi nagawa ng agent? Maaaring kabilang dito ang mga error sa API o mga bigong pagtawag sa tool. Para mas maging matatag ang agent mo laban sa mga ito sa produksyon, maaari kang magtakda ng mga fallback o retry. Halimbawa, kung hindi gumagana ang LLM provider A, lilipat ka sa LLM provider B bilang pamalit.

**Feedback ng User:** Nagbibigay ng mahahalagang insight ang direktang pagsusuri ng user. Maaaring kabilang dito ang mga tahasang rating (👍 thumbs-up/👎 thumbs-down, ⭐ 1–5 bituin) o mga komento. Dapat kang magbigay-pansin sa tuloy-tuloy na negatibong feedback dahil senyales ito na hindi gumagana ang agent ayon sa inaasahan. 

**Di-tuwirang Feedback ng User:** Nagbibigay ng di-tuwirang feedback ang gawi ng mga user kahit walang tahasang rating. Maaaring kabilang dito ang agarang pagbabago ng pagkakatanong, paulit-ulit na mga tanong, o pag-click sa button na retry. Halimbawa, kung paulit-ulit na itinatanong ng mga user ang iisang tanong, senyales ito na hindi gumagana ang agent ayon sa inaasahan.

**Katumpakan:** Gaano kadalas gumagawa ang agent ng tama o kanais-nais na mga output? Nag-iiba ang mga kahulugan ng katumpakan (hal., kawastuhan sa paglutas ng problema, katumpakan sa pagkuha ng impormasyon, kasiyahan ng user). Ang unang hakbang ay tukuyin kung ano ang maituturing na tagumpay para sa iyong agent. Masusubaybayan mo ang katumpakan sa pamamagitan ng mga awtomatikong pagsusuri, score ng pagsusuri, o mga label ng pagkumpleto ng gawain. Halimbawa, markahan ang mga trace bilang “nagtagumpay” o “nabigo.” 

**Mga Awtomatikong Metric sa Pagsusuri:** Maaari ka ring mag-set up ng mga awtomatikong pagsusuri. Halimbawa, maaari kang gumamit ng LLM para bigyan ng score ang output ng agent, gaya ng kung kapaki-pakinabang at tumpak ito o hindi. Mayroon ding ilang open-source na library na tumutulong magbigay ng score sa iba’t ibang aspekto ng agent. Hal., [RAGAS](https://docs.ragas.io/) para sa mga RAG agent o [LLM Guard](https://github.com/protectai/llm-guard) para tumukoy ng mapaminsalang wika o prompt injection. 

Sa aktuwal na paggamit, pinakamalawak ang nasasaklaw kapag pinagsama ang mga metric na ito para masuri ang kalagayan ng AI agent. Sa [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb)sa kabanatang ito, ipapakita namin kung ano ang hitsura ng mga metric na ito sa mga totoong halimbawa. Pero una, aalamin natin ang karaniwang workflow ng pagsusuri.

## Lagyan ng Instrumentation ang Iyong Agent

Para makakalap ng tracing data, kailangan mong lagyan ng instrumentation ang iyong code. Layunin nitong maglabas ang code ng agent ng mga trace at metric na maaaring makuha, maproseso, at mailarawan ng isang observability platform.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) ay naging pamantayan sa industriya para sa observability ng LLM. Nagbibigay ito ng hanay ng mga API, SDK, at tool para gumawa, mangalap, at mag-export ng telemetry data. 

Maraming instrumentation library ang bumabalot sa mga kasalukuyang agent framework at nagpapadali sa pag-export ng mga OpenTelemetry span papunta sa isang observability tool. Likas na isinasama ng Microsoft Agent Framework ang OpenTelemetry. Nasa ibaba ang isang halimbawa ng paglalagay ng instrumentation sa isang MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ang [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb) sa kabanatang ito ay magpapakita kung paano lagyan ng instrumentation ang iyong MAF agent.

**Manu-manong Paglikha ng Span:** Bagama’t nagbibigay ng magandang panimulang batayan ang mga instrumentation library, madalas may mga pagkakataong kailangan ng mas detalyado o iniangkop na impormasyon. Maaari kang manu-manong gumawa ng mga span para magdagdag ng iniangkop na lohika ng application. Higit sa lahat, maaari nilang dagdagan ng mga iniangkop na attribute ang mga span na awtomatiko o manu-manong ginawa (na kilala rin bilang mga tag o metadata). Maaaring kabilang sa mga attribute na ito ang data na partikular sa negosyo, mga intermediate computation, o anumang kontekstong makatutulong sa pag-debug o pagsusuri, gaya ng `user_id`, `session_id`, o `model_version`.

Halimbawa ng manu-manong paggawa ng mga trace at span gamit ang [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Pagsusuri ng Agent

Nagbibigay sa atin ng mga metric ang observability, ngunit ang pagsusuri ay proseso ng pag-aanalisa sa data na iyon (at pagsasagawa ng mga pagsubok) upang matukoy kung gaano kahusay ang performance ng AI agent at kung paano ito mapapahusay. Sa madaling salita, kapag mayroon ka na ng mga trace at metric, paano mo gagamitin ang mga ito para husgahan ang agent at magpasya? 

Mahalaga ang regular na pagsusuri dahil kadalasang hindi deterministiko ang mga AI agent at maaaring magbago ang mga ito (dahil sa mga update o pagbabago sa gawi ng modelo) — kung walang pagsusuri, hindi mo malalaman kung mahusay nga bang ginagawa ng iyong “matalinong agent” ang trabaho nito o kung bumaba ang performance nito.

May dalawang kategorya ng pagsusuri para sa mga AI agent: **online na pagsusuri** at **offline na pagsusuri**. Parehong mahalaga ang mga ito at kapwa nakatutulong. Karaniwan kaming nagsisimula sa offline na pagsusuri dahil ito ang pinakamababang kailangang hakbang bago mag-deploy ng anumang agent.

### Offline na Pagsusuri

![Mga item sa dataset sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Kabilang dito ang pagsusuri sa agent sa isang kontroladong kapaligiran, karaniwan gamit ang mga test dataset sa halip na mga totoong tanong ng user. Gumagamit ka ng mga piniling dataset kung saan alam mo ang inaasahang output o tamang gawi, at pagkatapos ay pinapatakbo roon ang agent mo. 

Halimbawa, kung gumawa ka ng agent para sa mga word problem sa matematika, maaari kang magkaroon ng [test dataset](https://huggingface.co/datasets/openai/gsm8k) na may 100 problemang alam ang mga sagot. Madalas isinasagawa ang offline na pagsusuri habang ginagawa ang agent (at maaari itong maging bahagi ng mga/CI/CD pipeline) para suriin ang mga pagpapabuti o maiwasan ang pag-urong ng performance. Ang pakinabang nito ay **nauulit ito at nakakakuha ka ng malinaw na mga metric ng katumpakan dahil alam mo ang tamang sagot**. Maaari ka ring gumaya ng mga tanong ng user at sukatin ang mga sagot ng agent batay sa mga mainam na sagot, o gumamit ng mga awtomatikong metric gaya ng mga inilarawan sa itaas. 

Ang pangunahing hamon sa offline na pagsusuri ay tiyaking komprehensibo at nananatiling angkop ang iyong test dataset—maaaring mahusay ang performance ng agent sa isang nakapirming test set, pero makatagpo ito ng ibang-ibang mga tanong sa produksyon. Kaya dapat mong panatilihing updated ang mga test set gamit ang mga bagong edge case at halimbawang sumasalamin sa mga totoong sitwasyon. Kapaki-pakinabang ang pagsasama ng maliliit na “smoke test” case at mas malalaking evaluation set: maliliit na set para sa mabilis na pagsusuri at malalaking set para sa mas malawak na mga metric ng performance.

### Online na Pagsusuri 

![Pangkalahatang-ideya ng mga metric ng observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tumutukoy ito sa pagsusuri sa agent sa isang aktuwal at totoong kapaligiran, ibig sabihin, habang ginagamit ito sa produksyon. Kabilang sa online na pagsusuri ang pagsubaybay sa performance ng agent sa mga tunay na pakikipag-ugnayan sa user at tuloy-tuloy na pagsusuri sa mga resulta. 

Halimbawa, maaari mong subaybayan ang mga rate ng tagumpay, score ng kasiyahan ng user, o iba pang metric sa aktuwal na traffic. Ang bentahe ng online na pagsusuri ay **nasasaklaw nito ang mga bagay na maaaring hindi mo naisip sa isang kontroladong kapaligiran** — maaari mong makita ang pagbabago ng gawi ng modelo sa paglipas ng panahon (kung bumababa ang pagiging epektibo ng agent habang nagbabago ang mga pattern ng input) at matukoy ang mga hindi inaasahang tanong o sitwasyong wala sa iyong test data. Nagbibigay ito ng tunay na larawan kung paano kumikilos ang agent sa aktuwal na paggamit. 

Madalas kasama sa online na pagsusuri ang pangangalap ng di-tuwiran at tahasang feedback ng user, gaya ng nabanggit, at posibleng pagpapatakbo ng mga shadow test o/A/B test (kung saan sabay na tumatakbo ang bagong bersyon ng agent para maikumpara sa luma). Ang hamon ay maaaring mahirap makakuha ng maaasahang label o score para sa mga aktuwal na pakikipag-ugnayan—maaaring umasa ka sa feedback ng user o sa mga metric sa kasunod na bahagi ng proseso (gaya ng kung na-click ng user ang resulta). 

### Pagsasama sa Dalawa

Hindi magkasalungat ang online at offline na pagsusuri; lubos na nagpupunan ang mga ito sa isa’t isa. Maaaring gamitin ang mga insight mula sa online na pagsubaybay (hal., mga bagong uri ng tanong ng user na hindi mahusay sagutin ng agent) para dagdagan at pagbutihin ang mga offline na test dataset. Sa kabilang banda, mas may kumpiyansang mai-deploy at masubaybayan online ang mga agent na mahusay sa mga offline na pagsusuri. 

Sa katunayan, maraming team ang gumagamit ng ganitong siklo: 

_magsuri offline -> mag-deploy -> magsubaybay online -> mangalap ng mga bagong kaso ng pagkabigo -> idagdag sa offline na dataset -> pinuhin ang agent -> ulitin_.

## Mga Karaniwang Problema

Habang nagde-deploy ka ng mga AI agent sa produksyon, maaari kang makaranas ng iba’t ibang hamon. Narito ang ilang karaniwang problema at mga posibleng solusyon:

| **Problema**    | **Posibleng Solusyon**   |
| ------------- | ------------------ |
| Hindi palaging pare-pareho ang pagsasagawa ng mga gawain ng AI Agent | - Pinuhin ang prompt na ibinigay sa AI Agent; linawin ang mga layunin.<br>- Tukuyin kung makatutulong ang paghahati ng mga gawain sa mas maliliit na gawain at pagpapagawa ng mga ito sa maraming agent. |
| Paulit-ulit na umiikot ang AI Agent  | - Tiyaking malinaw ang mga kundisyon at tuntunin sa pagtatapos para malaman ng Agent kung kailan ihihinto ang proseso.<br>- Para sa mga komplikadong gawaing nangangailangan ng pangangatwiran at pagpaplano, gumamit ng mas malaking modelong espesyalisado sa mga gawaing ito. |
| Hindi mahusay ang pagtawag ng AI Agent sa mga tool   | - Subukan at patunayan ang output ng tool sa labas ng sistema ng agent.<br>- Pinuhin ang mga tinukoy na parameter, prompt, at pangalan ng mga tool.  |
| Hindi palaging pare-pareho ang performance ng multi-agent system | - Pinuhin ang mga prompt na ibinigay sa bawat agent para matiyak na tiyak ang mga ito at naiiba sa isa’t isa.<br>- Gumawa ng sistemang may herarkiya gamit ang isang “routing” o controller agent para matukoy kung aling agent ang naaangkop. |

Mas epektibong matutukoy ang marami sa mga problemang ito kapag may observability. Tinutulungan ng mga trace at metric na tinalakay natin kanina na matukoy kung saan mismo sa workflow ng agent nagkakaroon ng mga problema, kaya mas episyente ang pag-debug at pag-optimize.

## Pamamahala sa mga Gastos

Narito ang ilang estratehiya sa pamamahala sa mga gastos sa pag-deploy ng mga AI agent sa produksyon:

**Paggamit ng Mas Maliliit na Modelo:** Maliliit na Modelo ng Wika (SLM) mahusay na gumanap sa ilang partikular na gamit ng agent at makababawas nang malaki sa mga gastos. Gaya ng nabanggit kanina, ang pagbuo ng sistema ng pagsusuri upang matukoy at maikumpara ang pagganap nito sa mas malalaking modelo ang pinakamainam na paraan para malaman kung gaano kahusay gagana ang isang SLM sa iyong gamit. Pag-isipang gumamit ng mga SLM para sa mas simpleng gawain gaya ng pag-uuri ng intensiyon o pagkuha ng parameter, habang inilalaan ang mas malalaking modelo para sa masalimuot na pangangatwiran.

**Paggamit ng Modelo ng Router:** Ang isang katulad na estratehiya ay ang paggamit ng iba’t ibang modelo at laki. Maaari kang gumamit ng LLM/SLM o serverless function upang iruta ang mga kahilingan batay sa pagiging kumplikado ng mga ito sa mga modelong pinakaangkop. Makakatulong din ito na mabawasan ang mga gastos habang tinitiyak ang mahusay na pagganap sa mga tamang gawain. Halimbawa, iruta ang mga simpleng query sa mas maliliit at mas mabilis na modelo, at gumamit lamang ng mamahaling malalaking modelo para sa masalimuot na mga gawaing nangangailangan ng pangangatwiran.

**Pag-cache ng mga Tugon:** Ang pagtukoy sa mga karaniwang kahilingan at gawain at pagbibigay ng mga tugon bago dumaan ang mga ito sa iyong agentic system ay isang mahusay na paraan para mabawasan ang dami ng magkakatulad na kahilingan. Maaari ka ring magpatupad ng daloy para matukoy kung gaano kapareho ang isang kahilingan sa mga naka-cache mong kahilingan gamit ang mas batayang mga modelo ng AI. Malaki ang maitutulong ng estratehiyang ito para mabawasan ang mga gastos sa mga madalas itanong o karaniwang workflow.

## Tingnan natin kung paano ito gumagana sa aktuwal

Para patakbuhin ang [notebook ng pagsusuri sa Foundry](./code_samples/10-python-agent-framework.ipynb), kumpletuhin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup). Parehong deployment ng modelo ang ginagamit ng evaluator nito at hindi ito nangangailangan ng panlabas na serbisyo ng telemetry.

Sa [halimbawang notebook sa seksiyong ito](./code_samples/10-expense_claim-demo.ipynb), makakakita tayo ng mga halimbawa kung paano natin magagamit ang mga tool sa observability upang subaybayan at suriin ang ating agent.


### May iba ka pa bang tanong tungkol sa mga AI Agent sa Produksyon?

Sumali sa [Discord ng Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Handa na bang ilabas?

Alam mo na ngayon kung paano obserbahan ang isang agent gamit ang mga trace, span, at metric, at kung paano ito suriin offline at online. Pagpapatuloy ng mga ideyang ito ang mga susunod na aralin, kabilang ang Aralin 16 tungkol sa pag-deploy nang maramihan. Para sa hiwalay at kumpletong kursong pinagsasama-sama ang mga kasanayan sa produksyon sa iisang agent, tingnan ang:

**[Pagbuo ng mga AI Agent mula Simula hanggang Produksyon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dinisenyo upang sundan nang sunod-sunod, gamit ang iisang halimbawa: isang **agent para sa onboarding ng developer**. Dadalhin nito ang agent na iyon sa buong siklo ng buhay nito:

- **Pagdidisenyo**, at pagkatapos ay **pagbuo** gamit ang Microsoft Agent Framework.
- **Pagsusuri** sa Microsoft Foundry, gamit ang mga ideya tungkol sa offline at online na pagsusuri mula sa araling ito.
- **Pag-deploy** bilang naka-host na agent at paghahanda rito para sa produksyon: pamamahala, memorya, toolbox gamit ang MCP, at A2A.

Ipinapakilala ng kursong ito ang mga konsepto sa produksyon sa iba’t ibang aralin, samantalang pinagsasama-sama ng Zero To Production ang mga ito sa isang kumpletong paglalakbay gamit ang iisang agent.

## Nakaraang Aralin

[Disenyo ng Pattern ng Metacognition](../09-metacognition/README.md)

## Susunod na Aralin

[Mga Agentic Protocol](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->