# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Nilalaman ng repositoryong ito ang “AI Agents for Beginners” — isang komprehensibong kursong pang-edukasyon na nagtuturo ng lahat ng kailangang malaman upang bumuo ng mga AI Agent. Binubuo ang kurso ng 18 aralin (na may bilang na 00-18) na sumasaklaw sa mga batayan, pattern sa disenyo, framework, pag-deploy sa produksyon, lokal/na mga agent sa device, at seguridad ng mga AI agent.

**Mga Pangunahing Teknolohiya:**
- Python 3.12+
- Mga Jupyter Notebook para sa interaktibong pagkatuto
- Mga AI Framework: Microsoft Agent Framework (MAF)
- Cloud platform: Microsoft Foundry at Microsoft Foundry Agent Service

**Arkitektura:**
- Istruktura batay sa mga aralin (Mga direktoryong 00-18)
- Naglalaman ang bawat aralin ng: dokumentasyon sa README, mga halimbawang code (mga Jupyter notebook), at mga larawan
- Suporta sa maraming wika sa pamamagitan ng awtomatikong sistema ng pagsasalin
- Mga Python notebook sa kabuuan ng mga aralin, na pangunahing gumagamit ng Microsoft Agent Framework para sa mga halimbawa sa cloud, bukod sa mga eksepsiyong partikular sa provider at lokal na runtime

## Mga Utos sa Pag-setup

### Mga Kinakailangan
- Python 3.12 o mas bago
- Azure subscription (para sa Microsoft Foundry)
- Naka-install at naka-authenticate ang Azure CLI (`az login`)

### Paunang Pag-setup

1. **I-clone o i-fork ang repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Gumawa at i-activate ang virtual environment ng Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **I-install ang mga dependency:**
   ```bash
   pip install -r requirements.txt
   ```

4. **I-set up ang mga variable ng kapaligiran:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Mga Kinakailangang Variable ng Kapaligiran

Para sa **Microsoft Foundry** (Kinakailangan):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpoint ng proyekto sa Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Pangalan ng deployment ng modelo (hal., gpt-5-mini)

Para sa **opsyonal na integrasyon sa paghahanap sa Aralin 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) endpoint ng serbisyo
- `AZURE_SEARCH_API_KEY` - Query key para sa isang kasalukuyang index. Gumagamit ng data na nasa memorya ang Python notebook ng Aralin 05.

Pag-authenticate: Patakbuhin ang `az login` bago patakbuhin ang mga notebook (gumagamit ng `AzureCliCredential`).

## Proseso ng Pag-develop

### Pagpapatakbo ng mga Jupyter Notebook

Naglalaman ang bawat aralin ng maraming Jupyter notebook para sa iba't ibang framework:

1. **Simulan ang Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pumunta sa direktoryo ng aralin** (hal., `01-intro-to-ai-agents/code_samples/`)

3. **Magbukas at magpatakbo ng mga notebook:**
   - `*-python-agent-framework.ipynb` - Gamit ang Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Gamit ang Microsoft Agent Framework (.NET)

### Paggamit ng Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Nangangailangan ng Azure subscription
- Gumagamit ng `FoundryChatClient` para sa Responses API ng proyekto; `as_agent()` lumilikha ng agent na tumatakbo sa loob ng proseso, hindi ng resource sa portal.
- Handa para sa produksyon at may built-in na observability
- Pattern ng file: `*-python-agent-framework.ipynb`

## Mga Tagubilin sa Pagsubok

Isa itong repositoryong pang-edukasyon na may halimbawang code sa halip na code para sa produksyon na may mga awtomatikong pagsubok. Upang beripikahin ang iyong pag-setup at mga pagbabago:

### Manu-manong Pagsubok

1. **Subukan ang kapaligiran ng Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Subukan ang pagpapatakbo ng notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Beripikahin ang mga variable ng kapaligiran:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Pagpapatakbo ng mga Indibidwal na Notebook

Magbukas ng mga notebook sa Jupyter at patakbuhin ang mga cell nang sunod-sunod. Nasa sarili nitong notebook ang bawat aralin at kasama rito ang:
- Mga pahayag sa pag-import
- Pag-load ng configuration
- Mga halimbawang implementasyon ng agent
- Mga inaasahang output sa mga Markdown cell

### Smoke Test ng mga Na-deploy na Agent

Para sa mga araling dine-deploy ang isang agent bilang naka-host na agent sa Microsoft Foundry (01, 04, 05, 16), may kasamang mga katalogo ng smoke test ang repo sa `tests/` na pinapatakbo ng workflow na `.github/workflows/smoke-test.yml` sa pamamagitan ng [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) aksyon. Magaan itong pagsusuri pagkatapos ng deployment (naaabot ba ang agent at nasusunod ba nito ang mga pangunahing inaasahan sa prompt?), na umaakma sa pipeline ng pagsusuri sa mga Aralin 10 at 16. Tingnan ang [mga pagsubok/README.md](./tests/README.md) para sa pagtutugma ng katalogo, aralin, at agent. Tumatakbo nang lokal ang Aralin 17 gamit ang Foundry Local at wala itong naka-host na endpoint, kaya beripikahin ito sa pamamagitan ng direktang pagpapatakbo sa notebook nito.

