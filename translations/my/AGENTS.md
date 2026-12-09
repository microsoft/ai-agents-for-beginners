# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

ဤ repository တွင် AI Agents များတည်ဆောက်ရန် လိုအပ်သမျှကို သင်ကြားပေးသော ပြည့်စုံသည့် ပညာရေးသင်တန်းဖြစ်သော “AI Agents for Beginners” ပါဝင်သည်။ သင်တန်းတွင် သင်ခန်းစာ ၁၈ ခုပါဝင်ပြီး (00-18 ဟု နံပါတ်တပ်ထားသည်) အခြေခံသဘောတရားများ၊ ဒီဇိုင်းပုံစံများ၊ framework များ၊ ထုတ်လုပ်ရေးပတ်ဝန်းကျင်တွင် ဖြန့်ချိခြင်း၊ ဒေသတွင်း/စက်ပစ္စည်းပေါ်ရှိ agent များနှင့် AI agent များ၏ လုံခြုံရေးတို့ကို လွှမ်းခြုံထားသည်။

**အဓိက နည်းပညာများ:**
- Python 3.12+
- အပြန်အလှန်လေ့လာရန် Jupyter Notebook များ
- AI Framework များ: Microsoft Agent Framework (MAF)
- Cloud ပလက်ဖောင်း: Microsoft Foundry နှင့် Microsoft Foundry Agent Service

**ဖွဲ့စည်းပုံ:**
- သင်ခန်းစာအလိုက် ဖွဲ့စည်းထားခြင်း (00-18 လမ်းညွှန်များ)
- သင်ခန်းစာတစ်ခုစီတွင် ပါဝင်သည်- README စာရွက်စာတမ်းများ၊ ကုဒ်နမူနာများ (Jupyter Notebook များ)နှင့် ပုံများ
- အလိုအလျောက် ဘာသာပြန်စနစ်မှတစ်ဆင့် ဘာသာစကားများစွာကို ပံ့ပိုးသည်
- သင်ခန်းစာများတစ်လျှောက်ရှိ Python notebook များတွင် cloud နမူနာများအတွက် အဓိကအားဖြင့် Microsoft Agent Framework ကို အသုံးပြုထားပြီး၊ provider သီးသန့်နှင့် local runtime ခြွင်းချက်များလည်း ပါဝင်သည်

## စတင်တပ်ဆင်ရန် အမိန့်များ

### လိုအပ်ချက်များ
- Python 3.12 နှင့်အထက်
- Azure စာရင်းသွင်းမှု (Microsoft Foundry အတွက်)
- Azure CLI ကို ထည့်သွင်းပြီး အထောက်အထားဖြင့် ဝင်ရောက်ထားရန် (`az login`)

### ကနဦး စတင်တပ်ဆင်ခြင်း

1. **repository ကို clone သို့မဟုတ် fork လုပ်ပါ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python virtual environment ကို ဖန်တီးပြီး အသက်သွင်းပါ:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **လိုအပ်သော dependency များကို ထည့်သွင်းပါ:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ပတ်ဝန်းကျင် variable များကို စီစဉ်သတ်မှတ်ပါ:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### လိုအပ်သော ပတ်ဝန်းကျင် Variable များ

အတွက် **Microsoft Foundry** (လိုအပ်သည်):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry ပရောဂျက် endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model deployment အမည် (ဥပမာ၊ gpt-5-mini)

အတွက် **သင်ခန်းစာ 16 ရှိ ရွေးချယ်နိုင်သော search ပေါင်းစည်းမှု**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ဝန်ဆောင်မှု endpoint
- `AZURE_SEARCH_API_KEY` - ရှိပြီးသား index အတွက် query key။ သင်ခန်းစာ 05 ၏ Python notebook သည် memory အတွင်းရှိ ဒေတာကို အသုံးပြုသည်။

