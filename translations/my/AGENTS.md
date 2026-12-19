# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

ဤ repository တွင် AI Agent များ တည်ဆောက်ရန် လိုအပ်သမျှကို သင်ကြားပေးသည့် ပြည့်စုံသော ပညာရေးသင်တန်းဖြစ်သော “AI Agents for Beginners” ပါဝင်သည်။ သင်တန်းတွင် သင်ခန်းစာ ၁၈ ခု ပါဝင်ပြီး (00-18 အဖြစ် နံပါတ်တပ်ထားသည်) အခြေခံသဘောတရားများ၊ ဒီဇိုင်းပုံစံများ၊ framework များ၊ ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ ဖြန့်ချိခြင်း၊ စက်တွင်း/စက်ပေါ်တွင် လုပ်ဆောင်သည့် agent များနှင့် AI agent များ၏ လုံခြုံရေးတို့ကို လွှမ်းခြုံထားသည်။

**အဓိကနည်းပညာများ:**
- Python 3.12+
- အပြန်အလှန်လေ့လာနိုင်ရန် Jupyter Notebook များ
- AI Framework များ - Microsoft Agent Framework (MAF)
- Cloud ပလက်ဖောင်း - Microsoft Foundry နှင့် Microsoft Foundry Agent Service

**တည်ဆောက်ပုံ:**
- သင်ခန်းစာအလိုက် ဖွဲ့စည်းထားသော ဖွဲ့စည်းပုံ (00-18 လမ်းညွှန်များ)
- သင်ခန်းစာတစ်ခုစီတွင် README စာရွက်စာတမ်း၊ ကုဒ်နမူနာများ၊ (Jupyter notebook များ)နှင့် ပုံများ ပါဝင်သည်
- အလိုအလျောက်ဘာသာပြန်စနစ်မှတစ်ဆင့် ဘာသာစကားမျိုးစုံ ပံ့ပိုးမှု
- သင်ခန်းစာများတစ်လျှောက် Python notebook များကို အသုံးပြုထားပြီး၊ cloud ဥပမာများတွင် အဓိကအားဖြင့် Microsoft Agent Framework ကို အသုံးပြုထားကာ provider အလိုက် ကွဲပြားမှုများနှင့် စက်တွင်း runtime ခြွင်းချက်များလည်း ပါဝင်သည်

## တပ်ဆင်မှုဆိုင်ရာ command များ

### ကြိုတင်လိုအပ်ချက်များ
- Python 3.12 သို့မဟုတ် နောက်ပိုင်း
- Azure စာရင်းသွင်းမှု (Microsoft Foundry အတွက်)
- Azure CLI ကို တပ်ဆင်ပြီး အထောက်အထားဖြင့် ဝင်ရောက်ထားရန် (`az login`)

### ကနဦးတပ်ဆင်မှု

1. **repository ကို clone လုပ်ပါ သို့မဟုတ် fork လုပ်ပါ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python virtual environment တစ်ခု ဖန်တီးပြီး အသက်သွင်းပါ:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **လိုအပ်သော dependency များကို တပ်ဆင်ပါ:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ပတ်ဝန်းကျင် variable များကို သတ်မှတ်ပါ:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### လိုအပ်သော ပတ်ဝန်းကျင် variable များ

အတွက် **Microsoft Foundry** (လိုအပ်သည်):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry ပရောဂျက် endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model deployment အမည် (ဥပမာ၊ gpt-5-mini)

အတွက် **သင်ခန်းစာ 16 တွင် ရွေးချယ်အသုံးပြုနိုင်သော ရှာဖွေမှု ပေါင်းစည်းမှု**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ဝန်ဆောင်မှု endpoint
- `AZURE_SEARCH_API_KEY` - ရှိပြီးသား index တစ်ခုအတွက် query key။ သင်ခန်းစာ 05 ၏ Python notebook သည် memory အတွင်းရှိ data ကို အသုံးပြုသည်။