## Estilo ng Code

### Mga Kumbensiyon sa Python

- **Bersyon ng Python**: 3.12+
- **Estilo ng Code**: Sundin ang mga karaniwang kumbensiyon ng Python PEP 8
- **Mga Notebook**: Gumamit ng malinaw na mga Markdown cell upang ipaliwanag ang mga konsepto
- **Mga Pag-import**: Pangkatin ayon sa mga pag-import mula sa standard library, third-party, at lokal na module

### Mga Kumbensiyon sa Jupyter Notebook

- Magsama ng mapaglarawang mga Markdown cell bago ang mga code cell
- Magdagdag ng mga halimbawa ng output sa mga notebook bilang sanggunian
- Gumamit ng malinaw na mga pangalan ng variable na tumutugma sa mga konsepto ng aralin
- Panatilihing sunod-sunod ang pagkakasunod ng pagpapatakbo ng notebook (cell 1 → 2 → 3...)

### Organisasyon ng File

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Pagbuo at Pag-deploy

### Pagbuo ng Dokumentasyon

Markdown ang ginagamit ng repositoryong ito para sa dokumentasyon:
- Mga README.md file sa bawat folder ng aralin
- Pangunahing README.md sa root ng repository
- Awtomatikong sistema ng pagsasalin sa pamamagitan ng GitHub Actions

### CI/Pipeline ng CD

Matatagpuan sa `.github/workflows/`:

1. **co-op-translator.yml** - Awtomatikong pagsasalin sa mahigit 50 wika
2. **welcome-issue.yml** - Nagbibigay ng pagbati sa mga bagong gumawa ng issue
3. **welcome-pr.yml** - Nagbibigay ng pagbati sa mga bagong contributor ng pull request

### Pag-deploy

Isa itong repositoryong pang-edukasyon — walang proseso ng pag-deploy. Maaaring:
1. I-fork o i-clone ang repository
2. Patakbuhin ang mga notebook nang lokal o sa GitHub Codespaces
3. Matuto sa pamamagitan ng pagbabago at pag-eeksperimento sa mga halimbawa

## Mga Alituntunin sa Pull Request

### Bago Magsumite

1. **Subukan ang iyong mga pagbabago:**
   - Patakbuhin nang buo ang mga apektadong notebook
   - Tiyaking tumatakbo ang lahat ng cell nang walang error
   - Tiyaking angkop ang mga output

2. **Mga update sa dokumentasyon:**
   - I-update ang README.md kung magdaragdag ng mga bagong konsepto
   - Magdagdag ng mga komento sa mga notebook para sa masalimuot na code
   - Tiyaking ipinapaliwanag ng mga Markdown cell ang layunin

3. **Mga pagbabago sa file:**
   - Iwasang mag-commit ng `.env` mga file (gamitin ang `.env.example`)
   - Huwag i-commit ang `venv/` o `__pycache__/` mga direktoryo
   - Panatilihin ang mga output ng notebook kapag ipinapakita ng mga ito ang mga konsepto
   - Alisin ang mga pansamantalang file at backup na notebook (`*-backup.ipynb`)

### Format ng Pamagat ng PR

Gumamit ng mga pamagat na naglalarawan:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Mga Kinakailangang Pagsusuri

- Dapat tumakbo nang walang error ang mga notebook
- Dapat malinaw at tumpak ang mga README file
- Sundin ang mga kasalukuyang pattern ng code sa repository
- Panatilihin ang pagkakapare-pareho sa iba pang mga aralin

## Mga Karagdagang Tala

### Mga Karaniwang Suliranin

1. **Hindi tugmang bersyon ng Python:**
   - Tiyaking Python 3.12+ ang ginagamit
   - Maaaring hindi gumana ang ilang package sa mas lumang mga bersyon
   - Gamitin ang `python3 -m venv` upang tahasang tukuyin ang bersyon ng Python

2. **Mga variable ng kapaligiran:**
   - Palaging gumawa ng `.env` mula sa `.env.example`
   - Huwag i-commit ang `.env` file (nasa loob ito ng `.gitignore`)
   - Mag-sign in gamit ang `az login` para sa pagpapatotoo sa Entra ID nang walang key

3. **Mga salungatan sa package:**
   - Gumamit ng bagong virtual environment
   - Mag-install mula sa `requirements.txt` sa halip na mag-install ng mga indibidwal na package
   - Maaaring mangailangan ang ilang notebook ng mga karagdagang package na binanggit sa mga Markdown cell ng mga ito

