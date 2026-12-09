# Paggawa ng mga Lokal na AI Agent Gamit ang Microsoft Foundry Local at Qwen

![Paggawa ng mga Lokal na AI Agent](../../../translated_images/tl/lesson-17-thumbnail.f86434c595a408fc.webp)

Pinalawak ng nakaraang aralin ang mga agent *pataas* patungo sa cloud. Sa araling ito, ibinababa naman ang mga ito *pababa* sa isang makina. Sa pagtatapos, magkakaroon ka ng gumaganang engineering assistant na nangangatuwiran, tumatawag ng mga tool, nagbabasa ng iyong mga file, at naghahanap sa iyong dokumentasyon — **nang walang kahit isang cloud inference call.**

Bakit mo gugustuhin iyon? Narito ang tatlong dahilan na palaging lumilitaw sa aktuwal na gawaing pang-engineering:

- **Privacy.** Hindi umaalis sa makina ang code at mga dokumento. Walang prompt, snippet, o data ng customer na tumatawid sa hangganan ng network.
- **Gastos.** Walang bayad kada token ang lokal na inference. Maaari kang mag-iterate buong araw sa halaga lamang ng kuryente.
- **Offline.** Sa eroplano, sa isang secure na pasilidad, o kapag may outage, gumagana pa rin ang agent.

Ang kapalit nito ay ipagpapalit mo ang isang frontier cloud model sa isang **Small Language Model (SLM)** na tumatakbo sa iyong CPU, GPU, o NPU. Ang araling ito ay tungkol sa paggawa ng mga agent na *mahusay* sa loob ng limitasyong iyon sa halip na magkunwaring wala ito.

## Panimula

Saklaw ng araling ito ang:

- **Small Language Models (SLMs)** — kung ano ang mga ito, saan sila mahusay, at saan hindi.
- **Microsoft Foundry Local** — isang runtime na nagda-download at nagseserbisyo ng mga model sa mismong device sa pamamagitan ng isang **API na compatible sa OpenAI**.
- **Mga Qwen model para sa function calling** — mga SLM na maaasahang gumagawa ng mga tool call, kaya nagiging posible ang mga lokal na *agent* (hindi lamang lokal na chat) .
- **Mga lokal na tool, lokal na RAG, at lokal na MCP** — pagbibigay ng mga kakayahan sa agent nang hindi gumagamit ng cloud.
- **Mga hybrid na pattern** — kung kailan pananatilihing lokal ang mga bagay at kung kailan gagamit ng cloud.

## Mga Layunin sa Pagkatuto

Pagkatapos ng araling ito, malalaman mo kung paano:

- Ipaliwanag ang mga trade-off ng SLM at pumili ng mga angkop na gamit para sa lokal na agent.
- Magsilbi ng Qwen model nang lokal gamit ang Foundry Local at kumonekta rito sa pamamagitan ng endpoint na compatible sa OpenAI.
- Gumawa ng agent na tumatawag ng mga tool at ganap na tumatakbo sa iyong workstation.
- Magdagdag ng lokal na RAG para sa sarili mong mga dokumento gamit ang lokal na vector database (Chroma).
- Ikonekta ang agent sa isang lokal na MCP server at pag-isipan ang mga hybrid na disenyong lokal/cloud.

## Mga Kinakailangan

Ipinapalagay ng araling ito na natapos mo na ang mga naunang aralin at pamilyar ka sa:

- [Paggamit ng Tool](../04-tool-use/README.md) (Aralin 4) at [Agentic RAG](../05-agentic-rag/README.md) (Aralin 5).
- [Mga Agentic Protocol / MCP](../11-agentic-protocols/README.md) (Aralin 11).
- Ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Aralin 14).

Kakailanganin mo rin ang:

- Isang developer workstation. **Ang 8 GB RAM ay isang makatotohanang minimum**; komportable ang 16 GB pataas. Nakakatulong ang GPU o NPU ngunit hindi kinakailangan.
- **Microsoft Foundry Local** na naka-install (tingnan ang seksyon ng setup sa ibaba).
- Python 3.12+ at ang mga package sa repository [`requirements.txt`](../../../requirements.txt), kasama ang `foundry-local-sdk` (2.x), `openai`, at `chromadb` para sa araling ito.

