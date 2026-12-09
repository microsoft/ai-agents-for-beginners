# Paggamit ng mga Agentic Protocol (MCP, A2A at NLWeb)

[![Mga Agentic Protocol](../../../translated_images/tl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

Habang dumarami ang paggamit ng mga AI agent, tumitindi rin ang pangangailangan para sa mga protocol na tumitiyak sa standardisasyon at seguridad, at sumusuporta sa bukas na inobasyon. Sa araling ito, tatalakayin natin ang 3 protocol na naglalayong tugunan ang pangangailangang ito — Model Context Protocol (MCP), Agent to Agent (A2A) at Natural Language Web (NLWeb).

## Panimula

Sa araling ito, tatalakayin natin ang:

• Kung paano nagbibigay-daan ang **MCP** sa mga AI Agent na maka-access ng mga panlabas na tool at data para maisagawa ang mga gawain ng user.

•  Kung paano pinapagana ng **A2A** ang komunikasyon at pagtutulungan sa pagitan ng iba't ibang AI agent.

• Kung paano nagdadala ang **NLWeb** ng mga natural language interface sa anumang website, na nagbibigay-daan sa mga AI Agent na tumuklas at makipag-ugnayan sa nilalaman nito.

## Mga Layunin sa Pagkatuto

• **Tukuyin** ang pangunahing layunin at mga pakinabang ng MCP, A2A, at NLWeb sa konteksto ng mga AI agent.

• **Ipaliwanag** kung paano pinapadali ng bawat protocol ang komunikasyon at pakikipag-ugnayan sa pagitan ng mga LLM, tool, at iba pang agent.

• **Kilalanin** ang magkakaibang papel ng bawat protocol sa pagbuo ng mga kumplikadong agentic system.

## Model Context Protocol

Ang **Model Context Protocol (MCP)** ay isang bukas na pamantayan na nagbibigay ng estandardisadong paraan para makapagbigay ang mga application ng konteksto at mga tool sa mga LLM. Nagbibigay-daan ito sa isang "unibersal na adaptor" para sa iba't ibang pinagmumulan ng data at tool na maaaring konektahan ng mga AI Agent sa pare-parehong paraan.

Talakayin natin ang mga bahagi ng MCP, ang mga pakinabang nito kumpara sa direktang paggamit ng API, at isang halimbawa kung paano maaaring gumamit ng MCP server ang mga AI agent.

### Mga Pangunahing Bahagi ng MCP

Gumagana ang MCP gamit ang **arkitekturang client-server** at ang mga pangunahing bahagi nito ay:

• Ang mga **Host** ay mga LLM application (halimbawa, isang code editor gaya ng VSCode) na nagpapasimula ng mga koneksyon sa isang MCP Server.

• Ang mga **Client** ay mga bahagi sa loob ng host application na nagpapanatili ng mga one-to-one na koneksyon sa mga server.

• Ang mga **Server** ay magagaan na program na naglalantad ng mga partikular na kakayahan.

Kabilang sa protocol ang tatlong pangunahing primitive na kumakatawan sa mga kakayahan ng isang MCP Server:

• **Mga Tool**: Ito ang mga natatanging aksyon o function na maaaring tawagin ng isang AI agent para magsagawa ng aksyon. Halimbawa, maaaring maglantad ang isang serbisyo ng lagay ng panahon ng tool na "kunin ang lagay ng panahon", o maaaring maglantad ang isang e-commerce server ng tool na "bumili ng produkto". Inililista ng mga MCP server ang pangalan, paglalarawan, at input/output schema ng bawat tool sa talaan ng kanilang mga kakayahan.

• **Mga Resource**: Ito ang mga read-only na item ng data o dokumento na maaaring ibigay ng isang MCP server at makuha ng mga client kapag kinakailangan. Kabilang sa mga halimbawa ang nilalaman ng file, mga tala sa database, o mga log file. Maaaring text (gaya ng code o JSON) o binary (gaya ng mga larawan o PDF) ang mga resource.

• **Mga Prompt**: Ito ang mga paunang itinakdang template na nagbibigay ng mga mungkahing prompt, na nagbibigay-daan sa mas kumplikadong mga workflow.

### Mga Pakinabang ng MCP

Nag-aalok ang MCP ng mahahalagang pakinabang para sa mga AI Agent:

• **Dinamikong Pagtuklas ng Tool**: Maaaring dinamikong makatanggap ang mga agent mula sa isang server ng listahan ng mga available na tool kasama ang mga paglalarawan sa ginagawa ng mga ito. Naiiba ito sa mga tradisyonal na API, na kadalasang nangangailangan ng nakapirming coding para sa mga integrasyon, kaya naman kailangang i-update ang code sa tuwing may pagbabago sa API. Nag-aalok ang MCP ng paraang "isang beses lang mag-integrate", na nagbibigay ng higit na kakayahang umangkop.

• **Interoperability sa Iba't Ibang LLM**: Gumagana ang MCP sa iba't ibang LLM, kaya may kakayahang lumipat ng mga pangunahing modelo para suriin kung alin ang mas mahusay ang performance.

• **Estandardisadong Seguridad**: Kabilang sa MCP ang isang pamantayang paraan ng authentication, na nagpapahusay sa scalability kapag nagdaragdag ng access sa mga karagdagang MCP server. Mas simple ito kaysa pamahalaan ang iba't ibang key at uri ng authentication para sa sari-saring tradisyonal na API.

### Halimbawa ng MCP

![Diyagram ng MCP](../../../translated_images/tl/mcp-diagram.e4ca1cbd551444a1.webp)

Isipin na gustong mag-book ng user ng flight gamit ang isang AI assistant na pinapagana ng MCP.

1. **Koneksyon**: Kumokonekta ang AI assistant (ang MCP client) sa isang MCP server na ibinigay ng isang airline.

2. **Pagtuklas ng Tool**: Itinatanong ng client sa MCP server ng airline, "Anong mga tool ang available sa inyo?" Sumasagot ang server ng mga tool gaya ng "maghanap ng mga flight" at "mag-book ng mga flight".

3. **Pagtawag sa Tool**: Pagkatapos, hihilingin mo sa AI assistant, "Pakihanap ako ng flight mula Portland papuntang Honolulu." Tinutukoy ng AI assistant, gamit ang LLM nito, na kailangan nitong tawagin ang tool na "maghanap ng mga flight" at ipinapasa nito sa MCP server ang mga kaugnay na parameter (pinagmulan, destinasyon).

4. **Pagsasagawa at Tugon**: Bilang isang wrapper, isinasagawa ng MCP server ang aktuwal na pagtawag sa panloob na booking API ng airline. Pagkatapos, tinatanggap nito ang impormasyon ng flight (hal., JSON data) at ipinapadala ito pabalik sa AI assistant.

5. **Karagdagang Pakikipag-ugnayan**: Ipinapakita ng AI assistant ang mga opsyon sa flight. Kapag pumili ka na ng flight, maaaring tawagin ng assistant ang tool na "mag-book ng flight" sa parehong MCP server para makumpleto ang booking.

## Agent-to-Agent Protocol (A2A)

Habang nakatuon ang MCP sa pagkonekta ng mga LLM sa mga tool, mas pinalalawak ito ng **Agent-to-Agent (A2A) protocol** sa pamamagitan ng pagpapagana sa komunikasyon at pagtutulungan sa pagitan ng iba't ibang AI agent. Ikinokonekta ng A2A ang mga AI agent sa iba't ibang organisasyon, kapaligiran, at tech stack para makumpleto ang isang pinagsasaluhang gawain.

Susuriin natin ang mga bahagi at pakinabang ng A2A, kasama ang isang halimbawa kung paano ito magagamit sa ating travel application.

Nagpapasa ng mga mensahe sa pagitan ng mga agent sa iisang proseso ng Python ang [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb). Ginagamit nito ang [karaniwang setup ng kurso](../00-course-setup/README.md), hindi isang A2A client o server.

Para kumonekta sa isang remote A2A agent sa halip, i-install ang [opsyonal na mga kinakailangan para sa A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) sa parehong environment. Mula sa root ng repository, patakbuhin ang `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini-install nito ang preview na `agent-framework-a2a` ng Microsoft at ang katugmang library ng protocol na `a2a-sdk`. Tingnan ang [Kumonekta sa isang A2A agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para sa halimbawa ng client.

### Mga Pangunahing Bahagi ng A2A

Nakatuon ang A2A sa pagpapagana ng komunikasyon sa pagitan ng mga agent at pagtutulungan ng mga ito para makumpleto ang isang subtask ng user. Nag-aambag dito ang bawat bahagi ng protocol:

#### Agent Card

Katulad ng pagbabahagi ng MCP server ng listahan ng mga tool, taglay ng isang Agent Card ang:
- Ang Pangalan ng Agent.
- Isang **paglalarawan ng mga pangkalahatang gawain** na kinukumpleto nito.
- Isang **listahan ng mga partikular na kasanayan** na may mga paglalarawan upang matulungan ang ibang mga agent (o maging ang mga taong user) na maunawaan kung kailan at bakit nila gugustuhing tawagin ang agent na iyon.
- Ang **kasalukuyang Endpoint URL** ng agent
- Ang **bersyon** at **mga kakayahan** ng agent, gaya ng mga streaming response at push notification.

#### Agent Executor

Responsable ang Agent Executor sa **pagpapasa ng konteksto ng chat ng user sa remote agent**; kailangan ito ng remote agent para maunawaan ang gawaing kailangang tapusin. Sa isang A2A server, ginagamit ng isang agent ang sarili nitong Large Language Model (LLM) upang suriin ang mga papasok na kahilingan at magsagawa ng mga gawain gamit ang sarili nitong mga panloob na tool.

#### Artifact

Kapag nakumpleto na ng remote agent ang hiniling na gawain, nagiging artifact ang kinalabasan ng trabaho nito. **Nilalaman ng artifact ang resulta ng trabaho ng agent**, isang **paglalarawan sa natapos**, at ang **konteksto ng text** na ipinadala sa pamamagitan ng protocol. Matapos maipadala ang artifact, isinasara ang koneksyon sa remote agent hanggang sa kailanganin itong muli.

#### Event Queue

Ginagamit ang bahaging ito para **pamahalaan ang mga update at magpasa ng mga mensahe**. Partikular itong mahalaga sa production para sa mga agentic system upang maiwasang maisara ang koneksyon sa pagitan ng mga agent bago matapos ang isang gawain, lalo na kapag mas matagal bago makumpleto ang mga gawain.

### Mga Pakinabang ng A2A

• **Pinahusay na Pagtutulungan**: Nagbibigay-daan ito sa mga agent mula sa iba't ibang vendor at platform na makipag-ugnayan, magbahagi ng konteksto, at magtulungan, na nagpapadali sa maayos na automation sa iba't ibang sistemang dating hindi magkakaugnay.

• **Kakayahang Pumili ng Modelo**: Maaaring magpasya ang bawat A2A agent kung aling LLM ang gagamitin nito para tugunan ang mga kahilingan, na nagbibigay-daan sa paggamit ng mga na-optimize o na-fine-tune na modelo para sa bawat agent, hindi tulad ng iisang koneksyon sa LLM sa ilang sitwasyon ng MCP.

• **Built-in na Authentication**: Direktang isinama ang authentication sa A2A protocol, na nagbibigay ng matibay na balangkas ng seguridad para sa mga pakikipag-ugnayan ng agent.

### Halimbawa ng A2A

![Diyagram ng A2A](../../../translated_images/tl/A2A-Diagram.8666928d648acc26.webp)

Palawakin natin ang senaryo natin ng pag-book ng biyahe, ngunit sa pagkakataong ito ay gagamit tayo ng A2A.

1. **Kahilingan ng User sa Multi-Agent**: Nakikipag-ugnayan ang isang user sa isang A2A client/agent na "Travel Agent", marahil sa pagsasabi ng, "Pakibook ako ng buong biyahe papuntang Honolulu sa susunod na linggo, kasama ang mga flight, hotel, at nirentahang kotse".

2. **Pagsasaayos ng Travel Agent**: Tinatanggap ng Travel Agent ang kumplikadong kahilingang ito. Ginagamit nito ang LLM nito para pag-isipan ang gawain at tukuyin na kailangan nitong makipag-ugnayan sa iba pang espesyalisadong agent.

3. **Komunikasyon sa Pagitan ng mga Agent**: Pagkatapos, ginagamit ng Travel Agent ang A2A protocol para kumonekta sa mga kasunod na agent, gaya ng "Airline Agent," "Hotel Agent," at "Car Rental Agent" na nilikha ng iba't ibang kumpanya.

4. **Ipinagkatiwalang Pagsasagawa ng Gawain**: Nagpapadala ang Travel Agent ng mga partikular na gawain sa mga espesyalisadong agent na ito (hal., "Maghanap ng mga flight papuntang Honolulu," "Mag-book ng hotel," "Magrenta ng kotse"). Isinasagawa ng bawat espesyalisadong agent ang partikular na bahagi nito ng booking, gamit ang kani-kanilang LLM at sariling mga tool (na maaaring mga MCP server din).

5. **Pinagsama-samang Tugon**: Kapag nakumpleto na ng lahat ng kasunod na agent ang kanilang mga gawain, pinagsasama-sama ng Travel Agent ang mga resulta (mga detalye ng flight, kumpirmasyon ng hotel, booking ng nirentahang kotse) at nagpapadala ng komprehensibong tugon sa user na parang chat.

## Natural Language Web (NLWeb)

Matagal nang pangunahing paraan ang mga website para maka-access ang mga user ng impormasyon at data sa internet.

Tingnan natin ang iba't ibang bahagi ng NLWeb, ang mga pakinabang nito, at isang halimbawa kung paano gumagana ang NLWeb sa pamamagitan ng pagtingin sa ating travel application.

### Mga Bahagi ng NLWeb

- **NLWeb Application (Pangunahing Code ng Serbisyo)**: Ang sistemang nagpoproseso ng mga tanong sa natural language. Ikinokonekta nito ang iba't ibang bahagi ng platform upang makabuo ng mga tugon. Isipin ito bilang **makinang nagpapagana sa mga tampok ng natural language** ng isang website.

- **NLWeb Protocol**: Ito ay isang **pangunahing hanay ng mga tuntunin para sa pakikipag-ugnayan sa website gamit ang natural language**. Nagbabalik ito ng mga tugon sa JSON format (kadalasang gumagamit ng Schema.org). Layunin nitong magbigay ng simpleng pundasyon para sa “AI Web,” tulad ng naging daan ng HTML para makapagbahagi ng mga dokumento online.

- **MCP Server (Model Context Protocol Endpoint)**: Gumagana rin bilang **MCP server** ang bawat setup ng NLWeb. Ibig sabihin, maaari itong **magbahagi ng mga tool (gaya ng paraang “magtanong”) at data** sa iba pang AI system. Sa praktika, nagagamit ng mga AI agent ang nilalaman at mga kakayahan ng website, kaya nagiging bahagi ang site ng mas malawak na “agent ecosystem.”

- **Mga Embedding Model**: Ginagamit ang mga modelong ito upang **gawing mga numerikal na representasyon na tinatawag na vector ang nilalaman ng website** (mga embedding). Kinukuha ng mga vector na ito ang kahulugan sa paraang maihahambing at mahahanap ng mga computer. Iniimbak ang mga ito sa isang espesyal na database, at maaaring piliin ng mga user kung aling embedding model ang gusto nilang gamitin.

- **Vector Database (Mekanismo ng Pagkuha)**: **Iniimbak ng database na ito ang mga embedding ng nilalaman ng website**. Kapag may nagtanong, sinusuri ng NLWeb ang vector database upang mabilis na mahanap ang pinakanauugnay na impormasyon. Nagbibigay ito ng mabilis na listahan ng mga posibleng sagot na niraranggo ayon sa pagkakatulad. Gumagana ang NLWeb sa iba't ibang sistema ng pag-iimbak ng vector gaya ng Qdrant, Snowflake, Milvus, Azure AI Search, at Elasticsearch.

### Halimbawa ng NLWeb

![NLWeb](../../../translated_images/tl/nlweb-diagram.c1e2390b310e5fe4.webp)

Isaalang-alang muli ang website natin para sa pag-book ng biyahe, ngunit sa pagkakataong ito, pinapagana ito ng NLWeb.

1. **Pag-ingest ng Data**: Pina-format gamit ang Schema.org ang mga kasalukuyang katalogo ng produkto ng travel website (hal., mga listahan ng flight, paglalarawan ng hotel, mga tour package) o nilo-load ang mga ito sa pamamagitan ng RSS feed. Ini-ingest ng mga tool ng NLWeb ang nakaayos na data na ito, lumilikha ng mga embedding, at iniimbak ang mga ito sa lokal o remote na vector database.

2. **Tanong sa Natural Language (Tao)**: Binibisita ng isang user ang website at, sa halip na mag-navigate sa mga menu, nagta-type sa interface ng chat ng: "Humanap ka ng pampamilyang hotel sa Honolulu na may swimming pool para sa susunod na linggo".

3. **Pagproseso ng NLWeb**: Tinatanggap ng NLWeb application ang tanong na ito. Ipinapadala nito ang tanong sa isang LLM para maunawaan ito at sabay na hinahanap sa vector database nito ang mga nauugnay na listahan ng hotel.

4. **Tumpak na mga Resulta**: Tumutulong ang LLM na bigyang-kahulugan ang mga resulta ng paghahanap mula sa database, tukuyin ang pinakamainam na tugma batay sa mga pamantayang "pampamilya," "may swimming pool," at "Honolulu," at pagkatapos ay bumuo ng tugon sa natural language. Higit sa lahat, tumutukoy ang tugon sa mga aktuwal na hotel mula sa katalogo ng website, kaya naiiwasan ang gawa-gawang impormasyon.

5. **Pakikipag-ugnayan ng AI Agent**: Dahil nagsisilbi ring MCP server ang NLWeb, maaari ring kumonekta sa instance ng NLWeb ng website na ito ang isang panlabas na AI travel agent. Maaari nang gamitin ng AI agent ang MCP method na `ask` para direktang magtanong sa website: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Ipoproseso ito ng instance ng NLWeb, gamit ang database nito ng impormasyon tungkol sa mga restaurant (kung na-load ito), at magbabalik ng nakaayos na JSON response.

### Marami Ka Pa Bang Tanong Tungkol sa MCP/A2A/NLWeb?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang mag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agent.

## Mga Mapagkukunan

- [MCP para sa mga Nagsisimula](https://aka.ms/mcp-for-beginners)  
- [Mga tool ng Agent Framework MCP](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Lumipat sa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Nakaraang Aralin

[Mga AI Agent sa Production](../10-ai-agents-production/README.md)

## Susunod na Aralin

[Inhinyeriya ng Konteksto para sa mga AI Agent](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->