# ਰਸੀਦ ਦੇ ਨਮੂਨਾ ਫਿਕਸਚਰ

ਨੋਟਬੁੱਕ ਚਲਾਏ ਬਿਨਾਂ ਜਾਂਚ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਤਿਆਰ ਕੀਤੀਆਂ ਚਾਰ ਰਸੀਦ ਫ਼ਾਈਲਾਂ।

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਹੈ |
|---|---|
| `01_valid_receipt.json` | ਇੱਕ ਵੈਧ ਦਸਤਖ਼ਤਸ਼ੁਦਾ ਰਸੀਦ, ਜਿਸ ਵਿੱਚ ਇੱਕ `lookup_flights` ਟੂਲ ਕਾਲ ਹੈ। ਤਸਦੀਕ ਦਾ ਨਤੀਜਾ True ਆਉਂਦਾ ਹੈ। |
| `02_tampered_receipt.json` | ਉਹੀ ਰਸੀਦ, ਜਿਸ ਦੇ ਇੱਕ ਖੇਤਰ ਨੂੰ ਦਸਤਖ਼ਤ ਕਰਨ ਤੋਂ ਬਾਅਦ ਬਦਲਿਆ ਗਿਆ ਹੈ। ਤਸਦੀਕ ਦਾ ਨਤੀਜਾ False ਆਉਂਦਾ ਹੈ। |
| `03_chain_three_receipts.json` | ਤਿੰਨ ਵੈਧ ਰਸੀਦਾਂ ਦੀ ਇੱਕ ਲੜੀ (ਖੋਜ, ਹੋਲਡ, ਬੁਕਿੰਗ) ਦੇ ਨਾਲ `previous_receipt_hash` ਹਰ ਇੱਕ ਨੂੰ ਪਿਛਲੀ ਰਸੀਦ ਨਾਲ ਜੋੜਦੀ ਹੋਈ। |
| `04_resigned_receipt.json` | ਉਹੀ ਰਸੀਦ, ਜਿਸ ਨਾਲ ਛੇੜਛਾੜ ਕਰਨ ਤੋਂ ਬਾਅਦ ਹਮਲਾਵਰ ਨੇ ਆਪਣੇ ਹੀ ਜਨਤਕ ਕੁੰਜੀ ਨੂੰ ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਕੇ ਮੁੜ ਦਸਤਖ਼ਤ ਕੀਤੇ ਹਨ। ਇਸ ਦੇ ਅੰਦਰਲੀ ਕੁੰਜੀ ਨਾਲ ਤਸਦੀਕ ਹੋ ਜਾਂਦੀ ਹੈ। ਜਾਰੀਕਰਤਾ ਦੀ ਕੁੰਜੀ ਨਾਲ ਤਸਦੀਕ ਅਸਫਲ ਰਹਿੰਦੀ ਹੈ। |

ਇਹ ਫਿਕਸਚਰ ਪੇਲੋਡ ਦੇ ਕੈਨੋਨੀਕਲ JCS ਬਾਈਟਾਂ ਉੱਤੇ ਸਿੱਧੇ Ed25519 ਨਾਲ ਦਸਤਖ਼ਤ ਕਰਦੇ ਹਨ।
SHA-256 ਸਮੱਗਰੀ ਦੇ ਡਾਈਜੈਸਟਾਂ ਅਤੇ ਰਸੀਦ-ਲੜੀ ਦੇ ਲਿੰਕਾਂ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਨਾ ਕਿ ਦਸਤਖ਼ਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
ਵਾਧੂ ਹੈਸ਼ ਬਣਾਉਣ ਲਈ।

## ਨਮੂਨਿਆਂ ਦੀ ਤਸਦੀਕ

