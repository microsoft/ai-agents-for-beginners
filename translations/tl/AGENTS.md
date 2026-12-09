# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Naglalaman ang repositoryong ito ng “AI Agents for Beginners” — isang komprehensibong kursong pang-edukasyon na nagtuturo ng lahat ng kailangan para makabuo ng mga AI Agent. Binubuo ang kurso ng 18 aralin (na may numerong 00-18) na sumasaklaw sa mga pundasyon, pattern ng disenyo, framework, pag-deploy sa produksyon, mga lokal na/agent sa device, at seguridad ng mga AI agent.

**Mga Pangunahing Teknolohiya:**
- Python 3.12+
- Mga Jupyter Notebook para sa interaktibong pag-aaral
- Mga AI Framework: Microsoft Agent Framework (MAF)
- Plataporma ng cloud: Microsoft Foundry at Microsoft Foundry Agent Service

**Arkitektura:**
- Istrukturang batay sa aralin (Mga direktoryong 00-18)
- Bawat aralin ay naglalaman ng: dokumentasyon ng README, mga sample ng code (mga Jupyter notebook), at mga larawan
- Suporta sa maraming wika sa pamamagitan ng awtomatikong sistema ng pagsasalin
- Mga Python notebook sa iba’t ibang aralin, na pangunahing gumagamit ng Microsoft Agent Framework para sa mga halimbawa sa cloud, maliban sa mga eksepsiyong partikular sa provider at lokal na runtime

## Mga Utos sa Pag-setup

### Mga Kinakailangan
- Python 3.12 o mas bago
- Subscription sa Azure (para sa Microsoft Foundry)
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

Para sa **opsyonal na integrasyon ng paghahanap sa Aralin 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service endpoint
- `AZURE_SEARCH_API_KEY` - Susi ng query para sa umiiral na index. Gumagamit ng data sa memorya ang Python notebook ng Aralin 05.

Pag-authenticate: Patakbuhin ang `az login` bago patakbuhin ang mga notebook (gumagamit ng `AzureCliCredential`).

## Daloy ng Trabaho sa Pag-develop

### Pagpapatakbo ng mga Jupyter Notebook

Naglalaman ang bawat aralin ng maraming Jupyter notebook para sa iba’t ibang framework:

1. **Simulan ang Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pumunta sa direktoryo ng aralin** (hal., `01-intro-to-ai-agents/code_samples/`)

3. **Buksan at patakbuhin ang mga notebook:**
   - `*-python-agent-framework.ipynb` - Gamit ang Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Gamit ang Microsoft Agent Framework (.NET)

### Paggamit ng Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Nangangailangan ng subscription sa Azure
- Gumagamit ng `FoundryChatClient` para sa Responses API ng proyekto; `as_agent()` lumilikha ng agent na tumatakbo sa proseso, hindi ng resource sa portal.
- Handa para sa produksyon, na may built-in na obserbabilidad
- Pattern ng file: `*-python-agent-framework.ipynb`

## Mga Tagubilin sa Pagsubok

Isa itong repositoryong pang-edukasyon na may halimbawang code, hindi code para sa produksyon na may mga awtomatikong pagsubok. Para matiyak na maayos ang iyong setup at mga pagbabago:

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

3. **Tiyakin ang mga variable ng kapaligiran:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Pagpapatakbo ng mga Indibidwal na Notebook

Buksan ang mga notebook sa Jupyter at patakbuhin nang sunod-sunod ang mga cell. Sariling-sapat ang bawat notebook at naglalaman ito ng:
- Mga pahayag ng import
- Pag-load ng configuration
- Mga halimbawa ng implementasyon ng agent
- Mga inaasahang output sa mga Markdown cell

### Smoke Test para sa mga Na-deploy na Agent

