# Kuunda Mawakala wa AI wa Ndani kwa Kutumia Microsoft Foundry Local na Qwen

![Kuunda Mawakala wa AI wa Ndani](../../../translated_images/sw/lesson-17-thumbnail.f86434c595a408fc.webp)

Somo lililopita lilipanua mawakala *juu* hadi kwenye wingu. Somo hili linawarudisha *chini* kwenye mashine moja. Mwishoni mwa somo hili utakuwa na msaidizi wa uhandisi anayefanya kazi, anayetafakari, anatumia zana, anasoma faili zako na kutafuta katika nyaraka zako — **bila hata simu moja ya uelekezaji wa hitimisho kwenye wingu.**

Kwa nini ungetaka kufanya hivyo? Hizi hapa sababu tatu zinazojitokeza mara kwa mara katika kazi halisi za uhandisi:

- **Faragha.** Msimbo na nyaraka haziondoki kamwe kwenye mashine. Hakuna kidokezo, kipande cha msimbo wala data ya mteja kinachovuka mpaka wa mtandao.
- **Gharama.** Uelekezaji wa hitimisho wa ndani hauna gharama kwa kila tokeni. Unaweza kufanya majaribio siku nzima kwa gharama ya umeme pekee.
- **Bila intaneti.** Ukiwa kwenye ndege, katika kituo salama au wakati wa hitilafu ya huduma, wakala bado hufanya kazi.

Changamoto ni kwamba unabadilishana modeli ya kisasa ya wingu na **Modeli Ndogo ya Lugha (SLM)** inayoendeshwa kwenye CPU, GPU au NPU yako. Somo hili linahusu kujenga mawakala ambao ni *bora* ndani ya kizuizi hicho badala ya kujifanya kwamba kizuizi hicho hakipo.

## Utangulizi

Somo hili litashughulikia:

- **Modeli Ndogo za Lugha (SLM)** — ni nini, zinafanya vizuri wapi, na zina udhaifu wapi.
- **Microsoft Foundry Local** — mazingira ya utekelezaji yanayopakua na kutoa modeli kwenye kifaa kupitia **API inayooana na OpenAI**.
- **Modeli za Qwen za kuita vitendaji** — SLM zinazozalisha miito ya zana kwa uhakika, jambo linalowezesha *mawakala* (kuwa zaidi ya gumzo la ndani tu) la ndani.
- **Zana za ndani, RAG ya ndani na MCP ya ndani** — kumpa wakala uwezo bila kutumia wingu.
- **Miundo mseto** — wakati wa kuweka mambo ndani na wakati wa kutumia wingu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kueleza mambo ya kuzingatia unapochagua SLM na kuchagua matumizi yanayofaa kwa mawakala wa ndani.
- Kuendesha modeli ya Qwen ndani kwa kutumia Foundry Local na kuunganishwa nayo kupitia kiunganishi kinachooana na OpenAI.
- Kujenga wakala anayetumia zana na kuendeshwa kikamilifu kwenye kompyuta yako ya kazi.
- Kuongeza RAG ya ndani kwenye nyaraka zako mwenyewe kwa kutumia hifadhidata ya ndani ya vekta (Chroma).
- Kuunganisha wakala na seva ya ndani ya MCP na kutafakari kuhusu miundo mseto ya ndani na/ya wingu.

## Mahitaji ya Awali

Somo hili linadhania kuwa umekamilisha masomo yaliyotangulia na unaelewa vizuri:

- [Matumizi ya Zana](../04-tool-use/README.md) (Somo la 4) na [RAG ya Kiwakala](../05-agentic-rag/README.md) (Somo la 5).
- [Itifaki za Kiwakala / MCP](../11-agentic-protocols/README.md) (Somo la 11).
- Mfumo wa [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Somo la 14).

Pia utahitaji:

- Kompyuta ya kazi ya msanidi programu. **RAM ya GB 8 ndiyo kiwango cha chini kinachowezekana**; GB 16 au zaidi inafaa. GPU au NPU husaidia lakini si lazima.
- **Microsoft Foundry Local** ikiwa imesakinishwa (tazama sehemu ya usanidi hapa chini).
- Python 3.12+ na vifurushi vilivyo kwenye hazina [`requirements.txt`](../../../requirements.txt), pamoja na `foundry-local-sdk` (2.x), `openai`, na `chromadb` kwa somo hili.

