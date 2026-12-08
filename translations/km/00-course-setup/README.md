# ការរៀបចំវគ្គសិក្សា

## សេចក្តីផ្តើម

មេរៀននេះនឹងបង្ហាញពីរបៀបដំណើរការកូដគំរូក្នុងវគ្គសិក្សានេះ។

## ចូលរួមជាមួយអ្នកសិក្សាផ្សេងទៀត និងទទួលជំនួយ

មុននឹងចាប់ផ្តើមក្លូន repo របស់អ្នក សូមចូលរួម [ឆានែល Discord របស់ AI Agents For Beginners](https://aka.ms/ai-agents/discord) ដើម្បីទទួលជំនួយក្នុងការរៀបចំ សួរសំណួរអំពីវគ្គសិក្សា ឬទាក់ទងជាមួយអ្នកសិក្សាផ្សេងទៀត។

## ក្លូន ឬ Fork Repo នេះ

ដើម្បីចាប់ផ្តើម សូមក្លូន ឬ fork GitHub Repository នេះ។ វានឹងបង្កើតកំណែឯកសារវគ្គសិក្សាផ្ទាល់ខ្លួនរបស់អ្នក ដើម្បីឱ្យអ្នកអាចដំណើរការ សាកល្បង និងកែសម្រួលកូដបាន!

អ្នកអាចធ្វើវាបានដោយចុចតំណដើម្បី <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork repo</a>

ឥឡូវនេះ អ្នកគួរតែមានកំណែ fork ផ្ទាល់ខ្លួននៃវគ្គសិក្សានេះតាមតំណខាងក្រោម៖

![Repo ដែលបាន fork](../../../translated_images/km/forked-repo.33f27ca1901baa6a.webp)

### ការក្លូនរាក់ (ណែនាំសម្រាប់សិក្ខាសាលា / Codespaces)

  >Repository ទាំងមូលអាចមានទំហំធំ (~3 GB) នៅពេលអ្នកទាញយកប្រវត្តិ និងឯកសារទាំងអស់។ ប្រសិនបើអ្នកគ្រាន់តែចូលរួមសិក្ខាសាលា ឬត្រូវការតែថតមេរៀនមួយចំនួន ការក្លូនរាក់ (ឬការក្លូន sparse) នឹងទាញយកទិន្នន័យតិចជាងច្រើន។

#### ការក្លូនរាក់រហ័ស — ប្រវត្តិតិចបំផុត មានឯកសារទាំងអស់

ជំនួស `<your-username>` ក្នុងពាក្យបញ្ជាខាងក្រោមដោយ URL របស់ fork អ្នក (ឬ URL ដើម ប្រសិនបើអ្នកចង់).

ដើម្បីក្លូនតែប្រវត្តិ commit ចុងក្រោយ (ការទាញយកទំហំតូច):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

ដើម្បីក្លូន branch ជាក់លាក់មួយ៖

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### ការក្លូនមួយផ្នែក (sparse) — blobs តិចបំផុត និងមានតែថតដែលបានជ្រើស

វិធីនេះប្រើ partial clone និង sparse-checkout (ត្រូវការ Git 2.25+ និងណែនាំឱ្យប្រើ Git កំណែទំនើបដែលគាំទ្រ partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

ចូលទៅក្នុងថត repo៖

```bash
cd ai-agents-for-beginners
```

បន្ទាប់មកបញ្ជាក់ថតដែលអ្នកចង់បាន (ឧទាហរណ៍ខាងក្រោមបង្ហាញថតពីរ):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

បន្ទាប់ពីក្លូន និងផ្ទៀងផ្ទាត់ឯកសាររួច ប្រសិនបើអ្នកត្រូវការតែឯកសារ និងចង់បង្កើនទំហំទំនេរ (គ្មានប្រវត្តិ git)សូមលុប metadata របស់ repository (💀មិនអាចត្រឡប់វិញបានទេ — អ្នកនឹងបាត់បង់មុខងារ Git ទាំងអស់):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### ការប្រើ GitHub Codespaces (ណែនាំដើម្បីជៀសវាងការទាញយកទំហំធំមកម៉ាស៊ីនមូលដ្ឋាន)

- បង្កើត Codespace ថ្មីសម្រាប់ repo នេះតាមរយៈ [ចំណុចប្រទាក់ GitHub](https://github.com/codespaces).  

- ក្នុង terminal របស់ codespace ដែលទើបបង្កើត សូមដំណើរការពាក្យបញ្ជា shallow/sparse clone ខាងលើមួយ ដើម្បីនាំចូលតែថតមេរៀនដែលអ្នកត្រូវការទៅក្នុង workspace របស់ Codespace។
- ជម្រើស៖ បន្ទាប់ពីក្លូនក្នុង Codespaces សូមលុប .git ដើម្បីយកទំហំទំនេរមកវិញ (មើលពាក្យបញ្ជាលុបខាងលើ).
- ចំណាំ៖ ប្រសិនបើអ្នកចង់បើក repo ដោយផ្ទាល់ក្នុង Codespaces (ដោយមិនក្លូនបន្ថែម)សូមចំណាំថា Codespaces នឹងបង្កើតបរិស្ថាន devcontainer ហើយអាចនៅតែផ្តល់ធនធានច្រើនជាងដែលអ្នកត្រូវការ។

#### គន្លឹះ

- ជំនួស URL សម្រាប់ក្លូនដោយ fork របស់អ្នកជានិច្ច ប្រសិនបើអ្នកចង់កែសម្រួល/commit។
- ប្រសិនបើអ្នកត្រូវការប្រវត្តិ ឬឯកសារបន្ថែមនៅពេលក្រោយ អ្នកអាច fetch វា ឬកែ sparse-checkout ដើម្បីរួមបញ្ចូលថតបន្ថែម។

## ការដំណើរការកូដ

វគ្គសិក្សានេះផ្តល់ Jupyter Notebooks ជាបន្តបន្ទាប់ ដែលអ្នកអាចដំណើរការដើម្បីទទួលបានបទពិសោធន៍អនុវត្តក្នុងការបង្កើត AI Agents។

Notebooks របស់ Foundry ប្រើ **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ផ្ញើសំណើទៅ **Responses API នៅលើគម្រោង Foundry របស់អ្នក**. Agent និងឧបករណ៍ Python របស់វាដំណើរការក្នុង kernel; ការហៅ `as_agent()` មិនបោះពុម្ពផ្សាយ agent ដែលបានបង្ហោះទេ។

សេចក្តីណែនាំខាងក្រោមអនុវត្តចំពោះ `*-python-agent-framework.ipynb` notebooks។ គំរូ Python ផ្សេងទៀត រួមទាំង notebooks ដាច់ដោយឡែកសម្រាប់ Azure OpenAI និងម៉ូដែលមូលដ្ឋាន មានតម្រូវការជាមុនផ្ទាល់ខ្លួន។

## តម្រូវការ

- Python 3.12+
  - **ចំណាំ**: ប្រសិនបើអ្នកមិនទាន់ដំឡើង Python3.12 សូមដំឡើងវាជាមុន។ បន្ទាប់មកបង្កើត venv ដោយប្រើ python3.12 ដើម្បីធានាថាកំណែត្រឹមត្រូវត្រូវបានដំឡើងពីឯកសារ requirements.txt។
  
    >ឧទាហរណ៍

    បង្កើតថត Python venv៖

    ```bash
    python -m venv venv
    ```

    បន្ទាប់មកបើកដំណើរការបរិស្ថាន venv សម្រាប់៖

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+៖ សម្រាប់កូដគំរូដែលប្រើ .NET សូមប្រាកដថាអ្នកបានដំឡើង [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ឬកំណែក្រោយ។ បន្ទាប់មកពិនិត្យកំណែ .NET SDK ដែលអ្នកបានដំឡើង៖

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — ត្រូវការសម្រាប់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។ ដំឡើងពី [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — សម្រាប់ចូលប្រើ Microsoft Foundry និង Microsoft Foundry Agent Service។
- **គម្រោង Microsoft Foundry** — គម្រោងដែលមានម៉ូដែលបានដាក់ឱ្យដំណើរការ (ឧទាហរណ៍ `gpt-5-mini`)។ សូមមើល [ជំហានទី 1](#step-1-create-a-microsoft-foundry-project) ខាងក្រោម។

យើងបានបញ្ចូលឯកសារ `requirements.txt` នៅក្នុងថតឫសរបស់ repository នេះ ដែលមានកញ្ចប់ Python ទាំងអស់ដែលត្រូវការដើម្បីដំណើរការកូដគំរូ។

អ្នកអាចដំឡើងវាបានដោយដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុង terminal នៅថតឫសរបស់ repository៖

```bash
pip install -r requirements.txt
```

យើងណែនាំឱ្យបង្កើតបរិស្ថាននិម្មិត Python ដើម្បីជៀសវាងការប៉ះទង្គិច និងបញ្ហាផ្សេងៗ។

## រៀបចំ VSCode

សូមប្រាកដថាអ្នកកំពុងប្រើកំណែ Python ត្រឹមត្រូវក្នុង VSCode។

![រូបភាព](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## រៀបចំ Microsoft Foundry និង Microsoft Foundry Agent Service

### ជំហានទី 1៖ បង្កើតគម្រោង Microsoft Foundry

អ្នកត្រូវការ **គម្រោង** Microsoft Foundry ដែលមានម៉ូដែលបានដាក់ឱ្យដំណើរការ ដើម្បីដំណើរការ notebooks។ ប្រសិនបើអ្នកមានសិទ្ធិចូលប្រើគម្រោងមួយរួចហើយ សូមរំលងទៅជំហានទី 2។ បើមិនដូច្នោះទេ បង្កើតគម្រោងក្នុងចំណុចប្រទាក់ Microsoft Foundry បច្ចុប្បន្ន; មិនត្រូវការ hub ទេ។

1. ចូលទៅ [ai.azure.com](https://ai.azure.com) ហើយចូលដោយប្រើគណនី Azure របស់អ្នក។
2. ជ្រើស **Create project** ហើយធ្វើតាមការណែនាំដើម្បីបង្កើតគម្រោងរបស់អ្នក។
3. ក្នុងគម្រោង សូមចូលទៅ **Build** → **Models**, ជ្រើសម៉ូដែលដែលគាំទ្រ ហើយដាក់វាឱ្យដំណើរការ។

### ជំហានទី 2៖ យក Endpoint គម្រោង និងឈ្មោះ Deployment របស់ម៉ូដែល

ពីគម្រោងរបស់អ្នកក្នុងវិបផតថល Microsoft Foundry៖

- **Endpoint គម្រោង** — ចូលទៅទំព័រ **Overview** ហើយចម្លង URL របស់ endpoint។

![ខ្សែអក្សរតភ្ជាប់គម្រោង](../../../translated_images/km/project-endpoint.8cf04c9975bbfbf1.webp)

- **ឈ្មោះ Deployment របស់ម៉ូដែល** — ចូលទៅ **Build** → **Models**, ជ្រើសម៉ូដែលដែលអ្នកបានដាក់ឱ្យដំណើរការ ហើយកត់ទុកឈ្មោះ deployment របស់វា។

### ជំហានទី 3៖ ចូល Azure ដោយប្រើ `az login`

ដំណើរការ `az login` ក្នុង terminal **លើម៉ាស៊ីន ឬក្នុង Codespace ដែលដំណើរការ Jupyter kernel របស់អ្នក**. ជ្រើស subscription ដែលមានគម្រោងពីជំហានទី 1។

#### គណនី Microsoft ផ្ទាល់ខ្លួន

គណនី Microsoft ផ្ទាល់ខ្លួន (ដូចជា `@hotmail.com` ឬ `@outlook.com`) ដែលមាន Azure subscription ឥតគិតថ្លៃ ឬបង់តាមការប្រើប្រាស់ អាចប្រើ notebooks ទាំងនេះបាន។ អ្នក **មិន** ចាំបាច់មានគណនីការងារ ឬសាលារៀន ឬ tenant ថ្មីទេ។ Subscription របស់អ្នកត្រូវបានភ្ជាប់ជាមួយ Microsoft Entra tenant រួចហើយ ដែលជាញឹកញាប់ហៅថា **Default Directory**. អ្នកនៅតែត្រូវការម៉ូដែលដែលបានដាក់ឱ្យដំណើរការ និងកូតាដែលអាចប្រើបាន; ការហៅម៉ូដែលអាចមានការគិតថ្លៃ។

ក្នុងវិបផតថល Azure ប្តូរទៅ directory ដែលមាន subscription របស់អ្នក ហើយចម្លង **Microsoft Entra ID → Overview → Tenant ID**. ប្រសិនបើ CLI បានជ្រើស subscription ត្រឹមត្រូវរួចហើយ `az account show --query tenantId -o tsv` នឹងផ្តល់ ID ដូចគ្នា។ ជំនួសតម្លៃជំនួសខាងក្រោម (រួមទាំងសញ្ញាវង់ក្រចកមុំ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ហេតុអ្វីប្រើ `az login`?** Notebooks ទាំងនេះប្រើ `AzureCliCredential` ដូច្នេះវាប្រើអត្តសញ្ញាណ CLI ដែលអ្នកបានជ្រើស មិនមែនគណនីផ្សេងដែលកម្មវិធីកែសម្រួលរបស់អ្នកបានរក្សាទុកទេ។ មិនត្រូវការ API key របស់ម៉ូដែលទេ។ ជាធម្មតាអ្នក **មិន** បញ្ជូន `--scope`ទេ៖ SDK ស្នើសុំ token សម្រាប់សេវាកម្ម។ ប្រសិនបើ CLI ស្នើឱ្យអ្នកចូលម្តងទៀតសម្រាប់ Foundry audience ដោយច្បាស់លាស់ សូមប្រើ `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`។ រក្សាបុព្វបទ `https://` ។

#### ផ្តល់សិទ្ធិឱ្យអ្នកសិក្សាចូលប្រើគម្រោង

ដើម្បីដំណើរការ notebooks ទាំងនេះជាមួយ deployment ដែលមានស្រាប់ សូមប្រើតួនាទី **Foundry User** (ពីមុនហៅថា **Azure AI User**) លើ **គម្រោង Foundry**, ឬសិទ្ធិ data-plane សមមូលដែលទទួលបន្តពី resource មេ។ តួនាទីនេះគាំទ្រការប្រើម៉ូដែលក្នុងគម្រោង និងការបង្កើត agents។ សិទ្ធិមើល ឬគ្រប់គ្រង Azure resource តែមួយមុខមិនផ្តល់សិទ្ធិចូលប្រើ data-plane ទេ។ ការបង្កើតគម្រោង និងការដាក់ម៉ូដែលឱ្យដំណើរការនៅជំហានទី 1 គឺជាកិច្ចការរដ្ឋបាលដាច់ដោយឡែក។

ក្នុងផ្នែក **Access control (IAM)**, របស់គម្រោង សូមពិនិត្យសិទ្ធិរបស់អ្នកសិក្សាមុនបន្ថែមតួនាទី។ បើចាំបាច់ សូមស្នើអ្នកដែលមានសិទ្ធិកំណត់តួនាទីក្នុងវិសាលភាពនោះ (ឧទាហរណ៍ **Owner** នៅទីនោះ) ឱ្យដំណើរការពាក្យបញ្ជាខាងក្រោម។ ប្រើ **user object ID របស់អ្នកសិក្សាក្នុង tenant របស់គម្រោង**, មិនមែនអ៊ីមែល tenant ID ឬ subscription ID របស់ពួកគេទេ។ អ្នកសិក្សាអាចយកវាបានបន្ទាប់ពីចូលដោយប្រើ `az ad signed-in-user show --query id -o tsv`។ ចម្លង Azure **resource ID** (ដែលបញ្ចប់ដោយ `/accounts/<account>/projects/<project>`) ពេញលេញរបស់គម្រោងពីលក្ខណៈសម្បត្តិក្នុងវិបផតថល; វា **មិនមែនជា** HTTPS endpoint ទេ។

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

នេះជា role ID ដែលមានស្ថិរភាព និងត្រូវបានណែនាំក្នុង [Microsoft Learn: role-based access control for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)។ សូមរង់ចាំពីរបីនាទីដើម្បីឱ្យការកំណត់ថ្មីមានប្រសិទ្ធភាព។

### ជំហានទី 4៖ បង្កើតឯកសារ `.env` របស់អ្នក

ចម្លងឯកសារគំរូ៖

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

| អថេរ | ទីតាំងដែលអាចរកបាន |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | វិបផតថល Foundry → គម្រោងរបស់អ្នក → ទំព័រ **Overview** ។ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | វិបផតថល Foundry → **Build** → **Models** → ឈ្មោះ deployment នៃម៉ូដែលដែលអ្នកបានដាក់ឱ្យដំណើរការ |
| `AZURE_TENANT_ID` (ជាជម្រើស) | កំណត់ជា tenant ID ពីជំហានទី 3 ដើម្បីកំណត់ឱ្យសំណើ token ប្រើ directory របស់គម្រោង។ ទុកទទេដើម្បីប្រើ directory សកម្មរបស់ CLI។ |

ប៉ុណ្ណេះគឺគ្រប់គ្រាន់សម្រាប់មេរៀនភាគច្រើន! Notebooks នឹងផ្ទៀងផ្ទាត់អត្តសញ្ញាណដោយស្វ័យប្រវត្តិតាមរយៈសម័យ `az login` របស់អ្នក។

### ជំហានទី 5៖ ដំឡើង Dependencies របស់ Python

```bash
pip install -r requirements.txt
```

ដំណើរការវានៅក្នុងបរិស្ថាននិម្មិតដែលអ្នកបានបង្កើតមុននេះ បន្ទាប់មកជ្រើសបរិស្ថាននោះជា Jupyter kernel របស់ notebook។

### ផ្ទៀងផ្ទាត់ការរៀបចំរបស់អ្នក

- [ ] ដំណើរការ `az account show` ក្នុងបរិស្ថានរបស់ kernel។ ពិនិត្យ `tenantId` និង subscription `id` ឱ្យត្រូវនឹង directory និង subscription ដែលបង្ហាញសម្រាប់គម្រោង Foundry ក្នុងវិបផតថល Azure។
- [ ] ដំណើរការ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`។ ត្រាពេលវេលាមានន័យថា Entra បានចេញ Foundry token; សំណួរនេះជៀសវាងការបង្ហាញ token ផ្ទាល់។ វា **មិន** សាកល្បងសិទ្ធិគម្រោងទេ។
- [ ] បើក Foundry resource និងគម្រោងរបស់ subscription នោះ។ ប្រៀបធៀប **Overview → Project endpoint** របស់វាជាមួយ `AZURE_AI_PROJECT_ENDPOINT` ក្នុង `.env`របស់អ្នក រួមទាំង hostname របស់គណនី និង `/api/projects/<project-name>`។ ពិនិត្យឈ្មោះ deployment ក្នុងគម្រោងដដែល។ URL តែមួយមិនអាចកំណត់ subscription ឬ tenant បានទេ។
- [ ] បន្ទាប់ពី `az login`, `az account set` ឬកែសម្រួល `.env` សូមចាប់ផ្តើម Jupyter kernel ឡើងវិញ រួចដំណើរការ notebook ចាប់ពីក្រឡាទីមួយ។ ការត្រួតពិនិត្យជាមុនពិនិត្យការកំណត់រចនាសម្ព័ន្ធ និងការទទួល token; ការដំណើរការ agent លើកដំបូងពិនិត្យសិទ្ធិចូលប្រើសេវាកម្ម។ កុំចែករំលែក token ឬលទ្ធផលគណនីដែលមិនបានលាក់ព័ត៌មាន នៅពេលស្នើសុំជំនួយ។

## ការរៀបចំជាជម្រើស៖ Foundry IQ (Azure AI Search; មេរៀនទី 5 និង 16)

មេរៀនទី 5 និង 16 ប្រើ **មូលដ្ឋានចំណេះដឹងក្នុងអង្គចងចាំ** តាមលំនាំដើម។ មេរៀនទី 5 មិនទាក់ទងសេវា Search ទេ។ មេរៀនទី 16 ប្តូរទៅ index ដែលមានស្រាប់ លុះត្រាតែ **ទាំង** `AZURE_SEARCH_SERVICE_ENDPOINT` និង `AZURE_SEARCH_API_KEY` ត្រូវបានកំណត់។ វាគ្រាន់តែសួរទិន្នន័យពី index ដូច្នេះសូមប្រើ **query key**, មិនមែន admin key ទេ។ សូមមើល [តម្រូវការជាមុនរបស់មេរៀនទី 16](../16-deploying-scalable-agents/README.md#prerequisites) សម្រាប់វាលនានារបស់ index។

ជំហាន RBAC ខាងក្រោមអនុវត្តចំពោះការណែនាំបង្កើត index ដាច់ដោយឡែក និងកូដផ្ទាល់ខ្លួនរបស់អ្នក។ សូមរំលងវាសម្រាប់ notebooks របស់មេរៀន; វាមិនបើកការប្រើ Search ដោយគ្មាន key ក្នុងមេរៀនទី 16 ទេ។

1. **បើកការគ្រប់គ្រងសិទ្ធិផ្អែកលើតួនាទី** លើសេវា search របស់អ្នក៖

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **កំណត់តួនាទីដែលត្រូវការឱ្យខ្លួនអ្នក** (បង្កើត/ផ្ទុក indexes និងសួរទិន្នន័យ):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **បន្ថែម endpoint** ទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | ទីតាំងដែលអាចរកបាន |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | វិបផតថល Azure → resource **Azure AI Search** របស់អ្នក → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | សម្រាប់ការរួមបញ្ចូលជាជម្រើសក្នុងមេរៀនទី 16៖ វិបផតថល Azure → សេវា search របស់អ្នក → **Settings** → **Keys** → **Manage query keys** |

> **ហេតុអ្វីប្រើដោយគ្មាន key?** Admin keys ផ្តល់សិទ្ធិសរសេរពេញលេញទៅសេវា search របស់អ្នក ហើយអាចលេចធ្លាយតាមរយៈឯកសារ `.env` ។ ជាមួយ RBAC អត្តសញ្ញាណ `az login` របស់អ្នកត្រូវបានប្រើជំនួសវិញ — ជាលំនាំ Entra ID ដោយគ្មាន key ដូចគ្នាដែល notebooks របស់វគ្គសិក្សាប្រើ (តាមរយៈ `AzureCliCredential` / `DefaultAzureCredential`)។ សូមមើល [ភ្ជាប់ទៅ Azure AI Search ដោយប្រើតួនាទី](https://learn.microsoft.com/azure/search/search-security-rbac).

សូមមើល [ការណែនាំរៀបចំ Azure AI Search](./AzureSearch.md) សម្រាប់គំរូពេញលេញនៃការបង្កើត index ក្នុង Python និង .NET។

## ការរៀបចំបន្ថែមសម្រាប់ Notebooks ដែលហៅ Azure OpenAI ដោយផ្ទាល់

វ៉ារ្យ៉ង់ Azure OpenAI ក្នុងមេរៀនទី 2 និងសៀវភៅកត់ត្រាសារប្រព័ន្ធក្នុងមេរៀនទី 6 ហៅ **Azure OpenAI** ដោយផ្ទាល់ ជំនួសឱ្យការឆ្លងកាត់គម្រោង Foundry។ កំណត់តែអថេរខាងក្រោមសម្រាប់គំរូដែលប្រើវាប៉ុណ្ណោះ; វាមិនចាំបាច់សម្រាប់ `*-python-agent-framework.ipynb` ទេ។

| អថេរ | កន្លែងដែលត្រូវស្វែងរក |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → ធនធាន **Azure OpenAI** របស់អ្នក → **Keys and Endpoint** → Endpoint (ឧ. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | ឈ្មោះម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់របស់អ្នក (ឧ. `gpt-5-mini`) ដែលគាំទ្រ Responses API |
| `AZURE_OPENAI_API_KEY` | ជាជម្រើស — ប្រើតែប្រសិនបើអ្នកប្រើការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវដោយប្រើសោ ជំនួសឱ្យ `az login` / Entra ID |

> Responses API ប្រើ endpoint `/openai/v1/` ដែលមានស្ថិរភាព ដូច្នេះមិនចាំបាច់ប្រើ `api-version` ទេ។ ចូលគណនីដោយប្រើ `az login` ដើម្បីប្រើការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវ Entra ID ដោយមិនប្រើសោ។

## អ្នកផ្តល់សេវាជំនួស៖ MiniMax (ឆបគ្នាជាមួយ OpenAI)

[MiniMax](https://platform.minimaxi.com/) ផ្តល់ម៉ូដែលដែលមានបរិបទធំ (រហូតដល់ 204K tokens) តាមរយៈ API ដែលឆបគ្នាជាមួយ OpenAI។ ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI អ្នកអាចប្រើ MiniMax ជាជម្រើសជំនួសភ្លាមៗសម្រាប់មេរៀនដែលប្រើ `OpenAIChatClient`។

បន្ថែមអថេរទាំងនេះទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | កន្លែងដែលត្រូវស្វែងរក |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ប្រើ `https://api.minimax.io/v1` (តម្លៃលំនាំដើម) |
| `MINIMAX_MODEL_ID` | ឈ្មោះម៉ូដែលដែលត្រូវប្រើ (ឧ. `MiniMax-M3`) |

**ម៉ូដែលឧទាហរណ៍**៖ `MiniMax-M3` (ណែនាំ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ឆ្លើយតបលឿនជាង)។ ឈ្មោះម៉ូដែល និងភាពអាចរកបានអាចផ្លាស់ប្តូរតាមពេលវេលា ហើយការចូលប្រើម៉ូដែលណាមួយអាចអាស្រ័យលើគណនីរបស់អ្នក។

គំរូកូដដែលប្រើ `OpenAIChatClient` (ឧ. លំហូរការងារកក់សណ្ឋាគារក្នុងមេរៀនទី 14) នឹងរកឃើញ និងប្រើការកំណត់រចនាសម្ព័ន្ធ MiniMax របស់អ្នកដោយស្វ័យប្រវត្តិ នៅពេលកំណត់ `MINIMAX_API_KEY`។

## អ្នកផ្តល់សេវាជំនួស៖ Novita AI (ឆបគ្នាជាមួយ OpenAI)

[Novita AI](https://novita.ai/llm-api) ផ្តល់ API ដែលឆបគ្នាជាមួយ OpenAI សម្រាប់ LLM ប្រភពបើកចំហ និង LLM ជំនាន់ថ្មី (DeepSeek, Llama, Qwen និងច្រើនទៀត)។ ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI អ្នកអាចប្រើ Novita AI ជាជម្រើសជំនួសភ្លាមៗឱ្យ Azure OpenAI ឬ OpenAI។

បន្ថែមអថេរទាំងនេះទៅក្នុងឯកសារ `.env` របស់អ្នក៖

| អថេរ | កន្លែងដែលត្រូវស្វែងរក |
|----------|-----------------|
| `NOVITA_API_KEY` | [ផ្ទាំងគ្រប់គ្រង Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ប្រើ `https://api.novita.ai/openai/v1` (តម្លៃលំនាំដើម) |
| `NOVITA_MODEL_ID` | ឈ្មោះម៉ូដែលដែលត្រូវប្រើ (ឧ. `moonshotai/kimi-k3`) |

**ម៉ូដែលឧទាហរណ៍**៖ `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`។ Novita AI ក៏បង្ហោះម៉ូដែលប្រភពបើកចំហជាច្រើនគ្រួសារផ្សេងទៀត (Llama, Qwen, GLM និងច្រើនទៀត) — សូមពិនិត្យមើល [បណ្ណាល័យម៉ូដែល Novita AI](https://novita.ai/llm-api) ដើម្បីមើលបញ្ជីម៉ូដែលដែលមាន និងលេខសម្គាល់ម៉ូដែលបច្ចុប្បន្ន។

គំរូបច្ចុប្បន្នមិនប្រើអថេរ `NOVITA_*` ដោយស្វ័យប្រវត្តិទេ។ ដើម្បីប្រើ Novita AI សូមបញ្ជូនតម្លៃទាំងនេះដោយផ្ទាល់ នៅពេលបង្កើត `OpenAIChatClient` ក្នុងគំរូដែលអ្នកកំពុងដំណើរការ។

## អ្នកផ្តល់សេវាជំនួស៖ Foundry Local (ដំណើរការម៉ូដែលនៅលើឧបករណ៍)

[Foundry Local](https://foundrylocal.ai) គឺជាកម្មវិធីដំណើរការស្រាលមួយដែលទាញយក គ្រប់គ្រង និងផ្តល់សេវាម៉ូដែលភាសា **ទាំងស្រុងនៅលើម៉ាស៊ីនរបស់អ្នកផ្ទាល់** តាមរយៈ API ដែលឆបគ្នាជាមួយ OpenAI — មិនចាំបាច់ប្រើសេវាពពកទេ។

ដោយសារ `OpenAIChatClient` របស់ Microsoft Agent Framework ដំណើរការជាមួយ endpoint ណាមួយដែលឆបគ្នាជាមួយ OpenAI នោះ Foundry Local គឺជាជម្រើសក្នុងស្រុកដែលអាចប្រើជំនួស Azure OpenAI ភ្លាមៗ។

**1. ដំឡើង Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ទាញយក និងដំណើរការម៉ូដែល** (វាក៏ចាប់ផ្តើមសេវាក្នុងស្រុកផងដែរ)៖

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. ដំឡើង Python SDK** ដែលប្រើសម្រាប់ផ្ទុកម៉ូដែល និងចាប់ផ្តើម endpoint ក្នុងស្រុក៖

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. កំណត់ Microsoft Agent Framework ឱ្យប្រើម៉ូដែលក្នុងស្រុករបស់អ្នក៖**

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

> **ចំណាំ៖** Foundry Local ផ្តល់ endpoint **Chat Completions** ដែលឆបគ្នាជាមួយ OpenAI។ ប្រើវាសម្រាប់ការអភិវឌ្ឍក្នុងស្រុក និងស្ថានភាពក្រៅបណ្ដាញ។ សម្រាប់សំណុំមុខងារ **Responses API** ពេញលេញ (ការសន្ទនាដែលមានស្ថានភាពជាដើម) សូមប្រើ Azure OpenAI ឬគម្រោង Microsoft Foundry។

## ការដំឡើងបន្ថែមសម្រាប់មេរៀនទី 8 (លំហូរការងារ Bing Grounding)

គំរូលំហូរការងារតាមលក្ខខណ្ឌក្នុងមេរៀនទី 8 ប្រើ **Grounding with Bing Search**។ វាត្រូវការធនធាន Bing ដែលបង់ប្រាក់ដាច់ដោយឡែក និងភ្ជាប់ទៅគម្រោង Foundry របស់អ្នក ព្រមទាំងការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលដែលគាំទ្រឧបករណ៍នេះ។ សូមស្នើឱ្យអ្នកគ្រប់គ្រងគម្រោងរៀបចំ និងភ្ជាប់ធនធាននេះ; អ្នកប្រើសៀវភៅកត់ត្រាប្រចាំថ្ងៃគ្រាន់តែត្រូវការសិទ្ធិប្រើការតភ្ជាប់ដែលមានស្រាប់របស់គម្រោងប៉ុណ្ណោះ។ សូមមើល [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) សម្រាប់ជំហានដំឡើងបច្ចុប្បន្ន។

កំណត់អថេរនេះក្នុង `.env` ប្រសិនបើអ្នកមានគម្រោងដំណើរការគំរូ៖

| អថេរ | កន្លែងដែលត្រូវស្វែងរក |
|----------|-----------------|
| `BING_CONNECTION_ID` | ក្នុងគម្រោង Foundry របស់អ្នក បើក **Connections** ជ្រើសការតភ្ជាប់ Bing Search ហើយចម្លង ID ការតភ្ជាប់គម្រោងពេញលេញរបស់វា។ សូមមើល [មគ្គុទ្ទេសក៍ដំឡើង Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools)។ |

## ការដោះស្រាយបញ្ហា

### “ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវបានបរាជ័យចំពោះ tenant” ឬកំហុស AADSTS

ពិនិត្យថតរបស់គម្រោង បន្ទាប់មកដំណើរការ `az login --tenant "<tenant-id>"` ហើយជ្រើសរើស subscription របស់វាម្តងទៀត។ ប្រសិនបើអ្នកកំណត់ `AZURE_TENANT_ID` វាត្រូវតែត្រូវគ្នា។ បំពេញការផ្ទៀងផ្ទាត់ MFA អន្តរកម្ម ឬសំណើសុំការយល់ព្រមណាមួយ។ ប្រសិនបើកំហុសនៅតែបន្ត សូមប្រើលេខកូដ AADSTS ជាក់លាក់ដើម្បីវិនិច្ឆ័យបញ្ហា; ការបង្កើតថតថ្មីមិនផ្តល់សិទ្ធិចូលប្រើគម្រោងដែលមានស្រាប់ទេ។

### 401 ឬ 403 PermissionDenied

ជាទូទៅ **401** មានន័យថាសេវាមិនទទួលយក token៖ ពិនិត្យការចូលគណនី, tenant, project endpoint និង token audience ក្នុង [ផ្ទៀងផ្ទាត់ការដំឡើងរបស់អ្នក](#verify-your-setup)។ **403** បន្ទាប់ពីទទួលបាន token ដោយជោគជ័យ ជាទូទៅមានន័យថាអត្តសញ្ញាណដែលបានចូលគណនីខ្វះតួនាទី **Foundry User** លើគម្រោងនោះ។ ពិនិត្យការផ្តល់សិទ្ធិដែលមានប្រសិទ្ធភាព, scope និងពេលវេលាដែលសិទ្ធិត្រូវបានអនុវត្ត មុនពេលសាកល្បងម្តងទៀត។ ការហៅម៉ូដែល Azure OpenAI ដោយផ្ទាល់បានជោគជ័យ មិនមែនជាភស្តុតាងថាអ្នកមានសិទ្ធិចូលប្រើ Foundry Agent Service ទេ។

### ស្ថានីយបញ្ជាការដំណើរការ ប៉ុន្តែសៀវភៅកត់ត្រាមិនដំណើរការ

ក្នុង VS Code ប្រើ **Select Kernel** ដើម្បីជ្រើសបរិស្ថាន Python ដែលអ្នកបានដំឡើង `requirements.txt`។ ពិនិត្យ `import sys; print(sys.executable)` ក្នុងសៀវភៅកត់ត្រា ប្រសិនបើមិនប្រាកដ។ ស្ថានីយក្នុងម៉ាស៊ីន, kernel ពីចម្ងាយ និង Codespace នីមួយៗអាចមានសម័យ CLI ខុសគ្នា។ ចូលគណនីនៅកន្លែងដែល kernel ដំណើរការ ពិនិត្យថាមានអថេរ shell ចាស់ៗដែលបដិសេធ `.env` ឬអត់ ចាប់ផ្តើម kernel ឡើងវិញ ហើយដំណើរការម្តងទៀតចាប់ពីក្រឡាទីមួយ។ គណនី Azure នៅក្នុង VS Code អាចខុសពី `az account show`; សៀវភៅកត់ត្រាទាំងនេះប្រើគណនីក្រោយដោយចេតនា។

ប្រសិនបើគំរូផ្សេងប្រើ `DefaultAzureCredential` [ខ្សែសង្វាក់ព័ត៌មានសម្គាល់របស់វា](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) អាចជ្រើស service principal ដែលកំណត់រចនាសម្ព័ន្ធតាមបរិស្ថាន, managed identity ឬអត្តសញ្ញាណ VS Code ដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ មុននឹងជ្រើស CLI។ ពិនិត្យថាអត្តសញ្ញាណណាមានតួនាទីក្នុងគម្រោង។ សម្រាប់លំហាត់ក្នុងម៉ាស៊ីនដែលប្រើ CLI សូមប្រើ `AzureCliCredential` ជំនួសឱ្យការផ្តល់សិទ្ធិដល់អត្តសញ្ញាណដែលមិនបានចេតនា។

### បង្អួចចូលគណនីមានបញ្ហានៅលើ Windows ឬមិនអាចបើកពីចម្ងាយបាន

ប្រសិនបើមានកំហុស Windows Web Account Manager (WAM) សូមសាកល្បងចូលតាមកម្មវិធីរុករក៖ ដំណើរការ `az config set core.enable_broker_on_windows=false` បន្ទាប់មក `az login --tenant "<tenant-id>"`។ កំណត់ជម្រើសត្រឡប់ទៅ `true` ដើម្បីស្តារ WAM វិញ។ សម្រាប់ Codespaces, SSH ឬបរិស្ថានផ្សេងទៀតដែលគ្មានកម្មវិធីរុករក សូមដំណើរការ `az login --tenant "<tenant-id>" --use-device-code` **នៅក្នុងស្ថានីយពីចម្ងាយ** ហើយធ្វើតាមការណែនាំរបស់វា។ សូមមើល [ការចូល Azure CLI អន្តរកម្ម](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest)។

### កំហុសផ្ទៀងផ្ទាត់វិញ្ញាបនបត្រ SSL នៅលើ macOS

ប្រសិនបើអ្នកប្រើ macOS ហើយជួបកំហុសដូចជា៖

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

នេះជាបញ្ហាដែលគេដឹងថាកើតមានលើ Python ក្នុង macOS ដែលវិញ្ញាបនបត្រ SSL របស់ប្រព័ន្ធមិនត្រូវបានជឿទុកចិត្តដោយស្វ័យប្រវត្តិ។ សាកល្បងដំណោះស្រាយខាងក្រោមតាមលំដាប់៖

**ជម្រើសទី 1៖ ដំណើរការស្គ្រីប Install Certificates របស់ Python (ណែនាំ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ជម្រើសទី 2៖ ដំឡើង និងប្រើ `truststore`**

```bash
pip install truststore
```

បន្ទាប់មកបន្ថែមខាងក្រោមនេះនៅផ្នែកខាងលើនៃសៀវភៅកត់ត្រា ឬស្គ្រីបរបស់អ្នក មុនពេលហៅបណ្តាញណាមួយ៖

```python
import truststore
truststore.inject_into_ssl()
```

## ជាប់គាំងនៅត្រង់ណាមួយមែនទេ?

ប្រសិនបើអ្នកមានបញ្ហាណាមួយក្នុងការដំណើរការការដំឡើងនេះ សូមចូលរួមក្នុង <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> របស់យើង ឬ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">បង្កើត issue</a>។

## មេរៀនបន្ទាប់

ឥឡូវនេះ អ្នករួចរាល់ដើម្បីដំណើរការកូដសម្រាប់វគ្គសិក្សានេះហើយ។ សូមរីករាយក្នុងការស្វែងយល់បន្ថែមអំពីពិភពនៃ AI Agents! 

[ការណែនាំអំពី AI Agents និងករណីប្រើប្រាស់ Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->