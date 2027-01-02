[![Panimula sa mga AI Agent](../../../translated_images/tl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(I-click ang larawan sa itaas para panoorin ang video para sa araling ito)_

# Panimula sa mga AI Agent at mga Gamit ng Agent

Maligayang pagdating sa **AI Agents for Beginners** na kurso! Itinuturo sa kursong ito ang mga pundasyong kaalaman—at nagbibigay ng totoong gumaganang code—para masimulan mong buuin ang mga AI Agent mula sa simula.

Halina't bumati sa <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — puno ito ng mga mag-aaral at tagabuo ng AI na ikalulugod na sumagot sa mga tanong mo.

Bago tayo magsimulang bumuo, tiyakin muna nating nauunawaan talaga natin kung ano ang *AI Agent* at kung kailan makatuwirang gumamit nito.

---

## Panimula

Saklaw ng araling ito ang:

- Ano ang mga AI Agent at anu-ano ang iba't ibang uri ng mga ito
- Anong mga uri ng gawain ang pinakaangkop para sa mga AI Agent
- Ang mga pangunahing bahagi na gagamitin mo sa pagdidisenyo ng isang solusyong gumagamit ng mga agent

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, dapat ay kaya mong:

- Ipaliwanag kung ano ang AI Agent at kung paano ito naiiba sa karaniwang solusyon ng AI
- Malaman kung kailan dapat gumamit ng AI Agent (at kung kailan hindi)
- Magbalangkas ng pangunahing disenyo ng solusyong gumagamit ng mga agent para sa isang totoong problema

---

## Pagpapakahulugan sa mga AI Agent at mga Uri ng AI Agent

### Ano ang mga AI Agent?

Narito ang isang simpleng paraan para unawain ito:

> **Ang mga AI Agent ay mga system na nagbibigay-daan sa Large Language Models (LLM) na talagang *gumawa ng mga bagay* — sa pamamagitan ng pagbibigay sa mga ito ng mga tool at kaalaman para kumilos sa mundo, hindi lang tumugon sa mga prompt.**

Himayin pa natin ito:

- **System** — Hindi iisang bagay lang ang AI Agent. Binubuo ito ng magkakasamang gumaganang mga bahagi. Sa kaibuturan nito, may tatlong bahagi ang bawat agent:
  - **Kapaligiran** — Ang espasyong ginagalawan ng agent. Para sa isang agent na nagbu-book ng biyahe, ang platform para sa booking mismo ang kapaligiran nito.
  - **Mga Sensor** — Kung paano binabasa ng agent ang kasalukuyang estado ng kapaligiran nito. Maaaring tingnan ng agent natin para sa biyahe ang availability ng hotel o presyo ng flight.
  - **Mga Actuator** — Kung paano kumikilos ang agent. Maaaring mag-book ng kuwarto, magpadala ng kumpirmasyon, o magkansela ng reservation ang agent para sa biyahe.

![Ano ang mga AI Agent?](../../../translated_images/tl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Umiiral na ang mga agent bago pa ang mga LLM, pero ang mga LLM ang dahilan kung bakit napakalakas ng mga modernong agent. Nauunawaan ng mga ito ang natural na wika, nangangatwiran batay sa konteksto, at ginagawang kongkretong plano ng pagkilos ang malabong kahilingan ng user.

- **Magsagawa ng mga Pagkilos** — Kung walang agent system, teksto lang ang ginagawa ng LLM. Sa loob ng agent system, maaari talagang *magsagawa* ng mga hakbang ang LLM—gaya ng paghahanap sa database, pagtawag sa API, at pagpapadala ng mensahe.

- **Access sa mga Tool** — Nakadepende sa (1) kapaligirang pinapatakbuhan nito at (2) mga tool na piniling ibigay rito ng developer ang magagamit ng agent. Maaaring makapaghanap ng mga flight ang isang agent para sa biyahe pero hindi makapag-edit ng mga talaan ng customer—nakadepende ang lahat sa mga ikinonekta mo rito.

- **Memorya + Kaalaman** — Maaaring magkaroon ang mga agent ng panandaliang memorya (ang kasalukuyang pag-uusap) at pangmatagalang memorya (isang database ng customer, mga nakaraang pakikipag-ugnayan). Maaaring “maalala” ng agent para sa biyahe na mas gusto mo ang upuang malapit sa bintana.

---

### Ang Iba't Ibang Uri ng mga AI Agent

Hindi magkakapareho ang pagkakabuo ng lahat ng agent. Narito ang buod ng mga pangunahing uri, gamit ang agent na nagbu-book ng biyahe bilang halimbawa:

| **Uri ng Agent** | **Ginagawa Nito** | **Halimbawa ng Agent para sa Biyahe** |
|---|---|---|
| **Mga Simpleng Reflex Agent** | Sumusunod sa mga naka-hard-code na tuntunin—walang memorya o pagpaplano. | Nakakakita ng email ng reklamo → ipinapasa ito sa customer service. Hanggang doon lang. |
| **Mga Reflex Agent na Nakabatay sa Modelo** | May panloob na modelo ng mundo at ina-update ito habang nagbabago ang mga bagay. | Sinusubaybayan ang mga dating presyo ng flight at nagbababala kapag biglang naging mahal ang mga ruta. |
| **Mga Agent na Nakabatay sa Layunin** | May layunin at inaalam kung paano ito maaabot nang paisa-isang hakbang. | Nagbu-book ng buong biyahe (mga flight, kotse, hotel) mula sa kasalukuyan mong lokasyon para makarating ka sa iyong destinasyon. |
| **Mga Agent na Nakabatay sa Utility** | Hindi lang basta naghahanap ng *isang* solusyon—hinahanap ang *pinakamahusay* sa pamamagitan ng pagtitimbang sa mga kompromiso. | Binabalanse ang gastos at kaginhawahan para mahanap ang biyaheng may pinakamataas na marka batay sa mga kagustuhan mo. |
| **Mga Agent na Natututo** | Gumagaling sa paglipas ng panahon sa pamamagitan ng pagkatuto mula sa feedback. | Inaangkop ang mga rekomendasyon sa susunod na booking batay sa mga resulta ng survey pagkatapos ng biyahe. |
| **Mga Hierarchical Agent** | Hinahati ng isang agent na nasa mataas na antas ang gawain sa mga subtask at itinatalaga ang mga ito sa mga agent na nasa mas mababang antas. | Hinahati ang kahilingang “kanselahin ang biyahe” sa pagkansela ng flight, hotel, at rental car—bawat isa ay inaasikaso ng isang sub-agent. |
| **Mga Multi-Agent System (MAS)** | Maraming magkakahiwalay na agent na nagtutulungan (o nagkak kompetensya). | Nagtutulungan: magkakahiwalay na agent ang umaasikaso sa mga hotel, flight, at libangan. Nagkakakompetensya: nag-uunahan ang maraming agent sa pagpuno sa mga kuwarto ng hotel sa pinakamagandang presyo. |

Ibinubukod din ng mga platform ng Microsoft ang mga agent batay sa kung sino ang nagpapatakbo ng orchestration—ang lohikang nagpapasya kung anong hakbang ang susunod na mangyayari. Hiwalay ang mga pagpipilian sa platform na ito sa mga uri sa itaas na batay sa kilos: maaaring gumamit ang travel assistant mo ng orchestration ng Microsoft o ng sarili mong code. Ihambing ang mga opsyon sa [Pangkalahatang-ideya ng mga uri ng agent ng Microsoft sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kailan Dapat Gumamit ng mga AI Agent

Dahil lang *maaari kang* gumamit ng AI Agent ay hindi nangangahulugang lagi mo itong *dapat*. Gamitin ito sa mga sitwasyong talagang mahusay ang mga agent:

![Kailan gagamit ng mga AI Agent?](../../../translated_images/tl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Mga Problema na Walang Iisang Takdang Sagot** — Kapag hindi maaaring paunang isaayos ang mga hakbang sa paglutas ng problema. Kailangan mong hayaang tukuyin ng LLM ang daan habang isinasagawa ito.
- **Mga Proseso na Maraming Hakbang** — Mga gawaing nangangailangan ng paggamit ng mga tool sa ilang sunod-sunod na pag-uusap, hindi lang ng iisang paghahanap o pagbuo ng sagot.
- **Pagpapahusay sa Paglipas ng Panahon** — Kapag gusto mong maging mas mahusay ang system batay sa feedback ng user o mga senyas mula sa kapaligiran.

Tatalakayin pa natin kung kailan (at kung kailan *hindi*) dapat gumamit ng mga AI Agent sa araling **Pagbuo ng mga Mapagkakatiwalaang AI Agent** sa susunod na bahagi ng kurso.

---

## Mga Pangunahing Kaalaman sa mga Solusyong Gumagamit ng mga Agent

### Pagbuo ng Agent

Ang unang ginagawa mo sa pagbuo ng agent ay tukuyin *kung ano ang kaya nitong gawin* — ang mga tool, pagkilos, at gawi nito.

Sa kursong ito, ginagamit natin ang **Microsoft Foundry Agent Service** bilang pangunahing platform. Sinusuportahan nito ang:

- Mga modelo mula sa mga provider gaya ng OpenAI, Mistral, at Meta (Llama)
- Lisensyadong data mula sa mga provider gaya ng Tripadvisor
- Mga istandardisadong depinisyon ng tool na OpenAPI 3.0

### Mga Pattern ng Agent

Nakikipag-ugnayan ka sa mga LLM sa pamamagitan ng mga prompt. Sa mga agent, hindi mo palaging maisusulat nang mano-mano ang bawat prompt—kailangang kumilos ng agent sa maraming hakbang. Dito pumapasok ang **Mga Pattern ng Agent** . Mga estratehiyang magagamit muli ang mga ito para mag-prompt at mag-orchestrate ng mga LLM sa mas nasusukat at maaasahang paraan.

Nakaayos ang kursong ito ayon sa mga pinakakaraniwan at kapaki-pakinabang na pattern ng agent.

### Mga Framework ng Agent

Nagbibigay ang mga framework ng agent sa mga developer ng mga handa nang template, tool, at imprastraktura para sa pagbuo ng mga agent. Pinapadali ng mga ito ang:

- Pagkonekta ng mga tool at kakayahan
- Pagmamasid sa ginagawa ng agent (at pag-debug kapag nagkaproblema ito)
- Pakikipagtulungan ng maraming agent

Sa kursong ito, nakatuon tayo sa **Microsoft Agent Framework (MAF)** para bumuo ng mga agent na handa na para sa production.

---

## Mga Halimbawa ng Code

Bago patakbuhin ang Python notebook, kumpletuhin ang [pag-setup ng kurso at mga pagsusuri sa pag-sign in](../00-course-setup/README.md#verify-your-setup). Sapat na ang isang personal na Microsoft account na may access sa proyektong Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## May mga Tanong?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makipag-ugnayan sa iba pang mag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ng komunidad ang mga tanong mo tungkol sa AI Agent.


---

## Pagsubok sa Agent na Ito (Opsyonal)

Kapag natutuhan mo nang mag-deploy ng mga agent sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari kang magdagdag ng mabilis na pagsusuri sa kalusugan pagkatapos ng deployment para sa `TravelAgent` araling ito gamit ang nakahandang catalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para malaman kung paano ito patakbuhin.

---

## Nakaraang Aralin

[Pag-setup ng Kurso](../00-course-setup/README.md)

## Susunod na Aralin

[Paggalugad sa mga Framework ng Agent](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->