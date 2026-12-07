# 收據範例測試資料

四個預先產生的收據檔案，無須執行 notebook 即可檢視。

| 檔案 | 說明 |
|---|---|
| `01_valid_receipt.json` | 一份針對 `lookup_flights` 工具呼叫的有效簽署收據。驗證結果為 True。 |
| `02_tampered_receipt.json` | 同一份收據在簽署後有一個欄位被修改。驗證結果為 False。 |
| `03_chain_three_receipts.json` | 由三份有效收據組成的鏈 (search、hold、book) 使用 `previous_receipt_hash` 將每份收據連結至前一份。 |
| `04_resigned_receipt.json` | 同一份收據被竄改後，由攻擊者以自己的金鑰重新簽署，並嵌入攻擊者自己的公開金鑰。使用其中的金鑰驗證會通過，但使用簽發者的金鑰驗證會失敗。 |

這些測試資料直接使用 Ed25519 簽署 payload 的標準 JCS 位元組。
SHA-256 仍用於內容摘要及收據鏈連結，而不是用作
簽署前的額外預先雜湊。

## 驗證範例

在 `18-signed-receipts.ipynb`中，先執行 Setup 及第 1 至第 3 節。
第 3 節定義了 `verify_chain`；僅執行第 1 及第 2 節並不足夠。
然後在新的儲存格中執行以下程式碼區塊，並將 notebook 的工作目錄
設為 `18-securing-ai-agents/code_samples`。以下測試資料路徑均相對於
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

在儲存庫根目錄安裝課程所需的依賴項，然後執行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

這些測試會執行 notebook 中的 Python 範例及上方 README 的完整程式碼區塊。
它們亦會檢查驗證程式是否拒絕遭竄改的資料及未釘選的金鑰。
測試會略過 notebook 的 `%pip` 設定儲存格，因為依賴項
已另外安裝。測試不會修改 notebook 或測試資料。

## 這些資料如何產生

這些測試資料使用與 notebook 相同的程式碼路徑，並使用固定的簽署金鑰
和固定時間戳，以確保可重新產生完全相同的位元組。重新產生的方法：

```bash
python3 generate_fixtures.py
```

(指令碼位於 `generate_fixtures.py` ，即此目錄中。)

`../test_signed_receipts.py` 會自動檢查以上所有項目：它會執行
notebook 的程式碼，使用 notebook 的
`verify_receipt` 及 `verify_chain`驗證這四份測試資料，並確認重新產生的
測試資料具有完全相同的位元組。從 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 學生從檢視原始 JSON 學到甚麼

閱讀原始收據格式有助培養直覺，這是 notebook 中的儲存格
未必總能提供的。瀏覽 JSON 的學生通常會留意到：

1. 簽名是一個無法直接解讀的 base64url 字串，但其他所有欄位都是
   可直接閱讀的 JSON。簽名不會加密內容；它用於證明內容的真確性。
2. 收據中嵌入了 `public_key` ，令檔案
   自成一體，但稽核員並不會依據它進行驗證。比較
   `02_tampered_receipt.json` 與 `04_resigned_receipt.json`：兩者均
   在簽署後被修改，但第二份由攻擊者使用
   自己的金鑰重新簽署，因此使用其攜帶的金鑰驗證會通過。嵌入的金鑰
   只能告訴你檔案在內部是一致的。只有從
   其他地方取得的金鑰，才能告訴你是誰簽發了它。
3. 修改 `signature`以外任何欄位的單一字元，然後
   將此檔案與 `02_tampered_receipt.json`重新比較，便能具體了解
   位元組層級的運作機制。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->