## Modeli Ndogo za Lugha: Zana Inayofaa kwa Kazi za Ndani

Modeli ya kisasa ya wingu ina mamia ya mabilioni ya vigezo na inaendeshwa na kituo cha data. SLM ina vigezo bilioni chache na lazima itoshe kwenye RAM ya kompyuta yako mpakato. Tofauti hiyo huweka matarajio yaliyo wazi.

**SLM zinafaa kwa:**

- Kazi zenye muundo na upeo maalumu — kuainisha, kutoa taarifa na kufupisha hati inayojulikana.
- **Uitiwaji wa zana** — kuamua ni kitendaji gani kiitwe na kwa hoja zipi.
- Majaribio ya haraka, nafuu na ya faragha kwenye data yako mwenyewe.

**SLM zina udhaifu zaidi katika:**

- Kutafakari kwa upana, kwa hatua nyingi na kwa muktadha mkubwa.
- Maarifa mapana ya ulimwengu (zimeona machache zaidi na husahau mengi zaidi).

Kwa hiyo, mkakati bora wa mawakala wa ndani ni: **acha SLM iratibu, na zana zifanye kazi nzito.** Modeli haihitaji *kujua* msingi wa msimbo wako — inahitaji kujua wakati wa kuita `read_file` na `search_docs`. Hilo linaendana moja kwa moja na uwezo wa SLM.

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

**Microsoft Foundry Local** ni mazingira mepesi ya utekelezaji yanayopakua, kusimamia na kutoa modeli kikamilifu kwenye mashine yako. Kipengele chake muhimu zaidi kwetu ni kwamba hutoa **kiunganishi cha HTTP kinachooana na OpenAI** — maana yake ni kwamba SDK ya OpenAI na mteja wa OpenAI wa Microsoft Agent Framework hufanya kazi nayo kwa kubadilisha tu `base_url`. Kila kitu ulichojifunza kuhusu kujenga mawakala kinatumika moja kwa moja; kiunganishi pekee ndicho kinachohama kutoka kwenye wingu hadi `localhost`.

Foundry Local pia huchagua kiotomatiki toleo bora la modeli kwa maunzi yako — toleo la CPU, la CUDA/GPU au la NPU — kwa hivyo huhitaji kuboresha mipangilio kwa kila mashine wewe mwenyewe.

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

Huduma ikishaanza kufanya kazi, utakuwa na kiunganishi cha ndani kinachooana na OpenAI (kwa kawaida `http://localhost:PORT/v1`). Daftari hutumia `foundry-local-sdk` kupakua na kupakia modeli na kuanzisha kiunganishi chenyewe, kisha kusoma URL kutoka kwenye SDK, kwa hiyo huhitaji kuweka namba ya port moja kwa moja kwenye msimbo.

## Uitiwaji wa Vitendaji wa Qwen: Kwa Nini Ni Muhimu

Wakala ni wakala tu ikiwa anaweza kuita zana. SLM nyingi zinaweza kuzungumza lakini hutoa miito ya zana isiyoaminika na isiyo na muundo sahihi. **Qwen** hufunzwa kwa ajili ya kuita vitendaji na hutoa miundo sahihi ya miito ya zana kwa uthabiti — jambo hasa linalogeuza modeli ya gumzo ya ndani kuwa *wakala*.

Mtiririko huu ni ule ule wa kawaida wa uitiwaji wa zana unaoufahamu, ila unaendeshwa kwenye kifaa:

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

Utafutaji wa nyaraka ndiyo sehemu ambayo mawakala wa ndani huonyesha thamani yao. Badala ya kutegemea kwamba SLM ilikariri nyaraka za mfumo wako, unaweka nyaraka hizo kwenye hifadhidata ya **ndani ya vekta** kisha unamruhusu wakala kupata vipande husika anapovihitaji.

Tunatumia **Chroma**, hifadhi ya vekta iliyopachikwa ambayo huendeshwa ndani ya mchakato bila seva ya kusimamia. Mchakato mzima ni wa ndani: modeli ya ndani ya kuweka vekta → vekta za ndani → urejeshaji wa ndani → SLM ya ndani.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Huu ni muundo ule ule wa RAG ya Kiwakala kutoka Somo la 5 — kilichobadilika tu ni kwamba kila kipengele kinaendeshwa kwenye mashine yako.

