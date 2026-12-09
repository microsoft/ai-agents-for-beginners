[觀看課堂影片：以密碼學收據保護 AI 代理](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課堂影片和縮圖將由 Microsoft 內容團隊在合併後加入，遵循第 14 / 15 課的模式。)_

# 以密碼學收據保護 AI 代理

## 簡介

本課將涵蓋：

- AI 代理的稽核軌跡為何對合規、偵錯和信任至關重要。
- 甚麼是密碼學收據，以及它與未簽署的日誌記錄有何不同。
- 如何使用純 Python 為代理的工具呼叫產生已簽署收據。
- 如何離線驗證收據並偵測篡改。
- 如何將收據串成鏈，使移除或重新排序任何一張收據都會破壞鏈。
- 收據能證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將懂得：

- 識別促使人們為代理行動建立密碼學來源證明的各種失效模式。
- 對規範化的 JSON 負載產生 Ed25519 簽署的收據。
- 僅使用簽署者的公開金鑰獨立驗證收據。
- 對修改後的收據重新執行驗證，以偵測篡改。
- 建立以雜湊串連的收據序列，並解釋該鏈的重要性。
- 區分收據能證明的事項 (歸屬、完整性、順序) 與不能證明的事項 (行動的正確性、政策的合理性).

## 問題：代理的稽核軌跡

假設你已為 Contoso Travel 部署了一個 AI 代理。該代理讀取客戶要求，呼叫航班 API 查詢選項，並代表客戶預訂座位。上季度，代理處理了 50,000 宗預訂。

今天，一名稽核員到訪，提出一個簡單問題：「讓我看看你的代理做了甚麼。」

你交出日誌檔案。稽核員看過後，提出一個更難的問題：「我怎樣知道這些日誌沒有被修改過？」

這就是稽核軌跡的問題。目前大多數代理部署依賴：

- <strong>應用程式日誌</strong>: 由代理本身寫入，任何有檔案系統存取權的人都可以編輯。
- <strong>雲端日誌服務</strong>: 在平台層面可顯示篡改痕跡，但前提是稽核員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適合記錄資料庫變更，卻不適合記錄任意工具呼叫。

這些方法都無法在不要求稽核員信任某方的情況下回答其問題 (你、你的雲端供應商或資料庫供應商)。在內部使用時，這種信任通常可以接受。對於受規管的工作負載 (金融、醫療保健或任何受 EU AI Act 規管的事務)，則不能接受。

密碼學收據透過提供可獨立
驗證的已簽署聲明，縮小了這個問題的範圍。稽核員仍須有帶外依據，才能信任簽署金鑰及
產生該聲明的元件。內嵌金鑰只能證明自洽性，
不能證明簽發者身分或執行控制的位置。

## 甚麼是密碼學收據？

收據是一個記錄代理所做事項的 JSON 物件，並附有數碼簽署。

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

最簡單的收據如下：

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

以下三項特性使其發揮作用：

1. <strong>簽署</strong>. 收據由代理的閘道使用 Ed25519 私密金鑰簽署。任何持有對應公開金鑰的人都可以離線驗證簽署。依賴該收據的各方必須釘選該金鑰，或從收據以外的可信任登記冊取得該金鑰。篡改任何已簽署欄位都會令簽署失效。

2. <strong>規範化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 序列化 (JCS，RFC 8785)。這確保兩個實作對相同邏輯收據產生的輸出在位元組層面完全相同。若沒有規範化，不同的 JSON 序列化程式會為相同內容產生不同簽署。

3. <strong>雜湊串鏈</strong>. 其中 `previous_receipt_hash` 欄位將每張收據連接至前一張。移除收據或重新排序會破壞所呈現的序列。要偵測截斷或由簽署者控制的重寫，還需要釘選目前的鏈首、取得經獨立見證的檢查點，或使用經驗證的封閉集合承諾。

這些特性合起來提供三項保證：

