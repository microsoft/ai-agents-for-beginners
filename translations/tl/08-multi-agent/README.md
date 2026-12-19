[![Disenyong Multi-Agent](../../../translated_images/tl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

# Mga pattern ng disenyong multi-agent

Sa sandaling magsimula kang gumawa ng proyektong may maraming agent, kakailanganin mong isaalang-alang ang pattern ng disenyong multi-agent. Gayunman, maaaring hindi agad malinaw kung kailan lilipat sa paggamit ng maraming agent at kung ano ang mga pakinabang nito.

## Panimula

Ang [notebook na multi-agent](./code_samples/08-python-agent-framework.ipynb) ay gumagamit ng iisang deployment sa Foundry para sa lahat ng agent. Kumpletuhin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup); hindi kailangan ng koneksyon sa Bing para sa notebook na ito.

Sa araling ito, sasagutin natin ang mga sumusunod na tanong:

- Sa anong mga sitwasyon angkop gamitin ang maraming agent?
- Ano ang mga pakinabang ng paggamit ng maraming agent kumpara sa iisang agent na gumagawa ng maraming gawain?
- Ano-ano ang mga batayang bahagi sa pagpapatupad ng pattern ng disenyong multi-agent?
- Paano natin mamamasdan kung paano nakikipag-ugnayan ang maraming agent sa isa't isa?

## Mga Layunin sa Pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Tukuyin ang mga sitwasyong angkop gamitin ang maraming agent
- Kilalanin ang mga pakinabang ng paggamit ng maraming agent kumpara sa iisang agent.
- Unawain ang mga batayang bahagi sa pagpapatupad ng pattern ng disenyong multi-agent.

Ano ang mas malawak na konteksto?

*Ang multi-agent ay isang pattern ng disenyo na nagbibigay-daan sa maraming agent na magtulungan upang makamit ang iisang layunin*.

Malawakang ginagamit ang pattern na ito sa iba't ibang larangan, kabilang ang robotics, mga autonomous system, at distributed computing.

## Mga Sitwasyong Angkop Gamitin ang Maraming Agent

Kung gayon, anong mga sitwasyon ang angkop gamitan ng maraming agent? Maraming sitwasyon kung saan kapaki-pakinabang ang paggamit ng maraming agent, lalo na sa mga sumusunod na kaso:

- **Malalaking workload**: Maaaring hatiin ang malalaking workload sa mas maliliit na gawain at italaga ang mga ito sa iba't ibang agent, na nagbibigay-daan sa sabayang pagproseso at mas mabilis na pagkumpleto. Halimbawa nito ang pagproseso ng malaking dami ng data.
- **Masasalimuot na gawain**: Tulad ng malalaking workload, maaaring hatiin ang masasalimuot na gawain sa mas maliliit na subtask at italaga ang mga ito sa iba't ibang agent, na bawat isa ay nakatuon sa isang partikular na aspeto ng gawain. Isang magandang halimbawa nito ang mga autonomous na sasakyan, kung saan iba't ibang agent ang namamahala sa nabigasyon, pagtukoy ng mga balakid, at pakikipag-ugnayan sa iba pang sasakyan.
- **Iba't ibang kadalubhasaan**: Maaaring magkakaiba ang kadalubhasaan ng mga agent, kaya mas mabisa nilang mapangangasiwaan ang iba't ibang aspeto ng isang gawain kaysa sa iisang agent. Isang magandang halimbawa nito ang pangangalagang pangkalusugan, kung saan maaaring mamahala ang mga agent sa pagsusuri, mga plano sa paggamot, at pagsubaybay sa pasyente.

## Mga Pakinabang ng Paggamit ng Maraming Agent Kumpara sa Iisang Agent

Maaaring maging mahusay ang sistemang iisang agent para sa mga simpleng gawain, ngunit para sa mas masasalimuot na gawain, maraming pakinabang ang paggamit ng maraming agent:

- **Espesyalisasyon**: Maaaring magpakadalubhasa ang bawat agent sa isang partikular na gawain. Kapag walang espesyalisasyon ang iisang agent, maaari itong gumawa ng lahat ng bagay ngunit malito kung ano ang gagawin kapag naharap sa masasalimuot na gawain. Halimbawa, maaari nitong gawin ang gawaing hindi ito ang pinakaangkop na humawak.
- **Scalability**: Mas madaling palawakin ang mga sistema sa pamamagitan ng pagdaragdag ng mga agent kaysa sa pagpapabigat sa iisang agent.
- **Pagpapatuloy ng operasyon sa kabila ng pagkabigo**: Kung pumalya ang isang agent, maaaring magpatuloy sa paggana ang iba, kaya napapanatili ang pagiging maaasahan ng sistema.

Tingnan natin ang isang halimbawa: mag-book tayo ng biyahe para sa isang user. Kailangang pangasiwaan ng sistemang iisang agent ang lahat ng aspeto ng proseso ng pag-book ng biyahe, mula sa paghahanap ng mga flight hanggang sa pag-book ng mga hotel at paupahang sasakyan. Para magawa ito ng iisang agent, kakailanganin nito ng mga tool para pangasiwaan ang lahat ng gawaing ito. Maaari itong humantong sa isang masalimuot at monolitikong sistema na mahirap panatilihin at palawakin. Sa kabilang banda, maaaring magkaroon ang sistemang multi-agent ng magkakaibang agent na nakatuon sa paghahanap ng mga flight, pag-book ng mga hotel, at pag-book ng mga paupahang sasakyan. Dahil dito, magiging mas modular, mas madaling panatilihin, at mas madaling palawakin ang sistema.

Ihambing ito sa isang ahensiya ng paglalakbay na pinatatakbo bilang maliit na negosyong pampamilya kumpara sa isang prangkisa. Iisang agent ang hahawak sa lahat ng aspeto ng proseso ng pag-book ng biyahe sa maliit na negosyong pampamilya, samantalang magkakaibang agent ang hahawak sa iba't ibang aspeto nito sa prangkisa.

## Mga Batayang Bahagi sa Pagpapatupad ng Pattern ng Disenyong Multi-Agent

Bago mo maipatupad ang pattern ng disenyong multi-agent, kailangan mong maunawaan ang mga batayang bahaging bumubuo rito.

Gawin nating mas kongkreto ito sa pamamagitan ng muling pagtingin sa halimbawa ng pag-book ng biyahe para sa isang user. Sa kasong ito, kabilang sa mga batayang bahagi ang:

- **Komunikasyon ng mga Agent**: Kailangang makipag-ugnayan at magbahagi ng impormasyon tungkol sa mga kagustuhan at limitasyon ng user ang mga agent na naghahanap ng mga flight at nagbu-book ng mga hotel at paupahang sasakyan. Kailangan mong magpasya sa mga protocol at paraang gagamitin sa komunikasyong ito. Sa praktika, nangangahulugan ito na kailangang makipag-ugnayan ang agent na naghahanap ng mga flight sa agent na nagbu-book ng mga hotel upang matiyak na naka-book ang hotel para sa parehong mga petsa ng flight. Ibig sabihin, kailangang magbahagi ang mga agent ng impormasyon tungkol sa mga petsa ng biyahe ng user, kaya kailangan mong magpasya *kung aling mga agent ang magbabahagi ng impormasyon at kung paano nila ito gagawin*.
- **Mga Mekanismo ng Koordinasyon**: Kailangang i-coordinate ng mga agent ang kanilang mga kilos upang matugunan ang mga kagustuhan at limitasyon ng user. Halimbawa, maaaring gusto ng user ng hotel na malapit sa paliparan, samantalang maaaring limitado sa paliparan ang mga lokasyon ng pagkuha ng mga paupahang sasakyan. Nangangahulugan ito na kailangang makipag-ugnayan ang agent na nagbu-book ng mga hotel sa agent na nagbu-book ng mga paupahang sasakyan upang matugunan ang mga kagustuhan at limitasyon ng user. Samakatuwid, kailangan mong magpasya *kung paano iko-coordinate ng mga agent ang kanilang mga kilos*.
- **Arkitektura ng Agent**: Kailangang magkaroon ang mga agent ng panloob na istrukturang magbibigay-daan sa kanilang magpasya at matuto mula sa mga pakikipag-ugnayan nila sa user. Nangangahulugan ito na kailangang magkaroon ang agent na naghahanap ng mga flight ng panloob na istrukturang magpapasya kung aling mga flight ang irerekomenda sa user. Samakatuwid, kailangan mong magpasya *kung paano magpapasya at matututo ang mga agent mula sa mga pakikipag-ugnayan nila sa user*. Halimbawa, maaaring gumamit ang agent na naghahanap ng mga flight ng modelo ng machine learning upang magrekomenda sa user ng mga flight batay sa mga dati nitong kagustuhan.
- **Pagmamasid sa mga Pakikipag-ugnayan ng mga Multi-Agent**: Kailangan mong mam obserbahan kung paano nakikipag-ugnayan ang maraming agent sa isa't isa. Nangangahulugan ito na kailangan mo ng mga tool at teknik para subaybayan ang mga aktibidad at pakikipag-ugnayan ng mga agent. Maaaring kabilang dito ang mga tool para sa pag-log at pagsubaybay, mga tool sa visualization, at mga sukatan ng performance.
- **Mga Pattern ng Multi-Agent**: May iba't ibang pattern para sa pagpapatupad ng mga sistemang multi-agent, gaya ng mga sentralisado, desentralisado, at hybrid na arkitektura. Kailangan mong magpasya kung aling pattern ang pinakaangkop sa iyong gamit.
- **Pakikilahok ng tao**: Sa karamihan ng mga kaso, may taong kasangkot sa proseso at kailangan mong turuan ang mga agent kung kailan hihingi ng tulong sa tao. Halimbawa, maaaring humiling ang user ng partikular na hotel o flight na hindi inirekomenda ng mga agent, o humingi ng kumpirmasyon bago mag-book ng flight o hotel.

## Pagmamasid sa mga Pakikipag-ugnayan ng mga Multi-Agent

Mahalagang mam obserbahan mo kung paano nakikipag-ugnayan ang maraming agent sa isa't isa. Mahalaga ang pagmamasid na ito sa pag-debug, pag-optimize, at pagtitiyak sa pagiging epektibo ng buong sistema. Para magawa ito, kailangan mo ng mga tool at teknik para subaybayan ang mga aktibidad at pakikipag-ugnayan ng mga agent. Maaaring kabilang dito ang mga tool para sa pag-log at pagsubaybay, mga tool sa visualization, at mga sukatan ng performance.

Halimbawa, sa pag-book ng biyahe para sa isang user, maaari kang magkaroon ng dashboard na nagpapakita ng katayuan ng bawat agent, mga kagustuhan at limitasyon ng user, at mga pakikipag-ugnayan ng mga agent. Maaaring ipakita ng dashboard na ito ang mga petsa ng biyahe ng user, mga flight na inirekomenda ng agent ng flight, mga hotel na inirekomenda ng agent ng hotel, at mga paupahang sasakyang inirekomenda ng agent ng paupahang sasakyan. Bibigyan ka nito ng malinaw na pagtingin sa kung paano nakikipag-ugnayan ang mga agent sa isa't isa at kung natutugunan ang mga kagustuhan at limitasyon ng user.

Tingnan natin nang mas detalyado ang bawat isa sa mga aspetong ito.

- **Mga Tool para sa Pag-log at Pagsubaybay**: Dapat magtala ng log para sa bawat pagkilos na gagawin ng isang agent. Maaaring mag-imbak ang isang tala sa log ng impormasyon tungkol sa agent na gumawa ng pagkilos, sa mismong pagkilos, sa oras kung kailan ito ginawa, at sa naging resulta nito. Magagamit ang impormasyong ito sa pag-debug, pag-optimize, at iba pa.

- **Mga Tool sa Visualization**: Makakatulong sa iyo ang mga tool sa visualization na makita sa mas madaling maunawaang paraan ang mga pakikipag-ugnayan ng mga agent. Halimbawa, maaari kang magkaroon ng graph na nagpapakita ng daloy ng impormasyon sa pagitan ng mga agent. Makakatulong ito sa pagtukoy ng mga bottleneck, kawalan ng husay, at iba pang problema sa sistema.

- **Mga Sukatan ng Performance**: Makakatulong sa iyo ang mga sukatan ng performance na subaybayan ang pagiging epektibo ng sistemang multi-agent. Halimbawa, maaari mong subaybayan ang oras na ginugol sa pagkumpleto ng isang gawain, ang dami ng gawaing nakumpleto sa bawat yunit ng oras, at ang katumpakan ng mga rekomendasyong ginawa ng mga agent. Makakatulong ang impormasyong ito na matukoy ang mga bahaging dapat pagbutihin at ma-optimize ang sistema.

## Mga Pattern ng Multi-Agent

Talakayin natin ang ilang kongkretong pattern na magagamit sa paggawa ng mga multi-agent app. Narito ang ilang kawili-wiling pattern na dapat isaalang-alang:

### Pangkatang chat

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application ng pangkatang chat kung saan maaaring makipag-ugnayan ang maraming agent sa isa't isa. Kabilang sa karaniwang gamit ng pattern na ito ang pagtutulungan ng team, suporta sa customer, at social networking.

Sa pattern na ito, kumakatawan ang bawat agent sa isang user sa pangkatang chat, at nagpapalitan ng mga mensahe ang mga agent gamit ang isang protocol sa pagmemensahe. Maaaring magpadala ng mga mensahe ang mga agent sa pangkatang chat, tumanggap ng mga mensahe mula rito, at tumugon sa mga mensahe mula sa ibang agent.

Maaaring ipatupad ang pattern na ito gamit ang sentralisadong arkitektura kung saan dinaraan ang lahat ng mensahe sa isang sentral na server, o gamit ang desentralisadong arkitektura kung saan direktang ipinagpapalitan ang mga mensahe.

![Pangkatang chat](../../../translated_images/tl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Pagpasa ng gawain

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application kung saan maaaring magpasa ng mga gawain ang maraming agent sa isa't isa.

Kabilang sa karaniwang gamit ng pattern na ito ang suporta sa customer, pamamahala ng gawain, at awtomasyon ng workflow.

Sa pattern na ito, kumakatawan ang bawat agent sa isang gawain o hakbang sa isang workflow, at maaaring magpasa ng mga gawain ang mga agent sa ibang agent batay sa mga paunang itinakdang panuntunan.

![Pagpasa ng gawain](../../../translated_images/tl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaboratibong pag-filter

Kapaki-pakinabang ang pattern na ito kapag gusto mong gumawa ng application kung saan maaaring magtulungan ang maraming agent sa pagbibigay ng mga rekomendasyon sa mga user.

Makabubuting magtulungan ang maraming agent dahil maaaring magkakaiba ang kadalubhasaan ng bawat isa at makapag-ambag sila sa proseso ng pagrerekomenda sa iba't ibang paraan.

Isaalang-alang natin ang isang halimbawa kung saan gusto ng isang user ng rekomendasyon kung aling stock ang pinakamainam bilhin sa stock market.

- **Eksperto sa industriya**:. Maaaring eksperto ang isang agent sa isang partikular na industriya.
- **Teknikal na pagsusuri**: Maaaring eksperto naman ang isa pang agent sa teknikal na pagsusuri.
- **Pangunahing pagsusuri**: at maaaring eksperto naman ang isa pang agent sa pangunahing pagsusuri. Sa pagtutulungan, makapagbibigay ang mga agent na ito ng mas komprehensibong rekomendasyon sa user.

![Rekomendasyon](../../../translated_images/tl/multi-agent-filtering.d959cb129dc9f608.webp)

## Sitwasyon: Proseso ng refund

Isaalang-alang ang sitwasyong humihingi ng refund ang isang customer para sa isang produkto. Maaaring maraming agent ang kasangkot sa prosesong ito, ngunit hatiin natin ang mga ito sa mga agent na partikular sa prosesong ito at sa mga pangkalahatang agent na magagamit sa iba pang proseso.

**Mga Agent na Partikular sa Proseso ng Refund**:

Narito ang ilang agent na maaaring kasangkot sa proseso ng refund:

- **Agent ng customer**: Kumakatawan ang agent na ito sa customer at responsable ito sa pagsisimula ng proseso ng refund.
- **Agent ng nagbebenta**: Kumakatawan ang agent na ito sa nagbebenta at responsable ito sa pagproseso ng refund.
- **Agent ng pagbabayad**: Kumakatawan ang agent na ito sa proseso ng pagbabayad at responsable ito sa pagsasauli ng bayad ng customer.
- **Agent ng paglutas**: Kumakatawan ang agent na ito sa proseso ng paglutas at responsable ito sa pagresolba ng anumang problemang lumitaw habang isinasagawa ang refund.
- **Agent ng pagsunod sa mga regulasyon**: Kumakatawan ang agent na ito sa proseso ng pagsunod at responsable ito sa pagtitiyak na sumusunod ang proseso ng refund sa mga regulasyon at patakaran.

**Mga Pangkalahatang Agent**:

Magagamit ang mga agent na ito sa iba pang bahagi ng iyong negosyo.

- **Agent ng pagpapadala**: Kumakatawan ang agent na ito sa proseso ng pagpapadala at responsable ito sa pagpapadala ng produkto pabalik sa nagbebenta. Magagamit ang agent na ito para sa proseso ng refund at para rin sa pangkalahatang pagpapadala ng produktong binili, halimbawa.
- **Agent ng feedback**: Kumakatawan ang agent na ito sa proseso ng pangangalap ng feedback at responsable ito sa pagkuha ng feedback mula sa customer. Maaaring mangalap ng feedback anumang oras, hindi lamang habang isinasagawa ang proseso ng refund.
- **Agent ng pagpapataas ng antas ng suporta**: Kumakatawan ang agent na ito sa proseso ng pagpapataas ng antas ng suporta at responsable ito sa pagpapasa ng mga isyu sa mas mataas na antas ng suporta. Magagamit mo ang ganitong uri ng agent sa anumang prosesong nangangailangan ng pagpapataas ng antas ng isang isyu.
- **Agent ng mga notification**: Kumakatawan ang agent na ito sa proseso ng pagpapadala ng notification at responsable ito sa pagpapadala ng mga notification sa customer sa iba't ibang yugto ng proseso ng refund.
- **Agent ng analytics**: Kumakatawan ang agent na ito sa proseso ng analytics at responsable ito sa pagsusuri ng data na may kaugnayan sa proseso ng refund.
- **Agent ng audit**: Kumakatawan ang agent na ito sa proseso ng audit at responsable ito sa pag-audit ng proseso ng refund upang matiyak na isinasagawa ito nang tama.
- **Agent ng pag-uulat**: Kumakatawan ang agent na ito sa proseso ng pag-uulat at responsable ito sa paggawa ng mga ulat tungkol sa proseso ng refund.
- **Agent ng kaalaman**: Kumakatawan ang agent na ito sa proseso ng pamamahala ng kaalaman at responsable ito sa pagpapanatili ng knowledge base na naglalaman ng impormasyong may kaugnayan sa proseso ng refund. Maaaring may kaalaman ang agent na ito tungkol sa mga refund at sa iba pang bahagi ng iyong negosyo.
- **Agent ng seguridad**: Kumakatawan ang agent na ito sa proseso ng seguridad at responsable ito sa pagtitiyak ng seguridad ng proseso ng refund.
- **Agent ng kalidad**: Kumakatawan ang agent na ito sa proseso ng kalidad at responsable ito sa pagtitiyak ng kalidad ng proseso ng refund.

Marami-rami ang mga agent na nailista kanina, kapwa para sa partikular na proseso ng refund at para sa mga pangkalahatang agent na magagamit sa iba pang bahagi ng iyong negosyo. Sana ay nakatulong ito upang maunawaan mo kung paano magpasya kung aling mga agent ang gagamitin sa iyong sistemang multi-agent.

## Takdang-aralin

Magdisenyo ng sistemang multi-ahente para sa proseso ng suporta sa customer. Tukuyin ang mga ahenteng kasangkot sa proseso, ang kanilang mga tungkulin at responsibilidad, at kung paano sila nakikipag-ugnayan sa isa't isa. Isaalang-alang kapwa ang mga ahenteng partikular sa proseso ng suporta sa customer at ang mga pangkalahatang ahenteng magagamit sa iba pang bahagi ng iyong negosyo.

> Pag-isipan muna ito bago basahin ang sumusunod na solusyon; maaaring mas marami kang kailangan na ahente kaysa sa inaakala mo.

> TIP: Isipin ang iba't ibang yugto ng proseso ng suporta sa customer at isaalang-alang din ang mga ahenteng kailangan para sa anumang sistema.

## Solusyon

[Solusyon](./solution/solution.md)

## Mga pagsusuri sa kaalaman

### Tanong 1

Aling sitwasyon ang pinakamainam na gamitan ng sistemang multi-ahente?

- [ ] A1: Sumasagot ang isang bot ng suporta sa mga karaniwang tanong gamit ang iisang knowledge base at kakaunting tool.
- [ ] A2: Nangangailangan ang proseso ng refund ng magkakahiwalay na tungkulin para sa pandaraya, pagbabayad, at pagsunod sa mga regulasyon, na bawat isa ay may sariling mga tool, at kailangang pag-ugnayin ang kanilang mga resulta.
- [ ] A3: Libo-libong beses kada oras dumarating ang iisang simpleng kahilingan sa pag-uuri.

### Tanong 2

Kailan karaniwang mas mainam ang iisang ahente?

- [ ] A1: Kayang pangasiwaan ang gawain gamit ang iisang hanay ng mga tagubilin at tool, nang hindi ipinapasa sa mga espesyalista.
- [ ] A2: May access ang ahente sa mahigit sa isang tool.
- [ ] A3: Nangangailangan ang daloy ng trabaho ng magkakahiwalay na tungkulin na may magkakaibang pahintulot at magkakahiwalay na audit trail.

[Pagsusulit sa solusyon](./solution/solution-quiz.md)

## Buod

Sa araling ito, tinalakay natin ang pattern ng disenyo ng multi-ahente, kabilang ang mga sitwasyong angkop gumamit ng maraming ahente, ang mga bentahe ng paggamit ng maraming ahente sa halip na iisang ahente, ang mga pangunahing bahagi sa pagpapatupad ng pattern ng disenyo ng multi-ahente, at kung paano masusubaybayan ang pakikipag-ugnayan ng maraming ahente sa isa't isa.

### May iba ka pa bang tanong tungkol sa pattern ng disenyo ng multi-ahente?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa mga AI Agent.

## Mga karagdagang mapagkukunan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasyon ng Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Mga pattern ng disenyong agentic</a>


## Nakaraang Aralin

[Pagdidisenyo ng pagpaplano](../07-planning-design/README.md)

## Susunod na Aralin

[Metakognisyon sa mga AI Agent](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->