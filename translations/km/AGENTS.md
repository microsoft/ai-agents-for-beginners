# AGENTS.md

## ទិដ្ឋភាពទូទៅនៃគម្រោង

ឃ្លាំងកូដនេះមាន «AI Agents for Beginners» ដែលជាវគ្គសិក្សាអប់រំដ៏ទូលំទូលាយ បង្រៀនអ្វីៗទាំងអស់ដែលចាំបាច់សម្រាប់បង្កើត AI Agents។ វគ្គសិក្សានេះមានមេរៀនចំនួន 18 (ដែលមានលេខរៀង 00-18) គ្របដណ្តប់លើមូលដ្ឋាន គំរូរចនា ក្របខណ្ឌ ការដាក់ឱ្យប្រើក្នុងផលិតកម្ម ភ្នាក់ងារក្នុងស្រុក/លើឧបករណ៍ និងសុវត្ថិភាពរបស់ AI agents។

**បច្ចេកវិទ្យាសំខាន់ៗ:**
- Python 3.12+
- Jupyter Notebooks សម្រាប់ការរៀនអន្តរកម្ម
- ក្របខណ្ឌ AI៖ Microsoft Agent Framework (MAF)
- វេទិកា Cloud៖ Microsoft Foundry និង Microsoft Foundry Agent Service

**ស្ថាបត្យកម្ម:**
- រចនាសម្ព័ន្ធផ្អែកលើមេរៀន (ថត 00-18)
- មេរៀននីមួយៗមាន៖ ឯកសារ README គំរូកូដ (Jupyter notebooks)និងរូបភាព
- គាំទ្រច្រើនភាសាតាមរយៈប្រព័ន្ធបកប្រែស្វ័យប្រវត្តិ
- មាន Python notebooks នៅទូទាំងមេរៀន ដែលភាគច្រើនប្រើ Microsoft Agent Framework សម្រាប់ឧទាហរណ៍លើ cloud ដោយមានករណីលើកលែងជាក់លាក់តាម provider និង runtime ក្នុងស្រុក

## ពាក្យបញ្ជារៀបចំ

### តម្រូវការជាមុន
- Python 3.12 ឬខ្ពស់ជាងនេះ
- ការជាវ Azure (សម្រាប់ Microsoft Foundry)
- បានដំឡើង និងផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Azure CLI (`az login`)

### ការរៀបចំដំបូង

1. **ក្លូន ឬបង្កើត fork នៃឃ្លាំងកូដ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **បង្កើត និងធ្វើឱ្យសកម្មបរិស្ថាននិម្មិត Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **ដំឡើងភាពអាស្រ័យ:**
   ```bash
   pip install -r requirements.txt
   ```

4. **រៀបចំអថេរបរិស្ថាន:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### អថេរបរិស្ថានដែលត្រូវការ

សម្រាប់ **Microsoft Foundry** (ត្រូវការ):
- `AZURE_AI_PROJECT_ENDPOINT` - ចំណុចបញ្ចប់គម្រោង Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ឈ្មោះការដាក់ពង្រាយម៉ូដែល (ឧ. gpt-5-mini)

សម្រាប់ **ការរួមបញ្ចូលស្វែងរកដែលជាជម្រើសក្នុងមេរៀន 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ចំណុចបញ្ចប់សេវា
- `AZURE_SEARCH_API_KEY` - សោសំណួរសម្រាប់ index ដែលមានស្រាប់។ Python notebook ក្នុងមេរៀន 05 ប្រើទិន្នន័យក្នុងអង្គចងចាំ។

ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ៖ ដំណើរការ `az login` មុនពេលដំណើរការ notebooks (ប្រើ `AzureCliCredential`).

## លំហូរការងារអភិវឌ្ឍន៍

### ដំណើរការ Jupyter Notebooks

មេរៀននីមួយៗមាន Jupyter notebooks ច្រើន សម្រាប់ក្របខណ្ឌផ្សេងៗ៖

1. **ចាប់ផ្តើម Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **ចូលទៅកាន់ថតមេរៀន** (ឧ. `01-intro-to-ai-agents/code_samples/`)

