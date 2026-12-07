# 樣本收據測試資料

四個預先生成的收據檔案，無須執行 notebook 即可檢視。

| 檔案 | 說明 |
|---|---|
| `01_valid_receipt.json` | 一份有效簽署的收據，適用於一個 `lookup_flights` 工具呼叫。驗證結果為 True。 |
| `02_tampered_receipt.json` | 同一份收據，其中一個欄位在簽署後遭修改。驗證結果為 False。 |
| `03_chain_three_receipts.json` | 由三份有效收據組成的鏈 (search, hold, book) ，並且 `previous_receipt_hash` 每份都連結至前一份。 |
| `04_resigned_receipt.json` | 同一份收據遭篡改，然後由攻擊者重新簽署，並嵌入攻擊者自己的公開金鑰。使用其中的金鑰驗證會成功；使用發行者的金鑰驗證則會失敗。 |

這些 fixture 直接使用 Ed25519 簽署 payload 的 JCS 標準化位元組。
SHA-256 仍用於內容摘要及收據鏈連結，而不是作為
簽署前額外的預先雜湊步驟。

## 驗證範例

在 `18-signed-receipts.ipynb`中，先執行 Setup 和第 1 至 3 節。
第 3 節會定義 `verify_chain`；單獨執行第 1 和第 2 節並不足夠。
然後在新儲存格中執行以下程式碼區塊，並將 notebook 的工作目錄
設為 `18-securing-ai-agents/code_samples`。以下的 fixture 路徑是相對於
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

在儲存庫根目錄中，安裝課程所需依賴套件並執行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

這些測試會執行 notebook 的 Python 範例，以及上方 README 區塊中的原文。
它們亦會檢查驗證器是否會拒絕遭篡改的內容及未固定的金鑰。
測試會略過 notebook 的 `%pip` 設定儲存格，因為依賴套件
會另外安裝。測試不會更改 notebook 或 fixtures。

## 生成方式

這些 fixture 使用與 notebook 相同的程式碼路徑，並採用固定的簽署金鑰及固定的時間戳記，以確保位元組可重現。要重新生成：
這些 fixture 使用與 notebook 相同的程式碼路徑，並採用固定的簽署金鑰及固定的時間戳記，以確保位元組可重現。要重新生成：

```bash
python3 generate_fixtures.py
```

(腳本位於 `generate_fixtures.py` 此目錄中。)

`../test_signed_receipts.py` 會自動檢查以上所有項目：它會執行
notebook 的程式碼，並使用 notebook 的
`verify_receipt` 以及 `verify_chain`，並確認重新生成
fixtures 後會產生完全相同的位元組。從 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 學生檢視原始 JSON 可學到甚麼

閱讀原始收據格式，有助建立 notebook 中的儲存格未必能提供的直觀理解。
學生略讀 JSON 時，通常會留意到：

1. 簽章是一個不透明的 base64url 字串，但其他所有欄位都是可直接閱讀的純文字 JSON。
   簽章不會加密內容，而是證明內容未被篡改。
2. 欄位 `public_key` 嵌入收據中，因此令檔案
   內容完整，但審計人員不會以它作為驗證依據。比較
   `02_tampered_receipt.json` 與 `04_resigned_receipt.json`：兩者都曾在簽署後遭到
   修改，但第二份收據由攻擊者使用其
   自己的金鑰重新簽署，因此使用它攜帶的金鑰驗證時會通過。嵌入的金鑰
   只能告訴你檔案內部一致。只有從其他地方取得的金鑰，才能告訴你是誰簽發它。
   其他地方取得的金鑰，才能告訴你是誰簽發它。
3. 修改 `signature`欄位以外的任何欄位中的一個字元，然後
   再次將此檔案與 `02_tampered_receipt.json`比較，便能具體呈現
   位元組層級的機制。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->