## Small Language Models: Ang Tamang Tool para sa Lokal na Gawain

Ang isang frontier cloud model ay may daan-daang bilyong parameter at sinusuportahan ng isang data center. Ang isang SLM ay may ilang bilyong parameter at kailangang magkasya sa RAM ng iyong laptop. Dahil sa pagkakaibang iyon, malinaw kung ano ang dapat asahan.

**Mahusay ang mga SLM sa:**

- Mga nakaayos at may limitasyong gawain — pag-uuri, pagkuha ng impormasyon, at pagbubuod ng isang kilalang dokumento.
- **Pagtawag ng tool** — pagpapasya kung aling function ang tatawagin at kung anong mga argument ang gagamitin.
- Mabilis, mura, at pribadong pag-iiterate gamit ang sarili mong data.

**Mas mahina ang mga SLM sa:**

- Bukas at multi-hop na pangangatwiran sa malaking konteksto.
- Malawak na kaalaman tungkol sa mundo (mas kaunti ang nakita nila at mas marami silang nakakalimutan).

Kaya ang epektibong estratehiya para sa mga lokal na agent ay: **hayaang mag-orkestra ang SLM at ipaubaya sa mga tool ang mabibigat na gawain.** Hindi kailangang *malaman* ng model ang iyong codebase — kailangan nitong malaman kung kailan tatawagin ang `read_file` at `search_docs`. Direktang sinasamantala nito ang mga kalakasan ng isang SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** ay isang magaan na runtime na nagda-download, namamahala, at nagseserbisyo ng mga model nang ganap sa iyong makina. Ang pinakamahalagang feature nito para sa atin ay nagbibigay ito ng isang **HTTP endpoint na compatible sa OpenAI** — na nangangahulugang gumagana rito ang OpenAI SDK at ang OpenAI client ng Microsoft Agent Framework sa pamamagitan lamang ng pagpapalit ng `base_url`. Direktang magagamit ang lahat ng natutunan mo tungkol sa paggawa ng mga agent; ang endpoint lamang ang lilipat mula sa cloud patungo sa `localhost`.

Awtomatikong pinipili rin ng Foundry Local ang pinakamahusay na build ng isang model para sa iyong hardware — isang CPU build, isang CUDA/GPU build, o isang NPU build — kaya hindi mo na kailangang manu-manong mag-optimize para sa bawat makina.

### Setup