ਵਿੱਚ `18-signed-receipts.ipynb`, ਪਹਿਲਾਂ Setup ਅਤੇ Sections 1 ਤੋਂ 3 ਤੱਕ ਚਲਾਓ।
Section 3 ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਹੈ `verify_chain`; ਸਿਰਫ਼ Sections 1 ਅਤੇ 2 ਕਾਫ਼ੀ ਨਹੀਂ ਹਨ।
ਫਿਰ ਹੇਠਾਂ ਦਿੱਤਾ ਬਲਾਕ ਇੱਕ ਨਵੇਂ ਸੈੱਲ ਵਿੱਚ ਚਲਾਓ ਅਤੇ ਨੋਟਬੁੱਕ ਦੀ ਕਾਰਜਕਾਰੀ ਡਾਇਰੈਕਟਰੀ
ਇਹ ਸੈੱਟ ਕਰੋ: `18-securing-ai-agents/code_samples`. ਹੇਠਾਂ ਦਿੱਤੇ ਫਿਕਸਚਰ ਪਾਥ ਇਸ ਡਾਇਰੈਕਟਰੀ
ਦੇ ਮੁਕਾਬਲੇ ਸਾਪੇਖ ਹਨ।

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

### Jupyter ਤੋਂ ਬਿਨਾਂ ਉਦਾਹਰਨ ਦੀ ਜਾਂਚ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ, ਪਾਠ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਚਲਾਓ:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ਇਹ ਟੈਸਟ ਨੋਟਬੁੱਕ ਦੀਆਂ Python ਉਦਾਹਰਨਾਂ ਅਤੇ ਉੱਪਰ ਦਿੱਤਾ ਬਿਲਕੁਲ ਉਹੀ README ਬਲਾਕ ਚਲਾਉਂਦੇ ਹਨ।
ਇਹ ਇਹ ਵੀ ਜਾਂਚਦੇ ਹਨ ਕਿ ਤਸਦੀਕ ਕਰਨ ਵਾਲੇ ਛੇੜਛਾੜ ਅਤੇ ਪਿੰਨ ਨਾ ਕੀਤੀਆਂ ਕੁੰਜੀਆਂ ਨੂੰ ਰੱਦ ਕਰਦੇ ਹਨ। ਟੈਸਟ ਨੋਟਬੁੱਕ ਦੇ
ਸੈੱਟਅੱਪ ਸੈੱਲ ਨੂੰ ਛੱਡ ਦਿੰਦੇ ਹਨ, ਕਿਉਂਕਿ ਨਿਰਭਰਤਾਵਾਂ `%pip` ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।
ਇਹ ਨੋਟਬੁੱਕ ਜਾਂ ਫਿਕਸਚਰਾਂ ਨੂੰ ਨਹੀਂ ਬਦਲਦੇ।

## ਇਹ ਕਿਵੇਂ ਬਣਾਏ ਗਏ

ਫਿਕਸਚਰ ਨੋਟਬੁੱਕ ਵਾਲਾ ਹੀ ਕੋਡ ਪਾਥ ਵਰਤਦੇ ਹਨ, ਜਿਸ ਵਿੱਚ ਬਾਈਟ-ਦਰ-ਬਾਈਟ ਦੁਹਰਾਉਣਯੋਗਤਾ ਲਈ ਇੱਕ ਨਿਸ਼ਚਿਤ ਦਸਤਖ਼ਤ ਕੁੰਜੀ
ਅਤੇ ਨਿਸ਼ਚਿਤ ਟਾਈਮਸਟੈਂਪ ਵਰਤੇ ਗਏ ਹਨ। ਮੁੜ ਬਣਾਉਣ ਲਈ:

```bash
python3 generate_fixtures.py
```

(ਸਕ੍ਰਿਪਟ ਇਸ ਡਾਇਰੈਕਟਰੀ `generate_fixtures.py` ਵਿੱਚ ਹੈ।)