3. **បើក និងដំណើរការ notebooks:**
   - `*-python-agent-framework.ipynb` - ប្រើ Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - ប្រើ Microsoft Agent Framework (.NET)

### ធ្វើការជាមួយ Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- តម្រូវឱ្យមានការជាវ Azure
- ប្រើ `FoundryChatClient` សម្រាប់ Responses API របស់គម្រោង; `as_agent()` បង្កើត agent ក្នុងដំណើរការ មិនមែនធនធាននៅលើ portal ទេ។
- រួចរាល់សម្រាប់ផលិតកម្ម និងមានសមត្ថភាពសង្កេតការណ៍ជាស្រេច
- លំនាំឈ្មោះឯកសារ៖ `*-python-agent-framework.ipynb`

## សេចក្តីណែនាំអំពីការធ្វើតេស្ត

នេះជាឃ្លាំងកូដអប់រំដែលមានកូដឧទាហរណ៍ មិនមែនកូដផលិតកម្មដែលមានការធ្វើតេស្តស្វ័យប្រវត្តិទេ។ ដើម្បីផ្ទៀងផ្ទាត់ការរៀបចំ និងការផ្លាស់ប្តូររបស់អ្នក៖

### ការធ្វើតេស្តដោយដៃ

1. **សាកល្បងបរិស្ថាន Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **សាកល្បងដំណើរការ notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ផ្ទៀងផ្ទាត់អថេរបរិស្ថាន:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### ដំណើរការ Notebooks នីមួយៗ

បើក notebooks ក្នុង Jupyter ហើយប្រតិបត្តិក្រឡាជាបន្តបន្ទាប់។ Notebook នីមួយៗអាចដំណើរការដោយឯករាជ្យ និងមាន៖
- សេចក្តីថ្លែងការណ៍នាំចូល
- ការផ្ទុកការកំណត់រចនាសម្ព័ន្ធ
- ការអនុវត្ត agent ឧទាហរណ៍
- លទ្ធផលរំពឹងទុកក្នុងក្រឡា markdown

### ការធ្វើតេស្តរហ័សលើ Agents ដែលបានដាក់ឱ្យប្រើ

សម្រាប់មេរៀនដែល agent ត្រូវបានដាក់ឱ្យប្រើជាភ្នាក់ងារដែលបង្ហោះដោយ Microsoft Foundry (01, 04, 05, 16)នោះ ឃ្លាំងកូដនេះមានបញ្ជីកាតាឡុកតេស្តរហ័សនៅក្នុង `tests/` ដែលត្រូវបានដំណើរការដោយ `.github/workflows/smoke-test.yml` workflow តាមរយៈ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action។ ទាំងនេះជាច្រកត្រួតពិនិត្យស្រាលៗក្រោយការដាក់ឱ្យប្រើ (តើ agent អាចចូលប្រើបាន និងធ្វើតាមការរំពឹងទុកមូលដ្ឋានរបស់ prompt ដែរឬទេ?)ដែលបំពេញបន្ថែមដំណើរការវាយតម្លៃក្នុងមេរៀន 10 និង 16។ សូមមើល [tests/README.md](./tests/README.md) សម្រាប់ការផ្គូផ្គងរវាងកាតាឡុក មេរៀន និង agent។ មេរៀន 17 ដំណើរការក្នុងស្រុកជាមួយ Foundry Local ហើយគ្មាន endpoint ដែលបង្ហោះទេ ដូច្នេះការផ្ទៀងផ្ទាត់ធ្វើឡើងដោយដំណើរការ notebook របស់វាផ្ទាល់។

## រចនាប័ទ្មកូដ

### អនុសញ្ញា Python

- **កំណែ Python**: 3.12+
- **រចនាប័ទ្មកូដ**: អនុវត្តតាមអនុសញ្ញា Python PEP 8 ស្តង់ដារ
- **Notebooks**: ប្រើក្រឡា markdown ច្បាស់លាស់ដើម្បីពន្យល់គោលគំនិត
- **ការនាំចូល**: ដាក់ជាក្រុមតាមបណ្ណាល័យស្តង់ដារ ភាគីទីបី និងការនាំចូលក្នុងស្រុក

