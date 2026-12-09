# AGENTS.md

## Muhtasari wa Mradi

Hifadhi hii ina "AI Agents for Beginners" - kozi kamili ya elimu inayofundisha kila kinachohitajika kujenga mawakala wa AI. Kozi ina masomo 18 (yaliyohesabiwa 00-18) yanayoshughulikia misingi, mifumo ya usanifu, fremu za kazi, uwekaji katika mazingira ya uzalishaji, mawakala wa ndani/wanaoendeshwa kwenye kifaa, na usalama wa mawakala wa AI.

**Teknolojia Kuu:**
- Python 3.12+
- Jupyter Notebooks kwa kujifunza kwa mwingiliano
- Fremu za kazi za AI: Microsoft Agent Framework (MAF)
- Jukwaa la wingu: Microsoft Foundry na Microsoft Foundry Agent Service

**Muundo:**
- Muundo unaozingatia masomo (saraka 00-18)
- Kila somo lina: nyaraka za README, mifano ya msimbo (Jupyter notebooks), na picha
- Usaidizi wa lugha nyingi kupitia mfumo wa tafsiri otomatiki
- Python notebooks katika masomo yote, zinazotumia hasa Microsoft Agent Framework kwa mifano ya wingu, isipokuwa kwa mifano mahususi ya watoa huduma na mazingira ya utekelezaji ya ndani

## Amri za Usanidi

### Mahitaji ya Awali
- Python 3.12 au toleo jipya zaidi
- Usajili wa Azure (kwa Microsoft Foundry)
- Azure CLI iliyosakinishwa na kuthibitishwa (`az login`)

### Usanidi wa Awali

1. **Tengeneza nakala au fork ya hifadhi:**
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

4. **Sanidi vigezo vya mazingira:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Vigezo vya Mazingira Vinavyohitajika

Kwa **Microsoft Foundry** (Inahitajika):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpoint ya mradi wa Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Jina la modeli iliyowekwa (mfano, gpt-5-mini)

Kwa **muunganisho wa hiari wa utafutaji katika Somo la 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) endpoint ya huduma
- `AZURE_SEARCH_API_KEY` - Ufunguo wa kufanya hoja kwenye faharasa iliyopo. Python notebook ya Somo la 05 hutumia data iliyo kwenye kumbukumbu.

Uthibitishaji: Tekeleza `az login` kabla ya kuendesha notebooks (hutumia `AzureCliCredential`).

## Mtiririko wa Kazi wa Uendelezaji

### Kuendesha Jupyter Notebooks

Kila somo lina Jupyter notebooks kadhaa kwa fremu tofauti za kazi:

1. **Anzisha Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Nenda kwenye saraka ya somo** (mfano, `01-intro-to-ai-agents/code_samples/`)

3. **Fungua na uendeshe notebooks:**
   - `*-python-agent-framework.ipynb` - Kwa kutumia Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Kwa kutumia Microsoft Agent Framework (.NET)

### Kufanya Kazi na Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Inahitaji usajili wa Azure
- Hutumia `FoundryChatClient` kwa Responses API ya mradi; `as_agent()` huunda wakala ndani ya mchakato, si rasilimali ya portal.
- Tayari kwa uzalishaji ikiwa na uwezo wa ufuatiliaji uliojengewa ndani
- Muundo wa majina ya faili: `*-python-agent-framework.ipynb`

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

3. **Thibitisha vigezo vya mazingira:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Kuendesha Notebook Moja Moja

Fungua notebooks katika Jupyter na utekeleze seli kwa mfuatano. Kila notebook inajitosheleza na inajumuisha:
- Kauli za kuingiza moduli
- Upakiaji wa usanidi
- Mifano ya utekelezaji wa mawakala
- Matokeo yanayotarajiwa katika seli za Markdown

### Majaribio ya Awali ya Mawakala Waliowekwa

