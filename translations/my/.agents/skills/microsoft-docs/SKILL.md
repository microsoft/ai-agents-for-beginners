---
name: microsoft-docs
---
# Microsoft Docs

Microsoft နည်းပညာဂေဟစနစ်အတွက် သုတေသနကျွမ်းကျင်မှု။ learn.microsoft.com နှင့် ၎င်းပြင်ပရှိ documentation များကို လွှမ်းခြုံသည် (VS Code၊ GitHub၊ Aspire၊ Agent Framework repos).

---

## မူရင်းရွေးချယ်မှု៖ Microsoft Learn MCP

ဤကိရိယာများကို အသုံးပြုပါ **learn.microsoft.com ပေါ်ရှိ အရာအားလုံးအတွက်** — Azure၊ .NET၊ M365၊ Power Platform၊ Agent Framework၊ Semantic Kernel၊ Windows နှင့် အခြားအရာများ။ Microsoft documentation ဆိုင်ရာ မေးမြန်းချက်အများစုအတွက် အဓိကအသုံးပြုရမည့်ကိရိယာဖြစ်သည်။

| ကိရိယာ | ရည်ရွယ်ချက် |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com ကို ရှာဖွေရန် — အယူအဆများ၊ လမ်းညွှန်ချက်များ၊ သင်ခန်းစာများ၊ ဖွဲ့စည်းမှုဆိုင်ရာအချက်အလက်များ |
| `microsoft_code_sample_search` | Learn docs မှ အလုပ်လုပ်နိုင်သော ကုဒ်နမူနာများကို ရှာပါ။ ပိုကောင်းသောရလဒ်များရရန် `language` (`python`, `csharp`စသည်တို့) အသုံးပြုပါ |
| `microsoft_docs_fetch` | သတ်မှတ်ထားသော URL တစ်ခုမှ စာမျက်နှာအပြည့်အစုံကို ရယူပါ (ရှာဖွေမှုအကျဉ်းချုပ်များ မလုံလောက်သည့်အခါ) |

အသုံးပြုပါ `microsoft_docs_fetch` ရှာဖွေပြီးနောက် သင်ခန်းစာအပြည့်အစုံ၊ ဖွဲ့စည်းမှုရွေးချယ်စရာအားလုံးကို လိုအပ်သည့်အခါ သို့မဟုတ် ရှာဖွေမှုအကျဉ်းချုပ်များ ဖြတ်တောက်ခံထားရသည့်အခါ။

---

## ခြွင်းချက်များ- အခြားကိရိယာများကို အသုံးပြုရမည့်အချိန်

အောက်ပါအမျိုးအစားများ၏ စာရွက်စာတမ်းများသည် **ပြင်ပတွင်** ရှိသည်။ ထိုအစား သတ်မှတ်ထားသောကိရိယာကို အသုံးပြုပါ။

### Aspire — Aspire MCP Server ကို အသုံးပြုပါ (ဦးစားပေး) သို့မဟုတ် Context7

Aspire docs များသည် **aspire.dev**, ပေါ်တွင်ရှိပြီး Learn ပေါ်တွင် မရှိပါ။ အကောင်းဆုံးကိရိယာသည် သင့် Aspire CLI ဗားရှင်းပေါ် မူတည်သည်-

**CLI 13.2+** (အကြံပြုထားသည်) — Aspire MCP server တွင် ပါဝင်ပြီးသား docs ရှာဖွေရေးကိရိယာများ ရှိသည်-

| MCP ကိရိယာ | ဖော်ပြချက် |
|----------|-------------|
| `list_docs` | aspire.dev မှ ရရှိနိုင်သော documentation အားလုံးကို စာရင်းပြုစုသည် |
| `search_docs` | aspire.dev အကြောင်းအရာများကို အလေးပေးတွက်ချက်ထားသော စကားလုံးအခြေပြု ရှာဖွေမှု |
| `get_doc` | slug ဖြင့် သတ်မှတ်ထားသော စာရွက်စာတမ်းတစ်ခုကို ရယူသည် |

