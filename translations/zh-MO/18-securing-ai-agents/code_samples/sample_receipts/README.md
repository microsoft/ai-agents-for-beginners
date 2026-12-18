# 收據範例檔案

四個預先生成的收據檔案，可供檢查而無須執行筆記本。

| 檔案 | 內容 |
|---|---|
| `01_valid_receipt.json` | 一張有效的已簽署收據，用於 `lookup_flights` 工具呼叫。驗證結果為 True。 |
| `02_tampered_receipt.json` | 同一張收據，其中一個欄位在簽署後被修改。驗證結果為 False。 |
| `03_chain_three_receipts.json` | 由三張有效收據組成的鏈 (搜尋、保留、預訂) 並以 `previous_receipt_hash` 連結至前一張收據。 |
| `04_resigned_receipt.json` | 同一張遭竄改的收據，之後由攻擊者重新簽署，並嵌入攻擊者自己的公鑰。使用收據內的金鑰驗證會成功；使用發行者的金鑰驗證則會失敗。 |

這些測試資料會直接使用 Ed25519 簽署酬載的標準 JCS 位元組。
SHA-256 仍用於內容摘要和收據鏈連結，而不會用作
簽署前額外進行的雜湊處理。

## 驗證範例

在 `18-signed-receipts.ipynb`中，先執行 Setup 及第 1 至 3 節。
第 3 節會定義 `verify_chain`；單靠第 1 節和第 2 節並不足夠。
然後在新儲存格中執行以下程式碼，並將筆記本的工作目錄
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

在儲存庫根目錄安裝課程所需的相依項目，然後執行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

這些測試會執行筆記本中的 Python 範例，以及上方 README 中的完整程式碼區塊。
測試亦會檢查驗證器是否拒絕遭竄改的收據和未固定的金鑰。測試會略過筆記本的
設定 `%pip` 儲存格，因為相依項目會另外安裝。測試不會更改筆記本或測試資料。
測試不會更改筆記本或測試資料。

## 這些檔案的生成方式

這些測試資料使用與筆記本相同的程式碼路徑，並採用一組固定的簽署金鑰和固定時間戳記，以確保位元組可重現。重新生成的方法：
重新生成的方法：

```bash
python3 generate_fixtures.py
```

(指令碼位於本目錄的 `generate_fixtures.py` 。)

`../test_signed_receipts.py` 會自動檢查上述所有項目：執行
筆記本的程式碼，使用筆記本的
`verify_receipt` 和 `verify_chain`驗證這四個測試資料，並確認重新生成的
測試資料具有完全相同的位元組。在 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 檢查原始 JSON 能讓學生學到甚麼

閱讀原始收據格式，有助建立筆記本中的儲存格未必能提供的直觀理解。
略讀 JSON 的學生往往會留意到：

1. 簽章是一串不透明的 base64url 字串，但其他欄位全都是可讀的純文字
   JSON。簽章不會加密內容，而是證明內容的真確性。
2. 該 `public_key` 嵌入收據中，令檔案
   可獨立使用，但審核人員驗證時並不會以它作為依據。比較
   `02_tampered_receipt.json` 與 `04_resigned_receipt.json`：兩者都在簽署後被
   修改，但第二個收據使用攻擊者自己的金鑰重新簽署，
   因此可使用收據所帶的金鑰通過驗證。內嵌金鑰
   只能證明檔案內部一致。只有從其他地方取得的金鑰，才能告訴你
   是誰簽發了它。
3. 修改任何 `signature`以外的欄位中的單一字元，然後
   重新比較此檔案與 `02_tampered_receipt.json`，便能讓
   位元組層級的運作方式變得具體易明。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->