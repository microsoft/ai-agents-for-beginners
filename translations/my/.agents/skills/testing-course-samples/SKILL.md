---
name: testing-course-samples
---
# သင်ခန်းစာနမူနာများကို စမ်းသပ်ခြင်း

သင်ခန်းစာ notebook များနှင့် ကုဒ်နမူနာများကို တိုက်ရိုက်အသုံးပြုနိုင်သော
Microsoft Foundry / Azure OpenAI စနစ်ထည့်သွင်းမှုနှင့်အတူ အလုပ်လုပ်ကြောင်း အတည်ပြုပါ။ repo တွင် runner တစ်ခု ပါဝင်ပြီး
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ကို
Python notebook တစ်ခုစီကို headless ပုံစံဖြင့် လုပ်ဆောင်ကာ PASS/FAIL ဇယားကို ထုတ်ပေးသည်။

## မည်သည့်အခါ အသုံးပြုမည်
- "ကျွန်ုပ်၏ Azure subscription နှင့် notebook / နမူနာများအားလုံးကို အတည်ပြုစစ်ဆေးရန်။"
- "package များကို အဆင့်မြှင့်ခြင်း သို့မဟုတ် model များကို ပြောင်းလဲခြင်းပြီးနောက် သင်တန်းကို smoke-test လုပ်ရန်။"
- "မည်သည့်သင်ခန်းစာများက တိုက်ရိုက်အလုပ်လုပ်နေဆဲဖြစ်ပြီး / မည်သည့်သင်ခန်းစာများက မအောင်မြင်တော့သနည်း။"

ဤအရာကို **မ** သုံးပါနှင့် — AI Smoke Test GitHub Action အတွက် (အတည်ပြုသည့်အရာမှာ *ဖြန့်ချိထားသော*
hosted agent များဖြစ်သည် — ကြည့်ရန် [`tests/README.md`](../../../tests/README.md))။ ဤ skill သည်
notebook များကို စက်တွင်း၌ လုပ်ဆောင်သည်။

## ကြိုတင်လိုအပ်ချက်များ (အရင်စစ်ဆေးပါ)
Python ကို စတင်ခြင်း သို့မဟုတ် dependency များထည့်သွင်းခြင်းမပြုမီ runner နှင့်
လုပ်ဆောင်ရန်စီစဉ်ထားသော notebook တစ်ခုစီ၏ အကြောင်းအရာကို ပြန်လည်စစ်ဆေးပါ။ ရွေးချယ်မှုကို `-List` Python ကို မစတင်ဘဲ အစမ်းကြည့်ရန်
ပြန်လည်မစစ်ဆေးရသေးသော PR branch များ သို့မဟုတ် ပြုပြင်မွမ်းမံထားသော clone များကို အထောက်အထားအဖြစ်အသုံးပြုသည့် credential များရှိသော ပတ်ဝန်းကျင်တွင် မလုပ်ဆောင်ပါနှင့်။
။

1. **Python 3.12+** သင်တန်း၏ dependency များနှင့်အတူ — `python -m pip install -r requirements.txt`
   အပြင် executor ကိုလည်း ထည့်သွင်းပါ — `python -m pip install nbconvert ipykernel`.
