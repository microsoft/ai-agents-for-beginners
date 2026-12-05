# Kuunda Maajenti wa AI wa Ndani Kutumia Microsoft Foundry Local na Qwen

![Kuunda Maajenti wa AI wa Ndani](../../../translated_images/sw/lesson-17-thumbnail.f86434c595a408fc.webp)

Somo lililopita liliweza kuongeza maajenti *juu* katika wingu. Hili linaweka maajenti *chini* kwenye mashine moja. Mwishoni utakuwa na msaidizi wa uhandisi anayeweza kufikiria, kuitisha zana, kusoma faili zako, na kutafuta nyaraka zako — **bila kuita chochote cha matumizi ya wingu.**

Kwa nini ungependa hilo? Sababu tatu zinazoibuka mara kwa mara katika kazi halisi ya uhandisi:

- **Faragha.** Msimbo na nyaraka hazitoki kamwe kwenye mashine. Hakuna maelekezo, kipande kidogo, au data ya mteja kinachovuka hifadhi ya mtandao.
- **Gharama.** Mafanikio ya ndani hayana bili kwa kila alama. Unaweza kufanya marekebisho siku nzima kwa gharama ya umeme.
- **Bila Mtandao.** Ndani ya ndege, katika sehemu salama, au wakati wa kukatika huduma, maajenti bado yanafanya kazi.

Jambo la kubeba ni kuwa unabadili modeli bora ya wingu kwa **Modeli Ndogo ya Lugha (SLM)** inayotumia CPU, GPU, au NPU yako. Somo hili ni kuhusu kujenga maajenti walio *wazuri* ndani ya kikomo hicho badala ya kup pretending kwamba kikomo hakipo.

## Utangulizi

Somo hili litajumuisha:

- **Modeli Ndogo za Lugha (SLMs)** — ni nini, wanapopendelewa, na wanaposhindwa.
- **Microsoft Foundry Local** — jukwaa linalopakua na kuendesha modeli kwenye kifaa kupitia **API inayoungwa mkono na OpenAI**.
- **Modeli za kuitisha kazi za Qwen** — SLMs zinazotoa kwa uhakika mwito wa zana, na ndio kinachowezesha *maajenti wa ndani* (si chat tu wa ndani).
- **Zana za ndani, RAG ya ndani, na MCP ya ndani** — kutoa uwezo wa maajenti bila wingu.
- **Mifumo mchanganyiko** — lini kuweka vitu ndani na lini kufikia wingu.

## Malengo ya Kujifunza

Baada ya kumaliza somo hili, utajua jinsi ya:

- Eleza faida na hasara za SLMs na chagua matukio yanayofaa ya matumizi ya maajenti wa ndani.
- Hudumia modeli ya Qwen ndani kwa Foundry Local na ungana nayo kupitia mtandao unaoendana na OpenAI.
- Jenga maajenti wa kuitisha zana anayefanya kazi kabisa kwenye kompyuta yako.
- Ongeza RAG ya ndani juu ya nyaraka zako binafsi kwa kutumia hifadhidata ya vekta ya ndani (Chroma).
- Unganisha maajenti na seva ya MCP ya ndani na fikiri kuhusu miundo ya mchanganyiko ya ndani/wingu.

## Mahitaji ya awali

Somo hili linadhani umefanya masomo ya awali na uko mzuri na:

- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [Agentic RAG](../05-agentic-rag/README.md) (Somo la 5).
- [Itifaki za Agentic / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- [Mfumo wa Agent wa Microsoft](../14-microsoft-agent-framework/README.md) (Somo la 14).

Pia utahitaji:

- Kituo cha wafanyabiashara. **8 GB RAM ni kiwango cha chini cha kweli**; 16 GB+ ni starehe. GPU au NPU husaidia lakini si lazima.
- **Microsoft Foundry Local** imewekwa (angalia sehemu ya usanidi hapa chini).
- Python 3.12+ na vifurushi vilivyoko kwenye hifadhidata [`requirements.txt`](../../../requirements.txt), pamoja na `foundry-local-sdk` (2.x), `openai`, na `chromadb` kwa somo hili.

## Modeli Ndogo za Lugha: Zana Sahihi kwa Kazi za Ndani

Modeli bora ya wingu ina mabilioni ya vigezo na kituo cha data nyuma yake. SLM ina mabilioni machache ya vigezo na lazima iendane na RAM ya kompyuta yako ya mkononi. Tofauti hiyo inaweka matarajio wazi.

**SLMs ni nzuri kwa:**

- Miradi iliyo na muundo na mipaka — upangaji, uchukaji, muhtasari wa hati inayojulikana.
- **Kuitisha zana** — kuamua ni kazi gani kuitishwa na na vigezo gani.
- Marudio ya haraka, nafuu, na ya faragha juu ya data yako mwenyewe.

**SLMs ni dhaifu kwa:**

- Ufafanuzi wa masuala yasiyo na mwisho, msururu wa hatua nyingi katika muktadha mkubwa.
- Maarifa mapana ya dunia (wameona kidogo, na hukumbuka kidogo).

Mkakati wa kushinda kwa maajenti wa ndani ni: **acha SLM iangalie mchakato, na zana ziite mzigo mkubwa.** Modeli haina haja ya *kujua* msimbo wako — inahitaji kujua lini kuitisha `read_file` na `search_docs`. Hii inaendana moja kwa moja na nguvu za SLM.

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

**Microsoft Foundry Local** ni runtime nyepesi inayopakua, kusimamia, na kuhudumia modeli kabisa kwenye mashine yako. Sifa muhimu kwetu ni kwamba inaonyesha **kiolesura cha HTTP kinachoendana na OpenAI** — maana yake SDK ya OpenAI na mteja wa Microsoft Agent Framework wa OpenAI hufanya kazi nayo kwa kubadilisha tu `base_url`. Kila kitu ulichochunguza kuhusu kujenga maajenti kinahamia moja kwa moja; tofauti ni kiolesura kinachohamishwa kutoka wingu kwenda `localhost`.

Foundry Local pia huchagua jengo bora zaidi la modeli kwa vifaa vyako moja kwa moja — jengo la CPU, jengo la CUDA/GPU, au jengo la NPU — hivyo hauhitaji kuboresha kwa mkono kila mashine.

### Usanidi

Sakinisha Foundry Local (angalia [nakala](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) kwa OS yako), kisha thibitisha inafanya kazi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Mara huduma inapoanzishwa utakuwa na kiolesura cha ndani kinachoendana na OpenAI (kawaida `http://localhost:PORT/v1`). Daftari hutumia `foundry-local-sdk` kupakua na kupakia modeli na kuanzisha kiolesura, kisha husoma URL kutoka SDK, hivyo hauhitaji kuweka nambari ya bandari wazi.

## Kuitisha Kazi kwa Qwen: Kwa Nini Ni Muhimu

Mwakilishi ni wakilishi tu ikiwa anaweza kuitisha zana. SLM nyingi zinaweza kuzungumza lakini hutunga miito ya zana isiyo sahihi au isiyo simama. Modeli za **Qwen** zimefundishwa kuitisha kazi na zimetengeneza muundo wa miito ya zana yenye usahihi mara kwa mara — na ndiyo kinachofanya modeli ya mazungumzo ya ndani kuwa *mwakilishi wa ndani*.

Mtiririko ni mzunguko wa kawaida wa kuitisha zana unaojulikana, ukifanya kazi ndani ya kifaa:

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

## RAG ya Ndani

Utafutaji wa nyaraka ndio sehemu maajenti wa ndani hukusanya thamani yao. Badala ya kutegemea SLM kuzirai hati za mfumo wako, unaweka hati hizo ndani ya **hifadhidata ya vekta ya ndani** na ukamruhusu maajenti kurejea vipande vinavyohitajika kwa mahitaji.

Tunatumia **Chroma**, hifadhi ya vekta iliyojumuishwa inayotumika ndani ya mchakato bila seva ya kusimamia. Mkutano ni wa ndani kabisa: modeli ya kuingiza ndani → vekta za ndani → upatikanaji wa ndani → SLM ya ndani.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Hii ni mfano wa Agentic RAG kutoka Somo la 5 — mabadiliko pekee ni kwamba kila sehemu inakimbia kwenye mashine yako.

## Seva za MCP za Ndani

[MCP](../11-agentic-protocols/README.md) ni njia ya usafirishaji, si huduma ya wingu. Seva ya MCP inaweza kuendeshwa kama mchakato wa ndani kwenye `stdio`, ikitoa zana kwa maajenti wako kupitia itifaki ya kawaida. Hii inakuwezesha kutumia upya ekosistimu inayokua ya seva za MCP — ufikiaji wa faili, shughuli za git, maswali ya hifadhidata — zote bila mtandao.

Hali ya usalama ni tofauti na wingu, lakini si haina: seva ya MCP ya ndani bado inaendesha kwa ruhusa za mtumiaji wako, kwa hiyo pima ni nini inaweza kugusa (direktori ya mradi, si folda yako yote ya nyumbani) na tumia matokeo yake kama ingizo la kuthibitisha.

## Mifumo Mchanganyiko wa Wingu-na-Ndani

Kwanza ndani si lazima maana yake ni ndani tu. Mifumo iliyokomaa hutoa njia kulingana na ugumu na usiri:

| Hali | Huko inafanyika |
| --- | --- |
| Msimbo/data wa siri, au bila mtandao | **SLM ya ndani** |
| Kazi rahisi, iliyo na mipaka | **SLM ya ndani** (nafuu, haraka) |
| Ufafanuzi mgumu wa hatua nyingi juu ya data isiyo ya siri | **Modeli ya wingu** |
| Kila kitu, wakati wa kukatika huduma | **SLM ya ndani** (upungufu mzuri) |

Hii inafanana na wazo la **kupangilia modeli** kutoka Somo la 16 — isipokuwa moja ya "modeli" ni mashine yako mwenyewe. Muundo imara hurudi kwenye ndani wakati wingu haupatikani, hivyo maajenti hupungua ubora badala ya kushindwa kabisa.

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

## Maabara ya Vitendo: Msaidizi wa Uhandisi wa Ndani

Fungua [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) na fanya kazi nayo. Utajenga **msaidizi wa uhandisi wa ndani** anayeendesha kabisa kwenye kompyuta yako na anaweza:

1. **Kuitisha zana** — kupitia kuitisha kazi ya Qwen kupitia Foundry Local.
2. **Kufanya kazi za faili za ndani** — orodhesha na soma faili katika directory ya mradi.
3. **Chambua msimbo** — ripoti takwimu za msingi juu ya faili la chanzo.
4. **Tafuta nyaraka** — RAG ya ndani juu ya folda ya nyaraka pamoja na Chroma.
5. **Tumia MCP** — ungana na seva ya MCP ya ndani (kwa kuruka kwa hifadhi kama hakuna akaunti imewekwa).

Hakuna matokeo ya wingu yanayotumika mahali popote.

### Maelekezo ya Hatua kwa Hatua

Msaidizi anakutana na Foundry Local kupitia kiolesura kinachoendana na OpenAI, hivyo msimbo wa maajenti unaonekana karibu sawa na masomo ya wingu — tofauti ni mteja tu:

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

Zana ni kazi za kawaida za Python zenye mipaka kwenye folda ya mradi:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Kumbuka ukaguzi wa sandbox — hata ndani, zana inayosoma njia yoyote ni hatari. Daftari linahifadhi kila zana ndani ya mizizi ya mradi mmoja.

## Ukaguzi wa Maarifa

Jaribu ufahamu wako kabla ya kuingia kwenye kazi.

**1. Toa sababu mbili halisi za kuendesha wakala ndani badala ya wingu.**

<details>
<summary>Jibu</summary>

Mbali yoyote kati ya: **faragha** (msimbo na data hazitoki kamwe kwenye mashine), **gharama** (hakuna bili kwa kila alama), na **uwezo wa kufanya kazi bila mtandao** (inafanya kazi bila mtandao — ndani ya ndege, sehemu salama, au wakati wa kukatika huduma). Vizuizi vya sheria/vya utimilifu vinavyozuia kutuma data nje ya kifaa ni sababu ya kawaida kwa faragha.
</details>

**2. Je, mgawanyiko uliopendekezwa wa kazi kati ya SLM na zana zake katika wakala wa ndani ni upi, na kwa nini?**

<details>
<summary>Jibu</summary>

Acha SLM **iandae mkakati** (amua ni zana gani kuita na na vigezo gani) na acha **zana zitende kazi nzito** (kusoma faili, kupata nyaraka, kuhesabu matokeo). SLM ni imara katika maamuzi yaliyo na mipaka kama kuchagua zana lakini dhaifu katika maarifa mapana na ufahamu wa hatua nyingi, hivyo kutegemea zana ni rahisi kwao.
</details>

**3. Nini kinachowezesha kutumia upya msimbo wa wakala wa wingu kwa Foundry Local?**

<details>
<summary>Jibu</summary>

Foundry Local inaonyesha **kiolesura cha HTTP kinachoendana na OpenAI**. SDK ya OpenAI na mteja wa Agent Framework wa OpenAI hufanya kazi nayo kwa kubadilisha tu `base_url` (na kutumia funguo ya API ya ndani). Kile kingine kuhusu msimbo wa wakala kinabaki sawa.
</details>

**4. Kwa nini tuna tumia hasa modeli ya kuitisha kazi ya Qwen badala ya SLM yoyote?**

<details>
<summary>Jibu</summary>

Kwa sababu wakala lazima achapishe **miito ya zana** yenye uhakika na iliyo sawa. SLM nyingi zinaweza kuzungumza lakini kutoa miundo isiyo sahihi au isiyo thabiti ya miito ya zana. Modeli za Qwen zimefundishwa kuitisha kazi na kutoa miito ya zana iliyopangwa, na hilo ndilo linayofanya modeli ya mazungumzo ya ndani kuwa wakala wa ndani anayeweza kufanya kazi.
</details>

**5. Katika mchakato wa RAG ya ndani, ni vipengele gani vinavyotumia mashine?**

<details>
<summary>Jibu</summary>

Vyote: modeli ya kuingiza ndani, hifadhidata ya vekta (Chroma, disk), hatua ya upatikanaji, na SLM. Nyaraka zimeingizwa ndani, kuhifadhiwa ndani, kupatikana ndani, na kufikiriwa na modeli ya ndani — hakuna sehemu inayogusa wingu.
</details>

**6. Seva ya MCP ya ndani inaendesha kwenye mashine yako. Je, hiyo inafanya kuwa salama moja kwa moja? Ni tahadhari gani bado unapaswa kuchukua?**

<details>
<summary>Jibu</summary>

Hapana. Seva ya MCP ya ndani inaendesha kwa ruhusa za mtumiaji wako, hivyo inaweza kugusa chochote unachoweza. Itenganishe na kile kinachohitajika (kwa mfano, folda moja ya mradi badala ya folda yako yote ya nyumbani) na tumia matokeo yake kama ingizo la kuthibitisha kabla ya kuyatumia.
</details>

**7. Eleza kanuni ya kupangilia mchanganyiko yenye mantiki inayojumuisha modeli ya ndani.**

<details>
<summary>Jibu</summary>

Panga maombi yasiyo ya siri au yasiyo ya mtandao kwenda kwa SLM ya ndani; panga kazi rahisi zilizo na mipaka kwenda SLM ya ndani kwa kasi na gharama; panga mafanikio magumu ya mizunguko mingi juu ya data isiyo ya siri kwenda modeli ya wingu; na rudi kwa SLM ya ndani wakati wingu haupatikani ili wakala apunguze ubora kwa hila badala ya kushindwa kabisa. Hii ni upangaji wa modeli (Somo la 16) na mashine ya ndani kama mojawapo ya modeli.
</details>

**8. Ni kiasi gani cha chini cha RAM kinachoweza kukubalika kwa kuendesha wakala wa ndani katika somo hili, na RAM zaidi inakupatia nini?**

<details>
<summary>Jibu</summary>

Takriban **8 GB** ni kiwango cha chini cha halisi; 16 GB+ ni starehe. RAM zaidi inakuwezesha kuendesha modeli kubwa na zenye uwezo zaidi na kuhifadhi muktadha zaidi akilini. GPU au NPU huongeza kasi ya ufafanuzi lakini si muhimu — Foundry Local huchagua jengo la CPU wakati hakuna kiimarishaji kinapatikana.
</details>

## Kazi ya Nyuma

Panua msaidizi wa uhandisi wa ndani kuwa **mtathmini wa nyaraka wa ndani** kwa mradi mdogo wa chaguo lako (tumia moja ya folda za somo za hifadhidata hii kama unataka).

Uwasilishaji wako unapaswa:

1. **Weka faharasa ya folda halisi ya nyaraka/msimbo** katika Chroma (angalau faili tano).
2. **Ongeza chombo cha `find_todos`** kinachochambua mradi kwa maoni ya `TODO`/`FIXME` na kurudisha nazo pamoja na faili na nambari ya mstari — huku ukihifadhi ukaguzi sawa wa sandbox kama `read_file`.
3. **Muulize wakala maswali matatu** yanayomlazimisha kuunganisha zana: swali moja la RAG halisi, moja linalohitaji kusoma faili fulani, na moja linalohitaji kupata TODOs.
4. **Ipendae**: pima muda wa kila jibu kati ya tatu na uandika ni kwa seli ya markdown. Ongea kama ucheleweshaji ni wa kupokelewa kwa mtiririko wako wa kazi uliokusudiwa.

Kisha andika aya fupi juu ya **ungebeba nini kwenda wingu na ungebaki na nini ndani ya kompyuta yako** kwa mtathmini huyu, na kwanini. Utatathminiwa kama vipengele vya ndani vimeunganishwa vizuri na kama ufikiraji wako wa mseto ni thabiti — si ubora wa modeli.

## Muhtasari

Katika somo hili uliunda wakala anayefanya kazi kikamilifu kwenye mashine yako mwenyewe:

- **SLMs** hubadilisha upana kwa faragha, gharama, na uendeshaji wa mbali — na huchanua wakati wanapounda **zana** badala ya kubeba maarifa yote wenyewe.
- **Foundry Local** huhudumia modeli kwenye kifaa nyuma ya **mwangalizi wa OpenAI unaolingana**, hivyo msimbo wako wa wakala wa wingu unahamia kwa mabadiliko ya mstari mmoja.
- **Modeli za kuuita kazi za Qwen** hufanya simu za zana za ndani kuwa za kuaminika — na hivyo kuwezesha *wala wakala* wa ndani.
- **Local RAG** (Chroma) na **MCP ya ndani** hutoa uwezo kwa wakala bila kutoka kwenye mashine.
- **Mifumo mseto** hukuruhusu kupita njia kwa hisia na ugumu, ukiwa na ndani kama mbadala mzuri.

Hii inakamilisha mzunguko wa usambazaji: Somo la 16 liliinua wakala hadi Microsoft Foundry, na somo hili lilipunguza wakala hadi kwa workstation moja. Somo lijalo linaangazia jinsi ya kuweka wakala waliosambazwa salama.

## Vyanzo Zaidi

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Nyaraka za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Muktadha wa Wakala wa Microsoft</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Nyaraka za kuita kazi za Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Udhibiti wa Muktadha wa Modeli (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Hifadhidata ya vekta ya Chroma</a>

## Somo lililopita

[Kusambaza Wakala Wanaoweza Kupandishwa](../16-deploying-scalable-agents/README.md)

## Somo lijalo

[Kuweka Wakala wa AI Salama](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->