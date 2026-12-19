# 樣本收據測試資料

四個預先產生的收據檔案，無須執行 notebook 即可檢視。

| 檔案 | 內容 |
|---|---|
| `01_valid_receipt.json` | 一張有效簽署收據，適用於一次 `lookup_flights` 工具呼叫。驗證結果為 True。 |
| `02_tampered_receipt.json` | 同一張收據在簽署後修改了一個欄位。驗證結果為 False。 |
| `03_chain_three_receipts.json` | 由三張有效收據串連而成的鏈 (搜尋、保留、預訂) ，並以 `previous_receipt_hash` 連結至前一張收據。 |
| `04_resigned_receipt.json` | 同一張收據遭篡改後，再由攻擊者重新簽署，並嵌入攻擊者自己的公鑰。使用收據內的金鑰驗證會成功；使用簽發者的金鑰驗證則會失敗。 |

這些測試資料直接使用 Ed25519 簽署 payload 的標準 JCS 位元組。
SHA-256 仍用於內容摘要和收據鏈結連結，而不會用作簽署前的
額外預先雜湊。

## 驗證樣本

在 `18-signed-receipts.ipynb`中，先執行 Setup 和第 1 至 3 節。
第 3 節會定義 `verify_chain`；只執行第 1 和第 2 節並不足夠。
然後在新儲存格中執行以下區塊，並將 notebook 的工作目錄
設為 `18-securing-ai-agents/code_samples`。以下的測試資料路徑相對於
該目錄。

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

### 不使用 Jupyter 檢查範例

在儲存庫根目錄中，安裝課程所需的依賴項並執行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

這些測試會執行 notebook 的 Python 範例，以及上方 README 中的完整程式碼區塊。
它們亦會檢查驗證器是否會拒絕遭篡改的資料和未固定的金鑰。測試會略過 notebook 的
初始化儲存格，因為依賴項 `%pip` 會另行安裝。它們不會更改 notebook 或測試資料。
它們不會更改 notebook 或測試資料。

## 這些資料的產生方式

這些測試資料使用與 notebook 相同的程式碼路徑，並採用一把固定的簽署金鑰
和固定的時間戳記，以確保位元組可重現。重新產生的方法：

```bash
python3 generate_fixtures.py
```

(指令碼位於 `generate_fixtures.py` 這個目錄中。)

`../test_signed_receipts.py` 會自動檢查以上所有項目：它會執行
notebook 的程式碼，使用 notebook 的
`verify_receipt` 和 `verify_chain`驗證這四份測試資料，並確認重新產生的
測試資料的位元組完全一致。在 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 檢視原始 JSON 能讓學生學到甚麼

閱讀原始收據格式，有助建立 notebook 儲存格未必能提供的直觀理解。
略讀 JSON 的學生通常會留意到：

1. 簽章是一串不透明的 base64url 字串，但其他欄位都是可直接閱讀的
   JSON。簽章不會加密內容，而是為內容提供佐證。
2. 該 `public_key` 嵌入在收據中，令檔案
   可獨立使用，但審核者並不會以它作驗證依據。比較
   `02_tampered_receipt.json` 與 `04_resigned_receipt.json`：兩者都在簽署後遭到
   修改，但第二份以攻擊者自己的金鑰重新簽署，因此可使用它附帶的金鑰
   通過驗證。嵌入的金鑰
   只能告訴你檔案內部一致。只有從
   其他地方取得的金鑰，才能告訴你是誰簽發了它。
3. 修改任何欄位中不屬於 `signature`的一個字元，然後
   再次將此檔案與 `02_tampered_receipt.json`比較，就能讓
   位元組層級的運作方式變得具體易明。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->