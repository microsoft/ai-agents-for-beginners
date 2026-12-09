# Kuunda Mawakala wa AI wa Ndani kwa Kutumia Microsoft Foundry Local na Qwen

![Kuunda Mawakala wa AI wa Ndani](../../../translated_images/sw/lesson-17-thumbnail.f86434c595a408fc.webp)

Somo lililotangulia lilipanua mawakala *kwenda juu* hadi kwenye wingu. Hili linawarudisha *chini* kwenye mashine moja. Kufikia mwisho utakuwa na msaidizi wa uhandisi anayefanya kazi, anayefikiri, anatumia zana, anasoma faili zako, na kutafuta kwenye nyaraka zako — **bila hata mwito mmoja wa uelekezaji wa hitimisho kwenye wingu.**

Kwa nini ungependa kufanya hivyo? Sababu tatu zinazojitokeza mara kwa mara katika kazi halisi za uhandisi:

- **Faragha.** Msimbo na nyaraka haziondoki kamwe kwenye mashine. Hakuna kidokezo, kipande cha msimbo, wala data ya mteja inayovuka mpaka wa mtandao.
- **Gharama.** Uelekezaji wa hitimisho wa ndani hauna bili ya kila tokeni. Unaweza kufanya marekebisho siku nzima kwa gharama ya umeme pekee.
- **Bila mtandao.** Ukiwa kwenye ndege, katika kituo salama, au wakati wa hitilafu, wakala bado anafanya kazi.

Jambo la kuzingatia ni kwamba unabadilisha modeli ya kisasa ya wingu na **Modeli Ndogo ya Lugha (SLM)** inayoendeshwa kwenye CPU, GPU, au NPU yako. Somo hili linahusu kujenga mawakala walio *bora* ndani ya kizuizi hicho, badala ya kujifanya kuwa kizuizi hicho hakipo.

## Utangulizi

Somo hili litajadili:

- **Modeli Ndogo za Lugha (SLM)** — ni nini, zina ubora katika maeneo gani, na hazina ubora katika maeneo gani.
- **Microsoft Foundry Local** — mfumo wa uendeshaji unaopakua na kutoa modeli kwenye kifaa kupitia **API inayoendana na OpenAI**.
- **Modeli za Qwen za kuita vitendaji** — SLM zinazozalisha miito ya zana kwa kutegemewa, jambo linalowezesha *mawakala* wa ndani (si mazungumzo ya ndani tu).
- **Zana za ndani, RAG ya ndani, na MCP ya ndani** — kumpa wakala uwezo bila kutumia wingu.
- **Miundo mseto** — wakati wa kuweka mambo ndani na wakati wa kutumia wingu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kueleza faida na hasara za SLM na kuchagua matumizi yanayofaa kwa wakala wa ndani.
- Kutoa modeli ya Qwen ndani kwa kutumia Foundry Local na kuunganishwa nayo kupitia sehemu ya mwisho inayoendana na OpenAI.
- Kuunda wakala anayetumia zana na anayeendeshwa kikamilifu kwenye kituo chako cha kazi.
- Kuongeza RAG ya ndani kwenye nyaraka zako kwa kutumia hifadhidata ya ndani ya vekta (Chroma).
- Kuunganisha wakala kwenye seva ya ndani ya MCP na kufikiria kuhusu miundo mseto ya ndani/wingu.

## Mahitaji ya Awali

Somo hili linadhania kuwa umekamilisha masomo yaliyotangulia na una ujuzi wa:

- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [RAG ya Kiwakala](../05-agentic-rag/README.md) (Somo la 5).
- [Itifaki za Kiwakala / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- [Mfumo wa Microsoft Agent](../14-microsoft-agent-framework/README.md) (Somo la 14).

Utahitaji pia:

- Kituo cha kazi cha msanidi programu. **RAM ya GB 8 ndiyo kiwango cha chini kinachowezekana**; GB 16 au zaidi inatosha vizuri. GPU au NPU husaidia lakini haihitajiki.
- **Microsoft Foundry Local** ikiwa imesakinishwa (tazama sehemu ya usanidi hapa chini).
- Python 3.12+ na vifurushi vilivyo kwenye hazina [`requirements.txt`](../../../requirements.txt), pamoja na `foundry-local-sdk` (2.x), `openai`, na `chromadb` kwa ajili ya somo hili.

## Modeli Ndogo za Lugha: Zana Sahihi kwa Kazi za Ndani

Modeli ya kisasa ya wingu ina mabilioni mengi ya vigezo na kituo cha data nyuma yake. SLM ina vigezo bilioni chache na lazima itoshee kwenye RAM ya kompyuta yako ya mkononi. Tofauti hiyo huweka matarajio wazi.

**SLM zinafaa kwa:**

- Kazi zilizopangwa na zenye mipaka — uainishaji, utoaji wa taarifa, ufupishaji wa hati inayojulikana.
- **Kuita zana** — kuamua kitendaji cha kuita na hoja za kutumia.
- Marekebisho ya haraka, nafuu na ya faragha kwenye data yako mwenyewe.

**SLM hazina nguvu sana katika:**

- Ufikiri usio na mipaka, wa hatua nyingi katika muktadha mkubwa.
- Maarifa mapana ya ulimwengu (zimeona machache zaidi, na husahau zaidi).

Kwa hiyo, mkakati bora kwa mawakala wa ndani ni: **acha SLM iratibu, na acha zana zifanye kazi nzito.** Modeli haihitaji *kujua* msingi wa msimbo wako — inahitaji kujua wakati wa kuita `read_file` na `search_docs`. Hilo linatumia moja kwa moja uwezo wa SLM.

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

**Microsoft Foundry Local** ni mfumo mwepesi wa uendeshaji unaopakua, kudhibiti, na kutoa modeli kikamilifu kwenye mashine yako. Kipengele chake muhimu zaidi kwetu ni kwamba hutoa **sehemu ya mwisho ya HTTP inayoendana na OpenAI** — ambayo ina maana kuwa SDK ya OpenAI na mteja wa OpenAI wa Microsoft Agent Framework huitumia kwa kubadilisha `base_url` pekee. Kila kitu ulichojifunza kuhusu kuunda mawakala kinatumika moja kwa moja; sehemu ya mwisho pekee ndiyo inayohama kutoka kwenye wingu hadi `localhost`.

Foundry Local pia huchagua kiotomatiki toleo bora zaidi la modeli kwa maunzi yako — toleo la CPU, CUDA/GPU, au NPU — kwa hiyo huhitaji kufanya uboreshaji wa kila mashine mwenyewe.

### Usanidi

Sakinisha Foundry Local (tazama [nyaraka](https://learn.microsoft.com/azure/foundry-local/get-started) za mfumo wako wa uendeshaji), kisha thibitisha kuwa inafanya kazi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Huduma ikishaendeshwa, utakuwa na sehemu ya mwisho ya ndani inayoendana na OpenAI (kwa kawaida `http://localhost:PORT/v1`). Daftari hutumia `foundry-local-sdk` kupakua na kupakia modeli na kuwasha sehemu ya mwisho yenyewe, kisha husoma URL kutoka kwenye SDK, kwa hiyo huhitaji kuweka nambari ya mlango moja kwa moja kwenye msimbo.

## Kuita Vitendaji kwa Qwen: Kwa Nini Ni Muhimu

Wakala ni wakala tu ikiwa anaweza kuita zana. SLM nyingi zinaweza kufanya mazungumzo lakini hutoa miito ya zana isiyotegemeka na yenye makosa ya muundo. **Modeli za Qwen** zimefunzwa kwa ajili ya kuita vitendaji na hutoa miundo ya miito ya zana iliyo sahihi kwa uthabiti — jambo hasa linalogeuza modeli ya mazungumzo ya ndani kuwa *wakala* wa ndani.

Mtiririko huu ni ule mzunguko wa kawaida wa kuita zana unaoufahamu tayari, lakini unaendeshwa kwenye kifaa:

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

Utafutaji wa nyaraka ndipo mawakala wa ndani wanapothibitisha umuhimu wao. Badala ya kutumaini kwamba SLM imekariri nyaraka za mfumo wako, unaweka nyaraka hizo kwenye **hifadhidata ya ndani ya vekta** na kumruhusu wakala apate vipande vinavyohusika anapovihitaji.

Tunatumia **Chroma**, hifadhi ya vekta iliyopachikwa inayoendeshwa ndani ya mchakato bila seva ya kusimamia. Msururu mzima ni wa ndani: modeli ya ndani ya uwekaji vekta → vekta za ndani → urejeshaji wa ndani → SLM ya ndani.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Huu ni muundo uleule wa RAG ya Kiwakala kutoka Somo la 5 — tofauti pekee ni kwamba kila kipengele kinaendeshwa kwenye mashine yako.

## Seva za Ndani za MCP

[MCP](../11-agentic-protocols/README.md) ni njia ya usafirishaji, si huduma ya wingu. Seva ya MCP inaweza kuendeshwa kama mchakato wa ndani kwenye `stdio`, ikifichua zana kwa wakala wako kupitia itifaki sanifu. Hii hukuwezesha kutumia tena mfumo unaokua wa seva za MCP — ufikiaji wa mfumo wa faili, shughuli za git, maswali ya hifadhidata — bila mtandao kabisa.

Usalama wake ni tofauti na wa wingu, lakini bado unahitajika: seva ya ndani ya MCP bado huendeshwa kwa ruhusa za mtumiaji wako, kwa hiyo punguza maeneo inayoweza kufikia (saraka ya mradi, si folda yako yote ya nyumbani) na chukulia matokeo yake kama ingizo la kuthibitisha.

## Miundo Mseto ya Wingu na Ndani

Kuanza kwa ndani hakumaanishi kuwa ndani pekee. Mifumo iliyokomaa huelekeza maombi kulingana na usiri na ugumu:

| Hali | Inaendeshwa wapi |
| --- | --- |
| Msimbo / data nyeti, au bila mtandao | **SLM ya Ndani** |
| Kazi rahisi yenye mipaka | **SLM ya Ndani** (nafuu, haraka) |
| Ufikiri mgumu wa hatua nyingi kwenye data isiyo nyeti | **Modeli ya Wingu** |
| Kila kitu, wakati wa hitilafu | **SLM ya Ndani** (udororo wa utendaji unaodhibitiwa) |

Hii inafanana na wazo la **uelekezaji wa modeli** kutoka Somo la 16 — isipokuwa mojawapo ya "modeli" sasa ni mashine yako mwenyewe. Muundo thabiti hutumia modeli ya ndani iwapo wingu halipatikani, ili ubora wa wakala ushuke badala ya kushindwa kabisa.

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

## Mazoezi ya Vitendo: Msaidizi wa Uhandisi wa Ndani

Fungua [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) na ufuate hatua zake. Utaunda **msaidizi wa uhandisi wa ndani** anayeendeshwa kikamilifu kwenye kituo chako cha kazi na anayeweza:

1. **Kuita zana** — kupitia uwezo wa Qwen wa kuita vitendaji kwa kutumia Foundry Local.
2. **Kutekeleza shughuli za faili za ndani** — kuorodhesha na kusoma faili katika saraka ya mradi.
3. **Kuchanganua msimbo** — kutoa vipimo vya msingi kuhusu faili ya chanzo.
4. **Kutafuta nyaraka** — RAG ya ndani kwenye folda ya nyaraka kwa kutumia Chroma.
5. **Kutumia MCP** — kuunganishwa na seva ya ndani ya MCP (na kuendelea vizuri bila seva ikiwa hakuna iliyosanidiwa).

Hakuna uelekezaji wa hitimisho kwenye wingu unaotumika wakati wowote.

### Maelezo ya Hatua kwa Hatua

Msaidizi huunganishwa na Foundry Local kupitia sehemu ya mwisho inayoendana na OpenAI, kwa hiyo msimbo wa wakala unafanana karibu kabisa na masomo ya wingu — mteja pekee ndiye anayobadilika:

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

Zana ni vitendaji vya kawaida vya Python vilivyowekewa mipaka ya saraka ya mradi:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Zingatia ukaguzi wa sanduku la mchanga — hata katika matumizi ya ndani, zana inayosoma njia zozote kiholela ni hatari. Daftari huweka kila zana ndani ya mzizi mmoja wa mradi.

## Jaribio la Maarifa

Jaribu uelewa wako kabla ya kuendelea na kazi.

**1. Toa sababu mbili za moja kwa moja za kuendesha wakala ndani badala ya kwenye wingu.**

<details>
<summary>Jibu</summary>

Sababu zozote mbili kati ya hizi: **faragha** (msimbo na data haziondoki kwenye mashine kamwe), **gharama** (hakuna bili ya uelekezaji wa hitimisho kwa kila tokeni), na **uwezo wa kufanya kazi bila mtandao** (hufanya kazi bila mtandao — ukiwa kwenye ndege, katika kituo salama, au wakati wa hitilafu). Vikwazo vya udhibiti au uzingatiaji vinavyokataza kutuma data nje ya kifaa ni kichocheo cha kawaida cha suala la faragha.
</details>

**2. Ni mgawanyo gani wa kazi unaopendekezwa kati ya SLM na zana zake katika wakala wa ndani, na kwa nini?**

<details>
<summary>Jibu</summary>

Acha SLM **iratibu** (iamue zana ya kuita na hoja za kutumia) na uache **zana zifanye kazi nzito** (kusoma faili, kupata nyaraka, kukokotoa matokeo). SLM zina uwezo mkubwa katika maamuzi yenye mipaka kama vile kuchagua zana, lakini hazina nguvu sana katika maarifa mapana na ufikiri mrefu wa hatua nyingi, kwa hiyo kutegemea zana kunatumia uwezo wake vizuri.
</details>

**3. Ni nini kinachowezesha kutumia tena msimbo wa wakala wa wingu na Foundry Local?**

<details>
<summary>Jibu</summary>

Foundry Local hutoa **sehemu ya mwisho ya HTTP inayoendana na OpenAI**. SDK ya OpenAI na mteja wa OpenAI wa Agent Framework huitumia kwa kubadilisha tu `base_url` (na kutumia ufunguo wa API wa ndani wa kujaza nafasi). Mambo mengine yote kuhusu msimbo wa wakala hubaki vilevile.
</details>

**4. Kwa nini tunatumia hasa modeli ya Qwen ya kuita vitendaji badala ya SLM yoyote?**

<details>
<summary>Jibu</summary>

Kwa sababu wakala lazima azalishe **miito ya zana** inayotegemeka na yenye muundo sahihi. SLM nyingi zinaweza kufanya mazungumzo lakini hutoa miundo ya miito ya zana yenye makosa au isiyo thabiti. Modeli za Qwen zimefunzwa kwa ajili ya kuita vitendaji na hutoa miito thabiti ya zana, jambo linalogeuza modeli ya mazungumzo ya ndani kuwa wakala wa ndani anayefanya kazi.
</details>

**5. Katika mchakato wa RAG ya ndani, ni vipengele vipi vinavyoendeshwa kwenye mashine?**

<details>
<summary>Jibu</summary>

Vyote: modeli ya uwekaji vekta, hifadhidata ya vekta (Chroma, kwenye diski), hatua ya urejeshaji, na SLM. Nyaraka huwekewa vekta ndani, huhifadhiwa ndani, hurejeshwa ndani, na hufanyiwa ufikiri na modeli ya ndani — hakuna kipengele kinachogusa wingu.
</details>

**6. Seva ya ndani ya MCP inaendeshwa kwenye mashine yako. Je, hilo linaifanya iwe salama moja kwa moja? Ni tahadhari gani unayopaswa bado kuchukua?**

<details>
<summary>Jibu</summary>

Hapana. Seva ya ndani ya MCP huendeshwa kwa ruhusa za mtumiaji wako, kwa hiyo inaweza kufikia chochote unachoweza kufikia. Iweke kwenye upeo wa mahitaji yake (kwa mfano, saraka moja ya mradi badala ya folda yako yote ya nyumbani) na chukulia matokeo yake kama ingizo la kuthibitisha kabla ya kuyatekeleza.
</details>

**7. Eleza kanuni inayofaa ya uelekezaji mseto inayojumuisha modeli ya ndani.**

<details>
<summary>Jibu</summary>

Elekeza maombi nyeti au ya bila mtandao kwenye SLM ya ndani; elekeza kazi rahisi zenye mipaka kwenye SLM ya ndani kwa ajili ya kasi na gharama; elekeza ufikiri mgumu wa hatua nyingi kuhusu data isiyo nyeti kwenye modeli ya wingu; na utumie SLM ya ndani iwapo wingu halipatikani ili utendaji wa wakala ushuke vizuri badala ya kushindwa. Huu ni uelekezaji wa modeli (Somo la 16) unaotumia mashine ya ndani kama mojawapo ya modeli.
</details>

**8. Ni kiwango gani cha chini cha RAM kinachowezekana kwa kuendesha wakala wa ndani katika somo hili, na RAM zaidi hukuwezesha kufanya nini?**

<details>
<summary>Jibu</summary>

Takribani **GB 8** ndiyo kiwango cha chini kinachowezekana; GB 16 au zaidi inatosha vizuri. RAM zaidi hukuwezesha kuendesha modeli kubwa na zenye uwezo zaidi na kuweka muktadha zaidi kwenye kumbukumbu. GPU au NPU huharakisha uelekezaji wa hitimisho lakini haihitajiki — Foundry Local huchagua toleo la CPU wakati hakuna kichapuzi.
</details>

## Kazi

Panua msaidizi wa uhandisi wa ndani na umgeuze kuwa **mkaguzi wa nyaraka wa ndani** kwa mradi mdogo unaouchagua (unaweza kutumia mojawapo ya folda za masomo kwenye hazina hii ukipenda).

Unachowasilisha kinapaswa:

1. **Kuweka faharasa ya folda halisi ya nyaraka/msimbo** kwenye Chroma (angalau faili tano).
2. **Ongeza zana ya `find_todos`** inayochanganua mradi kutafuta maoni ya `TODO`/`FIXME` na kuyarudisha pamoja na faili na nambari ya mstari — huku ikidumisha ukaguzi uleule wa sandbox kama `read_file`.
3. **Muulize wakala maswali matatu** yanayoulazimisha kuchanganya zana: swali moja la RAG pekee, moja linalohitaji kusoma faili mahususi, na moja linalohitaji kutafuta TODO.
4. **Pima**: pima muda wa kila moja ya majibu hayo matatu na uyaandike kwenye kisanduku cha markdown. Toa maoni kuhusu kama muda wa kusubiri unakubalika kwa mtiririko wako wa kazi uliokusudia.

Kisha andika aya fupi kuhusu **kile ambacho ungehamishia kwenye wingu na kile ambacho ungeweka kwenye kifaa hiki** kwa mkaguzi huyu, na kwa nini. Tathmini itazingatia kama vipengele vya ndani vimeunganishwa pamoja kwa usahihi na kama hoja zako kuhusu usanidi mseto zina mantiki — si ubora wa modeli.

## Muhtasari

Katika somo hili umeunda wakala anayeendeshwa kikamilifu kwenye mashine yako mwenyewe:

- **SLM** hubadilishana upana wa uwezo kwa faragha, gharama nafuu na utendaji nje ya mtandao — na hufanya vizuri zaidi **zinapopanga matumizi ya zana** badala ya kubeba maarifa yote zenyewe.
- **Foundry Local** hutoa modeli kwenye kifaa kupitia **kiunganishi kinachoendana na OpenAI**, kwa hiyo msimbo wa wakala wako wa wingu unaweza kuhamishwa kwa mabadiliko ya mstari mmoja.
- **Modeli za Qwen zinazotumia upigaji wa kazi** huwezesha matumizi ya zana za ndani yanayotegemeka — na hivyo kufanya *mawakala* wa ndani wawezekane.
- **RAG ya ndani** (Chroma) na **MCP ya ndani** huupa wakala uwezo bila kuondoka kwenye mashine.
- **Miundo mseto** hukuruhusu kuelekeza kazi kulingana na usikivu na ugumu, huku mfumo wa ndani ukiwa mbadala unaofaa.

Hii inakamilisha safari ya usambazaji: Somo la 16 lilipanua mawakala hadi Microsoft Foundry, na somo hili limewapunguza hadi kwenye kituo kimoja cha kazi. Somo linalofuata linahusu kuweka mawakala waliosambazwa salama.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Nyaraka za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Mfumo wa Wakala wa Microsoft</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Nyaraka za upigaji wa kazi za Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Itifaki ya Muktadha wa Modeli (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Hifadhidata ya vekta ya Chroma</a>

## Somo Lililotangulia

[Kusambaza Mawakala Wanaoweza Kupanuliwa](../16-deploying-scalable-agents/README.md)

## Somo Linalofuata

[Kulinda Mawakala wa AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->