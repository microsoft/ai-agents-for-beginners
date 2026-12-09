[![Disenyo ng Multi-Agent](../../../translated_images/tl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

# Mga pattern ng disenyo ng multi-agent

Sa sandaling magsimula kang gumawa ng proyektong kinasasangkutan ng maraming agent, kakailanganin mong isaalang-alang ang pattern ng disenyo ng multi-agent. Gayunpaman, maaaring hindi agad malinaw kung kailan lilipat sa paggamit ng maraming agent at kung ano ang mga pakinabang nito.

## Panimula

Gumagamit ang [notebook ng multi-agent](./code_samples/08-python-agent-framework.ipynb) ng isang deployment ng Foundry para sa lahat ng agent. Kumpletuhin ang [pagse-set up ng kurso](../00-course-setup/README.md#verify-your-setup); hindi kailangan ng koneksyon sa Bing para sa notebook na ito.

Sa araling ito, sasagutin natin ang mga sumusunod na tanong:

- Anong mga sitwasyon ang angkop para sa maraming agent?
- Ano ang mga pakinabang ng paggamit ng maraming agent kumpara sa iisang agent na gumagawa ng maraming gawain?
- Ano ang mga pangunahing bahagi sa pagpapatupad ng pattern ng disenyo ng multi-agent?
- Paano natin makikita kung paano nakikipag-ugnayan ang maraming agent sa isa't isa?

## Mga Layunin sa Pagkatuto

Pagkatapos ng araling ito, dapat ay magagawa mong:

- Tukuyin ang mga sitwasyong angkop para sa maraming agent
- Makilala ang mga pakinabang ng paggamit ng maraming agent kumpara sa iisang agent.
- Maunawaan ang mga pangunahing bahagi sa pagpapatupad ng pattern ng disenyo ng multi-agent.

Ano ang mas malawak na pananaw?

*Ang mga multi-agent ay isang pattern ng disenyo na nagbibigay-daan sa maraming agent na magtulungan upang makamit ang iisang layunin*.

Malawakang ginagamit ang pattern na ito sa iba't ibang larangan, kabilang ang robotics, mga autonomous system, at distributed computing.

## Mga Sitwasyong Angkop para sa Maraming Agent

Kung gayon, anong mga sitwasyon ang angkop gamitan ng maraming agent? Maraming sitwasyon kung saan kapaki-pakinabang ang paggamit ng maraming agent, lalo na sa mga sumusunod na kaso:

- **Malalaking workload**: Maaaring hatiin ang malalaking workload sa mas maliliit na gawain at italaga ang mga ito sa iba't ibang agent, kaya posibleng maisagawa nang sabay-sabay at matapos nang mas mabilis. Halimbawa nito ang malaking gawain sa pagpoproseso ng data.
- **Mga kumplikadong gawain**: Tulad ng malalaking workload, maaaring hatiin ang mga kumplikadong gawain sa mas maliliit na gawain at italaga ang mga ito sa iba't ibang agent, na bawat isa ay espesyalisado sa isang partikular na aspeto ng gawain. Magandang halimbawa nito ang mga autonomous na sasakyan, kung saan pinamamahalaan ng iba't ibang agent ang nabigasyon, pagtukoy ng balakid, at pakikipag-ugnayan sa iba pang sasakyan.
- **Iba't ibang kadalubhasaan**: Maaaring may iba't ibang kadalubhasaan ang mga agent, kaya mas epektibo nilang mahahawakan ang iba't ibang aspeto ng isang gawain kaysa sa iisang agent. Magandang halimbawa nito ang pangangalagang pangkalusugan, kung saan maaaring pamahalaan ng mga agent ang pagsusuri, mga plano sa paggamot, at pagsubaybay sa pasyente.

## Mga Pakinabang ng Paggamit ng Maraming Agent Kumpara sa Iisang Agent

Maaaring maging mahusay ang sistemang may iisang agent para sa mga simpleng gawain, ngunit para sa mas kumplikadong mga gawain, may ilang pakinabang ang paggamit ng maraming agent:

- **Espesyalisasyon**: Maaaring espesyalisahin ang bawat agent para sa isang partikular na gawain. Kapag walang espesyalisasyon ang iisang agent, magkakaroon ka ng agent na kayang gawin ang lahat ngunit maaaring malito kung ano ang gagawin kapag humarap ito sa isang kumplikadong gawain. Halimbawa, maaari itong gumawa ng gawaing hindi nito pinakaangkop gawin.
- **Scalability**: Mas madaling palakihin ang mga system sa pamamagitan ng pagdaragdag ng mas maraming agent kaysa sa labis na pagpapabigat sa iisang agent.
- **Fault Tolerance**: Kung pumalya ang isang agent, maaari pa ring magpatuloy ang paggana ng iba, na tumitiyak sa pagiging maaasahan ng system.

Tingnan natin ang isang halimbawa: mag-book tayo ng biyahe para sa isang user. Kailangang pangasiwaan ng sistemang may iisang agent ang lahat ng aspeto ng proseso ng pag-book ng biyahe, mula sa paghahanap ng mga flight hanggang sa pag-book ng mga hotel at rental car. Para magawa ito ng iisang agent, kakailanganin nito ng mga tool para pangasiwaan ang lahat ng gawaing ito. Maaari itong magresulta sa isang kumplikado at monolitikong system na mahirap panatilihin at palakihin. Sa kabilang banda, maaaring magkaroon ang sistemang multi-agent ng iba't ibang agent na espesyalisado sa paghahanap ng mga flight, pag-book ng mga hotel, at pag-book ng mga rental car. Gagawin nitong mas modular, mas madaling panatilihin, at mas madaling palakihin ang system.

Ihambing ito sa isang ahensiya ng paglalakbay na pinatatakbo bilang maliit na tindahang pampamilya kumpara sa isang ahensiya ng paglalakbay na pinatatakbo bilang prangkisa. Iisang agent ang hahawak sa lahat ng aspeto ng proseso ng pag-book ng biyahe sa maliit na tindahang pampamilya, samantalang iba't ibang agent ang hahawak sa iba't ibang aspeto ng proseso ng pag-book ng biyahe sa prangkisa.

## Mga Pangunahing Bahagi sa Pagpapatupad ng Pattern ng Disenyo ng Multi-Agent

Bago mo maipatupad ang pattern ng disenyo ng multi-agent, kailangan mong maunawaan ang mga pangunahing bahaging bumubuo sa pattern na ito.

Para maging mas kongkreto ito, balikan natin ang halimbawa ng pag-book ng biyahe para sa isang user. Sa kasong ito, kabilang sa mga pangunahing bahagi ang:

- **Komunikasyon ng mga Agent**: Kailangang makipag-ugnayan at magbahagi ng impormasyon tungkol sa mga kagustuhan at limitasyon ng user ang mga agent na naghahanap ng mga flight, nagbu-book ng mga hotel, at nagbu-book ng mga rental car. Kailangan mong magpasya kung anong mga protocol at pamamaraan ang gagamitin para sa komunikasyong ito. Sa praktika, nangangahulugan ito na kailangang makipag-ugnayan ang agent na naghahanap ng mga flight sa agent na nagbu-book ng mga hotel upang matiyak na naka-book ang hotel para sa mga kaparehong petsa ng flight. Nangangahulugan itong kailangang magbahagi ang mga agent ng impormasyon tungkol sa mga petsa ng biyahe ng user, kaya kailangan mong magpasya *kung aling mga agent ang magbabahagi ng impormasyon at kung paano nila ito ibabahagi*.
- **Mga Mekanismo ng Koordinasyon**: Kailangang iugnay ng mga agent ang kanilang mga kilos upang matiyak na natutugunan ang mga kagustuhan at limitasyon ng user. Maaaring kagustuhan ng user na malapit sa paliparan ang hotel, samantalang maaaring limitasyon naman na sa paliparan lang available ang mga rental car. Nangangahulugan ito na kailangang makipag-ugnayan ang agent na nagbu-book ng mga hotel sa agent na nagbu-book ng mga rental car upang matiyak na natutugunan ang mga kagustuhan at limitasyon ng user. Nangangahulugan itong kailangan mong magpasya *kung paano uugnayin ng mga agent ang kanilang mga kilos*.
- **Arkitektura ng Agent**: Kailangang magkaroon ang mga agent ng panloob na istrukturang magagamit nila sa pagpapasya at pagkatuto mula sa kanilang mga pakikipag-ugnayan sa user. Nangangahulugan ito na kailangang magkaroon ang agent na naghahanap ng mga flight ng panloob na istrukturang magagamit nito sa pagpapasya kung aling mga flight ang irerekomenda sa user. Nangangahulugan itong kailangan mong magpasya *kung paano magpapasya at matututo ang mga agent mula sa kanilang mga pakikipag-ugnayan sa user*. Halimbawa, maaaring gumamit ang agent na naghahanap ng mga flight ng machine learning model para magrekomenda ng mga flight sa user batay sa mga dati nitong kagustuhan.
- **Pagkakita sa mga Pakikipag-ugnayan ng Maraming Agent**: Kailangan mong makita kung paano nakikipag-ugnayan ang maraming agent sa isa't isa. Nangangahulugan ito na kailangan mo ng mga tool at pamamaraan para subaybayan ang mga aktibidad at pakikipag-ugnayan ng mga agent. Maaaring kabilang dito ang mga tool para sa pag-log at pagsubaybay, mga tool para sa visualization, at mga sukatan ng performance.
- **Mga Pattern ng Multi-Agent**: May iba't ibang pattern sa pagpapatupad ng mga multi-agent system, gaya ng mga sentralisado, desentralisado, at hybrid na arkitektura. Kailangan mong magpasya kung aling pattern ang pinakaangkop sa iyong gamit.
- **Pakikilahok ng Tao**: Sa karamihan ng mga kaso, may taong makikilahok sa proseso, at kailangan mong turuan ang mga agent kung kailan hihingi ng tulong sa tao. Maaaring humiling ang user ng partikular na hotel o flight na hindi inirekomenda ng mga agent, o humingi ng kumpirmasyon bago mag-book ng flight o hotel.

## Pagkakita sa mga Pakikipag-ugnayan ng Maraming Agent

Mahalagang makita mo kung paano nakikipag-ugnayan ang maraming agent sa isa't isa. Mahalaga ang kakayahang ito para sa pag-debug, pag-optimize, at pagtitiyak sa pagiging epektibo ng buong system. Para magawa ito, kailangan mo ng mga tool at pamamaraan para subaybayan ang mga aktibidad at pakikipag-ugnayan ng mga agent. Maaaring kabilang dito ang mga tool para sa pag-log at pagsubaybay, mga tool para sa visualization, at mga sukatan ng performance.

Halimbawa, sa pag-book ng biyahe para sa isang user, maaari kang magkaroon ng dashboard na nagpapakita sa katayuan ng bawat agent, mga kagustuhan at limitasyon ng user, at mga pakikipag-ugnayan ng mga agent. Maaaring ipakita ng dashboard na ito ang mga petsa ng biyahe ng user, ang mga flight na inirekomenda ng agent ng flight, ang mga hotel na inirekomenda ng agent ng hotel, at ang mga rental car na inirekomenda ng agent ng rental car. Magbibigay ito sa iyo ng malinaw na pananaw kung paano nakikipag-ugnayan ang mga agent sa isa't isa at kung natutugunan ang mga kagustuhan at limitasyon ng user.

Suriin natin nang mas detalyado ang bawat isa sa mga aspetong ito.

- **Mga Tool para sa Pag-log at Pagsubaybay**: Dapat kang magtala ng bawat kilos na ginagawa ng isang agent. Maaaring mag-imbak ang isang talaan ng impormasyon tungkol sa agent na gumawa ng kilos, sa ginawang kilos, sa oras ng pagkilos, at sa naging resulta nito. Magagamit ang impormasyong ito sa pag-debug, pag-optimize, at iba pa.

- **Mga Tool para sa Visualization**: Makakatulong ang mga tool para sa visualization na makita mo ang mga pakikipag-ugnayan sa pagitan ng mga agent sa mas madaling maunawaang paraan. Halimbawa, maaari kang magkaroon ng graph na nagpapakita ng daloy ng impormasyon sa pagitan ng mga agent. Makakatulong ito sa pagtukoy ng mga bottleneck, kawalan ng kahusayan, at iba pang problema sa system.

- **Mga Sukatan ng Performance**: Makakatulong ang mga sukatan ng performance na subaybayan ang pagiging epektibo ng multi-agent system. Halimbawa, maaari mong subaybayan ang tagal ng pagkumpleto ng isang gawain, ang dami ng mga gawaing nakukumpleto sa bawat yunit ng oras, at ang katumpakan ng mga rekomendasyong ginagawa ng mga agent. Makakatulong ang impormasyong ito sa pagtukoy ng mga bahaging kailangang pagbutihin at sa pag-optimize ng system.

## Mga Pattern ng Multi-Agent

Talakayin natin ang ilang kongkretong pattern na magagamit natin sa paggawa ng mga multi-agent app. Narito ang ilang kawili-wiling pattern na dapat isaalang-alang:

### Panggrupong chat

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application para sa panggrupong chat kung saan maaaring makipag-ugnayan sa isa't isa ang maraming agent. Kabilang sa mga karaniwang gamit ng pattern na ito ang pakikipagtulungan ng team, suporta sa customer, at social networking.

Sa pattern na ito, kumakatawan ang bawat agent sa isang user sa panggrupong chat, at nagpapalitan ng mga mensahe ang mga agent gamit ang isang messaging protocol. Maaaring magpadala ng mga mensahe ang mga agent sa panggrupong chat, tumanggap ng mga mensahe mula rito, at tumugon sa mga mensahe ng iba pang agent.

Maaaring ipatupad ang pattern na ito gamit ang sentralisadong arkitektura kung saan niruruta ang lahat ng mensahe sa pamamagitan ng isang sentral na server, o desentralisadong arkitektura kung saan direktang ipinagpapalitan ang mga mensahe.

![Panggrupong chat](../../../translated_images/tl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Paglilipat ng gawain

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application kung saan maaaring ipasa ng maraming agent ang mga gawain sa isa't isa.

Kabilang sa mga karaniwang gamit ng pattern na ito ang suporta sa customer, pamamahala ng gawain, at pag-automate ng workflow.

Sa pattern na ito, kumakatawan ang bawat agent sa isang gawain o hakbang sa isang workflow, at maaaring magpasa ang mga agent ng mga gawain sa ibang agent batay sa mga paunang itinakdang tuntunin.

![Pagpasa ng gawain](../../../translated_images/tl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Collaborative filtering

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application kung saan maaaring magtulungan ang maraming agent sa pagbibigay ng mga rekomendasyon sa mga user.

Kapaki-pakinabang ang pagtutulungan ng maraming agent dahil maaaring may iba't ibang kadalubhasaan ang bawat agent at maaari silang mag-ambag sa proseso ng pagrerekomenda sa iba't ibang paraan.

Halimbawa, gusto ng isang user ng rekomendasyon kung anong stock ang pinakamainam bilhin sa stock market.

- **Eksperto sa industriya**:. Maaaring eksperto ang isang agent sa isang partikular na industriya.
- **Teknikal na pagsusuri**: Maaaring eksperto ang isa pang agent sa teknikal na pagsusuri.
- **Pangunahing pagsusuri**: at maaaring eksperto naman ang isa pang agent sa pangunahing pagsusuri. Sa pagtutulungan, makakapagbigay ang mga agent na ito ng mas komprehensibong rekomendasyon sa user.

![Rekomendasyon](../../../translated_images/tl/multi-agent-filtering.d959cb129dc9f608.webp)

## Sitwasyon: Proseso ng refund

Isaalang-alang ang sitwasyong sinusubukan ng isang customer na humingi ng refund para sa isang produkto. Maaaring maraming agent ang kasangkot sa prosesong ito, ngunit hatiin natin sila sa mga agent na partikular sa prosesong ito at mga pangkalahatang agent na magagamit sa iba pang proseso.

**Mga agent na partikular sa proseso ng refund**:

Narito ang ilan sa mga agent na maaaring kasangkot sa proseso ng refund:

- **Agent ng customer**: Kumakatawan ang agent na ito sa customer at responsable ito sa pagsisimula ng proseso ng refund.
- **Agent ng nagbebenta**: Kumakatawan ang agent na ito sa nagbebenta at responsable ito sa pagproseso ng refund.
- **Agent ng pagbabayad**: Kumakatawan ang agent na ito sa proseso ng pagbabayad at responsable ito sa pagsasauli ng bayad sa customer.
- **Agent ng paglutas**: Kumakatawan ang agent na ito sa proseso ng paglutas at responsable ito sa paglutas ng anumang problemang lumitaw habang isinasagawa ang proseso ng refund.
- **Agent ng pagsunod**: Kumakatawan ang agent na ito sa proseso ng pagsunod at responsable ito sa pagtitiyak na sumusunod ang proseso ng refund sa mga regulasyon at patakaran.

**Mga pangkalahatang agent**:

Magagamit ang mga agent na ito sa iba pang bahagi ng iyong negosyo.

- **Agent ng pagpapadala**: Kumakatawan ang agent na ito sa proseso ng pagpapadala at responsable ito sa pagpapadala ng produkto pabalik sa nagbebenta. Magagamit ang agent na ito kapwa sa proseso ng refund at sa pangkalahatang pagpapadala ng produktong binili, halimbawa.
- **Agent ng feedback**: Kumakatawan ang agent na ito sa proseso ng pangangalap ng feedback at responsable ito sa pagkolekta ng feedback mula sa customer. Maaaring mangalap ng feedback anumang oras, hindi lamang sa proseso ng refund.
- **Agent ng pag-eskalate**: Kumakatawan ang agent na ito sa proseso ng pag-eskalate at responsable ito sa pag-akyat ng mga isyu sa mas mataas na antas ng suporta. Magagamit mo ang ganitong uri ng agent sa anumang prosesong nangangailangan ng pag-eskalate ng isyu.
- **Agent ng mga abiso**: Kumakatawan ang agent na ito sa proseso ng pagpapadala ng mga abiso at responsable ito sa pagpapadala ng mga abiso sa customer sa iba't ibang yugto ng proseso ng refund.
- **Agent ng analytics**: Kumakatawan ang agent na ito sa proseso ng analytics at responsable ito sa pagsusuri ng data na may kaugnayan sa proseso ng refund.
- **Agent ng audit**: Kumakatawan ang agent na ito sa proseso ng audit at responsable ito sa pag-audit sa proseso ng refund upang matiyak na isinasagawa ito nang tama.
- **Agent ng pag-uulat**: Kumakatawan ang agent na ito sa proseso ng pag-uulat at responsable ito sa paggawa ng mga ulat tungkol sa proseso ng refund.
- **Agent ng kaalaman**: Kumakatawan ang agent na ito sa proseso ng pamamahala ng kaalaman at responsable ito sa pagpapanatili ng knowledge base ng impormasyong may kaugnayan sa proseso ng refund. Maaaring may kaalaman ang agent na ito kapwa tungkol sa mga refund at sa iba pang bahagi ng iyong negosyo.
- **Agent ng seguridad**: Kumakatawan ang agent na ito sa proseso ng seguridad at responsable ito sa pagtiyak sa seguridad ng proseso ng refund.
- **Agent ng kalidad**: Kumakatawan ang agent na ito sa proseso ng kalidad at responsable ito sa pagtiyak sa kalidad ng proseso ng refund.

Medyo marami-rami ang mga agent na nakalista sa itaas, kapwa iyong partikular sa proseso ng refund at iyong mga pangkalahatang agent na magagamit sa iba pang bahagi ng iyong negosyo. Sana ay mabigyan ka nito ng ideya kung paano magpasya kung aling mga agent ang gagamitin sa iyong multi-agent system.

## Takdang-Aralin

Magdisenyo ng sistemang multi-ahente para sa proseso ng suporta sa customer. Tukuyin ang mga ahenteng kasangkot sa proseso, ang kanilang mga tungkulin at responsibilidad, at kung paano sila nakikipag-ugnayan sa isa't isa. Isaalang-alang kapwa ang mga ahenteng partikular sa proseso ng suporta sa customer at ang mga pangkalahatang ahente na magagamit sa iba pang bahagi ng iyong negosyo.

> Pag-isipan muna ito bago basahin ang sumusunod na solusyon; maaaring kailangan mo ng mas maraming ahente kaysa sa inaakala mo.

> TIP: Pag-isipan ang iba't ibang yugto ng proseso ng suporta sa customer at isaalang-alang din ang mga ahenteng kailangan para sa anumang sistema.

## Solusyon

[Solusyon](./solution/solution.md)

## Pagsusuri ng kaalaman

### Tanong 1

Aling sitwasyon ang pinakanaaangkop para sa isang sistemang multi-ahente?

- [ ] A1: Sumasagot ang isang bot ng suporta sa mga karaniwang tanong gamit ang isang base ng kaalaman at kaunting mga tool.
- [ ] A2: Nangangailangan ang isang daloy ng trabaho para sa refund ng magkakahiwalay na tungkulin para sa pandaraya, pagbabayad, at pagsunod sa mga regulasyon, na bawat isa ay may sariling mga tool, at kailangang pag-ugnayin ang kanilang mga resulta.
- [ ] A3: Dumarating nang libo-libo kada oras ang iisang simpleng kahilingan para sa pag-uuri.

### Tanong 2

Kailan karaniwang mas mabuting piliin ang iisang ahente?

- [ ] A1: Kayang asikasuhin ang gawain gamit ang iisang hanay ng mga tagubilin at tool, nang hindi ipinapasa sa mga espesyalista.
- [ ] A2: May access ang ahente sa mahigit isang tool.
- [ ] A3: Nangangailangan ang daloy ng trabaho ng magkakahiwalay na tungkulin na may magkakaibang pahintulot at mga hiwalay na talaan para sa audit.

[Pagsusulit tungkol sa solusyon](./solution/solution-quiz.md)

## Buod

Sa araling ito, sinuri natin ang padron ng disenyong multi-ahente, kabilang ang mga sitwasyong angkop gumamit ng maraming ahente, ang mga bentahe ng paggamit ng maraming ahente kumpara sa iisang ahente, ang mga pangunahing bahagi ng pagpapatupad ng padron ng disenyong multi-ahente, at kung paano makita kung paano nakikipag-ugnayan ang maraming ahente sa isa't isa.

### May iba ka pa bang tanong tungkol sa Padron ng Disenyong Multi-Ahente?

Sumali sa [Discord ng Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang mag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa mga AI Agent.

## Mga karagdagang mapagkukunan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasyon ng Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Mga padron ng disenyong agentic</a>


## Nakaraang Aralin

[Pagpaplano ng Disenyo](../07-planning-design/README.md)

## Susunod na Aralin

[Metakognisyon sa mga AI Agent](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->