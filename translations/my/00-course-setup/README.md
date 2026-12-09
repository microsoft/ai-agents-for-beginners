# သင်တန်းအတွက် ပြင်ဆင်ခြင်း

## မိတ်ဆက်

ဤသင်ခန်းစာတွင် သင်တန်း၏ နမူနာကုဒ်များကို မည်သို့ run ရမည်ကို လေ့လာပါမည်။

## အခြားသင်ယူသူများနှင့် ပူးပေါင်းပြီး အကူအညီရယူပါ

သင့် repo ကို clone မလုပ်မီ [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) သို့ ဝင်ရောက်၍ ပြင်ဆင်မှုဆိုင်ရာ အကူအညီ၊ သင်တန်းနှင့်ပတ်သက်သော မေးခွန်းများအတွက် အဖြေများ ရယူနိုင်ပြီး အခြားသင်ယူသူများနှင့်လည်း ဆက်သွယ်နိုင်ပါသည်။

## ဤ repo ကို clone သို့မဟုတ် fork လုပ်ပါ

စတင်ရန် GitHub Repository ကို clone သို့မဟုတ် fork လုပ်ပါ။ ထိုသို့လုပ်ခြင်းဖြင့် ကုဒ်ကို run၊ စမ်းသပ်၊ ပြင်ဆင်နိုင်ရန် သင်တန်းအကြောင်းအရာ၏ သင့်ကိုယ်ပိုင်ဗားရှင်းကို ရရှိပါမည်!

ဤအရာကို အောက်ပါလင့်ခ်မှ <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo ကို fork လုပ်ခြင်း</a>

ယခု အောက်ပါလင့်ခ်တွင် ဤသင်တန်း၏ သင် fork လုပ်ထားသော ကိုယ်ပိုင်ဗားရှင်း ရှိနေသင့်ပါသည်။

![Fork လုပ်ထားသော repo](../../../translated_images/my/forked-repo.33f27ca1901baa6a.webp)

### Shallow clone (workshop အတွက် အကြံပြုထားသည် / Codespaces)

  >repository အပြည့်အစုံသည် ကြီးမားနိုင်သည် (~3 GB) history နှင့် ဖိုင်အားလုံးကို ဒေါင်းလုဒ်လုပ်သည့်အခါ ဖြစ်သည်။ Workshop သို့သာ တက်ရောက်မည် သို့မဟုတ် သင်ခန်းစာဖိုင်တွဲ အနည်းငယ်သာ လိုအပ်ပါက shallow clone (သို့မဟုတ် sparse clone) သည် ဒေါင်းလုဒ်လုပ်ရသည့် ပမာဏကို များစွာ လျှော့ချပေးသည်။

#### အမြန် shallow clone — history အနည်းဆုံး၊ ဖိုင်အားလုံး

အောက်ပါ command များရှိ `<your-username>` ကို သင့် fork URL ဖြင့် အစားထိုးပါ (ကြိုက်နှစ်သက်ပါက upstream URL ကိုလည်း သုံးနိုင်သည်).

နောက်ဆုံး commit history ကိုသာ clone လုပ်ရန် (ဒေါင်းလုဒ်ပမာဏ နည်းသည်):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

သတ်မှတ်ထားသော branch ကို clone လုပ်ရန်-

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — blob အနည်းဆုံးနှင့် ရွေးချယ်ထားသော ဖိုင်တွဲများသာ

ဤနည်းလမ်းသည် partial clone နှင့် sparse-checkout ကို အသုံးပြုသည် (Git 2.25+ လိုအပ်ပြီး partial clone ကို ပံ့ပိုးသည့် ခေတ်မီ Git ဗားရှင်းကို အကြံပြုသည်):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo ဖိုင်တွဲထဲသို့ ဝင်ပါ-

```bash
cd ai-agents-for-beginners
```

ထို့နောက် လိုချင်သော ဖိုင်တွဲများကို သတ်မှတ်ပါ (အောက်ပါဥပမာတွင် ဖိုင်တွဲနှစ်ခုကို ပြထားသည်):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

clone လုပ်ပြီး ဖိုင်များကို စစ်ဆေးပြီးနောက် ဖိုင်များသာ လိုအပ်ပြီး နေရာလွတ် ပြန်ရယူလိုပါက (git history မပါ)၊ repository metadata ကို ဖျက်ပါ (💀ပြန်လည်ပြင်ဆင်၍မရပါ — Git လုပ်ဆောင်ချက်အားလုံး ဆုံးရှုံးမည်):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ကို အသုံးပြုခြင်း (စက်တွင်းသို့ ပမာဏများစွာ ဒေါင်းလုဒ်လုပ်ရခြင်းကို ရှောင်ရန် အကြံပြုသည်)