အထောက်အထားဖြင့် ဝင်ရောက်ခြင်း - notebook များ မလုပ်ဆောင်မီ `az login` ကို လုပ်ဆောင်ပါ (အသုံးပြုသည် `AzureCliCredential`).

## ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်

### Jupyter Notebook များ လုပ်ဆောင်ခြင်း

သင်ခန်းစာတစ်ခုစီတွင် မတူညီသော framework များအတွက် Jupyter notebook အများအပြား ပါဝင်သည်-

1. **Jupyter ကို စတင်ပါ:**
   ```bash
   jupyter notebook
   ```

2. **သင်ခန်းစာလမ်းညွှန်တစ်ခုသို့ သွားပါ** (ဥပမာ၊ `01-intro-to-ai-agents/code_samples/`)

3. **notebook များကို ဖွင့်ပြီး လုပ်ဆောင်ပါ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework ကို အသုံးပြုထားသော (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework ကို အသုံးပြုထားသော (.NET)

### Microsoft Agent Framework ကို အသုံးပြုခြင်း

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure စာရင်းသွင်းမှု လိုအပ်သည်
- အသုံးပြုသည် `FoundryChatClient` ပရောဂျက် Responses API အတွက် `as_agent()` လုပ်ငန်းစဉ်အတွင်း agent တစ်ခုကို ဖန်တီးပြီး portal resource တစ်ခုကို မဖန်တီးပါ။
- ပါဝင်ပြီးသား စောင့်ကြည့်လေ့လာနိုင်မှုပါရှိ၍ ထုတ်လုပ်မှုအတွက် အသင့်ဖြစ်သည်
- ဖိုင်ပုံစံ- `*-python-agent-framework.ipynb`

## စမ်းသပ်မှုဆိုင်ရာ ညွှန်ကြားချက်များ

ဤသည်မှာ အလိုအလျောက်စမ်းသပ်မှုပါသော ထုတ်လုပ်မှုကုဒ်မဟုတ်ဘဲ ကုဒ်နမူနာများပါဝင်သည့် ပညာရေး repository ဖြစ်သည်။ သင်၏တပ်ဆင်မှုနှင့် ပြောင်းလဲမှုများကို အတည်ပြုရန်-

### ကိုယ်တိုင်စမ်းသပ်ခြင်း

1. **Python ပတ်ဝန်းကျင်ကို စမ်းသပ်ပါ:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook လုပ်ဆောင်မှုကို စမ်းသပ်ပါ:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ပတ်ဝန်းကျင် variable များကို စစ်ဆေးပါ:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### notebook တစ်ခုချင်းစီကို လုပ်ဆောင်ခြင်း

Jupyter တွင် notebook များကို ဖွင့်ပြီး cell များကို အစဉ်လိုက် လုပ်ဆောင်ပါ။ notebook တစ်ခုစီသည် သီးခြားစီ အသုံးပြုနိုင်ပြီး အောက်ပါတို့ ပါဝင်သည်-
- Import ကြေညာချက်များ
- ဖွဲ့စည်းပုံသတ်မှတ်ချက်များကို ဖွင့်ယူခြင်း
- Agent အကောင်အထည်ဖော်မှု နမူနာများ
- Markdown cell များတွင် မျှော်မှန်းထားသော ရလဒ်များ

### ဖြန့်ချိထားသော agent များကို အခြေခံစမ်းသပ်ခြင်း

agent တစ်ခုကို Microsoft Foundry တွင် လက်ခံထားသော agent အဖြစ် ဖြန့်ချိထားသည့် သင်ခန်းစာများအတွက် (01, 04, 05, 16), repository တွင် အောက်ပါနေရာ၌ အခြေခံစမ်းသပ်မှု catalog များ ပါဝင်ပြီး `tests/` ၎င်းတို့ကို `.github/workflows/smoke-test.yml` workflow မှတစ်ဆင့် လုပ်ဆောင်ကာ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) လုပ်ဆောင်ချက်ဖြင့် စမ်းသပ်ပြီးနောက် စစ်ဆေးသည့် အပေါ့စား အဆင့်တစ်ခု ဖြစ်သည် (agent ကို ရောက်ရှိနိုင်ပြီး အခြေခံ prompt မျှော်မှန်းချက်များကို လိုက်နာသလား။), သင်ခန်းစာ 10 နှင့် 16 ရှိ အကဲဖြတ်မှုလုပ်ငန်းစဉ်ကို ဖြည့်စွက်ပေးသည်။ ကြည့်ရန် [စမ်းသပ်မှုများ/README.md](./tests/README.md) catalog၊ သင်ခန်းစာနှင့် agent တို့၏ ချိတ်ဆက်မှုကို ကြည့်ပါ။ သင်ခန်းစာ 17 သည် Foundry Local ဖြင့် စက်တွင်းတွင် လုပ်ဆောင်ပြီး လက်ခံထားသော endpoint မရှိသဖြင့် notebook ကို တိုက်ရိုက်လုပ်ဆောင်ခြင်းဖြင့် အတည်ပြုသည်။

