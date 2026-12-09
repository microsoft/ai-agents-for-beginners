# Github MCP Server ဥပမာ

## ဖော်ပြချက်

ဤသရုပ်ပြကို Microsoft Reactor မှ ကျင်းပသော AI Agents Hackathon အတွက် ဖန်တီးခဲ့သည်။

ဤကိရိယာများကို အသုံးပြုသူ၏ Github repository များအပေါ် အခြေခံ၍ hackathon ပရောဂျက်များကို အကြံပြုရန် အသုံးပြုသည်။
ဤသို့ လုပ်ဆောင်သည်-

1. **Github Agent** - repository များနှင့် ၎င်းတို့အကြောင်း အချက်အလက်များကို ရယူရန် Github MCP Server ကို အသုံးပြုသည်။
2. **Hackathon Agent** - Github Agent ထံမှ ဒေတာများကို ရယူပြီး ပရောဂျက်များ၊ အသုံးပြုသူ အသုံးပြုသည့် ပရိုဂရမ်းမင်းဘာသာစကားများနှင့် AI Agents hackathon အတွက် ပရောဂျက်ခေါင်းစဉ်များအပေါ် အခြေခံ၍ ဖန်တီးမှုရှိသော hackathon ပရောဂျက် စိတ်ကူးများကို ဖော်ထုတ်သည်။
3. **Events Agent** - hackathon agent ၏ အကြံပြုချက်အပေါ် အခြေခံ၍ AI Agent Hackathon စီးရီးမှ သက်ဆိုင်ရာ ပွဲများကို events agent က အကြံပြုမည်။
## ကုဒ်ကို လုပ်ဆောင်ခြင်း

### လိုအပ်သော dependency များကို ထည့်သွင်းခြင်း

ဤရွေးချယ်နိုင်သော Chainlit UI သည် Chainlit ၏ built-in MCP integration ကို အသုံးပြုသည်။ Chainlit
2.12.0 တွင် လက်ရှိ `mcp<2` လိုအပ်သော်လည်း၊ သင်ခန်းစာရှိ အခြား MCP နမူနာများတွင်
MCP SDK 2.3.0 ကို အသုံးပြုသည်။ ဤသရုပ်ပြကို သီးခြား virtual environment တွင် ထားပါ-

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### ပတ်ဝန်းကျင် ကိန်းရှင်များ

ဤသရုပ်ပြတွင် Microsoft Agent Framework၊ Azure OpenAI Service၊ Github MCP Server နှင့် Azure AI Search ကို အသုံးပြုသည်။

ဤကိရိယာများကို အသုံးပြုနိုင်ရန် သင့်တွင် သင့်လျော်သော ပတ်ဝန်းကျင် ကိန်းရှင်များ သတ်မှတ်ထားကြောင်း သေချာပါစေ-

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit Server ကို လုပ်ဆောင်ခြင်း

MCP server သို့ ချိတ်ဆက်ရန် ဤသရုပ်ပြတွင် Chainlit ကို chat interface အဖြစ် အသုံးပြုသည်။

server ကို လုပ်ဆောင်ရန် သင့် terminal တွင် အောက်ပါ command ကို အသုံးပြုပါ-

```bash
chainlit run app.py -w
```

၎င်းသည် သင်၏ Chainlit server ကို `localhost:8000` တွင် စတင်ပေးမည်ဖြစ်ပြီး သင်၏ Azure AI Search Index ကို `event-descriptions.md` အကြောင်းအရာဖြင့် ဖြည့်သွင်းပေးမည်ဖြစ်သည်။

## MCP Server သို့ ချိတ်ဆက်ခြင်း

Github MCP Server သို့ ချိတ်ဆက်ရန် chat box "Type your message here.." အောက်ရှိ "plug" icon ကို ရွေးပါ-

![MCP ချိတ်ဆက်ရန်](../../../../../translated_images/my/mcp-chainlit-1.7ed66d648e3cfb28.webp)

ထို့နောက် Github MCP Server သို့ ချိတ်ဆက်ရန် command ကို ထည့်ရန် "Connect an MCP" ကို နှိပ်နိုင်သည်-

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" ကို သင်၏ အမှန်တကယ် Personal Access Token ဖြင့် အစားထိုးပါ။

ချိတ်ဆက်ပြီးနောက် ချိတ်ဆက်ထားကြောင်း အတည်ပြုရန် plug icon ဘေးတွင် (1) ကို တွေ့ရပါမည်။ မတွေ့ပါက `chainlit run app.py -w` ဖြင့် chainlit server ကို ပြန်လည်စတင်ကြည့်ပါ။

## သရုပ်ပြကို အသုံးပြုခြင်း

hackathon ပရောဂျက်များကို အကြံပြုသည့် agent workflow ကို စတင်ရန် အောက်ပါကဲ့သို့ မက်ဆေ့ချ်တစ်ခု ရိုက်ထည့်နိုင်သည်-

"Github အသုံးပြုသူ koreyspace အတွက် hackathon ပရောဂျက်များကို အကြံပြုပါ"

Router Agent သည် သင့်တောင်းဆိုချက်ကို ဆန်းစစ်ပြီး သင့်မေးမြန်းချက်ကို ကိုင်တွယ်ရန် မည်သည့် agent များ (GitHub၊ Hackathon နှင့် Events) ပေါင်းစပ်မှုက အသင့်တော်ဆုံးဖြစ်သည်ကို ဆုံးဖြတ်မည်။ GitHub repository ခွဲခြမ်းစိတ်ဖြာမှု၊ ပရောဂျက်စိတ်ကူး ဖော်ထုတ်မှုနှင့် သက်ဆိုင်ရာ နည်းပညာပွဲများအပေါ် အခြေခံ၍ ပြည့်စုံသော အကြံပြုချက်များ ပေးရန် agent များ အတူတကွ လုပ်ဆောင်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->