- ဤ repo အတွက် Codespace အသစ်တစ်ခုကို ဖန်တီးရန် [GitHub UI](https://github.com/codespaces).  

- အသစ်ဖန်တီးထားသော codespace ၏ terminal တွင် အထက်ပါ shallow/sparse clone command များထဲမှ တစ်ခုကို run ပြီး သင်လိုအပ်သော သင်ခန်းစာဖိုင်တွဲများကိုသာ Codespace workspace ထဲသို့ ထည့်ပါ။
- လိုအပ်ပါက Codespaces အတွင်း clone လုပ်ပြီးနောက် နေရာလွတ် ထပ်မံရယူရန် .git ကို ဖယ်ရှားပါ (အထက်ပါ ဖယ်ရှားရန် command များကို ကြည့်ပါ).
- မှတ်ချက်- repo ကို Codespaces တွင် တိုက်ရိုက်ဖွင့်လိုပါက (ထပ်မံ clone မလုပ်ဘဲ)၊ Codespaces သည် devcontainer environment ကို တည်ဆောက်မည်ဖြစ်ပြီး သင်လိုအပ်သည်ထက် ပိုမိုသော resource များကို ပြင်ဆင်ပေးနိုင်ကြောင်း သတိပြုပါ။

#### အကြံပြုချက်များ

- ပြင်ဆင်လိုပါက clone URL ကို သင့် fork ဖြင့် အမြဲအစားထိုးပါ/commit လုပ်ရန်။
- နောက်ပိုင်းတွင် history သို့မဟုတ် ဖိုင်များ ပိုလိုအပ်လာပါက ၎င်းတို့ကို fetch လုပ်နိုင်သည်၊ သို့မဟုတ် နောက်ထပ်ဖိုင်တွဲများ ပါဝင်စေရန် sparse-checkout ကို ပြင်ဆင်နိုင်သည်။

## ကုဒ်ကို run ခြင်း

ဤသင်တန်းတွင် AI Agent များ တည်ဆောက်ခြင်းကို လက်တွေ့လေ့ကျင့်ရန် run နိုင်သော Jupyter Notebook များ ပါဝင်သည်။

Foundry notebook များသည် အောက်ပါတို့ကို အသုံးပြုသည်- **Microsoft Agent Framework (MAF)**. `FoundryChatClient` သည် request များကို အောက်ပါနေရာသို့ ပို့သည်- **သင့် Foundry project ရှိ Responses API**. agent နှင့် ၎င်း၏ Python tool များသည် kernel ထဲတွင် run သည်။ `as_agent()` ကို ခေါ်ခြင်းသည် hosted agent ကို publish လုပ်ခြင်း မဟုတ်ပါ။

အောက်ပါညွှန်ကြားချက်များသည် `*-python-agent-framework.ipynb` notebook များအတွက် ဖြစ်သည်။ သီးခြား Azure OpenAI နှင့် local-model notebook များအပါအဝင် အခြား Python နမူနာများတွင် ကိုယ်ပိုင်လိုအပ်ချက်များ ရှိသည်။

## လိုအပ်ချက်များ

- Python 3.12+
  - **မှတ်ချက်**: Python3.12 ကို ထည့်သွင်းမထားပါက ထည့်သွင်းပါ။ ထို့နောက် requirements.txt ဖိုင်မှ မှန်ကန်သောဗားရှင်းများ ထည့်သွင်းနိုင်ရန် python3.12 ဖြင့် သင့် venv ကို ဖန်တီးပါ။
  
    >ဥပမာ

    Python venv directory ကို ဖန်တီးပါ-

    ```bash
    python -m venv venv
    ```

    ထို့နောက် အောက်ပါအတွက် venv environment ကို activate လုပ်ပါ-

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET အသုံးပြုသော နမူနာကုဒ်များအတွက် အောက်ပါတို့ကို ထည့်သွင်းပါ- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) သို့မဟုတ် ၎င်းထက်နောက်ကျသောဗားရှင်း။ ထို့နောက် ထည့်သွင်းထားသော .NET SDK ဗားရှင်းကို စစ်ဆေးပါ-

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — အထောက်အထားစစ်ဆေးရန် လိုအပ်သည်။ အောက်ပါနေရာမှ ထည့်သွင်းပါ- [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — Microsoft Foundry နှင့် Microsoft Foundry Agent Service ကို အသုံးပြုရန်။
- **Microsoft Foundry Project** — deploy လုပ်ထားသော model ပါဝင်သည့် project (ဥပမာ၊ `gpt-5-mini`)။ အောက်ပါ [အဆင့် ၁](#step-1-create-a-microsoft-foundry-project) ကို ကြည့်ပါ။

ဤ repository ၏ root တွင် `requirements.txt` ဖိုင်တစ်ခု ပါဝင်ပြီး နမူနာကုဒ်များကို run ရန် လိုအပ်သော Python package အားလုံး ပါဝင်သည်။

repository ၏ root ရှိ terminal တွင် အောက်ပါ command ကို run ၍ ၎င်းတို့ကို ထည့်သွင်းနိုင်သည်-

```bash
pip install -r requirements.txt
```

ပဋိပက္ခများနှင့် ပြဿနာများကို ရှောင်ရှားရန် Python virtual environment တစ်ခု ဖန်တီးရန် အကြံပြုသည်။

## VSCode ကို ပြင်ဆင်ခြင်း

VSCode တွင် မှန်ကန်သော Python ဗားရှင်းကို အသုံးပြုနေကြောင်း သေချာစေပါ။

![ပုံ](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry နှင့် Microsoft Foundry Agent Service ကို ပြင်ဆင်ခြင်း

### အဆင့် ၁- Microsoft Foundry Project တစ်ခု ဖန်တီးပါ

notebook များကို run ရန် deploy လုပ်ထားသော model ပါဝင်သည့် Microsoft Foundry **project** တစ်ခု လိုအပ်သည်။ အသုံးပြုခွင့်ရှိပြီးသားဖြစ်ပါက အဆင့် ၂ သို့ ကျော်သွားပါ။ မဟုတ်ပါက လက်ရှိ Microsoft Foundry တွင် project ကို ဖန်တီးပါ။ hub မလိုအပ်ပါ။

1. အောက်ပါနေရာသို့ သွားပါ- [ai.azure.com](https://ai.azure.com) ထို့နောက် သင့် Azure account ဖြင့် sign in ဝင်ပါ။
2. အောက်ပါတို့ကို ရွေးပါ- **Create project** ထို့နောက် ညွှန်ကြားချက်များအတိုင်း သင့် project ကို ဖန်တီးပါ။
3. project ထဲတွင် အောက်ပါနေရာသို့ သွားပါ- **Build** → **Models**, ထို့နောက် ပံ့ပိုးထားသော model တစ်ခုကို ရွေးပြီး deploy လုပ်ပါ။

### အဆင့် ၂- သင့် Project Endpoint နှင့် Model Deployment Name ကို ရယူပါ

Microsoft Foundry portal ရှိ သင့် project မှ-

- **Project Endpoint** — အောက်ပါစာမျက်နှာသို့ သွားပါ- **Overview** ထို့နောက် endpoint URL ကို ကူးယူပါ။

![Project Connection String](../../../translated_images/my/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — အောက်ပါနေရာသို့ သွားပါ- **Build** → **Models**, ထို့နောက် deploy လုပ်ထားသော model ကို ရွေးပြီး ၎င်း၏ deployment name ကို မှတ်ထားပါ။

### အဆင့် ၃- အောက်ပါတို့ဖြင့် Azure သို့ sign in ဝင်ပါ- `az login`

အောက်ပါတို့ကို run ပါ- `az login` terminal တစ်ခုတွင် **သင့် Jupyter kernel ကို run နေသော စက် သို့မဟုတ် Codespace ပေါ်တွင်**. အဆင့် ၁ မှ project ပါဝင်သည့် subscription ကို ရွေးပါ။

#### ကိုယ်ပိုင် Microsoft account များ

ကိုယ်ပိုင် Microsoft account တစ်ခု (ဥပမာ `@hotmail.com` သို့မဟုတ် `@outlook.com`) သည် Azure free သို့မဟုတ် pay-as-you-go subscription ရှိပါက ဤ notebook များကို အသုံးပြုနိုင်သည်။ အလုပ် သို့မဟုတ် ကျောင်း account သို့မဟုတ် tenant အသစ် **မလိုအပ်** ပါ။ သင့် subscription သည် Microsoft Entra tenant တစ်ခုနှင့် ချိတ်ဆက်ပြီးဖြစ်သည်။ ၎င်းကို မကြာခဏ အောက်ပါအတိုင်း ခေါ်သည်- **Default Directory**. အသုံးပြုနိုင်သော model deployment နှင့် quota တို့ လိုအပ်ဆဲဖြစ်သည်။ model ခေါ်ဆိုမှုများအတွက် အခကြေးငွေ ကောက်ခံနိုင်သည်။

Azure portal တွင် သင့် subscription ပါဝင်သော directory သို့ ပြောင်းပြီး အောက်ပါတို့ကို ကူးယူပါ- **Microsoft Entra ID → Overview → Tenant ID**. CLI တွင် မှန်ကန်သော subscription ကို ရွေးထားပြီးဖြစ်ပါက `az account show --query tenantId -o tsv` သည် တူညီသော ID ကို ပြပေးသည်။ အောက်ပါ placeholder များကို အစားထိုးပါ (ထောင့်ကွင်းများအပါအဝင်):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **အဘယ်ကြောင့် `az login`?** ဤ notebook များသည် အောက်ပါတို့ကို အသုံးပြုသည်- `AzureCliCredential` ထို့ကြောင့် editor တွင် cache လုပ်ထားသော အခြား account မဟုတ်ဘဲ သင်ရွေးထားသော CLI identity ကို အသုံးပြုသည်။ model API key မလိုအပ်ပါ။ ပုံမှန်အားဖြင့် သင်သည် **မလို** ပါ၊ အောက်ပါတို့ကို ထည့်ပေးရန်- `--scope`။ SDK သည် service အတွက် token တောင်းခံသည်။ CLI က Foundry audience အတွက် ထပ်မံ sign in ဝင်ရန် အတိအလင်း တောင်းဆိုပါက အောက်ပါတို့ကို အသုံးပြုပါ- `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`။ အောက်ပါ `https://` prefix ကို ထိန်းသိမ်းပါ။

#### သင်ယူသူအား project သို့ အသုံးပြုခွင့်ပေးပါ

ဤ notebook များကို ရှိပြီးသား deployment နှင့် တွဲဖက် run ရန် အောက်ပါ role ကို အသုံးပြုပါ- **Foundry User** (ယခင်အမည် **Azure AI User**) အောက်ပါနေရာတွင်- **Foundry project**, သို့မဟုတ် ၎င်း၏ parent resource မှ အမွေဆက်ခံထားသော ညီမျှသည့် data-plane ခွင့်ပြုချက်များကို အသုံးပြုပါ။ ဤ role သည် project inference နှင့် agent တည်ဆောက်ခြင်းကို ပံ့ပိုးသည်။ Azure resource ကို ကြည့်ရှုရန် သို့မဟုတ် စီမံရန် ခွင့်ပြုချက်တစ်ခုတည်းဖြင့် data-plane အသုံးပြုခွင့် မရပါ။ အဆင့် ၁ တွင် project ဖန်တီးခြင်းနှင့် model deploy လုပ်ခြင်းသည် သီးခြားစီမံခန့်ခွဲရေး လုပ်ငန်းများ ဖြစ်သည်။

project ၏ အောက်ပါနေရာတွင်- **Access control (IAM)**, role မထည့်မီ သင်ယူသူ၏ အသုံးပြုခွင့်ကို စစ်ဆေးပါ။ လိုအပ်ပါက ထို scope တွင် role သတ်မှတ်ခွင့်ရှိသူကို တောင်းဆိုပါ (ဥပမာ ထိုနေရာရှိ **Owner** တစ်ဦး) အောက်ပါ command ကို run ရန်။ သင်ယူသူ၏ အောက်ပါတို့ကို အသုံးပြုပါ- **project ၏ tenant ရှိ user object ID**, အီးမေးလ်၊ tenant ID သို့မဟုတ် subscription ID မဟုတ်ပါ။ သင်ယူသူသည် sign in ဝင်ပြီးနောက် အောက်ပါတို့ဖြင့် ရယူနိုင်သည်- `az ad signed-in-user show --query id -o tsv`။ project ၏ Azure **resource ID** (အောက်ပါတို့ဖြင့် အဆုံးသတ်သည်- `/accounts/<account>/projects/<project>`) အပြည့်အစုံကို portal properties မှ ကူးယူပါ။ ၎င်းသည် **မဟုတ်** ပါ၊ HTTPS endpoint မဟုတ်ပါ။

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ဤသည် အောက်ပါနေရာတွင် အကြံပြုထားသော တည်ငြိမ်သည့် role ID ဖြစ်သည်- [Microsoft Learn: Foundry အတွက် role-based access control](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)။ သတ်မှတ်မှုအသစ် အကျိုးသက်ရောက်ရန် မိနစ်အနည်းငယ် စောင့်ပါ။

### အဆင့် ၄- သင့် `.env` ဖိုင်ကို ဖန်တီးပါ

ဥပမာဖိုင်ကို ကူးယူပါ-

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

အောက်ပါတို့ကို ဖွင့်ပါ- `.env` ထို့နောက် ဤတန်ဖိုးနှစ်ခုကို ဖြည့်ပါ-

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → သင့် project → **Overview** စာမျက်နှာ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → deploy လုပ်ထားသော model ၏ deployment name |
| `AZURE_TENANT_ID` (မဖြစ်မနေ မလိုအပ်) | token request များကို project ၏ directory တွင်သာ သတ်မှတ်ရန် အဆင့် ၃ မှ tenant ID ကို ထည့်ပါ။ လက်ရှိအသုံးပြုနေသော CLI directory ကို သုံးရန် မသတ်မှတ်ဘဲ ထားပါ။ |

သင်ခန်းစာအများစုအတွက် ဒါဆို ပြီးပါပြီ! notebook များသည် သင့်အောက်ပါ session မှတစ်ဆင့် အလိုအလျောက် အထောက်အထားစစ်ဆေးမည်- `az login` session။

### အဆင့် ၅- Python Dependency များကို ထည့်သွင်းပါ

```bash
pip install -r requirements.txt
```

၎င်းကို အစောပိုင်းတွင် ဖန်တီးထားသော virtual environment အတွင်း run ပြီး ထို environment ကို notebook ၏ Jupyter kernel အဖြစ် ရွေးပါ။

### ပြင်ဆင်မှုကို စစ်ဆေးပါ

- [ ] အောက်ပါတို့ကို run ပါ- `az account show` kernel ၏ environment တွင်။ အောက်ပါတို့ကို စစ်ဆေးပါ- `tenantId` နှင့် subscription `id` တို့ကို Azure portal ရှိ Foundry project အတွက် ပြထားသော directory နှင့် subscription တို့နှင့် တိုက်ဆိုင်စစ်ဆေးပါ။
- [ ] အောက်ပါတို့ကို run ပါ- `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`။ timestamp တစ်ခု ပြလာခြင်းသည် Entra က Foundry token ထုတ်ပေးခဲ့ကြောင်း ဆိုလိုသည်။ query သည် token ကိုယ်တိုင်ကို မပြသစေရန် ရှောင်ထားသည်။ ၎င်းသည် project ခွင့်ပြုချက်များကို **မစမ်းသပ်** ပါ။
- [ ] ထို subscription ၏ Foundry resource နှင့် project ကို ဖွင့်ပါ။ ၎င်း၏ **Overview → Project endpoint** ကို အောက်ပါတို့နှင့် နှိုင်းယှဉ်ပါ- `AZURE_AI_PROJECT_ENDPOINT` သင့်အောက်ပါနေရာရှိ- `.env`၊ account hostname နှင့် အောက်ပါတို့အပါအဝင်- `/api/projects/<project-name>`။ ထို project ရှိ deployment name ကိုလည်း စစ်ဆေးပါ။ URL တစ်ခုတည်းဖြင့် subscription သို့မဟုတ် tenant ကို ခွဲခြား၍မရပါ။
- [ ] အောက်ပါတို့ပြီးနောက်- `az login`, `az account set` သို့မဟုတ် အောက်ပါတို့ကို `.env` ပြင်ဆင်ပြီးနောက် Jupyter kernel ကို restart လုပ်ပြီး notebook ကို ပထမ cell မှစ၍ run ပါ။ preflight သည် configuration နှင့် token ရယူနိုင်မှုကို စစ်ဆေးသည်။ ပထမဆုံး agent run သည် service အသုံးပြုခွင့်ကို စစ်ဆေးသည်။ အကူအညီတောင်းသည့်အခါ token များ သို့မဟုတ် အရေးကြီးအချက်အလက်များ မဖုံးကွယ်ထားသော account output ကို မမျှဝေပါနှင့်။

## ရွေးချယ်နိုင်သော ပြင်ဆင်မှု- Foundry IQ (Azure AI Search; သင်ခန်းစာ ၅ နှင့် ၁၆)

သင်ခန်းစာ ၅ နှင့် ၁၆ သည် **in-memory knowledge base** ကို မူလအတိုင်း အသုံးပြုသည်။ သင်ခန်းစာ ၅ သည် Search service ကို လုံးဝ ဆက်သွယ်ခြင်းမရှိပါ။ သင်ခန်းစာ ၁၆ သည် အောက်ပါတို့ **နှစ်ခုလုံး** `AZURE_SEARCH_SERVICE_ENDPOINT` နှင့် `AZURE_SEARCH_API_KEY` ကို သတ်မှတ်ထားမှသာ ရှိပြီးသား index သို့ ပြောင်းသည်။ ၎င်းသည် index ကို query လုပ်ရုံသာ ဖြစ်သောကြောင့် **query key**, ကို အသုံးပြုပါ၊ admin key ကို မသုံးပါနှင့်။ index field များအတွက် အောက်ပါတို့ကို ကြည့်ပါ- [သင်ခန်းစာ ၁၆ ၏ ကြိုတင်လိုအပ်ချက်များ](../16-deploying-scalable-agents/README.md#prerequisites) ။

အောက်ပါ RBAC အဆင့်များသည် သီးခြား index ဖန်တီးခြင်းလမ်းညွှန်နှင့် သင့်ကိုယ်ပိုင်ကုဒ်အတွက် ဖြစ်သည်။ သင်ခန်းစာ notebook များအတွက် ၎င်းတို့ကို ကျော်ပါ။ ၎င်းတို့သည် သင်ခန်းစာ ၁၆ တွင် keyless Search ကို ဖွင့်ပေးခြင်း မဟုတ်ပါ။

1. **role-based access ကို ဖွင့်ပါ** သင့် search service တွင်-

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **လိုအပ်သော role များကို သင့်ကိုယ်သင် သတ်မှတ်ပေးပါ** (ဖန်တီးရန်/index များကို load လုပ်ရန်နှင့် query လုပ်ရန်):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **endpoint ကို ထည့်ပါ** သင့်အောက်ပါနေရာသို့- `.env` ဖိုင်-

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → သင့် **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | ရွေးချယ်နိုင်သော သင်ခန်းစာ ၁၆ ပေါင်းစပ်အသုံးပြုမှုအတွက်- Azure portal → သင့် search service → **Settings** → **Keys** → **Manage query keys** |

> **အဘယ်ကြောင့် keyless သုံးရသနည်း?** Admin key များသည် သင့် search service သို့ အပြည့်အဝ ရေးသားခွင့်ပေးပြီး အောက်ပါတို့မှတစ်ဆင့် ပေါက်ကြားနိုင်သည်- `.env` ဖိုင်များ။ RBAC ဖြင့် သင့် `az login` identity ကို အစားထိုးအသုံးပြုသည် — သင်တန်း notebook များ အသုံးပြုသည့် keyless Entra ID ပုံစံနှင့် တူညီသည် (အောက်ပါတို့မှတစ်ဆင့်- `AzureCliCredential` / `DefaultAzureCredential`)။ အောက်ပါတို့ကို ကြည့်ပါ- [role များအသုံးပြု၍ Azure AI Search သို့ ချိတ်ဆက်ခြင်း](https://learn.microsoft.com/azure/search/search-security-rbac).

အောက်ပါတို့ကို ကြည့်ပါ- [Azure AI Search ပြင်ဆင်မှုလမ်းညွှန်](./AzureSearch.md) Python နှင့် .NET ရှိ index ဖန်တီးခြင်း နမူနာအပြည့်အစုံအတွက်။

## Azure OpenAI ကို တိုက်ရိုက်ခေါ်သော Notebook များအတွက် ထပ်ဆောင်းပြင်ဆင်မှု

သင်ခန်းစာ ၂ ရှိ Azure OpenAI မူကွဲနှင့် သင်ခန်းစာ ၆ ရှိ system-message notebook တို့သည် ခေါ်ဆိုမှုများကို **Azure OpenAI** Foundry project မှတစ်ဆင့် မသွားဘဲ တိုက်ရိုက်ပြုလုပ်သည်။ ၎င်းတို့ကို အသုံးပြုသည့် နမူနာများအတွက်သာ အောက်ပါ variable များကို သတ်မှတ်ပါ။ ၎င်းတို့သည် `*-python-agent-framework.ipynb`.

| Variable | ရှာတွေ့နိုင်သည့်နေရာ |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → သင့် **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (ဥပမာ `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | သင် deploy လုပ်ထားသော model ၏အမည် (ဥပမာ `gpt-5-mini`) Responses API ကို ပံ့ပိုးသော |
| `AZURE_OPENAI_API_KEY` | အသုံးပြုပါကသာ ရွေးချယ်နိုင်သည် — key-based auth ကို အသုံးပြုသည့်အခါ `az login` / Entra ID |

> Responses API သည် တည်ငြိမ်သော `/openai/v1/` endpoint ကို အသုံးပြုသောကြောင့် `api-version` မလိုအပ်ပါ။ ဝင်ရောက်အသုံးပြုရန် `az login` ဖြင့် sign in လုပ်ပြီး key မလိုသော Entra ID authentication ကို အသုံးပြုပါ။

## အခြား Provider: MiniMax (OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) context အရွယ်အစားကြီးသော model များကို ပံ့ပိုးပေးသည် (token 204K အထိ) OpenAI-compatible API မှတစ်ဆင့်။ Microsoft Agent Framework ၏ `OpenAIChatClient` သည် မည်သည့် OpenAI-compatible endpoint နှင့်မဆို အလုပ်လုပ်သောကြောင့်၊ အသုံးပြုသည့် သင်ခန်းစာများအတွက် အစားထိုးအနေဖြင့် MiniMax ကို တိုက်ရိုက်အသုံးပြုနိုင်သည် `OpenAIChatClient`.

သင့် `.env` ဖိုင်ထဲသို့ ဤ variable များကို ထည့်ပါ။

| Variable | ရှာတွေ့နိုင်သည့်နေရာ |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | အသုံးပြုပါ `https://api.minimax.io/v1` (မူလတန်ဖိုး) |
| `MINIMAX_MODEL_ID` | အသုံးပြုမည့် model အမည် (ဥပမာ၊ `MiniMax-M3`) |

**ဥပမာ model များ**: `MiniMax-M3` (အကြံပြုထားသည်), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (တုံ့ပြန်မှု ပိုမြန်သည်)။ Model အမည်များနှင့် ရရှိနိုင်မှုများသည် အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်ပြီး၊ သတ်မှတ်ထားသော model တစ်ခုကို အသုံးပြုခွင့်ရရှိမှုသည် သင့်အကောင့်ပေါ် မူတည်နိုင်သည်။

အသုံးပြုသည့် code နမူနာများ `OpenAIChatClient` (ဥပမာ၊ သင်ခန်းစာ ၁၄ ရှိ ဟိုတယ်ဘွတ်ကင် workflow) သတ်မှတ်ထားပါက သင်၏ MiniMax configuration ကို အလိုအလျောက် ရှာဖွေပြီး အသုံးပြုလိမ့်မည်။ `MINIMAX_API_KEY` ကို သတ်မှတ်ထားသည်။

## အခြား Provider: Novita AI (OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) open-source နှင့် နောက်ဆုံးပေါ် LLM များအတွက် OpenAI-compatible API ကို ပံ့ပိုးပေးသည် (DeepSeek၊ Llama၊ Qwen နှင့် အခြားများ)။ Microsoft Agent Framework ၏ `OpenAIChatClient` သည် မည်သည့် OpenAI-compatible endpoint နှင့်မဆို အလုပ်လုပ်သောကြောင့် Azure OpenAI သို့မဟုတ် OpenAI အစား Novita AI ကို တိုက်ရိုက်အသုံးပြုနိုင်သည်။

သင့် `.env` ဖိုင်ထဲသို့ ဤ variable များကို ထည့်ပါ။

| Variable | ရှာတွေ့နိုင်သည့်နေရာ |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | အသုံးပြုပါ `https://api.novita.ai/openai/v1` (မူလတန်ဖိုး) |
| `NOVITA_MODEL_ID` | အသုံးပြုမည့် model အမည် (ဥပမာ၊ `moonshotai/kimi-k3`) |

**ဥပမာ model များ**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`။ Novita AI တွင် အခြား open-source model မျိုးရိုးများစွာကိုလည်း လက်ခံထားသည် (Llama၊ Qwen၊ GLM နှင့် အခြားများ) — လက်ရှိ [Novita AI model library](https://novita.ai/llm-api) တွင် ရရှိနိုင်သော model များနှင့် ၎င်းတို့၏ model ID များစာရင်းကို ကြည့်ပါ။

လက်ရှိနမူနာများသည် `NOVITA_*` variable များကို အလိုအလျောက် အသုံးမပြုပါ။ Novita AI ကို အသုံးပြုရန် သင်လုပ်ဆောင်နေသော နမူနာရှိ `OpenAIChatClient` ကို တည်ဆောက်သည့်အခါ ဤတန်ဖိုးများကို ကိုယ်တိုင်ပေးပို့ပါ။

## အခြား Provider: Foundry Local (Model များကို စက်ပေါ်တွင် လုပ်ဆောင်ပါ)

[Foundry Local](https://foundrylocal.ai) သည် language model များကို ဒေါင်းလုဒ်လုပ်ခြင်း၊ စီမံခန့်ခွဲခြင်းနှင့် ဝန်ဆောင်မှုပေးခြင်းတို့ကို လုပ်ဆောင်သည့် ပေါ့ပါးသော runtime တစ်ခုဖြစ်သည် **သင့်ကိုယ်ပိုင်စက်ပေါ်တွင် အပြည့်အဝ** OpenAI-compatible API မှတစ်ဆင့် — cloud မလိုအပ်ပါ။

Microsoft Agent Framework ၏ `OpenAIChatClient` သည် မည်သည့် OpenAI-compatible endpoint နှင့်မဆို အလုပ်လုပ်သောကြောင့် Foundry Local သည် Azure OpenAI အစား စက်တွင်းတွင် အသုံးပြုနိုင်သော အစားထိုးတစ်ခုဖြစ်သည်။

**၁။ Foundry Local ကို ထည့်သွင်းပါ**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**၂။ Model တစ်ခုကို ဒေါင်းလုဒ်လုပ်ပြီး လုပ်ဆောင်ပါ** (ဤလုပ်ဆောင်မှုက စက်တွင်းဝန်ဆောင်မှုကိုလည်း စတင်ပေးသည်):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**၃။ Python SDK ကို ထည့်သွင်းပါ** model ကို ဖွင့်ပြီး စက်တွင်း endpoint ကို စတင်ရန် အသုံးပြုသည်။

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**၄။ Microsoft Agent Framework ကို သင့်စက်တွင်း model သို့ ချိတ်ဆက်ပါ:**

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

> **မှတ်ချက်:** Foundry Local သည် OpenAI-compatible **Chat Completions** endpoint ကို ပံ့ပိုးပေးသည်။ ၎င်းကို စက်တွင်းဖွံ့ဖြိုးရေးနှင့် offline အခြေအနေများတွင် အသုံးပြုပါ။ အပြည့်အစုံ **Responses API** လုပ်ဆောင်ချက်များ — (အခြေအနေကို မှတ်သားထားသော စကားဝိုင်းများ စသည်တို့ — ကို အသုံးပြုရန်)Azure OpenAI သို့မဟုတ် Microsoft Foundry project ကို အသုံးပြုပါ။

## သင်ခန်းစာ ၈ အတွက် ထပ်ဆောင်းတပ်ဆင်မှု (Bing Grounding Workflow)

သင်ခန်းစာ ၈ ရှိ conditional workflow နမူနာသည် **Bing Search ဖြင့် Grounding**. ကို အသုံးပြုသည်။ ၎င်းအတွက် Foundry project နှင့် ချိတ်ဆက်ထားသော သီးခြား အခကြေးငွေပေးရသည့် Bing resource တစ်ခုနှင့် tool ကို ပံ့ပိုးသော model deployment တစ်ခု လိုအပ်သည်။ Resource ကို စီစဉ်ပေးပြီး ချိတ်ဆက်ပေးရန် project administrator ကို တောင်းဆိုပါ။ နေ့စဉ် notebook အသုံးပြုသူများသည် ရှိပြီးသား project connection ကို အသုံးပြုခွင့်သာ လိုအပ်သည်။ ကြည့်ရန် [Bing Search tools ဖြင့် grounding agent များ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) လက်ရှိတပ်ဆင်မှု အဆင့်များကို ကြည့်ပါ။

ဤ variable ကို `.env` တွင် သတ်မှတ်ပြီး နမူနာကို လုပ်ဆောင်ရန် စီစဉ်ထားပါက အသုံးပြုပါ။

| Variable | ရှာတွေ့နိုင်သည့်နေရာ |
|----------|-----------------|
| `BING_CONNECTION_ID` | သင့် Foundry project တွင် **Connections**, ကို ဖွင့်ပြီး Bing Search connection ကို ရွေးကာ ၎င်း၏ project connection ID အပြည့်အစုံကို ကူးယူပါ။ ကြည့်ရန် [Bing Search တပ်ဆင်မှုလမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## ပြဿနာဖြေရှင်းခြင်း

### “Authentication failed against tenant” သို့မဟုတ် AADSTS အမှားများ

Project ၏ directory ကို စစ်ဆေးပြီးနောက် `az login --tenant "<tenant-id>"` ကို လုပ်ဆောင်ကာ ၎င်း၏ subscription ကို ထပ်မံရွေးချယ်ပါ။ သင် `AZURE_TENANT_ID`ကို သတ်မှတ်ထားပါက ၎င်းသည် ကိုက်ညီရမည်။ MFA သို့မဟုတ် consent အတွက် အပြန်အလှန်လုပ်ဆောင်ရသည့် prompt များကို အပြီးသတ်ပါ။ အမှားဆက်ဖြစ်နေပါက သက်ဆိုင်ရာ AADSTS ကုဒ်ကို အသုံးပြုပြီး ရှာဖွေစစ်ဆေးပါ။ directory အသစ်တစ်ခု ဖန်တီးခြင်းဖြင့် ရှိပြီးသား project ကို အသုံးပြုခွင့် မရနိုင်ပါ။

### 401 သို့မဟုတ် 403 PermissionDenied

A **401** ဆိုသည်မှာ ပုံမှန်အားဖြင့် ဝန်ဆောင်မှုက token ကို လက်မခံကြောင်း ဆိုလိုသည်။ [သင့်တပ်ဆင်မှုကို စစ်ဆေးပါ](#verify-your-setup)တွင် sign-in၊ tenant၊ project endpoint နှင့် token audience တို့ကို စစ်ဆေးပါ။ **403** token ကို အောင်မြင်စွာ ရယူပြီးနောက် ဖြစ်ပါက ပုံမှန်အားဖြင့် sign-in လုပ်ထားသော principal တွင် **Foundry User** role မရှိခြင်းကို ဆိုလိုသည်။ ထပ်မံကြိုးစားမီ ထိရောက်သော assignment၊ scope နှင့် အကျိုးသက်ရောက်ရန် ကြာချိန်တို့ကို စစ်ဆေးပါ။ Azure OpenAI model ကို တိုက်ရိုက်ခေါ်ဆိုမှု အောင်မြင်ခြင်းသည် Foundry Agent Service ကို အသုံးပြုခွင့်ရှိကြောင်း သက်သေမပြပါ။

### terminal အလုပ်လုပ်သော်လည်း notebook အလုပ်မလုပ်ပါ

VS Code တွင် **Select Kernel** ကို အသုံးပြုပြီး `requirements.txt`ထည့်သွင်းထားသော Python ပတ်ဝန်းကျင်ကို ရွေးချယ်ပါ။ မသေချာပါက notebook ထဲရှိ `import sys; print(sys.executable)` ကို စစ်ဆေးပါ။ စက်တွင်း terminal၊ remote kernel နှင့် Codespace တို့တွင် CLI session မတူညီနိုင်သည်။ Kernel လည်ပတ်နေသည့်နေရာတွင် sign in လုပ်ပြီး၊ `.env`ကို အစားထိုးသတ်မှတ်နေသော shell variable အဟောင်းများ ရှိမရှိ စစ်ဆေးပါ။ ထို့နောက် kernel ကို ပြန်စတင်ပြီး ပထမဆုံး cell မှ ပြန်လည်လုပ်ဆောင်ပါ။ VS Code Azure အကောင့်သည် `az account show`နှင့် ကွဲပြားနိုင်သည်။ ဤ notebook များသည် နောက်ဆုံးဖော်ပြထားသည့်အရာကို ရည်ရွယ်ချက်ရှိရှိ အသုံးပြုသည်။

အခြားနမူနာတစ်ခုက `DefaultAzureCredential`, [၎င်း၏ credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) ကို အသုံးပြုပါက CLI ထက် ဦးစွာ environment တွင်သတ်မှတ်ထားသော service principal၊ managed identity သို့မဟုတ် သိမ်းဆည်းထားသော VS Code identity ကို ရွေးချယ်နိုင်သည်။ Project role ရရှိထားသည့် identity ကို စစ်ဆေးပါ။ စက်တွင်း CLI အခြေပြု လေ့ကျင့်ခန်းအတွက် `AzureCliCredential` မရည်ရွယ်ထားသော identity တစ်ခုကို ခွင့်ပြုချက်ပေးမည့်အစား ၎င်းကို အသုံးပြုပါ။

### Windows တွင် sign-in ပြတင်းပေါက် အလုပ်မလုပ်ခြင်း သို့မဟုတ် အဝေးမှ ဖွင့်မရခြင်း

Windows Web Account Manager (WAM) အမှားဖြစ်ပါက browser မှ sign in လုပ်ကြည့်ပါ။ `az config set core.enable_broker_on_windows=false`ကို လုပ်ဆောင်ပြီးနောက် `az login --tenant "<tenant-id>"`သို့ ပြန်သတ်မှတ်ပါ `true` WAM ကို ပြန်လည်အသုံးပြုနိုင်ရန်။ Codespaces၊ SSH သို့မဟုတ် browser မရှိသော အခြားပတ်ဝန်းကျင်တွင် `az login --tenant "<tenant-id>" --use-device-code` **ကို remote terminal တွင်** လုပ်ဆောင်ပြီး ညွှန်ကြားချက်များကို လိုက်နာပါ။ ကြည့်ရန် [အပြန်အလှန်လုပ်ဆောင်သည့် Azure CLI sign-in](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS တွင် SSL Certificate Verification အမှားများ

macOS အသုံးပြုနေစဉ် အောက်ပါကဲ့သို့ အမှားတစ်ခု ကြုံတွေ့ပါက၊

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

ဤသည်မှာ macOS ပေါ်ရှိ Python တွင် ဖြစ်လေ့ရှိသော ပြဿနာဖြစ်ပြီး စနစ်၏ SSL certificate များကို အလိုအလျောက် ယုံကြည်မှုမပြုခြင်းကြောင့် ဖြစ်သည်။ အောက်ပါဖြေရှင်းနည်းများကို အစဉ်လိုက် စမ်းကြည့်ပါ။

**ရွေးချယ်စရာ ၁- Python ၏ Install Certificates script ကို လုပ်ဆောင်ပါ (အကြံပြုထားသည်)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ရွေးချယ်စရာ ၂- `truststore`**

```bash
pip install truststore
```

ကို ထည့်သွင်းပြီး အသုံးပြုပါ။ ထို့နောက် ကွန်ရက်ခေါ်ဆိုမှုများ မပြုလုပ်မီ သင့် notebook သို့မဟုတ် script ၏ အပေါ်ဆုံးတွင် အောက်ပါတို့ကို ထည့်ပါ။

```python
import truststore
truststore.inject_into_ssl()
```

## ဘယ်နေရာမှာ အခက်အခဲရှိနေပါသလဲ။

ဤတပ်ဆင်မှုကို လုပ်ဆောင်ရာတွင် အခက်အခဲရှိပါက ကျွန်ုပ်တို့၏ <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> သို့ ဝင်လာပါ၊ သို့မဟုတ် <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ပြဿနာတစ်ခု ဖွင့်ပါ</a>.

## နောက်သင်ခန်းစာ

ယခုအခါ ဤသင်တန်းအတွက် code ကို လုပ်ဆောင်ရန် အသင့်ဖြစ်ပါပြီ။ AI Agent များအကြောင်း ပိုမိုလေ့လာရင်း ပျော်ရွှင်ပါစေ! 

[AI Agent များနှင့် Agent အသုံးပြုမှုအခြေအနေများ မိတ်ဆက်ခြင်း](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->