- <strong>歸屬於金鑰</strong>: 此金鑰簽署了此內容。要確定組織或個人身分，則需要可信任的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後沒有變更。
- <strong>已驗證序列內的順序</strong>: 此收據連接至該前一張收據。

## 使用 Python 產生收據

你不需要特別的函式庫來產生收據。所需的密碼學基本功能普遍可用，邏輯也只需數十行 Python 程式碼。

以下檔案中的實作練習： `code_samples/18-signed-receipts.ipynb` 會逐步介紹完整流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 記錄最近一次乾淨執行時的確切 notebook 雜湊、Python 環境、儲存格數量和檢查結果，而不會更改課堂已儲存的輸出。以下是摘要版本：

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

這就是整個簽署流程。notebook 中的練習會逐步介紹各個步驟。

## 驗證收據及偵測篡改

驗證是反向操作：

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

此函式接收收據及簽發者的公開金鑰；如果簽署有效，則回傳 `True` ，否則回傳 `False` ，輸入格式有誤時亦然。不需要網絡呼叫或驗證服務：一旦持有簽發者的金鑰，驗證就完全在本機離線進行。但你仍需要該金鑰，而且必須從收據以外的來源取得。

為展示篡改偵測如何運作，notebook 會逐步示範：

1. 產生有效收據並確認驗證成功。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證並觀察其失敗。
4. 再次篡改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰內嵌在收據中。

第 4 步值得細想。該收據在內部是自洽的：其簽署對其內容及所攜帶的金鑰而言都是真實的，因此使用內嵌金鑰驗證時會通過。只有使用簽發者的真正金鑰檢查時才會失敗。第 2 和第 3 步可揪出沒有重新簽署的攻擊者；第 4 步則可揪出有重新簽署的攻擊者。

這實際展示了收據如何顯示篡改痕跡：只要使用並非由攻擊者提供的金鑰驗證，對已簽署欄位的任何更改都會令簽署失效。其中 `signature` 物件不在已簽署的位元組範圍內，因此用於驗證的金鑰必須從收據以外的來源取得。

## 為多步驟代理串連收據

單張已簽署收據保護一項行動；收據鏈則保護一個序列。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每張收據都記錄前一張收據的雜湊。若要在不被察覺的情況下移除收據 2，攻擊者必須：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (會令收據 3 的簽署失效)；或
- 為修改後的收據 3 偽造新簽署 (需要代理的私密金鑰).

如果私密金鑰存放在硬件金鑰保管庫，而驗證者使用獨立取得的簽發者公開金鑰檢查每張收據 (例如已發佈的 JWK Set 或釘選的設定值)，這兩種攻擊都無法在不被偵測的情況下成功。只在每張收據內發佈金鑰並不足夠：攻擊者可以用自己的金鑰重新簽署，並改為內嵌該金鑰；這就是測試案例 `04_resigned_receipt.json`.

notebook 會逐步示範：

1. 建立包含三張收據的鏈。
2. 驗證每張收據的 `previous_receipt_hash` 是否符合前一張收據的實際雜湊。
3. 篡改中間的一張收據，並觀察收據鏈恰好在該處斷裂。

這樣產生的稽核軌跡，可供外部稽核員使用其
自行釘選的簽發者金鑰及鏈檢查點驗證，而無須信任你可變更的日誌儲存庫。

## 收據能證明甚麼 (以及不能證明甚麼)

