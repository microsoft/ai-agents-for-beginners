# ការរៀបចំវគ្គសិក្សា

## សេចក្តីណែនាំ

មេរៀននេះនឹងបង្ហាញពីរបៀបដំណើរការឧទាហរណ៍កូដនៃវគ្គសិក្សានេះ។

## ចូលរួមជាមួយអ្នកសិក្សាផ្សេងទៀត និងទទួលជំនួយ

មុនពេលអ្នកចាប់ផ្តើមក្លូនឃ្លាំងកូដរបស់អ្នក សូមចូលរួម [ឆានែល Discord របស់ AI Agents For Beginners](https://aka.ms/ai-agents/discord) ដើម្បីទទួលជំនួយក្នុងការរៀបចំ ចម្លើយចំពោះសំណួរអំពីវគ្គសិក្សា ឬភ្ជាប់ទំនាក់ទំនងជាមួយអ្នកសិក្សាផ្សេងទៀត។

## ក្លូន ឬបំបែកឃ្លាំងកូដនេះ

ដើម្បីចាប់ផ្តើម សូមក្លូន ឬបំបែក GitHub Repository។ វានឹងបង្កើតច្បាប់ចម្លងផ្ទាល់ខ្លួននៃសម្ភារៈវគ្គសិក្សា ដែលអ្នកអាចដំណើរការ សាកល្បង និងកែសម្រួលកូដបាន!

អ្នកអាចធ្វើដូចនេះដោយចុចតំណទៅកាន់ <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">បំបែកឃ្លាំងកូដ</a>

ឥឡូវនេះ អ្នកគួរតែមានច្បាប់ចម្លងឃ្លាំងកូដដែលបានបំបែកផ្ទាល់ខ្លួន ស្ថិតនៅតំណខាងក្រោម៖

![ឃ្លាំងកូដដែលបានបំបែក](../../../translated_images/km/forked-repo.33f27ca1901baa6a.webp)

### ក្លូនដោយទាញយកទិន្នន័យតិច (ណែនាំសម្រាប់សិក្ខាសាលា / Codespaces)

  >ឃ្លាំងកូដទាំងមូលអាចមានទំហំធំ (~3 GB) នៅពេលអ្នកទាញយកប្រវត្តិទាំងមូល និងឯកសារទាំងអស់។ ប្រសិនបើអ្នកចូលរួមតែសិក្ខាសាលា ឬត្រូវការតែថតមេរៀនមួយចំនួន ការក្លូនដោយទាញយកទិន្នន័យតិច (ឬការក្លូនដោយជ្រើសរើសឯកសារជាក់លាក់) នឹងទាញយកទិន្នន័យតិចជាងច្រើន។

#### ក្លូនរហ័សដោយទាញយកទិន្នន័យតិច — ប្រវត្តិតិចបំផុត ឯកសារទាំងអស់

ជំនួស `<your-username>` ក្នុងពាក្យបញ្ជាខាងក្រោមដោយ URL ឃ្លាំងកូដដែលបានបំបែករបស់អ្នក (ឬ URL ដើម ប្រសិនបើអ្នកចង់ប្រើ).

ដើម្បីក្លូនតែប្រវត្តិ commit ចុងក្រោយបំផុត (ទាញយកទិន្នន័យតិច):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

ដើម្បីក្លូនសាខាជាក់លាក់មួយ៖

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### ក្លូនដោយទាញយកតែផ្នែកខ្លះ (ជ្រើសរើសឯកសារជាក់លាក់) — ទាញយក blob តិចបំផុត និងតែថតដែលបានជ្រើសរើស

វិធីនេះប្រើ partial clone និង sparse-checkout (ត្រូវការ Git 2.25 ឬថ្មីជាងនេះ ហើយណែនាំឱ្យប្រើ Git ជំនាន់ថ្មីដែលគាំទ្រ partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

ចូលទៅក្នុងថតឃ្លាំងកូដ៖

```bash
cd ai-agents-for-beginners
```

បន្ទាប់មកបញ្ជាក់ថតដែលអ្នកចង់បាន (ឧទាហរណ៍ខាងក្រោមបង្ហាញថតពីរ):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

បន្ទាប់ពីក្លូន និងផ្ទៀងផ្ទាត់ឯកសាររួច ប្រសិនបើអ្នកត្រូវការតែឯកសារ ហើយចង់បង្កើនទំហំទំនេរ (គ្មានប្រវត្តិ git)សូមលុបទិន្នន័យមេតារបស់ឃ្លាំងកូដ (💀មិនអាចត្រឡប់វិញបាន — អ្នកនឹងបាត់បង់មុខងារ Git ទាំងអស់):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### ប្រើ GitHub Codespaces (ណែនាំ ដើម្បីជៀសវាងការទាញយកឯកសារធំៗមកម៉ាស៊ីនផ្ទាល់)

- បង្កើត Codespace ថ្មីសម្រាប់ឃ្លាំងនេះតាមរយៈ [ចំណុចប្រទាក់ GitHub](https://github.com/codespaces).  

- នៅក្នុង terminal របស់ codespace ដែលទើបបង្កើតថ្មី សូមដំណើរការពាក្យបញ្ជាក្លូនដោយទាញយកទិន្នន័យតិចមួយក្នុងចំណោមពាក្យបញ្ជា/ក្លូនដោយជ្រើសរើសខាងលើ ដើម្បីនាំតែថតមេរៀនដែលអ្នកត្រូវការចូលទៅក្នុង workspace របស់ Codespace។
- ជាជម្រើស៖ បន្ទាប់ពីក្លូននៅក្នុង Codespaces សូមលុប .git ដើម្បីយកទំហំបន្ថែមមកវិញ (មើលពាក្យបញ្ជាលុបខាងលើ).
- ចំណាំ៖ ប្រសិនបើអ្នកចង់បើកឃ្លាំងកូដដោយផ្ទាល់ក្នុង Codespaces (ដោយមិនក្លូនបន្ថែម)សូមចំណាំថា Codespaces នឹងបង្កើតបរិស្ថាន devcontainer ហើយអាចនៅតែផ្តល់ធនធានលើសពីអ្វីដែលអ្នកត្រូវការ។

#### គន្លឹះ

- ត្រូវជំនួស URL ក្លូនដោយ URL ឃ្លាំងកូដដែលបានបំបែករបស់អ្នកជានិច្ច ប្រសិនបើអ្នកចង់កែសម្រួល/និងធ្វើ commit។
- ប្រសិនបើពេលក្រោយអ្នកត្រូវការប្រវត្តិ ឬឯកសារបន្ថែម អ្នកអាចទាញយកវា ឬកែ sparse-checkout ដើម្បីរួមបញ្ចូលថតបន្ថែម។

## ដំណើរការកូដ

វគ្គសិក្សានេះមាន Jupyter Notebooks ជាបន្តបន្ទាប់ ដែលអ្នកអាចដំណើរការដើម្បីទទួលបទពិសោធន៍អនុវត្តក្នុងការបង្កើត AI Agents។

Notebooks របស់ Foundry ប្រើ **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ផ្ញើសំណើទៅកាន់ **Responses API នៅលើគម្រោង Foundry របស់អ្នក**. ភ្នាក់ងារ និងឧបករណ៍ Python របស់វាដំណើរការនៅក្នុង kernel; ការហៅ `as_agent()` មិនបោះពុម្ពផ្សាយភ្នាក់ងារដែលបានបង្ហោះទេ។

សេចក្តីណែនាំខាងក្រោមអនុវត្តចំពោះ `*-python-agent-framework.ipynb` notebooks។ គំរូ Python ផ្សេងទៀត រួមទាំង notebooks ដាច់ដោយឡែកសម្រាប់ Azure OpenAI និងម៉ូដែលក្នុងម៉ាស៊ីន មានតម្រូវការជាមុនផ្ទាល់ខ្លួន។

## តម្រូវការ

- Python 3.12 ឬថ្មីជាងនេះ
  - **ចំណាំ**: ប្រសិនបើអ្នកមិនទាន់ដំឡើង Python3.12 ទេ សូមប្រាកដថាបានដំឡើងវា។ បន្ទាប់មកបង្កើត venv ដោយប្រើ python3.12 ដើម្បីធានាថាកំណែត្រឹមត្រូវត្រូវបានដំឡើងពីឯកសារ requirements.txt។
  
    >ឧទាហរណ៍

    បង្កើតថត Python venv៖

    ```bash
    python -m venv venv
    ```

    បន្ទាប់មកធ្វើឱ្យបរិស្ថាន venv សកម្មសម្រាប់៖

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ឬថ្មីជាងនេះ៖ សម្រាប់កូដគំរូដែលប្រើ .NET សូមប្រាកដថាអ្នកបានដំឡើង [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ឬថ្មីជាងនេះ។ បន្ទាប់មកពិនិត្យកំណែ .NET SDK ដែលបានដំឡើង៖

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — ត្រូវការសម្រាប់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។ ដំឡើងពី [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **ការជាវ Azure** — សម្រាប់ចូលប្រើ Microsoft Foundry និង Microsoft Foundry Agent Service។
- **គម្រោង Microsoft Foundry** — គម្រោងដែលមានម៉ូដែលបានដាក់ឱ្យប្រើ (ឧទាហរណ៍ `gpt-5-mini`). សូមមើល [ជំហានទី 1](#step-1-create-a-microsoft-foundry-project) ខាងក្រោម។

យើងបានដាក់បញ្ចូលឯកសារ `requirements.txt` នៅក្នុងថតឫសរបស់ឃ្លាំងកូដនេះ ដែលមានកញ្ចប់ Python ចាំបាច់ទាំងអស់សម្រាប់ដំណើរការឧទាហរណ៍កូដ។

អ្នកអាចដំឡើងពួកវាដោយដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុង terminal របស់អ្នក នៅថតឫសនៃឃ្លាំងកូដ៖

```bash
pip install -r requirements.txt
```

យើងណែនាំឱ្យបង្កើតបរិស្ថាននិម្មិត Python ដើម្បីជៀសវាងការប៉ះទង្គិច និងបញ្ហានានា។

## រៀបចំ VSCode

សូមប្រាកដថាអ្នកកំពុងប្រើកំណែ Python ត្រឹមត្រូវក្នុង VSCode។

![រូបភាព](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## រៀបចំ Microsoft Foundry និង Microsoft Foundry Agent Service

### ជំហានទី 1៖ បង្កើតគម្រោង Microsoft Foundry

អ្នកត្រូវការគម្រោង Microsoft Foundry **មួយ** ដែលមានម៉ូដែលបានដាក់ឱ្យប្រើ ដើម្បីដំណើរការ notebooks។ ប្រសិនបើអ្នកមានសិទ្ធិចូលប្រើគម្រោងមួយរួចហើយ សូមរំលងទៅជំហានទី 2។ បើមិនដូច្នោះទេ សូមបង្កើតគម្រោងក្នុងបទពិសោធន៍ Microsoft Foundry បច្ចុប្បន្ន; មិនចាំបាច់មាន hub ទេ។

1. ចូលទៅកាន់ [ai.azure.com](https://ai.azure.com) ហើយចូលដោយប្រើគណនី Azure របស់អ្នក។
2. ជ្រើសរើស **បង្កើតគម្រោង** ហើយធ្វើតាមការណែនាំដើម្បីបង្កើតគម្រោងរបស់អ្នក។
3. ក្នុងគម្រោង សូមចូលទៅកាន់ **បង្កើត** → **ម៉ូដែល**, ជ្រើសរើសម៉ូដែលដែលគាំទ្រ ហើយដាក់វាឱ្យប្រើ។

### ជំហានទី 2៖ ទាញយក Project Endpoint និងឈ្មោះ Model Deployment របស់អ្នក

ពីគម្រោងរបស់អ្នកក្នុងវិបផតថល Microsoft Foundry៖

- **Project Endpoint** — ចូលទៅកាន់ទំព័រ **ទិដ្ឋភាពទូទៅ** ហើយចម្លង URL endpoint។

![Project Connection String](../../../translated_images/km/project-endpoint.8cf04c9975bbfbf1.webp)

- **ឈ្មោះ Model Deployment** — ចូលទៅកាន់ **បង្កើត** → **ម៉ូដែល**, ជ្រើសរើសម៉ូដែលដែលអ្នកបានដាក់ឱ្យប្រើ ហើយកត់ចំណាំឈ្មោះ deployment របស់វា។

### ជំហានទី 3៖ ចូល Azure ដោយប្រើ `az login`

ដំណើរការ `az login` ក្នុង terminal **នៅលើម៉ាស៊ីន ឬក្នុង Codespace ដែលដំណើរការ Jupyter kernel របស់អ្នក**. ជ្រើសរើសការជាវដែលមានគម្រោងពីជំហានទី 1។

#### គណនី Microsoft ផ្ទាល់ខ្លួន

គណនី Microsoft ផ្ទាល់ខ្លួន (ដូចជា `@hotmail.com` ឬ `@outlook.com`) ដែលមានការជាវ Azure ឥតគិតថ្លៃ ឬបង់តាមការប្រើប្រាស់ អាចប្រើ notebooks ទាំងនេះបាន។ អ្នក **មិន** ចាំបាច់មានគណនីការងារ ឬសាលារៀន ឬ tenant ថ្មីទេ។ ការជាវរបស់អ្នកត្រូវបានភ្ជាប់ជាមួយ Microsoft Entra tenant រួចហើយ ដែលជាញឹកញាប់គេហៅថា **Default Directory**. អ្នកនៅតែត្រូវការការដាក់ពង្រាយម៉ូដែល និងកូតាដែលអាចប្រើបាន; ការហៅម៉ូដែលអាចត្រូវគិតថ្លៃ។

នៅក្នុងវិបផតថល Azure សូមប្តូរទៅ directory ដែលមានការជាវរបស់អ្នក ហើយចម្លង **Microsoft Entra ID → Overview → Tenant ID**. ប្រសិនបើ CLI បានជ្រើសរើសការជាវត្រឹមត្រូវរួចហើយ `az account show --query tenantId -o tsv` ផ្តល់ ID ដូចគ្នា។ ជំនួសអក្សរជំនួសខាងក្រោម (រួមទាំងសញ្ញាមុំ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ហេតុអ្វី `az login`?** notebooks ទាំងនេះប្រើ `AzureCliCredential` ដូច្នេះវាប្រើអត្តសញ្ញាណ CLI ដែលអ្នកបានជ្រើសរើស មិនមែនគណនីផ្សេងដែល editor របស់អ្នកបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ទេ។ មិនត្រូវការសោ API ម៉ូដែលទេ។ ជាទូទៅ អ្នក **មិន** បញ្ជូន `--scope`ទេ៖ SDK ស្នើសុំ token សម្រាប់សេវាកម្ម។ ប្រសិនបើ CLI ស្នើឱ្យអ្នកចូលម្តងទៀតយ៉ាងច្បាស់សម្រាប់ Foundry audience សូមប្រើ `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. រក្សាទុកបុព្វបទ `https://` ។

#### ផ្តល់សិទ្ធិចូលប្រើគម្រោងដល់អ្នកសិក្សា

ដើម្បីដំណើរការ notebooks ទាំងនេះជាមួយ deployment ដែលមានស្រាប់ សូមប្រើ **Foundry User** (ពីមុនហៅថា **Azure AI User**) លើ **គម្រោង Foundry**, ឬសិទ្ធិ data-plane សមមូលដែលទទួលពីធនធានមេរបស់វា។ តួនាទីនេះគាំទ្រការសន្និដ្ឋានលទ្ធផលគម្រោង និងការបង្កើត agents។ សិទ្ធិមើល ឬគ្រប់គ្រងធនធាន Azure មិនផ្តល់សិទ្ធិ data-plane ដោយខ្លួនឯងទេ។ ការបង្កើតគម្រោង និងការដាក់ពង្រាយម៉ូដែលក្នុងជំហានទី 1 គឺជាកិច្ចការរដ្ឋបាលដាច់ដោយឡែក។

នៅក្នុងផ្នែក **ការគ្រប់គ្រងការចូលប្រើ (IAM)**, របស់គម្រោង សូមពិនិត្យសិទ្ធិចូលប្រើរបស់អ្នកសិក្សាមុនពេលបន្ថែមតួនាទី។ បើចាំបាច់ សូមស្នើអ្នកដែលមានសិទ្ធិកំណត់តួនាទីនៅវិសាលភាពនោះ (ឧទាហរណ៍ **Owner** នៅទីនោះ) ឱ្យដំណើរការពាក្យបញ្ជាខាងក្រោម។ ប្រើ **user object ID របស់អ្នកសិក្សាក្នុង tenant របស់គម្រោង**, មិនមែនអ៊ីមែល tenant ID ឬ subscription ID របស់ពួកគេទេ។ អ្នកសិក្សាអាចទទួលបានវាបន្ទាប់ពីចូលដោយប្រើ `az ad signed-in-user show --query id -o tsv`. ចម្លង Azure **resource ID** (ពេញលេញរបស់គម្រោង ដែលបញ្ចប់ដោយ `/accounts/<account>/projects/<project>`) ពីលក្ខណៈសម្បត្តិក្នុងវិបផតថលរបស់វា; វា **មិនមែន** HTTPS endpoint ទេ។

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

នេះគឺជា role ID ដែលមានស្ថិរភាព និងត្រូវបានណែនាំក្នុង [Microsoft Learn៖ ការគ្រប់គ្រងការចូលប្រើដោយផ្អែកលើតួនាទីសម្រាប់ Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). សូមរង់ចាំពីរបីនាទីឱ្យការកំណត់ថ្មីមានប្រសិទ្ធភាព។

### ជំហានទី 4៖ បង្កើតឯកសារ `.env` របស់អ្នក

ចម្លងឯកសារឧទាហរណ៍៖

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

បើក `.env` ហើយបំពេញតម្លៃទាំងពីរនេះ៖

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | វិបផតថល Foundry → គម្រោងរបស់អ្នក → **ទិដ្ឋភាពទូទៅ** ទំព័រ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | វិបផតថល Foundry → **បង្កើត** → **ម៉ូដែល** → ឈ្មោះ deployment របស់ម៉ូដែលដែលអ្នកបានដាក់ឱ្យប្រើ |
| `AZURE_TENANT_ID` (ជាជម្រើស) | កំណត់ជាមួយ tenant ID ពីជំហានទី 3 ដើម្បីកំណត់សំណើ token ទៅ directory របស់គម្រោង។ ទុកចោល ប្រសិនបើអ្នកចង់ប្រើ directory CLI សកម្ម។ |

នេះជាអ្វីដែលត្រូវធ្វើសម្រាប់មេរៀនភាគច្រើន! notebooks នឹងផ្ទៀងផ្ទាត់អត្តសញ្ញាណដោយស្វ័យប្រវត្តិតាមរយៈ `az login` session របស់អ្នក។

### ជំហានទី 5៖ ដំឡើង Python Dependencies

```bash
pip install -r requirements.txt
```

ដំណើរការនេះក្នុងបរិស្ថាននិម្មិតដែលអ្នកបានបង្កើតពីមុន បន្ទាប់មកជ្រើសរើសបរិស្ថាននោះជាអ្នកដំណើរការ Jupyter របស់ notebook។

### ផ្ទៀងផ្ទាត់ការរៀបចំរបស់អ្នក

- [ ] ដំណើរការ `az account show` ក្នុងបរិស្ថានរបស់ kernel។ ពិនិត្យ `tenantId` និងការជាវ `id` ឱ្យផ្គូផ្គងនឹង directory និងការជាវដែលបង្ហាញសម្រាប់គម្រោង Foundry នៅក្នុងវិបផតថល Azure។
- [ ] ដំណើរការ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. ត្រាពេលវេលាមានន័យថា Entra បានចេញ Foundry token; សំណួរនេះជៀសវាងការបង្ហាញ token ផ្ទាល់។ វា **មិន** សាកល្បងសិទ្ធិគម្រោងទេ។
- [ ] បើកធនធាន Foundry និងគម្រោងរបស់ការជាវនោះ។ ប្រៀបធៀប **Overview → Project endpoint** របស់វាជាមួយ `AZURE_AI_PROJECT_ENDPOINT` ក្នុង `.env`របស់អ្នក រួមទាំងឈ្មោះម៉ាស៊ីនរបស់គណនី និង `/api/projects/<project-name>`. ពិនិត្យឈ្មោះ deployment ក្នុងគម្រោងដូចគ្នានោះ។ URL តែមួយមិនអាចបញ្ជាក់ការជាវ ឬ tenant បានទេ។
- [ ] បន្ទាប់ពី `az login`, `az account set` ឬ `.env` ការកែសម្រួល សូមចាប់ផ្តើម Jupyter kernel ឡើងវិញ រួចដំណើរការ notebook ចាប់ពីក្រឡាទីមួយ។ ការត្រួតពិនិត្យជាមុនពិនិត្យការកំណត់រចនាសម្ព័ន្ធ និងការទទួល token; ការដំណើរការ agent លើកដំបូងពិនិត្យសិទ្ធិចូលប្រើសេវាកម្ម។ កុំចែករំលែក token ឬលទ្ធផលគណនីដែលមិនបានលាក់ព័ត៌មាន នៅពេលស្នើសុំជំនួយ។

## ការរៀបចំបន្ថែមតាមជម្រើស៖ Foundry IQ (Azure AI Search; មេរៀនទី 5 និង 16)

មេរៀនទី 5 និង 16 ប្រើ **មូលដ្ឋានចំណេះដឹងក្នុងអង្គចងចាំ** តាមលំនាំដើម។ មេរៀនទី 5 មិនភ្ជាប់ទៅសេវា Search ទេ។ មេរៀនទី 16 ប្តូរទៅប្រើ index ដែលមានស្រាប់ លុះត្រាតែ **ទាំងពីរ** `AZURE_SEARCH_SERVICE_ENDPOINT` និង `AZURE_SEARCH_API_KEY` ត្រូវបានកំណត់។ វាគ្រាន់តែសួរទិន្នន័យពី index ប៉ុណ្ណោះ ដូច្នេះសូមប្រើ **សោសំណួរ**, មិនមែនសោ admin ទេ។ សូមមើល [តម្រូវការជាមុនសម្រាប់មេរៀនទី 16](../16-deploying-scalable-agents/README.md#prerequisites) សម្រាប់វាល index។

ជំហាន RBAC ខាងក្រោមអនុវត្តចំពោះមគ្គុទ្ទេសក៍បង្កើត index ដាច់ដោយឡែក និងកូដផ្ទាល់ខ្លួនរបស់អ្នក។ រំលងវាសម្រាប់ notebooks មេរៀន ព្រោះវាមិនបើកការប្រើ Search ដោយគ្មានសោក្នុងមេរៀនទី 16 ទេ។

1. **បើកការចូលប្រើដោយផ្អែកលើតួនាទី** លើសេវា Search របស់អ្នក៖

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **កំណត់តួនាទីចាំបាច់ឱ្យខ្លួនឯង** (បង្កើត/ផ្ទុក index និងសួរទិន្នន័យ):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **បន្ថែម endpoint** ទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | វិបផតថល Azure → ធនធាន **Azure AI Search** របស់អ្នក → **ទិដ្ឋភាពទូទៅ** → URL |
| `AZURE_SEARCH_API_KEY` | សម្រាប់ការរួមបញ្ចូលតាមជម្រើសក្នុងមេរៀនទី 16៖ វិបផតថល Azure → សេវា Search របស់អ្នក → **ការកំណត់** → **សោ** → **គ្រប់គ្រងសោសំណួរ** |

> **ហេតុអ្វីត្រូវប្រើដោយគ្មានសោ?** សោ Admin ផ្តល់សិទ្ធិសរសេរពេញលេញទៅសេវា Search របស់អ្នក ហើយអាចលេចធ្លាយតាមរយៈឯកសារ `.env` ។ ជាមួយ RBAC អត្តសញ្ញាណ `az login` របស់អ្នកត្រូវបានប្រើជំនួសវិញ — នេះជាគំរូ Entra ID គ្មានសោដូចគ្នាដែល notebooks ក្នុងវគ្គសិក្សាប្រើ (តាមរយៈ `AzureCliCredential` / `DefaultAzureCredential`). សូមមើល [ភ្ជាប់ទៅ Azure AI Search ដោយប្រើតួនាទី](https://learn.microsoft.com/azure/search/search-security-rbac).

សូមមើល [មគ្គុទ្ទេសក៍រៀបចំ Azure AI Search](./AzureSearch.md) សម្រាប់គំរូបង្កើត index ពេញលេញក្នុង Python និង .NET។

## ការរៀបចំបន្ថែមសម្រាប់ Notebooks ដែលហៅ Azure OpenAI ដោយផ្ទាល់

វ៉ារ្យ៉ង់ Azure OpenAI នៅក្នុងមេរៀនទី 2 និងសៀវភៅកត់ត្រាសារប្រព័ន្ធនៅក្នុងមេរៀនទី 6 ហៅប្រើ **Azure OpenAI** ដោយផ្ទាល់ ជំនួសឱ្យការឆ្លងកាត់គម្រោង Foundry។ កំណត់តែអថេរខាងក្រោមសម្រាប់គំរូដែលប្រើវាប៉ុណ្ណោះ; វាមិនចាំបាច់សម្រាប់ `*-python-agent-framework.ipynb`.

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → ធនធាន **Azure OpenAI** របស់អ្នក → **Keys and Endpoint** → Endpoint (ឧ. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | ឈ្មោះម៉ូដែលដែលបានដាក់ពង្រាយរបស់អ្នក (ឧ. `gpt-5-mini`) ដែលគាំទ្រ Responses API |
| `AZURE_OPENAI_API_KEY` | ជាជម្រើស — តែប៉ុណ្ណោះ ប្រសិនបើអ្នកប្រើការផ្ទៀងផ្ទាត់ដោយសោ ជំនួសឱ្យ `az login` / Entra ID |

> Responses API ប្រើ `/openai/v1/` endpoint ដែលមានស្ថិរភាព ដូច្នេះមិនចាំបាច់មាន `api-version` ទេ។ ចូលគណនីដោយប្រើ `az login` ដើម្បីប្រើការផ្ទៀងផ្ទាត់ Entra ID ដោយមិនប្រើសោ។

## អ្នកផ្តល់សេវាជំនួស៖ MiniMax (ឆបគ្នាជាមួយ OpenAI)

[MiniMax](https://platform.minimaxi.com/) ផ្តល់ម៉ូដែលដែលមានបរិបទធំ (រហូតដល់ 204K tokens) តាមរយៈ API ដែលឆបគ្នាជាមួយ OpenAI។ ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI អ្នកអាចប្រើ MiniMax ជាជម្រើសជំនួសភ្លាមៗសម្រាប់មេរៀនដែលប្រើ `OpenAIChatClient`.

បន្ថែមអថេរទាំងនេះទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `MINIMAX_API_KEY` | [វេទិកា MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ប្រើ `https://api.minimax.io/v1` (តម្លៃលំនាំដើម) |
| `MINIMAX_MODEL_ID` | ឈ្មោះម៉ូដែលដែលត្រូវប្រើ (ឧ. `MiniMax-M3`) |

**ម៉ូដែលឧទាហរណ៍**: `MiniMax-M3` (បានណែនាំ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ការឆ្លើយតបលឿនជាង). ឈ្មោះម៉ូដែល និងភាពអាចប្រើបានអាចផ្លាស់ប្តូរតាមពេលវេលា ហើយការចូលប្រើម៉ូដែលណាមួយអាចអាស្រ័យលើគណនីរបស់អ្នក។

គំរូកូដដែលប្រើ `OpenAIChatClient` (ឧ. លំហូរការងារកក់សណ្ឋាគារនៅមេរៀនទី 14) នឹងរកឃើញ និងប្រើការកំណត់រចនាសម្ព័ន្ធ MiniMax របស់អ្នកដោយស្វ័យប្រវត្តិ នៅពេល `MINIMAX_API_KEY` ត្រូវបានកំណត់។

## អ្នកផ្តល់សេវាជំនួស៖ Novita AI (ឆបគ្នាជាមួយ OpenAI)

[Novita AI](https://novita.ai/llm-api) ផ្តល់ API ដែលឆបគ្នាជាមួយ OpenAI សម្រាប់ LLM ប្រភពបើកចំហ និងម៉ូដែលជំនាន់ថ្មី (DeepSeek, Llama, Qwen និងផ្សេងៗទៀត). ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI អ្នកអាចប្រើ Novita AI ជាជម្រើសជំនួស Azure OpenAI ឬ OpenAI ភ្លាមៗ។

បន្ថែមអថេរទាំងនេះទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `NOVITA_API_KEY` | [ផ្ទាំងគ្រប់គ្រង Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ប្រើ `https://api.novita.ai/openai/v1` (តម្លៃលំនាំដើម) |
| `NOVITA_MODEL_ID` | ឈ្មោះម៉ូដែលដែលត្រូវប្រើ (ឧ. `moonshotai/kimi-k3`) |

**ម៉ូដែលឧទាហរណ៍**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ក៏បង្ហោះគ្រួសារម៉ូដែលប្រភពបើកចំហជាច្រើនផ្សេងទៀតផងដែរ (Llama, Qwen, GLM និងផ្សេងៗទៀត) — សូមពិនិត្យមើល [បណ្ណាល័យម៉ូដែល Novita AI](https://novita.ai/llm-api) ដើម្បីមើលបញ្ជីម៉ូដែលដែលអាចប្រើបាន និងលេខសម្គាល់ម៉ូដែលបច្ចុប្បន្ន។

គំរូបច្ចុប្បន្នមិនប្រើ `NOVITA_*` អថេរដោយស្វ័យប្រវត្តិទេ។ ដើម្បីប្រើ Novita AI សូមបញ្ជូនតម្លៃទាំងនេះយ៉ាងច្បាស់នៅពេលបង្កើត `OpenAIChatClient` នៅក្នុងគំរូដែលអ្នកកំពុងដំណើរការ។

## អ្នកផ្តល់សេវាជំនួស៖ Foundry Local (ដំណើរការម៉ូដែលនៅលើឧបករណ៍)

[Foundry Local](https://foundrylocal.ai) ជាកម្មវិធីដំណើរការស្រាល ដែលទាញយក គ្រប់គ្រង និងផ្តល់សេវាម៉ូដែលភាសា **ទាំងស្រុងនៅលើម៉ាស៊ីនរបស់អ្នកផ្ទាល់** តាមរយៈ API ដែលឆបគ្នាជាមួយ OpenAI — មិនចាំបាច់ប្រើ cloud ទេ។

ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI នោះ Foundry Local គឺជាជម្រើសក្នុងស្រុកជំនួស Azure OpenAI ដែលអាចប្រើបានភ្លាមៗ។

**1. ដំឡើង Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ទាញយក និងដំណើរការម៉ូដែល** (វាក៏ចាប់ផ្តើមសេវាកម្មក្នុងស្រុកផងដែរ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. ដំឡើង Python SDK** ដែលប្រើសម្រាប់ផ្ទុកម៉ូដែល និងចាប់ផ្តើម endpoint ក្នុងស្រុក៖

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. កំណត់ Microsoft Agent Framework ឱ្យប្រើម៉ូដែលក្នុងស្រុករបស់អ្នក:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **ចំណាំ:** Foundry Local ផ្តល់ endpoint **Chat Completions** ដែលឆបគ្នាជាមួយ OpenAI។ ប្រើវាសម្រាប់ការអភិវឌ្ឍក្នុងស្រុក និងស្ថានភាពដែលគ្មានអ៊ីនធឺណិត។ សម្រាប់សំណុំពេញលេញនៃមុខងារ **Responses API** ទាំងអស់ (ដូចជា ការសន្ទនាដែលមានស្ថានភាព ជាដើម)សូមប្រើ Azure OpenAI ឬគម្រោង Microsoft Foundry។

## ការដំឡើងបន្ថែមសម្រាប់មេរៀនទី 8 (លំហូរការងារ Bing Grounding)

គំរូលំហូរការងារតាមលក្ខខណ្ឌនៅក្នុងមេរៀនទី 8 ប្រើ **Grounding with Bing Search**. វាត្រូវការធនធាន Bing ដាច់ដោយឡែកដែលមានកម្រៃសេវា និងភ្ជាប់ទៅគម្រោង Foundry របស់អ្នក ព្រមទាំងការដាក់ពង្រាយម៉ូដែលដែលគាំទ្រឧបករណ៍នេះផងដែរ។ សូមស្នើឱ្យអ្នកគ្រប់គ្រងគម្រោងរៀបចំ និងភ្ជាប់ធនធាននេះ; អ្នកប្រើសៀវភៅកត់ត្រាប្រចាំថ្ងៃត្រូវការតែសិទ្ធិប្រើការតភ្ជាប់គម្រោងដែលមានស្រាប់ប៉ុណ្ណោះ។ សូមមើល [ភ្ជាប់ភ្នាក់ងារជាមួយឧបករណ៍ Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) សម្រាប់ជំហានដំឡើងបច្ចុប្បន្ន។

កំណត់អថេរនេះនៅក្នុង `.env` ប្រសិនបើអ្នកមានគម្រោងដំណើរការគំរូ៖

| អថេរ | កន្លែងស្វែងរក |
|----------|-----------------|
| `BING_CONNECTION_ID` | នៅក្នុងគម្រោង Foundry របស់អ្នក បើក **Connections**, ជ្រើសការតភ្ជាប់ Bing Search ហើយចម្លង project connection ID ពេញលេញរបស់វា។ សូមមើល [មគ្គុទ្ទេសក៍ដំឡើង Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## ការដោះស្រាយបញ្ហា

### “ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវបានបរាជ័យចំពោះ tenant” ឬកំហុស AADSTS

ពិនិត្យថតរបស់គម្រោង រួចដំណើរការ `az login --tenant "<tenant-id>"` ហើយជ្រើស subscription របស់វាម្តងទៀត។ ប្រសិនបើអ្នកកំណត់ `AZURE_TENANT_ID`វាត្រូវតែត្រូវគ្នា។ បំពេញជំហាន MFA ឬការយល់ព្រមអន្តរកម្មដែលត្រូវការ។ ប្រសិនបើកំហុសនៅតែបន្ត សូមប្រើកូដ AADSTS ជាក់លាក់ដើម្បីធ្វើរោគវិនិច្ឆ័យ; ការបង្កើតថតថ្មីមិនផ្តល់សិទ្ធិចូលប្រើគម្រោងដែលមានស្រាប់ទេ។

### កំហុស 401 ឬ 403 PermissionDenied

កំហុស **401** ជាធម្មតាមានន័យថាសេវាកម្មមិនទទួលយក token៖ ពិនិត្យការចូលគណនី tenant endpoint របស់គម្រោង និង token audience នៅក្នុង [ផ្ទៀងផ្ទាត់ការដំឡើងរបស់អ្នក](#verify-your-setup)។ ចំណែកកំហុស **403** ក្រោយពេលទទួលបាន token ដោយជោគជ័យ ជាធម្មតាមានន័យថា principal ដែលបានចូលគណនីខ្វះតួនាទី **Foundry User** នៅលើគម្រោងនោះ។ ពិនិត្យការផ្ដល់សិទ្ធិដែលមានប្រសិទ្ធភាព scope និងរយៈពេលដែលការផ្លាស់ប្តូរត្រូវបានអនុវត្ត មុនពេលព្យាយាមម្តងទៀត។ ការហៅម៉ូដែល Azure OpenAI ដោយផ្ទាល់ដែលជោគជ័យ មិនបញ្ជាក់ថាមានសិទ្ធិចូលប្រើ Foundry Agent Service ទេ។

### Terminal ដំណើរការ ប៉ុន្តែសៀវភៅកត់ត្រាមិនដំណើរការ

នៅក្នុង VS Code សូមប្រើ **ជ្រើស Kernel** ដើម្បីជ្រើសបរិស្ថាន Python ដែលអ្នកបានដំឡើង `requirements.txt`។ ពិនិត្យ `import sys; print(sys.executable)` នៅក្នុងសៀវភៅកត់ត្រា ប្រសិនបើមិនប្រាកដ។ Terminal ក្នុងម៉ាស៊ីនមូលដ្ឋាន kernel ពីចម្ងាយ និង Codespace នីមួយៗអាចមានវគ្គ CLI ខុសគ្នា។ ចូលគណនីនៅកន្លែងដែល kernel ដំណើរការ ពិនិត្យថាមានអថេរ shell ចាស់ដែលបដិសេធ `.env`ឬអត់ រួចចាប់ផ្តើម kernel ឡើងវិញ ហើយដំណើរការឡើងវិញចាប់ពីក្រឡាដំបូង។ គណនី Azure នៅក្នុង VS Code អាចខុសពី `az account show`; សៀវភៅកត់ត្រាទាំងនេះប្រើគណនីក្រោយនេះដោយចេតនា។

ប្រសិនបើគំរូផ្សេងប្រើ `DefaultAzureCredential`, [ខ្សែសង្វាក់ព័ត៌មានសម្គាល់របស់វា](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) អាចជ្រើស service principal ដែលបានកំណត់ក្នុងបរិស្ថាន managed identity ឬអត្តសញ្ញាណ VS Code ដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ មុនពេលប្រើ CLI។ ពិនិត្យថាអត្តសញ្ញាណណាមានតួនាទីក្នុងគម្រោង។ សម្រាប់លំហាត់ក្នុងម៉ាស៊ីនមូលដ្ឋានដែលប្រើ CLI សូមប្រើ `AzureCliCredential` ជំនួសឱ្យការផ្ដល់សិទ្ធិដល់អត្តសញ្ញាណដែលមិនបានគ្រោងទុក។

### បង្អួចចូលគណនីមានបញ្ហានៅលើ Windows ឬមិនអាចបើកពីចម្ងាយបាន

សម្រាប់កំហុស Windows Web Account Manager (WAM) សូមសាកល្បងចូលតាម browser៖ ដំណើរការ `az config set core.enable_broker_on_windows=false`បន្ទាប់មក `az login --tenant "<tenant-id>"`។ កំណត់ជម្រើសត្រឡប់ទៅ `true` ដើម្បីស្តារ WAM ឡើងវិញ។ សម្រាប់ Codespaces, SSH ឬបរិស្ថានផ្សេងទៀតដែលគ្មាន browser សូមដំណើរការ `az login --tenant "<tenant-id>" --use-device-code` **នៅក្នុង terminal ពីចម្ងាយ** ហើយអនុវត្តតាមការណែនាំរបស់វា។ សូមមើល [ការចូល Azure CLI អន្តរកម្ម](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### កំហុសផ្ទៀងផ្ទាត់វិញ្ញាបនបត្រ SSL នៅលើ macOS

ប្រសិនបើអ្នកប្រើ macOS ហើយជួបកំហុសដូចជា៖

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

នេះជាបញ្ហាដែលគេដឹងរួចហើយនៅក្នុង Python លើ macOS ដែលវិញ្ញាបនបត្រ SSL របស់ប្រព័ន្ធមិនត្រូវបានទុកចិត្តដោយស្វ័យប្រវត្តិ។ សាកល្បងដំណោះស្រាយខាងក្រោមតាមលំដាប់៖

**ជម្រើសទី 1៖ ដំណើរការស្គ្រីប Install Certificates របស់ Python (ណែនាំ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ជម្រើសទី 2៖ ដំឡើង និងប្រើ `truststore`**

```bash
pip install truststore
```

បន្ទាប់មកបន្ថែមកូដខាងក្រោមនៅផ្នែកខាងលើនៃសៀវភៅកត់ត្រា ឬស្គ្រីបរបស់អ្នក មុនពេលធ្វើការហៅបណ្តាញណាមួយ៖

```python
import truststore
truststore.inject_into_ssl()
```

## ជាប់គាំងត្រង់ណាមួយមែនទេ?

ប្រសិនបើអ្នកមានបញ្ហាក្នុងការដំណើរការការដំឡើងនេះ សូមចូលរួមជាមួយយើងនៅក្នុង <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord សហគមន៍ Azure AI</a> ឬ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">បង្កើត issue</a>.

## មេរៀនបន្ទាប់

ឥឡូវនេះអ្នកត្រៀមខ្លួនរួចរាល់ដើម្បីដំណើរការកូដសម្រាប់វគ្គសិក្សានេះហើយ។ សូមរីករាយស្វែងយល់បន្ថែមអំពីពិភពនៃ AI Agents! 

[ការណែនាំអំពី AI Agents និងករណីប្រើប្រាស់ Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->