## ကုဒ်ရေးသားမှုပုံစံ

### Python စည်းမျဉ်းများ

- **Python ဗားရှင်း**: 3.12+
- **ကုဒ်ရေးသားမှုပုံစံ**: စံသတ်မှတ်ထားသော Python PEP 8 စည်းမျဉ်းများကို လိုက်နာပါ
- **Notebook များ**: သဘောတရားများကို ရှင်းပြရန် နားလည်လွယ်သော Markdown cell များကို အသုံးပြုပါ
- **Import များ**: စံစာကြည့်တိုက်၊ ပြင်ပအဖွဲ့အစည်းနှင့် စက်တွင်း import များကို အုပ်စုခွဲပါ

### Jupyter Notebook စည်းမျဉ်းများ

- ကုဒ် cell များမတိုင်မီ ရှင်းလင်းဖော်ပြသော Markdown cell များ ထည့်ပါ
- ကိုးကားရန် notebook များတွင် ရလဒ်နမူနာများ ထည့်ပါ
- သင်ခန်းစာသဘောတရားများနှင့် ကိုက်ညီသော နားလည်လွယ်သည့် variable အမည်များကို အသုံးပြုပါ
- notebook များကို အစဉ်လိုက် လုပ်ဆောင်နိုင်အောင် ထိန်းသိမ်းပါ (cell 1 → 2 → 3...)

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

### စာရွက်စာတမ်းများ တည်ဆောက်ခြင်း

ဤ repository သည် စာရွက်စာတမ်းများအတွက် Markdown ကို အသုံးပြုသည်-
- သင်ခန်းစာဖိုင်တွဲတစ်ခုစီရှိ README.md ဖိုင်များ
- repository ၏ အမြစ်လမ်းကြောင်းရှိ ပင်မ README.md
- GitHub Actions မှတစ်ဆင့် အလိုအလျောက်ဘာသာပြန်စနစ်

### CI/CD ပိုက်လိုင်း

တည်ရှိရာနေရာ `.github/workflows/`:

1. **co-op-translator.yml** - ဘာသာစကား ၅၀ ကျော်သို့ အလိုအလျောက်ဘာသာပြန်ခြင်း
2. **welcome-issue.yml** - issue အသစ်ဖန်တီးသူများကို ကြိုဆိုခြင်း
3. **welcome-pr.yml** - pull request အသစ် ပံ့ပိုးသူများကို ကြိုဆိုခြင်း

### ဖြန့်ချိခြင်း

ဤသည်မှာ ပညာရေးဆိုင်ရာ repository ဖြစ်ပြီး ဖြန့်ချိမှုလုပ်ငန်းစဉ် မရှိပါ။ အသုံးပြုသူများသည်-
1. repository ကို fork လုပ်ပါ သို့မဟုတ် clone လုပ်ပါ
2. notebook များကို စက်တွင်း သို့မဟုတ် GitHub Codespaces တွင် လုပ်ဆောင်ပါ
3. ဥပမာများကို ပြင်ဆင်စမ်းသပ်ခြင်းဖြင့် လေ့လာပါ