## Seva za Ndani za MCP

[MCP](../11-agentic-protocols/README.md) ni njia ya usafirishaji, si huduma ya wingu. Seva ya MCP inaweza kuendeshwa kama mchakato wa ndani kwenye `stdio`, na kuonyesha zana kwa wakala wako kupitia itifaki ya kawaida. Hii hukuwezesha kutumia tena mfumo ikolojia unaokua wa seva za MCP — ufikiaji wa mfumo wa faili, shughuli za git, maswali ya hifadhidata — vyote bila intaneti.

Usalama ni tofauti na ule wa wingu, lakini haujatoweka: seva ya ndani ya MCP bado hutumia ruhusa za mtumiaji wako, kwa hiyo punguza upeo wa inachoweza kufikia (saraka ya mradi, si folda yako yote ya nyumbani) na chukulia matokeo yake kama data ya kuingiza inayopaswa kuthibitishwa.

## Miundo Mseto ya Wingu na Ndani

Kuweka ndani kama chaguo la kwanza hakumaanishi kutumia ndani pekee. Mifumo iliyokomaa huelekeza kazi kulingana na usiri na ugumu:

| Hali | Mahali inapoendeshwa |
| --- | --- |
| Msimbo nyeti / data, au kutokuwepo kwa intaneti | **SLM ya ndani** |
| Kazi rahisi yenye upeo maalumu | **SLM ya ndani** (nafuu, ya haraka) |
| Kutafakari kugumu kwa hatua nyingi kuhusu data isiyo nyeti | **Modeli ya wingu** |
| Kila kitu wakati wa hitilafu ya huduma | **SLM ya ndani** (kuendelea kufanya kazi kwa uwezo uliopungua) |

Hii inafanana na wazo la **uelekezaji wa modeli** kutoka Somo la 16 — isipokuwa kwamba mojawapo ya “modeli” sasa ni mashine yako mwenyewe. Muundo imara hutumia modeli ya ndani kama mbadala wakati wingu halipatikani, ili ubora wa wakala upungue badala ya kushindwa kabisa.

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

## Zoezi la Vitendo: Msaidizi wa Uhandisi wa Ndani

Fungua [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) na ufuate hatua zake. Utajenga **msaidizi wa uhandisi wa ndani** atakayeendeshwa kikamilifu kwenye kompyuta yako ya kazi na kuweza:

1. **Kuita zana** — kupitia uitiwaji wa vitendaji wa Qwen kwa kutumia Foundry Local.
2. **Kutekeleza shughuli za faili za ndani** — kuorodhesha na kusoma faili katika saraka ya mradi.
3. **Kuchanganua msimbo** — kuripoti vipimo vya msingi kuhusu faili ya msimbo chanzo.
4. **Kutafuta nyaraka** — RAG ya ndani kwenye folda ya nyaraka kwa kutumia Chroma.
5. **Kutumia MCP** — kuunganishwa na seva ya ndani ya MCP (kwa kuruka hatua hiyo kwa usalama ikiwa hakuna iliyosanidiwa).

Hakuna uelekezaji wa hitimisho kwenye wingu unaotumika wakati wowote.

### Mwongozo wa Hatua kwa Hatua

Msaidizi huunganishwa na Foundry Local kupitia kiunganishi kinachooana na OpenAI, kwa hiyo msimbo wa wakala unafanana karibu kabisa na ule wa masomo ya wingu — kinachobadilika tu ni mteja:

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

Zana ni vitendaji vya kawaida vya Python vilivyo na upeo unaowekewa saraka ya mradi:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Zingatia ukaguzi wa sandbox — hata kwenye mashine ya ndani, zana inayosoma njia zozote za faili ni hatari. Daftari huhakikisha kuwa kila zana ina upeo wa mzizi mmoja tu wa mradi.

## Jaribio la Uelewa

Jaribu uelewa wako kabla ya kuendelea na kazi ya mwisho.

**1. Taja sababu mbili mahususi za kuendesha wakala ndani badala ya kwenye wingu.**

<details>
<summary>Jibu</summary>

