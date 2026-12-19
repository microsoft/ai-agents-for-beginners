# Mga AI Agent sa Produksyon: Pagmamasid at Pagsusuri

[![Mga AI Agent sa Produksyon](../../../translated_images/tl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Habang lumilipat ang mga AI agent mula sa mga eksperimental na prototype tungo sa mga totoong aplikasyon, nagiging mahalaga ang kakayahang maunawaan ang kanilang gawi, subaybayan ang kanilang performance, at sistematikong suriin ang kanilang mga output.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano/unawain ang:
- Mga pangunahing konsepto ng pagmamasid at pagsusuri sa mga agent
- Mga pamamaraan para pahusayin ang performance, gastos, at pagiging epektibo ng mga agent
- Kung ano at paano sistematikong susuriin ang iyong mga AI agent
- Paano kokontrolin ang mga gastos kapag inililipat sa produksyon ang mga AI agent
- Paano magdagdag ng instrumentation sa mga agent na ginawa gamit ang Microsoft Agent Framework

Layunin nitong bigyan ka ng kaalamang kailangan para gawing malinaw, napapamahalaan, at maaasahang mga sistema ang iyong mga agent na tila “black box.”

_**Paalala:** Mahalagang mag-deploy ng mga AI Agent na ligtas at mapagkakatiwalaan. Tingnan din ang araling [Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md) na._

## Mga Trace at Span

Karaniwang kinakatawan ng mga tool sa pagmamasid gaya ng [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) ang mga pagpapatakbo ng agent bilang mga trace at span.

- **Ang trace** ay kumakatawan sa isang buong gawain ng agent mula simula hanggang katapusan (gaya ng pagsagot sa tanong ng user).
- **Ang mga span** ay mga indibidwal na hakbang sa loob ng trace (gaya ng pagtawag sa isang language model o pagkuha ng datos).

![Puno ng trace sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Kung walang pagmamasid, maaaring magmukhang “black box” ang isang AI agent—hindi nakikita ang panloob nitong estado at pangangatwiran, kaya mahirap tukuyin ang mga problema o pahusayin ang performance. Sa pagmamasid, nagiging “glass box” ang mga agent at nagiging malinaw ang kanilang paggana, na mahalaga sa pagbuo ng tiwala at pagtiyak na gumagana sila ayon sa nilalayon. 

## Bakit Mahalaga ang Pagmamasid sa mga Kapaligirang Pangproduksyon

Nagdudulot ng bagong hanay ng mga hamon at kinakailangan ang paglilipat ng mga AI agent sa mga kapaligirang pangproduksyon. Hindi na lamang “magandang mayroon” ang pagmamasid; isa na itong mahalagang kakayahan:

*   **Pag-debug at Pagsusuri sa Ugat ng Problema**: Kapag pumalya ang isang agent o nakagawa ito ng hindi inaasahang output, nagbibigay ang mga tool sa pagmamasid ng mga trace na kailangan upang matukoy ang pinagmulan ng error. Lalo itong mahalaga sa mga kumplikadong agent na maaaring gumamit ng maraming tawag sa LLM, interaksiyon sa mga tool, at kondisyunal na lohika.
*   **Pamamahala sa Latency at Gastos**: Madalas umasa ang mga AI agent sa mga LLM at iba pang panlabas na API na sinisingil kada token o kada tawag. Nagbibigay-daan ang pagmamasid sa tumpak na pagsubaybay sa mga tawag na ito, na tumutulong tukuyin ang mga operasyong napakabagal o magastos. Dahil dito, maaaring i-optimize ng mga team ang mga prompt, pumili ng mas episyenteng mga modelo, o muling magdisenyo ng mga workflow upang mapamahalaan ang mga gastos sa pagpapatakbo at matiyak ang magandang karanasan ng user.
*   **Tiwala, Kaligtasan, at Pagsunod sa mga Alituntunin**: Sa maraming aplikasyon, mahalagang matiyak na ligtas at etikal kumilos ang mga agent. Nagbibigay ang pagmamasid ng talaan para sa pag-audit ng mga kilos at desisyon ng agent. Magagamit ito upang matukoy at mabawasan ang mga isyu gaya ng prompt injection, pagbuo ng mapaminsalang nilalaman, o maling paghawak sa impormasyong nagbibigay ng personal na pagkakakilanlan (PII). Halimbawa, maaari mong suriin ang mga trace upang maunawaan kung bakit nagbigay ng partikular na sagot ang isang agent o gumamit ito ng partikular na tool.
*   **Mga Siklo ng Patuloy na Pagpapahusay**: Ang datos mula sa pagmamasid ang pundasyon ng paulit-ulit na proseso ng pagbuo. Sa pagsubaybay sa performance ng mga agent sa totoong mundo, matutukoy ng mga team ang mga bahaging dapat pagbutihin, makakalap ng datos para sa fine-tuning ng mga modelo, at mapapatunayan ang epekto ng mga pagbabago. Lumilikha ito ng siklo ng feedback kung saan ginagamit ang mga kaalamang mula sa produksyon at online na pagsusuri upang gabayan ang offline na eksperimento at pagpipino, na nagreresulta sa unti-unting pagbuti ng performance ng agent.

## Mga Pangunahing Sukatan na Dapat Subaybayan

Upang masubaybayan at maunawaan ang gawi ng agent, dapat subaybayan ang iba’t ibang sukatan at signal. Maaaring mag-iba ang mga partikular na sukatan batay sa layunin ng agent, ngunit may ilang palaging mahalaga.

Narito ang ilan sa mga pinakakaraniwang sukatan na sinusubaybayan ng mga tool sa pagmamasid:

**Latency:** Gaano kabilis sumagot ang agent? Nakaaapekto nang negatibo sa karanasan ng user ang mahabang paghihintay. Dapat mong sukatin ang latency ng mga gawain at indibidwal na hakbang sa pamamagitan ng pagsubaybay sa mga pagpapatakbo ng agent. Halimbawa, maaaring pabilisin ang isang agent na tumatagal ng 20 segundo sa lahat ng tawag sa modelo sa pamamagitan ng paggamit ng mas mabilis na modelo o sabayang pagpapatakbo ng mga tawag sa modelo.

**Mga Gastos:** Magkano ang gastos sa bawat pagpapatakbo ng agent? Umaasa ang mga AI agent sa mga tawag sa LLM na sinisingil kada token, o sa mga panlabas na API. Mabilis na mapapataas ng madalas na paggamit ng tool o maraming prompt ang mga gastos. Halimbawa, kung limang beses tumawag ang isang agent sa LLM para sa kaunting pagbuti lamang ng kalidad, dapat mong tasahin kung sulit ang gastos o kung mababawasan mo ang bilang ng mga tawag o makagagamit ng mas murang modelo. Makakatulong din ang real-time na pagsubaybay na matukoy ang mga hindi inaasahang pagtaas (hal., mga bug na nagdudulot ng labis na pag-uulit ng API).

**Mga Error sa Kahilingan:** Ilang kahilingan ang hindi nagawa ng agent? Maaaring kabilang dito ang mga error sa API o mga bigong pagtawag sa tool. Upang mapatatag ang iyong agent laban sa mga ito sa produksyon, maaari kang magtakda ng mga fallback o muling pagsubok. Hal., kung hindi gumagana ang provider A ng LLM, lilipat ka sa provider B ng LLM bilang pamalit.

**Feedback ng User:** Nagbibigay ng mahahalagang kaalaman ang direktang pagsusuri ng mga user. Maaaring kabilang dito ang mga tahasang rating (👍thumbs-up/👎down, ⭐1-5 stars) o mga komento sa teksto. Dapat kang magbigay-pansin sa tuloy-tuloy na negatibong feedback dahil palatandaan ito na hindi gumagana ayon sa inaasahan ang agent. 

**Di-tuwirang Feedback ng User:** Nagbibigay ng di-tuwirang feedback ang mga kilos ng user kahit walang tahasang rating. Maaaring kabilang dito ang agarang pagbabago ng pagkakatanong, paulit-ulit na mga tanong, o pag-click sa button na muling sumubok. Hal., kung mapansin mong paulit-ulit na itinatanong ng mga user ang parehong tanong, palatandaan ito na hindi gumagana ayon sa inaasahan ang agent.

**Katumpakan:** Gaano kadalas gumagawa ang agent ng tama o kanais-nais na mga output? Nag-iiba ang mga depinisyon ng katumpakan (hal., kawastuhan sa paglutas ng problema, katumpakan sa pagkuha ng impormasyon, kasiyahan ng user). Ang unang hakbang ay tukuyin kung ano ang maituturing na tagumpay para sa iyong agent. Masusubaybayan mo ang katumpakan sa pamamagitan ng mga awtomatikong pagsusuri, marka ng pagsusuri, o label ng pagkumpleto ng gawain. Halimbawa, lagyan ng markang “nagtagumpay” o “nabigo” ang mga trace. 

**Mga Sukatan ng Awtomatikong Pagsusuri:** Maaari ka ring mag-set up ng mga awtomatikong pagsusuri. Halimbawa, maaari kang gumamit ng LLM upang bigyan ng marka ang output ng agent, gaya ng kung kapaki-pakinabang, tumpak, o hindi ito. Mayroon ding ilang open-source na library na tumutulong magbigay ng marka sa iba’t ibang aspekto ng agent. Hal. [RAGAS](https://docs.ragas.io/) para sa mga RAG agent, o [LLM Guard](https://github.com/protectai/llm-guard) upang matukoy ang mapaminsalang pananalita o prompt injection. 

Sa praktika, pinakamalawak ang nasasaklaw kapag pinagsama ang mga sukatan na ito para masukat ang kalagayan ng isang AI agent. Sa kabanatang ito [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb), ipapakita namin kung paano gumagana ang mga sukatan na ito sa mga totoong halimbawa, pero pag-aaralan muna natin kung ano ang karaniwang workflow ng pagsusuri.

## Lagyan ng Instrumentation ang Iyong Agent

Para makakalap ng datos ng tracing, kailangan mong lagyan ng instrumentation ang iyong code. Layunin nitong maglabas ang code ng agent ng mga trace at sukatan na maaaring makuha, iproseso, at mailarawan ng isang platform sa pagmamasid.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) ang naging pamantayan ng industriya para sa pagmamasid sa LLM. Nagbibigay ito ng hanay ng mga API, SDK, at tool para bumuo, mangolekta, at mag-export ng datos ng telemetry. 

Maraming library para sa instrumentation ang bumabalot sa mga kasalukuyang framework ng agent at nagpapadali sa pag-export ng mga OpenTelemetry span papunta sa isang tool sa pagmamasid. May likas na integrasyon sa OpenTelemetry ang Microsoft Agent Framework. Narito ang halimbawa ng paglalagay ng instrumentation sa isang MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ang [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb) sa kabanatang ito ay magpapakita kung paano lalagyan ng instrumentation ang iyong MAF agent.

**Manu-manong Paglikha ng Span:** Bagama’t nagbibigay ng mahusay na panimulang batayan ang mga library para sa instrumentation, madalas na kailangan ng mas detalyado o iniangkop na impormasyon. Maaari kang manu-manong gumawa ng mga span upang magdagdag ng iniangkop na lohika ng aplikasyon. Higit sa lahat, maaari nilang pagyamanin ang mga awtomatiko o manu-manong ginawang span sa pamamagitan ng mga iniangkop na attribute (na tinatawag ding mga tag o metadata). Maaaring kabilang sa mga attribute na ito ang datos na partikular sa negosyo, mga pansamantalang kalkulasyon, o anumang kontekstong maaaring makatulong sa pag-debug o pagsusuri, gaya ng `user_id`, `session_id`, o `model_version`.

Halimbawa ng manu-manong paggawa ng mga trace at span gamit ang [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Pagsusuri sa Agent

Nagbibigay sa atin ng mga sukatan ang pagmamasid, ngunit ang pagsusuri ay proseso ng pag-aanalisa sa datos na iyon (at pagsasagawa ng mga pagsubok) upang malaman kung gaano kahusay gumagana ang isang AI agent at kung paano ito mapahuhusay. Sa madaling salita, kapag mayroon ka na ng mga trace at sukatan, paano mo gagamitin ang mga ito upang hatulan ang agent at magpasya? 

Mahalaga ang regular na pagsusuri dahil madalas na hindi deterministiko ang mga AI agent at maaari silang magbago (dahil sa mga update o paglihis ng gawi ng modelo) —kung walang pagsusuri, hindi mo malalaman kung mahusay nga bang ginagawa ng iyong “matalinong agent” ang trabaho nito o kung bumaba ang performance nito.

May dalawang kategorya ng pagsusuri para sa mga AI agent: **online na pagsusuri** at **offline na pagsusuri**. Parehong kapaki-pakinabang ang mga ito at nagtutulungan. Karaniwan kaming nagsisimula sa offline na pagsusuri, dahil ito ang pinakamababang kailangang hakbang bago mag-deploy ng anumang agent.

### Offline na Pagsusuri

![Mga item ng dataset sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Kabilang dito ang pagsusuri sa agent sa isang kontroladong kapaligiran, karaniwang gamit ang mga pansubok na dataset sa halip na mga tanong ng totoong user. Gumagamit ka ng mga piniling dataset kung saan alam mo ang inaasahang output o tamang gawi, at pagkatapos ay pinatatakbo mo roon ang iyong agent. 

Halimbawa, kung gumawa ka ng agent para sa mga suliraning matematikal na nasa anyong tanong, maaaring mayroon kang [pansubok na dataset](https://huggingface.co/datasets/openai/gsm8k) na may 100 suliraning alam ang mga sagot. Madalas isinasagawa ang offline na pagsusuri habang nagde-develop (at maaari itong maging bahagi ng mga pipeline ng CI/CD) upang suriin ang mga pagpapabuti o maiwasan ang pag-urong ng performance. Ang pakinabang nito ay **nauulit ito at nakakakuha ka ng malinaw na mga sukatan ng katumpakan dahil alam mo ang tamang sagot**. Maaari ka ring magsimulate ng mga tanong ng user at sukatin ang mga sagot ng agent kumpara sa mga huwarang sagot, o gumamit ng mga awtomatikong sukatan gaya ng inilarawan sa itaas. 

Ang pangunahing hamon sa offline na pagsusuri ay tiyaking komprehensibo at nananatiling napapanahon ang iyong pansubok na dataset—maaaring mahusay ang performance ng agent sa isang nakapirming hanay ng pagsubok ngunit makaharap ito ng ibang-ibang mga tanong sa produksyon. Kaya dapat mong panatilihing napapanahon ang mga pansubok na hanay gamit ang mga bagong edge case at halimbawang sumasalamin sa mga sitwasyon sa totoong mundo. Kapaki-pakinabang ang pagsasama ng maliliit na “smoke test” na kaso at mas malalaking hanay ng pagsusuri: maliliit na hanay para sa mabilisang pagsuri, at malalaki para sa mas malawak na sukatan ng performance.

### Online na Pagsusuri 

![Pangkalahatang-ideya ng mga sukatan ng pagmamasid](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tumutukoy ito sa pagsusuri sa agent sa isang aktuwal na kapaligiran sa totoong mundo, ibig sabihin, habang ginagamit ito sa produksyon. Kabilang sa online na pagsusuri ang pagsubaybay sa performance ng agent sa mga totoong interaksiyon ng user at patuloy na pag-aanalisa sa mga resulta. 

Halimbawa, maaari mong subaybayan ang mga rate ng tagumpay, marka ng kasiyahan ng user, o iba pang sukatan sa aktuwal na trapiko. Ang bentahe ng online na pagsusuri ay **natutukoy nito ang mga bagay na maaaring hindi mo mahulaan sa isang kapaligirang panglaboratoryo** —maaari mong obserbahan ang paglihis ng modelo sa paglipas ng panahon (kung bumababa ang bisa ng agent habang nagbabago ang mga pattern ng input) at matukoy ang mga hindi inaasahang tanong o sitwasyong wala sa iyong pansubok na datos. Nagbibigay ito ng tunay na larawan kung paano kumikilos ang agent sa totoong mundo. 

Madalas na kabilang sa online na pagsusuri ang pangangalap ng di-tuwiran at tahasang feedback ng user, gaya ng tinalakay, at posibleng pagsasagawa ng mga shadow test o A/B test (kung saan sabay na pinatatakbo ang bagong bersyon ng agent upang ihambing ito sa luma). Ang hamon ay maaaring mahirap makakuha ng maaasahang mga label o marka para sa mga aktuwal na interaksiyon—maaaring umasa ka sa feedback ng user o sa mga sukatan sa mga susunod na hakbang (gaya ng kung na-click ng user ang resulta). 

### Pagsasama sa Dalawa

Hindi nagkakabukod ang online at offline na pagsusuri; lubos silang nagtutulungan. Maaaring gamitin ang mga kaalamang mula sa online na pagsubaybay (hal., mga bagong uri ng tanong ng user na hindi mahusay masagot ng agent) upang dagdagan at pahusayin ang mga offline na pansubok na dataset. Sa kabilang banda, mas may kumpiyansang mailalagay sa produksyon at masusubaybayan online ang mga agent na mahusay sa mga offline na pagsubok. 

Sa katunayan, maraming team ang gumagamit ng ganitong siklo: 

_magsuri offline -> mag-deploy -> sumubaybay online -> mangalap ng mga bagong kaso ng pagkabigo -> idagdag sa offline na dataset -> pahusayin ang agent -> ulitin_.

## Mga Karaniwang Isyu

Habang nagde-deploy ka ng mga AI agent sa produksyon, maaari kang makaranas ng iba’t ibang hamon. Narito ang ilang karaniwang isyu at mga posibleng solusyon:

| **Isyu**    | **Posibleng Solusyon**   |
| ------------- | ------------------ |
| Hindi palagian ang pagsasagawa ng mga gawain ng AI Agent | - Pinuhin ang prompt na ibinigay sa AI Agent; linawin ang mga layunin.<br>- Tukuyin kung makatutulong ang paghahati ng mga gawain sa mas maliliit na gawain at pagpapagawa ng mga ito sa maraming agent. |
| Paulit-ulit na umiikot ang AI Agent  | - Tiyaking malinaw ang mga tuntunin at kundisyon ng pagtatapos upang malaman ng Agent kung kailan ihihinto ang proseso.<br>- Para sa mga kumplikadong gawaing nangangailangan ng pangangatwiran at pagpaplano, gumamit ng mas malaking modelong espesyalisado sa mga gawaing pangangatwiran. |
| Hindi mahusay ang mga pagtawag ng tool ng AI Agent   | - Subukan at patunayan ang output ng tool sa labas ng sistema ng agent.<br>- Pinuhin ang mga tinukoy na parameter, prompt, at pangalan ng mga tool.  |
| Hindi palagian ang performance ng sistemang multi-agent | - Pinuhin ang mga prompt na ibinigay sa bawat agent upang matiyak na tiyak at naiiba ang mga ito sa isa’t isa.<br>- Bumuo ng herarkikong sistema gamit ang isang agent na “routing” o controller upang matukoy kung aling agent ang angkop. |

Mas epektibong matutukoy ang marami sa mga isyung ito kapag may pagmamasid. Tinutulungan ng mga trace at sukatan na tinalakay natin kanina na matukoy nang eksakto kung saang bahagi ng workflow ng agent nagkakaroon ng problema, kaya mas episyente ang pag-debug at pag-optimize.

## Pamamahala sa mga Gastos

Narito ang ilang estratehiya para mapamahalaan ang mga gastos sa pag-deploy ng mga AI agent sa produksyon:

**Paggamit ng Mas Maliliit na Modelo:** Maliliit na Language Model (SLM) mahusay na gumagana sa ilang partikular na gamit ng mga agent at makababawas nang malaki sa gastos. Gaya ng nabanggit kanina, ang pagbuo ng sistema ng pagsusuri upang matukoy at maikumpara ang performance ng mga ito sa mas malalaking modelo ang pinakamahusay na paraan para malaman kung gaano kahusay gagana ang isang SLM para sa iyong gamit. Pag-isipang gumamit ng mga SLM para sa mas simpleng gawain tulad ng pag-uuri ng intensyon o pagkuha ng mga parameter, habang inilalaan naman ang mas malalaking modelo para sa masalimuot na pangangatwiran.

**Paggamit ng Modelong Tagapag-ruta:** Ang isang kahalintulad na estratehiya ay ang paggamit ng iba’t ibang modelo at laki. Maaari kang gumamit ng LLM/SLM o walang-server na function para iruta ang mga kahilingan batay sa pagiging masalimuot ng mga ito sa mga modelong pinakaangkop. Makakatulong din ito na mabawasan ang gastos habang tinitiyak ang performance sa mga tamang gawain. Halimbawa, iruta ang mga simpleng query sa mas maliliit at mas mabilis na modelo, at gumamit lamang ng mamahaling malalaking modelo para sa mga gawaing nangangailangan ng masalimuot na pangangatwiran.

**Pag-cache ng mga Tugon:** Ang pagtukoy sa mga karaniwang kahilingan at gawain at pagbibigay ng mga tugon bago pa dumaan ang mga ito sa sistema ng iyong agent ay isang mainam na paraan para mabawasan ang dami ng magkakatulad na kahilingan. Maaari ka ring magpatupad ng daloy na tutukoy kung gaano kapareho ang isang kahilingan sa mga naka-cache na kahilingan mo gamit ang mas payak na mga modelo ng AI. Malaki ang maitutulong ng estratehiyang ito sa pagbawas ng gastos para sa mga madalas itanong o karaniwang workflow.

## Tingnan natin kung paano ito gumagana sa praktika

Para patakbuhin ang [notebook ng pagsusuri sa Foundry](./code_samples/10-python-agent-framework.ipynb), kumpletuhin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup). Parehong deployment ng modelo ang ginagamit ng tagasuri nito at hindi ito nangangailangan ng panlabas na serbisyo ng telemetry.

Sa [halimbawang notebook sa seksiyong ito](./code_samples/10-expense_claim-demo.ipynb), makakakita tayo ng mga halimbawa kung paano natin magagamit ang mga tool sa observability para subaybayan at suriin ang ating agent.


### May Iba Ka Pa Bang Tanong Tungkol sa mga AI Agent sa Production?

Sumali sa [Discord ng Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Handa ka na bang mag-deploy?

Alam mo na ngayon kung paano obserbahan ang isang agent gamit ang mga trace, span, at metric, at kung paano ito suriin nang offline at online. Pagpapatuloy ng mga susunod na aralin ang mga ideyang ito, kabilang ang Aralin 16 tungkol sa pag-deploy sa malawakang saklaw. Para sa hiwalay na kursong mula simula hanggang dulo na pinagsasama-sama ang mga kasanayan sa production sa iisang agent, tingnan ang:

**[Pagbuo ng mga AI Agent mula Simula Hanggang Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** ay idinisenyo upang sundan nang sunod-sunod gamit ang iisang halimbawa: isang **Developer Onboarding agent**. Dadalhin nito ang agent na iyon sa buong lifecycle:

- **Pagdidisenyo**, pagkatapos ay **pagbuo** gamit ang Microsoft Agent Framework.
- **Pagsusuri** sa Microsoft Foundry, gamit ang mga ideya sa offline at online na pagsusuri mula sa araling ito.
- **Pag-deploy** bilang naka-host na agent at paghahanda nito para sa production: pamamahala, memorya, toolbox gamit ang MCP, at A2A.

Ipinapakilala ng kursong ito ang mga konsepto ng production sa iba’t ibang aralin, samantalang pinagsasama-sama naman ng Zero To Production ang mga ito sa isang paglalakbay mula simula hanggang dulo gamit ang iisang agent.

## Nakaraang Aralin

[Pattern ng Disenyo ng Metacognition](../09-metacognition/README.md)

## Susunod na Aralin

[Mga Agentic Protocol](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->