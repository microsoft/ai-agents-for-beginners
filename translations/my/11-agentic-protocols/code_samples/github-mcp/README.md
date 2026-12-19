# Github MCP Server ဥပမာ

## ဖော်ပြချက်

Microsoft Reactor က ကျင်းပသည့် AI Agents Hackathon အတွက် ဖန်တီးထားသော သရုပ်ပြပရိုဂရမ်ဖြစ်သည်။

ဤကိရိယာသည် အသုံးပြုသူ၏ Github repository များအပေါ် အခြေခံ၍ hackathon ပရောဂျက်များကို အကြံပြုရန် အသုံးပြုသည်။
ဤလုပ်ဆောင်ချက်ကို အောက်ပါအတိုင်း လုပ်ဆောင်သည်-

1. **Github Agent** - Github MCP Server ကို အသုံးပြု၍ repository များနှင့် ၎င်းတို့အကြောင်း အချက်အလက်များကို ရယူသည်။
2. **Hackathon Agent** - Github Agent မှ ရရှိသောဒေတာကို အသုံးပြုပြီး အသုံးပြုသူ၏ ပရောဂျက်များ၊ အသုံးပြုထားသော ဘာသာစကားများနှင့် AI Agents hackathon ၏ ပရောဂျက်လမ်းကြောင်းများအပေါ် အခြေခံ၍ ဖန်တီးမှုရှိသော hackathon ပရောဂျက်အကြံဉာဏ်များကို ထုတ်ပေးသည်။
3. **Events Agent** - Hackathon Agent ၏ အကြံပြုချက်အပေါ် အခြေခံ၍ Events Agent သည် AI Agent Hackathon စီးရီးမှ သက်ဆိုင်ရာပွဲများကို အကြံပြုမည်။
## ကုဒ်ကို လုပ်ဆောင်ခြင်း 

### လိုအပ်သော မှီခိုမှုများကို ထည့်သွင်းပါ

ဤ Chainlit UI ရွေးချယ်နိုင်သောအပိုင်းသည် Chainlit ၏ built-in MCP ပေါင်းစပ်မှုကို အသုံးပြုသည်။ Chainlit
2.12.0 တွင် လက်ရှိလိုအပ်သည်မှာ `mcp<2`ဖြစ်ပြီး၊ သင်ခန်းစာရှိ အခြား MCP နမူနာများတွင် အသုံးပြုထားသည်မှာ
MCP SDK 2.3.0 ဖြစ်သည်။ ဤသရုပ်ပြပရိုဂရမ်ကို ၎င်း၏ကိုယ်ပိုင် virtual environment ထဲတွင် ထားပါ-

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### ပတ်ဝန်းကျင် ကိန်းရှင်များ

ဤသရုပ်ပြပရိုဂရမ်သည် Microsoft Agent Framework၊ Azure OpenAI Service၊ Github MCP Server နှင့် Azure AI Search တို့ကို အသုံးပြုသည်။

ဤကိရိယာများကို အသုံးပြုရန် သင့်လျော်သော ပတ်ဝန်းကျင်ကိန်းရှင်များကို သတ်မှတ်ထားကြောင်း သေချာပါစေ-

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit Server ကို လုပ်ဆောင်ခြင်း

MCP server သို့ ချိတ်ဆက်ရန် ဤသရုပ်ပြပရိုဂရမ်သည် Chainlit ကို စကားပြောမျက်နှာပြင်အဖြစ် အသုံးပြုသည်။ 

Server ကို လုပ်ဆောင်ရန် သင့် terminal တွင် အောက်ပါ command ကို အသုံးပြုပါ-

```bash
chainlit run app.py -w
```

ဤအရာက သင့် Chainlit server ကို `localhost:8000` တွင် စတင်စေပြီး သင့် Azure AI Search Index ကို `event-descriptions.md` အကြောင်းအရာဖြင့် ဖြည့်သွင်းပေးမည်။ 

## MCP Server သို့ ချိတ်ဆက်ခြင်း

Github MCP Server သို့ ချိတ်ဆက်ရန် “Type your message here..” စကားပြောဘောက်စ်အောက်ရှိ “plug” အိုင်ကွန်ကို ရွေးပါ-

![MCP ချိတ်ဆက်ရန်](../../../../../translated_images/my/mcp-chainlit-1.7ed66d648e3cfb28.webp)

ထို့နောက် “Connect an MCP” ကိုနှိပ်ပြီး Github MCP Server သို့ ချိတ်ဆက်ရန် command ကို ထည့်နိုင်သည်-

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

“[YOUR PERSONAL ACCESS TOKEN]” ကို သင့်ကိုယ်ပိုင် Personal Access Token ဖြင့် အစားထိုးပါ။ 

ချိတ်ဆက်ပြီးနောက်၊ ပလပ်အိုင်ကွန်ဘေးတွင် (1) ချိတ်ဆက်ထားကြောင်း အတည်ပြုရန် တွေ့ရမည်။ မတွေ့ပါက chainlit server ကို အောက်ပါ command ဖြင့် ပြန်လည်စတင်ကြည့်ပါ `chainlit run app.py -w`.

## သရုပ်ပြပရိုဂရမ်ကို အသုံးပြုခြင်း 

Hackathon ပရောဂျက်များကို အကြံပြုသည့် agent workflow ကို စတင်ရန် အောက်ပါကဲ့သို့ မက်ဆေ့ချ်တစ်ခု ရိုက်ထည့်နိုင်သည်- 

“Github အသုံးပြုသူ koreyspace အတွက် hackathon ပရောဂျက်များကို အကြံပြုပါ”

Router Agent သည် သင့်တောင်းဆိုချက်ကို ဆန်းစစ်ပြီး မည်သည့် agent များကို ပေါင်းစပ်အသုံးပြုသင့်သည်ကို ဆုံးဖြတ်မည် (GitHub၊ Hackathon နှင့် Events) တို့အနက် သင့်မေးမြန်းချက်ကို ကိုင်တွယ်ရန် အသင့်လျော်ဆုံး agent များဖြစ်သည်။ GitHub repository ခွဲခြမ်းစိတ်ဖြာမှု၊ ပရောဂျက်အကြံဉာဏ်ထုတ်ခြင်းနှင့် သက်ဆိုင်ရာ နည်းပညာပွဲများအပေါ် အခြေခံ၍ ပြည့်စုံသော အကြံပြုချက်များပေးရန် agent များသည် အတူတကွ လုပ်ဆောင်ကြသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->