### អនុសញ្ញា Jupyter Notebook

- ដាក់បញ្ចូលក្រឡា markdown ដែលពណ៌នាច្បាស់មុនក្រឡាកូដ
- បន្ថែមឧទាហរណ៍លទ្ធផលក្នុង notebooks សម្រាប់ជាឯកសារយោង
- ប្រើឈ្មោះអថេរច្បាស់លាស់ ដែលស្របនឹងគោលគំនិតក្នុងមេរៀន
- រក្សាលំដាប់ដំណើរការ notebook ឱ្យតាមជួរលីនេអ៊ែរ (ក្រឡា 1 → 2 → 3...)

### ការរៀបចំឯកសារ

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## ការស្ថាបនា និងការដាក់ឱ្យប្រើ

### ការស្ថាបនាឯកសារ

ឃ្លាំងកូដនេះប្រើ Markdown សម្រាប់ឯកសារ៖
- ឯកសារ README.md នៅក្នុងថតមេរៀននីមួយៗ
- README.md ចម្បងនៅឫសឃ្លាំងកូដ
- ប្រព័ន្ធបកប្រែស្វ័យប្រវត្តិតាមរយៈ GitHub Actions

### CI/បំពង់ CD

ស្ថិតនៅក្នុង `.github/workflows/`:

1. **co-op-translator.yml** - បកប្រែដោយស្វ័យប្រវត្តិទៅជាង 50 ភាសា
2. **welcome-issue.yml** - ស្វាគមន៍អ្នកបង្កើត issue ថ្មី
3. **welcome-pr.yml** - ស្វាគមន៍អ្នករួមចំណែកបង្កើត pull request ថ្មី

### ការដាក់ឱ្យប្រើ

នេះជាឃ្លាំងកូដអប់រំ ដូច្នេះគ្មានដំណើរការដាក់ឱ្យប្រើទេ។ អ្នកប្រើអាច៖
1. បង្កើត fork ឬក្លូនឃ្លាំងកូដ
2. ដំណើរការ notebooks ក្នុងមូលដ្ឋាន ឬក្នុង GitHub Codespaces
3. រៀនដោយកែប្រែ និងពិសោធន៍ជាមួយឧទាហរណ៍

## គោលការណ៍សម្រាប់ Pull Request

### មុនពេលដាក់ស្នើ

1. **សាកល្បងការផ្លាស់ប្តូររបស់អ្នក:**
   - ដំណើរការ notebooks ដែលរងផលប៉ះពាល់ឱ្យបានពេញលេញ
   - ផ្ទៀងផ្ទាត់ថាក្រឡាទាំងអស់ដំណើរការដោយគ្មានកំហុស
   - ពិនិត្យថាលទ្ធផលសមស្រប

2. **បច្ចុប្បន្នភាពឯកសារ:**
   - ធ្វើបច្ចុប្បន្នភាព README.md ប្រសិនបើបន្ថែមគោលគំនិតថ្មី
   - បន្ថែមមតិយោបល់ក្នុង notebooks សម្រាប់កូដស្មុគស្មាញ
   - ធានាថាក្រឡា markdown ពន្យល់ពីគោលបំណង

3. **ការផ្លាស់ប្តូរឯកសារ:**
   - ជៀសវាងការដាក់ commit `.env` ឯកសារ (ប្រើ `.env.example`)
   - កុំដាក់ commit `venv/` ឬ `__pycache__/` ថត
   - រក្សាទុកលទ្ធផល notebook នៅពេលវាបង្ហាញគោលគំនិត
   - លុបឯកសារបណ្តោះអាសន្ន និង notebook បម្រុងទុក (`*-backup.ipynb`)

### ទម្រង់ចំណងជើង PR

ប្រើចំណងជើងដែលពណ៌នាច្បាស់៖
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### ការត្រួតពិនិត្យដែលត្រូវការ

