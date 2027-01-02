# Sample Receipt Fixtures

Four receipt file wey don generate before, make you fit inspect dem without running the notebook.

| File | Wetin e be |
|---|---|
| `01_valid_receipt.json` | Valid signed receipt for one `lookup_flights` tool call. Verification go return True. |
| `02_tampered_receipt.json` | Na di same receipt wey dem change one field after signing. Verification go return False. |
| `03_chain_three_receipts.json` | Chain of three valid receipts (search, hold, book) wey get `previous_receipt_hash` link wey connect each one to di one before am. |
| `04_resigned_receipt.json` | Na di same receipt dem tamper with, then attacker sign am again, put im own public key inside. E pass verification against di key wey dey inside am. E fail against di issuer key. |

Di fixtures sign di payload canonical JCS bytes directly with Ed25519.
Dem still dey use SHA-256 for content digests and receipt-chain links, no be as
extra pre-hash before signing.

## How to verify di samples

For `18-signed-receipts.ipynb`, run Setup and Sections 1 to 3 first.
Section 3 define `verify_chain`; Sections 1 and 2 by demself no dey enough.
After dat, run dis block for new cell, make di notebook working directory
set to `18-securing-ai-agents/code_samples`. Di fixture paths wey dey below dey relative
to dat directory.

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

### Check di example without Jupyter

From di repository root, install di lesson dependencies and run:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Dis tests dey run di notebook Python examples and di exact README block
wey dey above. Dem still check say verifiers dey reject tampering and keys wey no pin. Di tests dey skip di notebook
setup cell because dependencies `%pip` dem install am separately. Dem no dey change di notebook or fixtures.
Dem no dey change di notebook or fixtures.

## How dem generate dis ones

Di fixtures dey use di same code path as di notebook, with one fixed signing key
and fixed timestamps make di bytes come out di same every time. To generate dem again:

```bash
python3 generate_fixtures.py
```

(Script dey for `generate_fixtures.py` inside dis directory.)

`../test_signed_receipts.py` dey check all dis by itself: e run di
notebook code, verify dis four fixtures with di notebook
`verify_receipt` and `verify_chain`, and confirm say when dem generate di
fixtures again, di bytes na di same. From `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Wetin students learn when dem inspect raw JSON

Reading di raw receipt format dey build understanding wey di notebook cells
no always provide. Students wey just skim di JSON dey often notice say:

1. Di signature na opaque base64url string, but every other field na plain
   JSON wey person fit read. Di signature no dey encrypt di content; e dey attest to am.
2. Di `public_key` dey inside di receipt, so di file
   fit stand by itself, but na no be wetin auditor dey verify against. Compare
   `02_tampered_receipt.json` am with `04_resigned_receipt.json`: dem alter both after signing, but dem sign di second one again with di attacker
   own key, so e verify against di key wey e carry. Di embedded key
   dey show say di file dey consistent inside itself. Na only key wey person get
   from somewhere else fit tell you who issue am.
   from somewhere else fit tell you who issue am.
3. Change just one character for any field wey dey outside `signature`, then
   compare dis file again with `02_tampered_receipt.json`, go make di
   byte-level mechanism clear.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->