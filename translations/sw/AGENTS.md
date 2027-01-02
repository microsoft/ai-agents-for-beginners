# AGENTS.md

## Muhtasari wa Mradi

Hifadhi hii ina "AI Agents for Beginners" — kozi ya kina ya elimu inayofundisha kila kitu kinachohitajika ili kujenga Mawakala wa AI. Kozi hii ina masomo 18 (yaliyohesabiwa 00-18) yanayohusu misingi, miundo ya usanifu, mifumo, uwekaji katika mazingira ya uzalishaji, mawakala wa ndani/kwenye kifaa, na usalama wa mawakala wa AI.

**Teknolojia Muhimu:**
- Python 3.12+
- Jupyter Notebooks kwa ajili ya kujifunza kwa maingiliano
- Mifumo ya AI: Microsoft Agent Framework (MAF)
- Jukwaa la wingu: Microsoft Foundry na Microsoft Foundry Agent Service

**Usanifu:**
- Muundo unaotegemea masomo (Saraka za 00-18)
- Kila somo lina: nyaraka za README, mifano ya msimbo (Jupyter notebooks)na picha
- Usaidizi wa lugha nyingi kupitia mfumo wa tafsiri otomatiki
- Jupyter notebooks za Python katika masomo yote, zinazotumia hasa Microsoft Agent Framework kwa mifano ya wingu, huku kukiwa na tofauti za watoa huduma mahususi na mazingira ya utekelezaji ya ndani

## Amri za Usanidi

### Mahitaji ya Awali
- Python 3.12 au toleo jipya zaidi
- Usajili wa Azure (kwa Microsoft Foundry)
- Azure CLI iliyosakinishwa na kuthibitishwa (`az login`)

### Usanidi wa Awali

1. **Nakili au tengeneza uma wa hifadhi hii:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Unda na uwashe mazingira pepe ya Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Sakinisha vitegemezi:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Sanidi vigeu vya mazingira:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Vigeu vya Mazingira Vinavyohitajika

Kwa **Microsoft Foundry** (Vinavyohitajika):
- `AZURE_AI_PROJECT_ENDPOINT` - Kiunganishi cha mwisho cha mradi wa Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Jina la uwekaji wa modeli (k.m., gpt-5-mini)

Kwa **muunganisho wa hiari wa utafutaji katika Somo la 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) kiunganishi cha mwisho cha huduma
- `AZURE_SEARCH_API_KEY` - Ufunguo wa kuulizia wa faharasa iliyopo. Jupyter notebook ya Python ya Somo la 05 hutumia data iliyo kwenye kumbukumbu.

Uthibitishaji: Tekeleza `az login` kabla ya kuendesha notebooks (hutumia `AzureCliCredential`).

## Mtiririko wa Kazi ya Uendelezaji

### Kuendesha Jupyter Notebooks

Kila somo lina Jupyter notebooks nyingi kwa mifumo tofauti:

1. **Anzisha Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Nenda kwenye saraka ya somo** (k.m., `01-intro-to-ai-agents/code_samples/`)

3. **Fungua na uendeshe notebooks:**
   - `*-python-agent-framework.ipynb` - Kwa kutumia Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Kwa kutumia Microsoft Agent Framework (.NET)

### Kufanya Kazi na Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Inahitaji usajili wa Azure
- Hutumia `FoundryChatClient` kwa Responses API ya mradi; `as_agent()` huunda wakala ndani ya mchakato, si rasilimali ya kwenye tovuti.
- Imeandaliwa kwa matumizi ya uzalishaji ikiwa na uangalizi uliojengewa ndani
- Muundo wa faili: `*-python-agent-framework.ipynb`

## Maelekezo ya Majaribio

Hii ni hifadhi ya elimu yenye mifano ya msimbo badala ya msimbo wa uzalishaji wenye majaribio otomatiki. Ili kuthibitisha usanidi na mabadiliko yako:

### Majaribio ya Mwongozo

1. **Jaribu mazingira ya Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Jaribu utekelezaji wa notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Thibitisha vigeu vya mazingira:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Kuendesha Notebooks Moja Moja

Fungua notebooks katika Jupyter na utekeleze visanduku kwa mpangilio. Kila notebook inajitegemea na ina:
- Taarifa za uingizaji
- Upakiaji wa usanidi
- Utekelezaji wa mfano wa wakala
- Matokeo yanayotarajiwa katika visanduku vya Markdown

### Majaribio ya Haraka ya Mawakala Waliowekwa