- Notebooks គួរតែដំណើរការដោយគ្មានកំហុស
- ឯកសារ README គួរតែច្បាស់លាស់ និងត្រឹមត្រូវ
- អនុវត្តតាមលំនាំកូដដែលមានស្រាប់ក្នុងឃ្លាំងកូដ
- រក្សាភាពស៊ីសង្វាក់គ្នាជាមួយមេរៀនផ្សេងៗ

## កំណត់ចំណាំបន្ថែម

### បញ្ហាដែលជួបញឹកញាប់

1. **កំណែ Python មិនត្រូវគ្នា:**
   - ធានាថាប្រើ Python 3.12+
   - កញ្ចប់មួយចំនួនអាចមិនដំណើរការជាមួយកំណែចាស់ៗ
   - ប្រើ `python3 -m venv` ដើម្បីបញ្ជាក់កំណែ Python ឱ្យច្បាស់

2. **អថេរបរិស្ថាន:**
   - បង្កើត `.env` ពី `.env.example`
   - កុំដាក់ commit `.env` ឯកសារ (វាស្ថិតនៅក្នុង `.gitignore`)
   - ចូលដោយប្រើ `az login` សម្រាប់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Entra ID ដោយមិនប្រើសោ

3. **ភាពប៉ះទង្គិចនៃកញ្ចប់:**
   - ប្រើបរិស្ថាននិម្មិតថ្មីស្រឡាង
   - ដំឡើងពី `requirements.txt` ជាជាងដំឡើងកញ្ចប់ម្តងមួយៗ
   - Notebook មួយចំនួនអាចត្រូវការកញ្ចប់បន្ថែមដែលបានរៀបរាប់ក្នុងក្រឡា markdown របស់វា

4. **សេវា Azure:**
   - សេវា Azure AI ត្រូវការការជាវដែលនៅសកម្ម
   - មុខងារមួយចំនួនអាស្រ័យលើតំបន់
   - ធានាថាការដាក់ពង្រាយម៉ូដែល Azure OpenAI របស់អ្នកគាំទ្រ Responses API

### ផ្លូវសិក្សា

លំដាប់មេរៀនដែលណែនាំ៖
1. **00-course-setup** - ចាប់ផ្តើមទីនេះដើម្បីរៀបចំបរិស្ថាន
2. **01-intro-to-ai-agents** - ស្វែងយល់ពីមូលដ្ឋានគ្រឹះរបស់ AI agent
3. **02-explore-agentic-frameworks** - សិក្សាអំពីក្របខណ្ឌផ្សេងៗ
4. **03-agentic-design-patterns** - គំរូរចនាសំខាន់ៗ
5. បន្តតាមមេរៀនដែលមានលេខរៀងតាមលំដាប់

### ការជ្រើសរើសក្របខណ្ឌ

ជ្រើសរើសក្របខណ្ឌ និង runtime ដោយផ្អែកលើគោលដៅរបស់អ្នក៖
- **ឧទាហរណ៍ Python លើ cloud ភាគច្រើន**: Microsoft Agent Framework (MAF) ជាមួយ `FoundryChatClient`; `as_agent()` បង្កើត agent ក្នុងដំណើរការ។
- **ករណីលើកលែង**: ឧទាហរណ៍ខ្លះហៅ Azure OpenAI ដោយផ្ទាល់ ហើយមេរៀន 17 ប្រើ Foundry Local។ សូមពិនិត្យ README របស់មេរៀនសម្រាប់តម្រូវការជាមុន។
- **Prompt agent ខាងម៉ាស៊ីនមេ** ត្រូវការការហៅបង្កើតកំណែ agent ដោយច្បាស់លាស់។ ការបង្ហោះកូដក្របខណ្ឌគឺជាជំហានដាក់ឱ្យប្រើដាច់ដោយឡែក សូមមើលមេរៀន 02 និង 16។

### ស្វែងរកជំនួយ