## Pull Request ဆိုင်ရာ လမ်းညွှန်ချက်များ

### တင်သွင်းမီ

1. **သင်၏ပြောင်းလဲမှုများကို စမ်းသပ်ပါ:**
   - သက်ဆိုင်ရာ notebook များကို အပြည့်အစုံ လုပ်ဆောင်ပါ
   - cell အားလုံး အမှားမရှိဘဲ လုပ်ဆောင်ကြောင်း စစ်ဆေးပါ
   - ရလဒ်များ သင့်လျော်ကြောင်း စစ်ဆေးပါ

2. **စာရွက်စာတမ်းများ အပ်ဒိတ်လုပ်ခြင်း:**
   - သဘောတရားအသစ်များ ထည့်ပါက README.md ကို အပ်ဒိတ်လုပ်ပါ
   - ရှုပ်ထွေးသောကုဒ်အတွက် notebook များတွင် မှတ်ချက်များ ထည့်ပါ
   - Markdown cell များက ရည်ရွယ်ချက်ကို ရှင်းပြကြောင်း သေချာပါစေ

3. **ဖိုင်ပြောင်းလဲမှုများ:**
   - commit လုပ်ခြင်းကို ရှောင်ပါ `.env` ဖိုင်များ (အသုံးပြုပါ `.env.example`)
   - commit မလုပ်ပါနှင့် `venv/` သို့မဟုတ် `__pycache__/` လမ်းညွှန်များ
   - သဘောတရားများကို ပြသပေးသော notebook ရလဒ်များကို ထိန်းသိမ်းပါ
   - ယာယီဖိုင်များနှင့် အရန် notebook များကို ဖယ်ရှားပါ (`*-backup.ipynb`)

### PR ခေါင်းစဉ်ပုံစံ

အကြောင်းအရာကို ရှင်းလင်းစွာဖော်ပြသော ခေါင်းစဉ်များကို အသုံးပြုပါ-
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### မဖြစ်မနေ စစ်ဆေးရမည့်အချက်များ

- Notebook များသည် အမှားမရှိဘဲ လုပ်ဆောင်နိုင်ရမည်
- README ဖိုင်များသည် ရှင်းလင်းပြီး တိကျရမည်
- repository ရှိ ရှိပြီးသား ကုဒ်ပုံစံများကို လိုက်နာပါ
- အခြားသင်ခန်းစာများနှင့် ကိုက်ညီမှုကို ထိန်းသိမ်းပါ

## အပိုမှတ်စုများ

### မကြာခဏ ကြုံတွေ့ရသော ပြဿနာများ

1. **Python ဗားရှင်း မကိုက်ညီခြင်း:**
   - Python 3.12+ ကို အသုံးပြုကြောင်း သေချာပါစေ
   - အချို့ package များသည် ဗားရှင်းအဟောင်းများတွင် အလုပ်မလုပ်နိုင်ပါ
   - အသုံးပြုပါ `python3 -m venv` Python ဗားရှင်းကို အတိအကျ သတ်မှတ်ရန်

2. **ပတ်ဝန်းကျင် variable များ:**
   - အမြဲတမ်း ဖန်တီးပါ `.env` မှ `.env.example`
   - commit မလုပ်ပါနှင့် `.env` ဖိုင် (၎င်းသည် တွင်ရှိသည် `.gitignore`)
   - ဖြင့် ဝင်ရောက်ပါ `az login` သော့မလိုသော Entra ID အထောက်အထားဖြင့် ဝင်ရောက်ရန်