ဤအရာများကို Aspire CLI 13.2 တွင် ထည့်သွင်းပေးထားသည် ([PR #14028](https://github.com/microsoft/aspire/pull/14028))ဖြင့်။ အပ်ဒိတ်လုပ်ရန်- `aspire update --self --channel daily`.

**CLI 13.1** — MCP server သည် integration များကို ရှာဖွေပေးသည် (`list_integrations`, `get_integration_docs`) သို့သော် **မဟုတ်ပါ** docs ရှာဖွေမှု။ အစားထိုးအနေဖြင့် Context7 ကို အသုံးပြုပါ-

| Library ID | အသုံးပြုရန် |
|---|---|
| `/microsoft/aspire.dev` | အဓိက — လမ်းညွှန်ချက်များ၊ integrations၊ CLI ကိုးကားချက်၊ deployment |
| `/microsoft/aspire` | Runtime ရင်းမြစ် — API အတွင်းပိုင်း၊ အကောင်အထည်ဖော်မှုအသေးစိတ်များ |
| `/communitytoolkit/aspire` | အသိုင်းအဝိုင်း integrations — Go၊ Java၊ Node.js၊ Ollama |

### VS Code — Context7 ကို အသုံးပြုပါ

VS Code docs များသည် **code.visualstudio.com**, ပေါ်တွင်ရှိပြီး Learn ပေါ်တွင် မရှိပါ။

| Library ID | အသုံးပြုရန် |
|---|---|
| `/websites/code_visualstudio` | အသုံးပြုသူစာရွက်စာတမ်းများ — ဆက်တင်များ၊ လုပ်ဆောင်ချက်များ၊ အမှားရှာဖွေခြင်း၊ remote dev |
| `/websites/code_visualstudio_api` | Extension API — webviews၊ TreeViews၊ commands၊ contribution points |

### GitHub — Context7 ကို အသုံးပြုပါ

GitHub docs များသည် **docs.github.com** နှင့် **cli.github.com**.

| Library ID | အသုံးပြုရန် |
|---|---|
| `/websites/github_en` | Actions၊ API၊ repos၊ လုံခြုံရေး၊ စီမံခန့်ခွဲမှု၊ Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) commands နှင့် flags |

### Agent Framework — Learn MCP + Context7 ကို အသုံးပြုပါ

Agent Framework သင်ခန်းစာများသည် learn.microsoft.com ပေါ်တွင် ရှိသည် (အသုံးပြုပါ `microsoft_docs_search`)၊ သို့သော် **GitHub repo** တွင် API အဆင့်အသေးစိတ်များ ရှိပြီး ၎င်းတို့သည် ထုတ်ဝေပြီးသော docs များထက် မကြာခဏ ပိုမိုပြည့်စုံသည် — အထူးသဖြင့် DevUI REST API ကိုးကားချက်၊ CLI ရွေးချယ်စရာများနှင့် .NET ပေါင်းစည်းမှုတို့ ဖြစ်သည်။

| Library ID | အသုံးပြုရန် |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | သင်ခန်းစာများ — DevUI လမ်းညွှန်များ၊ tracing၊ workflow orchestration |
| `/microsoft/agent-framework` | API အသေးစိတ်များ — DevUI REST endpoints၊ CLI flags၊ auth၊ .NET `AddDevUI`/`MapDevUI` |

**DevUI အကြံပြုချက်:** လုပ်နည်းလမ်းညွှန်များအတွက် Learn ဝဘ်ဆိုက်ရင်းမြစ်ကို မေးမြန်းပြီးနောက် API အဆင့်အသေးစိတ်များအတွက် repo ရင်းမြစ်ကို မေးမြန်းပါ (endpoint schemas၊ proxy config၊ auth tokens).

---

## Context7 စနစ်ထည့်သွင်းခြင်း

Context7 မေးမြန်းမှုတိုင်းအတွက် library ID ကို အရင်ဖြေရှင်းရယူပါ (session တစ်ခုလျှင် တစ်ကြိမ်):

1. ခေါ်ဆိုပါ `mcp_context7_resolve-library-id` နည်းပညာအမည်ကို အသုံးပြုပြီး
2. ခေါ်ဆိုပါ `mcp_context7_query-docs` ရရှိလာသော library ID နှင့် သီးခြားမေးမြန်းချက်ကို အသုံးပြုပြီး

---

## ထိရောက်သော မေးမြန်းချက်များ ရေးသားခြင်း

တိကျစွာဖော်ပြပါ — ဗားရှင်း၊ ရည်ရွယ်ချက်နှင့် ဘာသာစကားကို ထည့်သွင်းပါ-

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

အကြောင်းအရာကို ထည့်သွင်းပါ-
- **ဗားရှင်း** သက်ဆိုင်ပါက (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **လုပ်ငန်းရည်ရွယ်ချက်** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ဘာသာစကား** ဘာသာစကားမျိုးစုံပါဝင်သော docs များအတွက် (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->