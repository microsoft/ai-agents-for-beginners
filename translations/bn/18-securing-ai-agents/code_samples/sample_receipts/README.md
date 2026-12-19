# নমুনা রসিদের ফিক্সচার

নোটবুক চালানো ছাড়াই পরিদর্শনের জন্য আগে থেকে তৈরি চারটি রসিদ ফাইল।

| ফাইল | বিবরণ |
|---|---|
| `01_valid_receipt.json` | একটি বৈধ স্বাক্ষরিত রসিদ `lookup_flights` টুল কলের জন্য। যাচাইকরণে True ফেরত আসে। |
| `02_tampered_receipt.json` | স্বাক্ষর করার পর একটি ক্ষেত্র পরিবর্তন করা একই রসিদ। যাচাইকরণে False ফেরত আসে। |
| `03_chain_three_receipts.json` | তিনটি বৈধ রসিদের একটি শৃঙ্খল (search, hold, book) সহ `previous_receipt_hash` যেগুলোর প্রতিটি আগেরটির সঙ্গে সংযুক্ত। |
| `04_resigned_receipt.json` | একই রসিদে কারসাজি করে আক্রমণকারীর নিজস্ব পাবলিক কী এমবেড করে আবার স্বাক্ষর করা হয়েছে। এর ভেতরের কী দিয়ে যাচাই হয়। ইস্যুকারীর কী দিয়ে যাচাই ব্যর্থ হয়। |

ফিক্সচারগুলো সরাসরি Ed25519 দিয়ে পেলোডের canonical JCS বাইটে স্বাক্ষর করে।
SHA-256 কনটেন্ট ডাইজেস্ট এবং রসিদ-শৃঙ্খলের লিংকের জন্য ব্যবহৃত হয়, তবে স্বাক্ষর করার আগে
অতিরিক্ত প্রি-হ্যাশ হিসেবে নয়।

## নমুনাগুলো যাচাই করা

এ `18-signed-receipts.ipynb`-এ, প্রথমে Setup এবং Section 1 থেকে 3 চালান।
Section 3-এ সংজ্ঞায়িত হয়েছে `verify_chain`; শুধু Section 1 এবং 2 যথেষ্ট নয়।
এরপর একটি নতুন সেলে নিচের ব্লকটি চালান; নোটবুকের কার্যকরী ডিরেক্টরিটি
সেট করে `18-securing-ai-agents/code_samples`। নিচের ফিক্সচার পাথগুলো ওই ডিরেক্টরির
সাপেক্ষে।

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

### Jupyter ছাড়া উদাহরণটি পরীক্ষা করা

রিপোজিটরির রুট থেকে, পাঠের নির্ভরতাগুলো ইনস্টল করে এই কমান্ডটি চালান:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

এই পরীক্ষাগুলো নোটবুকের Python উদাহরণ এবং উপরের README ব্লকটি হুবহু চালায়। এগুলো এটিও পরীক্ষা করে যে কারসাজি করা ফাইল এবং পিন না করা কী-গুলো
যাচাইকারীরা প্রত্যাখ্যান করে। নোটবুকের
যাচাইকারীরা প্রত্যাখ্যান করে। পরীক্ষাগুলো নোটবুকের `%pip` সেটআপ সেলটি বাদ দেয়, কারণ নির্ভরতাগুলো
আলাদাভাবে ইনস্টল করা হয়। এগুলো নোটবুক বা ফিক্সচার পরিবর্তন করে না।

## এগুলো কীভাবে তৈরি করা হয়েছে

ফিক্সচারগুলো নোটবুকের একই কোডপথ ব্যবহার করে; বাইট-স্তরে পুনরুৎপাদনযোগ্যতার জন্য একটি নির্দিষ্ট স্বাক্ষর কী
এবং নির্দিষ্ট টাইমস্ট্যাম্প ব্যবহার করা হয়েছে। আবার তৈরি করতে:

```bash
python3 generate_fixtures.py
```

(স্ক্রিপ্টটি রয়েছে `generate_fixtures.py` এই ডিরেক্টরিতে।)

`../test_signed_receipts.py` স্বয়ংক্রিয়ভাবে এই সবকিছু পরীক্ষা করে: এটি
নোটবুকের কোড চালায়, নোটবুকের
`verify_receipt` এবং `verify_chain`দিয়ে এই চারটি ফিক্সচার যাচাই করে, এবং আবার তৈরি করা
ফিক্সচারগুলোর বাইট হুবহু এক কি না তা নিশ্চিত করে। `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## থেকে

কাঁচা JSON পরিদর্শন করে শিক্ষার্থীরা যা শেখে
কাঁচা রসিদ ফরম্যাট পড়লে এমন অন্তর্দৃষ্টি তৈরি হয়, যা নোটবুকের সেলগুলো সব সময় দিতে পারে না। JSON দ্রুত চোখ বুলিয়ে দেখলে শিক্ষার্থীরা প্রায়ই লক্ষ করে:

1. স্বাক্ষরটি একটি অপাঠ্য base64url স্ট্রিং, কিন্তু অন্য প্রতিটি ক্ষেত্রই সাধারণ
   পাঠযোগ্য JSON। স্বাক্ষর কনটেন্ট এনক্রিপ্ট করে না; বরং সেটির সত্যতা প্রমাণ করে।
2. এই `public_key` রসিদের মধ্যে এমবেড করা থাকে, ফলে ফাইলটি
   স্বাক্ষর
   `02_tampered_receipt.json` এর সঙ্গে `04_resigned_receipt.json`: দুটিই স্বাক্ষর করার পরে পরিবর্তন করা হয়েছিল, তবে দ্বিতীয়টিতে আক্রমণকারীর নিজস্ব কী দিয়ে আবার স্বাক্ষর করা হয়েছিল, তাই এটি সঙ্গে থাকা কী দিয়ে যাচাই হয়। এমবেড করা কী
   স্বাক্ষর করার পরে পরিবর্তন করা হয়েছিল, তবে দ্বিতীয়টিতে আক্রমণকারীর
   নিজস্ব কী দিয়ে আবার স্বাক্ষর করা হয়েছিল, তাই এটি সঙ্গে থাকা কী দিয়ে যাচাই হয়। এমবেড করা কী
   ফাইলটি অভ্যন্তরীণভাবে সঙ্গতিপূর্ণ—এ কথা জানায়। অন্য কোথাও থেকে পাওয়া কী-ই কেবল
   জানায়, কে এটি ইস্যু করেছে।
3. এর বাইরের যেকোনো ক্ষেত্রের একটি অক্ষর পরিবর্তন করে `signature`, তারপর
   এই ফাইলটিকে `02_tampered_receipt.json`এর সঙ্গে আবার তুলনা করলে
   বাইট-স্তরের প্রক্রিয়াটি স্পষ্ট হয়ে ওঠে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->