Para sa mga araling dine-deploy ang agent bilang naka-host na agent sa Microsoft Foundry (01, 04, 05, 16), may kasamang mga katalogo ng smoke test ang repository sa `tests/` na pinapatakbo ng `.github/workflows/smoke-test.yml` workflow gamit ang [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action. Mga magagaan itong pagsusuri pagkatapos mag-deploy (naaabot ba ang agent at sumusunod ba ito sa mga pangunahing inaasahan sa prompt?), na pandagdag sa pipeline ng pagsusuri sa Aralin 10 at 16. Tingnan ang [README ng/tests](./tests/README.md) para sa pagmamapa mula katalogo tungo sa aralin at agent. Tumatakbo nang lokal ang Aralin 17 gamit ang Foundry Local at wala itong naka-host na endpoint, kaya sinusuri ito sa pamamagitan ng direktang pagpapatakbo ng notebook nito.

## Estilo ng Code

### Mga Kumbensiyon sa Python

- **Bersyon ng Python**: 3.12+
- **Estilo ng Code**: Sundin ang mga karaniwang kumbensiyon ng Python PEP 8
- **Mga Notebook**: Gumamit ng malinaw na mga Markdown cell para ipaliwanag ang mga konsepto
- **Mga Import**: Pangkatin ang mga import ayon sa standard library, third-party, at lokal na import

### Mga Kumbensiyon sa Jupyter Notebook

- Maglagay ng mapaglarawang mga Markdown cell bago ang mga code cell
- Magdagdag ng mga halimbawa ng output sa mga notebook bilang sanggunian
- Gumamit ng malinaw na mga pangalan ng variable na tumutugma sa mga konsepto ng aralin
- Panatilihing sunod-sunod ang pagkakasunod ng pagpapatakbo ng notebook (cell 1 → 2 → 3...)

### Pag-aayos ng mga File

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
- Pangunahing README.md sa ugat ng repository
- Awtomatikong sistema ng pagsasalin gamit ang GitHub Actions

### CI/Pipeline ng CD

Matatagpuan sa `.github/workflows/`:

1. **co-op-translator.yml** - Awtomatikong pagsasalin sa mahigit 50 wika
2. **welcome-issue.yml** - Bumubuo ng pagbati para sa mga bagong gumawa ng issue
3. **welcome-pr.yml** - Bumubuo ng pagbati para sa mga bagong contributor ng pull request

### Pag-deploy

Isa itong repositoryong pang-edukasyon — walang proseso ng pag-deploy. Maaaring:
1. I-fork o i-clone ang repository
2. Patakbuhin ang mga notebook nang lokal o sa GitHub Codespaces
3. Matuto sa pamamagitan ng pagbabago at pag-eeksperimento sa mga halimbawa

## Mga Alituntunin sa Pull Request

### Bago Magsumite

1. **Subukan ang iyong mga pagbabago:**
   - Patakbuhin nang buo ang mga apektadong notebook
   - Tiyaking walang error kapag pinapatakbo ang lahat ng cell
   - Tiyaking angkop ang mga output

2. **Mga update sa dokumentasyon:**
   - I-update ang README.md kung may idinaragdag na mga bagong konsepto
   - Magdagdag ng mga komento sa mga notebook para sa masalimuot na code
   - Tiyaking ipinapaliwanag ng mga Markdown cell ang layunin

3. **Mga pagbabago sa file:**
   - Iwasang i-commit ang `.env` mga file (gamitin ang `.env.example`)
   - Huwag i-commit ang `venv/` o `__pycache__/` mga direktoryo
   - Panatilihin ang mga output ng notebook kapag ipinapakita ng mga ito ang mga konsepto
   - Alisin ang mga pansamantalang file at backup na notebook (`*-backup.ipynb`)

### Format ng Pamagat ng PR

Gumamit ng mga mapaglarawang pamagat:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Mga Kinakailangang Pagsusuri

- Dapat tumakbo nang walang error ang mga notebook
- Dapat malinaw at tama ang mga README file
- Sundin ang mga umiiral na pattern ng code sa repository
- Panatilihin ang pagkakapare-pareho sa iba pang mga aralin

## Mga Karagdagang Tala

### Mga Karaniwang Suliranin

1. **Hindi tugmang bersyon ng Python:**
   - Tiyaking Python 3.12+ ang ginagamit
   - Maaaring hindi gumana ang ilang package sa mas lumang mga bersyon
   - Gamitin ang `python3 -m venv` para tahasang tukuyin ang bersyon ng Python

2. **Mga variable ng kapaligiran:**
   - Palaging gumawa ng `.env` mula sa `.env.example`
   - Huwag i-commit ang `.env` file (nasa `.gitignore`)
   - Mag-sign in gamit ang `az login` para sa Entra ID authentication na walang key

3. **Mga salungatan sa package:**
   - Gumamit ng bagong virtual environment
   - Mag-install mula sa `requirements.txt` sa halip na mag-install ng mga indibidwal na package
   - Maaaring mangailangan ang ilang notebook ng mga karagdagang package na binanggit sa mga Markdown cell nito

4. **Mga serbisyo ng Azure:**
   - Nangangailangan ng aktibong subscription ang mga serbisyo ng Azure AI
   - Nakadepende sa rehiyon ang ilang feature
   - Tiyaking sinusuportahan ng deployment ng iyong modelo sa Azure OpenAI ang Responses API

### Landas ng Pag-aaral

Inirerekomendang pagkakasunod-sunod ng mga aralin:
1. **00-course-setup** - Dito magsimula para i-set up ang kapaligiran
2. **01-intro-to-ai-agents** - Unawain ang mga pundasyon ng AI agent
3. **02-explore-agentic-frameworks** - Alamin ang tungkol sa iba’t ibang framework
4. **03-agentic-design-patterns** - Mga pangunahing pattern ng disenyo
5. Magpatuloy nang sunod-sunod sa mga araling may numero

### Pagpili ng Framework

Piliin ang framework at runtime batay sa iyong mga layunin:
- **Karamihan sa mga halimbawa ng cloud sa Python**: Microsoft Agent Framework (MAF) na may `FoundryChatClient`; `as_agent()` lumilikha ng agent na tumatakbo sa proseso.
- **Mga Eksepsiyon**: May ilang sample na direktang tumatawag sa Azure OpenAI, at gumagamit ang Aralin 17 ng Foundry Local. Tingnan ang README ng aralin para sa mga kinakailangan nito.
- **Mga prompt agent sa server** nangangailangan ng tahasang pagtawag para gumawa ng bersyon ng agent. Hiwalay na hakbang sa pag-deploy ang pag-host ng framework code; tingnan ang Aralin 02 at 16.

### Paghingi ng Tulong

- Sumali sa [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Basahin ang mga README file ng aralin para sa partikular na gabay
- Tingnan ang pangunahing [README.md](./README.md) para sa pangkalahatang-ideya ng kurso
- Sumangguni sa [Course Setup](./00-course-setup/README.md) para sa detalyadong mga tagubilin sa pag-setup

### Pag-aambag

Isa itong bukas na proyektong pang-edukasyon. Tinatanggap ang mga kontribusyon:
- Pagandahin ang mga halimbawa ng code
- Itama ang mga typographical error o pagkakamali
- Magdagdag ng mga komentong nagbibigay-linaw
- Magmungkahi ng mga bagong paksa para sa aralin
- Isalin sa mga karagdagang wika

Tingnan ang [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) para sa mga kasalukuyang pangangailangan.

## Kontekstong Partikular sa Proyekto

### Suporta sa Maraming Wika

Gumagamit ang repositoryong ito ng awtomatikong sistema ng pagsasalin:
- Sinusuportahan ang mahigit 50 wika
- Mga salin sa mga direktoryong `/translations/<lang-code>/` directories
- Pinangangasiwaan ng workflow ng GitHub Actions ang mga update sa pagsasalin
- Nasa Ingles ang mga source file sa ugat ng repository

### Istruktura ng Aralin

Sinusunod ng bawat aralin ang pare-parehong pattern:
1. Thumbnail ng video na may link
2. Nakasulat na nilalaman ng aralin (README.md)
3. Mga sample ng code sa maraming framework
4. Mga layunin sa pag-aaral at mga kinakailangan
5. Mga karagdagang mapagkukunan sa pag-aaral na may mga link

### Pagpapangalan sa mga Sample ng Code

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Aralin 1, MAF Python
- `14-sequential.ipynb` - Aralin 14, mga advanced na pattern ng MAF
- `16-python-agent-framework.ipynb` - Aralin 16, agent para sa suporta sa customer na handa para sa produksyon
- `17-local-agent-foundry-local.ipynb` - Aralin 17, lokal na agent na gumagamit ng Foundry Local + Qwen

### Mga Espesyal na Direktoryo

- `translated_images/` - Mga larawang naka-localize para sa mga salin
- `images/` - Mga orihinal na larawan para sa nilalamang Ingles
- `.devcontainer/` - Configuration ng development container ng VS Code
- `.github/` - Mga workflow at template ng GitHub Actions

### Mga Dependency

Mga pangunahing package mula sa `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework at mga integrasyon ng kurso
- `azure-ai-projects` - Mga proyekto sa Microsoft Foundry at mga bersyon ng agent
- `azure-identity` - Authentication ng Azure (AzureCliCredential)
- `azure-search-documents` - Integrasyon ng Azure AI Search
- `mcp[cli]` - Suporta sa Model Context Protocol

Gumagamit ang mga opsyonal na remote A2A client ng `agent-framework-a2a` at `a2a-sdk`, na naka-pin nang magkahiwalay sa `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->