4. **Mga serbisyo ng Azure:**
   - Nangangailangan ng aktibong subscription ang mga serbisyo ng Azure AI
   - Nakadepende sa rehiyon ang ilang feature
   - Tiyaking sinusuportahan ng deployment ng modelo ng Azure OpenAI mo ang Responses API

### Landas ng Pagkatuto

Inirerekomendang pagkakasunod-sunod ng pag-aaral sa mga aralin:
1. **00-course-setup** - Magsimula rito para i-setup ang kapaligiran
2. **01-intro-to-ai-agents** - Unawain ang mga batayan ng AI agent
3. **02-explore-agentic-frameworks** - Alamin ang iba't ibang framework
4. **03-agentic-design-patterns** - Mga pangunahing pattern sa disenyo
5. Magpatuloy nang sunod-sunod sa mga araling may numero

### Pagpili ng Framework

Piliin ang framework at runtime batay sa iyong mga layunin:
- **Karamihan sa mga halimbawa ng Python sa cloud**: Microsoft Agent Framework (MAF) na may `FoundryChatClient`; `as_agent()` ay lumilikha ng agent na tumatakbo sa loob ng proseso.
- **Mga Eksepsiyon**: Direktang tumatawag sa Azure OpenAI ang ilang halimbawa, at gumagamit ng Foundry Local ang Aralin 17. Tingnan ang README ng aralin para sa mga kinakailangan nito.
- **Mga prompt agent sa panig ng server** na nangangailangan ng tahasang pagtawag para gumawa ng bersyon ng agent. Hiwalay na hakbang sa pag-deploy ang pagho-host ng code ng framework; tingnan ang mga Aralin 02 at 16.

### Paghingi ng Tulong

- Sumali sa [Discord Community ng Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Tingnan ang mga README file ng aralin para sa partikular na gabay
- Tingnan ang pangunahing [README.md](./README.md) para sa pangkalahatang-ideya ng kurso
- Sumangguni sa [Pag-setup ng Kurso](./00-course-setup/README.md) para sa detalyadong mga tagubilin sa pag-setup

### Pag-aambag

Isa itong bukas na proyektong pang-edukasyon. Malugod na tinatanggap ang mga ambag:
- Pagandahin ang mga halimbawa ng code
- Itama ang mga typo o error
- Magdagdag ng mga komentong nagbibigay-linaw
- Magmungkahi ng mga bagong paksa para sa aralin
- Isalin sa iba pang mga wika

Tingnan ang [Mga Isyu sa GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) para sa mga kasalukuyang pangangailangan.

## Kontekstong Partikular sa Proyekto

### Suporta sa Maraming Wika

Gumagamit ang repositoryong ito ng awtomatikong sistema ng pagsasalin:
- Sinusuportahan ang mahigit 50 wika
- Mga pagsasalin sa mga direktoryong `/translations/<lang-code>/` direktoryo
- Pinangangasiwaan ng workflow ng GitHub Actions ang mga update sa pagsasalin
- Nasa Ingles ang mga source file sa root ng repository

### Istruktura ng Aralin

May pare-parehong pattern ang bawat aralin:
1. Thumbnail ng video na may link
2. Nakasulat na nilalaman ng aralin (README.md)
3. Mga halimbawa ng code sa maraming framework
4. Mga layunin sa pagkatuto at mga kinakailangan
5. Mga karagdagang mapagkukunan sa pagkatuto na may link

### Pagpapangalan sa mga Halimbawang Code

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Aralin 1, MAF Python
- `14-sequential.ipynb` - Aralin 14, mga advanced na pattern sa MAF
- `16-python-agent-framework.ipynb` - Aralin 16, agent para sa suporta sa customer sa produksyon
- `17-local-agent-foundry-local.ipynb` - Aralin 17, lokal na agent na may Foundry Local + Qwen

### Mga Espesyal na Direktoryo

- `translated_images/` - Mga naka-localize na larawan para sa mga pagsasalin
- `images/` - Mga orihinal na larawan para sa nilalamang Ingles
- `.devcontainer/` - Configuration ng development container ng VS Code
- `.github/` - Mga workflow at template ng GitHub Actions

### Mga Dependency

Mga pangunahing package mula sa `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework at mga integrasyon ng kurso
- `azure-ai-projects` - Mga proyekto sa Microsoft Foundry at mga bersyon ng agent
- `azure-identity` - Pagpapatotoo sa Azure (AzureCliCredential)
- `azure-search-documents` - Integrasyon sa Azure AI Search
- `mcp[cli]` - Suporta sa Model Context Protocol

Gumagamit ang mga opsyonal na remote A2A client ng `agent-framework-a2a` at `a2a-sdk`, na hiwalay na naka-pin sa `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->