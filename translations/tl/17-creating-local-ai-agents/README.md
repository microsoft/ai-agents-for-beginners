# Paglikha ng mga Lokal na AI Agent Gamit ang Microsoft Foundry Local at Qwen

![Paglikha ng mga Lokal na AI Agent](../../../translated_images/tl/lesson-17-thumbnail.f86434c595a408fc.webp)

Pinalawak ng nakaraang aralin ang mga agent *pataas* papunta sa cloud. Ibabalik naman ng araling ito ang mga ito *pababa* sa iisang makina. Sa pagtatapos nito, magkakaroon ka ng gumaganang engineering assistant na nakakapangatuwiran, tumatawag ng mga tool, nagbabasa ng iyong mga file, at naghahanap sa iyong dokumentasyon — **nang walang kahit isang inference call sa cloud.**

Bakit mo gugustuhin iyon? Narito ang tatlong dahilang palaging lumilitaw sa aktuwal na gawaing pang-engineering:

- **Pagkapribado.** Hindi kailanman umaalis sa makina ang code at mga dokumento. Walang prompt, snippet, o datos ng customer na tumatawid sa hangganan ng network.
- **Gastos.** Walang bayad kada token ang lokal na inference. Maaari kang mag-eksperimento buong araw, kuryente lang ang binabayaran.
- **Walang internet.** Nasa eroplano ka man, nasa ligtas na pasilidad, o may pagkawala ng serbisyo, gagana pa rin ang agent.

Ang kapalit nito ay ang pagpapalit mo sa isang frontier cloud model para sa isang **Maliit na Language Model (SLM)** na tumatakbo sa iyong CPU, GPU, o NPU. Tungkol ang araling ito sa pagbuo ng mga agent na *mahusay* sa loob ng limitasyong iyon sa halip na magkunwaring wala ito.

## Panimula

Tatalakayin sa araling ito ang:

- **Maliliit na Language Model (SLM)** — kung ano ang mga ito, saan sila mahusay, at saan sila hindi.
- **Microsoft Foundry Local** — isang runtime na nagda-download at naghahain ng mga model sa device sa pamamagitan ng **API na tugma sa OpenAI**.
- **Mga Qwen model para sa pagtawag ng function** — mga SLM na maaasahang bumubuo ng mga tool call, na siyang nagpapahintulot na maging posible ang mga lokal na *agent* (at hindi lang lokal na chat) .
- **Mga lokal na tool, lokal na RAG, at lokal na MCP** — pagbibigay ng kakayahan sa agent nang hindi gumagamit ng cloud.
- **Mga hybrid na pattern** — kung kailan dapat manatiling lokal at kung kailan dapat gumamit ng cloud.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Ipaliwanag ang mga kapalit sa paggamit ng SLM at pumili ng angkop na gamit para sa mga lokal na agent.
- Magpatakbo ng Qwen model nang lokal gamit ang Foundry Local at kumonekta rito sa pamamagitan ng endpoint na tugma sa OpenAI.
- Bumuo ng agent na tumatawag ng mga tool at ganap na tumatakbo sa iyong workstation.
- Magdagdag ng lokal na RAG sa sarili mong mga dokumento gamit ang lokal na vector database (Chroma).
- Ikonekta ang agent sa lokal na MCP server at mangatwiran tungkol sa mga hybrid na disenyong lokal at/cloud.

## Mga Kinakailangan

Ipinapalagay sa araling ito na natapos mo na ang mga naunang aralin at komportable ka sa:

- [Paggamit ng Tool](../04-tool-use/README.md) (Aralin 4) at [Agentic RAG](../05-agentic-rag/README.md) (Aralin 5).
- [Mga Agentic Protocol / MCP](../11-agentic-protocols/README.md) (Aralin 11).
- ang [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Aralin 14).

Kakailanganin mo rin ang:

- Isang workstation para sa developer. **Makatotohanang minimum ang 8 GB RAM**; Sapat na ang 16 GB o higit pa. Makakatulong ang GPU o NPU pero hindi ito kailangan.
- **Microsoft Foundry Local** na naka-install (tingnan ang seksyon ng pag-setup sa ibaba).
- Python 3.12+ at ang mga package sa repository [`requirements.txt`](../../../requirements.txt), pati `foundry-local-sdk` (2.x), `openai`, at `chromadb` para sa araling ito.