Kwa masomo ambayo wakala amewekwa kama wakala anayopangishwa na Microsoft Foundry (01, 04, 05, 16), hifadhi inajumuisha katalogi za majaribio ya awali chini ya `tests/` zinazoendeshwa na mtiririko wa kazi wa `.github/workflows/smoke-test.yml` kupitia kitendo cha [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Haya ni majaribio mepesi ya uthibitishaji baada ya uwekaji (je, wakala anapatikana na anafuata matarajio ya msingi ya maagizo?), yanayokamilisha mchakato wa tathmini katika Masomo ya 10 na 16. Tazama [tests/README.md](./tests/README.md) kwa uhusiano kati ya katalogi, somo na wakala. Somo la 17 huendeshwa ndani kwa kutumia Foundry Local na halina endpoint inayopangishwa, kwa hivyo huthibitishwa kwa kuendesha notebook yake moja kwa moja.

## Mtindo wa Msimbo

### Kanuni za Python

- **Toleo la Python**: 3.12+
- **Mtindo wa Msimbo**: Fuata kanuni za kawaida za Python PEP 8
- **Notebooks**: Tumia seli za Markdown zilizo wazi kueleza dhana
- **Uingizaji wa moduli**: Panga kwa makundi ya maktaba ya kawaida, moduli za wahusika wengine na moduli za ndani

### Kanuni za Jupyter Notebook

- Jumuisha seli za Markdown zenye maelezo kabla ya seli za msimbo
- Ongeza mifano ya matokeo katika notebooks kwa marejeleo
- Tumia majina ya vigezo yaliyo wazi na yanayolingana na dhana za somo
- Dumisha mpangilio wa utekelezaji wa notebook kwa mfuatano (seli 1 → 2 → 3...)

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

## Kujenga na Kuweka

### Kujenga Nyaraka

Hifadhi hii hutumia Markdown kwa nyaraka:
- Faili za README.md katika kila folda ya somo
- README.md kuu kwenye mzizi wa hifadhi
- Mfumo wa tafsiri otomatiki kupitia GitHub Actions

### CI/Mchakato wa CD

Inapatikana katika `.github/workflows/`:

1. **co-op-translator.yml** - Tafsiri otomatiki kwa lugha zaidi ya 50
2. **welcome-issue.yml** - Huwakaribisha wanaofungua issue mpya
3. **welcome-pr.yml** - Huwakaribisha wachangiaji wapya wa pull request

### Uwekaji

Hii ni hifadhi ya elimu - hakuna mchakato wa uwekaji. Watumiaji:
1. Tengeneza fork au nakala ya hifadhi
2. Endesha notebooks kwenye kifaa chako au katika GitHub Codespaces
3. Jifunze kwa kurekebisha na kujaribu mifano

## Miongozo ya Pull Request

### Kabla ya Kuwasilisha

1. **Jaribu mabadiliko yako:**
   - Endesha notebooks zilizoathiriwa kikamilifu
   - Thibitisha kuwa seli zote zinatekelezwa bila makosa
   - Hakikisha matokeo yanafaa

2. **Masasisho ya nyaraka:**
   - Sasisha README.md ikiwa unaongeza dhana mpya
   - Ongeza maoni katika notebooks kwa msimbo changamano
   - Hakikisha seli za Markdown zinaeleza madhumuni

3. **Mabadiliko ya faili:**
   - Epuka kufanya commit ya faili za `.env` hizi (tumia `.env.example`)
   - Usifanye commit ya saraka za `venv/` au `__pycache__/` hizi
   - Hifadhi matokeo ya notebook yanapoonyesha dhana
   - Ondoa faili za muda na nakala za hifadhi za notebooks (`*-backup.ipynb`)

### Muundo wa Kichwa cha PR

Tumia vichwa vinavyoeleza yaliyomo:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Ukaguzi Unaohitajika

- Notebooks zinapaswa kutekelezwa bila makosa
- Faili za README zinapaswa kuwa wazi na sahihi
- Fuata mifumo ya msimbo iliyopo kwenye hifadhi
- Dumisha ulinganifu na masomo mengine

## Maelezo ya Ziada

### Changamoto za Kawaida

1. **Toleo la Python lisilolingana:**
   - Hakikisha Python 3.12+ inatumika
   - Baadhi ya pakiti huenda zisifanye kazi na matoleo ya zamani
   - Tumia `python3 -m venv` kubainisha toleo la Python waziwazi

2. **Vigezo vya mazingira:**
   - Daima unda `.env` kutoka kwa `.env.example`
   - Usifanye commit ya faili ya `.env` hii (iko katika `.gitignore`)
   - Ingia kwa kutumia `az login` kwa uthibitishaji wa Entra ID bila ufunguo

3. **Migongano ya pakiti:**
   - Tumia mazingira pepe mapya
   - Sakinisha kutoka `requirements.txt` badala ya kusakinisha pakiti moja moja
   - Baadhi ya notebooks zinaweza kuhitaji pakiti za ziada zilizotajwa katika seli zao za Markdown

4. **Huduma za Azure:**
   - Huduma za Azure AI zinahitaji usajili unaotumika
   - Baadhi ya vipengele vinapatikana katika maeneo maalumu pekee
   - Hakikisha modeli yako ya Azure OpenAI iliyowekwa inatumia Responses API

### Njia ya Kujifunza

Mfuatano unaopendekezwa wa masomo:
1. **00-course-setup** - Anza hapa kusanidi mazingira
2. **01-intro-to-ai-agents** - Elewa misingi ya mawakala wa AI
3. **02-explore-agentic-frameworks** - Jifunze kuhusu fremu tofauti za kazi
4. **03-agentic-design-patterns** - Mifumo ya msingi ya usanifu
5. Endelea kupitia masomo yaliyohesabiwa kwa mfuatano

### Uchaguzi wa Fremu ya Kazi

Chagua fremu ya kazi na mazingira ya utekelezaji kulingana na malengo yako:
- **Mifano mingi ya Python ya wingu**: Microsoft Agent Framework (MAF) pamoja na `FoundryChatClient`; `as_agent()` huunda wakala ndani ya mchakato.
- **Isipokuwa**: Baadhi ya mifano huita Azure OpenAI moja kwa moja, na Somo la 17 hutumia Foundry Local. Angalia README ya somo kwa mahitaji yake ya awali.
- **Mawakala wa maagizo upande wa seva** wanahitaji mwito wa wazi wa kuunda toleo la wakala. Kupangisha msimbo wa fremu ya kazi ni hatua tofauti ya uwekaji; tazama Masomo ya 02 na 16.

### Kupata Msaada

- Jiunge na [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Kagua faili za README za masomo kwa mwongozo maalumu
- Angalia [README.md](./README.md) kuu kwa muhtasari wa kozi
- Rejelea [Course Setup](./00-course-setup/README.md) kwa maelekezo ya kina ya usanidi

### Kuchangia

Huu ni mradi wa elimu ulio wazi. Michango inakaribishwa:
- Boresha mifano ya msimbo
- Sahihisha makosa ya uchapaji au makosa mengine
- Ongeza maoni yanayofafanua
- Pendekeza mada mpya za masomo
- Tafsiri kwa lugha za ziada

Tazama [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) kwa mahitaji ya sasa.

## Muktadha Mahususi wa Mradi

### Usaidizi wa Lugha Nyingi

Hifadhi hii hutumia mfumo wa tafsiri otomatiki:
- Lugha zaidi ya 50 zinatumika
- Tafsiri ziko katika `/translations/<lang-code>/` saraka
- Mtiririko wa kazi wa GitHub Actions hushughulikia masasisho ya tafsiri
- Faili za chanzo ziko kwa Kiingereza kwenye mzizi wa hifadhi

### Muundo wa Somo

Kila somo hufuata muundo unaofanana:
1. Picha ndogo ya video yenye kiungo
2. Maudhui ya somo yaliyoandikwa (README.md)
3. Mifano ya msimbo katika fremu kadhaa za kazi
4. Malengo ya kujifunza na mahitaji ya awali
5. Viungo vya nyenzo za ziada za kujifunzia

### Majina ya Mifano ya Msimbo

Muundo: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Somo la 1, MAF Python
- `14-sequential.ipynb` - Somo la 14, mifumo ya hali ya juu ya MAF
- `16-python-agent-framework.ipynb` - Somo la 16, wakala wa msaada kwa wateja wa uzalishaji
- `17-local-agent-foundry-local.ipynb` - Somo la 17, wakala wa ndani mwenye Foundry Local + Qwen

### Saraka Maalumu

- `translated_images/` - Picha zilizobadilishwa kwa lugha za tafsiri
- `images/` - Picha asilia za maudhui ya Kiingereza
- `.devcontainer/` - Usanidi wa kontena la uendelezaji la VS Code
- `.github/` - Mitiririko ya kazi na violezo vya GitHub Actions

### Vitegemezi

Pakiti kuu kutoka `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework na miunganisho ya kozi
- `azure-ai-projects` - Miradi ya Microsoft Foundry na matoleo ya mawakala
- `azure-identity` - Uthibitishaji wa Azure (AzureCliCredential)
- `azure-search-documents` - Muunganisho wa Azure AI Search
- `mcp[cli]` - Usaidizi wa Model Context Protocol

Wateja wa hiari wa A2A wa mbali hutumia `agent-framework-a2a` na `a2a-sdk`, zenye matoleo yaliyobainishwa kando katika `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->