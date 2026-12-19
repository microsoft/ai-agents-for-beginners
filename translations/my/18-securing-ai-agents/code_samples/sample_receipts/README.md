# နမူနာ လက်ခံပြေစာ ဖိုင်များ

Notebook ကို မ run ဘဲ စစ်ဆေးနိုင်ရန် ကြိုတင်ထုတ်လုပ်ထားသော လက်ခံပြေစာဖိုင် လေးခု။

| ဖိုင် | ၎င်း၏ အကြောင်းအရာ |
|---|---|
| `01_valid_receipt.json` | အကျုံးဝင်သော လက်မှတ်ထိုးထားသည့် လက်ခံပြေစာတစ်ခု `lookup_flights` tool call အတွက် ဖြစ်သည်။ အတည်ပြုချက်ရလဒ်မှာ True ဖြစ်သည်။ |
| `02_tampered_receipt.json` | လက်မှတ်ထိုးပြီးနောက် အကွက်တစ်ခုကို ပြင်ဆင်ထားသော အလားတူ လက်ခံပြေစာ။ အတည်ပြုချက်ရလဒ်မှာ False ဖြစ်သည်။ |
| `03_chain_three_receipts.json` | အကျုံးဝင်သော လက်ခံပြေစာ သုံးခုပါဝင်သည့် ကွင်းဆက် (search, hold, book) တို့ဖြင့် ဖွဲ့စည်းထားပြီး `previous_receipt_hash` တစ်ခုစီကို ယခင်တစ်ခုနှင့် ချိတ်ဆက်ထားသည်။ |
| `04_resigned_receipt.json` | တိုက်ခိုက်သူက ပြင်ဆင်ပြီးနောက် ၎င်း၏ကိုယ်ပိုင် public key ကို ထည့်သွင်း၍ ပြန်လည်လက်မှတ်ထိုးထားသော အလားတူ လက်ခံပြေစာ။ ၎င်းအတွင်းရှိ key ဖြင့် အတည်ပြုနိုင်သော်လည်း ထုတ်ပေးသူ၏ key ဖြင့် အတည်ပြုမရပါ။ |

ဤ fixture များသည် payload ၏ canonical JCS bytes များကို Ed25519 ဖြင့် တိုက်ရိုက်လက်မှတ်ထိုးထားသည်။
SHA-256 ကို အကြောင်းအရာ digest များနှင့် လက်ခံပြေစာကွင်းဆက် ချိတ်ဆက်မှုများအတွက် ဆက်လက်အသုံးပြုထားပြီး၊
လက်မှတ်မထိုးမီ ကြိုတင် hash လုပ်ရန် မသုံးပါ။

## နမူနာများကို အတည်ပြုခြင်း

တွင် `18-signed-receipts.ipynb`, Setup နှင့် Sections 1 မှ 3 အထိကို အရင် run ပါ။
Section 3 တွင် `verify_chain`ကို သတ်မှတ်ထားသည်။ Section 1 နှင့် 2 တို့သာဖြင့် မလုံလောက်ပါ။
ထို့နောက် notebook ၏ working directory ကို
ဟု သတ်မှတ်ပြီး `18-securing-ai-agents/code_samples`အောက်ပါ fixture လမ်းကြောင်းများသည်
ထိုလမ်းညွှန်နှင့် နှိုင်းယှဉ်ထားသည်။

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Jupyter မသုံးဘဲ နမူနာကို စစ်ဆေးခြင်း

repository ၏ root မှ သင်ခန်းစာအတွက် လိုအပ်ချက်များကို ထည့်သွင်းပြီး အောက်ပါအတိုင်း run ပါ။

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ဤစမ်းသပ်မှုများသည် notebook ရှိ Python နမူနာများနှင့် အထက်ပါ README block အတိအကျကို
လုပ်ဆောင်သည်။ ၎င်းတို့သည် ပြင်ဆင်ထားသော အကြောင်းအရာများနှင့် pin မလုပ်ထားသော key များကို
အတည်ပြုသူများက ပယ်ချကြောင်းကိုလည်း စစ်ဆေးသည်။ ၎င်းတို့သည် notebook ၏ `%pip` dependencies များကို သီးခြား
ထည့်သွင်းထားသောကြောင့် setup cell ကို ကျော်သွားသည်။ ၎င်းတို့သည် notebook သို့မဟုတ် fixture များကို ပြောင်းလဲခြင်းမရှိပါ။

