[![Panimula sa mga Ahente ng AI](../../../translated_images/tl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(I-click ang larawan sa itaas para panoorin ang video para sa araling ito)_

# Panimula sa mga Ahente ng AI at mga Gamit ng Ahente

Maligayang pagdating sa kursong **Mga Ahente ng AI para sa mga Baguhan**! Ibibigay sa iyo ng kursong ito ang mga pundasyong kaalaman — at gumaganang code — para simulan ang pagbuo ng mga Ahente ng AI mula sa simula.

Halina't bumati sa <a href="https://discord.gg/kzRShWzttr" target="_blank">Komunidad ng Azure AI sa Discord</a> — puno ito ng mga mag-aaral at tagabuo ng AI na handang sumagot sa mga tanong.

Bago tayo magsimulang bumuo, tiyakin muna nating tunay nating nauunawaan kung ano *ang* isang Ahente ng AI at kung kailan makabubuting gumamit nito.

---

## Panimula

Tatalakayin sa araling ito ang:

- Ano ang mga Ahente ng AI, at anu-anong uri ng mga ito ang mayroon
- Anong mga uri ng gawain ang pinakaangkop para sa mga Ahente ng AI
- Ang mga pangunahing bahagi na gagamitin mo sa pagdidisenyo ng isang solusyong Agentic

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, dapat ay kaya mong:

- Ipaliwanag kung ano ang isang Ahente ng AI at kung paano ito naiiba sa karaniwang solusyon sa AI
- Malaman kung kailan gagamit ng Ahente ng AI (at kung kailan hindi)
- Bumuo ng balangkas ng pangunahing disenyo ng solusyong Agentic para sa isang suliranin sa totoong buhay

---

## Pagbibigay-kahulugan sa mga Ahente ng AI at mga Uri ng Ahente ng AI

### Ano ang mga Ahente ng AI?

Narito ang isang simpleng paraan para unawain ito:

> **Ang mga Ahente ng AI ay mga sistemang nagbibigay-daan sa mga Large Language Model (LLM) na aktuwal na *gumawa ng mga bagay* — sa pamamagitan ng pagbibigay sa mga ito ng mga tool at kaalamang magagamit para kumilos sa mundo, hindi lang tumugon sa mga prompt.**

Himayin natin ito nang kaunti:

- **Sistema** — Hindi iisang bagay lang ang isang Ahente ng AI. Isa itong koleksiyon ng mga bahaging nagtutulungan. Sa kaibuturan nito, may tatlong bahagi ang bawat ahente:
  - **Kapaligiran** — Ang lugar kung saan gumagana ang ahente. Para sa isang ahente sa pag-book ng biyahe, ito mismo ang plataporma ng pag-book.
  - **Mga Sensor** — Kung paano binabasa ng ahente ang kasalukuyang estado ng kapaligiran nito. Maaaring tingnan ng ahente natin sa pag-book ng biyahe ang mga bakanteng kuwarto sa hotel o presyo ng mga flight.
  - **Mga Aktuwador** — Kung paano kumikilos ang ahente. Maaaring mag-book ng kuwarto, magpadala ng kumpirmasyon, o magkansela ng reserbasyon ang ahente sa pag-book ng biyahe.

![Ano ang mga Ahente ng AI?](../../../translated_images/tl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Model** — Umiiral na ang mga ahente bago pa ang mga LLM, pero ang mga LLM ang nagbigay ng kapangyarihan sa mga makabagong ahente. Nauunawaan ng mga ito ang natural na wika, nakapangangatwiran batay sa konteksto, at nagagawang kongkretong plano ng pagkilos ang malabong kahilingan ng user.

- **Pagsasagawa ng mga Aksiyon** — Kung walang sistema ng ahente, teksto lang ang nililikha ng isang LLM. Sa loob ng sistema ng ahente, aktuwal na *maisasagawa* ng LLM ang mga hakbang — paghahanap sa database, pagtawag sa API, at pagpapadala ng mensahe.

- **Pag-access sa mga Tool** — Nakadepende ang mga tool na magagamit ng ahente sa (1) kapaligirang pinatatakbuhan nito at (2) mga tool na pinili ng developer na ibigay rito. Maaaring makapaghanap ng mga flight ang ahente sa pag-book ng biyahe pero hindi nito mae-edit ang mga talaan ng customer — nakadepende ang lahat sa mga ikinabit mo.

- **Memorya + Kaalaman** — Maaaring magkaroon ang mga ahente ng panandaliang memorya (ang kasalukuyang pag-uusap) at pangmatagalang memorya (isang database ng customer, mga nakaraang interaksiyon). Maaaring "maalala" ng ahente sa pag-book ng biyahe na mas gusto mo ang upuan sa may bintana.

---

### Ang Iba't Ibang Uri ng mga Ahente ng AI

Hindi pare-pareho ang pagkakabuo sa lahat ng ahente. Narito ang paliwanag sa mga pangunahing uri, gamit ang ahente sa pag-book ng biyahe bilang halimbawa:

| **Uri ng Ahente** | **Ginagawa Nito** | **Halimbawa ng Ahente sa Pag-book ng Biyahe** |
|---|---|---|
| **Mga Simpleng Ahenteng Reflex** | Sumusunod sa mga hard-coded na panuntunan — walang memorya at walang pagpaplano. | Nakakita ng email ng reklamo → ipinapasa ito sa serbisyo sa customer. Iyon lang. |
| **Mga Ahenteng Reflex na Batay sa Modelo** | Nagpapanatili ng panloob na modelo ng mundo at ina-update ito habang nagbabago ang mga bagay. | Sinusubaybayan ang mga dating presyo ng flight at minamarkahan ang mga rutang biglang nagmahal. |
| **Mga Ahenteng Nakabatay sa Layunin** | May layuning nais makamit at inaalam kung paano ito maaabot nang paisa-isang hakbang. | Nagbu-book ng buong biyahe (mga flight, kotse, hotel) mula sa kasalukuyan mong lokasyon para makarating ka sa iyong destinasyon. |
| **Mga Ahenteng Nakabatay sa Kapakinabangan** | Hindi lang basta nakakahanap ng *isang* solusyon — hinahanap nito ang *pinakamahusay* sa pamamagitan ng pagtimbang sa mga pagpipiliang may kapalit. | Binabalanse ang gastos at kaginhawahan para mahanap ang biyaheng may pinakamataas na iskor batay sa mga kagustuhan mo. |
| **Mga Ahenteng Natututo** | Gumagaling sa paglipas ng panahon sa pamamagitan ng pagkatuto mula sa feedback. | Inaayos ang mga rekomendasyon sa pag-book sa hinaharap batay sa mga resulta ng survey pagkatapos ng biyahe. |
| **Mga Hierarkikong Ahente** | Hinahati ng isang ahenteng nasa mataas na antas ang gawain sa mga subtask at itinatalaga ang mga ito sa mga ahenteng nasa mababang antas. | Hinahati sa mga sumusunod ang kahilingang "kanselahin ang biyahe": kanselahin ang flight, kanselahin ang hotel, kanselahin ang pagrenta ng kotse — bawat isa ay pinangangasiwaan ng isang sub-agent. |
| **Mga Multi-Agent System (MAS)** | Maraming magkakahiwalay na ahente ang nagtutulungan (o naglalaban-laban). | Nagtutulungan: magkakahiwalay na ahente ang nangangasiwa sa mga hotel, flight, at libangan. Naglalaban-laban: nagkukumpitensya ang maraming ahente para mapuno ang mga kuwarto sa hotel sa pinakamagandang presyo. |

Inuuri rin ng mga plataporma ng Microsoft ang mga ahente batay sa kung sino ang nagpapatakbo ng orkestrasyon — ang lohikang nagpapasya kung aling hakbang ang susunod na mangyayari. Hiwalay ang mga pagpipiliang ito sa plataporma sa mga uri sa itaas na nakabatay sa asal: maaaring gamitin ng iyong katulong sa pagbibiyahe ang orkestrasyon ng Microsoft o sarili mong code. Ihambing ang mga opsyon sa [Maikling pangkalahatang-ideya sa mga uri ng ahente ng Microsoft sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kailan Gagamit ng mga Ahente ng AI

Hindi ibig sabihin na dapat kang gumamit ng Ahente ng AI sa lahat ng pagkakataong *maaari* mo itong gamitin. Narito ang mga sitwasyong tunay na kapaki-pakinabang ang mga ahente:

![Kailan gagamit ng mga Ahente ng AI?](../../../translated_images/tl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Mga Suliraning Walang Itinakdang Sagot** — Kapag hindi maaaring paunang i-program ang mga hakbang sa paglutas ng isang suliranin. Kailangan mong ipaubaya sa LLM ang pagtukoy sa landas habang tumatakbo ang programa.
- **Mga Proseso na Maraming Hakbang** — Mga gawaing nangangailangan ng paggamit ng mga tool sa ilang sunod-sunod na hakbang, hindi lang isang beses na paghahanap o pagbuo.
- **Pagpapahusay sa Paglipas ng Panahon** — Kapag gusto mong maging mas matalino ang sistema batay sa feedback ng user o mga senyas mula sa kapaligiran.

Tatalakayin pa natin nang mas malalim kung kailan (at kung kailan *hindi*) gagamit ng mga Ahente ng AI sa araling **Pagbuo ng mga Mapagkakatiwalaang Ahente ng AI** sa bandang huli ng kurso.

---

## Mga Pangunahing Kaalaman sa mga Solusyong Agentic

### Pagbuo ng Ahente

Ang unang dapat mong gawin sa pagbuo ng ahente ay tukuyin *kung ano ang kaya nitong gawin* — ang mga tool, aksiyon, at asal nito.

Sa kursong ito, ginagamit namin ang **Microsoft Foundry Agent Service** bilang pangunahing plataporma. Sinusuportahan nito ang:

- Mga modelo mula sa mga provider gaya ng OpenAI, Mistral, at Meta (Llama)
- Mga lisensiyadong datos mula sa mga provider gaya ng Tripadvisor
- Mga istandardisadong depinisyon ng tool na OpenAPI 3.0

### Mga Padron na Agentic

Nakikipag-ugnayan ka sa mga LLM sa pamamagitan ng mga prompt. Kapag gumagamit ng mga ahente, hindi mo laging magagawang ikaw mismo ang gumawa ng bawat prompt — kailangang kumilos ng ahente sa maraming hakbang. Dito pumapasok ang **mga Padron na Agentic**. Mga estratehiyang magagamit muli ang mga ito para mag-prompt at mag-orkestrate ng mga LLM sa mas nasusukat at maaasahang paraan.

Nakabatay ang pagkakaayos ng kursong ito sa pinakakaraniwan at kapaki-pakinabang na mga padron na agentic.

### Mga Framework na Agentic

Nagbibigay ang mga Framework na Agentic sa mga developer ng mga handang-gamiting template, tool, at imprastraktura para sa pagbuo ng mga ahente. Pinapadali ng mga ito ang:

- Pagkonekta ng mga tool at kakayahan
- Pagmamasid sa ginagawa ng ahente (at pag-debug kapag nagkaproblema ito)
- Pakikipagtulungan ng maraming ahente

Sa kursong ito, nakatuon kami sa **Microsoft Agent Framework (MAF)** para sa pagbuo ng mga ahenteng handa para sa produksyon.

---

## Mga Halimbawa ng Code

Bago patakbuhin ang Python notebook, kumpletuhin ang [pag-setup ng kurso at mga pagsusuri sa pag-sign in](../00-course-setup/README.md#verify-your-setup). Sapat na ang isang personal na Microsoft account na may access sa proyektong Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## May mga Tanong?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para kumonekta sa iba pang mga mag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ng komunidad ang mga tanong mo tungkol sa mga Ahente ng AI.


---

## Pagsubok sa Ahente para Tiyakin ang Paggana Nito (Opsyonal)

Kapag natutuhan mo na kung paano mag-deploy ng mga ahente sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari kang magdagdag ng mabilis na pagsusuri sa paggana pagkatapos ng deployment para sa `TravelAgent` ng araling ito gamit ang nakahandang katalogong [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para malaman kung paano ito patakbuhin.

---

## Nakaraang Aralin

[Pag-setup ng Kurso](../00-course-setup/README.md)

## Susunod na Aralin

[Paggalugad sa mga Framework na Agentic](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->