## Maliliit na Language Model: Ang Tamang Kagamitan para sa Lokal na Gawain

May daan-daang bilyong parameter ang isang frontier cloud model at sinusuportahan ito ng data center. Kaunti lang na bilyong parameter ang taglay ng SLM at kailangan itong magkasya sa RAM ng laptop mo. Dahil sa pagkakaibang ito, malinaw ang mga dapat asahan.

**Mahusay ang mga SLM sa:**

- Mga nakabalangkas at limitadong gawain — pag-uuri, pagkuha ng impormasyon, at pagbubuod ng isang kilalang dokumento.
- **Pagtawag ng tool** — pagpapasya kung aling function ang tatawagin at kung anong mga argumento ang gagamitin.
- Mabilis, mura, at pribadong pag-eeksperimento gamit ang sarili mong datos.

**Mas mahina ang mga SLM sa:**

- Bukas na pangangatwiran na may maraming hakbang sa malawak na konteksto.
- Malawak na kaalaman sa mundo (mas kaunti ang nakita nila at mas marami ang nakakalimutan nila).

Kaya ito ang pinakamahusay na estratehiya para sa mga lokal na agent: **ipagawa sa SLM ang pag-oorganisa at ipagawa sa mga tool ang mabibigat na gawain.** Hindi kailangang *malaman* ng model ang codebase mo — kailangan nitong malaman kung kailan tatawag sa `read_file` at `search_docs`. Direktang naaayon ito sa mga kalakasan ng SLM.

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

**Ang Microsoft Foundry Local** ay isang magaang runtime na nagda-download, namamahala, at naghahain ng mga model nang ganap sa iyong makina. Ang pinakamahalagang feature nito para sa atin ay ang pagbibigay nito ng **HTTP endpoint na tugma sa OpenAI** — ibig sabihin, gumagana rito ang OpenAI SDK at ang OpenAI client ng Microsoft Agent Framework sa pamamagitan lang ng pagpapalit sa `base_url`. Direktang magagamit ang lahat ng natutuhan mo tungkol sa pagbuo ng mga agent; endpoint lang ang inililipat mula sa cloud papunta sa `localhost`.

Awtomatiko ring pinipili ng Foundry Local ang pinakamahusay na build ng model para sa hardware mo — CPU build, CUDA/GPU build, o NPU build — kaya hindi mo kailangang isa-isang i-optimize ang bawat makina.

### Pag-setup

