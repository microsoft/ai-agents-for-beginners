# Inhinyeriya ng Konteksto para sa mga AI Agent

[![Inhinyeriya ng Konteksto](../../../translated_images/tl/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(I-click ang larawan sa itaas upang mapanood ang video ng araling ito)_

Mahalagang maunawaan ang pagiging kumplikado ng application kung saan ka bubuo ng AI agent upang makagawa ng maaasahan. Kailangan nating bumuo ng mga AI Agent na epektibong namamahala ng impormasyon upang matugunan ang mga kumplikadong pangangailangan na lampas sa prompt engineering.

Sa araling ito, tatalakayin natin kung ano ang inhinyeriya ng konteksto at ang papel nito sa pagbuo ng mga AI agent.

## Panimula

Tatalakayin sa araling ito ang:

• **Kung ano ang Inhinyeriya ng Konteksto** at kung bakit ito naiiba sa prompt engineering.

• **Mga estratehiya para sa epektibong Inhinyeriya ng Konteksto**, kabilang kung paano sumulat, pumili, magpaikli, at magbukod ng impormasyon.

• **Mga Karaniwang Pagpalya ng Konteksto** na maaaring makasira sa paggana ng iyong AI agent at kung paano ito ayusin.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, mauunawaan mo kung paano:

• **Tukuyin ang inhinyeriya ng konteksto** at ibahin ito sa prompt engineering.

• **Tukuyin ang mahahalagang bahagi ng konteksto** sa mga application ng Malalaking Modelo ng Wika (LLM) .

• **Ilapat ang mga estratehiya sa pagsulat, pagpili, pagpapaikli, at pagbubukod ng konteksto** upang mapahusay ang paggana ng agent.

• **Kilalanin ang mga karaniwang pagpalya ng konteksto** gaya ng pagkalason, pagkagambala, pagkalito, at salungatan, at magpatupad ng mga paraan upang mabawasan ang mga ito.

## Ano ang Inhinyeriya ng Konteksto?

Para sa mga AI Agent, ang konteksto ang gumagabay sa pagpaplano ng AI Agent kung anong mga aksyon ang gagawin. Ang inhinyeriya ng konteksto ay ang kasanayan ng pagtiyak na nasa AI Agent ang tamang impormasyon upang maisagawa ang susunod na hakbang ng gawain. Limitado ang laki ng window ng konteksto, kaya bilang mga tagabuo ng agent, kailangan nating bumuo ng mga sistema at proseso upang pamahalaan ang pagdaragdag, pag-aalis, at pagpapaikli ng impormasyon sa window ng konteksto.

### Prompt Engineering kumpara sa Inhinyeriya ng Konteksto

Nakatuon ang prompt engineering sa iisang hanay ng mga nakapirming tagubilin upang epektibong gabayan ang mga AI Agent sa pamamagitan ng hanay ng mga panuntunan. Ang inhinyeriya ng konteksto naman ay ang paraan ng pamamahala sa pabago-bagong hanay ng impormasyon, kabilang ang paunang prompt, upang matiyak na nasa AI Agent ang kailangan nito sa paglipas ng panahon. Ang pangunahing ideya ng inhinyeriya ng konteksto ay gawing nauulit at maaasahan ang prosesong ito.

### Mga Uri ng Konteksto

[![Mga Uri ng Konteksto](../../../translated_images/tl/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Mahalagang tandaan na hindi iisang bagay lang ang konteksto. Maaaring magmula sa iba't ibang pinagmumulan ang impormasyong kailangan ng AI Agent, at responsibilidad nating tiyaking may access ang agent sa mga ito:

Kabilang sa mga uri ng kontekstong maaaring kailangang pamahalaan ng isang AI agent ang:

• **Mga Tagubilin:** Para itong mga “panuntunan” ng agent—mga prompt, mensahe ng system, mga halimbawang few-shot (na nagpapakita sa AI kung paano gumawa ng isang bagay), at mga paglalarawan ng mga tool na magagamit nito. Dito nagtatagpo ang pokus ng prompt engineering at inhinyeriya ng konteksto.

• **Kaalaman:** Saklaw nito ang mga katotohanan, impormasyong nakuha mula sa mga database, o pangmatagalang alaalang naipon ng agent. Kabilang dito ang pagsasama ng Retrieval Augmented Generation (RAG) system kung kailangan ng agent ng access sa iba't ibang imbakan ng kaalaman at database.

• **Mga Tool:** Ito ang mga depinisyon ng mga panlabas na function, API at MCP Server na matatawag ng agent, kasama ang mga feedback (resultang) nakukuha nito mula sa paggamit sa mga ito.

• **Kasaysayan ng Usapan:** Ang nagpapatuloy na pakikipag-usap sa isang user. Habang lumilipas ang panahon, humahaba at nagiging mas kumplikado ang mga usapang ito, kaya kumokonsumo ang mga ito ng espasyo sa window ng konteksto.

• **Mga Kagustuhan ng User:** Impormasyong natutuhan tungkol sa mga gusto o hindi gusto ng user sa paglipas ng panahon. Maaaring itago at gamitin ang mga ito kapag gumagawa ng mahahalagang desisyon upang matulungan ang user.

## Mga Estratehiya para sa Epektibong Inhinyeriya ng Konteksto

### Mga Estratehiya sa Pagpaplano

[![Mga Pinakamahusay na Kasanayan sa Inhinyeriya ng Konteksto](../../../translated_images/tl/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Nagsisimula ang mahusay na inhinyeriya ng konteksto sa mahusay na pagpaplano. Narito ang paraang makatutulong sa iyong simulang pag-isipan kung paano ilalapat ang konsepto ng inhinyeriya ng konteksto:

1. **Tukuyin ang Malinaw na mga Resulta** — Dapat malinaw na tukuyin ang mga resultang inaasahan sa mga gawaing itatalaga sa mga AI Agent. Sagutin ang tanong na “Ano ang magiging kalagayan ng mundo kapag natapos na ng AI Agent ang gawain nito?” Sa madaling salita, anong pagbabago, impormasyon, o tugon ang dapat matanggap ng user pagkatapos makipag-ugnayan sa AI Agent.
2. **Imapa ang Konteksto** — Kapag natukoy mo na ang mga resultang inaasahan sa AI Agent, kailangan mong sagutin ang tanong na “Anong impormasyon ang kailangan ng AI Agent upang makumpleto ang gawaing ito?” Sa ganitong paraan, masisimulan mong imapa kung saan matatagpuan ang impormasyong iyon.
3. **Bumuo ng mga Pipeline ng Konteksto** — Ngayong alam mo na kung nasaan ang impormasyon, kailangan mong sagutin ang tanong na “Paano makukuha ng Agent ang impormasyong ito?” Magagawa ito sa iba't ibang paraan, kabilang ang RAG, paggamit ng mga MCP server at iba pang tool.

### Mga Praktikal na Estratehiya

Mahalaga ang pagpaplano, pero kapag nagsimula nang dumaloy ang impormasyon papunta sa window ng konteksto ng ating agent, kailangan natin ng mga praktikal na estratehiya upang pamahalaan ito:

#### Pamamahala ng Konteksto

Bagama't awtomatikong idaragdag ang ilang impormasyon sa window ng konteksto, nangangahulugan ang inhinyeriya ng konteksto ng mas aktibong pamamahala sa impormasyong ito, na maaaring gawin sa pamamagitan ng ilang estratehiya:

 1. **Scratchpad ng Agent**
 Nagbibigay-daan ito sa AI Agent na magtala ng kaugnay na impormasyon tungkol sa kasalukuyang mga gawain at pakikipag-ugnayan sa user sa loob ng iisang session. Dapat itong nasa labas ng window ng konteksto, sa isang file o runtime object na maaari pang kunin ng agent sa session na ito kung kinakailangan.

 2. **Mga Alaala**
 Mainam ang mga scratchpad sa pamamahala ng impormasyong nasa labas ng window ng konteksto ng iisang session. Nagbibigay-daan ang mga alaala sa mga agent na mag-imbak at kumuha ng kaugnay na impormasyon sa maraming session. Maaaring kabilang dito ang mga buod, kagustuhan ng user, at feedback para sa mga pagpapahusay sa hinaharap.

 3. **Pagpapaikli ng Konteksto**
  Kapag lumaki na ang window ng konteksto at malapit nang mapuno, maaaring gamitin ang mga teknik gaya ng pagbubuod at pagbabawas. Kabilang dito ang pagpapanatili lamang ng pinakanauugnay na impormasyon o pag-aalis ng mga mas lumang mensahe.
  
 4. **Mga Multi-Agent System**
  Isang anyo ng inhinyeriya ng konteksto ang pagbuo ng multi-agent system dahil may sariling window ng konteksto ang bawat agent. Kailangan ding planuhin habang binubuo ang mga sistemang ito kung paano ibabahagi at ipapasa ang kontekstong iyon sa iba't ibang agent.
  
 5. **Mga Sandbox Environment**
  Kung kailangang magpatakbo ng code ang isang agent o magproseso ng maraming impormasyon sa isang dokumento, maaaring mangailangan ito ng maraming token upang maproseso ang mga resulta. Sa halip na itago ang lahat ng ito sa window ng konteksto, maaaring gumamit ang agent ng sandbox environment na magpapatakbo ng code at magbabasa lamang ng mga resulta at iba pang kaugnay na impormasyon.
  
 6. **Mga Object ng Runtime State**
   Ginagawa ito sa pamamagitan ng paglikha ng mga lalagyan ng impormasyon upang pamahalaan ang mga sitwasyong kailangang ma-access ng Agent ang partikular na impormasyon. Para sa isang kumplikadong gawain, mabibigyang-daan nito ang Agent na itabi nang sunud-sunod ang mga resulta ng bawat hakbang ng mga subtask, upang manatiling nakatuon ang konteksto sa partikular na subtask na iyon.

#### Pagsisiyasat sa Konteksto

Pagkatapos gamitin ang isa sa mga estratehiyang ito, mainam na tingnan kung ano talaga ang natanggap ng susunod na tawag sa modelo. Isang kapaki-pakinabang na tanong sa pag-debug ang:

> Napakaraming konteksto ba ang na-load ng agent, maling konteksto, o hindi nito nakuha ang kontekstong kailangan nito?

Hindi mo kailangang magtala ng mga hilaw na prompt, output ng tool, o laman ng mga alaala upang masagot ang tanong na iyon. Sa production, mas piliin ang maliliit na rekord ng pagsisiyasat sa konteksto na nagtatala ng mga bilang, id, hash, at label ng patakaran:

- **Pagpili:** Subaybayan kung ilang kandidatong chunk, tool, o alaala ang isinaalang-alang, ilan ang pinili, at kung anong panuntunan o score ang naging dahilan ng pagsala sa iba.
- **Pagpapaikli:** Itala ang saklaw ng pinagmulan o trace id, ang id ng buod, ang tinatayang bilang ng token bago at pagkatapos paikliin, at kung hindi isinama ang hilaw na nilalaman sa susunod na tawag.
- **Pagbubukod:** Itala kung aling subtask ang pinatakbo sa hiwalay na agent, session, o sandbox, kung anong limitadong buod ang ibinalik, at kung nanatili sa labas ng konteksto ng parent agent ang malaking output ng tool.
- **Memory at RAG:** Itago ang mga id ng dokumentong nakuha, id ng alaala, score, mga piniling id, at katayuan ng pagtatago ng sensitibong impormasyon sa halip na ang buong tekstong nakuha.
- **Kaligtasan at privacy:** Mas piliin ang mga hash, id, pangkat ng token, at label ng patakaran kaysa sa sensitibong teksto ng prompt, argumento ng tool, resulta ng tool, o laman ng alaala ng user.

Hindi layunin ang magpanatili ng mas maraming konteksto. Layunin nitong mag-iwan ng sapat na ebidensiya upang matukoy ng developer kung aling estratehiya sa konteksto ang ginamit at kung binago nito ang susunod na tawag sa modelo sa paraang nilayon.

### Halimbawa ng Inhinyeriya ng Konteksto

Sabihin nating gusto nating **"Ipag-book mo ako ng biyahe papuntang Paris."**

• Maaaring ganito lang ang sagot ng isang simpleng agent na prompt engineering lang ang ginagamit: **"Sige, kailan mo gustong pumunta sa Paris?**". Direktang tanong mo lang ang pinroseso nito noong panahong nagtanong ang user.

• Mas marami pa ang gagawin ng agent na gumagamit ng mga estratehiya sa inhinyeriya ng konteksto na tinalakay. Bago pa man sumagot, maaaring gawin ng system nito ang sumusunod:

  ◦ **Suriin ang iyong kalendaryo** upang makita kung kailan ka bakante (kumuha ng datos sa totoong oras).

 ◦ **Alalahanin ang mga dating kagustuhan mo sa paglalakbay** (mula sa pangmatagalang memorya) gaya ng gusto mong airline, badyet, o kung mas gusto mo ang mga direktang flight.

 ◦ **Tukuyin ang mga available na tool** para sa pag-book ng flight at hotel.

- Pagkatapos, maaaring ganito ang halimbawang tugon: “Kumusta [Your Name]! Nakikita kong bakante ka sa unang linggo ng Oktubre. Gusto mo bang maghanap ako ng mga direktang flight papuntang Paris [Preferred Airline] na pasok sa dati mong badyet na [Budget]?” Ipinakikita ng mas mayaman at nakabatay sa kontekstong tugong ito ang kapangyarihan ng inhinyeriya ng konteksto.

## Mga Karaniwang Pagpalya ng Konteksto

### Pagkalason sa Konteksto

**Ano ito:** Kapag may halusinasyon (maling impormasyong nilikha ng LLM) o error na nakapasok sa konteksto at paulit-ulit na binabanggit, na nagiging sanhi upang maghangad ang agent ng mga imposibleng layunin o bumuo ng mga walang-katuturang estratehiya.

**Ano ang gagawin:** Magpatupad ng **pagpapatunay sa konteksto** at **pagkuwarentina**. Patunayan ang impormasyon bago ito idagdag sa pangmatagalang memorya. Kapag may natukoy na posibleng pagkalason, magsimula ng mga bagong thread ng konteksto upang hindi kumalat ang maling impormasyon.

**Halimbawa sa Pag-book ng Biyahe:** Nagha-hallucinate ang agent mo ng **direktang flight mula sa maliit na lokal na paliparan papunta sa malayong internasyonal na lungsod** na wala namang mga internasyonal na flight. Nai-save sa konteksto ang detalyeng ito tungkol sa hindi umiiral na flight. Sa susunod na hihilingin mong mag-book ang agent, paulit-ulit nitong susubukang maghanap ng tiket para sa imposibleng rutang ito, kaya paulit-ulit itong magkakamali.

**Solusyon:** Magpatupad ng hakbang na **nagpapatunay sa pag-iral ng flight at mga ruta gamit ang real-time API** _bago_ idagdag ang detalye ng flight sa gumaganang konteksto ng agent. Kapag nabigo ang pagpapatunay, “ikukuwarentina” ang maling impormasyon at hindi na ito gagamitin.

### Pagkagambala sa Konteksto

**Ano ito:** Kapag napakalaki na ng konteksto at labis na nakatuon ang modelo sa naipong kasaysayan sa halip na gamitin ang mga natutuhan nito sa pagsasanay, kaya nauuwi ito sa mga paulit-ulit o hindi nakatutulong na kilos. Maaaring magsimulang magkamali ang mga modelo bago pa mapuno ang window ng konteksto.

**Ano ang gagawin:** Gumamit ng **pagbubuod ng konteksto**. Pana-panahong paikliin ang naipong impormasyon bilang mas maiikling buod, panatilihin ang mahahalagang detalye habang inaalis ang paulit-ulit na kasaysayan. Nakakatulong ito upang “i-reset” ang pokus.

**Halimbawa sa Pag-book ng Biyahe:** Matagal na kayong nag-uusap tungkol sa iba't ibang pangarap mong destinasyon sa paglalakbay, kabilang ang detalyadong pagkukuwento mo tungkol sa backpacking trip mo dalawang taon na ang nakalipas. Nang sa wakas ay hilingin mong **"hanapan ako ng murang flight para sa** **susunod na buwan****,"** nabibigatan ang agent sa mga luma at walang-kaugnayang detalye at patuloy itong nagtatanong tungkol sa mga gamit mo sa backpacking o mga dating itinerary, sa halip na asikasuhin ang kasalukuyan mong kahilingan.

**Solusyon:** Pagkatapos ng takdang bilang ng mga palitan o kapag lumaki na nang husto ang konteksto, dapat **ibuod ng agent ang pinakabago at pinakanauugnay na mga bahagi ng usapan** — na nakatuon sa kasalukuyan mong mga petsa at destinasyon sa paglalakbay — at gamitin ang pinaikling buod na iyon sa susunod na tawag sa LLM, habang inaalis ang mga dating usapang hindi gaanong nauugnay.

### Pagkalito sa Konteksto

**Ano ito:** Kapag nagiging sanhi ang hindi kinakailangang konteksto, na kadalasang nagmumula sa napakaraming available na tool, upang makabuo ang modelo ng masasamang tugon o tumawag ng mga walang-kaugnayang tool. Lalo itong karaniwan sa mas maliliit na modelo.

**Ano ang gagawin:** Magpatupad ng **pamamahala sa hanay ng mga tool** gamit ang mga teknik ng RAG. Itago ang mga paglalarawan ng tool sa vector database at piliin _lamang_ ang mga tool na pinakanauugnay sa bawat partikular na gawain. Ipinakikita ng pananaliksik na dapat limitahan sa wala pang 30 ang pagpili ng mga tool.

**Halimbawa sa Pag-book ng Biyahe:** May access ang agent mo sa dose-dosenang tool: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, at iba pa. Itatanong mo, **"Ano ang pinakamainam na paraan para makapaglibot sa Paris?"** Dahil napakaraming tool, nalilito ang agent at sinusubukang tawagin ang `book_flight` _sa loob ng_ Paris, o `rent_car` kahit mas gusto mo ang pampublikong transportasyon, dahil maaaring magkahawig ang mga paglalarawan ng tool o hindi lang nito matukoy kung alin ang pinakamainam.

**Solusyon:** Gumamit ng **RAG sa mga paglalarawan ng tool**. Kapag nagtanong ka tungkol sa paglilibot sa Paris, dinamikong kinukuha ng system ang _lamang_ mga tool na pinakanauugnay, gaya ng `rent_car` o `public_transport_info` batay sa iyong tanong, at nagpapakita sa LLM ng nakatuong “hanay” ng mga tool.

### Salungatan sa Konteksto

**Ano ito:** Kapag may magkakasalungat na impormasyon sa konteksto, na nagiging sanhi ng hindi magkakatugmang pangangatwiran o masasamang panghuling tugon. Madalas itong nangyayari kapag dumarating nang paunti-unti ang impormasyon at nananatili sa konteksto ang mga naunang maling palagay.

**Ano ang gagawin:** Gumamit ng **pagbabawas ng konteksto** at **paglilipat sa labas**. Nangangahulugan ang pagbabawas ng pag-aalis ng laos o salungat na impormasyon habang dumarating ang mga bagong detalye. Nagbibigay naman ang paglilipat sa labas sa modelo ng hiwalay na workspace na “scratchpad” upang maproseso ang impormasyon nang hindi nagkakalat sa pangunahing konteksto.

**Halimbawa ng Pag-book ng Biyahe:** Una mong sasabihin sa iyong ahente, **"Gusto kong bumiyahe sa economy class."** Sa bandang huli ng pag-uusap, magbabago ang isip mo at sasabihin mo, **"Sa totoo lang, business class na lang tayo para sa biyaheng ito."** Kung mananatili sa konteksto ang dalawang tagubiling ito, maaaring makatanggap ang ahente ng magkakasalungat na resulta ng paghahanap o malito kung aling kagustuhan ang dapat unahin.

**Solusyon:** Ipatupad ang **paglilinis ng konteksto**. Kapag sumasalungat ang isang bagong tagubilin sa luma, inaalis sa konteksto ang lumang tagubilin o tahasang pinapalitan ito. Bilang alternatibo, maaaring gumamit ang ahente ng **scratchpad** upang ayusin ang magkakasalungat na kagustuhan bago magpasya, nang sa gayon ay ang pinal at magkakaugnay na tagubilin lamang ang gumabay sa mga kilos nito.

## May Iba Ka Pa Bang Tanong Tungkol sa Context Engineering?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.
## Nakaraang Aralin

[Mga Protokol ng Ahente](../11-agentic-protocols/README.md)

## Susunod na Aralin

[Memorya para sa mga AI Agent](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->