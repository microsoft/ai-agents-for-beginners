[![Agentic RAG](../../../translated_images/tl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

# Agentic RAG

Nagbibigay ang araling ito ng komprehensibong pangkalahatang-ideya ng Agentic Retrieval-Augmented Generation (Agentic RAG), isang umuusbong na paradigma ng AI kung saan kusang nagpaplano ang mga large language model (LLM) ng mga susunod nilang hakbang habang kumukuha ng impormasyon mula sa mga panlabas na mapagkukunan. Di tulad ng mga static na pattern na retrieval-then-read, may mga paulit-ulit na pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sinusuri ng system ang mga resulta, pinipino ang mga query, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit ang kasiya-siyang solusyon.

## Panimula

Para sa [notebook ng Python](./code_samples/05-python-agent-framework.ipynb), kumpletuhin ang [pag-setup ng Foundry notebook](../00-course-setup/README.md#verify-your-setup). Nasa memory ang knowledge base nito: hindi kailangan ng serbisyo, index o key ng Azure AI Search.

Tatalakayin sa araling ito ang

- **Unawain ang Agentic RAG:** Alamin ang tungkol sa umuusbong na paradigma sa AI kung saan kusang nagpaplano ang mga large language model (LLM) ng mga susunod nilang hakbang habang kumukuha ng impormasyon mula sa mga panlabas na pinagmumulan ng data.
- **Unawain ang paulit-ulit na istilong maker-checker:** Unawain ang paulit-ulit na loop ng mga pagtawag sa LLM, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output, na idinisenyo upang pagbutihin ang pagiging tama at pangasiwaan ang mga mali ang pagkakabuo na query.
- **Siyasatin ang mga praktikal na aplikasyon:** Tukuyin ang mga sitwasyong mahusay gamitin ang Agentic RAG, gaya ng mga kapaligirang inuuna ang pagiging tama, mga kumplikadong pakikipag-ugnayan sa database, at mga pinahabang workflow.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano/maiintindihan mo ang:

- **Pag-unawa sa Agentic RAG:** Alamin ang tungkol sa umuusbong na paradigma sa AI kung saan kusang nagpaplano ang mga large language model (LLM) ng mga susunod nilang hakbang habang kumukuha ng impormasyon mula sa mga panlabas na pinagmumulan ng data.
- **Paulit-ulit na istilong maker-checker:** Unawain ang konsepto ng paulit-ulit na loop ng mga pagtawag sa LLM, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output, na idinisenyo upang pagbutihin ang pagiging tama at pangasiwaan ang mga mali ang pagkakabuo na query.
- **Pangangasiwa sa proseso ng pangangatwiran:** Unawain ang kakayahan ng system na pangasiwaan ang sarili nitong proseso ng pangangatwiran, at magpasya kung paano lalapitan ang mga problema nang hindi umaasa sa mga paunang itinakdang landas.
- **Workflow:** Unawain kung paano kusang nagpapasya ang isang agentic model na kunin ang mga ulat tungkol sa mga trend sa merkado, tukuyin ang data ng mga kakumpitensya, iugnay ang mga panloob na sukatan ng benta, buuin ang mga natuklasan, at suriin ang estratehiya.
- **Mga paulit-ulit na loop, integrasyon ng tool, at memory:** Alamin ang tungkol sa pag-asa ng system sa isang paulit-ulit na pattern ng pakikipag-ugnayan, pagpapanatili ng estado at memory sa bawat hakbang upang maiwasan ang mga paulit-ulit na loop at makapagpasya nang may sapat na kaalaman.
- **Pangangasiwa sa mga mode ng pagkabigo at pagwawasto sa sarili:** Siyasatin ang matitibay na mekanismo ng pagwawasto sa sarili ng system, kabilang ang pag-uulit at muling pag-query, paggamit ng mga diagnostic tool, at pag-asa sa pangangasiwa ng tao bilang alternatibo.
- **Mga hangganan ng pagiging ahente:** Unawain ang mga limitasyon ng Agentic RAG, na nakatuon sa awtonomiyang partikular sa domain, pagdepende sa imprastraktura, at pagsunod sa mga guardrail.
- **Mga praktikal na gamit at halaga:** Tukuyin ang mga sitwasyong mahusay gamitin ang Agentic RAG, gaya ng mga kapaligirang inuuna ang pagiging tama, mga kumplikadong pakikipag-ugnayan sa database, at mga pinahabang workflow.
- **Pamamahala, transparency, at tiwala:** Alamin ang kahalagahan ng pamamahala at transparency, kabilang ang maipapaliwanag na pangangatwiran, pagkontrol sa pagkiling, at pangangasiwa ng tao.

## Ano ang Agentic RAG?

Ang Agentic Retrieval-Augmented Generation (Agentic RAG) ay isang umuusbong na paradigma ng AI kung saan kusang nagpaplano ang mga large language model (LLM) ng mga susunod nilang hakbang habang kumukuha ng impormasyon mula sa mga panlabas na mapagkukunan. Di tulad ng mga static na pattern na retrieval-then-read, may mga paulit-ulit na pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sinusuri ng system ang mga resulta, pinipino ang mga query, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit ang kasiya-siyang solusyon. Pinahuhusay ng paulit-ulit na istilong “maker-checker” na ito ang pagiging tama, pinangangasiwaan ang mga mali ang pagkakabuo na query, at tinitiyak ang mga resultang may mataas na kalidad.

Aktibong pinangangasiwaan ng system ang sarili nitong proseso ng pangangatwiran, muling isinusulat ang mga nabigong query, pumipili ng iba't ibang paraan ng pagkuha ng impormasyon, at isinasama ang maraming tool—gaya ng vector search sa Azure AI Search, mga SQL database, o mga custom na API—bago buuin ang sagot nito. Ang natatanging katangian ng isang agentic system ay ang kakayahan nitong pangasiwaan ang sarili nitong proseso ng pangangatwiran. Umaasa ang mga tradisyonal na implementasyon ng RAG sa mga paunang itinakdang landas, ngunit kusang tinutukoy ng isang agentic system ang pagkakasunod-sunod ng mga hakbang batay sa kalidad ng impormasyong nahahanap nito.

## Pagtukoy sa Agentic Retrieval-Augmented Generation (Agentic RAG)

Ang Agentic Retrieval-Augmented Generation (Agentic RAG) ay isang umuusbong na paradigma sa pagbuo ng AI kung saan hindi lamang kumukuha ng impormasyon ang mga LLM mula sa mga panlabas na pinagmumulan ng data kundi kusang nagpaplano rin ng mga susunod nilang hakbang. Di tulad ng mga static na pattern na retrieval-then-read o maingat na isinulat na mga pagkakasunod-sunod ng prompt, may paulit-ulit na loop ng mga pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sa bawat pagkakataon, sinusuri ng system ang mga nakuhang resulta, nagpapasya kung pipinuhin ang mga query nito, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit nito ang kasiya-siyang solusyon.

Idinisenyo ang paulit-ulit na istilong “maker-checker” na ito ng pagpapatakbo upang pagbutihin ang pagiging tama, pangasiwaan ang mga mali ang pagkakabuo na query sa mga nakaayos na database (hal. NL2SQL), at tiyakin ang balanse at mataas na kalidad na mga resulta. Sa halip na umasa lamang sa mga prompt chain na maingat na ininhinyero, aktibong pinangangasiwaan ng system ang sarili nitong proseso ng pangangatwiran. Maaari nitong muling isulat ang mga nabigong query, pumili ng iba't ibang paraan ng pagkuha ng impormasyon, at magsama ng maraming tool—gaya ng vector search sa Azure AI Search, mga SQL database, o mga custom na API—bago buuin ang sagot nito. Inaalis nito ang pangangailangan para sa mga sobrang kumplikadong framework ng orkestra. Sa halip, makakagawa ng mga sopistikado at matibay na nakabatay sa ebidensya na output ang isang medyo payak na loop na “pagtawag sa LLM → paggamit ng tool → pagtawag sa LLM → …”.

![Pangunahing Loop ng Agentic RAG](../../../translated_images/tl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Pangangasiwa sa Proseso ng Pangangatwiran

Ang natatanging katangiang nagiging dahilan upang matawag na “agentic” ang isang system ay ang kakayahan nitong pangasiwaan ang sarili nitong proseso ng pangangatwiran. Madalas umasa ang mga tradisyonal na implementasyon ng RAG sa mga landas na paunang itinakda ng mga tao para sa modelo: isang chain-of-thought na nagbabalangkas kung ano at kailan dapat kunin.
Ngunit kapag tunay na agentic ang isang system, nagpapasya ito mismo kung paano lalapitan ang problema. Hindi lamang ito nagpapatakbo ng isang script; kusang tinutukoy nito ang pagkakasunod-sunod ng mga hakbang batay sa kalidad ng impormasyong nahahanap nito.
Halimbawa, kung hihilingin dito na gumawa ng estratehiya sa paglulunsad ng produkto, hindi lamang ito aasa sa isang prompt na naglalahad ng buong workflow ng pananaliksik at pagdedesisyon. Sa halip, kusang nagpapasya ang agentic model na:

1. Kunin ang mga kasalukuyang ulat tungkol sa mga trend sa merkado gamit ang Bing Web Grounding
2. Tukuyin ang kaugnay na data ng mga kakumpitensya gamit ang Azure AI Search.
3.	Iugnay ang mga panloob na sukatan ng benta mula sa nakaraan gamit ang Azure SQL Database.
4. Buuin ang mga natuklasan bilang isang magkakaugnay na estratehiya gamit ang orkestrasyon ng Azure OpenAI Service.
5.	Suriin ang estratehiya para sa mga kakulangan o hindi pagkakatugma at magpasimula ng isa pang pagkuha ng impormasyon kung kinakailangan.
Ang lahat ng hakbang na ito—pagpipino ng mga query, pagpili ng mga mapagkukunan, at pag-uulit hanggang “masiyahan” sa sagot—ay pinagpapasyahan ng modelo, hindi paunang isinulat ng isang tao.

## Mga Paulit-ulit na Loop, Integrasyon ng Tool, at Memory

![Arkitektura ng Integrasyon ng Tool](../../../translated_images/tl/tool-integration.0f569710b5c17c10.webp)

Umaasa ang isang agentic system sa isang paulit-ulit na pattern ng pakikipag-ugnayan:

- **Paunang Pagtawag:** Ipinapakita sa LLM ang layunin ng user (tinatawag ding prompt ng user).
- **Pagtawag sa Tool:** Kung matukoy ng modelo na may kulang na impormasyon o malabo ang mga tagubilin, pipili ito ng tool o paraan ng pagkuha ng impormasyon—gaya ng query sa vector database (hal. Azure AI Search Hybrid search sa pribadong data) o isang nakaayos na pagtawag sa SQL—upang mangalap ng mas marami pang konteksto.
- **Pagsusuri at Pagpipino:** Pagkatapos suriin ang ibinalik na data, nagpapasya ang modelo kung sapat na ang impormasyon. Kung hindi, pinipino nito ang query, sumusubok ng ibang tool, o binabago ang paraan nito.
- **Ulitin Hanggang Masiyahan:** Nagpapatuloy ang siklong ito hanggang matukoy ng modelo na mayroon na itong sapat na linaw at ebidensya upang makapagbigay ng pinal at mahusay ang pangangatwirang tugon.
- **Memory at Estado:** Dahil pinananatili ng system ang estado at memory sa bawat hakbang, naaalala nito ang mga naunang pagsubok at resulta ng mga iyon, kaya naiiwasan ang mga paulit-ulit na loop at nakapagpapasya ito nang may sapat na kaalaman habang nagpapatuloy.

Sa paglipas ng panahon, nagkakaroon ito ng pakiramdam ng patuloy na pag-unawa, na nagbibigay-daan sa modelo na harapin ang mga kumplikadong gawaing binubuo ng maraming hakbang nang hindi kinakailangang palaging makialam ang isang tao o baguhin ang prompt.

## Pangangasiwa sa mga Mode ng Pagkabigo at Pagwawasto sa Sarili

Kasama rin sa awtonomiya ng Agentic RAG ang matitibay na mekanismo ng pagwawasto sa sarili. Kapag hindi na makausad ang system—gaya ng kapag nakakakuha ito ng mga dokumentong walang kaugnayan o nakakakita ng mga mali ang pagkakabuo na query—maaari nitong:

- **Ulitin at Muling Mag-query:** Sa halip na magbigay ng mga sagot na mababa ang halaga, sumusubok ang modelo ng mga bagong estratehiya sa paghahanap, muling nagsusulat ng mga query sa database, o tumitingin sa mga alternatibong set ng data.
- **Gumamit ng mga Diagnostic Tool:** Maaaring tumawag ang system ng mga karagdagang function na idinisenyo upang tulungan itong i-debug ang mga hakbang ng pangangatwiran nito o kumpirmahin ang pagiging tama ng nakuhang data. Magiging mahalaga ang mga tool gaya ng Azure AI Tracing upang makapagbigay ng matibay na observability at pagsubaybay.
- **Umasa sa Pangangasiwa ng Tao:** Sa mga sitwasyong may malaking epekto o paulit-ulit na nabibigo, maaaring magpahiwatig ang modelo ng kawalan ng katiyakan at humingi ng gabay ng tao. Kapag nagbigay na ng pagwawastong feedback ang tao, maisasama ng modelo ang aral na iyon sa mga susunod na pagkakataon.

Dahil sa paulit-ulit at dinamikong pamamaraang ito, patuloy na napagbubuti ng modelo ang sarili nito, kaya hindi lamang ito sistemang sumusubok nang isang beses kundi natututo rin ito mula sa mga pagkakamali nito sa isang session.

![Mekanismo ng Pagwawasto sa Sarili](../../../translated_images/tl/self-correction.da87f3783b7f174b.webp)

## Mga Hangganan ng Pagiging Ahente

Sa kabila ng awtonomiya nito sa loob ng isang gawain, hindi maituturing na Artificial General Intelligence ang Agentic RAG. Nalilimitahan ang mga kakayahan nitong “agentic” sa mga tool, pinagmumulan ng data, at patakarang ibinigay ng mga taong developer. Hindi ito makakagawa ng sarili nitong mga tool o lalampas sa itinakdang mga hangganan ng domain. Sa halip, mahusay itong mag-orkestra nang dinamiko sa mga mapagkukunang mayroon.
Kabilang sa mga pangunahing pagkakaiba nito sa mas masulong na anyo ng AI ang:

1. **Awtonomiyang Partikular sa Domain:** Nakatuon ang mga Agentic RAG system sa pagkamit ng mga layuning itinakda ng user sa loob ng isang kilalang domain, gamit ang mga estratehiya gaya ng muling pagsulat ng query o pagpili ng tool upang pagbutihin ang mga resulta.
2. **Nakasalalay sa Imprastraktura:** Nakadepende ang mga kakayahan ng system sa mga tool at data na isinama ng mga developer. Hindi nito malalampasan ang mga hangganang ito nang walang pakikialam ng tao.
3. **Pagsunod sa mga Guardrail:** Napakahalaga pa rin ng mga etikal na alituntunin, panuntunan sa pagsunod, at mga patakaran sa negosyo. Palaging nililimitahan ng mga hakbang sa kaligtasan at mekanismo ng pangangasiwa ang kalayaan ng ahente (sana?)

## Mga Praktikal na Gamit at Halaga

Mahusay gamitin ang Agentic RAG sa mga sitwasyong nangangailangan ng paulit-ulit na pagpipino at katumpakan:

1. **Mga Kapaligirang Inuuna ang Pagiging Tama:** Sa mga pagsusuri sa pagsunod, pagsusuring pangregulasyon, o pananaliksik na legal, paulit-ulit na mabeberipika ng agentic model ang mga katotohanan, makakakonsulta sa maraming mapagkukunan, at makapagsusulat muli ng mga query hanggang makabuo ito ng sagot na masusing napatunayan.
2. **Mga Kumplikadong Pakikipag-ugnayan sa Database:** Kapag nakikitungo sa nakaayos na data kung saan madalas pumapalya o kailangang baguhin ang mga query, kusang mapipino ng system ang mga query nito gamit ang Azure SQL o Microsoft Fabric OneLake, upang matiyak na tumutugma sa layunin ng user ang pinal na nakuhang impormasyon.
3. **Mga Pinahabang Workflow:** Maaaring magbago ang mas mahahabang session habang lumilitaw ang bagong impormasyon. Patuloy na maisasama ng Agentic RAG ang bagong data at mababago ang mga estratehiya habang higit itong natututo tungkol sa saklaw ng problema.

## Pamamahala, Transparency, at Tiwala

Habang nagiging mas awtonomo ang mga system na ito sa pangangatwiran, mahalaga ang pamamahala at transparency:

- **Maipapaliwanag na Pangangatwiran:** Makapagbibigay ang modelo ng talaan para sa pag-audit ng mga query na ginawa nito, mga mapagkukunang kinonsulta nito, at mga hakbang ng pangangatwirang ginawa nito upang marating ang konklusyon. Makakatulong ang mga tool gaya ng Azure AI Content Safety at Azure AI Tracing / GenAIOps na mapanatili ang transparency at mabawasan ang mga panganib.
- **Pagkontrol sa Pagkiling at Balanseng Pagkuha ng Impormasyon:** Maiaangkop ng mga developer ang mga estratehiya sa pagkuha ng impormasyon upang matiyak na maisasaalang-alang ang balanse at kumakatawang mga pinagmumulan ng data, at regular na masusuri ang mga output upang matukoy ang pagkiling o mga padron na may paglihis gamit ang mga custom na modelo para sa mga organisasyong nagsasagawa ng masulong na data science gamit ang Azure Machine Learning.
- **Pangangasiwa ng Tao at Pagsunod:** Para sa mga sensitibong gawain, nananatiling mahalaga ang pagsusuri ng tao. Hindi pinapalitan ng Agentic RAG ang pagpapasya ng tao sa mga desisyong may malaking epekto—pinahuhusay nito ang mga iyon sa pamamagitan ng pagbibigay ng mga opsyong mas masusing napatunayan.

Mahalagang magkaroon ng mga tool na nagbibigay ng malinaw na talaan ng mga pagkilos. Kung wala ang mga ito, maaaring napakahirap i-debug ang isang prosesong binubuo ng maraming hakbang. Tingnan ang sumusunod na halimbawa ng pagpapatakbo ng Agent mula sa Literal AI (kumpanyang nasa likod ng Chainlit):

![Halimbawa ng Pagpapatakbo ng Agent](../../../translated_images/tl/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusyon

Kinakatawan ng Agentic RAG ang likas na pagsulong sa paraan ng paghawak ng mga AI system sa mga kumplikado at masinsin sa data na gawain. Sa pamamagitan ng paggamit ng paulit-ulit na pattern ng pakikipag-ugnayan, kusang pagpili ng mga tool, at pagpipino ng mga query hanggang makamit ang mataas na kalidad na resulta, lumalampas ang system sa pagsunod sa mga static na prompt at nagiging mas madaling umangkop at mas may kamalayan sa konteksto sa pagdedesisyon. Bagaman nalilimitahan pa rin ito ng mga imprastraktura at etikal na alituntuning itinakda ng tao, nagbibigay-daan ang mga kakayahang agentic na ito sa mas mayaman, mas dinamiko, at sa huli ay mas kapaki-pakinabang na pakikipag-ugnayan sa AI para sa mga negosyo at end user.

### May iba ka pa bang tanong tungkol sa Agentic RAG?

Sumali sa [Discord ng Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) upang makipagkilala sa iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa AI Agents.

## Mga Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Ipatupad ang Retrieval Augmented Generation (RAG) gamit ang Azure OpenAI Service: Alamin kung paano gamitin ang sarili mong data sa Azure OpenAI Service. Nagbibigay ang module na ito ng Microsoft Learn ng komprehensibong gabay sa pagpapatupad ng RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Pagsusuri at observability sa Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Ano ang Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kumpletong Gabay sa Retrieval Augmented Generation na Nakabatay sa Ahente – Balita mula sa generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: pasiglahin ang iyong RAG gamit ang repormulasyon ng query at self-query! Cookbook ng Open-Source AI ng Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Pagdaragdag ng mga Agentic Layer sa RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Ang Kinabukasan ng mga Knowledge Assistant: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Paano Bumuo ng mga Agentic RAG System</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Paggamit ng Microsoft Foundry Agent Service para palawakin ang iyong mga AI agent</a>

### Mga Akademikong Papel

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Paulit-ulit na Pagpipino sa Pamamagitan ng Self-Feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Mga Language Agent na may Verbal Reinforcement Learning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Kayang Magwawasto sa Sarili ng mga Large Language Model sa Pamamagitan ng Tool-Interactive Critiquing</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Isang Pagsusuri sa Agentic RAG</a>

## Smoke-Test sa Ahenteng Ito (Opsyonal)

Pagkatapos mong matutunan kung paano mag-deploy ng mga agent sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari mong smoke-test ang `TravelRAGAgent` ng araling ito — tiyaking nananatiling nakabatay sa knowledge base ang mga sagot nito — gamit ang [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para malaman kung paano ito patakbuhin.

## Nakaraang Aralin

[Pattern ng Disenyo sa Paggamit ng Tool](../04-tool-use/README.md)

## Susunod na Aralin

[Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->