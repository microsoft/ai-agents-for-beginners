[![Intro to AI Agents](../../../translated_images/tl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(I-click ang larawan sa itaas para panoorin ang video para sa araling ito)_

# Panimula sa mga AI Agents at mga Kaso ng Paggamit ng Agent

Maligayang pagdating sa kursong **AI Agents para sa mga Nagsisimula**! Ang kursong ito ay nagbibigay sa iyo ng pundamental na kaalaman — at tunay na gumaganang code — upang magsimulang bumuo ng AI Agents mula sa simula.

Halika at kumustahin ang <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — puno ito ng mga nag-aaral at tagabuo ng AI na masayang sumagot sa mga tanong.

Bago tayo tumalon sa paggawa, tiyakin muna nating nauunawaan natin kung ano ang AI Agent *at* kung kailan ito angkop gamitin.

---

## Panimula

Tatalakayin sa araling ito:

- Ano ang mga AI Agents, at ang iba't ibang uri na umiiral
- Anong uri ng mga gawain ang pinakaangkop sa AI Agents
- Ang mga pangunahing bahagi na gagamitin mo sa pagdisenyo ng isang Agentic na solusyon

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, dapat kang makakaya:

- Ipaliwanag kung ano ang AI Agent at paano ito naiiba sa karaniwang AI na solusyon
- Malaman kung kailan gagamit ng AI Agent (at kung kailan hindi)
- Gumuhit ng pangunahing disenyo ng Agentic na solusyon para sa isang totoong problema

---

## Pagpapakilala sa Mga AI Agents at Uri ng Mga AI Agents

### Ano ang Mga AI Agents?

Narito ang isang simpleng paraan upang isipin ito:

> **Ang mga AI Agents ay mga sistema na nagpapahintulot sa Malalaking Modelo ng Wika (LLMs) na talagang *gawin ang mga bagay* — sa pamamagitan ng pagbibigay sa kanila ng mga kasangkapan at kaalaman para kumilos sa mundo, hindi lang basta sumagot sa mga prompt.**

Unawain natin ito nang mas mabuti:

- **Sistema** — Ang AI Agent ay hindi lang isang bagay. Ito ay isang koleksyon ng mga bahagi na nagtutulungan. Sa kanyang puso, bawat agent ay may tatlong bahagi:
  - **Kapaligiran** — Ang espasyong pinagtatrabahuhan ng agent. Para sa isang agent na nagbu-book ng biyahe, ito ay ang mismong platform ng booking.
  - **Sensors** — Paano binabasa ng agent ang kasalukuyang kalagayan ng kanyang kapaligiran. Maaaring tignan ng travel agent ang availability ng hotel o presyo ng flight.
  - **Actuators** — Paano kumikilos ang agent. Ang travel agent ay maaaring mag-book ng kuwarto, magpadala ng kumpirmasyon, o magkansela ng reservation.

![What Are AI Agents?](../../../translated_images/tl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Malalaking Modelo ng Wika** — Umiiral ang mga agent bago pa man ang LLMs, pero ang LLMs ang nagpapalakas sa makabagong mga agent. Naiintindihan nila ang natural na wika, nakakapag-isip tungkol sa konteksto, at kayang gawing konkretong plano ang malabong kahilingan ng gumagamit.

- **Pagsasagawa ng mga Aksyon** — Kung walang sistema ng agent, ang LLM ay nagge-generate lang ng teksto. Sa loob ng sistema ng agent, ang LLM ay kayang *isaayos* ang mga hakbang — magsaliksik ng database, tumawag sa API, magpadala ng mensahe.

- **Pag-access sa mga Kasangkapan** — Anong kasangkapan ang magagamit ng agent ay depende sa (1) kapaligirang pinatatakbo nito at (2) kung ano ang ibinigay ng developer. Maaring makapaghanap ng mga flight ang travel agent ngunit hindi makapag-edit ng tala ng customer — depende lahat sa iyong pagkakabit.

- **Memorya + Kaalaman** — Maaaring may panandaliang memorya ang mga agent (ang kasalukuyang usapan) at pangmatagalang memorya (database ng customer, mga nakaraang interaksyon). Maaring "maalala" ng travel agent na gusto mo ng mga upuan sa tabing-bintana.

---

### Iba't ibang Uri ng AI Agents

Hindi pareho ang lahat ng agent. Narito ang paghahati-hati ng mga pangunahing uri, gamit ang isang travel booking agent bilang halimbawa:

| **Uri ng Agent** | **Gagawin Nito** | **Halimbawa ng Travel Agent** |
|---|---|---|
| **Simple Reflex Agents** | Sumusunod sa mga mahigpit na patakaran — walang memorya, walang pagpaplano. | Nakakakita ng email ng reklamo → ipinapasa ito sa customer service. Iyon lang. |
| **Model-Based Reflex Agents** | May internal na modelo ng mundo at ina-update ito habang nagbabago. | Sinusubaybayan ang mga istorikal na presyo ng flight at binibigyan ng babala ang mga ruta na biglang tumataas ang presyo. |
| **Goal-Based Agents** | May layunin at tinutukoy kung paano mararating ito hakbang-hakbang. | Nagbu-book ng buong biyahe (flight, sasakyan, hotel) mula sa kasalukuyang lokasyon patungo sa destinasyon. |
| **Utility-Based Agents** | Hindi lang naghahanap ng *isang* solusyon — naghahanap ng *pinakamahusay* sa pamamagitan ng pagsukat ng mga tradeoff. | Inaalam ang balanse ng gastos vs. kaginhawaan para mahanap ang biyahe na pinakabagay sa iyong mga kagustuhan. |
| **Learning Agents** | Lumalago ayon sa panahon sa pamamagitan ng pagkatuto mula sa feedback. | Inaayos ang mga rekomendasyon para sa booking batay sa resulta ng post-trip na survey. |
| **Hierarchical Agents** | Isang mataas na antas na agent ang naghahati ng trabaho sa mga subtask at ipinagkakaloob ito sa mga mas mababang antas na agent. | Ang kahilingan na "kanselahin ang biyahe" ay hinahati sa: kanselahin ang flight, kanselahin ang hotel, kanselahin ang pag-upa ng sasakyan — bawat isa ay hawak ng sub-agent. |
| **Multi-Agent Systems (MAS)** | Maraming independyenteng agent na nagtutulungan (o nagkakumpetensya). | Cooperative: magkakahiwalay na agent ang humahandle sa hotel, flight, at libangan. Competitive: maraming agent ang nakikipagkumpetensya upang mapuno ang mga silid sa hotel sa pinakamurang presyo. |

Ang mga platform ng Microsoft ay nag-uuri rin ng mga agent base sa kung sino ang nagpapatakbo ng orchestration — ang lohika na nagdidikta kung anong hakbang ang susunod. Ang mga pagpipiliang ito sa platform ay hiwalay sa mga uri ng ugali na nasa itaas: ang iyong travel assistant ay maaaring gumamit ng orchestration ng Microsoft o ng sarili mong code. Ihambing ang mga opsyon sa [Mga uri ng Microsoft agent sa isang tingin sa Lesson 02](../02-explore-agentic-frameworks/README.md#mga-uri-ng-microsoft-agent-sa-isang-tingin).

---

## Kailan Gumamit ng AI Agents

Hindi dahil *maaari* kang gumamit ng AI Agent ay *laging* ito angkop gamitin. Narito ang mga sitwasyon kung kailan talagang nagiging kapaki-pakinabang ang mga agent:

![When to use AI Agents?](../../../translated_images/tl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Mga Problema na Walang Tiyak na Sagot** — Kapag hindi maaaring i-pre-program ang mga hakbang upang malutas ang problema. Kailangan ng LLM na tuklasin ang daan nang dynamic.
- **Multi-Step na Proseso** — Mga gawain na nangangailangan ng paggamit ng mga kasangkapan sa maraming yugto, hindi lang isang lookup o pagbuo.
- **Pagpapabuti sa Panahon** — Kapag gusto mong ang sistema ay mas maging matalino base sa feedback ng gumagamit o mga senyales mula sa kapaligiran.

Tatalakayin pa natin nang mas malalim kung kailan (at kailan *hindi*) gagamit ng AI Agents sa araling **Pagbuo ng Mapagkakatiwalaang AI Agents** sa bandang huli ng kurso.

---

## Mga Pangunahing Kaalaman sa Agentic Solutions

### Pag-develop ng Agent

Ang unang gagawin mo kapag gumagawa ng agent ay tukuyin *kung ano ang kaya nitong gawin* — ang mga kasangkapan, mga aksyon, at mga ugali nito.

Sa kurso na ito, ginagamit namin ang **Microsoft Foundry Agent Service** bilang pangunahing platform. Sinusuportahan nito:

- Mga modelo mula sa mga provider tulad ng OpenAI, Mistral, at Meta (Llama)
- Lisensyadong datos mula sa mga provider tulad ng Tripadvisor
- Standardized na mga depinisyon ng kasangkapan sa OpenAPI 3.0

### Mga Agentic Patterns

Nakikipag-ugnayan ka sa LLMs gamit ang mga prompt. Sa mga agent, hindi palaging kaya mong manu-manong likhain ang bawat prompt — kailangang kumilos ang agent sa maraming hakbang. Dito pumapasok ang **Agentic Patterns**. Ito ay mga maaaring gamitin nang paulit-ulit na mga estratehiya para sa pag-prompt at pag-orchestrate ng LLMs sa mas scalable at mapagkakatiwalaang paraan.

Ang kursong ito ay nakaayos base sa mga pinaka-karaniwan at kapaki-pakinabang na agentic na pattern.

### Agentic Frameworks

Ang mga Agentic Framework ay nagbibigay sa mga developer ng mga naka-handang template, kasangkapan, at imprastraktura para sa paggawa ng mga agent. Pinapadali nila ang:

- Pagkabit ng mga kasangkapan at kakayahan
- Pagmamasid sa ginagawa ng agent (at pag-debug kapag may mali)
- Pakikipagtulungan sa maraming agent

Sa kurso na ito, nakatuon kami sa **Microsoft Agent Framework (MAF)** para sa paggawa ng mga production-ready na agent.

---

## Mga Halimbawa ng Code

Handa ka na bang makita itong gumana? Narito ang mga halimbawa ng code para sa araling ito:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## May Mga Tanong Ka Ba?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makipag-ugnayan sa ibang nag-aaral, dumalo sa office hours, at masagot ang iyong mga tanong tungkol sa AI Agent ng komunidad.


---

## Pagsusuri ng Agent na Ito (Opsyonal)

Kapag natutunan mo nang i-deploy ang mga agent sa [Lesson 16](../16-deploying-scalable-agents/README.md), maaari kang magdagdag ng mabilis na post-deploy health check para sa `TravelAgent` ng araling ito gamit ang ready-made na katalogo [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para sa kung paano ito patakbuhin.

---

## Nakaraang Aralin

[Course Setup](../00-course-setup/README.md)

## Susunod na Aralin

[Exploring Agentic Frameworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->