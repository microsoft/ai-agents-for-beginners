[![Agentic RAG](../../../translated_images/tl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(I-click ang larawan sa itaas upang mapanood ang video ng araling ito)_

# Agentic RAG

Nagbibigay ang araling ito ng komprehensibong pangkalahatang-ideya ng Agentic Retrieval-Augmented Generation (Agentic RAG), isang umuusbong na paradigma sa AI kung saan ang mga large language model (LLM) ay nagsasariling nagpaplano ng mga susunod na hakbang habang kumukuha ng impormasyon mula sa mga panlabas na source. Di-tulad ng mga nakapirming pattern na retrieval-then-read, may paulit-ulit na pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sinusuri ng system ang mga resulta, pinagbubuti ang mga query, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit ang kasiya-siyang solusyon.

## Panimula

Para sa [Python notebook](./code_samples/05-python-agent-framework.ipynb), kumpletuhin ang [pagse-set up ng Foundry notebook](../00-course-setup/README.md#verify-your-setup). Nasa memorya ang knowledge base nito: hindi kailangan ng Azure AI Search service, index, o key.

Tatalakayin sa araling ito ang

- **Unawain ang Agentic RAG:**  Alamin ang tungkol sa umuusbong na paradigma sa AI kung saan ang mga large language model (LLM) ay nagsasariling nagpaplano ng mga susunod na hakbang habang kumukuha ng impormasyon mula sa mga panlabas na data source.
- **Unawain ang Paulit-ulit na Paraang Maker-Checker:** Unawain ang paulit-ulit na pagtawag sa LLM, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output, upang mapahusay ang pagiging tama at matugunan ang mga maling pagkakabuo ng query.
- **Tuklasin ang mga Praktikal na Aplikasyon:** Tukuyin ang mga sitwasyong napakahusay gamitin ang Agentic RAG, gaya ng mga kapaligirang inuuna ang pagiging tama, masasalimuot na interaksiyon sa database, at mahahabang workflow.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano/unawain:

- **Pag-unawa sa Agentic RAG:** Alamin ang tungkol sa umuusbong na paradigma sa AI kung saan ang mga large language model (LLM) ay nagsasariling nagpaplano ng mga susunod na hakbang habang kumukuha ng impormasyon mula sa mga panlabas na data source.
- **Paulit-ulit na Paraang Maker-Checker:** Unawain ang paulit-ulit na pagtawag sa LLM, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output, upang mapahusay ang pagiging tama at matugunan ang mga maling pagkakabuo ng query.
- **Pangasiwaan ang Proseso ng Pangangatwiran:** Unawain ang kakayahan ng system na pangasiwaan ang sarili nitong proseso ng pangangatwiran at magpasya kung paano haharapin ang mga problema nang hindi umaasa sa mga paunang itinakdang hakbang.
- **Workflow:** Unawain kung paano nagdedesisyon nang mag-isa ang isang agentic model na kunin ang mga ulat tungkol sa mga trend sa merkado, tukuyin ang data ng mga kakompetensiya, iugnay ang mga panloob na sukatan ng benta, buuin ang mga natuklasan, at suriin ang estratehiya.
- **Mga Paulit-ulit na Siklo, Integrasyon ng Tool, at Memorya:** Alamin ang pag-asa ng system sa paulit-ulit na pattern ng interaksiyon, habang pinananatili ang estado at memorya sa bawat hakbang upang maiwasan ang mga paulit-ulit na siklo at makagawa ng matalinong mga desisyon.
- **Pagtugon sa mga Paraan ng Pagkabigo at Pagwawasto sa Sarili:** Tuklasin ang matatag na mga mekanismo ng pagwawasto sa sarili ng system, kabilang ang paulit-ulit na pagsubok at muling pag-query, paggamit ng mga diagnostic tool, at paghingi ng tulong ng tao bilang huling paraan.
- **Mga Hangganan ng Ahensiya:** Unawain ang mga limitasyon ng Agentic RAG, na nakatuon sa awtonomiyang partikular sa domain, pag-asa sa imprastraktura, at pagsunod sa mga guardrail.
- **Mga Praktikal na Gamit at Halaga:** Tukuyin ang mga sitwasyong napakahusay gamitin ang Agentic RAG, gaya ng mga kapaligirang inuuna ang pagiging tama, masasalimuot na interaksiyon sa database, at mahahabang workflow.
- **Pamamahala, Transparency, at Tiwala:** Alamin ang kahalagahan ng pamamahala at transparency, kabilang ang naipapaliwanag na pangangatwiran, pagkontrol sa pagkiling, at pangangasiwa ng tao.

## Ano ang Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) ay isang umuusbong na paradigma sa AI kung saan ang mga large language model (LLM) ay nagsasariling nagpaplano ng mga susunod na hakbang habang kumukuha ng impormasyon mula sa mga panlabas na source. Di-tulad ng mga nakapirming pattern na retrieval-then-read, may paulit-ulit na pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sinusuri ng system ang mga resulta, pinagbubuti ang mga query, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit ang kasiya-siyang solusyon. Pinahuhusay ng paulit-ulit na paraang “maker-checker” na ito ang pagiging tama, tinutugunan ang mga maling pagkakabuo ng query, at tinitiyak ang mataas na kalidad ng mga resulta.

Aktibong pinangangasiwaan ng system ang sarili nitong proseso ng pangangatwiran, muling isinusulat ang mga nabigong query, pumipili ng ibang paraan ng pagkuha ng impormasyon, at pinagsasama-sama ang maraming tool—gaya ng vector search sa Azure AI Search, mga SQL database, o mga custom API—bago buuin ang sagot nito. Ang natatanging katangian ng isang agentic system ay ang kakayahan nitong pangasiwaan ang sarili nitong proseso ng pangangatwiran. Umaasa ang mga tradisyonal na implementasyon ng RAG sa mga paunang itinakdang hakbang, ngunit nagsasariling tinutukoy ng isang agentic system ang pagkakasunod-sunod ng mga hakbang batay sa kalidad ng impormasyong natutuklasan nito.

## Pagbibigay-kahulugan sa Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) ay isang umuusbong na paradigma sa pagbuo ng AI kung saan hindi lamang kumukuha ng impormasyon mula sa mga panlabas na data source ang mga LLM, kundi nagsasarili rin silang nagpaplano ng mga susunod na hakbang. Di-tulad ng mga nakapirming pattern na retrieval-then-read o maingat na isinulat na mga pagkakasunod-sunod ng prompt, may paulit-ulit na siklo ng pagtawag sa LLM ang Agentic RAG, na sinisingitan ng mga pagtawag sa tool o function at mga nakaayos na output. Sa bawat pagkakataon, sinusuri ng system ang mga nakuhang resulta, nagpapasya kung dapat pagbutihin ang mga query, tumatawag ng mga karagdagang tool kung kinakailangan, at ipinagpapatuloy ang siklong ito hanggang makamit ang kasiya-siyang solusyon.

Idinisenyo ang paulit-ulit na paraang “maker-checker” na ito upang mapahusay ang pagiging tama, matugunan ang mga maling pagkakabuo ng query para sa mga nakaayos na database (hal., NL2SQL), at matiyak ang balanse at mataas na kalidad ng mga resulta. Sa halip na umasa lamang sa maingat na binuong mga hanay ng prompt, aktibong pinangangasiwaan ng system ang sarili nitong proseso ng pangangatwiran. Kaya nitong muling isulat ang mga nabigong query, pumili ng ibang paraan ng pagkuha ng impormasyon, at pagsamahin ang maraming tool—gaya ng vector search sa Azure AI Search, mga SQL database, o mga custom API—bago buuin ang sagot nito. Inaalis nito ang pangangailangan para sa mga balangkas ng orkestrasyon na labis na masalimuot. Sa halip, makakagawa ng mga sopistikado at matibay na nakabatay sa impormasyon na output ang medyo payak na siklo ng “pagtawag sa LLM → paggamit ng tool → pagtawag sa LLM → …”.

![Pangunahing Siklo ng Agentic RAG](../../../translated_images/tl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Pangasiwaan ang Proseso ng Pangangatwiran

Ang natatanging katangiang nagpapaging “agentic” sa isang system ay ang kakayahan nitong pangasiwaan ang sarili nitong proseso ng pangangatwiran. Madalas na umaasa ang mga tradisyonal na implementasyon ng RAG sa mga hakbang na paunang itinatakda ng tao para sa modelo: isang chain-of-thought na naglalahad kung ano at kailan dapat kunin.
Ngunit kapag tunay na agentic ang isang system, nagpapasya ito sa loob ng system kung paano haharapin ang problema. Hindi lamang ito nagpapatupad ng script; nagsasarili nitong tinutukoy ang pagkakasunod-sunod ng mga hakbang batay sa kalidad ng impormasyong natutuklasan nito.
Halimbawa, kung hihilingin dito na gumawa ng estratehiya para sa paglulunsad ng produkto, hindi lamang ito aasa sa isang prompt na naglalahad ng buong workflow ng pananaliksik at pagpapasya. Sa halip, kusang nagpapasya ang agentic model na:

1. Kunin ang mga kasalukuyang ulat tungkol sa mga trend sa merkado gamit ang Bing Web Grounding
2. Tukuyin ang may-kaugnayang data ng mga kakompetensiya gamit ang Azure AI Search.
3.	Iugnay ang mga makasaysayang panloob na sukatan ng benta gamit ang Azure SQL Database.
4. Buuin ang mga natuklasan bilang magkakaugnay na estratehiyang inoorkestra sa pamamagitan ng Azure OpenAI Service.
5.	Suriin kung may kakulangan o hindi pagkakatugma sa estratehiya at, kung kinakailangan, magsimula ng isa pang yugto ng pagkuha ng impormasyon.
Ang modelo mismo ang nagpapasya sa lahat ng hakbang na ito—pagpapahusay ng mga query, pagpili ng mga source, at paulit-ulit na pagsubok hanggang “masiyahan” ito sa sagot—hindi ang isang tao sa pamamagitan ng paunang pagsulat ng script.

## Mga Paulit-ulit na Siklo, Integrasyon ng Tool, at Memorya

![Arkitektura ng Integrasyon ng Tool](../../../translated_images/tl/tool-integration.0f569710b5c17c10.webp)

Umaasa ang isang agentic system sa paulit-ulit na pattern ng interaksiyon:

- **Paunang Pagtawag:** Inilalahad sa LLM ang layunin ng user (ibig sabihin, prompt ng user) .
- **Pagtawag sa Tool:** Kung may matukoy ang modelo na kulang na impormasyon o malabong tagubilin, pipili ito ng tool o paraan ng pagkuha ng impormasyon—gaya ng query sa vector database (hal., Azure AI Search Hybrid search sa pribadong data) o isang nakaayos na SQL call—upang mangalap ng higit pang konteksto.
- **Pagsusuri at Pagpapahusay:** Pagkatapos suriin ang ibinalik na data, nagpapasya ang modelo kung sapat ang impormasyon. Kung hindi, pinagbubuti nito ang query, sumusubok ng ibang tool, o nag-aayos ng pamamaraan nito.
- **Ulitin Hanggang Masiyahan:** Nagpapatuloy ang siklong ito hanggang matukoy ng modelo na sapat na ang kalinawan at ebidensiya nito upang makapagbigay ng pinal at pinag-isipang mabuti na sagot.
- **Memorya at Estado:** Dahil pinananatili ng system ang estado at memorya sa bawat hakbang, naaalala nito ang mga naunang pagsubok at resulta ng mga ito, kaya naiiwasan ang mga paulit-ulit na siklo at nakagagawa ito ng mas matalinong mga desisyon habang nagpapatuloy.

Sa paglipas ng panahon, nagkakaroon ito ng tila lumalawak na pag-unawa, na nagbibigay-daan sa modelo na harapin ang masasalimuot at maraming-hakbang na gawain nang hindi nangangailangan ng palagiang pakikialam ng tao o pagbabago sa prompt.

## Pagtugon sa mga Paraan ng Pagkabigo at Pagwawasto sa Sarili

Kabilang din sa awtonomiya ng Agentic RAG ang matatag na mga mekanismo ng pagwawasto sa sarili. Kapag wala nang mapuntahan ang system—halimbawa, kung nakakakuha ito ng mga dokumentong walang kaugnayan o nakatatagpo ng mga maling pagkakabuo ng query—maaari nitong:

- **Ulitin at Muling Mag-query:** Sa halip na magbalik ng mga sagot na kaunti ang pakinabang, sumusubok ang modelo ng mga bagong estratehiya sa paghahanap, muling nagsusulat ng mga query sa database, o tumitingin sa mga alternatibong set ng data.
- **Gumamit ng mga Diagnostic Tool:** Maaaring tumawag ang system ng mga karagdagang function na idinisenyo upang tulungan itong i-debug ang mga hakbang ng pangangatwiran nito o kumpirmahin ang pagiging tama ng nakuhang data. Magiging mahalaga ang mga tool gaya ng Azure AI Tracing upang masuportahan ang matatag na obserbabilidad at pagsubaybay.
- **Humingi ng Pangangasiwa ng Tao Bilang Huling Paraan:** Sa mga sitwasyong mataas ang panganib o paulit-ulit na nagkakaroon ng pagkabigo, maaaring ipahiwatig ng modelo ang kawalan ng katiyakan at humingi ng gabay ng tao. Kapag nagbigay ang tao ng feedback na nagwawasto, maisasama ng modelo ang aral na iyon sa mga susunod na pagkakataon.

Dahil sa paulit-ulit at dinamiko nitong pamamaraan, patuloy na napagbubuti ng modelo ang sarili nito. Tinitiyak nitong hindi lamang ito sistemang minsanan lang sumasagot, kundi natututo rin sa mga pagkakamali nito habang isinasagawa ang isang sesyon.

![Mekanismo ng Pagwawasto sa Sarili](../../../translated_images/tl/self-correction.da87f3783b7f174b.webp)

## Mga Hangganan ng Ahensiya

Sa kabila ng awtonomiya nito sa loob ng isang gawain, hindi maitutumbas ang Agentic RAG sa Artificial General Intelligence. Nalilimitahan ang mga kakayahang “agentic” nito sa mga tool, data source, at patakarang ibinigay ng mga developer na tao. Hindi ito makalilikha ng sarili nitong mga tool o lalampas sa mga itinakdang hangganan ng domain. Sa halip, mahusay ito sa dinamikong pag-oorkestra ng mga magagamit na mapagkukunan.
Kabilang sa mga pangunahing pagkakaiba nito sa mas mahuhusay na anyo ng AI ang:

1. **Awtonomiyang Partikular sa Domain:** Nakatuon ang mga Agentic RAG system sa pagkamit ng mga layuning itinakda ng user sa loob ng kilalang domain, gamit ang mga estratehiya gaya ng muling pagsulat ng query o pagpili ng tool upang mapahusay ang mga resulta.
2. **Nakadepende sa Imprastraktura:** Nakabatay ang mga kakayahan ng system sa mga tool at data na isinama ng mga developer. Hindi nito malalampasan ang mga hangganang ito nang walang pakikialam ng tao.
3. **Pagsunod sa mga Guardrail:** Napakahalaga pa rin ng mga etikal na alituntunin, tuntunin sa pagsunod, at patakaran ng negosyo. Palaging nililimitahan ang kalayaan ng agent ng mga hakbang sa kaligtasan at mekanismo ng pangangasiwa (sana?)

## Mga Praktikal na Gamit at Halaga

Napakahusay gamitin ang Agentic RAG sa mga sitwasyong nangangailangan ng paulit-ulit na pagpapahusay at katumpakan:

1. **Mga Kapaligirang Inuuna ang Pagiging Tama:** Sa mga pagsusuri sa pagsunod, pagsusuring pangregulasyon, o pananaliksik na legal, maaaring paulit-ulit na beripikahin ng agentic model ang mga katotohanan, sumangguni sa maraming source, at muling magsulat ng mga query hanggang makagawa ito ng sagot na masusing napatunayan.
2. **Masasalimuot na Interaksiyon sa Database:** Kapag humaharap sa nakaayos na data kung saan maaaring madalas mabigo o mangailangan ng pagsasaayos ang mga query, kusang mapagbubuti ng system ang mga query nito gamit ang Azure SQL o Microsoft Fabric OneLake, upang matiyak na tumutugma sa layunin ng user ang pinal na impormasyong nakuha.
3. **Mahahabang Workflow:** Maaaring magbago ang mga sesyong tumatagal nang mas matagal habang lumilitaw ang bagong impormasyon. Patuloy na maisasama ng Agentic RAG ang bagong data at mababago ang mga estratehiya nito habang higit itong natututo tungkol sa saklaw ng problema.

## Pamamahala, Transparency, at Tiwala

Habang nagiging mas nagsasarili ang pangangatwiran ng mga system na ito, nagiging mahalaga ang pamamahala at transparency:

- **Naipapaliwanag na Pangangatwiran:** Makapagbibigay ang modelo ng talaan para sa pag-audit ng mga query na ginawa nito, mga source na sinangguni nito, at mga hakbang ng pangangatwirang sinunod nito upang marating ang konklusyon. Mga tool gaya ng Azure AI Content Safety at Azure AI Tracing / Makakatulong ang GenAIOps na panatilihin ang transparency at mabawasan ang mga panganib.
- **Pagkontrol sa Pagkiling at Balanseng Pagkuha ng Impormasyon:** Maaaring iangkop ng mga developer ang mga estratehiya sa pagkuha ng impormasyon upang matiyak na isasaalang-alang ang balanse at kinatawang mga data source. Maaari rin nilang regular na i-audit ang mga output upang matukoy ang pagkiling o mga padron ng paglihis, gamit ang mga custom model para sa mga organisasyong may mga advanced na data science na gumagamit ng Azure Machine Learning.
- **Pangangasiwa ng Tao at Pagsunod:** Mahalaga pa rin ang pagsusuri ng tao para sa mga sensitibong gawain. Hindi pinapalitan ng Agentic RAG ang pagpapasya ng tao sa mga desisyong may malaking epekto—pinahuhusay nito ito sa pamamagitan ng pagbibigay ng mga opsiyong mas masusing napatunayan.

Mahalagang may mga tool na nagbibigay ng malinaw na talaan ng mga pagkilos. Kung wala ang mga ito, maaaring maging napakahirap i-debug ang prosesong may maraming hakbang. Tingnan ang sumusunod na halimbawa ng Literal AI (kumpanyang nasa likod ng Chainlit) para sa isang Agent run:

![Halimbawa ng AgentRun](../../../translated_images/tl/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusyon

Kumakatawan ang Agentic RAG sa natural na ebolusyon ng paraan ng pagharap ng mga AI system sa masasalimuot at maraming datos na gawain. Sa paggamit ng paulit-ulit na pattern ng interaksiyon, kusang pagpili ng mga tool, at pagpapahusay ng mga query hanggang makamit ang de-kalidad na resulta, lumalampas ang system sa pagsunod lamang sa mga nakapirming prompt at nagiging mas madaling umangkop at may kamalayan sa konteksto sa paggawa ng mga desisyon. Bagama't nililimitahan pa rin ito ng mga imprastraktura at etikal na alituntuning itinakda ng tao, nagbibigay-daan ang mga kakayahang agentic na ito sa mas mayaman, mas dinamiko, at sa huli ay mas kapaki-pakinabang na mga interaksiyon sa AI para sa mga negosyo at end-user.

### May Iba Ka Pa Bang Tanong Tungkol sa Agentic RAG?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agents.

## Mga Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Pagpapatupad ng Retrieval Augmented Generation (RAG) gamit ang Azure OpenAI Service: Alamin kung paano gamitin ang sarili mong data sa Azure OpenAI Service. Nagbibigay ang modyul na ito ng Microsoft Learn ng komprehensibong gabay sa pagpapatupad ng RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Pagsusuri at obserbabilidad sa Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Ano ang Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kumpletong Gabay sa Retrieval Augmented Generation na Nakabatay sa Agent – Mga Balita mula sa generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: pabilisin ang RAG gamit ang repormulasyon ng query at self-query! Hugging Face Cookbook ng Open-Source AI</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Pagdaragdag ng mga Agentic Layer sa RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Ang Kinabukasan ng mga Knowledge Assistant: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Paano Bumuo ng mga Agentic RAG System</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Paggamit sa Microsoft Foundry Agent Service para palawakin ang kakayahan ng iyong mga AI agent</a>

### Mga Akademikong Papel

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Paulit-ulit na Pagpino gamit ang Sariling Feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Mga Language Agent na may Verbal Reinforcement Learning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Kayang Itama ng mga Large Language Model ang Sarili sa Pamamagitan ng Interaktibong Pagsusuri gamit ang mga Tool</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Isang Pagsusuri sa Agentic RAG</a>

## Smoke Test sa Agent na Ito (Opsyonal)

Matapos mong matutunang mag-deploy ng mga agent sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari mong magsagawa ng smoke test sa `TravelRAGAgent` — at tiyaking nakabatay pa rin sa knowledge base ang mga sagot nito — gamit ang [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para malaman kung paano ito patakbuhin.

## Nakaraang Aralin

[Disenyong Pattern para sa Paggamit ng Tool](../04-tool-use/README.md)

## Susunod na Aralin

[Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->