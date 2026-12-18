# ಮಾದರಿ ರಸೀದಿ ಫಿಕ್ಚರ್‌ಗಳು

ನೋಟ್‌ಬುಕ್‌ ಅನ್ನು ಚಲಾಯಿಸದೆ ಪರಿಶೀಲಿಸಲು ಪೂರ್ವಸಿದ್ಧಪಡಿಸಿದ ನಾಲ್ಕು ರಸೀದಿ ಫೈಲ್‌ಗಳು.

| ಫೈಲ್ | ಅದು ಏನು |
|---|---|
| `01_valid_receipt.json` | ಒಂದು `lookup_flights` ಟೂಲ್ ಕರೆಗಾಗಿ ಮಾನ್ಯ ಸಹಿ ಮಾಡಿದ ರಸೀದಿ. ಪರಿಶೀಲನೆಯ ಫಲಿತಾಂಶ True ಆಗಿರುತ್ತದೆ. |
| `02_tampered_receipt.json` | ಸಹಿ ಮಾಡಿದ ನಂತರ ಒಂದು ಕ್ಷೇತ್ರವನ್ನು ಮಾರ್ಪಡಿಸಿದ ಅದೇ ರಸೀದಿ. ಪರಿಶೀಲನೆಯ ಫಲಿತಾಂಶ False ಆಗಿರುತ್ತದೆ. |
| `03_chain_three_receipts.json` | ಮೂರು ಮಾನ್ಯ ರಸೀದಿಗಳ ಸರಣಿ (ಹುಡುಕು, ಹಿಡಿದಿಡು, ಬುಕ್ ಮಾಡು) ಇವುಗಳನ್ನು `previous_receipt_hash` ಪ್ರತಿಯೊಂದನ್ನೂ ಹಿಂದಿನದಕ್ಕೆ ಜೋಡಿಸಿ. |
| `04_resigned_receipt.json` | ಅದೇ ರಸೀದಿಯನ್ನು ತಿದ್ದಿ, ನಂತರ ಆಕ್ರಮಣಕಾರನ ಸ್ವಂತ ಸಾರ್ವಜನಿಕ ಕೀಲಿಯನ್ನು ಅಳವಡಿಸಿ ಮರುಸಹಿ ಮಾಡಲಾಗಿದೆ. ಅದರೊಳಗಿನ ಕೀಲಿಯ ವಿರುದ್ಧ ಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. ನೀಡಿದವರ ಕೀಲಿಯ ವಿರುದ್ಧ ವಿಫಲವಾಗುತ್ತದೆ. |

ಈ ಫಿಕ್ಚರ್‌ಗಳು ಪೇಲೋಡ್‌ನ ಕ್ಯಾನೊನಿಕಲ್ JCS ಬೈಟ್‌ಗಳಿಗೆ ನೇರವಾಗಿ Ed25519 ಬಳಸಿ ಸಹಿ ಮಾಡುತ್ತವೆ.
ವಿಷಯದ ಡೈಜೆಸ್ಟ್‌ಗಳು ಮತ್ತು ರಸೀದಿ-ಸರಣಿ ಲಿಂಕ್‌ಗಳಿಗಾಗಿ SHA-256 ಬಳಕೆಯಲ್ಲಿದೆ; ಆದರೆ ಸಹಿ ಮಾಡುವ ಮೊದಲು
ಹೆಚ್ಚುವರಿ ಪೂರ್ವ-ಹ್ಯಾಶ್ ಆಗಿ ಅಲ್ಲ.

## ಮಾದರಿಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದು

ಇಲ್ಲಿ `18-signed-receipts.ipynb`, ಮೊದಲು Setup ಮತ್ತು Sections 1 ರಿಂದ 3 ರವರೆಗೆ ಚಲಾಯಿಸಿ.
Section 3 ಇದನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ `verify_chain`; Sections 1 ಮತ್ತು 2 ಮಾತ್ರ ಸಾಕಾಗುವುದಿಲ್ಲ.
ನಂತರ, ನೋಟ್‌ಬುಕ್‌ನ ಕಾರ್ಯನಿರ್ವಹಣಾ ಡೈರೆಕ್ಟರಿಯನ್ನು
ಗೆ ಹೊಂದಿಸಿ, ಹೊಸ ಸೆಲ್‌ನಲ್ಲಿ ಕೆಳಗಿನ ಬ್ಲಾಕ್ ಅನ್ನು ಚಲಾಯಿಸಿ `18-securing-ai-agents/code_samples`. ಕೆಳಗಿನ ಫಿಕ್ಚರ್ ಪಥಗಳು ಆ ಡೈರೆಕ್ಟರಿಗೆ ಸಂಬಂಧಿಸಿವೆ
.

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

### Jupyter ಇಲ್ಲದೆ ಉದಾಹರಣೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದು

ರೆಪೊಸಿಟರಿಯ ರೂಟ್‌ನಿಂದ, ಪಾಠದ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಇದನ್ನು ಚಲಾಯಿಸಿ:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ಈ ಪರೀಕ್ಷೆಗಳು ನೋಟ್‌ಬುಕ್‌ನ Python ಉದಾಹರಣೆಗಳು ಮತ್ತು ಮೇಲಿನ ನಿಖರ README ಬ್ಲಾಕ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತವೆ
ಮತ್ತು ತಿದ್ದುಪಡಿ ಮಾಡಿದ ರಸೀದಿಗಳು ಹಾಗೂ ಪಿನ್ ಮಾಡದ ಕೀಲಿಗಳನ್ನು ಪರಿಶೀಲಕರು ತಿರಸ್ಕರಿಸುತ್ತಾರೆಯೇ ಎಂದೂ ಪರಿಶೀಲಿಸುತ್ತವೆ. ಪರೀಕ್ಷೆಗಳು ನೋಟ್‌ಬುಕ್‌ನ
ಸೆಟಪ್ ಸೆಲ್ ಅನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತವೆ, ಏಕೆಂದರೆ ಅವಲಂಬನೆಗಳನ್ನು `%pip` ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಲಾಗುತ್ತದೆ.
ಅವು ನೋಟ್‌ಬುಕ್ ಅಥವಾ ಫಿಕ್ಚರ್‌ಗಳನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

## ಇವುಗಳನ್ನು ಹೇಗೆ ರಚಿಸಲಾಗಿದೆ

ಫಿಕ್ಚರ್‌ಗಳು ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿರುವ ಅದೇ ಕೋಡ್ ಮಾರ್ಗವನ್ನು ಬಳಸುತ್ತವೆ; ಬೈಟ್‌ಗಳ ಪುನರುತ್ಪಾದನೆ ಸಾಧ್ಯವಾಗಲು ಒಂದು ನಿಗದಿತ ಸಹಿ ಕೀಲಿ ಮತ್ತು ನಿಗದಿತ ಸಮಯಮುದ್ರೆಗಳಿವೆ. ಮರುರಚಿಸಲು:
ಈ ಕೆಳಗಿನಂತೆ ಮರುರಚಿಸಿ:

```bash
python3 generate_fixtures.py
```

(ಸ್ಕ್ರಿಪ್ಟ್ ಇಲ್ಲಿದೆ `generate_fixtures.py` ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ.)

