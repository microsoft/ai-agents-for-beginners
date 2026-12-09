# Mga AI Agent sa Produksyon: Pagmamasid at Pagsusuri

[![Mga AI Agent sa Produksyon](../../../translated_images/tl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Habang lumilipat ang mga AI agent mula sa mga eksperimental na prototype tungo sa mga aplikasyon sa totoong mundo, nagiging mahalaga ang kakayahang unawain ang kanilang pag-uugali, subaybayan ang kanilang performance, at sistematikong suriin ang kanilang mga output.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman/mo mauunawaan mo ang:
- Mga pangunahing konsepto ng pagmamasid at pagsusuri sa agent
- Mga teknik sa pagpapahusay ng performance, gastos, at pagiging epektibo ng mga agent
- Kung ano at paano sistematikong susuriin ang iyong mga AI agent
- Paano kontrolin ang mga gastos kapag nagde-deploy ng mga AI agent sa produksyon
- Paano lagyan ng instrumentation ang mga agent na binuo gamit ang Microsoft Agent Framework

Layunin nitong bigyan ka ng kaalaman para gawing mga sistemang transparent, napapamahalaan, at maaasahan ang iyong mga agent na "black box."

_**Tandaan:** Mahalagang mag-deploy ng mga AI Agent na ligtas at mapagkakatiwalaan. Tingnan din ang araling [Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md)._

## Mga Trace at Span

Karaniwang kinakatawan ng mga tool sa pagmamasid gaya ng [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) ang mga pagtakbo ng agent bilang mga trace at span.

- Ang **Trace** ay kumakatawan sa kumpletong gawain ng isang agent mula simula hanggang katapusan (gaya ng pag-asikaso sa query ng user).
- Ang mga **Span** ay mga indibidwal na hakbang sa loob ng trace (gaya ng pagtawag sa isang language model o pagkuha ng data).

![Punongkahoy ng trace sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Kung walang pagmamasid, maaaring magmukhang "black box" ang isang AI agent—malabo ang panloob na estado at pangangatwiran nito, kaya mahirap tukuyin ang mga isyu o i-optimize ang performance. Sa pagmamasid, nagiging "glass box" ang mga agent, na nagbibigay ng transparency na mahalaga sa pagbuo ng tiwala at pagtiyak na gumagana ang mga ito ayon sa nilalayon. 

## Bakit Mahalaga ang Pagmamasid sa mga Kapaligiran ng Produksyon

Nagdudulot ang paglipat ng mga AI agent sa mga kapaligiran ng produksyon ng bagong hanay ng mga hamon at kinakailangan. Hindi na lamang "magandang mayroon" ang pagmamasid kundi isang kritikal na kakayahan:

*   **Pag-debug at Pagsusuri sa Pinagmulan ng Problema**: Kapag pumalya ang isang agent o naglabas ito ng hindi inaasahang output, nagbibigay ang mga tool sa pagmamasid ng mga trace na kailangan upang matukoy ang pinagmulan ng error. Lalo itong mahalaga sa mga kumplikadong agent na maaaring may maraming tawag sa LLM, interaksiyon sa mga tool, at kondisyunal na lohika.
*   **Pamamahala sa Latency at Gastos**: Madalas umasa ang mga AI agent sa mga LLM at iba pang panlabas na API na sinisingil kada token o kada tawag. Nagbibigay-daan ang pagmamasid sa tumpak na pagsubaybay sa mga tawag na ito, na tumutulong sa pagtukoy sa mga operasyong napakabagal o napakamahal. Dahil dito, maaaring i-optimize ng mga team ang mga prompt, pumili ng mas episyenteng mga modelo, o muling magdisenyo ng mga workflow upang pamahalaan ang mga gastos sa pagpapatakbo at matiyak ang magandang karanasan ng user.
*   **Tiwala, Kaligtasan, at Pagsunod**: Sa maraming aplikasyon, mahalagang matiyak na ligtas at etikal ang pag-uugali ng mga agent. Nagbibigay ang pagmamasid ng talaan ng mga pagkilos at desisyon ng agent para sa pag-audit. Magagamit ito upang matukoy at mapigilan ang mga isyung gaya ng prompt injection, pagbuo ng mapaminsalang content, o maling pangangasiwa sa personal na impormasyong makapagpapakilala sa isang tao (PII). Halimbawa, maaari mong suriin ang mga trace upang maunawaan kung bakit nagbigay ng partikular na tugon o gumamit ng partikular na tool ang isang agent.
*   **Mga Siklo ng Tuloy-tuloy na Pagpapahusay**: Ang data mula sa pagmamasid ang pundasyon ng isang paulit-ulit na proseso ng pagbuo. Sa pamamagitan ng pagsubaybay sa performance ng mga agent sa totoong mundo, matutukoy ng mga team ang mga bahaging dapat pagbutihin, makakalap ng data para sa fine-tuning ng mga modelo, at mapapatunayan ang epekto ng mga pagbabago. Lumilikha ito ng feedback loop kung saan nagbibigay-alam ang mga insight mula sa online na pagsusuri sa produksyon sa offline na pag-eeksperimento at pagpino, na nagreresulta sa unti-unting pagbuti ng performance ng agent.

## Mga Pangunahing Sukatan na Dapat Subaybayan

Upang masubaybayan at maunawaan ang pag-uugali ng agent, dapat subaybayan ang iba’t ibang sukatan at signal. Bagama't maaaring mag-iba ang mga partikular na sukatan batay sa layunin ng agent, may ilang sukatan na mahalaga sa lahat.

Narito ang ilan sa mga pinakakaraniwang sukatan na sinusubaybayan ng mga tool sa pagmamasid:

**Latency:** Gaano kabilis tumutugon ang agent? Negatibong nakaaapekto sa karanasan ng user ang mahabang paghihintay. Dapat mong sukatin ang latency ng mga gawain at indibidwal na hakbang sa pamamagitan ng pagsubaybay sa mga pagtakbo ng agent. Halimbawa, maaaring pabilisin ang isang agent na tumatagal ng 20 segundo sa lahat ng tawag sa modelo sa pamamagitan ng paggamit ng mas mabilis na modelo o pagpapatakbo ng mga tawag sa modelo nang sabay-sabay.

**Mga Gastos:** Magkano ang gastos sa bawat pagtakbo ng agent? Umaasa ang mga AI agent sa mga tawag sa LLM na sinisingil kada token o sa mga panlabas na API. Mabilis na mapapataas ng madalas na paggamit ng tool o maraming prompt ang mga gastos. Halimbawa, kung limang beses tumatawag ang isang agent sa LLM para sa bahagyang pagbuti ng kalidad, dapat mong tasahin kung makatwiran ang gastos o kung maaari mong bawasan ang bilang ng mga tawag o gumamit ng mas murang modelo. Makakatulong din ang real-time na pagsubaybay sa pagtukoy ng mga hindi inaasahang biglang pagtaas (hal., mga bug na nagdudulot ng labis-labis na pag-uulit ng mga API call).

**Mga Error sa Kahilingan:** Ilang kahilingan ang hindi nagawang tuparin ng agent? Maaaring kabilang dito ang mga error sa API o mga pumalyang tawag sa tool. Para mas maging matatag ang iyong agent laban sa mga ito sa produksyon, maaari kang magtakda ng mga fallback o muling pagsubok. Halimbawa, kung hindi gumagana ang provider A ng LLM, lilipat ka sa provider B ng LLM bilang reserba.

**Feedback ng User:** Nagbibigay ng mahahalagang insight ang pagpapatupad ng direktang pagsusuri ng user. Maaaring kabilang dito ang mga tahasang rating (👍thumbs-up/👎down, ⭐1-5 bituin) o mga nakasulat na komento. Dapat kang mabigyan ng babala ng tuloy-tuloy na negatibong feedback dahil palatandaan ito na hindi gumagana ang agent ayon sa inaasahan. 

**Di-tuwirang Feedback ng User:** Nagbibigay ng di-tuwirang feedback ang mga kilos ng user kahit walang tahasang rating. Maaaring kabilang dito ang agarang pagbabago ng pagkakabuo ng tanong, paulit-ulit na query o pag-click sa button na muling sumubok. Halimbawa, kung mapansin mong paulit-ulit na itinatanong ng mga user ang parehong tanong, palatandaan ito na hindi gumagana ang agent ayon sa inaasahan.

**Katumpakan:** Gaano kadalas gumagawa ang agent ng tama o kanais-nais na mga output? Nag-iiba ang mga depinisyon ng katumpakan (hal., kawastuhan sa paglutas ng problema, katumpakan sa pagkuha ng impormasyon, kasiyahan ng user). Ang unang hakbang ay tukuyin kung ano ang maituturing na tagumpay para sa iyong agent. Maaari mong subaybayan ang katumpakan sa pamamagitan ng mga awtomatikong pagsusuri, mga marka ng pagsusuri, o mga label ng pagkumpleto ng gawain. Halimbawa, markahan ang mga trace bilang "nagtagumpay" o "pumalya". 

**Mga Sukatan ng Awtomatikong Pagsusuri:** Maaari ka ring mag-set up ng mga awtomatikong pagsusuri. Halimbawa, maaari kang gumamit ng LLM upang markahan ang output ng agent, gaya ng kung nakatutulong, tumpak, o hindi ito. Mayroon ding ilang open source na library na tumutulong sa pagmamarka ng iba’t ibang aspekto ng agent. Halimbawa, ang [RAGAS](https://docs.ragas.io/) para sa mga RAG agent o ang [LLM Guard](https://github.com/protectai/llm-guard) upang matukoy ang mapaminsalang pananalita o prompt injection. 

Sa praktika, nagbibigay ang pagsasama-sama ng mga sukatan na ito ng pinakamahusay na saklaw sa kalagayan ng isang AI agent. Sa [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb) sa kabanatang ito, ipapakita namin sa iyo kung ano ang hitsura ng mga sukatan na ito sa mga totoong halimbawa, pero aalamin muna natin ang karaniwang daloy ng pagsusuri.

## Lagyan ng Instrumentation ang Iyong Agent

Para makakalap ng data ng tracing, kakailanganin mong lagyan ng instrumentation ang iyong code. Layunin nitong lagyan ng instrumentation ang code ng agent upang makapaglabas ito ng mga trace at sukatan na makukuha, mapoproseso, at mailalarawan ng isang plataporma ng pagmamasid.

**OpenTelemetry (OTel):** Naging pamantayan sa industriya para sa pagmamasid sa LLM ang [OpenTelemetry](https://opentelemetry.io/). Nagbibigay ito ng hanay ng mga API, SDK, at tool para sa pagbuo, pagkolekta, at pag-export ng data ng telemetry. 

Maraming library para sa instrumentation ang bumabalot sa mga umiiral na framework ng agent at nagpapadali sa pag-export ng mga span ng OpenTelemetry papunta sa isang tool sa pagmamasid. May native na integrasyon sa OpenTelemetry ang Microsoft Agent Framework. Nasa ibaba ang halimbawa ng paglalagay ng instrumentation sa isang MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ipapakita ng [halimbawang notebook](./code_samples/10-expense_claim-demo.ipynb) sa kabanatang ito kung paano lagyan ng instrumentation ang iyong MAF agent.

**Manu-manong Paglikha ng Span:** Bagama't nagbibigay ng magandang panimulang batayan ang mga library para sa instrumentation, madalas may mga pagkakataong kailangan ng mas detalyado o custom na impormasyon. Maaari kang manu-manong gumawa ng mga span upang magdagdag ng custom na lohika ng aplikasyon. Higit sa lahat, mapapayaman ng mga ito ang mga awtomatiko o manu-manong ginawang span gamit ang mga custom na attribute (na kilala rin bilang mga tag o metadata). Maaaring kabilang sa mga attribute na ito ang data na partikular sa negosyo, mga intermediate na pagkalkula, o anumang kontekstong maaaring makatulong sa pag-debug o pagsusuri, gaya ng `user_id`, `session_id`, o `model_version`.

Halimbawa ng manu-manong paggawa ng mga trace at span gamit ang [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Pagsusuri sa Agent

Nagbibigay sa atin ng mga sukatan ang pagmamasid, ngunit ang pagsusuri ang proseso ng pag-aanalisa sa data na iyon (at pagsasagawa ng mga pagsubok) upang matukoy kung gaano kahusay ang performance ng isang AI agent at kung paano ito mapahuhusay. Sa madaling salita, kapag mayroon ka na ng mga trace at sukatan, paano mo gagamitin ang mga ito upang hatulan ang agent at magpasya? 

Mahalaga ang regular na pagsusuri dahil madalas na hindi tiyak ang kilos ng mga AI agent at maaari silang magbago (dahil sa mga update o pagbabago sa pag-uugali ng modelo)—kung walang pagsusuri, hindi mo malalaman kung mahusay nga bang ginagawa ng iyong “matalinong agent” ang trabaho nito o kung bumaba ang performance nito.

May dalawang kategorya ng pagsusuri para sa mga AI agent: **online na pagsusuri** at **offline na pagsusuri**. Parehong mahalaga ang mga ito at pinupunan nila ang isa’t isa. Karaniwan kaming nagsisimula sa offline na pagsusuri dahil ito ang pinakamababang kinakailangang hakbang bago mag-deploy ng anumang agent.

### Offline na Pagsusuri

![Mga item ng dataset sa Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Kabilang dito ang pagsusuri sa agent sa isang kontroladong kapaligiran, karaniwang gamit ang mga dataset ng pagsubok sa halip na mga live na query ng user. Gumagamit ka ng mga piniling dataset kung saan alam mo kung ano ang inaasahang output o tamang pag-uugali, at pagkatapos ay pinatatakbo mo ang agent sa mga iyon. 

Halimbawa, kung bumuo ka ng agent para sa mga suliraning matematikal na inilalahad sa salita, maaari kang magkaroon ng [dataset ng pagsubok](https://huggingface.co/datasets/openai/gsm8k) na may 100 suliraning alam na ang mga sagot. Madalas isinasagawa ang offline na pagsusuri habang nagde-develop (at maaari itong maging bahagi ng mga pipeline ng CI/CD) upang tingnan ang mga pagpapahusay o maiwasan ang pagbabalik ng mga dati nang problema. Ang pakinabang nito ay **nauulit ito at makakakuha ka ng malinaw na mga sukatan ng katumpakan dahil mayroon kang ground truth**. Maaari mo ring gayahin ang mga query ng user at sukatin ang mga tugon ng agent batay sa mga huwarang sagot o gumamit ng mga awtomatikong sukatan gaya ng inilarawan sa itaas. 

Ang pangunahing hamon sa offline na pagsusuri ay tiyaking komprehensibo at nananatiling napapanahon ang iyong dataset ng pagsubok—maaaring mahusay ang performance ng agent sa isang nakapirming set ng pagsubok ngunit makatagpo ito ng ibang-ibang mga query sa produksyon. Kaya dapat mong panatilihing napapanahon ang mga set ng pagsubok gamit ang mga bagong edge case at halimbawang sumasalamin sa mga sitwasyon sa totoong mundo​. Kapaki-pakinabang ang pagsasama ng maliliit na kasong “smoke test” at mas malalaking set ng pagsusuri: maliliit na set para sa mabilisang pagsusuri at mas malalaking set para sa mas malawak na mga sukatan ng performance​.

### Online na Pagsusuri 

![Pangkalahatang-ideya ng mga sukatan ng pagmamasid](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tumutukoy ito sa pagsusuri sa agent sa isang live at totoong kapaligiran, ibig sabihin, habang aktuwal itong ginagamit sa produksyon. Kabilang sa online na pagsusuri ang pagsubaybay sa performance ng agent sa mga totoong interaksiyon ng user at patuloy na pagsusuri sa mga kinalabasan. 

Halimbawa, maaari mong subaybayan ang mga rate ng tagumpay, mga marka ng kasiyahan ng user, o iba pang sukatan sa live na trapiko. Ang pakinabang ng online na pagsusuri ay **nasasaklaw nito ang mga bagay na maaaring hindi mo inaasahan sa isang kapaligiran ng laboratoryo**—maaari mong obserbahan ang paglihis ng modelo sa paglipas ng panahon (kung bumababa ang bisa ng agent habang nagbabago ang mga padron ng input) at matukoy ang mga hindi inaasahang query o sitwasyong wala sa iyong data ng pagsubok​. Nagbibigay ito ng tunay na larawan ng pag-uugali ng agent sa aktuwal na paggamit. 

Madalas kabilang sa online na pagsusuri ang pagkolekta ng di-tuwiran at tahasang feedback ng user, gaya ng napag-usapan, at posibleng pagpapatakbo ng mga shadow test o A/B test (kung saan sabay na tumatakbo ang bagong bersyon ng agent upang ihambing ito sa luma). Ang hamon ay maaaring maging mahirap kumuha ng maaasahang mga label o marka para sa mga live na interaksiyon—maaaring umasa ka sa feedback ng user o sa mga sukatan sa susunod na yugto (gaya ng kung nag-click ba ang user sa resulta). 

### Pagsasama-sama ng dalawa

Hindi magkabilang panig na hindi maaaring pagsamahin ang online at offline na pagsusuri; lubos nilang pinupunan ang isa’t isa. Magagamit ang mga insight mula sa online na pagsubaybay (hal., mga bagong uri ng query ng user kung saan mahina ang performance ng agent) upang dagdagan at pahusayin ang mga offline na dataset ng pagsubok. Sa kabilang banda, mas may kumpiyansang maide-deploy at masusubaybayan online ang mga agent na mahusay ang performance sa mga offline na pagsubok. 

Sa katunayan, maraming team ang gumagamit ng ganitong siklo: 

_suriin offline -> i-deploy -> subaybayan online -> mangolekta ng mga bagong kaso ng pagkabigo -> idagdag sa offline na dataset -> pinuhin ang agent -> ulitin_.

## Mga Karaniwang Isyu

Habang nagde-deploy ka ng mga AI agent sa produksyon, maaari kang makaranas ng iba’t ibang hamon. Narito ang ilang karaniwang isyu at ang mga posibleng solusyon sa mga ito:

| **Isyu**    | **Posibleng Solusyon**   |
| ------------- | ------------------ |
| Hindi tuloy-tuloy ang pagsasagawa ng mga gawain ng AI Agent | - Pahusayin ang prompt na ibinigay sa AI Agent; linawin ang mga layunin.<br>- Tukuyin kung saan makatutulong ang paghahati-hati ng mga gawain sa mga subtask at pagpapagawa ng mga ito sa maraming agent. |
| Paulit-ulit na napupunta sa mga loop ang AI Agent  | - Tiyaking malinaw ang mga tuntunin at kundisyon sa pagtatapos upang malaman ng Agent kung kailan ihihinto ang proseso.<br>- Para sa mga kumplikadong gawaing nangangailangan ng pangangatwiran at pagpaplano, gumamit ng mas malaking modelong dalubhasa sa mga gawaing pangangatwiran. |
| Hindi mahusay ang performance ng mga tawag sa tool ng AI Agent   | - Subukan at patunayan ang output ng tool sa labas ng sistema ng agent.<br>- Pahusayin ang mga tinukoy na parameter, prompt, at pangalan ng mga tool.  |
| Hindi tuloy-tuloy ang performance ng sistemang Multi-Agent | - Pahusayin ang mga prompt na ibinigay sa bawat agent upang matiyak na tiyak ang mga ito at naiiba sa isa’t isa.<br>- Bumuo ng sistemang may herarkiya gamit ang isang agent na "nag-ruruta" o kumokontrol upang matukoy kung aling agent ang tama. |

Mas mabisang matutukoy ang marami sa mga isyung ito kapag may pagmamasid. Tinutulungan tayo ng mga trace at sukatan na tinalakay kanina na matukoy kung saang bahagi mismo ng workflow ng agent nagkakaroon ng mga problema, kaya mas episyente ang pag-debug at pag-optimize.

## Pamamahala sa mga Gastos

Narito ang ilang estratehiya sa pamamahala ng mga gastos sa pag-deploy ng mga AI agent sa produksyon:

**Paggamit ng Mas Maliliit na Modelo:** Mahusay ang performance ng Small Language Models (SLM) sa ilang partikular na agentic na gamit at malaki ang naitutulong ng mga ito sa pagbawas ng gastos. Gaya ng nabanggit kanina, ang pagbuo ng sistema ng pagsusuri para matukoy at maikumpara ang performance kumpara sa mas malalaking modelo ang pinakamahusay na paraan para malaman kung gaano kahusay ang performance ng isang SLM sa use case mo. Isaalang-alang ang paggamit ng mga SLM para sa mas simpleng gawain tulad ng pag-uuri ng layunin o pagkuha ng mga parameter, habang inilalaan ang mas malalaking modelo para sa masalimuot na pangangatwiran.

**Paggamit ng Modelo ng Router:** Ang isang katulad na estratehiya ay ang paggamit ng iba’t ibang modelo at laki ng mga modelo. Maaari kang gumamit ng LLM/SLM o serverless function para iruta ang mga kahilingan batay sa antas ng pagiging kumplikado sa mga modelong pinakaangkop. Makakatulong din ito na mabawasan ang mga gastos habang tinitiyak ang mahusay na performance sa mga tamang gawain. Halimbawa, iruta ang mga simpleng query sa mas maliliit at mas mabilis na modelo, at gumamit lamang ng mamahaling malalaking modelo para sa mga gawaing nangangailangan ng masalimuot na pangangatwiran.

**Pag-cache ng mga Tugon:** Ang pagtukoy sa mga karaniwang kahilingan at gawain at pagbibigay ng mga tugon bago dumaan ang mga ito sa agentic system mo ay isang mahusay na paraan para mabawasan ang dami ng magkakatulad na kahilingan. Maaari ka ring magpatupad ng daloy para matukoy kung gaano kapareho ang isang kahilingan sa mga naka-cache mong kahilingan gamit ang mas payak na mga modelo ng AI. Malaki ang maitutulong ng estratehiyang ito sa pagbawas ng mga gastos para sa mga madalas itanong o karaniwang workflow.

## Tingnan natin kung paano ito gumagana sa aktuwal

Para patakbuhin ang [notebook ng pagsusuri ng Foundry](./code_samples/10-python-agent-framework.ipynb), kumpletuhin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup). Gumagamit ang evaluator nito ng parehong deployment ng modelo at hindi nangangailangan ng panlabas na serbisyo ng telemetry.

Sa [halimbawang notebook ng seksiyong ito](./code_samples/10-expense_claim-demo.ipynb), makakakita tayo ng mga halimbawa kung paano natin magagamit ang mga tool ng observability para subaybayan at suriin ang ating agent.


### May Iba Pa Bang Tanong Tungkol sa mga AI Agent sa Production?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makipagkita sa iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Nakaraang Aralin

[Pattern ng Disenyo ng Metacognition](../09-metacognition/README.md)

## Susunod na Aralin

[Mga Agentic Protocol](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->