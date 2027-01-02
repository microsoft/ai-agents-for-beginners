# သင်တန်းပြင်ဆင်ခြင်း

## မိတ်ဆက်

ဤသင်ခန်းစာတွင် သင်တန်း၏ ကုဒ်နမူနာများကို မည်သို့ run ရမည်ကို လေ့လာပါမည်။

## အခြားသင်ယူသူများနှင့် ဆက်သွယ်ပြီး အကူအညီရယူပါ

သင့် repo ကို clone မလုပ်မီ [AI Agents For Beginners Discord ချန်နယ်](https://aka.ms/ai-agents/discord) သို့ဝင်ရောက်ပြီး ပြင်ဆင်မှုအတွက် အကူအညီ၊ သင်တန်းနှင့်ပတ်သက်သည့် မေးခွန်းများ မေးမြန်းနိုင်သလို အခြားသင်ယူသူများနှင့်လည်း ဆက်သွယ်နိုင်ပါသည်။

## ဤ Repo ကို Clone သို့မဟုတ် Fork လုပ်ပါ

စတင်ရန် GitHub Repository ကို clone သို့မဟုတ် fork လုပ်ပါ။ ထိုသို့ပြုလုပ်ခြင်းဖြင့် ကုဒ်ကို run၊ စမ်းသပ်၊ ပြင်ဆင်နိုင်မည့် သင်တန်းပစ္စည်းများ၏ ကိုယ်ပိုင်မိတ္တူကို ရရှိပါမည်။!

လင့်ခ်ကို နှိပ်၍ <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo ကို fork လုပ်ပါ</a>

ယခု သင့်ကိုယ်ပိုင် fork လုပ်ထားသော ဤသင်တန်းမိတ္တူကို အောက်ပါလင့်ခ်တွင် ရရှိသင့်ပါပြီ-

![Fork လုပ်ထားသော Repo](../../../translated_images/my/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (အလုပ်ရုံဆွေးနွေးပွဲအတွက် အကြံပြုထားသည် / Codespaces)

  >Repository တစ်ခုလုံးသည် အရွယ်အစားကြီးနိုင်သည် (~3 GB) မှတ်တမ်းအပြည့်အစုံနှင့် ဖိုင်အားလုံးကို ဒေါင်းလုဒ်လုပ်သည့်အခါ ဖြစ်သည်။ အလုပ်ရုံဆွေးနွေးပွဲကိုသာ တက်ရောက်မည် သို့မဟုတ် သင်ခန်းစာဖိုင်တွဲအနည်းငယ်သာ လိုအပ်ပါက shallow clone (သို့မဟုတ် sparse clone) လုပ်ခြင်းဖြင့် ဒေါင်းလုဒ်ပမာဏကို များစွာလျှော့ချနိုင်သည်။

#### အမြန် shallow clone — မှတ်တမ်းအနည်းဆုံး၊ ဖိုင်အားလုံး

အောက်ပါ command များရှိ `<your-username>` ကို သင့် fork URL ဖြင့် အစားထိုးပါ (သို့မဟုတ် နှစ်သက်ပါက upstream URL ဖြင့် အစားထိုးပါ).

နောက်ဆုံး commit မှတ်တမ်းများကိုသာ clone လုပ်ရန် (ဒေါင်းလုဒ်အရွယ်အစား သေးငယ်):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

သတ်မှတ်ထားသော branch တစ်ခုကို clone လုပ်ရန်-

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### တစ်စိတ်တစ်ပိုင်း (sparse) clone — blob အနည်းဆုံး + ရွေးချယ်ထားသော ဖိုင်တွဲများသာ

ဤနည်းသည် partial clone နှင့် sparse-checkout ကို အသုံးပြုသည် (Git 2.25+ လိုအပ်ပြီး partial clone ကို ပံ့ပိုးသော ခေတ်မီ Git ကို အသုံးပြုရန် အကြံပြုသည်):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo ဖိုင်တွဲထဲသို့ ဝင်ပါ-

```bash
cd ai-agents-for-beginners
```

ထို့နောက် လိုအပ်သော ဖိုင်တွဲများကို သတ်မှတ်ပါ (အောက်ပါဥပမာတွင် ဖိုင်တွဲနှစ်ခုကို ပြထားသည်):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

clone လုပ်ပြီး ဖိုင်များကို စစ်ဆေးပြီးနောက်၊ ဖိုင်များသာ လိုအပ်ပြီး နေရာလွတ် ပြန်ရလိုပါက (git မှတ်တမ်းမပါဘဲ)ဆိုလျှင် repository metadata ကို ဖျက်ပါ (💀ပြန်ပြင်၍မရပါ — Git လုပ်ဆောင်ချက်အားလုံး ဆုံးရှုံးသွားပါမည်):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ကို အသုံးပြုခြင်း (စက်တွင်းသို့ ဖိုင်ကြီးများ ဒေါင်းလုဒ်လုပ်ခြင်းကို ရှောင်ရန် အကြံပြုသည်)

- ဤ repo အတွက် Codespace အသစ်တစ်ခုကို ဖန်တီးရန် [GitHub UI](https://github.com/codespaces).  

- အသစ်ဖန်တီးထားသော Codespace ၏ terminal တွင် shallow/အထက်ပါ sparse clone command များထဲမှ တစ်ခုကို run ပြီး လိုအပ်သော သင်ခန်းစာဖိုင်တွဲများကို Codespace workspace ထဲသို့ ယူပါ။
- ရွေးချယ်နိုင်သည်- Codespaces အတွင်း clone လုပ်ပြီးနောက် နေရာလွတ်ပိုရရန် .git ကို ဖယ်ရှားပါ (ဖယ်ရှားရန် command များကို အထက်တွင် ကြည့်ပါ).
- မှတ်ချက်- repo ကို Codespaces တွင် တိုက်ရိုက်ဖွင့်လိုပါက (ထပ်မံ clone မလုပ်ဘဲ)Codespaces သည် devcontainer ပတ်ဝန်းကျင်ကို တည်ဆောက်မည်ဖြစ်ပြီး လိုအပ်သည်ထက် ပိုမိုသောအရာများကို ပြင်ဆင်ပေးနိုင်ကြောင်း သတိပြုပါ။

#### အကြံပြုချက်များ

- ပြင်ဆင်လိုပါက clone URL ကို သင့် fork URL ဖြင့် အမြဲအစားထိုးပါ/commit လုပ်ပါ။
- နောက်ပိုင်းတွင် မှတ်တမ်း သို့မဟုတ် ဖိုင်များ ပိုလိုအပ်ပါက ၎င်းတို့ကို fetch လုပ်နိုင်သည် သို့မဟုတ် sparse-checkout ကို ချိန်ညှိ၍ ဖိုင်တွဲများ ထပ်ထည့်နိုင်သည်။

## ကုဒ်ကို Run ခြင်း

ဤသင်တန်းတွင် AI Agent များ တည်ဆောက်ခြင်းကို ကိုယ်တိုင်လက်တွေ့ လုပ်ဆောင်နိုင်ရန် run လုပ်၍ရသော Jupyter Notebook များ ပါဝင်သည်။

Foundry notebook များသည် **Microsoft Agent Framework (MAF)**. `FoundryChatClient` သင့် Foundry project ရှိ **Responses API သို့ တောင်းဆိုမှုများ ပေးပို့သည်**. Agent နှင့် ၎င်း၏ Python tool များသည် kernel အတွင်းတွင် run သည်။ ခေါ်ဆိုခြင်းသည် `as_agent()` hosted agent တစ်ခုကို မထုတ်ဝေပါ။

အောက်ပါညွှန်ကြားချက်များသည် `*-python-agent-framework.ipynb` notebook များအတွက် သက်ဆိုင်သည်။ သီးခြား Azure OpenAI နှင့် local-model notebook များအပါအဝင် အခြား Python နမူနာများတွင် ၎င်းတို့၏ ကိုယ်ပိုင်လိုအပ်ချက်များ ရှိသည်။

## လိုအပ်ချက်များ

- Python 3.12+
  - **မှတ်ချက်**: Python3.12 ကို မတပ်ဆင်ရသေးပါက တပ်ဆင်ပါ။ ထို့နောက် requirements.txt ဖိုင်မှ မှန်ကန်သောဗားရှင်းများကို ထည့်သွင်းနိုင်ရန် python3.12 ကို အသုံးပြုပြီး သင့် venv ကို ဖန်တီးပါ။
  
    >ဥပမာ

    Python venv ဖိုင်တွဲကို ဖန်တီးပါ-

    ```bash
    python -m venv venv
    ```

    ထို့နောက် အောက်ပါတို့အတွက် venv ပတ်ဝန်းကျင်ကို အသက်သွင်းပါ-

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET အသုံးပြုမည့် နမူနာကုဒ်များအတွက် .NET 10+ ကို အသုံးပြုပါ။ တပ်ဆင်ထားကြောင်း သေချာစေရန် [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) သို့မဟုတ် နောက်ပိုင်းဗားရှင်းကို တပ်ဆင်ပါ။ ထို့နောက် တပ်ဆင်ထားသော .NET SDK ဗားရှင်းကို စစ်ဆေးပါ-

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — အထောက်အထားစိစစ်ရန် လိုအပ်သည်။ ဤနေရာမှ တပ်ဆင်ပါ- [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — Microsoft Foundry နှင့် Microsoft Foundry Agent Service ကို အသုံးပြုရန်။
- **Microsoft Foundry Project** — model တစ်ခု deploy လုပ်ထားသော project (ဥပမာ၊ `gpt-5-mini`)။ ကြည့်ပါ [အဆင့် 1](#step-1-create-a-microsoft-foundry-project) အောက်တွင်။

ဤ repository ၏ root တွင် `requirements.txt` ကုဒ်နမူနာများကို run ရန် လိုအပ်သော Python package အားလုံးပါဝင်သည့် ဖိုင်တစ်ခုကို ထည့်ထားပါသည်။

repository ၏ root ရှိ terminal တွင် အောက်ပါ command ကို run ခြင်းဖြင့် ၎င်းတို့ကို ထည့်သွင်းနိုင်ပါသည်-

```bash
pip install -r requirements.txt
```

ပဋိပက္ခများနှင့် ပြဿနာများကို ရှောင်ရှားရန် Python virtual environment တစ်ခု ဖန်တီးရန် အကြံပြုပါသည်။

## VSCode ကို ပြင်ဆင်ခြင်း

VSCode တွင် Python ဗားရှင်းမှန်ကန်ကြောင်း သေချာပါစေ။

![ပုံ](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry နှင့် Microsoft Foundry Agent Service ကို ပြင်ဆင်ခြင်း

### အဆင့် 1- Microsoft Foundry Project တစ်ခု ဖန်တီးပါ

notebook များကို run ရန် deploy လုပ်ထားသော model ပါရှိသည့် Microsoft Foundry **project** တစ်ခု လိုအပ်သည်။ ရှိပြီးသား project ကို အသုံးပြုခွင့်ရှိပါက အဆင့် 2 သို့ ကျော်သွားပါ။ မရှိပါက လက်ရှိ Microsoft Foundry ပတ်ဝန်းကျင်တွင် project ကို ဖန်တီးပါ။ hub မလိုအပ်ပါ။

1. သွားရန် [ai.azure.com](https://ai.azure.com) ပြီး Azure အကောင့်ဖြင့် ဝင်ရောက်ပါ။
2. ရွေးချယ်ပါ **Create project** ပြီး project ဖန်တီးရန် ညွှန်ကြားချက်များကို လိုက်နာပါ။
3. project ထဲတွင် **Build** → **Models**, သို့ သွားပြီး ပံ့ပိုးထားသော model တစ်ခုကို ရွေးကာ deploy လုပ်ပါ။

### အဆင့် 2- Project Endpoint နှင့် Model Deployment Name ကို ရယူပါ

Microsoft Foundry portal ရှိ သင့် project မှ-

- **Project Endpoint** — **Overview** စာမျက်နှာသို့ သွားပြီး endpoint URL ကို ကူးယူပါ။

![Project Connection String](../../../translated_images/my/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — **Build** → **Models**, သို့ သွားပြီး deploy လုပ်ထားသော model ကို ရွေးကာ ၎င်း၏ deployment name ကို မှတ်သားပါ။

### အဆင့် 3- Azure သို့ ဝင်ရောက်ပါ `az login`

run ပါ `az login` terminal တစ်ခုတွင် **Jupyter kernel ကို run သည့် စက် သို့မဟုတ် Codespace တွင်**. အဆင့် 1 မှ project ပါဝင်သော subscription ကို ရွေးပါ။

#### ကိုယ်ပိုင် Microsoft အကောင့်များ

ကိုယ်ပိုင် Microsoft အကောင့်တစ်ခု (ဥပမာ `@hotmail.com` သို့မဟုတ် `@outlook.com`) Azure အခမဲ့ သို့မဟုတ် အသုံးပြုသလောက်ပေးချေသည့် subscription ဖြင့် ဤ notebook များကို အသုံးပြုနိုင်သည်။ သင် **မ** အလုပ် သို့မဟုတ် ကျောင်းအကောင့်၊ tenant အသစ် မလိုအပ်ပါ။ သင့် subscription သည် မကြာခဏ **Default Directory**. ဟုခေါ်သော Microsoft Entra tenant တစ်ခုနှင့် ချိတ်ဆက်ပြီးသားဖြစ်သည်။ အသုံးပြုနိုင်သော model deployment နှင့် quota လိုအပ်နေဆဲဖြစ်ပြီး model ခေါ်ဆိုမှုများအတွက် ကုန်ကျစရိတ် ရှိနိုင်သည်။

Azure portal တွင် သင့် subscription ပါဝင်သော directory သို့ ပြောင်းပြီး အောက်ပါတို့ကို ကူးယူပါ- **Microsoft Entra ID → Overview → Tenant ID**. CLI တွင် မှန်ကန်သော subscription ကို ရွေးထားပြီးဖြစ်ပါက `az account show --query tenantId -o tsv` သည် တူညီသော ID ကို ပြန်ပေးသည်။ အောက်ပါ placeholder များကို အစားထိုးပါ (ထောင့်ကွင်းများအပါအဝင်):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **အဘယ်ကြောင့် `az login`?** ဤ notebook များသည် `AzureCliCredential` ကို အသုံးပြုသဖြင့် သင့် editor တွင် cache လုပ်ထားသော အခြားအကောင့်မဟုတ်ဘဲ သင်ရွေးထားသည့် CLI အထောက်အထားကို အသုံးပြုသည်။ Model API key မလိုအပ်ပါ။ ပုံမှန်အားဖြင့် **မ** ပေးပို့ပါ `--scope`။ SDK သည် ဝန်ဆောင်မှုအတွက် token ကို တောင်းယူသည်။ Foundry audience အတွက် ထပ်မံဝင်ရောက်ရန် CLI က အတိအလင်း တောင်းဆိုပါက `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`ကို အသုံးပြုပါ။ `https://` prefix ကို မပြောင်းပါနှင့်။

#### သင်ယူသူအား project ကို အသုံးပြုခွင့်ပေးပါ

ရှိပြီးသား deployment တစ်ခုနှင့် ဤ notebook များကို run ရန် **Foundry User** (ယခင်က **Azure AI User**) ကို **Foundry project**, တွင် အသုံးပြုပါ၊ သို့မဟုတ် မိဘရင်းမြစ်မှ အမွေဆက်ခံရရှိသော တူညီသည့် data-plane ခွင့်ပြုချက်များကို အသုံးပြုပါ။ ဤ role သည် project inference နှင့် agent တည်ဆောက်ခြင်းကို ပံ့ပိုးသည်။ Azure resource ကို ကြည့်ရှုရန် သို့မဟုတ် စီမံရန် ခွင့်ပြုချက်ရှိရုံဖြင့် data-plane အသုံးပြုခွင့် မရပါ။ အဆင့် 1 တွင် project ဖန်တီးခြင်းနှင့် model deploy လုပ်ခြင်းတို့သည် သီးခြား စီမံခန့်ခွဲရေးလုပ်ငန်းများ ဖြစ်သည်။

project ၏ **Access control (IAM)**, တွင် role မထည့်မီ သင်ယူသူ၏ အသုံးပြုခွင့်ကို စစ်ဆေးပါ။ လိုအပ်ပါက ထို scope တွင် role သတ်မှတ်ခွင့်ရှိသူတစ်ဦးကို တောင်းဆိုပါ (ဥပမာ **Owner** တစ်ဦးကို) အောက်ပါ command ကို run ရန်။ သင်ယူသူ၏ **project ၏ tenant ထဲရှိ user object ID**, ကို အသုံးပြုပါ၊ အီးမေးလ်၊ tenant ID သို့မဟုတ် subscription ID မဟုတ်ပါ။ ဝင်ရောက်ပြီးနောက် သင်ယူသူသည် ၎င်းကို `az ad signed-in-user show --query id -o tsv`ဖြင့် ရယူနိုင်သည်။ project ၏ Azure **resource ID** (ဖြစ်ပြီး `/accounts/<account>/projects/<project>`) ဖြင့် အဆုံးသတ်သည်။ ၎င်းသည် **မဟုတ်ပါ** HTTPS endpoint။

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ဤသည်မှာ အကြံပြုထားသော တည်ငြိမ်သည့် role ID ဖြစ်သည်။ ကြည့်ရန် [Microsoft Learn: Foundry အတွက် role-based access control](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)။ အသစ်သတ်မှတ်ထားသော assignment အသက်ဝင်ရန် မိနစ်အနည်းငယ် စောင့်ပါ။

### အဆင့် 4- သင့် `.env` ဖိုင်ကို ဖန်တီးပါ

နမူနာဖိုင်ကို ကူးယူပါ-

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

ဖွင့်ပါ `.env` ပြီး ဤတန်ဖိုးနှစ်ခုကို ဖြည့်ပါ-

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | ရယူရမည့်နေရာ |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → သင့် project → **Overview** စာမျက်နှာ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → deploy လုပ်ထားသော model ၏ deployment name |
| `AZURE_TENANT_ID` (ရွေးချယ်နိုင်သည်) | token တောင်းဆိုမှုများကို project ၏ directory သို့ သတ်မှတ်ရန် အဆင့် 3 မှ tenant ID ကို ထည့်ပါ။ လက်ရှိ CLI directory ကို အသုံးပြုရန် မသတ်မှတ်ဘဲထားပါ။ |

သင်ခန်းစာအများစုအတွက် ဒါပါပဲ! notebook များသည် သင့် `az login` session မှတစ်ဆင့် အလိုအလျောက် အထောက်အထားစိစစ်ပါမည်။

### အဆင့် 5- Python Dependencies များကို ထည့်သွင်းပါ

```bash
pip install -r requirements.txt
```

အစောပိုင်းက ဖန်တီးထားသော virtual environment အတွင်းတွင် ၎င်းကို run ပြီး ထို environment ကို notebook ၏ Jupyter kernel အဖြစ် ရွေးချယ်ပါ။

### သင့်ပြင်ဆင်မှုကို အတည်ပြုပါ

- [ ] run ပါ `az account show` kernel ၏ environment တွင်။ `tenantId` နှင့် subscription ကို စစ်ဆေးပါ `id` Azure portal ရှိ Foundry project အတွက် ပြထားသော directory နှင့် subscription တို့နှင့် နှိုင်းယှဉ်ပါ။
- [ ] run ပါ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`။ အချိန်တံဆိပ်တစ်ခု ပေါ်လာခြင်းသည် Entra က Foundry token ထုတ်ပေးလိုက်သည်ကို ဆိုလိုသည်။ ဤ query သည် token ကိုယ်တိုင်ကို မထုတ်ပြဘဲ စစ်ဆေးသည်။ ၎င်းသည် **မ** project ခွင့်ပြုချက်များကို စမ်းသပ်ခြင်း မဟုတ်ပါ။
- [ ] ထို subscription ၏ Foundry resource နှင့် project ကို ဖွင့်ပါ။ ၎င်း၏ **Overview → Project endpoint** ကို `AZURE_AI_PROJECT_ENDPOINT` သင့် `.env`ရှိ account hostname နှင့် `/api/projects/<project-name>`အပါအဝင် နှိုင်းယှဉ်ပါ။ ထို project ထဲရှိ deployment name ကို စစ်ဆေးပါ။ URL တစ်ခုတည်းဖြင့် subscription သို့မဟုတ် tenant ကို မသိနိုင်ပါ။
- [ ] ပြီးနောက် `az login`, `az account set` သို့မဟုတ် `.env` ပြင်ဆင်ပြီးပါက Jupyter kernel ကို ပြန်စတင်ပြီး notebook ကို ပထမဆုံး cell မှ run ပါ။ ကြိုတင်စစ်ဆေးမှုသည် configuration နှင့် token ရယူမှုကို စစ်ဆေးပြီး ပထမဆုံး agent run သည် ဝန်ဆောင်မှုအသုံးပြုခွင့်ကို စစ်ဆေးသည်။ အကူအညီတောင်းရာတွင် token များ သို့မဟုတ် အကောင့်အချက်အလက်များကို မဖုံးကွယ်ဘဲ မမျှဝေပါနှင့်။

## ရွေးချယ်နိုင်သော ပြင်ဆင်မှု- Foundry IQ (Azure AI Search; သင်ခန်းစာ 5 နှင့် 16)

သင်ခန်းစာ 5 နှင့် 16 တွင် **memory အတွင်းရှိ knowledge base** ကို မူလအနေဖြင့် အသုံးပြုသည်။ သင်ခန်းစာ 5 သည် Search ဝန်ဆောင်မှုကို လုံးဝ မဆက်သွယ်ပါ။ သင်ခန်းစာ 16 သည် **နှစ်ခုလုံး** `AZURE_SEARCH_SERVICE_ENDPOINT` နှင့် `AZURE_SEARCH_API_KEY` သတ်မှတ်ထားမှသာ ရှိပြီးသား index ကို အသုံးပြုသည်။ ၎င်းသည် index ကို query လုပ်ရုံသာဖြစ်သောကြောင့် **query key**, ကို အသုံးပြုပြီး admin key ကို မသုံးပါနှင့်။ ကြည့်ရန် [သင်ခန်းစာ 16 ၏ ကြိုတင်လိုအပ်ချက်များ](../16-deploying-scalable-agents/README.md#prerequisites) တွင် index field များကို ကြည့်ပါ။

အောက်ပါ RBAC အဆင့်များသည် သီးခြား index ဖန်တီးခြင်းလမ်းညွှန်နှင့် သင့်ကိုယ်ပိုင်ကုဒ်အတွက် ဖြစ်သည်။ သင်ခန်းစာ notebook များအတွက် ကျော်သွားပါ။ ၎င်းတို့က သင်ခန်းစာ 16 တွင် key မလိုသော Search အသုံးပြုမှုကို ဖွင့်ပေးခြင်း မရှိပါ။

1. **Role-based access ကို ဖွင့်ပါ** သင့် Search ဝန်ဆောင်မှုတွင်-

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **လိုအပ်သော role များကို သင့်ကိုယ်သင် သတ်မှတ်ပါ** (ဖန်တီးရန်/index များကို တင်ပြီး query လုပ်ရန်):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **endpoint ကို ထည့်ပါ** သင့် `.env` ဖိုင်ထဲသို့-

| Variable | ရယူရမည့်နေရာ |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → သင့် **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | ရွေးချယ်နိုင်သော သင်ခန်းစာ 16 ပေါင်းစည်းမှုအတွက်- Azure portal → သင့် Search ဝန်ဆောင်မှု → **Settings** → **Keys** → **Manage query keys** |

> **Key မသုံးရခြင်း၏ အကြောင်းရင်း?** Admin key များသည် သင့် Search ဝန်ဆောင်မှုအပေါ် စာရေးခွင့်အပြည့်ပေးပြီး `.env` ဖိုင်များမှတစ်ဆင့် ပေါက်ကြားနိုင်သည်။ RBAC ကို အသုံးပြုပါက သင့် `az login` အထောက်အထားကို အသုံးပြုသည် — သင်တန်း notebook များ အသုံးပြုသည့် key မလိုသော Entra ID ပုံစံအတိုင်းဖြစ်သည် (မှတစ်ဆင့် `AzureCliCredential` / `DefaultAzureCredential`)။ ကြည့်ရန် [Role များဖြင့် Azure AI Search သို့ ချိတ်ဆက်ခြင်း](https://learn.microsoft.com/azure/search/search-security-rbac).

ကြည့်ရန် [Azure AI Search ပြင်ဆင်မှုလမ်းညွှန်](./AzureSearch.md) တွင် Python နှင့် .NET အတွက် index အပြည့်အစုံ ဖန်တီးသည့် နမူနာများကို ကြည့်ပါ။

## Azure OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုသော Notebook များအတွက် ထပ်ဆောင်းပြင်ဆင်မှု

Lesson 2 ရှိ Azure OpenAI ဗားရှင်းနှင့် Lesson 6 ရှိ system-message notebook တို့သည် တိုက်ရိုက်ခေါ်ဆိုသည် **Azure OpenAI ကို** Foundry project တစ်ခုမှတစ်ဆင့် မသွားဘဲ။ ၎င်းတို့ကို အသုံးပြုသည့် နမူနာများအတွက်သာ အောက်ပါ variable များကို သတ်မှတ်ပါ။ ၎င်းတို့သည် `*-python-agent-framework.ipynb`.

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → သင့် **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (ဥပမာ `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | သင် deploy လုပ်ထားသော model ၏ အမည် (ဥပမာ `gpt-5-mini`) Responses API ကို ပံ့ပိုးပေးသော |
| `AZURE_OPENAI_API_KEY` | key-based auth ကို အသုံးပြုသည့်အခါမှသာ ရွေးချယ်နိုင်သည်၊ `az login` / Entra ID |

> Responses API သည် တည်ငြိမ်သော `/openai/v1/` endpoint ကို အသုံးပြုသောကြောင့် `api-version` မလိုအပ်ပါ။ key မလိုသော Entra ID authentication ကို အသုံးပြုရန် `az login` ဖြင့် sign in လုပ်ပါ။

## အစားထိုး ပံ့ပိုးသူ: MiniMax (OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) သည် context အရွယ်အစားကြီးမားသော model များကို ပံ့ပိုးပေးသည် (token 204K အထိ) OpenAI-compatible API မှတစ်ဆင့်။ Microsoft Agent Framework ၏ `OpenAIChatClient` သည် OpenAI-compatible endpoint မည်သည့်အမျိုးအစားနှင့်မဆို အလုပ်လုပ်သောကြောင့်၊ အသုံးပြုသည့် lesson များတွင် MiniMax ကို အစားထိုးအဖြစ် တိုက်ရိုက်အသုံးပြုနိုင်သည် `OpenAIChatClient`.

ဤ variable များကို သင့် `.env` ဖိုင်ထဲသို့ ထည့်ပါ:

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | အသုံးပြုပါ `https://api.minimax.io/v1` (မူလတန်ဖိုး) |
| `MINIMAX_MODEL_ID` | အသုံးပြုမည့် model အမည် (ဥပမာ `MiniMax-M3`) |

**ဥပမာ model များ**: `MiniMax-M3` (အကြံပြုထားသည်), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ပိုမိုမြန်ဆန်သော တုံ့ပြန်မှုများ). Model အမည်များနှင့် ရရှိနိုင်မှုတို့သည် အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်ပြီး၊ သတ်မှတ်ထားသော model တစ်ခုကို အသုံးပြုခွင့်ရရှိမှုသည် သင့်အကောင့်အပေါ် မူတည်နိုင်သည်။

အသုံးပြုသည့် code နမူနာများ `OpenAIChatClient` (ဥပမာ၊ Lesson 14 ရှိ ဟိုတယ်ဘွတ်ကင်လုပ်ငန်းစဉ်) သည် သင့် MiniMax configuration ကို အလိုအလျောက် ရှာဖွေပြီး အသုံးပြုမည် `MINIMAX_API_KEY` ကို သတ်မှတ်ထားပါက။

## အစားထိုး ပံ့ပိုးသူ: Novita AI (OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) သည် open-source နှင့် ခေတ်မီ LLM များအတွက် OpenAI-compatible API ကို ပံ့ပိုးပေးသည် (DeepSeek, Llama, Qwen နှင့် အခြားအရာများ). Microsoft Agent Framework ၏ `OpenAIChatClient` သည် OpenAI-compatible endpoint မည်သည့်အမျိုးအစားနှင့်မဆို အလုပ်လုပ်သောကြောင့်၊ Novita AI ကို Azure OpenAI သို့မဟုတ် OpenAI အစား တိုက်ရိုက်အသုံးပြုနိုင်သည်။

ဤ variable များကို သင့် `.env` ဖိုင်ထဲသို့ ထည့်ပါ:

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | အသုံးပြုပါ `https://api.novita.ai/openai/v1` (မူလတန်ဖိုး) |
| `NOVITA_MODEL_ID` | အသုံးပြုမည့် model အမည် (ဥပမာ `moonshotai/kimi-k3`) |

**ဥပမာ model များ**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI သည် အခြား open-source model မျိုးရိုးများစွာကိုလည်း လက်ခံဝန်ဆောင်မှုပေးသည် (Llama, Qwen, GLM နှင့် အခြားအရာများ) — လက်ရှိရရှိနိုင်သော model များနှင့် ၎င်းတို့၏ model ID များကို သိရှိရန် [Novita AI model library](https://novita.ai/llm-api) ကို ကြည့်ပါ။

လက်ရှိ နမူနာများသည် `NOVITA_*` variable များကို အလိုအလျောက် အသုံးမပြုပါ။ Novita AI ကို အသုံးပြုရန်၊ သင်အသုံးပြုနေသော နမူနာတွင် `OpenAIChatClient` ကို တည်ဆောက်သည့်အခါ ဤတန်ဖိုးများကို အတိအလင်း ပေးပါ။

## အစားထိုး ပံ့ပိုးသူ: Foundry Local (စက်ပေါ်တွင် Model များကို အသုံးပြုပါ)

[Foundry Local](https://foundrylocal.ai) သည် language model များကို ဒေါင်းလုဒ်လုပ်၊ စီမံခန့်ခွဲပြီး ဝန်ဆောင်မှုပေးသည့် ပေါ့ပါးသော runtime တစ်ခုဖြစ်သည် **သင့်ကိုယ်ပိုင်စက်ပေါ်တွင်သာ** OpenAI-compatible API မှတစ်ဆင့် — cloud မလိုအပ်ပါ။

Microsoft Agent Framework ၏ `OpenAIChatClient` သည် OpenAI-compatible endpoint မည်သည့်အမျိုးအစားနှင့်မဆို အလုပ်လုပ်သောကြောင့် Foundry Local ကို Azure OpenAI အစား စက်တွင်းတွင် တိုက်ရိုက်အသုံးပြုနိုင်သည်။

**၁။ Foundry Local ကို ထည့်သွင်းပါ**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**၂။ Model တစ်ခုကို ဒေါင်းလုဒ်လုပ်ပြီး run ပါ** (ဤအဆင့်သည် စက်တွင်းဝန်ဆောင်မှုကိုလည်း စတင်ပေးသည်):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**၃။ Python SDK ကို ထည့်သွင်းပါ** ၎င်းကို model တင်ရန်နှင့် စက်တွင်း endpoint ကို စတင်ရန် အသုံးပြုသည်:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**၄။ Microsoft Agent Framework ကို သင့်စက်တွင်း model သို့ ညွှန်ပြပါ:**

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

> **မှတ်ချက်:** Foundry Local သည် OpenAI-compatible **Chat Completions** endpoint ကို ပံ့ပိုးပေးသည်။ ၎င်းကို စက်တွင်းဖွံ့ဖြိုးတည်ဆောက်မှုနှင့် အင်တာနက်မရှိသည့် အခြေအနေများတွင် အသုံးပြုပါ။ အပြည့်အစုံရှိသော **Responses API** လုပ်ဆောင်ချက်များ (အခြေအနေကို မှတ်သားထားသည့် စကားဝိုင်းများ စသည်တို့)အတွက် Azure OpenAI သို့မဟုတ် Microsoft Foundry project ကို အသုံးပြုပါ။

## Lesson 8 အတွက် ထပ်ဆောင်းပြင်ဆင်မှု (Bing Grounding လုပ်ငန်းစဉ်)

Lesson 8 ရှိ conditional workflow နမူနာသည် **Grounding with Bing Search ကို အသုံးပြုသည်။**. ၎င်းအတွက် Foundry project နှင့် ချိတ်ဆက်ထားသော သီးခြား အခပေး Bing resource တစ်ခုအပြင် tool ကို ပံ့ပိုးသည့် model deployment တစ်ခုလည်း လိုအပ်သည်။ Resource ကို စီစဉ်ပေးပြီး ချိတ်ဆက်ရန် project administrator တစ်ဦးကို တောင်းဆိုပါ။ နေ့စဉ် notebook အသုံးပြုသူများသည် ရှိပြီးသား project ချိတ်ဆက်မှုကို အသုံးပြုခွင့်သာ လိုအပ်သည်။ ကြည့်ပါ [Bing Search tools ပါသော grounding agent များ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) လက်ရှိ ပြင်ဆင်သတ်မှတ်ပုံ အဆင့်များကို သိရှိရန်။

ဤ variable ကို `.env` တွင် သတ်မှတ်ပါ

| Variable | ရှာဖွေရမည့်နေရာ |
|----------|-----------------|
| `BING_CONNECTION_ID` | သင့် Foundry project တွင် **Connections**, ကို ဖွင့်ပြီး Bing Search ချိတ်ဆက်မှုကို ရွေးကာ ၎င်း၏ project connection ID အပြည့်အစုံကို ကူးယူပါ။ ကြည့်ပါ [Bing Search setup လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## ပြဿနာဖြေရှင်းခြင်း

### “tenant ကို authenticate လုပ်၍မရပါ” သို့မဟုတ် AADSTS အမှားများ

Project ၏ directory ကို စစ်ဆေးပြီးနောက် `az login --tenant "<tenant-id>"` ကို run လုပ်ကာ ၎င်း၏ subscription ကို ပြန်ရွေးပါ။ သင်က `AZURE_TENANT_ID`ကို သတ်မှတ်ထားပါက ၎င်းသည် ကိုက်ညီရမည်။ MFA သို့မဟုတ် ခွင့်ပြုချက်တောင်းခံမှုများကို အပြန်အလှန်လုပ်ဆောင်ပြီး အပြီးသတ်ပါ။ အမှားဆက်ဖြစ်ပါက သတ်မှတ်ထားသော AADSTS code ကို အသုံးပြုပြီး စစ်ဆေးပါ။ directory အသစ်တစ်ခု ဖန်တီးခြင်းသည် ရှိပြီးသား project ကို အသုံးပြုခွင့် မပေးပါ။

### 401 သို့မဟုတ် 403 PermissionDenied

သည် **401** ဝန်ဆောင်မှုက token ကို လက်မခံကြောင်း များသောအားဖြင့် ဆိုလိုသည်။ sign-in၊ tenant၊ project endpoint နှင့် token audience တို့ကို [သင့်ပြင်ဆင်မှုကို စစ်ဆေးရန်](#verify-your-setup)တွင် စစ်ဆေးပါ။ **403** token ကို အောင်မြင်စွာ ရယူပြီးနောက် ဖြစ်ပါက sign-in လုပ်ထားသော principal တွင် ထို project အတွက် **Foundry User** အခန်းကဏ္ဍ မရှိခြင်းကို များသောအားဖြင့် ဆိုလိုသည်။ ထပ်မံကြိုးစားမီ ထိရောက်သော assignment၊ scope နှင့် သက်ရောက်ရန် ကြာချိန်တို့ကို စစ်ဆေးပါ။ Azure OpenAI model ကို တိုက်ရိုက် အောင်မြင်စွာ ခေါ်ဆိုနိုင်ခြင်းသည် Foundry Agent Service ကို အသုံးပြုခွင့်ရှိကြောင်း သက်သေမပြပါ။

### Terminal အလုပ်လုပ်သော်လည်း notebook အလုပ်မလုပ်ပါ

VS Code တွင် **Select Kernel** ကို အသုံးပြုပြီး `requirements.txt`ထည့်သွင်းထားသည့် Python environment ကို ရွေးပါ။ မသေချာပါက notebook ထဲရှိ `import sys; print(sys.executable)` ကို စစ်ဆေးပါ။ စက်တွင်း terminal၊ remote kernel နှင့် Codespace တို့တွင် CLI session မတူနိုင်ပါ။ kernel အလုပ်လုပ်နေသည့်နေရာတွင် sign in လုပ်ပြီး၊ `.env`ကို အစားထိုးသတ်မှတ်ထားသည့် shell variable အဟောင်းများ ရှိမရှိ စစ်ဆေးကာ kernel ကို ပြန်စတင်ပြီး ပထမဆုံး cell မှ ပြန်လည် run ပါ။ VS Code Azure အကောင့်သည် `az account show`နှင့် ကွဲပြားနိုင်သည်။ ဤ notebook များသည် နောက်ဆုံးဖော်ပြထားသည့်အရာကို ရည်ရွယ်ချက်ရှိရှိ အသုံးပြုထားသည်။

အခြားနမူနာတစ်ခုက `DefaultAzureCredential`, [၎င်း၏ credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) ကို အသုံးပြုပါက CLI မတိုင်မီ environment တွင် သတ်မှတ်ထားသော service principal၊ managed identity သို့မဟုတ် cache လုပ်ထားသော VS Code identity ကို ရွေးချယ်နိုင်သည်။ ဘယ် identity တွင် project role ရှိသည်ကို စစ်ဆေးပါ။ စက်တွင်း CLI ကို အခြေခံသည့် လေ့ကျင့်ခန်းအတွက် `AzureCliCredential` မရည်ရွယ်ထားသော identity တစ်ခုကို ခွင့်ပြုချက်ပေးမည့်အစား ၎င်းကို အသုံးပြုပါ။

### Windows တွင် sign-in window အလုပ်မလုပ်ခြင်း သို့မဟုတ် အဝေးမှ ဖွင့်၍မရခြင်း

Windows Web Account Manager (WAM) အမှားဖြစ်ပါက browser ဖြင့် sign in လုပ်ကြည့်ပါ။ `az config set core.enable_broker_on_windows=false`ကို run လုပ်ပြီးနောက် `az login --tenant "<tenant-id>"`ကို ပြန်သတ်မှတ်ပါ `true` WAM ကို ပြန်လည်အသုံးပြုရန်။ Codespaces၊ SSH သို့မဟုတ် browser မရှိသည့် အခြားပတ်ဝန်းကျင်တွင် `az login --tenant "<tenant-id>" --use-device-code` **ကို remote terminal တွင်** run လုပ်ပြီး ညွှန်ကြားချက်များကို လိုက်နာပါ။ ကြည့်ပါ [Azure CLI ဖြင့် အပြန်အလှန် sign-in လုပ်ခြင်း](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS တွင် SSL Certificate အတည်ပြုခြင်း အမှားများ

macOS ကို အသုံးပြုနေစဉ် အောက်ပါကဲ့သို့ အမှားတစ်ခု ကြုံတွေ့ပါက:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

ဤသည်မှာ macOS ရှိ Python တွင် ဖြစ်တတ်သော သိရှိပြီးသား ပြဿနာဖြစ်ပြီး စနစ်၏ SSL certificate များကို အလိုအလျောက် ယုံကြည်စိတ်ချထားခြင်း မရှိပါ။ အောက်ပါဖြေရှင်းနည်းများကို အစဉ်လိုက် စမ်းကြည့်ပါ:

**ရွေးချယ်စရာ ၁: Python ၏ Install Certificates script ကို run ပါ (အကြံပြုထားသည်)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ရွေးချယ်စရာ ၂: ထည့်သွင်းပြီး အသုံးပြုပါ `truststore`**

```bash
pip install truststore
```

ထို့နောက် network ခေါ်ဆိုမှုများ မပြုလုပ်မီ သင့် notebook သို့မဟုတ် script ၏ အပေါ်ဆုံးတွင် အောက်ပါတို့ကို ထည့်ပါ:

```python
import truststore
truststore.inject_into_ssl()
```

## ဘယ်နေရာမှာ ပိတ်မိနေပါသလဲ?

ဤပြင်ဆင်မှုကို run ရာတွင် ပြဿနာတစ်စုံတစ်ရာရှိပါက ကျွန်ုပ်တို့၏ <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> သို့ ဝင်ရောက်ပါ၊ သို့မဟုတ် <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">issue တစ်ခု တင်ပါ</a>.

## နောက်သင်ခန်းစာ

ယခုအခါ ဤသင်တန်းအတွက် code ကို run ရန် အသင့်ဖြစ်ပါပြီ။ AI Agent များအကြောင်းကို ပိုမိုလေ့လာရင်း ပျော်ရွှင်ပါစေ! 

[AI Agent များနှင့် Agent အသုံးပြုပုံများအကြောင်း မိတ်ဆက်ခြင်း](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->