Kwa masomo ambamo wakala amewekwa kama wakala mwenyeji wa Microsoft Foundry (01, 04, 05, 16), hifadhi hii ina katalogi za majaribio ya haraka katika `tests/` ambazo huendeshwa na `.github/workflows/smoke-test.yml` mtiririko wa kazi kupitia kitendo cha [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Hizi ni ukaguzi mwepesi baada ya uwekaji (ili kubaini kama wakala anafikika na anafuata matarajio ya msingi ya maelekezo?), zinazokamilisha mchakato wa tathmini katika Masomo ya 10 na 16. Tazama [tests/README.md](./tests/README.md) kwa ulinganifu wa katalogi, somo na wakala. Somo la 17 huendeshwa ndani ya kompyuta kwa Foundry Local na halina kiunganishi cha mwisho cha mwenyeji, kwa hivyo huthibitishwa kwa kuendesha notebook yake moja kwa moja.

## Mtindo wa Msimbo

### Miongozo ya Python

- **Toleo la Python**: 3.12+
- **Mtindo wa Msimbo**: Fuata kanuni za kawaida za Python PEP 8
- **Notebooks**: Tumia visanduku vya Markdown vilivyo wazi kueleza dhana
- **Uingizaji**: Panga kulingana na maktaba ya kawaida, za wahusika wengine, na za ndani

### Miongozo ya Jupyter Notebook

- Jumuisha visanduku vya Markdown vinavyoeleza kabla ya visanduku vya msimbo
- Ongeza mifano ya matokeo katika notebooks kwa marejeleo
- Tumia majina ya vigeu yaliyo wazi yanayolingana na dhana za somo
- Dumisha mpangilio mfuatano wa utekelezaji wa notebook (kisanduku 1 → 2 → 3...)

### Mpangilio wa Faili

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Uundaji na Uwekaji

### Kuunda Nyaraka

Hifadhi hii hutumia Markdown kwa nyaraka:
- Faili za README katika kila folda ya somo
- README.md kuu katika mzizi wa hifadhi
- Mfumo wa tafsiri otomatiki kupitia GitHub Actions

### CI/Mtiririko wa CD

Iliyopo katika `.github/workflows/`:

1. **co-op-translator.yml** - Tafsiri otomatiki kwa lugha zaidi ya 50
2. **welcome-issue.yml** - Hukumbatia watu wanaofungua suala jipya
3. **welcome-pr.yml** - Hukumbatia wachangiaji wapya wa ombi la kuvuta

### Uwekaji

Hii ni hifadhi ya elimu — haina mchakato wa uwekaji. Watumiaji:
1. Tengeneza uma au nakili hifadhi hii
2. Endesha notebooks kwenye kompyuta yako au GitHub Codespaces
3. Jifunze kwa kurekebisha na kufanya majaribio kwa mifano

## Mwongozo wa Maombi ya Kuvuta

### Kabla ya Kuwasilisha

1. **Jaribu mabadiliko yako:**
   - Endesha kikamilifu notebooks zilizoathiriwa
   - Thibitisha kuwa visanduku vyote vinaendeshwa bila hitilafu
   - Hakikisha matokeo yanafaa

2. **Masasisho ya nyaraka:**
   - Sasisha README.md unapoongeza dhana mpya
   - Ongeza maoni katika notebooks kwa msimbo changamano
   - Hakikisha visanduku vya Markdown vinaeleza madhumuni

3. **Mabadiliko ya faili:**
   - Epuka kuwasilisha `.env` faili (tumia `.env.example`)
   - Usiwasilishe `venv/` au `__pycache__/` saraka
   - Hifadhi matokeo ya notebook yanapoonyesha dhana
   - Ondoa faili za muda na nakala rudufu za notebooks (`*-backup.ipynb`)

### Muundo wa Kichwa cha PR

Tumia vichwa vinavyoeleza:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Ukaguzi Unaohitajika

- Notebooks zinapaswa kuendeshwa bila hitilafu
- Faili za README zinapaswa kuwa wazi na sahihi
- Fuata miundo iliyopo ya msimbo katika hifadhi
- Dumisha ulinganifu na masomo mengine

## Maelezo ya Ziada

### Mambo ya Kawaida Yanayoweza Kukwaza

1. **Kutolingana kwa toleo la Python:**
   - Hakikisha Python 3.12+ inatumika
   - Baadhi ya vifurushi huenda visifanye kazi na matoleo ya zamani
   - Tumia `python3 -m venv` kubainisha toleo la Python waziwazi

2. **Vigeu vya mazingira:**
   - Unda kila mara `.env` kutoka `.env.example`
   - Usiwasilishe `.env` faili (iko katika `.gitignore`)
   - Ingia kwa kutumia `az login` kwa uthibitishaji wa Entra ID usiohitaji ufunguo

3. **Migongano ya vifurushi:**
   - Tumia mazingira pepe mapya
   - Sakinisha kutoka `requirements.txt` badala ya kusakinisha vifurushi kimoja kimoja
   - Baadhi ya notebooks huenda zikahitaji vifurushi vya ziada vilivyotajwa katika visanduku vyake vya Markdown

4. **Huduma za Azure:**
   - Huduma za Azure AI zinahitaji usajili unaotumika
   - Baadhi ya vipengele vinapatikana katika maeneo mahususi pekee
   - Hakikisha uwekaji wa modeli yako ya Azure OpenAI unaauni Responses API

### Mfuatano wa Kujifunza

Mfuatano unaopendekezwa wa masomo:
1. **00-course-setup** - Anza hapa ili kusanidi mazingira
2. **01-intro-to-ai-agents** - Elewa misingi ya mawakala wa AI
3. **02-explore-agentic-frameworks** - Jifunze kuhusu mifumo mbalimbali
4. **03-agentic-design-patterns** - Miundo ya msingi ya usanifu
5. Endelea kufuata masomo yaliyohesabiwa kwa mfuatano

### Uteuzi wa Mfumo

Chagua mfumo na mazingira ya utekelezaji kulingana na malengo yako:
- **Mifano mingi ya Python ya wingu**: Microsoft Agent Framework (MAF) pamoja na `FoundryChatClient`; `as_agent()` huunda wakala ndani ya mchakato.
- **Vighairi**: Baadhi ya mifano huita Azure OpenAI moja kwa moja, na Somo la 17 hutumia Foundry Local. Angalia README ya somo kwa mahitaji yake ya awali.
- **Mawakala wa maelekezo wa upande wa seva** wanahitaji mwito wa wazi wa kuunda toleo la wakala. Kukaribisha msimbo wa mfumo ni hatua tofauti ya uwekaji; tazama Masomo ya 02 na 16.

### Kupata Usaidizi

- Jiunge na [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Angalia faili za README za masomo kwa mwongozo mahususi
- Angalia [README.md](./README.md) kuu kwa muhtasari wa kozi
- Rejelea [Usanidi wa Kozi](./00-course-setup/README.md) kwa maelekezo ya kina ya usanidi

### Kuchangia

Huu ni mradi wa elimu ulio wazi. Michango inakaribishwa:
- Boresha mifano ya msimbo
- Sahihisha makosa ya tahajia au hitilafu
- Ongeza maoni yanayofafanua
- Pendekeza mada mpya za masomo
- Tafsiri katika lugha zaidi

Tazama [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) kwa mahitaji ya sasa.

## Muktadha Mahususi wa Mradi

### Usaidizi wa Lugha Nyingi

Hifadhi hii hutumia mfumo wa tafsiri otomatiki:
- Lugha zaidi ya 50 zinaungwa mkono
- Tafsiri katika `/translations/<lang-code>/` saraka
- Mtiririko wa kazi wa GitHub Actions hushughulikia masasisho ya tafsiri
- Faili chanzo ziko kwa Kiingereza katika mzizi wa hifadhi

### Muundo wa Somo

Kila somo hufuata muundo unaofanana:
1. Picha ya video yenye kiungo
2. Maudhui ya somo yaliyoandikwa (README.md)
3. Mifano ya msimbo katika mifumo mbalimbali
4. Malengo ya kujifunza na mahitaji ya awali
5. Viungo vya nyenzo za ziada za kujifunza

### Majina ya Sampuli za Msimbo

Muundo: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Somo la 1, MAF Python
- `14-sequential.ipynb` - Somo la 14, mifumo ya kina ya MAF
- `16-python-agent-framework.ipynb` - Somo la 16, wakala wa uzalishaji wa usaidizi kwa wateja
- `17-local-agent-foundry-local.ipynb` - Somo la 17, wakala wa ndani anayetumia Foundry Local + Qwen

### Saraka Maalum

- `translated_images/` - Picha zilizotafsiriwa kwa lugha mbalimbali
- `images/` - Picha asili za maudhui ya Kiingereza
- `.devcontainer/` - Usanidi wa kontena la uendelezaji la VS Code
- `.github/` - Mitiririko ya kazi na violezo vya GitHub Actions

### Vitegemezi

Vifurushi muhimu kutoka `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework na miunganisho ya kozi
- `azure-ai-projects` - Miradi ya Microsoft Foundry na matoleo ya mawakala
- `azure-identity` - Uthibitishaji wa Azure (AzureCliCredential)
- `azure-search-documents` - Muunganisho wa Azure AI Search
- `mcp[cli]` - Usaidizi wa Model Context Protocol

Wateja wa hiari wa A2A wa mbali hutumia `agent-framework-a2a` na `a2a-sdk`, zilizobandikwa kando katika `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->