I-install ang Foundry Local (tingnan ang [dokumentasyon](https://learn.microsoft.com/azure/foundry-local/get-started) para sa OS mo), pagkatapos ay tiyaking gumagana ito:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kapag tumatakbo na ang serbisyo, mayroon ka nang lokal na endpoint na tugma sa OpenAI (karaniwan ay `http://localhost:PORT/v1`). Ginagamit ng notebook ang `foundry-local-sdk` para i-download at i-load ang model at simulan ang endpoint mismo, pagkatapos ay kinukuha nito ang URL mula sa SDK, kaya hindi mo kailangang magtakda nang direkta ng port.

## Pagtawag ng Function sa Qwen: Bakit Ito Mahalaga

Matatawag lang na agent ang isang agent kung kaya nitong tumawag ng mga tool. Nakakapag-chat ang maraming SLM pero hindi maaasahan o mali ang pagkakabuo ng mga tool call na inilalabas ng mga ito. **Ang mga model ng** Qwen ay sinanay para sa pagtawag ng function at tuluy-tuloy na naglalabas ng mga tool-call structure na maayos ang pagkakabuo — ito mismo ang nagpapabago sa lokal na chat model upang maging lokal na *agent*.

Karaniwang tool-calling loop ang daloy na alam mo na, tumatakbo lang ito sa device:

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

Dito nagiging kapaki-pakinabang ang mga lokal na agent: sa paghahanap sa dokumentasyon. Sa halip na umasa na kabisado ng SLM ang dokumentasyon ng framework mo, i-embed ang dokumentasyong iyon sa isang **lokal na vector database** at hayaang kunin ng agent ang mga kaugnay na bahagi kapag kailangan.

Gumagamit tayo ng **Chroma**, isang naka-embed na vector store na tumatakbo sa loob ng proseso at hindi nangangailangan ng server na pamahalaan. Ganap na lokal ang pipeline: lokal na embedding model → lokal na vector → lokal na pagkuha ng impormasyon → lokal na SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ito rin ang Agentic RAG pattern mula sa Aralin 5 — nagbago lang na tumatakbo na sa iyong makina ang bawat bahagi.

## Mga Lokal na MCP Server

[Ang MCP](../11-agentic-protocols/README.md) ay isang transport protocol, hindi isang cloud service. Maaaring tumakbo ang MCP server bilang lokal na proseso sa `stdio`, at maglantad ng mga tool sa iyong agent gamit ang karaniwang protocol. Nagbibigay-daan ito sa muling paggamit ng lumalaking ecosystem ng mga MCP server — pag-access sa file system, mga operasyon sa git, mga query sa database — nang ganap na offline.

Iba ang seguridad nito kumpara sa cloud, pero hindi ibig sabihin na wala itong panganib: tumatakbo pa rin ang lokal na MCP server gamit ang mga pahintulot ng user mo, kaya limitahan kung ano ang maaari nitong galawin (isang direktoryo ng proyekto, hindi ang buong home folder mo) at ituring ang mga output nito bilang mga input na kailangang beripikahin.

## Mga Hybrid na Pattern sa Cloud at Lokal

Hindi nangangahulugang lokal lang ang local-first. Niruruta ng mga mature na system ang mga gawain batay sa pagiging sensitibo at hirap ng mga ito:

| Sitwasyon | Saan ito tumatakbo |
| --- | --- |
| Sensitibong code / datos, o offline | **Lokal na SLM** |
| Simple at limitadong gawain | **Lokal na SLM** (mura, mabilis) |
| Mahirap na pangangatwirang may maraming hakbang sa di-sensitibong datos | **Cloud model** |
| Lahat ng gawain, kapag may pagkawala ng serbisyo | **Lokal na SLM** (maayos na paghina ng kakayahan) |

Katulad ito ng **pag-routing ng model** na ideya mula sa Aralin 16 — maliban na isa na sa mga “model” ang sarili mong makina. Babalik sa lokal ang isang matatag na disenyo kapag hindi available ang cloud, kaya bababa ang kalidad ng agent sa halip na tuluyang pumalya.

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

## Praktikal na Gawain: Lokal na Engineering Assistant

Buksan ang [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) at gawin ang mga hakbang dito. Bubuo ka ng **lokal na engineering assistant** na ganap na tumatakbo sa workstation mo at kayang:

1. **Tumawag ng mga tool** — gamit ang pagtawag ng function sa Qwen sa pamamagitan ng Foundry Local.
2. **Magsagawa ng mga lokal na operasyon sa file** — maglista at magbasa ng mga file sa isang direktoryo ng proyekto.
3. **Magsuri ng code** — mag-ulat ng mga pangunahing sukatan tungkol sa isang source file.
4. **Maghanap sa dokumentasyon** — lokal na RAG sa isang docs folder gamit ang Chroma.
5. **Gumamit ng MCP** — kumonekta sa lokal na MCP server (na maayos na lalaktawan kung walang naka-configure).

Walang gagamiting cloud inference sa anumang bahagi.

### Gabay sa mga Hakbang

Kumokonekta ang assistant sa Foundry Local sa pamamagitan ng endpoint na tugma sa OpenAI, kaya halos kapareho ng code para sa agent ang ginagamit sa mga aralin tungkol sa cloud — client lang ang nagbabago:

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

Karaniwang mga Python function ang mga tool, at nililimitahan ang mga ito sa isang direktoryo ng proyekto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pansinin ang pagsusuri sa sandbox — kahit lokal, mapanganib ang tool na nagbabasa ng anumang path. Nililimitahan ng notebook ang bawat tool sa iisang root ng proyekto.

## Pagsusuri ng Kaalaman

Subukan ang iyong pagkaunawa bago magpatuloy sa takdang-aralin.

**1. Magbigay ng dalawang tiyak na dahilan para magpatakbo ng agent nang lokal sa halip na sa cloud.**

<details>
<summary>Sagot</summary>

Alinman sa dalawa sa mga sumusunod: **pagkapribado** (hindi umaalis sa makina ang code at datos), **gastos** (walang bayad sa inference kada token), at **kakayahang gumana offline** (gumagana nang walang network — sa eroplano, sa ligtas na pasilidad, o kapag may pagkawala ng serbisyo). Karaniwang dahilan din ng usapin sa pagkapribado ang mga kinakailangan sa/pagsunod sa regulasyon na nagbabawal sa pagpapadala ng datos palabas ng device.
</details>

**2. Ano ang inirerekomendang paghahati ng gawain sa pagitan ng SLM at mga tool nito sa isang lokal na agent, at bakit?**

<details>
<summary>Sagot</summary>

Hayaang **mag-organisa** (ang SLM — magpasya kung aling tool ang tatawagin at kung anong mga argumento ang gagamitin) at hayaang **gawin ng mga tool ang mabibigat na gawain** (tulad ng pagbabasa ng mga file, pagkuha ng dokumentasyon, at pagkalkula ng mga resulta). Mahusay ang mga SLM sa mga limitadong pagpapasya gaya ng pagpili ng tool, pero mas mahina sila sa malawak na kaalaman at pangangatwirang may maraming hakbang; kaya ang pag-asa sa mga tool ay naaayon sa kanilang kalakasan.
</details>

**3. Ano ang nagpapahintulot na muling magamit ang code para sa cloud agent sa Foundry Local?**

<details>
<summary>Sagot</summary>

Nagbibigay ang Foundry Local ng **HTTP endpoint na tugma sa OpenAI**. Gumagana rito ang OpenAI SDK at ang OpenAI client ng Agent Framework sa pamamagitan lamang ng pagpapalit sa `base_url` (at paggamit ng lokal na placeholder API key). Hindi nagbabago ang iba pang bahagi ng code para sa agent.
</details>

**4. Bakit partikular na Qwen model na tumatawag ng function ang ginagamit natin sa halip na kahit anong SLM?**

<details>
<summary>Sagot</summary>

Dahil kailangang makagawa ang isang agent ng maaasahan at maayos ang pagkakabuo na **mga tool call**. Nakakapag-chat ang maraming SLM pero mali o pabagu-bago ang pagkakabuo ng mga tool-call structure na inilalabas ng mga ito. Sinasanay ang mga Qwen model para sa pagtawag ng function at tuluy-tuloy silang nakakagawa ng mga tool call; ito ang nagpapabago sa lokal na chat model upang maging gumaganang lokal na agent.
</details>

**5. Sa lokal na RAG pipeline, aling mga bahagi ang tumatakbo sa makina?**

<details>
<summary>Sagot</summary>

Lahat ng bahagi: ang embedding model, ang vector database (Chroma, sa disk), ang hakbang ng pagkuha ng impormasyon, at ang SLM. Lokal na ini-embed ang mga dokumento, lokal na iniimbak, lokal na kinukuha, at lokal na model ang nangangatwiran tungkol sa mga ito — walang bahaging gumagamit ng cloud.
</details>

**6. Tumatakbo sa makina mo ang isang lokal na MCP server. Nangangahulugan ba iyon na awtomatiko itong ligtas? Anong pag-iingat ang dapat mo pa ring gawin?**

<details>
<summary>Sagot</summary>

Hindi. Tumatakbo ang lokal na MCP server gamit ang mga pahintulot ng user mo, kaya maaari nitong galawin ang anumang kaya mong galawin. Limitahan ito sa mga kailangan lang nito (halimbawa, isang direktoryo ng proyekto sa halip na ang buong home folder mo) at ituring ang mga output nito bilang mga input na kailangang beripikahin bago isagawa ang anumang pagkilos.
</details>

**7. Ilarawan ang makatuwirang tuntunin sa hybrid routing na gumagamit ng lokal na model.**

<details>
<summary>Sagot</summary>

I-route sa lokal na SLM ang mga sensitibo o offline na kahilingan; i-route sa lokal na SLM ang mga simple at limitadong gawain para sa bilis at pagtitipid; i-route sa cloud model ang mahirap na pangangatwirang may maraming hakbang sa di-sensitibong datos; at bumalik sa lokal na SLM kung hindi available ang cloud para maayos na humina ang kakayahan ng agent sa halip na pumalya. Ito ang pag-routing ng model (Aralin 16) kung saan isa sa mga model ang lokal na makina.
</details>

**8. Ano ang makatotohanang minimum na RAM para patakbuhin ang lokal na agent sa araling ito, at ano ang pakinabang ng mas malaking RAM?**

<details>
<summary>Sagot</summary>

Humigit-kumulang **8 GB** ang makatotohanang minimum; sapat na ang 16 GB o higit pa. Nagbibigay-daan ang mas malaking RAM na magpatakbo ng mas malalaki at mas mahusay na mga model at magpanatili ng mas maraming konteksto sa memorya. Pinabibilis ng GPU o NPU ang inference pero hindi ito kailangan — pipili ang Foundry Local ng CPU build kapag walang available na accelerator.
</details>

## Takdang-Aralin

Palawakin ang lokal na engineering assistant upang maging **lokal na tagasuri ng dokumentasyon** para sa isang maliit na proyektong pipiliin mo (maaari kang gumamit ng isa sa mga folder ng aralin sa repo na ito kung gusto mo).

Dapat kasama sa isusumite mo ang:

1. **Pag-index ng aktuwal na docs/code folder** sa Chroma (na may hindi bababa sa limang file).
2. **Magdagdag ng `find_todos` tool** na nagsi-scan sa proyekto para sa `TODO`/`FIXME` mga komento at ibinabalik ang mga ito kasama ang pangalan ng file at numero ng linya — habang pinananatili ang parehong pagsusuri sa sandbox gaya ng `read_file`.
3. **Magtanong sa ahente ng tatlong tanong** na nangangailangan dito na pagsamahin ang mga tool: isang purong tanong sa RAG, isang nangangailangan ng pagbasa sa isang partikular na file, at isang nangangailangan ng paghahanap sa mga TODO.
4. **Sukatin ito**: Orasan ang bawat isa sa tatlong sagot at itala ang mga ito sa isang markdown cell. Magkomento kung katanggap-tanggap ang latency para sa nilalayong workflow mo.

Pagkatapos, sumulat ng maikling talata tungkol sa **kung ano ang ililipat mo sa cloud at kung ano ang pananatilihin mong lokal** para sa reviewer na ito, at kung bakit. Tinataya kung tama ang pagkakakabit ng mga lokal na bahagi at kung maayos ang hybrid reasoning mo — hindi ang kalidad ng modelo.

## Buod

Sa araling ito, bumuo ka ng ahenteng ganap na tumatakbo sa sarili mong makina:

- **Ang mga SLM** ay ipinagpapalit ang lawak ng kaalaman para sa privacy, mas mababang gastos, at offline na operasyon — at mahusay ang mga ito kapag **nag-o-orchestrate ng mga tool** sa halip na taglayin mismo ang lahat ng kaalaman.
- **Foundry Local** naghahatid ng mga modelo sa device sa pamamagitan ng isang **endpoint na tugma sa OpenAI**, kaya maililipat ang code ng cloud agent mo sa pamamagitan ng isang linyang pagbabago.
- **Ang mga modelong Qwen na may function calling** ay nagbibigay-daan sa maaasahang pagtawag ng mga lokal na tool — at dahil dito, nagiging posible ang mga lokal na *ahente* —.
- **Ang lokal na RAG** (Chroma) at **lokal na MCP** ay nagbibigay sa ahente ng kakayahan nang hindi umaalis sa makina.
- **Nagbibigay-daan ang mga hybrid na pattern** sa pag-route batay sa pagiging sensitibo at antas ng hirap, kung saan nagsisilbing maayos na fallback ang lokal na opsyon.

Dito nagtatapos ang serye ng mga aralin tungkol sa deployment: pinalawak ng Aralin 16 ang mga ahente hanggang sa Microsoft Foundry, at pinaliit naman ng araling ito ang mga ito para magkasya sa iisang workstation. Tatalakayin sa susunod na aralin ang pagpapanatiling ligtas ng mga naka-deploy na ahente.

## Mga Karagdagang Sanggunian

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasyon ng Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasyon ng Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasyon ng Qwen para sa function calling</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vector database</a>

## Nakaraang Aralin

[Pag-deploy ng mga Nasusukat na Ahente](../16-deploying-scalable-agents/README.md)

## Susunod na Aralin

[Pag-secure ng mga AI Agent](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->