這是本課最重要的一節。收據功能強大，但其能力有界限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定負載。
2. <strong>完整性</strong>: 負載自簽署後沒有變更。
3. <strong>所呈現及已驗證序列內的順序</strong>: 此收據連接至該前一張收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理的行動是否正確。錯誤答案與正確答案一樣，都可以被順利簽發收據。
2. <strong>政策合規</strong>: 在 `policy_id` 中引用的政策是否實際經過評估，或該政策若經檢查是否會允許此行動。收據記錄的是所聲稱的內容，而非實際強制執行的內容。
3. <strong>金鑰以外的身分</strong>: 收據表示「此金鑰簽署了此內容」，而不是「某人授權了此事」。將金鑰與個人或組織關聯起來，需要獨立的身分基礎設施 (例如目錄、公開金鑰登記冊等).
4. <strong>輸入的真實性</strong>: 如果代理收到經操控的提示並據此行動，收據會如實記錄該行動。收據處於輸入驗證的下游，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後收據記錄其簽發者聲稱發生的事。要證明已獲准執行或核對外部效果，需要來自實際執行者或供應商邊界的證據。
6. <strong>完整覆蓋性</strong>: 缺少收據可能表示行動被封鎖、被遺漏、收據遺失，或未有設置記錄機制。只有在經驗證的封閉集合內，缺失才可成為證據。
7. <strong>可信任時間</strong>: 已簽署的時間戳只能證明簽署者提供了該值，不能證明該值正確。可信任時間需要獨立的時間權威機構或經見證的檢查點。

**收據內的金鑰不是你用來驗證的金鑰.** 這是第 3 點的推論，也是這個區別必須改變你的程式碼、而不只是改變你的理解的地方。以上範例中的 `public_key` 是為了讓範例自成一體。驗證者絕不能信任它。任何人都可以取得收據、修改內容、用自己產生的金鑰簽署，再內嵌該金鑰；結果用其自身金鑰驗證時會完全通過。這就是測試案例 `04_resigned_receipt.json` ，位於 `sample_receipts/`，這亦是為何以上的 `verify_receipt` 以金鑰作為參數，而不是從收據讀取金鑰。應獨立取得簽發者的金鑰，例如從下方正式環境檢查清單中的 JWK Set 或其他預先釘選的信任錨點取得，並用它進行驗證。使用與簽署一同送達的金鑰檢查簽署，只能證明該封裝自洽。

這個界限之所以重要，有兩個原因：

- 它說明收據的用途：令代理行為可供稽核，並可顯示篡改痕跡，即使跨越組織界限亦然。
- 它說明你仍需要哪些額外層次：輸入驗證 (第 6 課)、政策執行 (下文簡述)及身分基礎設施 (不在本課範圍內).

一個常見錯誤是以為「我們有收據」就代表「我們有治理」。事實並非如此。收據是基礎；治理是你在其上建立的系統。

## 將審批者的簽署綁定至確切行動

上述第 3 點值得獨立成節：行動收據表示「此金鑰簽署了此內容」，絕不表示「某人授權了此事」。對於高風險行動 (退款、刪除、電匯)，獨立的審批者簽署可以綁定確切行動。將該金鑰與個人關聯，以及檢查該人是否在場，仍是獨立的責任。