`../test_signed_receipts.py` ಇವೆಲ್ಲವನ್ನೂ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪರಿಶೀಲಿಸುತ್ತದೆ: ಅದು
ನೋಟ್‌ಬುಕ್‌ನ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ, ಈ ನಾಲ್ಕು ಫಿಕ್ಚರ್‌ಗಳನ್ನು ನೋಟ್‌ಬುಕ್‌ನ
`verify_receipt` ಮತ್ತು `verify_chain`ಬಳಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ, ಹಾಗೆಯೇ ಮರುರಚಿಸಿದ
ಫಿಕ್ಚರ್‌ಗಳು ಅದೇ ಬೈಟ್‌ಗಳನ್ನು ನೀಡುತ್ತವೆಯೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ. ಇಲ್ಲಿಂದ `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## ಕಚ್ಚಾ JSON ಪರಿಶೀಲಿಸುವುದರಿಂದ ವಿದ್ಯಾರ್ಥಿಗಳು ಕಲಿಯುವುದು

ಕಚ್ಚಾ ರಸೀದಿ ಸ್ವರೂಪವನ್ನು ಓದುವುದರಿಂದ ನೋಟ್‌ಬುಕ್‌ನ ಸೆಲ್‌ಗಳು ಯಾವಾಗಲೂ ಒದಗಿಸದ ಒಳನೋಟ ಸಿಗುತ್ತದೆ
JSON ಅನ್ನು ಮೇಲ್ನೋಟಕ್ಕೆ ಓದುವ ವಿದ್ಯಾರ್ಥಿಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಇವುಗಳನ್ನು ಗಮನಿಸುತ್ತಾರೆ:

1. ಸಹಿಯು ಓದಲು ಸಾಧ್ಯವಿಲ್ಲದ ಅಪಾರದರ್ಶಕ base64url ಸ್ಟ್ರಿಂಗ್ ಆಗಿದೆ; ಆದರೆ ಇತರ ಎಲ್ಲ ಕ್ಷೇತ್ರಗಳು ಸರಳ
   ಓದಬಹುದಾದ JSON ಆಗಿವೆ. ಸಹಿಯು ವಿಷಯವನ್ನು ಎನ್‌ಕ್ರಿಪ್ಟ್ ಮಾಡುವುದಿಲ್ಲ; ಅದು ವಿಷಯಕ್ಕೆ ದೃಢೀಕರಣ ನೀಡುತ್ತದೆ.
2. ಈ `public_key` ರಸೀದಿಯಲ್ಲಿ ಅಳವಡಿಸಲಾಗಿದೆ; ಇದರಿಂದ ಫೈಲ್
   ಸ್ವಯಂಪೂರ್ಣವಾಗಿರುತ್ತದೆ, ಆದರೆ ಲೆಕ್ಕಪರಿಶೋಧಕರು ಪರಿಶೀಲಿಸಲು ಬಳಸುವ ಕೀಲಿ ಅದಲ್ಲ. ಇದನ್ನು
   `02_tampered_receipt.json` ಇದರೊಂದಿಗೆ ಹೋಲಿಸಿ `04_resigned_receipt.json`: ಎರಡನ್ನೂ
   ಸಹಿ ಮಾಡಿದ ನಂತರ ಬದಲಾಯಿಸಲಾಗಿದೆ; ಆದರೆ ಎರಡನೆಯದನ್ನು ಆಕ್ರಮಣಕಾರನ
   ಸ್ವಂತ ಕೀಲಿಯಿಂದ ಮರುಸಹಿ ಮಾಡಲಾಗಿದೆ. ಆದ್ದರಿಂದ ಅದು ತನ್ನಲ್ಲಿರುವ ಕೀಲಿಯ ವಿರುದ್ಧ ಪರಿಶೀಲನೆಯಲ್ಲಿ ತೇರ್ಗಡೆಯಾಗುತ್ತದೆ. ಅಳವಡಿಸಿದ ಕೀಲಿಯು
   ಫೈಲ್ ಆಂತರಿಕವಾಗಿ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂದು ತಿಳಿಸುತ್ತದೆ. ಬೇರೆಡೆಯಿಂದ ಪಡೆದ ಕೀಲಿಯೇ
   ಅದನ್ನು ಯಾರು ನೀಡಿದ್ದಾರೆ ಎಂದು ತಿಳಿಸುತ್ತದೆ.
3. ಯಾವುದೇ ಕ್ಷೇತ್ರದಲ್ಲಿನ ಒಂದೇ ಅಕ್ಷರವನ್ನು `signature`ಹೊರತುಪಡಿಸಿ ಮಾರ್ಪಡಿಸಿ, ನಂತರ
   ಈ ಫೈಲ್‌ನೊಂದಿಗೆ ಮತ್ತೆ ಹೋಲಿಸಿದಾಗ, `02_tampered_receipt.json`ಇದು
   ಬೈಟ್-ಮಟ್ಟದ ಕಾರ್ಯವಿಧಾನವನ್ನು ಸ್ಪಷ್ಟವಾಗಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->