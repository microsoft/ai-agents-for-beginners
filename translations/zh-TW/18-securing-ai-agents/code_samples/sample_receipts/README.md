# 收據範例檔

四個預先產生的收據檔案，可供檢視，無需執行筆記本。

| 檔案 | 內容 |
|---|---|
| `01_valid_receipt.json` | 一筆有效簽署收據，適用於一次 `lookup_flights` 工具呼叫。驗證結果為 True。 |
| `02_tampered_receipt.json` | 同一筆收據在簽署後修改了一個欄位。驗證結果為 False。 |
| `03_chain_three_receipts.json` | 由三筆有效收據組成的鏈 (搜尋、保留、預訂) ，並 `previous_receipt_hash` 將每筆收據連結至前一筆。 |
| `04_resigned_receipt.json` | 同一筆收據遭竄改後，再由攻擊者重新簽署，並嵌入攻擊者自己的公開金鑰。使用其中的金鑰驗證會成功；使用簽發者的金鑰驗證則會失敗。 |

這些範例檔直接使用 Ed25519 簽署負載的標準 JCS 位元組。
SHA-256 仍用於內容摘要和收據鏈結，而不會作為
簽署前額外的預先雜湊。

## 驗證範例

在 `18-signed-receipts.ipynb`中，請先執行 Setup 與第 1 至 3 節。
第 3 節會定義 `verify_chain`；只執行第 1 和第 2 節還不夠。
接著在新的儲存格中執行以下程式區塊，並將筆記本的工作目錄
設為 `18-securing-ai-agents/code_samples`。下方的範例檔路徑皆為相對路徑
，相對於該目錄。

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

在儲存庫根目錄中安裝課程相依套件，然後執行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

這些測試會執行筆記本中的 Python 範例，以及上方 README 中的完整程式碼區塊。
它們也會檢查驗證器是否會拒絕遭竄改的收據和未釘選的金鑰。測試會略過筆記本的
setup 儲存格，因為相依套件 `%pip` 會另外安裝。測試不會變更筆記本或範例檔。
測試不會變更筆記本或範例檔。

## 這些範例檔的產生方式

這些範例檔使用與筆記本相同的程式碼路徑，並採用一組固定的簽署金鑰和固定時間戳記，以確保位元組可重現。若要重新產生：
在這個目錄中執行：

```bash
python3 generate_fixtures.py
```

(指令碼位於 `generate_fixtures.py` 此目錄中。)

`../test_signed_receipts.py` 會自動檢查以上所有項目：它會執行
筆記本中的程式碼，使用筆記本的
`verify_receipt` 與 `verify_chain`，驗證這四個範例檔，並確認重新產生的範例檔具有完全相同的位元組。請從
以下位置執行 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 從原始 JSON 可以讓學生學到什麼

閱讀原始收據格式，有助於建立筆記本中的儲存格未必能提供的直覺。快速瀏覽 JSON 的學生通常會注意到：
快速瀏覽 JSON 的學生通常會注意到：

1. 簽章是看不出內容的 base64url 字串，但其他欄位都是可讀的純文字 JSON。簽章不會加密內容，而是為內容背書。
   簽章不會加密內容，而是為內容背書。
2. 公開金鑰 `public_key` 嵌入收據中，因此檔案
   本身完整，但稽核人員驗證時不會以此金鑰為準。請比較
   `02_tampered_receipt.json` 與 `04_resigned_receipt.json`：兩者都在簽署後遭到
   修改，但第二筆收據由攻擊者使用自己的金鑰重新簽署，
   因此使用它所附帶的金鑰驗證時會成功。嵌入的金鑰
   表示檔案內部一致。只有從
   其他地方取得的金鑰，才能告訴你是誰簽發了它。
3. 修改任何不屬於 `signature`的欄位中的單一字元，然後
   將此檔案與 `02_tampered_receipt.json`再次比較，就能讓
   位元組層級的機制具體呈現出來。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->