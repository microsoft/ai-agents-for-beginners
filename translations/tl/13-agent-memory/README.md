# Memory para sa mga AI Agent 
[![Memory ng Agent](../../../translated_images/tl/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Kapag tinatalakay ang mga natatanging pakinabang ng paglikha ng mga AI Agent, karaniwang dalawang bagay ang pinag-uusapan: ang kakayahang tumawag ng mga tool para kumumpleto ng mga gawain at ang kakayahang umunlad sa paglipas ng panahon. Nasa pundasyon ng paglikha ng mga agent na patuloy na nagpapaunlad sa sarili at lumilikha ng mas magagandang karanasan para sa ating mga user ang memory.

Sa araling ito, titingnan natin kung ano ang memory para sa mga AI Agent at kung paano natin ito mapapamahalaan at magagamit para sa kapakinabangan ng ating mga application.

## Panimula

Tatalakayin sa araling ito ang:

• **Pag-unawa sa Memory ng AI Agent**: Kung ano ang memory at kung bakit ito mahalaga para sa mga agent.

• **Pagpapatupad at Pag-iimbak ng Memory**: Mga praktikal na paraan para magdagdag ng mga kakayahan sa memory sa iyong mga AI agent, na nakatuon sa panandalian at pangmatagalang memory.

• **Paggawa ng mga AI Agent na Nagpapaunlad sa Sarili**: Kung paano natututo ang mga agent mula sa mga nakaraang interaksyon at umuunlad sa paglipas ng panahon sa tulong ng memory.

## Mga Available na Implementasyon

May dalawang komprehensibong tutorial sa notebook sa araling ito:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Nagpapatupad ng memory gamit ang Mem0 at Azure AI Search sa Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Nagpapatupad ng nakaayos na memory gamit ang Cognee, awtomatikong bumubuo ng knowledge graph na sinusuportahan ng mga embedding, naglalarawan ng graph, at nagsasagawa ng matalinong pagkuha ng impormasyon

## Mga Layunin sa Pagkatuto

Pagkatapos mong makumpleto ang araling ito, malalaman mo kung paano:

• **Ihambing ang iba't ibang uri ng memory ng AI agent**, kabilang ang working, panandalian, at pangmatagalang memory, pati na rin ang mga espesyalisadong anyo gaya ng persona at episodic memory.

• **Magpatupad at mamahala ng panandalian at pangmatagalang memory para sa mga AI agent** gamit ang Microsoft Agent Framework, mga tool tulad ng Mem0, Cognee, Whiteboard memory, at integrasyon sa Azure AI Search.

• **Unawain ang mga prinsipyo sa likod ng mga AI agent na nagpapaunlad sa sarili** at kung paano nakatutulong ang matatag na mga sistema ng pamamahala ng memory sa tuloy-tuloy na pagkatuto at pag-aangkop.

## Pag-unawa sa Memory ng AI Agent

Sa pinakapayak na kahulugan nito, **tumutukoy ang memory para sa mga AI agent sa mga mekanismong nagbibigay-daan sa kanilang magpanatili at maalala ang impormasyon**. Maaaring partikular na detalye ito tungkol sa isang pag-uusap, mga kagustuhan ng user, mga nakaraang pagkilos, o maging mga pattern na natutuhan.

Kung walang memory, madalas na walang estado ang mga AI application, ibig sabihin, nagsisimula sa umpisa ang bawat interaksyon. Nagdudulot ito ng paulit-ulit at nakapagdidismayang karanasan para sa user, kung saan “nakakalimutan” ng agent ang dating konteksto o mga kagustuhan.

### Bakit Mahalaga ang Memory?

Malaki ang kaugnayan ng katalinuhan ng isang agent sa kakayahan nitong maalala at magamit ang nakaraang impormasyon. Dahil sa memory, nagiging ganito ang mga agent:

• **Mapagnilay**: Natututo mula sa mga nakaraang pagkilos at resulta.

• **Interaktibo**: Napapanatili ang konteksto sa buong pag-uusap.

• **Proaktibo at Reaktibo**: Nakahuhula sa mga pangangailangan o angkop na tumutugon batay sa makasaysayang datos.

• **Awtonomo**: Mas nakapagsasarili sa pagkilos dahil ginagamit nito ang nakaimbak na kaalaman.

Layunin ng pagpapatupad ng memory na gawing mas **maaasahan at may kakayahan**.

### Mga Uri ng Memory

#### Working Memory

Isipin ito bilang isang papel para sa mabilisang pagtatala na ginagamit ng agent sa iisang tuloy-tuloy na gawain o proseso ng pag-iisip. Naglalaman ito ng agarang impormasyong kailangan para makuwenta ang susunod na hakbang.

Para sa mga AI agent, madalas na kinukuha ng working memory ang pinakanauugnay na impormasyon mula sa isang pag-uusap, kahit mahaba o naputol ang buong kasaysayan ng chat. Nakatuon ito sa pagkuha ng mahahalagang elemento gaya ng mga kinakailangan, mungkahi, pasya, at pagkilos.

**Halimbawa ng Working Memory**

Sa isang agent para sa pag-book ng biyahe, maaaring makuha sa working memory ang kasalukuyang hiling ng user, gaya ng “Gusto kong mag-book ng biyahe papuntang Paris.” Pinananatili ang partikular na kinakailangang ito sa agarang konteksto ng agent para gabayan ang kasalukuyang interaksyon.

#### Panandaliang Memory

Pinananatili ng ganitong uri ng memory ang impormasyon sa tagal ng iisang pag-uusap o session. Ito ang konteksto ng kasalukuyang chat, na nagbibigay-daan sa agent na balikan ang mga naunang palitan sa usapan.

Sa [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) mga halimbawa ng Python SDK, tumutugma ito sa `AgentSession`, na nilikha gamit ang `agent.create_session()`. Ang session ang built-in na panandaliang memory ng framework: pinananatili nitong magagamit ang konteksto ng pag-uusap habang ginagamit muli ang parehong session, ngunit hindi nananatili ang kontekstong iyon kapag natapos ang session o nag-restart ang application. Gumamit ng pangmatagalang memory para sa mga katotohanan at kagustuhang kailangang manatili sa iba't ibang session, karaniwan sa pamamagitan ng database, vector index, o iba pang persistent na imbakan.

**Halimbawa ng Panandaliang Memory**

Kung magtanong ang user ng “Magkano kaya ang pamasahe sa eroplano papuntang Paris?” at sundan ito ng “Kumusta naman ang matutuluyan doon?”, tinitiyak ng panandaliang memory na alam ng agent na tumutukoy ang “doon” sa “Paris” sa loob ng parehong pag-uusap.

#### Pangmatagalang Memory

Ito ang impormasyong nananatili sa maraming pag-uusap o session. Nagbibigay-daan ito sa mga agent na maalala ang mga kagustuhan ng user, mga dating interaksyon, o pangkalahatang kaalaman sa mahabang panahon. Mahalaga ito para sa pag-personalize.

**Halimbawa ng Pangmatagalang Memory**

Maaaring mag-imbak ang pangmatagalang memory ng impormasyong “Mahilig mag-ski at gumawa ng mga aktibidad sa labas si Ben, gusto niya ng kape habang tanaw ang kabundukan, at iniiwasan niya ang mahihirap na ski slope dahil sa dati niyang pinsala.” Nakaaapekto sa mga rekomendasyon sa mga susunod na pagpaplano ng biyahe ang impormasyong ito, na natutuhan mula sa mga nakaraang interaksyon, kaya nagiging lubos na naka-personalize ang mga ito.

#### Memory ng Persona

Tinutulungan ng espesyalisadong uri ng memory na ito ang agent na bumuo ng pare-parehong “personalidad” o “persona.” Nagbibigay-daan ito sa agent na maalala ang mga detalye tungkol sa sarili nito o sa nilalayong papel nito, kaya nagiging mas tuloy-tuloy at nakatuon ang mga interaksyon.

**Halimbawa ng Memory ng Persona**
Kung idinisenyo ang travel agent bilang isang “dalubhasang tagaplano ng ski,” maaaring patibayin ng memory ng persona ang papel na ito at impluwensiyahan ang mga tugon nito upang umayon sa tono at kaalaman ng isang eksperto.

#### Daloy ng Gawain/Episodic Memory

Iniimbak ng memory na ito ang pagkakasunod-sunod ng mga hakbang na ginagawa ng agent sa isang masalimuot na gawain, kasama ang mga tagumpay at kabiguan. Para itong pag-alala sa mga partikular na “episode” o nakaraang karanasan upang may matutuhan mula sa mga ito.

**Halimbawa ng Episodic Memory**

Kung sinubukan ng agent na mag-book ng partikular na flight ngunit nabigo dahil wala itong bakante, maitatala ng episodic memory ang kabiguang ito. Sa susunod na pagsubok, maaari nitong subukan ang ibang flight o ipaalam sa user ang problema sa paraang mas batay sa kaalaman.

#### Memory ng Entity

Kabilang dito ang pagkuha at pag-alala sa mga partikular na entity (gaya ng mga tao, lugar, o bagay) at mga pangyayari mula sa mga pag-uusap. Nagbibigay-daan ito sa agent na bumuo ng nakaayos na pag-unawa sa mahahalagang elementong napag-usapan.

**Halimbawa ng Memory ng Entity**

Mula sa pag-uusap tungkol sa isang nakaraang biyahe, maaaring kunin ng agent bilang mga entity ang “Paris,” “Eiffel Tower,” at “hapunan sa restawran na Le Chat Noir.” Sa susunod na interaksyon, maaari nitong maalala ang “Le Chat Noir” at mag-alok na gumawa roon ng bagong reserbasyon.

#### Structured RAG (Retrieval Augmented Generation)

Bagama't mas malawak na pamamaraan ang RAG, itinatampok ang “Structured RAG” bilang makapangyarihang teknolohiya ng memory. Kinukuha nito ang siksik at nakaayos na impormasyon mula sa iba't ibang pinagmumulan (mga pag-uusap, email, larawan) at ginagamit ito upang pahusayin ang katumpakan, recall, at bilis ng mga tugon. Hindi tulad ng klasikong RAG na semantic similarity lamang ang batayan, ginagamit ng Structured RAG ang likas na pagkakaayos ng impormasyon.

**Halimbawa ng Structured RAG**

Sa halip na mga keyword lang ang itugma, maaaring suriin ng Structured RAG ang mga detalye ng flight (destinasyon, petsa, oras, airline) mula sa isang email at iimbak ang mga ito sa nakaayos na paraan. Nagbibigay-daan ito sa mga tiyak na tanong gaya ng “Anong flight ang na-book ko papuntang Paris noong Martes?”

## Pagpapatupad at Pag-iimbak ng Memory

Kabilang sa sistematikong proseso ng pagpapatupad ng memory para sa mga AI agent ang **pamamahala ng memory**, na sumasaklaw sa pagbuo, pag-iimbak, pagkuha, pagsasama, pag-update, at maging “paglimot” (o pagbura) ng impormasyon. Partikular na mahalagang aspeto ang pagkuha ng impormasyon.

### Mga Espesyal na Tool para sa Memory

#### Mem0

Isang paraan ng pag-iimbak at pamamahala sa memory ng agent ang paggamit ng mga espesyalisadong tool gaya ng Mem0. Gumagana ang Mem0 bilang patuloy na memory layer, na nagbibigay-daan sa mga agent na maalala ang mga nauugnay na interaksyon, mag-imbak ng mga kagustuhan ng user at kontekstong batay sa katotohanan, at matuto mula sa mga tagumpay at kabiguan sa paglipas ng panahon. Dito, nagiging may estado ang mga agent na dati ay walang estado.

Gumagana ito sa pamamagitan ng **dalawang-yugtong pipeline ng memory: pagkuha at pag-update**. Una, ipinapadala sa serbisyo ng Mem0 ang mga mensaheng idinagdag sa thread ng agent. Gumagamit ito ng Large Language Model (LLM) upang ibuod ang kasaysayan ng pag-uusap at kunin ang mga bagong memory. Pagkatapos, tinutukoy sa yugtong pinatatakbo ng LLM kung idaragdag, babaguhin, o buburahin ang mga memory na ito, at iniimbak ang mga ito sa hybrid na data store na maaaring maglaman ng mga vector, graph, at key-value database. Sinusuportahan din ng sistemang ito ang iba't ibang uri ng memory at maaari nitong isama ang graph memory para pamahalaan ang mga ugnayan ng mga entity.

#### Cognee

Ang isa pang makapangyarihang paraan ay ang paggamit ng **Cognee**, isang open-source na semantic memory para sa mga AI agent na nagbabago ng nakaayos at hindi nakaayos na datos tungo sa mga knowledge graph na mahahanap at sinusuportahan ng mga embedding. Nagbibigay ang Cognee ng **arkitekturang may dalawang store** na pinagsasama ang paghahanap batay sa pagkakahawig ng vector at mga ugnayan sa graph, kaya nauunawaan ng mga agent hindi lang kung aling impormasyon ang magkatulad, kundi pati kung paano magkakaugnay ang mga konsepto.

Mahusay ito sa **hybrid na pagkuha ng impormasyon** na pinagsasama ang pagkakahawig ng vector, istruktura ng graph, at pangangatwiran ng LLM—mula sa paghahanap ng hilaw na chunk hanggang sa pagsagot sa mga tanong na may kamalayan sa graph. Pinananatili ng sistema ang **umuunlad na memory** na nagbabago at lumalawak habang nananatiling mahahanap bilang iisang magkakaugnay na graph, at sumusuporta sa konteksto ng panandaliang session at pangmatagalang persistent memory.

Ipinakikita ng tutorial sa notebook ng Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) kung paano buuin ang pinag-isang memory layer na ito, kasama ang mga praktikal na halimbawa ng pag-ingest ng iba't ibang pinagmumulan ng datos, paglarawan ng knowledge graph, at pagtatanong gamit ang iba't ibang estratehiya sa paghahanap na iniangkop sa mga partikular na pangangailangan ng agent.

### Pag-iimbak ng Memory gamit ang RAG

Bukod sa mga espesyalisadong tool para sa memory gaya ng Mem0, maaari kang gumamit ng matatag na mga serbisyo sa paghahanap gaya ng **Azure AI Search bilang backend para sa pag-iimbak at pagkuha ng mga memory**, lalo na para sa Structured RAG.

Nagbibigay-daan ito sa iyong ibatay sa sarili mong datos ang mga tugon ng agent, upang matiyak na mas nauugnay at tumpak ang mga sagot. Maaaring gamitin ang Azure AI Search para mag-imbak ng mga memory sa paglalakbay na partikular sa user, mga katalogo ng produkto, o anumang iba pang kaalamang partikular sa isang domain.

Sinusuportahan ng Azure AI Search ang mga kakayahan gaya ng **Structured RAG**, na mahusay sa pagkuha at pag- retrieve ng siksik at nakaayos na impormasyon mula sa malalaking dataset gaya ng mga kasaysayan ng pag-uusap, email, o maging mga larawan. Nagbibigay ito ng “katumpakan at recall na higit sa kakayahan ng tao” kumpara sa mga tradisyonal na pamamaraan ng paghahati ng teksto sa mga chunk at pag-embed.

## Paggawa sa mga AI Agent na Nagpapaunlad sa Sarili

Kabilang sa karaniwang pattern para sa mga agent na nagpapaunlad sa sarili ang pagdaragdag ng isang **"agent ng kaalaman"**. Inoobserbahan ng hiwalay na agent na ito ang pangunahing pag-uusap ng user at ng pangunahing agent. Tungkulin nitong:

1. **Tukuyin ang mahalagang impormasyon**: Alamin kung may bahagi ng pag-uusap na dapat itago bilang pangkalahatang kaalaman o partikular na kagustuhan ng user.

2. **Kunin at ibuod**: Pinaikli at binubuod ang mahahalagang natutuhan o kagustuhan mula sa pag-uusap.

3. **I-imbak sa knowledge base**: Panatilihin ang nakuhang impormasyong ito, kadalasan sa vector database, upang makuha ito sa ibang pagkakataon.

4. **Pagyamanin ang mga susunod na query**: Kapag nagpasimula ang user ng bagong query, kinukuha ng agent ng kaalaman ang nauugnay na nakaimbak na impormasyon at idinadagdag ito sa prompt ng user, upang mabigyan ng mahalagang konteksto ang pangunahing agent (katulad ng RAG).

### Mga Pag-optimize para sa Memory

• **Pamamahala sa Latency**: Upang maiwasang bumagal ang mga interaksyon ng user, maaaring gumamit muna ng mas mura at mas mabilis na modelo para mabilis na masuri kung mahalagang iimbak o kunin ang impormasyon; saka lamang tatawagin ang mas masalimuot na proseso ng pagkuha/ng impormasyon kapag kinakailangan.

• **Pagpapanatili ng Knowledge Base**: Habang lumalaki ang knowledge base, maaaring ilipat sa “cold storage” ang impormasyong hindi gaanong ginagamit upang mapamahalaan ang mga gastos.

## May Iba Ka Pa Bang Tanong Tungkol sa Memory ng Agent?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa office hours, at masagot ang mga tanong mo tungkol sa mga AI Agent.
## Nakaraang Aralin

[Context Engineering para sa mga AI Agent](../12-context-engineering/README.md)

## Susunod na Aralin

[Paggalugad sa Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->