後續 notebook `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據， `human.approval.v1`，其封裝形式與本課收據相同 (以 Ed25519 對其規範 JCS 位元組簽署的具型別負載，其中 `signature` 物件位於已簽署位元組範圍之外)。審批者金鑰簽署 <strong>完整的規範化行動及其摘要</strong>; 代理金鑰則簽署一項聲明，當中包含 <strong>相同的行動摘要</strong> 及 `parent_approval_ref`，即該審批的 `receipt_hash` ，與你在上面建立的鏈中 `previous_receipt_hash` 所用的慣例相同。一個 `verify_chain` 會在 <strong>各自獨立的釘選金鑰登記冊</strong> (審批者金鑰與代理金鑰)下逐一檢查兩個產物，因此程式碼路徑共用，但權限來源絕不共用。

審慎地說，這樣做帶來的特性是： *已釘選的審批者金鑰簽署了這個確切
行動，而代理金鑰其後簽署了一項包含相同行動摘要的聲明.*
這是有用的證據，但本身不能證明行動已執行。要
控制執行，還必須在實際執行者邊界預留並一次性消耗該確切審批；
供應商的未知結果必須維持為未知，
而不能盲目重試。notebook 的拒絕測試案例會測試收據鏈層：

- 篡改、混淆代理人、任一方的偽造金鑰及格式錯誤的輸入；
- <strong>權限已過時</strong>: 即使簽署仍可通過驗證，仍會因政策版本變更、審批者金鑰已從釘選登記冊輪替移除，或審批在指定驗證時間之前已過期而被拒絕；
- <strong>摘要替換</strong>: 一張有效簽署的行動收據，指向一項 <em>真實的</em> 審批，但該審批綁定的是 <em>不同的</em> 規範化行動。

每種失敗都會以不同原因拒絕，因此稽核員閱讀拒絕結果時，可以分辨是權限已過時，還是所聲稱的行動已改變。驗證是唯讀且可重複的：它不會消耗審批，也不會呼叫供應商。獨立的執行者需要持久、原子化的重播保護，以及明確的成功、失敗和不確定結果。人手審批收據是本課為教學而定義的組合，並非由以下項目定義的收據類型： `draft-farley-acta-signed-receipts`.

## 正式環境參考資料

本課的 Python 程式碼刻意保持精簡，讓你可以閱讀每一行，準確理解當中發生的事。在正式環境中，你有兩個選擇：

1. **直接基於密碼學原語構建.** 你在上面看到的 50 行程式碼已足以應付很多用途。PyNaCl (Ed25519) 及 `jcs` 套件 (標準化 JSON) 都是維護良好且經過審核的程式庫。

2. **使用適用於正式環境的收據程式庫.** 多個開源專案以相同模式實作，並提供額外功能 (金鑰輪換、批次驗證、JWK Set 發佈、與政策引擎整合):
   - 簽署流程採用一份獨立 IETF Internet-Draft 中的 JCS 及簽名範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本課用於教學的扁平式收據與該草案的 `{payload, signature}` 封套不同，並非聲稱符合該草案的實作。草案亦發佈了一套共用的一致性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 供以其線上傳輸格式為目標的實作使用。
   - Microsoft Agent Governance Toolkit 將收據與基於 Cedar 的政策決策結合；端到端範例請參閱該儲存庫中的 Tutorial 33。
   - 以下 `protect-mcp` (npm) 及 `@veritasacta/verify` (npm) 套件提供基於 Node 的收據簽署及離線驗證實作，旨在為任何 MCP 伺服器加上防篡改稽核軌跡。當中包括等待共同簽署的流程：暫停的動作會發出與該動作摘要綁定的批准收據 (桌面流程使用 WebAuthn 作為支援)，這與上方人手授權 notebook 中的批准收據模式相同。
   - 而 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 在 Python 中提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI，包括已發佈的交叉驗證測試向量，以及透過以下途徑貢獻的合規對照表： [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的批准收據、固定信任的 WebAuthn 或法定人數授權、在執行器邊界的一次性消耗，以及明確處理結果不確定的途徑。其框架介接器將收據視為必要證據，而非外部效果已發生的證明。

自行構建還是使用程式庫的抉擇，就像自行編寫 JWT 程式庫還是使用經過測試的程式庫：兩者都合理；程式庫可節省時間並減少需要審核的範圍，而從頭構建則迫使你理解每個原語。本課教授從頭構建的方法，讓你無論選擇哪條路都有基礎。

## 知識測驗

進行練習之前，先測試一下你的理解。

**1. 一張收據由代理程式的 Ed25519 私鑰簽署。稽核人員只有公鑰，能否離線驗證該收據?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公鑰和已簽署的位元組。
稽核人員仍須獨立於收據取得並固定信任已接受的公鑰。
建立該信任設定後，便毋須進行網絡呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱該收據受更寬鬆的政策管轄。簽名是針對原始載荷產生的。驗證時會發生甚麼事?**

<details>
<summary>答案</summary>

驗證會失敗。簽名是根據原始載荷的標準化位元組計算的；修改任何載荷欄位都會改變這些位元組，令簽名失效。攻擊者需要私鑰才能產生新的有效簽名，但他們並沒有私鑰。
</details>

**3. 為何收據包含 `tool_args_hash` 及 `result_hash` 而非原始參數和結果?**

<details>
<summary>答案</summary>

有兩個原因。首先，收據可能需要在洩露原始內容會造成問題的環境中封存或傳送 (個人識別資料、商業資料) 。雜湊可令收據保持精簡並保護內容私隱；稽核人員會驗證雜湊是否與另行儲存的實際內容副本相符。其次，雜湊的大小固定；無論輸入和輸出有多大，包含雜湊的收據大小都有上限。
</details>

**4. `previous_receipt_hash` 欄位將每張收據連結至前一張。若攻擊者悄悄刪除鏈中間的一張收據，甚麼會失效?**

<details>
<summary>答案</summary>

被刪除收據之後的每張收據。它們的 `previous_receipt_hash` 欄位將不再與實際鏈相符 (因為它們引用的收據已不存在，或鏈現在指向另一個前置收據)。為掩蓋刪除，攻擊者必須重新簽署之後的每張收據，而這需要簽發者的私鑰。用任何其他金鑰重新簽署，對照簽發者的金鑰檢查時都會失敗。
</details>

**5. 一張收據順利通過驗證。這是否證明代理程式的動作正確、合理或符合政策?**

<details>
<summary>答案</summary>

不是。在固定信任的金鑰和鏈脈絡下，有效收據可證明簽名的歸屬、
內容完整性，以及與所呈示前置收據的連結。它不能證明
動作正確或已執行、政策曾被評估、時間戳
可信，或記錄集完整。這是本課最重要的界限。
</details>

## 練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**: 簽署你的第一張收據並驗證。
2. **第 2 部分**: 篡改收據並觀察驗證失敗。
3. **第 3 部分**: 建立由三張收據組成的鏈，並驗證鏈的完整性。
4. **第 4 部分**: 將此模式應用於使用 Microsoft Agent Framework 建立的代理程式：為工具呼叫加上收據簽署，然後獨立驗證收據。

**進階挑戰 1:** 為收據結構加入一個自行選擇的額外欄位 (例如用於追蹤的請求 ID)，更新標準化簽署邏輯以包含該欄位，並確認收據仍可順利通過驗證。然後在簽署後修改該欄位，確認驗證失敗。這會迫使你理解標準化編碼中的每個位元組如何影響簽名。

**進階挑戰 2:** 將你的兩張收據合併後進行 SHA-256 雜湊 (按確定的次序串接其標準化位元組) ，並在簽署第三張收據前，將所得摘要嵌入其中作為新欄位。驗證三張收據仍可順利通過驗證。你剛剛建立了一個單步包含證明：持有第三張收據的人可以證明前兩張在第三張簽署時已存在，而毋須披露其內容。這是選擇性披露收據大規模使用的模式 (Merkle 承諾、RFC 6962).

## 總結

密碼學收據為 AI 代理程式提供以下特性的稽核軌跡：

- <strong>在固定信任下可獨立驗證</strong>: 持有已接受公鑰和已簽署位元組的一方，可在毋須依賴服務的情況下進行驗證。
- <strong>可察覺篡改</strong>: 任何修改都會令簽名失效。
- <strong>可攜帶</strong>: 收據是一個小型 JSON 檔案；可在任何地方封存、傳送及驗證。
- <strong>符合標準</strong>: 建基於 Ed25519 (RFC 8032)、JCS (RFC 8785)及 SHA-256，這些都是廣泛使用的原語。

它們不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身分基礎設施。它們是
這些層面的基礎。在受監管或跨機構的工作流程中，收據令特定
簽發者的陳述可依據稽核人員自己的信任設定獨立核查。

最重要的是：收據證明特定金鑰簽署了特定
內容。所附的時間戳只是簽署者的聲明，除非另有時間認證。
收據並不能證明其內容屬實、動作已執行，或
記錄集完整。請牢記這些區別。

## 正式環境檢查清單

當你準備從本課進階至在真實環境中部署使用收據簽署的代理程式時：

- [ ] **將簽署金鑰移離開發者的手提電腦.** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用來簽署收據的私鑰絕不可存放於原始碼管理系統，亦不可在應用程式機器上以明文存放。
- [ ] **建立驗證者的金鑰信任.** 透過 JWK Set 或登記冊發佈金鑰，然後由依賴方在個別收據以外固定信任已接受的簽發者身分、金鑰集及輪換政策。單靠內嵌金鑰並非信任錨點。
- [ ] **在外部錨定收據鏈.** 定期將最新的鏈首雜湊寫入透明度日誌 (Sigstore Rekor、RFC 3161 時間戳認證機構或另一個內部系統) 讓外部一方可以確認「此鏈在該時間已存在」。
- [ ] **以不可變方式儲存收據.** 僅供附加寫入的 Blob 儲存 (使用不可變性政策的 Azure Storage、AWS S3 Object Lock) 可防止內部人員在儲存層改寫歷史記錄。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請規劃收據數量增長 (每張收據約 ~500 位元組；每日進行 10K 次呼叫的代理程式每年產生約 ~1.8 GB).
- [ ] **記錄收據不涵蓋的範圍.** 收據可證明歸屬、完整性和次序。你的操作手冊應明確列出其他與收據配合的控制措施 (輸入驗證、政策強制執行、速率限制、身分基礎設施) 以構成你的管治措施。

### 對保障 AI 代理程式安全還有其他問題？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 與其他學習者交流、參加答疑時段，並獲解答有關 AI 代理程式的問題。

## 本課以外

本課涵蓋單張收據的簽署及雜湊鏈序列。隨着管治措施逐漸成熟，你可能會遇到由相同原語組合而成的數種進階模式：

- **選擇性披露.** 當收據欄位各自獨立作出承諾時 (RFC 6962 風格的 Merkle 樹)，你可以向特定稽核人員披露特定欄位，並在不暴露其餘欄位的情況下證明它們未被更改。當同一張收據須同時滿足全面稽核 (要求完整性) 及 GDPR 等資料最小化法規時尤其有用 (要求稽核人員只看到必要的最少資料).
- **收據撤銷.** 若簽署金鑰洩露，你需要一種方法，將自某個時間點起由該金鑰簽署的所有收據標記為不可信。標準模式包括使用短期有效的簽署金鑰並發佈撤銷清單，或使用載有撤銷記錄的透明度日誌。
- **雙方 / 分拆簽名收據.** 某些實作將已簽署載荷分成執行前 (`authorization_*`) 及執行後 (`result_*`) 兩部分，並分別簽署。當授權決定與觀察到的結果由不同參與者或在不同時間產生時，這種方式很有用。它可在本課教授的收據格式上額外組合使用。
- **載荷組合.** 收據會封存你放入以下欄位的任何位元組： `result_hash`。實際載荷通常比單一工具呼叫結果更豐富：決策前的推理 (模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、關卡結果) 都可放入載荷，由單一收據封存。這可保持收據格式精簡，同時讓載荷結構按不同領域演進。
- **跨實作一致性.** 相同收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 可根據共用測試向量進行交叉驗證。如果你自行構建實作，對照已發佈的測試向量驗證，可確認線上傳輸格式的相容性。
- **後量子遷移.** Ed25519 目前廣泛使用，但不能抵禦量子攻擊。單憑 `alg` 標籤並不代表完成遷移：設定規範必須定義 ML-DSA 金鑰編碼、標準化的已簽署位元組、驗證、依賴方政策、降級攻擊防護及過渡語義。在聲稱相容之前，應根據共用測試向量規劃及測試雙簽名過渡。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽署演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：證書透明度</a> (選擇性披露收據所使用的 Merkle 樹構造)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，Tutorial 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作一致性測試向量</a> 適用於本課使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->