3. **Package များ အချင်းချင်း ပဋိပက္ခဖြစ်ခြင်း:**
   - အသစ်သော virtual environment ကို အသုံးပြုပါ
   - မှ တပ်ဆင်ပါ `requirements.txt` package တစ်ခုချင်းစီကို သီးခြားတပ်ဆင်မည့်အစား
   - အချို့ notebook များသည် ၎င်းတို့၏ Markdown cell များတွင် ဖော်ပြထားသော အပို package များ လိုအပ်နိုင်သည်

4. **Azure ဝန်ဆောင်မှုများ:**
   - Azure AI ဝန်ဆောင်မှုများအတွက် အသက်ဝင်သော စာရင်းသွင်းမှု လိုအပ်သည်
   - အချို့လုပ်ဆောင်ချက်များသည် ဒေသအလိုက် ကွဲပြားသည်
   - သင်၏ Azure OpenAI model deployment သည် Responses API ကို ပံ့ပိုးကြောင်း သေချာပါစေ

### လေ့လာမှုလမ်းကြောင်း

သင်ခန်းစာများကို အောက်ပါအစီအစဉ်အတိုင်း လေ့လာရန် အကြံပြုသည်-
1. **00-course-setup** - ပတ်ဝန်းကျင်တပ်ဆင်ခြင်းအတွက် ဤနေရာမှ စတင်ပါ
2. **01-intro-to-ai-agents** - AI agent ၏ အခြေခံသဘောတရားများကို နားလည်ပါ
3. **02-explore-agentic-frameworks** - မတူညီသော framework များအကြောင်း လေ့လာပါ
4. **03-agentic-design-patterns** - အဓိက ဒီဇိုင်းပုံစံများ
5. နံပါတ်တပ်ထားသော သင်ခန်းစာများကို အစဉ်လိုက် ဆက်လက်လေ့လာပါ

### Framework ရွေးချယ်ခြင်း

သင်၏ရည်မှန်းချက်များအပေါ် မူတည်၍ framework နှင့် runtime ကို ရွေးချယ်ပါ-
- **Cloud ပေါ်တွင် လုပ်ဆောင်သော Python ဥပမာအများစု**: Microsoft Agent Framework (MAF) နှင့် `FoundryChatClient`; `as_agent()` လုပ်ငန်းစဉ်အတွင်း agent တစ်ခုကို ဖန်တီးသည်။
- **ခြွင်းချက်များ**: အချို့နမူနာများသည် Azure OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုပြီး သင်ခန်းစာ 17 တွင် Foundry Local ကို အသုံးပြုသည်။ လိုအပ်ချက်များကို သိရန် သက်ဆိုင်ရာသင်ခန်းစာ၏ README ကို ကြည့်ပါ။
- **ဆာဗာဘက်ရှိ prompt agent များ** ဖန်တီးရန် agent ဗားရှင်းကို အတိအလင်းခေါ်ဆိုရန် လိုအပ်သည်။ Framework ကုဒ်ကို hosting လုပ်ခြင်းသည် သီးခြားဖြန့်ချိမှုအဆင့်ဖြစ်သည်။ သင်ခန်းစာ 02 နှင့် 16 ကို ကြည့်ပါ။

### အကူအညီရယူခြင်း