2. **`.env` repo ၏ root directory တွင်** (မှ ကူးယူပါ [`.env.example`](../../../../../.env.example)) အနည်းဆုံး အောက်ပါတို့ပါဝင်ရမည် —
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry project endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — မပယ်ဖျက်ရသေးသော deployment တစ်ခု (ဥပမာ `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) နှင့် `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI ကို တိုက်ရိုက်ခေါ်သည့် သင်ခန်းစာများအတွက် (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** ပြီးစီးသည် — နမူနာများသည် အောက်ပါတို့ကို အသုံးပြု၍ အထောက်အထားပြသည် — `AzureCliCredential` (Entra ID၊ key မလိုဘဲ).
4. model deployment ရှိကြောင်း အတည်ပြုပါ —
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## အတည်ပြုစစ်ဆေးမှုကို လုပ်ဆောင်ခြင်း
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
အောက်ပါတို့မပါလျှင် လုပ်ဆောင်မှုကို ချက်ချင်းရပ်တန့်သည် — `-TrustSelectedNotebooks` နှင့် ရွေးချယ်မှုတစ်ခု
(`-Filter`, `-Only`, သို့မဟုတ် `-All`). `-All` ရွေးချယ်မှု filter များနှင့် တွဲသုံး၍မရပါ။
Filter များသည် အဆင်ပြေစေရန် ရွေးချယ်ပေးသည့်အရာများသာဖြစ်ပြီး လုံခြုံရေးအတားအဆီးများ မဟုတ်ပါ။ အလွန်ကျယ်ပြန့်သော wildcard များကြောင့်
အသစ်ထည့်ထားသော notebook များ ပါဝင်သွားနိုင်သည်။ ဖိုင်အမည်များကိုသာမကြည့်ဘဲ ရွေးချယ်ထားသော အကြောင်းအရာများကို ပြန်လည်စစ်ဆေးပါ။

ယုံကြည်စိတ်ချကြောင်း အသိအမှတ်ပြုချက်သည် **sandbox မဟုတ်ပါ၊**, signature စစ်ဆေးချက် သို့မဟုတ်
notebook သည် လုံခြုံကြောင်း အာမခံချက်လည်း မဟုတ်ပါ။ Notebook ကုဒ်သည် သင့်အသုံးပြုသူ၏ ခွင့်ပြုချက်များဖြင့် လုပ်ဆောင်ပြီး အောက်ပါတို့ကို ဝင်ရောက်အသုံးပြုနိုင်သည် —
ဖတ်ရှုနိုင်သော ဖိုင်များ၊ (ဥပမာ `.env`), အမွေဆက်ခံထားသော environment variable များ၊ ကွန်ရက်
ရင်းမြစ်များနှင့် ရရှိနိုင်သော Azure credential များ။ မှတ်တမ်းတင်ထားသော notebook သို့မဟုတ် သန့်ရှင်းသော Git tree ရှိခြင်းက ယုံကြည်စိတ်ချရကြောင်း သက်သေမပြနိုင်ပါ။ အန္တရာယ်ရှိစွာ ပြုပြင်ထားသော runner တစ်ခုက ၎င်း၏ကိုယ်ပိုင်ကာကွယ်မှုကို ဖယ်ရှားနိုင်သည်။
။
ယုံကြည်စိတ်ချရသော runner ကို အသုံးပြုပြီး၊
တကယ်မယုံကြည်ရသော ကုဒ်ကို စစ်ဆေးရန် သို့မဟုတ် လုပ်ဆောင်ရန်လိုပါက credential များနှင့် အထိခိုက်မခံသော mount များမပါဘဲ သီးခြားပြဋ္ဌာန်းထားသော isolation ကို အသုံးပြုပါ။

script သည် လုပ်ဆောင်ထားသော မိတ္တူများ၊ notebook တစ်ခုစီအတွက် log များနှင့် `results.json` ကို
`$env:TEMP\aiab-nbval` ရေးသားပေးပြီး မအောင်မြင်မှုအရေအတွက်ကို exit code အဖြစ် ပြန်ပေးသည်။

ယာယီမအောင်မြင်မှုများဖြစ်သည့် (မျှဝေသုံးစွဲသော subscription တွင် HTTP 429 rate limit များ၊ တစ်ခါတစ်ရံဖြစ်သော
`AzureCliCredential` token ပြဿနာ သို့မဟုတ် အချိန်ကုန်ဆုံးမှုတို့ကို) အလိုအလျောက် ပြန်လည်ကြိုးစားသည်
(`-Retries`, မူလတန်ဖိုး 2 ကြိမ်၊ `-RetryDelaySeconds` စောင့်ဆိုင်းချိန်ကို တိုးမြှင့်ခြင်းဖြင့်၊ မူလတန်ဖိုး 20)။ အကယ်၍
model deployment တစ်ခုတွင် 429 မကြာခဏဖြစ်နေပါက subscription ၏ GlobalStandard
TPM quota ကို (`az cognitiveservices usage list -l <region>`) စစ်ဆေးပါ — တစ်ခုတည်းသော
deployment ၏ capacity ကို တိုးမြှင့်ခြင်းက *subscription* quota ပြည့်နေသည့်အခါ အထောက်အကူမဖြစ်ပါ။

## ရလဒ်များကို အဓိပ္ပာယ်ဖော်ခြင်း
- `PASS` — notebook သည် cell အမှားမရှိဘဲ အစမှအဆုံး လုပ်ဆောင်ခဲ့သည်။
- `FAIL` — ပထမ `*Error` / `*Exception` စာကြောင်းကို ပြထားသည်။ traceback အပြည့်အစုံကို ကြည့်ရန် output directory ထဲရှိ ကိုက်ညီသော
  `log_*.txt` ဖိုင်ကို ဖွင့်ပါ။
- Notebook တစ်ခုတည်း၏ မအောင်မြင်မှုကို `-Timeout` (cell တစ်ခုစီအတွက်)ကန့်သတ်ထားသဖြင့် ရပ်တန့်နေသော
  လူပါဝင်ဆောင်ရွက်ရသည့် cell သည် `StdinNotImplementedError` တွင် ပေါ်လာပြီး လုပ်ဆောင်မှုကို အကန့်အသတ်မရှိ စောင့်ဆိုင်းနေစေမည်မဟုတ်ပါ။

## အပိုရင်းမြစ်များလိုအပ်သော သင်ခန်းစာများ (ထိုရင်းမြစ်များမရှိလျှင် မအောင်မြင်ရန် မျှော်လင့်ထားသည်)
| သင်ခန်းစာ | အပိုလိုအပ်ချက် |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, key) — မမ်မိုရီအတွင်း fallback နည်းလမ်းတစ်ခု ပါဝင်သည် |
| 11 MCP / GitHub | GitHub MCP server နှင့် PAT |
| 13 memory (cognee) | `cognee` model provider တစ်ခုဖြင့် စီစဉ်သတ်မှတ်ထားသည် |
| 15 browser-use | Playwright browser များကို ထည့်သွင်းထားရမည် (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime နှင့် ဒေါင်းလုဒ်လုပ်ထားသော Qwen model တစ်ခု (စက်ပေါ်တွင် လုပ်ဆောင်သည်၊ cloud မလိုပါ) |
| `*-dotnet-*` notebook များ | .NET Interactive kernel (မူလအားဖြင့် ဖယ်ထုတ်ထားသည်။ အသုံးပြုရန် `-IncludeDotnet`) |

## ပြန်လည်တင်ပြခြင်း
PASS/FAIL ဇယားအဖြစ် သင်ခန်းစာအလိုက် အုပ်စုဖွဲ့၍ အကျဉ်းချုပ်တင်ပြပါ။ ပြင်ဆင်ရန်လိုအပ်သော အမှန်တကယ် regression များကို သီးခြားဖော်ပြပါ။
(ကုဒ်/ပြင်ဆင်ရမည့် config ချို့ယွင်းချက်များ) နှင့် ပတ်ဝန်းကျင်ဆိုင်ရာ လိုအပ်ချက်မပြည့်မှုများကို ခွဲခြားပါ (Search မရှိခြင်း/Foundry Local/PAT),
တို့ကို ဖော်ပြပြီး အမှန်တကယ် မအောင်မြင်မှုတစ်ခုစီအတွက် မအောင်မြင်သော `log_*.txt` ကို ကိုးကားဖော်ပြပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->