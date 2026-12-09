# பாடநெறி அமைப்பு

## அறிமுகம்

இந்தப் பாடநெறியின் குறியீட்டு மாதிரிகளை எவ்வாறு இயக்குவது என்பதை இந்தப் பாடம் விளக்கும்.

## மற்ற கற்றலாளர்களுடன் இணைந்து உதவி பெறுங்கள்

உங்கள் repo-வை clone செய்யத் தொடங்கும் முன், [AI Agents For Beginners Discord சேனலில்](https://aka.ms/ai-agents/discord) இணைந்து அமைப்பு குறித்த உதவி, பாடநெறி குறித்த கேள்விகளுக்கான பதில்களைப் பெறலாம் அல்லது மற்ற கற்றலாளர்களுடன் தொடர்புகொள்ளலாம்.

## இந்த Repo-வை Clone அல்லது Fork செய்யுங்கள்

தொடங்குவதற்கு, GitHub Repository-ஐ clone அல்லது fork செய்யுங்கள். இது பாடநெறி உள்ளடக்கத்தின் தனிப்பட்ட பதிப்பை உங்களுக்கு உருவாக்கித் தரும்; அதில் குறியீட்டை இயக்கலாம், சோதிக்கலாம், மாற்றலாம்!

இதற்கான இணைப்பைக் கிளிக் செய்வதன் மூலம் இதைச் செய்யலாம்: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo-வை fork செய்யுங்கள்</a>

இப்போது பின்வரும் இணைப்பில் இந்தப் பாடநெறியின் தனிப்பட்ட fork செய்யப்பட்ட பதிப்பு உங்களிடம் இருக்க வேண்டும்:

![Fork செய்யப்பட்ட Repo](../../../translated_images/ta/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (பயிலரங்கிற்குப் பரிந்துரைக்கப்படுகிறது / Codespaces)

  >முழு repository பெரிதாக இருக்கலாம் (~3 GB) முழு வரலாற்றையும் எல்லா கோப்புகளையும் பதிவிறக்கும்போது. நீங்கள் பயிலரங்கில் மட்டும் பங்கேற்கிறீர்கள் அல்லது சில பாடக் கோப்புறைகள் மட்டுமே தேவை என்றால், shallow clone (அல்லது sparse clone) மிகக் குறைவாகவே பதிவிறக்கும்.

#### விரைவான shallow clone — குறைந்தபட்ச வரலாறு, எல்லா கோப்புகளும்

பின்வருவதை மாற்றுங்கள்: `<your-username>` கீழே உள்ள கட்டளைகளில் உங்கள் fork URL-ஐக் கொண்டு (அல்லது நீங்கள் விரும்பினால் upstream URL-ஐக் கொண்டு).

சமீபத்திய commit வரலாற்றை மட்டும் clone செய்ய (சிறிய பதிவிறக்கம்):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

குறிப்பிட்ட branch-ஐ clone செய்ய:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — குறைந்தபட்ச blobs மற்றும் தேர்ந்தெடுத்த கோப்புறைகள் மட்டும்

இது partial clone மற்றும் sparse-checkout-ஐப் பயன்படுத்துகிறது (Git 2.25+ தேவை; partial clone ஆதரவு கொண்ட நவீன Git பரிந்துரைக்கப்படுகிறது):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo கோப்புறைக்குச் செல்லுங்கள்:

```bash
cd ai-agents-for-beginners
```

பின்னர் உங்களுக்குத் தேவையான கோப்புறைகளைக் குறிப்பிடுங்கள் (கீழே உள்ள எடுத்துக்காட்டு இரண்டு கோப்புறைகளைக் காட்டுகிறது):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Clone செய்து கோப்புகளைச் சரிபார்த்த பிறகு, கோப்புகள் மட்டும் தேவைப்பட்டு இடத்தை விடுவிக்க விரும்பினால் (git வரலாறு இல்லாமல்), repository metadata-வை நீக்குங்கள் (💀மீட்டெடுக்க முடியாது — அனைத்து Git செயல்பாடுகளையும் இழப்பீர்கள்):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces-ஐப் பயன்படுத்துதல் (பெரிய உள்ளூர் பதிவிறக்கங்களைத் தவிர்க்கப் பரிந்துரைக்கப்படுகிறது)

- இந்த repo-வுக்கு புதிய Codespace-ஐ உருவாக்க இங்கே செல்லுங்கள்: [GitHub UI](https://github.com/codespaces).  

- புதிதாக உருவாக்கிய codespace-ன் terminal-ல், மேலே உள்ள shallow/sparse clone கட்டளைகளில் ஒன்றை இயக்கி, தேவையான பாடக் கோப்புறைகளை மட்டும் Codespace workspace-க்கு கொண்டுவருங்கள்.
- விருப்பத்தேர்வு: Codespaces-க்குள் clone செய்த பிறகு, கூடுதல் இடத்தை மீட்க .git-ஐ நீக்குங்கள் (மேலே உள்ள நீக்கக் கட்டளைகளைப் பார்க்கவும்).
- குறிப்பு: repo-வை நேரடியாக Codespaces-ல் திறக்க விரும்பினால் (கூடுதல் clone இல்லாமல்), Codespaces devcontainer சூழலை உருவாக்கும்; உங்களுக்குத் தேவையானதைவிட அதிகமாக வளங்களை ஒதுக்கலாம் என்பதை நினைவில் கொள்ளுங்கள்.

#### குறிப்புகள்

- திருத்த/commit செய்ய விரும்பினால், clone URL-ஐ எப்போதும் உங்கள் fork URL-ஆக மாற்றுங்கள்.
- பின்னர் கூடுதல் வரலாறு அல்லது கோப்புகள் தேவைப்பட்டால், அவற்றை fetch செய்யலாம் அல்லது கூடுதல் கோப்புறைகளைச் சேர்க்க sparse-checkout-ஐ மாற்றலாம்.

## குறியீட்டை இயக்குதல்

இந்தப் பாடநெறியில் AI Agents உருவாக்குவதில் செய்முறை அனுபவம் பெற இயக்கக்கூடிய Jupyter Notebooks தொகுப்பு உள்ளது.

Foundry notebooks பயன்படுத்துவது **Microsoft Agent Framework (MAF)**. `FoundryChatClient` உங்கள் Foundry திட்டத்தில் உள்ள பின்வருவனுக்கு கோரிக்கைகளை அனுப்புகிறது: **Responses API**. Agent மற்றும் அதன் Python கருவிகள் kernel-ல் இயங்குகின்றன; பின்வருவதை அழைப்பது `as_agent()` hosted agent-ஐ வெளியிடாது.

கீழே உள்ள வழிமுறைகள் பின்வரும் `*-python-agent-framework.ipynb` notebooks-க்குப் பொருந்தும். தனியான Azure OpenAI மற்றும் உள்ளூர் மாதிரி notebooks உள்ளிட்ட பிற Python மாதிரிகளுக்குத் தனித்த முன்தேவைகள் உள்ளன.

## தேவைகள்

- Python 3.12+
  - **குறிப்பு**: Python3.12 நிறுவப்படவில்லை என்றால், அதை நிறுவுவதை உறுதிசெய்யுங்கள். பின்னர் requirements.txt கோப்பிலிருந்து சரியான பதிப்புகள் நிறுவப்படுவதை உறுதிசெய்ய python3.12 மூலம் உங்கள் venv-ஐ உருவாக்குங்கள்.
  
    >எடுத்துக்காட்டு

    Python venv கோப்பகத்தை உருவாக்குங்கள்:

    ```bash
    python -m venv venv
    ```

    பின்னர் பின்வருவதற்கான venv சூழலைச் செயல்படுத்துங்கள்:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET பயன்படுத்தும் குறியீட்டு மாதிரிகளுக்கு, பின்வருவதை நிறுவுவதை உறுதிசெய்யுங்கள்: [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) அல்லது அதற்குப் பிந்தைய பதிப்பு. பின்னர் நிறுவப்பட்ட .NET SDK பதிப்பைச் சரிபாருங்கள்:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — அங்கீகாரத்திற்குத் தேவை. இங்கிருந்து நிறுவுங்கள்: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure சந்தா** — Microsoft Foundry மற்றும் Microsoft Foundry Agent Service-ஐ அணுகுவதற்கு.
- **Microsoft Foundry திட்டம்** — ஒரு மாதிரி deploy செய்யப்பட்ட திட்டம் (எ.கா., `gpt-5-mini`). கீழே உள்ள [படி 1](#step-1-create-a-microsoft-foundry-project) ஐப் பார்க்கவும்.

இந்த repository-ன் root-ல் ஒரு `requirements.txt` கோப்பைச் சேர்த்துள்ளோம்; அதில் குறியீட்டு மாதிரிகளை இயக்கத் தேவையான அனைத்து Python தொகுப்புகளும் உள்ளன.

Repository-ன் root-ல் உள்ள terminal-ல் பின்வரும் கட்டளையை இயக்கி அவற்றை நிறுவலாம்:

```bash
pip install -r requirements.txt
```

முரண்பாடுகளையும் சிக்கல்களையும் தவிர்க்க Python மெய்நிகர் சூழலை உருவாக்கப் பரிந்துரைக்கிறோம்.

## VSCode-ஐ அமைத்தல்

VSCode-ல் சரியான Python பதிப்பைப் பயன்படுத்துவதை உறுதிசெய்யுங்கள்.

![படம்](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry மற்றும் Microsoft Foundry Agent Service-ஐ அமைத்தல்

### படி 1: Microsoft Foundry திட்டத்தை உருவாக்குங்கள்

Notebooks-ஐ இயக்க, deploy செய்யப்பட்ட மாதிரியுடன் கூடிய Microsoft Foundry **திட்டம்** தேவை. ஏற்கனவே ஒன்றை அணுக முடிந்தால், படி 2-க்குச் செல்லுங்கள். இல்லையெனில், தற்போதைய Microsoft Foundry சூழலில் திட்டத்தை உருவாக்குங்கள்; hub தேவையில்லை.

1. இங்கே செல்லுங்கள்: [ai.azure.com](https://ai.azure.com) பின்னர் உங்கள் Azure கணக்கில் உள்நுழையுங்கள்.
2. தேர்ந்தெடுக்கவும்: **Create project** பின்னர் வழிமுறைகளைப் பின்பற்றி உங்கள் திட்டத்தை உருவாக்குங்கள்.
3. திட்டத்தில் இங்கு செல்லுங்கள்: **Build** → **Models**, ஆதரிக்கப்படும் மாதிரியைத் தேர்ந்தெடுத்து deploy செய்யுங்கள்.

### படி 2: உங்கள் திட்ட endpoint மற்றும் மாதிரி deployment பெயரைப் பெறுங்கள்

Microsoft Foundry portal-ல் உள்ள உங்கள் திட்டத்திலிருந்து:

- **திட்ட Endpoint** — பின்வரும் **Overview** பக்கத்திற்குச் சென்று endpoint URL-ஐ நகலெடுங்கள்.

![திட்ட இணைப்புச் சரம்](../../../translated_images/ta/project-endpoint.8cf04c9975bbfbf1.webp)

- **மாதிரி Deployment பெயர்** — இங்கு செல்லுங்கள்: **Build** → **Models**, deploy செய்த மாதிரியைத் தேர்ந்தெடுத்து அதன் deployment பெயரைக் குறித்துக்கொள்ளுங்கள்.

### படி 3: இதைப் பயன்படுத்தி Azure-ல் உள்நுழையுங்கள்: `az login`

இயக்குங்கள்: `az login` ஒரு terminal-ல் **உங்கள் Jupyter kernel இயங்கும் கணினியில் அல்லது Codespace-ல்**. படி 1-ல் உருவாக்கிய திட்டத்தைக் கொண்ட சந்தாவைத் தேர்ந்தெடுங்கள்.

#### தனிப்பட்ட Microsoft கணக்குகள்

ஒரு தனிப்பட்ட Microsoft கணக்கு (உதாரணமாக `@hotmail.com` அல்லது `@outlook.com`) Azure இலவச அல்லது பயன்படுத்திய அளவுக்கே கட்டணம் செலுத்தும் சந்தாவுடன் இந்த notebooks-ஐப் பயன்படுத்தலாம். உங்களுக்கு வேலை அல்லது பள்ளிக் கணக்கோ புதிய tenant-ஓ **தேவையில்லை** . உங்கள் சந்தா ஏற்கனவே Microsoft Entra tenant-உடன் இணைக்கப்பட்டுள்ளது; அது பெரும்பாலும் இவ்வாறு அழைக்கப்படுகிறது: **Default Directory**. இருப்பினும், கிடைக்கக்கூடிய மாதிரி deployment மற்றும் quota தேவை; மாதிரி அழைப்புகளுக்குக் கட்டணம் விதிக்கப்படலாம்.

Azure portal-ல், உங்கள் சந்தாவைக் கொண்ட directory-க்கு மாறி பின்வருவதை நகலெடுங்கள்: **Microsoft Entra ID → Overview → Tenant ID**. CLI-ல் ஏற்கனவே சரியான சந்தா தேர்ந்தெடுக்கப்பட்டிருந்தால், `az account show --query tenantId -o tsv` அதே ID-ஐ வழங்கும். கீழே உள்ள இடப்பிடிப்புகளை மாற்றுங்கள் (கோண அடைப்புக்குறிகள் உட்பட):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ஏன் `az login`?** இந்த notebooks பயன்படுத்துவது `AzureCliCredential` எனவே அவை உங்கள் editor-ல் cache செய்யப்பட்ட வேறொரு கணக்கை அல்ல, நீங்கள் தேர்ந்தெடுத்த CLI அடையாளத்தைப் பயன்படுத்துகின்றன. மாதிரி API key தேவையில்லை. பொதுவாக நீங்கள் **தேவையில்லை** இதை வழங்க `--scope`: SDK சேவைக்கான token-ஐக் கோருகிறது. Foundry audience-க்காக மீண்டும் உள்நுழைய CLI வெளிப்படையாகக் கேட்டால், இதைப் பயன்படுத்துங்கள்: `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. பின்வரும் `https://` முன்னொட்டை வைத்திருங்கள்.

#### கற்றலாளருக்குத் திட்ட அணுகலை வழங்குங்கள்

ஏற்கனவே உள்ள deployment-ல் இந்த notebooks-ஐ இயக்க, பின்வரும் பாத்திரத்தைப் பயன்படுத்துங்கள்: **Foundry User** (முன்பு **Azure AI User**) பின்வரும் **Foundry திட்டத்தில்**, அல்லது அதன் தாய் resource-லிருந்து பெறப்பட்ட அதற்குச் சமமான data-plane அனுமதிகளைப் பயன்படுத்துங்கள். இந்தப் பாத்திரம் திட்ட inference மற்றும் agents உருவாக்கத்தை ஆதரிக்கிறது. Azure resource-ஐப் பார்க்க அல்லது நிர்வகிக்க உள்ள அனுமதி மட்டும் data-plane அணுகலை வழங்காது. படி 1-ல் திட்டத்தை உருவாக்குவதும் மாதிரியை deploy செய்வதும் தனியான நிர்வாகப் பணிகள்.

திட்டத்தின் **Access control (IAM)**, பகுதியில், பாத்திரத்தைச் சேர்க்கும் முன் கற்றலாளரின் அணுகலைச் சரிபாருங்கள். தேவைப்பட்டால், அந்த வரம்பில் பாத்திரங்களை ஒதுக்க அனுமதியுள்ள ஒருவரிடம் (உதாரணமாக அங்குள்ள **Owner** இடம்) பின்வரும் கட்டளையை இயக்கக் கேளுங்கள். கற்றலாளரின் **திட்ட tenant-ல் உள்ள பயனர் object ID-ஐப்**, பயன்படுத்துங்கள்; மின்னஞ்சல், tenant ID அல்லது subscription ID-ஐ அல்ல. கற்றலாளர் உள்நுழைந்த பிறகு இதைப் பயன்படுத்திப் பெறலாம்: `az ad signed-in-user show --query id -o tsv`. திட்டத்தின் முழு Azure **resource ID-ஐ** (இவ்வாறு முடிவடையும் `/accounts/<account>/projects/<project>`) portal பண்புகளிலிருந்து நகலெடுங்கள்; அது **அல்ல** HTTPS endpoint.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

இது பின்வரும் ஆவணத்தில் பரிந்துரைக்கப்பட்ட நிலையான பாத்திர ID: [Microsoft Learn: Foundry-க்கான பாத்திர அடிப்படையிலான அணுகல் கட்டுப்பாடு](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). புதிய ஒதுக்கீடு நடைமுறைக்கு வர சில நிமிடங்கள் காத்திருங்கள்.

### படி 4: உங்கள் `.env` கோப்பை உருவாக்குங்கள்

எடுத்துக்காட்டுக் கோப்பை நகலெடுங்கள்:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

திறக்கவும்: `.env` பின்னர் இந்த இரண்டு மதிப்புகளை நிரப்புங்கள்:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| மாறி | எங்கே கண்டறிவது |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → உங்கள் திட்டம் → **Overview** பக்கம் |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → நீங்கள் deploy செய்த மாதிரியின் deployment பெயர் |
| `AZURE_TENANT_ID` (விருப்பத்தேர்வு) | Token கோரிக்கைகளைத் திட்டத்தின் directory-க்கு வரையறுக்க படி 3-ல் பெற்ற tenant ID-ஐ அமைக்கவும். செயலில் உள்ள CLI directory-ஐப் பயன்படுத்த அமைக்காமல் விடவும். |

பெரும்பாலான பாடங்களுக்கு அவ்வளவுதான்! Notebooks உங்கள் பின்வரும் `az login` அமர்வு மூலம் தானாக அங்கீகரிக்கும்.

### படி 5: Python சார்புகளை நிறுவுங்கள்

```bash
pip install -r requirements.txt
```

முன்பு உருவாக்கிய மெய்நிகர் சூழலில் இதை இயக்கி, பின்னர் அந்தச் சூழலை notebook-ன் Jupyter kernel ஆகத் தேர்ந்தெடுங்கள்.

### உங்கள் அமைப்பைச் சரிபாருங்கள்

- [ ] இயக்குங்கள்: `az account show` kernel சூழலில். பின்வருவதையும் சரிபாருங்கள்: `tenantId` மற்றும் சந்தாவை `id` Azure portal-ல் Foundry திட்டத்திற்குக் காட்டப்படும் directory மற்றும் சந்தாவுடன் ஒப்பிட்டு.
- [ ] இயக்குங்கள்: `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. நேர முத்திரை இருந்தால் Entra ஒரு Foundry token-ஐ வழங்கியுள்ளது; query token-ஐ அச்சிடுவதைத் தவிர்க்கிறது. இது திட்ட அனுமதிகளைச் சோதிப்பது **இல்லை** .
- [ ] அந்தச் சந்தாவின் Foundry resource மற்றும் திட்டத்தைத் திறக்கவும். அதன் **Overview → Project endpoint** ஐ இதனுடன் ஒப்பிடுங்கள்: `AZURE_AI_PROJECT_ENDPOINT` உங்கள் `.env`இல் உள்ளதை; கணக்கின் hostname மற்றும் `/api/projects/<project-name>`உட்பட. அதே திட்டத்தில் deployment பெயரைச் சரிபாருங்கள். URL மட்டும் சந்தாவையோ tenant-ஐயோ அடையாளம் காட்டாது.
- [ ] பின்வருவதற்குப் பிறகு: `az login`, `az account set` அல்லது ஒரு `.env` திருத்தத்திற்குப் பிறகு, Jupyter kernel-ஐ மீண்டும் தொடங்கி, notebook-ஐ முதல் செல்லிலிருந்து இயக்குங்கள். Preflight உள்ளமைவையும் token பெறுவதையும் சரிபார்க்கிறது; முதல் agent இயக்கம் சேவை அணுகலைச் சரிபார்க்கிறது. உதவி கேட்கும்போது tokens அல்லது மறைக்கப்படாத கணக்கு வெளியீட்டைப் பகிர வேண்டாம்.

## விருப்ப அமைப்பு: Foundry IQ (Azure AI Search; பாடங்கள் 5 மற்றும் 16)

பாடங்கள் 5 மற்றும் 16 இயல்பாகப் பயன்படுத்துவது **நினைவகத்தில் உள்ள அறிவுத் தளம்** . பாடம் 5 Search சேவையைத் தொடர்புகொள்வதில்லை. பாடம் 16 ஏற்கனவே உள்ள index-க்கு மாறுவது **இரண்டும்** `AZURE_SEARCH_SERVICE_ENDPOINT` மற்றும் `AZURE_SEARCH_API_KEY` அமைக்கப்பட்டால் மட்டுமே. அது index-ஐ query செய்வதால், பின்வரும் சாவியைப் பயன்படுத்துங்கள்: **query key**, admin key அல்ல. Index புலங்களுக்கு இதைப் பார்க்கவும்: [பாடம் 16-ன் முன்தேவைகள்](../16-deploying-scalable-agents/README.md#prerequisites) .

கீழே உள்ள RBAC படிகள் தனியான index உருவாக்க வழிகாட்டிக்கும் உங்கள் சொந்தக் குறியீட்டுக்கும் பொருந்தும். பாட notebooks-க்கு அவற்றைத் தவிர்க்கவும்; அவை பாடம் 16-ல் keyless Search-ஐ இயக்காது.

1. **பாத்திர அடிப்படையிலான அணுகலை இயக்குங்கள்** உங்கள் search சேவையில்:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **தேவையான பாத்திரங்களை உங்களுக்கு ஒதுக்குங்கள்** (உருவாக்குதல்/indexes-ஐ ஏற்றுதல் மற்றும் query செய்தல்):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Endpoint-ஐச் சேர்க்கவும்** உங்கள் `.env` கோப்பில்:

| மாறி | எங்கே கண்டறிவது |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → உங்கள் **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | விருப்பத்தேர்வான பாடம் 16 ஒருங்கிணைப்புக்கு: Azure portal → உங்கள் search சேவை → **Settings** → **Keys** → **Manage query keys** |

> **ஏன் keyless?** Admin keys உங்கள் search சேவைக்கு முழு எழுதும் அணுகலை வழங்குகின்றன; அவை பின்வரும் `.env` கோப்புகள் வழியாகக் கசியலாம். RBAC மூலம், அதற்குப் பதிலாக உங்கள் `az login` அடையாளம் பயன்படுத்தப்படுகிறது — பாடநெறி notebooks பயன்படுத்தும் அதே keyless Entra ID முறை (இதன் வழியாக `AzureCliCredential` / `DefaultAzureCredential`). இதைப் பார்க்கவும்: [பாத்திரங்களைப் பயன்படுத்தி Azure AI Search-உடன் இணைத்தல்](https://learn.microsoft.com/azure/search/search-security-rbac).

இதைப் பார்க்கவும்: [Azure AI Search அமைப்பு வழிகாட்டி](./AzureSearch.md) Python மற்றும் .NET-ல் முழுமையான index உருவாக்க மாதிரிகளுக்கு.

## Azure OpenAI-ஐ நேரடியாக அழைக்கும் Notebooks-க்கான கூடுதல் அமைப்பு

பாடம் 2-இல் உள்ள Azure OpenAI மாறுபாடும், பாடம் 6-இல் உள்ள system-message நோட்டுப் புத்தகமும் நேரடியாக அழைக்கின்றன **Azure OpenAI** Foundry திட்டத்தின் வழியாகச் செல்லாமல். அவற்றைப் பயன்படுத்தும் மாதிரிகளுக்கு மட்டுமே பின்வரும் மாறிகளை அமைக்கவும்; அவை தேவையில்லை `*-python-agent-framework.ipynb`.

| மாறி | எங்கே காணலாம் |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → உங்கள் **Azure OpenAI** வளம் → **Keys and Endpoint** → Endpoint (எ.கா., `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | நீங்கள் பயன்படுத்த விரும்பும் பயன்படுத்தப்பட்டுள்ள மாதிரியின் பெயர் (எ.கா., `gpt-5-mini`) Responses API-ஐ ஆதரிக்கும் |
| `AZURE_OPENAI_API_KEY` | விசை அடிப்படையிலான அங்கீகாரத்தைப் பயன்படுத்தினால் மட்டுமே விருப்பத்திற்குரியது; `az login` / Entra ID |

> Responses API நிலையான `/openai/v1/` முனையத்தைப் பயன்படுத்துகிறது; எனவே `api-version` தேவையில்லை. உள்நுழையுங்கள் `az login` விசையில்லா Entra ID அங்கீகாரத்தைப் பயன்படுத்த.

## மாற்று வழங்குநர்: MiniMax (OpenAI-உடன் இணக்கமானது)

[MiniMax](https://platform.minimaxi.com/) பெரிய சூழல் அளவுள்ள மாதிரிகளை வழங்குகிறது (204K டோக்கன்கள் வரை) OpenAI-உடன் இணக்கமான API வழியாக. Microsoft Agent Framework-இன் `OpenAIChatClient` எந்த OpenAI-உடன் இணக்கமான முனையத்துடனும் செயல்படுவதால், பயன்படுத்தும் பாடங்களுக்கு நேரடி மாற்றாக MiniMax-ஐப் பயன்படுத்தலாம் `OpenAIChatClient`.

இந்த மாறிகளை உங்கள் `.env` கோப்பில் சேர்க்கவும்:

| மாறி | எங்கே காணலாம் |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | பயன்படுத்தவும் `https://api.minimax.io/v1` (இயல்புநிலை மதிப்பு) |
| `MINIMAX_MODEL_ID` | பயன்படுத்த வேண்டிய மாதிரியின் பெயர் (எ.கா., `MiniMax-M3`) |

**மாதிரி மாதிரிகள்**: `MiniMax-M3` (பரிந்துரைக்கப்படுகிறது), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (வேகமான பதில்கள்). மாதிரிகளின் பெயர்களும் கிடைப்புத்தன்மையும் காலப்போக்கில் மாறலாம்; குறிப்பிட்ட மாதிரியை அணுக உங்கள் கணக்கு அனுமதி தேவைப்படலாம்.

பயன்படுத்தும் குறியீட்டு மாதிரிகள் `OpenAIChatClient` (எ.கா., பாடம் 14-இன் ஹோட்டல் முன்பதிவுப் பணிப்பாய்வு) உங்கள் MiniMax அமைப்பைக் கண்டறிந்து தானாகப் பயன்படுத்தும் `MINIMAX_API_KEY` அமைக்கப்பட்டிருந்தால்.

## மாற்று வழங்குநர்: Novita AI (OpenAI-உடன் இணக்கமானது)

[Novita AI](https://novita.ai/llm-api) திறந்த மூல மற்றும் முன்னணி LLM-களுக்கான OpenAI-உடன் இணக்கமான API-ஐ வழங்குகிறது (DeepSeek, Llama, Qwen மற்றும் பல). Microsoft Agent Framework-இன் `OpenAIChatClient` எந்த OpenAI-உடன் இணக்கமான முனையத்துடனும் செயல்படுவதால், Azure OpenAI அல்லது OpenAI-க்கு நேரடி மாற்றாக Novita AI-ஐப் பயன்படுத்தலாம்.

இந்த மாறிகளை உங்கள் `.env` கோப்பில் சேர்க்கவும்:

| மாறி | எங்கே காணலாம் |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | பயன்படுத்தவும் `https://api.novita.ai/openai/v1` (இயல்புநிலை மதிப்பு) |
| `NOVITA_MODEL_ID` | பயன்படுத்த வேண்டிய மாதிரியின் பெயர் (எ.கா., `moonshotai/kimi-k3`) |

**மாதிரி மாதிரிகள்**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI பல்வேறு பிற திறந்த மூல மாதிரி குடும்பங்களையும் வழங்குகிறது (Llama, Qwen, GLM மற்றும் பல) — தற்போதைய பட்டியலையும் மாதிரி ID-களையும் அறிய [Novita AI மாதிரி நூலகத்தைப்](https://novita.ai/llm-api) பார்க்கவும்.

தற்போதைய மாதிரிகள் தானாகப் பயன்படுத்துவதில்லை `NOVITA_*` மாறிகளை. Novita AI-ஐப் பயன்படுத்த, நீங்கள் இயக்கும் மாதிரியில் `OpenAIChatClient` உருவாக்கும்போது இந்த மதிப்புகளை வெளிப்படையாக வழங்கவும்.

## மாற்று வழங்குநர்: Foundry Local (சாதனத்திலேயே மாதிரிகளை இயக்குங்கள்)

[Foundry Local](https://foundrylocal.ai) மொழி மாதிரிகளைப் பதிவிறக்கி, நிர்வகித்து, வழங்கும் இலகுவான இயக்கச் சூழலாகும் **முழுவதுமாக உங்கள் கணினியிலேயே** OpenAI-உடன் இணக்கமான API வழியாக — மேகம் தேவையில்லை.

Microsoft Agent Framework-இன் `OpenAIChatClient` எந்த OpenAI-உடன் இணக்கமான முனையத்துடனும் செயல்படுவதால், Azure OpenAI-க்கு உள்ளூரிலேயே நேரடி மாற்றாக Foundry Local பயன்படும்.

**1. Foundry Local-ஐ நிறுவவும்**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ஒரு மாதிரியைப் பதிவிறக்கி இயக்கவும்** (இதனால் உள்ளூர் சேவையும் தொடங்கப்படும்):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK-ஐ நிறுவவும்** மாதிரியை ஏற்றி உள்ளூர் முனையத்தைத் தொடங்க இதைப் பயன்படுத்தவும்:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework-ஐ உங்கள் உள்ளூர் மாதிரியைப் பயன்படுத்துமாறு அமைக்கவும்:**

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

> **குறிப்பு:** Foundry Local, OpenAI-உடன் இணக்கமான **Chat Completions** முனையத்தை வழங்குகிறது. உள்ளூர் மேம்பாடு மற்றும் இணையமில்லாச் சூழல்களுக்கு இதைப் பயன்படுத்தவும். முழுமையான **Responses API** அம்சத் தொகுப்பு (நிலைநிறுத்தப்பட்ட உரையாடல்கள் போன்றவை)தேவையெனில், Azure OpenAI அல்லது Microsoft Foundry திட்டத்தைப் பயன்படுத்தவும்.

## பாடம் 8-க்கான கூடுதல் அமைப்பு (Bing Grounding பணிப்பாய்வு)

பாடம் 8-இல் உள்ள நிபந்தனைப் பணிப்பாய்வு மாதிரி, **Bing Search மூலம் Grounding செய்வதைப்**. பயன்படுத்துகிறது. இதற்கு உங்கள் Foundry திட்டத்துடன் இணைக்கப்பட்ட தனியான கட்டண Bing வளமும், அந்தக் கருவியை ஆதரிக்கும் மாதிரி deployment-மும் தேவை. வளத்தை ஏற்படுத்தி இணைக்க திட்ட நிர்வாகியிடம் கேளுங்கள்; அன்றாடம் நோட்டுப் புத்தகத்தைப் பயன்படுத்துபவர்களுக்கு ஏற்கெனவே உள்ள திட்ட இணைப்பைப் பயன்படுத்தும் அனுமதி மட்டுமே தேவை. தற்போதைய அமைவு படிகளுக்கு [Bing Search கருவிகளைக் கொண்ட grounding முகவர்கள்](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) என்பதைப் பார்க்கவும்.

இந்த மாதிரியை இயக்கத் திட்டமிட்டால், இந்த மாறியை `.env` இல் அமைக்கவும்:

| மாறி | எங்கே காணலாம் |
|----------|-----------------|
| `BING_CONNECTION_ID` | உங்கள் Foundry திட்டத்தில், **இணைப்புகள்**, என்பதைத் திறந்து, Bing Search இணைப்பைத் தேர்ந்தெடுத்து, அதன் முழு திட்ட இணைப்பு ID-ஐ நகலெடுக்கவும். பார்க்கவும்: [Bing Search அமைவு வழிகாட்டி](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## சிக்கல் தீர்த்தல்

### “tenant-க்கு எதிரான அங்கீகாரம் தோல்வியடைந்தது” அல்லது AADSTS பிழைகள்

திட்டத்தின் directory-ஐச் சரிபார்த்து, பின்னர் `az login --tenant "<tenant-id>"` இயக்கி அதன் subscription-ஐ மீண்டும் தேர்ந்தெடுக்கவும். நீங்கள் `AZURE_TENANT_ID`அமைத்திருந்தால், அது பொருந்த வேண்டும். ஊடாடும் MFA அல்லது ஒப்புதல் கோரிக்கைகளை நிறைவு செய்யவும். பிழை தொடர்ந்தால், அதை ஆராய குறிப்பிட்ட AADSTS குறியீட்டைப் பயன்படுத்தவும்; புதிய directory-ஐ உருவாக்குவது ஏற்கெனவே உள்ள திட்டத்திற்கான அணுகலை வழங்காது.

### 401 அல்லது 403 PermissionDenied

ஒரு **401** பொதுவாகச் சேவை token-ஐ ஏற்கவில்லை என்பதைக் குறிக்கும்: உள்நுழைவு, tenant, திட்ட முனையம் மற்றும் token audience ஆகியவற்றைச் சரிபார்க்கவும் [உங்கள் அமைப்பைச் சரிபார்க்கவும்](#verify-your-setup). வெற்றிகரமாக token பெற்ற பிறகு வரும் **403** பொதுவாக உள்நுழைந்துள்ள முதன்மை அடையாளத்துக்கு அந்தத் திட்டத்தில் **Foundry User** பங்கு இல்லை என்பதைக் குறிக்கும். மீண்டும் முயற்சிக்கும் முன் செயலிலுள்ள ஒதுக்கீடு, scope மற்றும் அது செயல்பட எடுத்துக்கொள்ளும் நேரத்தைச் சரிபார்க்கவும். Azure OpenAI மாதிரியை நேரடியாக வெற்றிகரமாக அழைப்பது, Foundry Agent Service-ஐ அணுக முடியும் என்பதை நிரூபிக்காது.

### முனையம் இயங்குகிறது; ஆனால் நோட்டுப் புத்தகம் இயங்கவில்லை

VS Code-இல், **கர்னலைத் தேர்ந்தெடு** என்பதைப் பயன்படுத்தி, நீங்கள் நிறுவியுள்ள Python சூழலைத் தேர்ந்தெடுக்கவும் `requirements.txt`. உறுதியாகத் தெரியாவிட்டால், நோட்டுப் புத்தகத்தில் `import sys; print(sys.executable)` என்பதைச் சரிபார்க்கவும். உள்ளூர் முனையம், தொலைநிலைக் கர்னல், Codespace ஆகியவற்றில் CLI அமர்வுகள் வேறுபடலாம். கர்னல் இயங்கும் இடத்தில் உள்நுழையவும்; பழைய shell மாறிகள் `.env`ஐ மேலெழுதுகிறதா எனச் சரிபார்த்து, கர்னலை மறுதொடக்கம் செய்து முதல் கலத்திலிருந்து மீண்டும் இயக்கவும். VS Code Azure கணக்கு `az account show`இலிருந்து வேறுபட்டிருக்கலாம்; இந்த நோட்டுப் புத்தகங்கள் திட்டமிட்டே பிந்தையதைப் பயன்படுத்துகின்றன.

வேறொரு மாதிரி `DefaultAzureCredential`, [அதன் நற்சான்றிதழ் சங்கிலி](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI-க்கு முன்பாக, சூழலில் அமைக்கப்பட்ட சேவை முதன்மை அடையாளம், நிர்வகிக்கப்பட்ட அடையாளம் அல்லது தற்காலிகச் சேமிப்பிலுள்ள VS Code அடையாளத்தைத் தேர்ந்தெடுக்கலாம். திட்டப் பங்கு எந்த அடையாளத்திற்கு உள்ளது என்பதைச் சரிபார்க்கவும். உள்ளூர் CLI-அடிப்படையிலான பயிற்சிக்கு, எதிர்பாராத அடையாளத்திற்கு அனுமதிகளை வழங்குவதற்குப் பதிலாக `AzureCliCredential` பயன்படுத்தவும்.

### Windows-இல் உள்நுழைவு சாளரம் தோல்வியடைகிறது அல்லது தொலைநிலையில் திறக்க முடியவில்லை

Windows Web Account Manager (WAM) பிழை ஏற்பட்டால், உலாவி உள்நுழைவை முயற்சிக்கவும்: `az config set core.enable_broker_on_windows=false`இயக்கி, பின்னர் `az login --tenant "<tenant-id>"`என்பதற்கு மீண்டும் அமைக்கவும் `true` WAM-ஐ மீட்டமைக்க. Codespaces, SSH அல்லது உலாவி இல்லாத வேறொரு சூழலில், `az login --tenant "<tenant-id>" --use-device-code` **தொலைநிலை முனையத்தில்** இயக்கி, அதன் வழிமுறைகளைப் பின்பற்றவும். பார்க்கவும்: [Azure CLI-இல் ஊடாடும் உள்நுழைவு](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS-இல் SSL சான்றிதழ் சரிபார்ப்புப் பிழைகள்

நீங்கள் macOS பயன்படுத்தும்போது இதுபோன்ற பிழை ஏற்பட்டால்:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOS-இல் Python-க்கு ஏற்படும் அறியப்பட்ட சிக்கல் இது; இதில் கணினி SSL சான்றிதழ்கள் தானாக நம்பகமானவையாகக் கருதப்படுவதில்லை. பின்வரும் தீர்வுகளை வரிசையாக முயற்சிக்கவும்:

**விருப்பம் 1: Python-இன் Install Certificates script-ஐ இயக்கவும் (பரிந்துரைக்கப்படுகிறது)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**விருப்பம் 2: நிறுவி இதைப் பயன்படுத்தவும் `truststore`**

```bash
pip install truststore
```

பின்னர், எந்தவொரு பிணைய அழைப்பையும் செய்வதற்கு முன், உங்கள் நோட்டுப் புத்தகம் அல்லது script-இன் தொடக்கத்தில் பின்வருவதைச் சேர்க்கவும்:

```python
import truststore
truststore.inject_into_ssl()
```

## எங்காவது சிக்கிக்கொண்டீர்களா?

இந்த அமைப்பை இயக்குவதில் ஏதேனும் சிக்கல் இருந்தால், எங்கள் <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord-இல்</a> இணையுங்கள் அல்லது <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ஒரு சிக்கலைப் பதிவு செய்யவும்</a>.

## அடுத்த பாடம்

இந்தப் பாடத்திற்கான குறியீட்டை இயக்க இப்போது நீங்கள் தயாராகிவிட்டீர்கள். AI முகவர்களின் உலகைப் பற்றி மேலும் கற்றுக்கொள்ளுங்கள்! 

[AI முகவர்களுக்கான அறிமுகமும் முகவர் பயன்பாட்டு நிகழ்வுகளும்](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->