`../test_signed_receipts.py` ਇਹ ਸਭ ਕੁਝ ਆਪਣੇ ਆਪ ਜਾਂਚਦਾ ਹੈ: ਇਹ
ਨੋਟਬੁੱਕ ਦਾ ਕੋਡ ਚਲਾਉਂਦਾ ਹੈ, ਇਹਨਾਂ ਚਾਰ ਫਿਕਸਚਰਾਂ ਦੀ ਤਸਦੀਕ ਨੋਟਬੁੱਕ ਦੇ
`verify_receipt` ਅਤੇ `verify_chain`ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਰਦਾ ਹੈ, ਅਤੇ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਫਿਕਸਚਰਾਂ ਨੂੰ ਮੁੜ ਬਣਾਉਣ ਨਾਲ
ਇੱਕੋ ਜਿਹੇ ਬਾਈਟ ਮਿਲਦੇ ਹਨ। ਇੱਥੋਂ `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## ਕੱਚਾ JSON ਦੇਖ ਕੇ ਵਿਦਿਆਰਥੀ ਕੀ ਸਿੱਖਦੇ ਹਨ

ਕੱਚੇ ਰਸੀਦ ਫਾਰਮੈਟ ਨੂੰ ਪੜ੍ਹਨ ਨਾਲ ਉਸ ਦੀ ਸਮਝ ਬਣਦੀ ਹੈ ਜੋ ਨੋਟਬੁੱਕ ਦੇ ਸੈੱਲ
ਹਮੇਸ਼ਾ ਨਹੀਂ ਦੇ ਸਕਦੇ। JSON ਨੂੰ ਸਰਸਰੀ ਤੌਰ 'ਤੇ ਦੇਖਣ ਵਾਲੇ ਵਿਦਿਆਰਥੀ ਅਕਸਰ ਇਹ ਗੱਲਾਂ ਵੇਖਦੇ ਹਨ:

1. ਦਸਤਖ਼ਤ ਇੱਕ ਅਪਾਰਦਰਸ਼ੀ base64url ਸਤਰ ਹੈ, ਪਰ ਹਰ ਦੂਜਾ ਖੇਤਰ ਸਾਦਾ
   ਪੜ੍ਹਨਯੋਗ JSON ਹੈ। ਦਸਤਖ਼ਤ ਸਮੱਗਰੀ ਨੂੰ ਇਨਕ੍ਰਿਪਟ ਨਹੀਂ ਕਰਦਾ; ਇਹ ਉਸ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ।
2. ਇਹ `public_key` ਰਸੀਦ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ, ਜਿਸ ਨਾਲ ਫ਼ਾਈਲ
   ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੀ ਬਣਦੀ ਹੈ, ਪਰ ਆਡੀਟਰ ਇਸ ਦੇ ਆਧਾਰ 'ਤੇ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦਾ। ਤੁਲਨਾ ਕਰੋ
   `02_tampered_receipt.json` ਦੇ ਨਾਲ `04_resigned_receipt.json`: ਦੋਵਾਂ ਨੂੰ ਦਸਤਖ਼ਤ ਕਰਨ ਤੋਂ ਬਾਅਦ
   ਬਦਲਿਆ ਗਿਆ ਸੀ, ਪਰ ਦੂਜੇ ਉੱਤੇ ਹਮਲਾਵਰ ਦੀ
   ਆਪਣੀ ਕੁੰਜੀ ਨਾਲ ਮੁੜ ਦਸਤਖ਼ਤ ਕੀਤੇ ਗਏ ਸਨ, ਇਸ ਲਈ ਇਹ ਉਸ ਕੁੰਜੀ ਨਾਲ ਤਸਦੀਕ ਹੋ ਜਾਂਦਾ ਹੈ ਜੋ ਇਸ ਵਿੱਚ ਹੈ। ਅੰਦਰਲੀ ਕੁੰਜੀ
   ਤੁਹਾਨੂੰ ਦੱਸਦੀ ਹੈ ਕਿ ਫ਼ਾਈਲ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਇਕਸਾਰ ਹੈ। ਸਿਰਫ਼ ਕਿਸੇ ਹੋਰ
   ਥਾਂ ਤੋਂ ਪ੍ਰਾਪਤ ਕੀਤੀ ਕੁੰਜੀ ਹੀ ਦੱਸਦੀ ਹੈ ਕਿ ਇਸ ਨੂੰ ਕਿਸ ਨੇ ਜਾਰੀ ਕੀਤਾ।
3. ਕਿਸੇ ਵੀ ਖੇਤਰ ਦੇ ਇੱਕ ਅੱਖਰ ਨੂੰ `signature`ਤੋਂ ਬਾਹਰ ਬਦਲਣਾ, ਫਿਰ
   ਇਸ ਫ਼ਾਈਲ ਦੀ ਇਸ ਨਾਲ ਦੁਬਾਰਾ ਤੁਲਨਾ ਕਰਨਾ `02_tampered_receipt.json`ਨਾਲ
   ਬਾਈਟ-ਪੱਧਰੀ ਵਿਧੀ ਨੂੰ ਠੋਸ ਤੌਰ 'ਤੇ ਸਮਝਿਆ ਜਾ ਸਕਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->