- ចូលរួម [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- ពិនិត្យឯកសារ README របស់មេរៀន ដើម្បីទទួលបានការណែនាំជាក់លាក់
- ពិនិត្យ [README.md](./README.md) ចម្បង សម្រាប់ទិដ្ឋភាពទូទៅនៃវគ្គសិក្សា
- យោងទៅ [ការរៀបចំវគ្គសិក្សា](./00-course-setup/README.md) សម្រាប់សេចក្តីណែនាំរៀបចំលម្អិត

### ការរួមចំណែក

នេះជាគម្រោងអប់រំបើកចំហ។ សូមស្វាគមន៍ការរួមចំណែក៖
- កែលម្អឧទាហរណ៍កូដ
- កែពាក្យខុស ឬកំហុសផ្សេងៗ
- បន្ថែមមតិយោបល់បំភ្លឺ
- ស្នើប្រធានបទមេរៀនថ្មី
- បកប្រែទៅជាភាសាបន្ថែម

សូមមើល [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) សម្រាប់តម្រូវការបច្ចុប្បន្ន។

## បរិបទជាក់លាក់របស់គម្រោង

### ការគាំទ្រច្រើនភាសា

ឃ្លាំងកូដនេះប្រើប្រព័ន្ធបកប្រែស្វ័យប្រវត្តិ៖
- គាំទ្រជាង 50 ភាសា
- ការបកប្រែស្ថិតក្នុងថត `/translations/<lang-code>/` ទាំងឡាយ
- workflow របស់ GitHub Actions គ្រប់គ្រងបច្ចុប្បន្នភាពការបកប្រែ
- ឯកសារដើមជាភាសាអង់គ្លេសនៅឫសឃ្លាំងកូដ

### រចនាសម្ព័ន្ធមេរៀន

មេរៀននីមួយៗអនុវត្តតាមលំនាំស្របគ្នា៖
1. រូបតូចវីដេអូដែលមានតំណ
2. ខ្លឹមសារមេរៀនជាលាយលក្ខណ៍អក្សរ (README.md)
3. គំរូកូដក្នុងក្របខណ្ឌច្រើន
4. គោលបំណងសិក្សា និងតម្រូវការជាមុន
5. តំណភ្ជាប់ទៅធនធានសិក្សាបន្ថែម

### ការដាក់ឈ្មោះគំរូកូដ

ទម្រង់៖ `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - មេរៀនទី 1, MAF Python
- `14-sequential.ipynb` - មេរៀនទី 14, គំរូកម្រិតខ្ពស់របស់ MAF
- `16-python-agent-framework.ipynb` - មេរៀនទី 16, agent ជំនួយអតិថិជនសម្រាប់ផលិតកម្ម
- `17-local-agent-foundry-local.ipynb` - មេរៀនទី 17, agent ក្នុងស្រុកជាមួយ Foundry Local + Qwen

### ថតពិសេស

- `translated_images/` - រូបភាពដែលបានធ្វើមូលដ្ឋានីយកម្មសម្រាប់ការបកប្រែ
- `images/` - រូបភាពដើមសម្រាប់ខ្លឹមសារភាសាអង់គ្លេស
- `.devcontainer/` - ការកំណត់រចនាសម្ព័ន្ធ container អភិវឌ្ឍន៍ VS Code
- `.github/` - លំហូរការងារ និងគំរូ GitHub Actions

### ភាពអាស្រ័យ

កញ្ចប់សំខាន់ៗពី `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework និងការរួមបញ្ចូលរបស់វគ្គសិក្សា
- `azure-ai-projects` - គម្រោង Microsoft Foundry និងកំណែ agent
- `azure-identity` - ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Azure (AzureCliCredential)
- `azure-search-documents` - ការរួមបញ្ចូល Azure AI Search
- `mcp[cli]` - ការគាំទ្រ Model Context Protocol

អតិថិជន A2A ពីចម្ងាយដែលជាជម្រើសប្រើ `agent-framework-a2a` និង `a2a-sdk`ដែលបានកំណត់កំណែដោយឡែកក្នុង `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->