Sababu zozote mbili kati ya hizi: **faragha** (msimbo na data haviondoki kwenye mashine), **gharama** (hakuna bili ya uelekezaji wa hitimisho kwa kila tokeni), na **uwezo wa kufanya kazi bila intaneti** (hufanya kazi bila mtandao — kwenye ndege, katika kituo salama au wakati wa hitilafu ya huduma). Masharti ya udhibiti/yanayokataza kutuma data nje ya kifaa ni kichocheo cha kawaida cha hitaji la faragha.
</details>

**2. Ni mgawanyo gani wa kazi unaopendekezwa kati ya SLM na zana zake katika wakala wa ndani, na kwa nini?**

<details>
<summary>Jibu</summary>

Iache SLM **iratibu** (iamue zana ipi iitwe na kwa hoja zipi) na uache **zana zifanye kazi nzito** (kusoma faili, kupata nyaraka, kukokotoa matokeo). SLM zina uwezo mkubwa wa kufanya maamuzi yenye upeo maalumu kama kuchagua zana, lakini zina udhaifu katika maarifa mapana na kutafakari kwa muda mrefu kwa hatua nyingi, kwa hiyo kutumia zana hutumia vizuri uwezo wake.
</details>

**3. Ni nini kinachowezesha kutumia tena msimbo wa mawakala wa wingu pamoja na Foundry Local?**

<details>
<summary>Jibu</summary>

Foundry Local hutoa kiunganishi cha HTTP **kinachooana na OpenAI**. SDK ya OpenAI na mteja wa OpenAI wa Agent Framework hufanya kazi nacho kwa kubadilisha tu `base_url` (na kutumia ufunguo wa API wa ndani wa mfano). Kila kitu kingine kuhusu msimbo wa wakala hubaki vile vile.
</details>

**4. Kwa nini tunatumia mahsusi modeli ya Qwen ya kuita vitendaji badala ya SLM yoyote?**

<details>
<summary>Jibu</summary>

Kwa sababu wakala lazima atoe **miito ya zana**. inayoaminika na yenye muundo sahihi. SLM nyingi zinaweza kuzungumza lakini hutoa miundo ya miito ya zana yenye hitilafu au isiyolingana. Modeli za Qwen hufunzwa kwa ajili ya kuita vitendaji na hutoa miito ya zana kwa uthabiti, jambo linalogeuza modeli ya gumzo ya ndani kuwa wakala wa ndani anayefanya kazi.
</details>

**5. Katika mchakato wa RAG ya ndani, ni vipengele vipi vinavyoendeshwa kwenye mashine?**

<details>
<summary>Jibu</summary>

Vyote: modeli ya kuweka vekta, hifadhidata ya vekta (Chroma, kwenye diski), hatua ya urejeshaji na SLM. Nyaraka huwekewa vekta ndani, huhifadhiwa ndani, hurejeshwa ndani na kuchambuliwa na modeli ya ndani — hakuna kipengele kinachogusa wingu.
</details>

**6. Seva ya ndani ya MCP inaendeshwa kwenye mashine yako. Je, hilo linaifanya iwe salama moja kwa moja? Bado unapaswa kuchukua tahadhari gani?**

<details>
<summary>Jibu</summary>

Hapana. Seva ya ndani ya MCP hutumia ruhusa za mtumiaji wako, kwa hiyo inaweza kufikia chochote unachoweza kufikia. Weka mipaka ya inachoweza kufikia kwa kile inachohitaji (kwa mfano, saraka moja ya mradi badala ya folda yako yote ya nyumbani) na chukulia matokeo yake kama data ya kuingiza inayopaswa kuthibitishwa kabla ya kuyatumia.
</details>

**7. Eleza kanuni nzuri ya uelekezaji mseto inayojumuisha modeli ya ndani.**

<details>
<summary>Jibu</summary>

Elekeza maombi nyeti au yasiyokuwa na intaneti kwa SLM ya ndani; elekeza kazi rahisi zenye upeo maalumu kwa SLM ya ndani ili kuokoa muda na gharama; elekeza kazi ngumu za kutafakari kwa hatua nyingi kuhusu data isiyo nyeti kwa modeli ya wingu; na ikiwa wingu halipatikani, tumia SLM ya ndani kama mbadala ili wakala aendelee kufanya kazi kwa uwezo uliopungua badala ya kushindwa. Huu ni uelekezaji wa modeli (Somo la 16) ambapo mashine ya ndani ni mojawapo ya modeli.
</details>