အထောက်အထားဖြင့် ဝင်ရောက်ရန် notebook များကို မလုပ်ဆောင်မီ `az login` ကို အရင်လုပ်ဆောင်ပါ (အသုံးပြုသည် `AzureCliCredential`).

## ဖွံ့ဖြိုးရေး လုပ်ငန်းစဉ်

### Jupyter Notebook များကို လုပ်ဆောင်ခြင်း

သင်ခန်းစာတစ်ခုစီတွင် မတူညီသော framework များအတွက် Jupyter notebook အများအပြား ပါဝင်သည်-

1. **Jupyter ကို စတင်ပါ:**
   ```bash
   jupyter notebook
   ```

2. **သင်ခန်းစာလမ်းညွှန်သို့ သွားပါ** (ဥပမာ၊ `01-intro-to-ai-agents/code_samples/`)

3. **notebook များကို ဖွင့်ပြီး လုပ်ဆောင်ပါ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework ကို အသုံးပြုခြင်း (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework ကို အသုံးပြုခြင်း (.NET)

### Microsoft Agent Framework နှင့် အလုပ်လုပ်ခြင်း

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure စာရင်းသွင်းမှု လိုအပ်သည်
- အသုံးပြုသည် `FoundryChatClient` ပရောဂျက်အတွက် Responses API ကို `as_agent()` အသုံးပြုကာ portal resource မဟုတ်ဘဲ လုပ်ငန်းစဉ်အတွင်းရှိ agent တစ်ခုကို ဖန်တီးသည်။
- လေ့လာစောင့်ကြည့်မှု ပါဝင်ပြီး ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သည်
- ဖိုင်ပုံစံ- `*-python-agent-framework.ipynb`

## စမ်းသပ်ခြင်းဆိုင်ရာ ညွှန်ကြားချက်များ

ဤသည်မှာ အလိုအလျောက်စမ်းသပ်မှုများပါဝင်သော ထုတ်လုပ်ရေးကုဒ်မဟုတ်ဘဲ နမူနာကုဒ်ပါဝင်သည့် ပညာရေး repository ဖြစ်သည်။ သင့်တပ်ဆင်မှုနှင့် ပြောင်းလဲမှုများကို စစ်ဆေးရန်-

### လက်တွေ့စမ်းသပ်ခြင်း

1. **Python ပတ်ဝန်းကျင်ကို စမ်းသပ်ပါ:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook များ လုပ်ဆောင်နိုင်မှုကို စမ်းသပ်ပါ:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ပတ်ဝန်းကျင် variable များကို စစ်ဆေးပါ:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Notebook တစ်ခုချင်းစီကို လုပ်ဆောင်ခြင်း

Jupyter တွင် notebook များကို ဖွင့်ပြီး cell များကို အစဉ်လိုက် လုပ်ဆောင်ပါ။ Notebook တစ်ခုစီသည် သီးခြားလုပ်ဆောင်နိုင်ပြီး အောက်ပါတို့ ပါဝင်သည်-
- Import ကြေညာချက်များ
- ဖွဲ့စည်းပုံကို ဖွင့်ယူခြင်း
- နမူနာ agent အကောင်အထည်ဖော်မှုများ
- markdown cell များရှိ မျှော်မှန်းထားသော ရလဒ်များ

### ဖြန့်ချိထားသော Agent များကို အခြေခံစမ်းသပ်ခြင်း

agent ကို Microsoft Foundry ၏ hosted agent အဖြစ် ဖြန့်ချိထားသည့် သင်ခန်းစာများအတွက် (01, 04, 05, 16)repository တွင် အခြေခံစမ်းသပ်မှု catalog များ ပါဝင်ပြီး `tests/` ၎င်းတို့ကို `.github/workflows/smoke-test.yml` workflow က [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action မှတစ်ဆင့် လုပ်ဆောင်သည်။ ၎င်းတို့သည် ဖြန့်ချိပြီးနောက် စစ်ဆေးရန် ရိုးရှင်းသော gate တစ်ခုဖြစ်သည်- (agent ကို ဆက်သွယ်၍ရပြီး အခြေခံ prompt မျှော်မှန်းချက်များအတိုင်း လုပ်ဆောင်ပါသလား။)သင်ခန်းစာ 10 နှင့် 16 ရှိ evaluation pipeline ကို ဖြည့်စွက်ပေးသည်။ ကြည့်ရန် [tests/README.md](./tests/README.md) catalog၊ သင်ခန်းစာနှင့် agent တို့၏ ချိတ်ဆက်ပုံကို ကြည့်ပါ။ သင်ခန်းစာ 17 ကို Foundry Local ဖြင့် local တွင် လုပ်ဆောင်ပြီး hosted endpoint မရှိသောကြောင့် ၎င်း၏ notebook ကို တိုက်ရိုက်လုပ်ဆောင်ခြင်းဖြင့် စစ်ဆေးသည်။

## ကုဒ်ရေးသားမှုပုံစံ

### Python သဘောတူညီချက်များ

- **Python ဗားရှင်း**: 3.12+
- **ကုဒ်ရေးသားမှုပုံစံ**: စံ Python PEP 8 သဘောတူညီချက်များကို လိုက်နာပါ
- **Notebook များ**: သဘောတရားများကို ရှင်းပြရန် ရှင်းလင်းသော markdown cell များကို အသုံးပြုပါ
- **Import များ**: စံစာကြည့်တိုက်၊ ပြင်ပအဖွဲ့အစည်းနှင့် local import များအလိုက် အုပ်စုဖွဲ့ပါ

### Jupyter Notebook သဘောတူညီချက်များ

- ကုဒ် cell များမတိုင်မီ ရှင်းလင်းဖော်ပြသော markdown cell များ ထည့်ပါ
- ကိုးကားရန် notebook များတွင် ရလဒ်နမူနာများ ထည့်ပါ
- သင်ခန်းစာသဘောတရားများနှင့် ကိုက်ညီသော ရှင်းလင်းသည့် variable အမည်များကို အသုံးပြုပါ
- notebook ကို အစဉ်လိုက် လုပ်ဆောင်နိုင်အောင် ထိန်းသိမ်းပါ (cell 1 → 2 → 3...)

### ဖိုင်ဖွဲ့စည်းပုံ

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## တည်ဆောက်ခြင်းနှင့် ဖြန့်ချိခြင်း

### စာရွက်စာတမ်း တည်ဆောက်ခြင်း

ဤ repository သည် စာရွက်စာတမ်းများအတွက် Markdown ကို အသုံးပြုသည်-
- သင်ခန်းစာဖိုင်တွဲတစ်ခုစီရှိ README.md ဖိုင်များ
- repository ၏ root ရှိ ပင်မ README.md
- GitHub Actions မှတစ်ဆင့် အလိုအလျောက် ဘာသာပြန်စနစ်

### CI/CD ပိုက်လိုင်း

တည်နေရာ `.github/workflows/`:

1. **co-op-translator.yml** - ဘာသာစကား ၅၀ ကျော်သို့ အလိုအလျောက် ဘာသာပြန်ခြင်း
2. **welcome-issue.yml** - issue အသစ်ဖန်တီးသူများကို ကြိုဆိုခြင်း
3. **welcome-pr.yml** - pull request အသစ်တင်သွင်းသူများကို ကြိုဆိုခြင်း

### ဖြန့်ချိခြင်း

ဤသည်မှာ ပညာရေး repository ဖြစ်သောကြောင့် ဖြန့်ချိမှုလုပ်ငန်းစဉ် မရှိပါ။ အသုံးပြုသူများသည်-
1. repository ကို fork သို့မဟုတ် clone လုပ်ပါ
2. notebook များကို local တွင် သို့မဟုတ် GitHub Codespaces တွင် လုပ်ဆောင်ပါ
3. နမူနာများကို ပြင်ဆင်စမ်းသပ်ခြင်းဖြင့် လေ့လာပါ

## Pull Request တင်သွင်းရန် လမ်းညွှန်ချက်များ

### မတင်သွင်းမီ

1. **သင့်ပြောင်းလဲမှုများကို စမ်းသပ်ပါ:**
   - သက်ဆိုင်ရာ notebook များကို အပြည့်အဝ လုပ်ဆောင်ပါ
   - cell အားလုံး အမှားမရှိဘဲ လုပ်ဆောင်ကြောင်း စစ်ဆေးပါ
   - ရလဒ်များ သင့်လျော်ကြောင်း စစ်ဆေးပါ

2. **စာရွက်စာတမ်းများကို ပြင်ဆင်ခြင်း:**
   - အယူအဆအသစ်များ ထည့်ပါက README.md ကို ပြင်ဆင်ပါ
   - ရှုပ်ထွေးသောကုဒ်အတွက် notebook များတွင် မှတ်ချက်များ ထည့်ပါ
   - markdown cell များက ရည်ရွယ်ချက်ကို ရှင်းပြကြောင်း သေချာပါစေ

3. **ဖိုင်ပြောင်းလဲမှုများ:**
   - commit လုပ်ခြင်းကို ရှောင်ပါ `.env` ဖိုင်များ (အသုံးပြုပါ `.env.example`)
   - commit မလုပ်ပါနှင့် `venv/` သို့မဟုတ် `__pycache__/` လမ်းညွှန်များ
   - သဘောတရားများကို ပြသသည့်အခါ notebook ရလဒ်များကို ထိန်းသိမ်းပါ
   - ယာယီဖိုင်များနှင့် အရန် notebook များကို ဖယ်ရှားပါ (`*-backup.ipynb`)

### PR ခေါင်းစဉ်ပုံစံ

အကြောင်းအရာကို ဖော်ပြသော ခေါင်းစဉ်များကို အသုံးပြုပါ-
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### မဖြစ်မနေ စစ်ဆေးရမည့်အချက်များ

- Notebook များသည် အမှားမရှိဘဲ လုပ်ဆောင်နိုင်ရမည်
- README ဖိုင်များသည် ရှင်းလင်းပြီး မှန်ကန်ရမည်
- repository ရှိ လက်ရှိကုဒ်ပုံစံများကို လိုက်နာပါ
- အခြားသင်ခန်းစာများနှင့် ကိုက်ညီမှုကို ထိန်းသိမ်းပါ

## အခြား မှတ်ချက်များ

### မကြာခဏ ကြုံတွေ့ရသော ပြဿနာများ

1. **Python ဗားရှင်း မကိုက်ညီခြင်း:**
   - Python 3.12+ ကို အသုံးပြုကြောင်း သေချာပါစေ
   - အချို့ package များသည် ဗားရှင်းအဟောင်းများတွင် အလုပ်မလုပ်နိုင်ပါ
   - Python ဗားရှင်းကို တိတိကျကျ သတ်မှတ်ရန် `python3 -m venv` ကို အသုံးပြုပါ

2. **ပတ်ဝန်းကျင် variable များ:**
   - အမြဲတမ်း ဖန်တီးပါ `.env` မှ `.env.example`
   - commit မလုပ်ပါနှင့် `.env` ဖိုင် (၎င်းသည် `.gitignore`)
   - ဖြင့် ဝင်ရောက်ပါ `az login` key မလိုအပ်သော Entra ID အထောက်အထားဖြင့် ဝင်ရောက်ခြင်းအတွက်

3. **Package ပဋိပက္ခများ:**
   - အသစ်စက်စက် virtual environment ကို အသုံးပြုပါ
   - မှ ထည့်သွင်းပါ `requirements.txt` package တစ်ခုချင်းစီ သီးခြားထည့်သွင်းမည့်အစား
   - အချို့ notebook များတွင် ၎င်းတို့၏ markdown cell များတွင် ဖော်ပြထားသော အပို package များ လိုအပ်နိုင်သည်

4. **Azure ဝန်ဆောင်မှုများ:**
   - Azure AI ဝန်ဆောင်မှုများအတွက် အသုံးပြုနေသော စာရင်းသွင်းမှု လိုအပ်သည်
   - အချို့လုပ်ဆောင်ချက်များသည် ဒေသအလိုက် ကွဲပြားသည်
   - သင့် Azure OpenAI model deployment သည် Responses API ကို ပံ့ပိုးကြောင်း သေချာပါစေ

### သင်ယူမှုလမ်းကြောင်း

အောက်ပါအစီအစဉ်အတိုင်း သင်ခန်းစာများကို သင်ယူရန် အကြံပြုသည်-
1. **00-course-setup** - ပတ်ဝန်းကျင်တပ်ဆင်ခြင်းအတွက် ဤနေရာမှ စတင်ပါ
2. **01-intro-to-ai-agents** - AI agent များ၏ အခြေခံသဘောတရားများကို နားလည်ပါ
3. **02-explore-agentic-frameworks** - မတူညီသော framework များအကြောင်း လေ့လာပါ
4. **03-agentic-design-patterns** - အဓိက ဒီဇိုင်းပုံစံများ
5. နံပါတ်တပ်ထားသော သင်ခန်းစာများကို အစဉ်လိုက် ဆက်လက်သင်ယူပါ

### Framework ရွေးချယ်ခြင်း

သင့်ရည်မှန်းချက်များအပေါ် မူတည်၍ framework နှင့် runtime ကို ရွေးချယ်ပါ-
- **Cloud အတွက် Python နမူနာအများစုသည်**: Microsoft Agent Framework (MAF) နှင့်အတူ `FoundryChatClient`; `as_agent()` လုပ်ငန်းစဉ်အတွင်းရှိ agent တစ်ခုကို ဖန်တီးသည်။
- **ခြွင်းချက်များ**: အချို့နမူနာများသည် Azure OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုပြီး သင်ခန်းစာ 17 တွင် Foundry Local ကို အသုံးပြုသည်။ ကြိုတင်လိုအပ်ချက်များအတွက် သင်ခန်းစာ၏ README ကို စစ်ဆေးပါ။
- **Server ဘက်ရှိ prompt agent များ** ဖန်တီးရန် agent ဗားရှင်းကို တိတိကျကျ ခေါ်ဆိုရန် လိုအပ်သည်။ framework ကုဒ်ကို host လုပ်ခြင်းသည် သီးခြားဖြန့်ချိမှုအဆင့်ဖြစ်သည်။ သင်ခန်းစာ 02 နှင့် 16 ကို ကြည့်ပါ။

### အကူအညီ ရယူခြင်း

- ဝင်ရောက်ပါ [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- သီးခြားလမ်းညွှန်ချက်များအတွက် သင်ခန်းစာ README ဖိုင်များကို ကြည့်ပါ
- ပင်မ [README.md](./README.md) သင်တန်းအကျဉ်းချုပ်အတွက်
- ကို ကိုးကားပါ [သင်တန်းတပ်ဆင်ခြင်း](./00-course-setup/README.md) အသေးစိတ်တပ်ဆင်မှု ညွှန်ကြားချက်များအတွက်

### ပံ့ပိုးကူညီခြင်း

ဤသည်မှာ ပညာရေးဆိုင်ရာ open project ဖြစ်သည်။ ပံ့ပိုးမှုများကို ကြိုဆိုပါသည်-
- ကုဒ်နမူနာများကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ပါ
- စာလုံးပေါင်းမှားခြင်း သို့မဟုတ် အမှားများကို ပြင်ဆင်ပါ
- ရှင်းလင်းစေမည့် မှတ်ချက်များ ထည့်ပါ
- သင်ခန်းစာအကြောင်းအရာအသစ်များကို အကြံပြုပါ
- အခြားဘာသာစကားများသို့ ဘာသာပြန်ပါ

ကြည့်ပါ [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) လက်ရှိလိုအပ်ချက်များကို သိရှိရန်။

## ပရောဂျက်အလိုက် အကြောင်းအရာ

### ဘာသာစကားများစွာ ပံ့ပိုးမှု

ဤ repository တွင် အလိုအလျောက် ဘာသာပြန်စနစ်ကို အသုံးပြုထားသည်-
- ဘာသာစကား ၅၀ ကျော်ကို ပံ့ပိုးသည်
- ဘာသာပြန်ချက်များကို `/translations/<lang-code>/` လမ်းညွှန်များတွင် ထည့်ထားသည်
- GitHub Actions workflow က ဘာသာပြန်ချက်များကို အပ်ဒိတ်လုပ်ပေးသည်
- မူရင်းဖိုင်များသည် repository ၏ root တွင် အင်္ဂလိပ်ဘာသာဖြင့် ရှိသည်

### သင်ခန်းစာ ဖွဲ့စည်းပုံ

သင်ခန်းစာတစ်ခုစီသည် တစ်သမတ်တည်းရှိသော ပုံစံအတိုင်း ဖွဲ့စည်းထားသည်-
1. လင့်ခ်ပါသော ဗီဒီယိုပုံငယ်
2. ရေးသားထားသော သင်ခန်းစာအကြောင်းအရာ (README.md)
3. framework မျိုးစုံဖြင့် ရေးသားထားသော ကုဒ်နမူနာများ
4. သင်ယူရမည့် ရည်မှန်းချက်များနှင့် ကြိုတင်လိုအပ်ချက်များ
5. လင့်ခ်ချိတ်ထားသော ထပ်ဆောင်းသင်ယူရေး အရင်းအမြစ်များ

### ကုဒ်နမူနာ အမည်ပေးခြင်း

ပုံစံ- `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - သင်ခန်းစာ 1၊ MAF Python
- `14-sequential.ipynb` - သင်ခန်းစာ 14၊ MAF အဆင့်မြင့်ပုံစံများ
- `16-python-agent-framework.ipynb` - သင်ခန်းစာ 16၊ ထုတ်လုပ်ရေးသုံး ဖောက်သည်ပံ့ပိုးရေး agent
- `17-local-agent-foundry-local.ipynb` - သင်ခန်းစာ 17၊ Foundry Local + Qwen ကို အသုံးပြုသည့် local agent

### အထူးလမ်းညွှန်များ

- `translated_images/` - ဘာသာပြန်ချက်များအတွက် ဒေသသုံးဘာသာပြန်ထားသော ပုံများ
- `images/` - အင်္ဂလိပ်အကြောင်းအရာအတွက် မူရင်းပုံများ
- `.devcontainer/` - VS Code ဖွံ့ဖြိုးရေး container ဖွဲ့စည်းမှု
- `.github/` - GitHub Actions workflow များနှင့် template များ

### မှီခိုမှုများ

အဓိက package များမှာ `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework နှင့် သင်တန်းပေါင်းစည်းမှုများ
- `azure-ai-projects` - Microsoft Foundry ပရောဂျက်များနှင့် agent ဗားရှင်းများ
- `azure-identity` - Azure အထောက်အထားစိစစ်ခြင်း (AzureCliCredential)
- `azure-search-documents` - Azure AI Search ပေါင်းစည်းမှု
- `mcp[cli]` - Model Context Protocol ပံ့ပိုးမှု

ရွေးချယ်နိုင်သော အဝေးရှိ A2A client များတွင် `agent-framework-a2a` နှင့် `a2a-sdk`တို့ကို သီးခြား pin လုပ်ထားသည် `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->