- ဝင်ရောက်ပါ [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- သီးခြားညွှန်ကြားချက်များအတွက် သင်ခန်းစာ README ဖိုင်များကို ကြည့်ပါ
- ပင်မ [README.md](./README.md) သင်တန်းအကျဉ်းချုပ်အတွက်
- ကို ကိုးကားပါ [သင်တန်းတပ်ဆင်ခြင်း](./00-course-setup/README.md) တပ်ဆင်မှုဆိုင်ရာ အသေးစိတ်ညွှန်ကြားချက်များအတွက်

### ပံ့ပိုးပါဝင်ခြင်း

ဤသည်မှာ ပညာရေးအတွက် ဖွင့်လှစ်ထားသော ပရောဂျက်ဖြစ်သည်။ ပံ့ပိုးမှုများကို ကြိုဆိုပါသည်-
- ကုဒ်နမူနာများကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ပါ
- စာလုံးပေါင်းမှားခြင်း သို့မဟုတ် အမှားများကို ပြင်ဆင်ပါ
- ရှင်းလင်းစေမည့် မှတ်ချက်များ ထည့်ပါ
- သင်ခန်းစာအကြောင်းအရာအသစ်များကို အကြံပြုပါ
- အခြားဘာသာစကားများသို့ ဘာသာပြန်ပါ

ကြည့်ပါ [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) လက်ရှိလိုအပ်ချက်များကို သိရှိရန်။

## ပရောဂျက်အလိုက် နောက်ခံအချက်အလက်

### ဘာသာစကားမျိုးစုံ ပံ့ပိုးမှု

ဤ repository တွင် အလိုအလျောက်ဘာသာပြန်စနစ်ကို အသုံးပြုထားသည်-
- ဘာသာစကား ၅၀ ကျော်ကို ပံ့ပိုးထားသည်
- ဘာသာပြန်ချက်များကို `/translations/<lang-code>/` လမ်းညွှန်များတွင် ထားရှိသည်
- GitHub Actions workflow သည် ဘာသာပြန်အပ်ဒိတ်များကို ကိုင်တွယ်သည်
- မူရင်းဖိုင်များကို repository အမြစ်လမ်းကြောင်းတွင် အင်္ဂလိပ်ဘာသာဖြင့် ထားရှိသည်

### သင်ခန်းစာဖွဲ့စည်းပုံ

သင်ခန်းစာတစ်ခုစီသည် တစ်သမတ်တည်းသော ပုံစံကို လိုက်နာသည်-
1. လင့်ခ်ချိတ်ထားသော ဗီဒီယို thumbnail
2. ရေးသားထားသော သင်ခန်းစာအကြောင်းအရာ (README.md)
3. Framework မျိုးစုံအတွက် ကုဒ်နမူနာများ
4. သင်ယူရမည့် ရည်မှန်းချက်များနှင့် ကြိုတင်လိုအပ်ချက်များ
5. လင့်ခ်ချိတ်ထားသော အပိုလေ့လာရေးရင်းမြစ်များ

### ကုဒ်နမူနာ အမည်ပေးပုံ

ပုံစံ- `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - သင်ခန်းစာ 1၊ MAF Python
- `14-sequential.ipynb` - သင်ခန်းစာ 14၊ MAF အဆင့်မြင့်ပုံစံများ
- `16-python-agent-framework.ipynb` - သင်ခန်းစာ 16၊ ဖောက်သည်ပံ့ပိုးမှု ထုတ်လုပ်ရေး agent
- `17-local-agent-foundry-local.ipynb` - သင်ခန်းစာ 17၊ Foundry Local + Qwen ပါသော စက်တွင်း agent

### အထူးလမ်းညွှန်များ

- `translated_images/` - ဘာသာပြန်ထားသော အကြောင်းအရာအတွက် ဒေသသုံးပုံများ
- `images/` - အင်္ဂလိပ်အကြောင်းအရာအတွက် မူရင်းပုံများ
- `.devcontainer/` - VS Code ဖွံ့ဖြိုးရေး container ဖွဲ့စည်းပုံ
- `.github/` - GitHub Actions workflow များနှင့် template များ

### မှီခိုမှုများ

အဓိက package များကို `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework နှင့် သင်တန်းပေါင်းစည်းမှုများ
- `azure-ai-projects` - Microsoft Foundry ပရောဂျက်များနှင့် agent ဗားရှင်းများ
- `azure-identity` - Azure အထောက်အထားဖြင့် ဝင်ရောက်မှု (AzureCliCredential)
- `azure-search-documents` - Azure AI Search ပေါင်းစည်းမှု
- `mcp[cli]` - Model Context Protocol ပံ့ပိုးမှု

ရွေးချယ်နိုင်သော အဝေးရှိ A2A client များသည် `agent-framework-a2a` နှင့် `a2a-sdk`တို့ကို သီးခြား pin လုပ်ထားသည် `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->