I-install ang Foundry Local (tingnan ang [dokumentasyon](https://learn.microsoft.com/azure/foundry-local/get-started) para sa iyong OS), pagkatapos ay tiyaking gumagana ito:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kapag tumatakbo na ang serbisyo, mayroon ka nang lokal na endpoint na compatible sa OpenAI (karaniwan ay `http://localhost:PORT/v1`). Ginagamit ng notebook ang `foundry-local-sdk` para i-download at i-load ang model at simulan ang endpoint mismo, pagkatapos ay binabasa ang URL mula sa SDK, kaya hindi mo kailangang i-hard-code ang port.

## Qwen Function Calling: Bakit Ito Mahalaga

Agent lamang ang isang agent kung kaya nitong tumawag ng mga tool. Maraming SLM ang kayang makipag-chat ngunit gumagawa ng hindi maaasahan at maling pagkakabuo ng mga tool call. **Qwen** na mga model ay sinanay para sa function calling at palaging gumagawa ng mga tool-call structure na tama ang pagkakabuo — na siyang nagpapabago sa isang lokal na chat model upang maging lokal na *agent*.

Ang daloy ay ang pamilyar mo nang karaniwang tool-calling loop, na tumatakbo lamang sa mismong device:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Lokal na RAG

Sa paghahanap ng dokumentasyon nasusulit ang mga lokal na agent. Sa halip na umasang kabisado ng SLM ang mga dokumento ng iyong framework, ginagawa mong embedding ang mga ito sa isang **lokal na vector database** at hinahayaan ang agent na kunin ang mga nauugnay na bahagi kapag kailangan.

Ginagamit natin ang **Chroma**, isang embedded vector store na tumatakbo sa loob ng proseso at walang server na kailangang pamahalaan. Ganap na lokal ang pipeline: lokal na embedding model → lokal na mga vector → lokal na pagkuha → lokal na SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ito rin ang Agentic RAG pattern mula sa Aralin 5 — ang pagkakaiba lamang ay tumatakbo ang bawat bahagi sa iyong makina.

## Mga Lokal na MCP Server

[MCP](../11-agentic-protocols/README.md) ay isang transport, hindi isang cloud service. Ang isang MCP server ay maaaring tumakbo bilang lokal na proseso sa `stdio`, na nagbibigay ng mga tool sa iyong agent sa pamamagitan ng karaniwang protocol. Nagbibigay-daan ito upang magamit mong muli ang lumalaking ecosystem ng mga MCP server — access sa filesystem, mga git operation, at mga database query — nang ganap na offline.

Iba ang kalagayan ng seguridad kaysa sa cloud, ngunit hindi ito nawawala: ang isang lokal na MCP server ay tumatakbo pa rin gamit ang mga pahintulot ng iyong user, kaya limitahan kung ano ang maaari nitong galawin (isang project directory, hindi ang iyong buong home folder) at ituring ang mga output nito bilang mga input na kailangang i-validate.

## Mga Hybrid na Cloud-at-Lokal na Pattern

Ang lokal muna ay hindi nangangahulugang lokal lamang. Ang mga mature na sistema ay nagruruta batay sa pagiging sensitibo at hirap:

| Sitwasyon | Saan ito tumatakbo |
| --- | --- |
| Sensitibong code / data, o offline | **Lokal na SLM** |
| Simple at limitadong gawain | **Lokal na SLM** (mura, mabilis) |
| Mahirap na multi-hop na pangangatwiran sa hindi sensitibong data | **Cloud model** |
| Lahat ng gawain, kapag may outage | **Lokal na SLM** (maayos na pagbaba ng kakayahan) |

Sinasalamin nito ang konsepto ng **model routing** mula sa Aralin 16 — maliban na ang isa sa mga "model" ay ang sarili mong makina. Ang isang matatag na disenyo ay bumabalik sa lokal kapag hindi available ang cloud, kaya bumababa lamang ang kalidad ng agent sa halip na ganap itong pumalya.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Hands-On Lab: Isang Lokal na Engineering Assistant

Buksan ang [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) at sundin ang mga hakbang dito. Gagawa ka ng isang **lokal na engineering assistant** na ganap na tumatakbo sa iyong workstation at kayang:

1. **Tumawag ng mga tool** — sa pamamagitan ng Qwen function calling gamit ang Foundry Local.
2. **Magsagawa ng mga lokal na file operation** — ilista at basahin ang mga file sa isang project directory.
3. **Magsuri ng code** — mag-ulat ng mga batayang metric sa isang source file.
4. **Maghanap sa dokumentasyon** — lokal na RAG sa isang docs folder gamit ang Chroma.
5. **Gumamit ng MCP** — kumonekta sa isang lokal na MCP server (na may maayos na paglaktaw kung walang naka-configure).

Walang cloud inference na ginagamit sa anumang yugto.

### Walkthrough

Kumokonekta ang assistant sa Foundry Local sa pamamagitan ng endpoint na compatible sa OpenAI, kaya halos kapareho ng sa mga cloud lesson ang agent code — ang client lamang ang nagbabago:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Ang mga tool ay mga ordinaryong Python function na limitado sa isang project directory:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pansinin ang sandbox check — kahit lokal, isang panganib ang tool na nagbabasa ng anumang path. Nililimitahan ng notebook ang bawat tool sa isang project root.

## Pagsusuri ng Kaalaman

Subukan ang iyong pag-unawa bago magpatuloy sa takdang-aralin.

**1. Magbigay ng dalawang kongkretong dahilan upang patakbuhin ang isang agent nang lokal sa halip na sa cloud.**

<details>
<summary>Sagot</summary>

Alinman sa dalawa sa mga ito: **privacy** (hindi umaalis sa makina ang code at data), **gastos** (walang bayad kada token para sa inference), at **kakayahang gumana nang offline** (gumagana nang walang network — sa eroplano, sa isang secure na pasilidad, o kapag may outage). Ang mga limitasyon sa regulasyon/pagsunod na nagbabawal sa pagpapadala ng data palabas ng device ay karaniwang dahilan para sa privacy.
</details>

**2. Ano ang inirerekomendang paghahati ng gawain sa pagitan ng isang SLM at ng mga tool nito sa isang lokal na agent, at bakit?**

<details>
<summary>Sagot</summary>

Hayaang **mag-orkestra** (magpasya kung aling tool ang tatawagin at kung anong mga argument ang gagamitin) ang SLM at hayaang **gawin ng mga tool ang mabibigat na gawain** (pagbasa ng mga file, pagkuha ng mga dokumento, pagkuwenta ng mga resulta). Mahusay ang mga SLM sa mga limitadong desisyon tulad ng pagpili ng tool ngunit mas mahina sa malawak na kaalaman at mahabang multi-hop na pangangatwiran, kaya ang pag-asa sa mga tool ay sumasamantala sa kanilang mga kalakasan.
</details>

**3. Ano ang nagbibigay-daan upang magamit muli ang cloud agent code sa Foundry Local?**

<details>
<summary>Sagot</summary>

Nagbibigay ang Foundry Local ng isang **HTTP endpoint na compatible sa OpenAI**. Gumagana rito ang OpenAI SDK at ang OpenAI client ng Agent Framework sa pamamagitan lamang ng pagpapalit ng `base_url` (at paggamit ng lokal na placeholder API key). Nananatiling pareho ang lahat ng iba pa sa agent code.
</details>

**4. Bakit partikular tayong gumagamit ng Qwen function-calling model sa halip na anumang SLM?**

<details>
<summary>Sagot</summary>

Dahil ang isang agent ay kailangang gumawa ng maaasahan at tama ang pagkakabuo na mga **tool call**. Maraming SLM ang kayang makipag-chat ngunit gumagawa ng mali ang pagkakabuo o hindi pare-parehong mga tool-call structure. Ang mga Qwen model ay sinanay para sa function calling at gumagawa ng pare-parehong mga tool call, na siyang nagpapabago sa isang lokal na chat model upang maging isang gumaganang lokal na agent.
</details>

**5. Sa lokal na RAG pipeline, aling mga bahagi ang tumatakbo sa makina?**

<details>
<summary>Sagot</summary>

Lahat ng ito: ang embedding model, ang vector database (Chroma, sa disk), ang hakbang ng pagkuha, at ang SLM. Ginagawang embedding, iniimbak, at kinukuha nang lokal ang mga dokumento, at sinusuri ang mga ito ng isang lokal na model — walang bahaging gumagamit ng cloud.
</details>

**6. Ang isang lokal na MCP server ay tumatakbo sa iyong makina. Awtomatiko ba itong ligtas dahil doon? Anong pag-iingat ang dapat mo pa ring gawin?**

<details>
<summary>Sagot</summary>

Hindi. Tumatakbo ang isang lokal na MCP server gamit ang mga pahintulot ng iyong user, kaya maaari nitong galawin ang anumang maaari mong galawin. Limitahan ito sa kailangan nito (halimbawa, isang project directory sa halip na ang iyong buong home folder) at ituring ang mga output nito bilang mga input na kailangang i-validate bago gamitin.
</details>

**7. Ilarawan ang isang makatwirang hybrid routing rule na may kasamang lokal na model.**

<details>
<summary>Sagot</summary>

Iruta ang sensitibo o offline na mga request sa lokal na SLM; iruta ang mga simple at limitadong gawain sa lokal na SLM para sa bilis at mababang gastos; iruta ang mahirap na multi-hop na pangangatwiran sa hindi sensitibong data sa isang cloud model; at bumalik sa lokal na SLM kung hindi available ang cloud upang maayos na bumaba ang kakayahan ng agent sa halip na pumalya. Ito ay model routing (Aralin 16) na ang lokal na makina ay isa sa mga model.
</details>

**8. Ano ang makatotohanang minimum na RAM para patakbuhin ang lokal na agent sa araling ito, at ano ang pakinabang ng mas malaking RAM?**

<details>
<summary>Sagot</summary>

Humigit-kumulang **8 GB** ang makatotohanang minimum; komportable ang 16 GB pataas. Sa mas malaking RAM, maaari kang magpatakbo ng mas malalaki at mas mahuhusay na model at magpanatili ng mas maraming konteksto sa memory. Pinapabilis ng GPU o NPU ang inference ngunit hindi ito kinakailangan — pumipili ang Foundry Local ng CPU build kapag walang available na accelerator.
</details>

## Takdang-Aralin

Palawakin ang lokal na engineering assistant upang maging isang **lokal na tagasuri ng dokumentasyon** para sa isang maliit na proyektong gusto mo (maaari mong gamitin ang isa sa mga lesson folder ng repo na ito).

Dapat gawin ng iyong isusumite ang mga sumusunod:

1. **Mag-index ng isang aktuwal na docs/code folder** sa Chroma (hindi bababa sa limang file).
2. **Magdagdag ng `find_todos` tool** na mag-i-scan sa proyekto para sa mga komentong `TODO`/`FIXME` at ibabalik ang mga ito kasama ang file at numero ng linya — habang pinananatili ang parehong sandbox check gaya ng `read_file`.
3. **Magtanong sa agent ng tatlong tanong** na mag-uutos dito na pagsamahin ang mga tool: isang purong tanong sa RAG, isang nangangailangan ng pagbasa sa isang partikular na file, at isang nangangailangan ng paghahanap ng mga TODO.
4. **Sukatin ito**: orasan ang bawat isa sa tatlong tugon at itala ang mga ito sa isang markdown cell. Magkomento kung katanggap-tanggap ang latency para sa nilalayong workflow mo.

Pagkatapos ay sumulat ng maikling talata tungkol sa **kung ano ang ililipat mo sa cloud at kung ano ang pananatilihin mong lokal** para sa reviewer na ito, at kung bakit. Susukatin ka batay sa kung tama ang pagkakakabit ng mga lokal na bahagi at kung matibay ang hybrid na pangangatwiran mo — hindi batay sa kalidad ng modelo.

## Buod

Sa araling ito, bumuo ka ng agent na tumatakbo nang buo sa sarili mong makina:

- **Ipinagpapalit ng mga SLM** ang lawak ng kakayahan kapalit ng privacy, gastos, at offline na operasyon — at pinakamabisa ang mga ito kapag **nag-oorkestrate ng mga tool** sa halip na sila mismo ang magtaglay ng lahat ng kaalaman.
- Nagbibigay ang **Foundry Local** ng mga modelo sa mismong device sa likod ng isang **endpoint na tugma sa OpenAI**, kaya maililipat ang code ng cloud agent mo sa pamamagitan ng isang linyang pagbabago.
- Ginagawang posible ng **mga modelo ng Qwen na tumatawag ng function** ang maaasahang pagtawag ng mga lokal na tool — at samakatuwid, ang mga lokal na *agent*.
- Nagbibigay ang **lokal na RAG** (Chroma) at **lokal na MCP** ng mga kakayahan sa agent nang hindi umaalis sa makina.
- Hinahayaan ka ng **mga hybrid na pattern** na magruta batay sa pagiging sensitibo at hirap, habang nagsisilbing maayos na fallback ang lokal na opsyon.

Kinukumpleto nito ang takbo ng deployment: pinalawak ng Aralin 16 ang mga agent hanggang Microsoft Foundry, at pinaliit naman ng araling ito ang mga ito upang tumakbo sa iisang workstation. Tatalakayin sa susunod na aralin ang pagpapanatiling ligtas ng mga na-deploy na agent.

## Karagdagang Sanggunian

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasyon ng Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasyon ng Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasyon ng pagtawag ng function ng Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vector database</a>

## Nakaraang Aralin

[Pag-deploy ng mga Nasusukat na Agent](../16-deploying-scalable-agents/README.md)

## Susunod na Aralin

[Pag-secure ng mga AI Agent](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->