# Paggamit ng mga Agentic Protocol (MCP, A2A at NLWeb)

[![Mga Agentic Protocol](../../../translated_images/tl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(I-click ang larawan sa itaas para panoorin ang video ng araling ito)_

Habang dumarami ang paggamit ng mga AI agent, tumataas din ang pangangailangan para sa mga protocol na tumitiyak sa standardisasyon at seguridad, at sumusuporta sa bukas na inobasyon. Sa araling ito, tatalakayin natin ang 3 protocol na naglalayong tugunan ang pangangailangang ito — Model Context Protocol (MCP), Agent to Agent (A2A) at Natural Language Web (NLWeb).

## Panimula

Sa araling ito, tatalakayin natin ang:

• Kung paano **MCP** nagbibigay-daan sa mga AI Agent na mag-access ng mga panlabas na tool at data para matapos ang mga gawain ng user.

• Kung paano **A2A** nagbibigay-daan sa komunikasyon at pakikipagtulungan ng iba't ibang AI agent.

• Kung paano **NLWeb** nagdadala ng mga interface ng natural na wika sa anumang website upang matuklasan at mapag-ugnayan ng mga AI Agent ang nilalaman nito.

## Mga Layunin sa Pagkatuto

• **Tukuyin** ang pangunahing layunin at mga pakinabang ng MCP, A2A, at NLWeb sa konteksto ng mga AI agent.

• **Ipaliwanag** kung paano pinapadali ng bawat protocol ang komunikasyon at pakikipag-ugnayan ng mga LLM, tool, at iba pang agent.

• **Kilalanin** ang magkakaibang papel ng bawat protocol sa pagbuo ng mga kumplikadong agentic system.

## Model Context Protocol

Ang **Model Context Protocol (MCP)** ay isang bukas na pamantayan na nagbibigay ng istandardisadong paraan para makapagbigay ang mga application ng konteksto at mga tool sa mga LLM. Nagbibigay-daan ito sa isang “universal adaptor” para sa iba't ibang data source at tool, na pare-parehong paraan ng pagkokonekta rito ng mga AI Agent.

Tingnan natin ang mga bahagi ng MCP, ang mga pakinabang nito kumpara sa direktang paggamit ng API, at isang halimbawa kung paano maaaring gumamit ng MCP server ang mga AI agent.

### Mga Pangunahing Bahagi ng MCP

Gumagana ang MCP gamit ang **arkitekturang client-server** at ang mga pangunahing bahagi nito ay:

• **Mga host** ay mga LLM application (halimbawa, code editor gaya ng VSCode) na nagpapasimula ng mga koneksyon sa isang MCP Server.

• **Mga client** ay mga bahaging nasa loob ng host application na nagpapanatili ng mga one-to-one na koneksyon sa mga server.

• **Mga server** ay magagaan na programang naglalantad ng mga partikular na kakayahan.

Kabilang sa protocol ang tatlong pangunahing primitive na kumakatawan sa mga kakayahan ng isang MCP Server:

• **Mga tool**: Mga hiwa-hiwalay na aksyon o function ang mga ito na maaaring tawagin ng isang AI agent para magsagawa ng aksyon. Halimbawa, maaaring magbigay ang isang serbisyo ng panahon ng tool na “get weather”, o maaaring magbigay ang isang e-commerce server ng tool na “purchase product”. Ipinapaalam ng mga MCP server ang pangalan, paglalarawan, at input/at output schema ng bawat tool sa listahan ng mga kakayahan nito.

• **Mga resource**: Mga read-only na data item o dokumento ang mga ito na maaaring ibigay ng MCP server at kunin ng mga client kung kinakailangan. Kabilang sa mga halimbawa ang nilalaman ng file, mga tala sa database, o mga log file. Maaaring text ang mga resource (gaya ng code o JSON) o binary (gaya ng mga larawan o PDF).

• **Mga prompt**: Mga paunang itinakdang template ang mga ito na nagbibigay ng mga mungkahing prompt, at nagbibigay-daan sa mas kumplikadong workflow.

### Mga Pakinabang ng MCP

Nag-aalok ang MCP ng mahahalagang pakinabang para sa mga AI Agent:

• **Dinamikong Pagtuklas ng Tool**: Maaaring dinamikong makatanggap ang mga agent mula sa isang server ng listahan ng mga available na tool, kasama ang mga paglalarawan ng ginagawa ng mga ito. Kabaligtaran ito ng mga tradisyonal na API, na kadalasang nangangailangan ng nakapirming pagko-code para sa mga integration, kaya kailangan ng mga pagbabago sa code sa tuwing nagbabago ang API. Nag-aalok ang MCP ng pamamaraang “isang beses lang mag-integrate”, na nagdudulot ng mas mahusay na kakayahang umangkop.

• **Interoperability sa Iba't Ibang LLM**: Gumagana ang MCP sa iba't ibang LLM, kaya madaling magpalit ng mga pangunahing modelo para suriin kung alin ang mas mahusay ang performance.

• **Istandardisadong Seguridad**: May kasamang pamantayang paraan ng authentication ang MCP, na nagpapahusay sa scalability kapag nagdaragdag ng access sa iba pang MCP server. Mas simple ito kaysa sa pamamahala ng magkakaibang key at uri ng authentication para sa iba't ibang tradisyonal na API.

### Halimbawa ng MCP

![Diyagram ng MCP](../../../translated_images/tl/mcp-diagram.e4ca1cbd551444a1.webp)

Isipin na gustong mag-book ng user ng flight gamit ang AI assistant na pinapagana ng MCP.

1. **Koneksyon**: Kumokonekta ang AI assistant (ang MCP client) sa MCP server na ibinigay ng isang airline.

2. **Pagtuklas ng Tool**: Itinatanong ng client sa MCP server ng airline, “Anong mga tool ang available sa inyo?” Tumutugon ang server gamit ang mga tool gaya ng “search flights” at “book flights”.

3. **Pagtawag sa Tool**: Pagkatapos, hihilingin mo sa AI assistant, “Pakihanap ng flight mula Portland papuntang Honolulu.” Gamit ang LLM nito, tinutukoy ng AI assistant na kailangan nitong tawagin ang tool na “search flights” at ipinapasa nito ang mga nauugnay na parameter (pinanggalingan, destinasyon) sa MCP server.

4. **Pagpapatupad at Tugon**: Bilang wrapper, isinasagawa ng MCP server ang aktuwal na pagtawag sa internal booking API ng airline. Pagkatapos, natatanggap nito ang impormasyon tungkol sa flight (hal., JSON data) at ipinapadala ito pabalik sa AI assistant.

5. **Karagdagang Pakikipag-ugnayan**: Ipinapakita ng AI assistant ang mga opsyon sa flight. Kapag pumili ka na ng flight, maaaring tawagin ng assistant ang tool na “book flight” sa parehong MCP server para makumpleto ang booking.

## Agent-to-Agent Protocol (A2A)

Nakatuon ang MCP sa pagkonekta ng mga LLM sa mga tool, samantalang ang **Agent-to-Agent (A2A) protocol** ay higit pa rito dahil nagbibigay-daan ito sa komunikasyon at pakikipagtulungan ng iba't ibang AI agent. Ikinokonekta ng A2A ang mga AI agent sa magkakaibang organisasyon, kapaligiran, at tech stack para makumpleto ang isang pinagsasaluhang gawain.

Susuriin natin ang mga bahagi at pakinabang ng A2A, pati na ang isang halimbawa kung paano ito maaaring gamitin sa ating travel application.

Ang [notebook na travel-agent](./code_samples/11-a2a-agent-framework.ipynb) ay nagpapasa ng mga mensahe sa pagitan ng mga agent sa iisang proseso ng Python. Ginagamit nito ang [karaniwang setup ng kurso](../00-course-setup/README.md), hindi isang A2A client o server.

Para kumonekta sa isang remote A2A agent, i-install ang [mga opsyonal na A2A requirement](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) sa parehong kapaligiran. Mula sa root ng repository, patakbuhin ang `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini-install nito ang preview na bersyon ng Microsoft ng `agent-framework-a2a` adapter at ang katugmang `a2a-sdk` library ng protocol. Tingnan ang [Kumonekta sa isang A2A agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para sa halimbawa ng client.

### Mga Pangunahing Bahagi ng A2A

Nakatuon ang A2A sa pagpapagana ng komunikasyon sa pagitan ng mga agent at pagtutulungan nila para makumpleto ang isang bahaging gawain ng user. May ambag dito ang bawat bahagi ng protocol:

#### Agent Card

Tulad ng pagbabahagi ng MCP server ng listahan ng mga tool, naglalaman ang Agent Card ng:
- Pangalan ng Agent.
- Isang **paglalarawan ng mga pangkalahatang gawaing** ginagawa nito.
- Isang **listahan ng mga partikular na kasanayan** na may mga paglalarawan upang matulungan ang ibang agent (o maging ang mga taong user) na maunawaan kung kailan at bakit nila gugustuhing tawagin ang agent na iyon.
- Ang **kasalukuyang Endpoint URL** ng agent
- Ang **bersyon** at **mga kakayahan** ng agent, gaya ng streaming response at mga push notification.

#### Agent Executor

Responsibilidad ng Agent Executor ang **pagpasa ng konteksto ng pakikipag-usap ng user sa remote agent**, —kailangan ito ng remote agent para maunawaan ang gawaing dapat tapusin. Sa isang A2A server, ginagamit ng agent ang sarili nitong Large Language Model (LLM) para suriin ang mga papasok na kahilingan at isagawa ang mga gawain gamit ang sarili nitong mga internal na tool.

#### Artifact

Kapag natapos na ng remote agent ang hiniling na gawain, nagiging artifact ang resulta ng trabaho nito. Ang isang artifact **ay naglalaman ng resulta ng trabaho ng agent**, ng **paglalarawan sa natapos na gawain**, at ng **konteksto ng teksto** na ipinapadala sa pamamagitan ng protocol. Pagkatapos maipadala ang artifact, isinasara ang koneksyon sa remote agent hanggang sa kailanganin itong muli.

#### Event Queue

Ginagamit ang bahaging ito para sa **pangangasiwa ng mga update at pagpapasa ng mga mensahe**. Partikular itong mahalaga sa mga production agentic system para hindi maisara ang koneksyon sa pagitan ng mga agent bago makumpleto ang isang gawain, lalo na kung matagal itong matapos.

### Mga Pakinabang ng A2A

• **Pinahusay na Pakikipagtulungan**: Nagbibigay-daan ito sa mga agent mula sa magkakaibang vendor at platform na makipag-ugnayan, magbahagi ng konteksto, at magtulungan, kaya nagiging tuluy-tuloy ang automation sa mga sistemang karaniwang hindi magkakaugnay.

• **Kakayahang Pumili ng Modelo**: Maaaring magpasya ang bawat A2A agent kung aling LLM ang gagamitin nito para tugunan ang mga kahilingan, na nagbibigay-daan sa paggamit ng mga modelong na-optimize o na-fine-tune para sa bawat agent, di-gaya ng iisang koneksyon sa LLM sa ilang sitwasyon ng MCP.

• **Built-in na Authentication**: Direktang isinama ang authentication sa A2A protocol, kaya nagkakaroon ng matibay na balangkas ng seguridad para sa mga pakikipag-ugnayan ng agent.

### Halimbawa ng A2A

![Diyagram ng A2A](../../../translated_images/tl/A2A-Diagram.8666928d648acc26.webp)

Palawakin natin ang halimbawa ng pag-book ng biyahe, pero sa pagkakataong ito ay gagamit tayo ng A2A.

1. **Kahilingan ng User sa Maraming Agent**: Nakikipag-ugnayan ang isang user sa A2A client na “Travel Agent”/na agent, halimbawa, sa pagsasabing, “Pakibook ako ng buong biyahe papuntang Honolulu para sa susunod na linggo, kasama ang mga flight, hotel, at nirentahang kotse.”

2. **Orkestrasyon ng Travel Agent**: Tinatanggap ng Travel Agent ang kumplikadong kahilingang ito. Ginagamit nito ang LLM nito para pag-isipan ang gawain at tukuyin na kailangan nitong makipag-ugnayan sa iba pang espesyalisadong agent.

3. **Komunikasyon sa Pagitan ng mga Agent**: Pagkatapos, ginagamit ng Travel Agent ang A2A protocol para kumonekta sa mga downstream agent, gaya ng “Airline Agent,” “Hotel Agent,” at “Car Rental Agent” na ginawa ng iba't ibang kumpanya.

4. **Pagpapatupad ng Ipinatalagang Gawain**: Nagpapadala ang Travel Agent ng mga partikular na gawain sa mga espesyalisadong agent na ito (hal., “Maghanap ng mga flight papuntang Honolulu,” “Mag-book ng hotel,” “Magrenta ng kotse”). Isinasagawa ng bawat espesyalisadong agent na ito, na nagpapatakbo ng sarili nitong LLM at gumagamit ng sarili nitong mga tool (na maaaring mismong mga MCP server), ang partikular na bahagi nito ng booking.

5. **Pinagsama-samang Tugon**: Kapag natapos na ng lahat ng downstream agent ang kanilang mga gawain, pinagsasama-sama ng Travel Agent ang mga resulta (mga detalye ng flight, kumpirmasyon ng hotel, booking ng nirentahang kotse) at nagpapadala ng komprehensibong tugon sa user na parang pakikipag-chat.

## Natural Language Web (NLWeb)

Matagal nang pangunahing paraan ang mga website para ma-access ng mga user ang impormasyon at data sa internet.

Tingnan natin ang iba't ibang bahagi ng NLWeb, ang mga pakinabang nito, at isang halimbawa ng paggana nito gamit ang ating travel application.

### Mga Bahagi ng NLWeb

- **NLWeb Application (Pangunahing Code ng Serbisyo)**: Ang sistemang nagpoproseso ng mga tanong sa natural na wika. Ikinokonekta nito ang iba't ibang bahagi ng platform upang makabuo ng mga tugon. Maaari mo itong isipin bilang **makinang nagpapagana sa mga feature ng natural na wika** ng isang website.

- **NLWeb Protocol**: Isa itong **pangunahing hanay ng mga panuntunan para sa pakikipag-ugnayan sa natural na wika** sa isang website. Nagbabalik ito ng mga tugon sa JSON format (na kadalasang gumagamit ng Schema.org). Layunin nitong magbigay ng simpleng pundasyon para sa “AI Web,” gaya ng pagpapahintulot ng HTML sa pagbabahagi ng mga dokumento online.

- **MCP Server (Endpoint ng Model Context Protocol)**: Gumagana rin ang bawat NLWeb setup bilang isang **MCP server**. Ibig sabihin, maaari itong **magbahagi ng mga tool (gaya ng paraang “ask”) at data** sa iba pang AI system. Sa praktika, ginagawa nitong magagamit ng mga AI agent ang nilalaman at mga kakayahan ng website, kaya nagiging bahagi ang site ng mas malawak na “agent ecosystem.”

- **Mga Modelong Embedding**: Ginagamit ang mga modelong ito para **gawing mga numerikal na representasyong tinatawag na vector ang nilalaman ng website** (mga embedding). Kinukuha ng mga vector na ito ang kahulugan sa paraang maihahambing at mahahanap ng mga computer. Iniimbak ang mga ito sa isang espesyal na database, at maaaring pumili ang mga user kung aling embedding model ang gagamitin.

- **Vector Database (Mekanismo ng Pagkuha)**: Ang database na ito ay **nag-iimbak ng mga embedding ng nilalaman ng website**. Kapag may nagtanong, sinusuri ng NLWeb ang vector database para mabilis na mahanap ang pinakanauugnay na impormasyon. Nagbibigay ito ng mabilis na listahan ng mga posibleng sagot na pinagsunod-sunod batay sa pagkakatulad. Gumagana ang NLWeb sa iba't ibang sistema ng vector storage gaya ng Qdrant, Snowflake, Milvus, Azure AI Search, at Elasticsearch.

### Halimbawa ng NLWeb

![NLWeb](../../../translated_images/tl/nlweb-diagram.c1e2390b310e5fe4.webp)

Balikan natin ang website natin para sa pag-book ng biyahe, pero sa pagkakataong ito ay pinapagana ito ng NLWeb.

1. **Pag-ingest ng Data**: Ang mga dati nang katalogo ng produkto ng website para sa paglalakbay (hal., mga listahan ng flight, paglalarawan ng hotel, mga tour package) ay naka-format gamit ang Schema.org o nilo-load sa pamamagitan ng mga RSS feed. Ini-ingest ng mga tool ng NLWeb ang nakaayos na data na ito, lumilikha ng mga embedding, at iniimbak ang mga ito sa lokal o remote na vector database.

2. **Query sa Natural na Wika (Tao)**: Bumisita ang isang user sa website at, sa halip na mag-navigate sa mga menu, nagta-type sa chat interface ng: “Maghanap ka ng hotel sa Honolulu na pampamilya, may pool, at available sa susunod na linggo.”

3. **Pagproseso ng NLWeb**: Tinatanggap ng NLWeb application ang query na ito. Ipinapadala nito ang query sa isang LLM para maunawaan ito, habang sabay na hinahanap sa vector database nito ang mga nauugnay na listahan ng hotel.

4. **Mga Tumpak na Resulta**: Tumutulong ang LLM na bigyang-kahulugan ang mga resulta ng paghahanap mula sa database, tukuyin ang pinakamainam na tugma batay sa mga pamantayang “pampamilya,” “pool,” at “Honolulu,” at pagkatapos ay bumuo ng tugon sa natural na wika. Higit sa lahat, tumutukoy ang tugon sa mga totoong hotel mula sa katalogo ng website, kaya naiiwasan ang pag-imbento ng impormasyon.

5. **Pakikipag-ugnayan sa AI Agent**: Dahil nagsisilbi ang NLWeb bilang MCP server, maaari ring kumonekta sa NLWeb instance ng website na ito ang isang panlabas na AI travel agent. Pagkatapos, magagamit ng AI agent ang `ask` MCP method para direktang mag-query sa website: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Ipoproseso ito ng NLWeb instance gamit ang database nito ng impormasyon tungkol sa restaurant (kung na-load), at magbabalik ito ng nakaayos na JSON response.

### May Iba Pa Bang Tanong Tungkol sa MCP/A2A/o NLWeb?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Mga Sanggunian

- [MCP para sa mga Baguhan](https://aka.ms/mcp-for-beginners)  
- [Mga MCP tool ng Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Lumipat sa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Nakaraang Aralin

[Mga AI Agent sa Produksyon](../10-ai-agents-production/README.md)

## Susunod na Aralin

[Inhinyeriya ng Konteksto para sa mga AI Agent](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->