## ဤအရာများကို မည်သို့ထုတ်လုပ်ခဲ့သည်

ဤ fixture များသည် byte များ ထပ်တူကျစေရန် သတ်မှတ်ထားသော signing key တစ်ခုနှင့် အချိန်တံဆိပ်များကို အသုံးပြုပြီး
notebook နှင့် တူညီသော code လမ်းကြောင်းကို အသုံးပြုထားသည်။ ပြန်လည်ထုတ်လုပ်ရန်-

```bash
python3 generate_fixtures.py
```

(Script သည် `generate_fixtures.py` ဤလမ်းညွှန်ထဲတွင် ရှိသည်။)

`../test_signed_receipts.py` ဤအရာအားလုံးကို အလိုအလျောက်စစ်ဆေးသည်။ ၎င်းသည်
notebook ၏ code ကို run လုပ်ပြီး၊ ဤ fixture လေးခုကို notebook ၏
`verify_receipt` နှင့် `verify_chain`တို့ဖြင့် အတည်ပြုကာ၊
fixture များကို ပြန်ထုတ်လုပ်သည့်အခါ byte များ တူညီကြောင်း အတည်ပြုသည်။ `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## ရင်းမြစ် JSON ကို စစ်ဆေးခြင်းမှ ကျောင်းသားများ သင်ယူရမည့်အရာများ

လက်ခံပြေစာ၏ မူရင်းပုံစံကို ဖတ်ရှုခြင်းဖြင့် notebook ထဲရှိ cell များက အမြဲမပေးနိုင်သော
နားလည်မှုကို ရရှိစေသည်။ JSON ကို အလျင်အမြန်ဖတ်ရှုသူများသည် မကြာခဏ အောက်ပါတို့ကို သတိပြုမိကြသည်။

1. လက်မှတ်သည် ဖတ်မရသော base64url string တစ်ခုဖြစ်သော်လည်း အခြားအကွက်အားလုံးမှာ
   ဖတ်ရှုနိုင်သော JSON ဖြစ်သည်။ လက်မှတ်သည် အကြောင်းအရာကို စာဝှက်ထားခြင်းမဟုတ်ဘဲ ၎င်းအပေါ် သက်သေခံခြင်းဖြစ်သည်။
2. ကို `public_key` လက်ခံပြေစာထဲတွင် ထည့်သွင်းထားသောကြောင့် ဖိုင်သည်
   ကိုယ်တိုင်ပါဝင်သည့် ဖိုင်ဖြစ်သော်လည်း စာရင်းစစ်သူက အတည်ပြုရာတွင် အသုံးပြုသည့်အရာ မဟုတ်ပါ။ နှိုင်းယှဉ်ကြည့်ပါ
   `02_tampered_receipt.json` နှင့် `04_resigned_receipt.json`။ နှစ်ခုစလုံးကို လက်မှတ်ထိုးပြီးနောက်
   ပြင်ဆင်ထားသော်လည်း ဒုတိယတစ်ခုကို တိုက်ခိုက်သူ၏
   ကိုယ်ပိုင် key ဖြင့် ပြန်လည်လက်မှတ်ထိုးထားသောကြောင့် ၎င်းတွင်ပါရှိသော key ဖြင့် အတည်ပြုနိုင်သည်။ ထည့်သွင်းထားသော key
   သည် ဖိုင်အတွင်းပိုင်း တစ်သမတ်တည်းဖြစ်ကြောင်း ပြသသည်။ အခြားနေရာမှ ရယူထားသော key တစ်ခုသာ
   ၎င်းကို မည်သူထုတ်ပေးသည်ကို ပြသနိုင်သည်။
3. မည်သည့်အကွက်တွင်မဆို စာလုံးတစ်လုံးတည်းကို ပြင်ဆင်ပြီးနောက် `signature`၊ ထို့နောက်
   ဤဖိုင်ကို `02_tampered_receipt.json`နှင့် ပြန်လည်နှိုင်းယှဉ်ခြင်းဖြင့်
   byte အဆင့် လုပ်ဆောင်ပုံကို ရှင်းလင်းစွာ နားလည်နိုင်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->