**8. Ni kiasi gani cha RAM kinachohitajika kwa kiwango cha chini kinachowezekana ili kuendesha wakala wa ndani katika somo hili, na RAM zaidi hukuwezesha kufanya nini?**

<details>
<summary>Jibu</summary>

Takriban **GB 8** ndicho kiwango cha chini kinachowezekana; GB 16 au zaidi inafaa. RAM zaidi hukuwezesha kuendesha modeli kubwa na zenye uwezo zaidi, na kuweka muktadha zaidi kwenye kumbukumbu. GPU au NPU huharakisha uelekezaji wa hitimisho lakini si lazima — Foundry Local huchagua toleo la CPU ikiwa hakuna kichapuzi.
</details>

## Kazi ya Mwisho

Panua msaidizi wa uhandisi wa ndani na kuugeuza kuwa **mkaguzi wa nyaraka wa ndani** wa mradi mdogo unaoupenda (unaweza kutumia mojawapo ya folda za masomo katika hazina hii ukitaka).

Kazi yako iliyowasilishwa inapaswa:

1. **Kuweka faharasa ya folda halisi ya nyaraka au/msimbo** kwenye Chroma (iliyo na angalau faili tano).
2. **Ongeza `find_todos` zana** inayochanganua mradi kutafuta `TODO`/`FIXME` maoni na kuyarudisha pamoja na jina la faili na nambari ya mstari — huku ikitumia ukaguzi uleule wa sandbox kama `read_file`.
3. **Iulize wakala maswali matatu** yanayoulazimisha kuchanganya zana: swali moja la RAG pekee, moja linalohitaji kusoma faili mahususi, na moja linalohitaji kutafuta TODO.
4. **Pima utendaji wake**: pima muda wa kila mojawapo ya majibu hayo matatu na uandike nyakati hizo kwenye kisanduku cha markdown. Toa maoni kuhusu iwapo muda wa kusubiri unakubalika kwa mtiririko wa kazi unaoukusudia.

Kisha andika aya fupi kuhusu **kile ambacho ungehamishia kwenye wingu na kile ambacho ungeacha kwenye kifaa chako** kwa mkaguzi huyu, na sababu zake. Utatathminiwa kwa kuangalia iwapo vipengele vya ndani vimeunganishwa ipasavyo na iwapo hoja zako kuhusu mfumo mseto zina mantiki — si kwa ubora wa modeli.

## Muhtasari

Katika somo hili ulitengeneza wakala anayeendesha kazi zake zote kwenye mashine yako mwenyewe:

- **SLM** hupunguza upana wa uwezo ili kupata faragha, gharama nafuu na matumizi nje ya mtandao — na hufaulu zaidi zinapo **kuratibu zana** badala ya kubeba maarifa yote zenyewe.
- **Foundry Local** hutoa modeli kwenye kifaa kupitia **endpoint inayooana na OpenAI**, ili msimbo wako wa wakala wa wingu uweze kuhamishwa kwa badiliko la mstari mmoja.
- **Modeli za Qwen zinazoweza kuita funkcija** hufanya miito ya zana ya ndani ya kifaa kuwa ya kuaminika — na hivyo kuwezesha *mawakala* wa ndani —.
- **RAG ya ndani** (Chroma) na **MCP ya ndani** humpa wakala uwezo bila kuacha mashine.
- **Miundo mseto** hukuwezesha kuelekeza maombi kulingana na unyeti na ugumu, huku mfumo wa ndani ukiwa mbadala unaofaa.

Hii inakamilisha mfululizo wa masomo kuhusu usambazaji: Somo la 16 lilipanua mawakala na kuwapeleka kwenye Microsoft Foundry, na somo hili limewapunguza hadi kwenye kituo kimoja cha kazi. Somo linalofuata linahusu jinsi ya kuweka mawakala waliosambazwa katika hali salama.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Nyaraka za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Nyaraka za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Mfumo wa Mawakala wa Microsoft</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Nyaraka za kuita funkcija za Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Itifaki ya Muktadha wa Modeli (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Hifadhidata ya vekta ya Chroma</a>

## Somo Lililotangulia

[Kusambaza Mawakala Wanaoweza Kupanuka](../16-deploying-scalable-agents/README.md)

## Somo Linalofuata

[Kulinda Mawakala wa AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->