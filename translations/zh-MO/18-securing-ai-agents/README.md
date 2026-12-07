[觀看課程影片：以加密收據保護 AI 代理](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片及縮圖將由 Microsoft 內容團隊在合併後加入，依照第 14 / 15 課的模式。)_

# 以加密收據保護 AI 代理

## 簡介

本課將涵蓋：

- 為何 AI 代理的稽核軌跡對合規、除錯及信任至關重要。
- 甚麼是加密收據，以及它與未簽署的日誌記錄有何不同。
- 如何使用純 Python 為代理的工具呼叫產生已簽署的收據。
- 如何離線驗證收據及偵測篡改。
- 如何將收據串連，使移除或重新排序任何一張收據都會破壞鏈。
- 收據能證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將懂得如何：

- 識別促使人們為代理操作建立加密來源證明的各種失效情況。
- 為經標準化的 JSON 負載產生以 Ed25519 簽署的收據。
- 僅使用簽署者的公鑰獨立驗證收據。
- 對修改過的收據重新執行驗證，偵測篡改。
- 建立以雜湊串連的收據序列，並解釋收據鏈的重要性。
- 辨識收據能夠證明的事項 (歸屬、完整性、順序) 與不能證明的事項之間的界線 (操作的正確性、政策的合理性).

## 問題：代理的稽核軌跡

假設你為 Contoso Travel 部署了一個 AI 代理。該代理讀取客戶請求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上個季度，代理處理了 50,000 宗預訂。

今天，一位稽核人員到訪，提出一個簡單的問題：「讓我看看你的代理做了甚麼。」

你交出日誌檔案。稽核人員看過後，提出更難回答的問題：「我怎樣知道這些日誌沒有被修改過？」

這就是稽核軌跡問題。目前大多數代理部署都依賴：

- <strong>應用程式日誌</strong>: 由代理本身寫入，任何能存取檔案系統的人都可以修改。
- <strong>雲端日誌服務</strong>: 在平台層面可顯示篡改痕跡，但前提是稽核人員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適合記錄資料庫變更，卻不適合記錄任意工具呼叫。

這些方法都無法在不要求稽核人員信任某一方 (你、你的雲端供應商或資料庫供應商)的情況下回答其問題。內部使用時，這種信任通常可以接受；但對受監管的工作負載 (金融、醫療保健，以及任何受 EU AI Act 規管的工作負載)而言，則不能接受。

加密收據透過令已簽署的聲明可被獨立驗證，
縮小了這個問題的範圍。稽核人員仍須有來自收據以外的理由，才能信任簽署金鑰
及產生該聲明的元件。內嵌金鑰只能證明資料本身一致，
不能證明簽發者身分或管控措施的部署位置。

## 甚麼是加密收據？

收據是一個記錄代理所作操作的 JSON 物件，並以數碼簽名簽署。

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

最基本的收據如下：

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

以下三項特性發揮了關鍵作用：

1. <strong>簽名</strong>. 收據由代理的閘道使用 Ed25519 私鑰簽署。任何持有對應公鑰的人都可以離線驗證簽名。依賴該簽名的一方必須固定信任該金鑰，或從收據以外的可信註冊表取得。篡改任何已簽署欄位都會令簽名失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 進行序列化 (JCS，RFC 8785)。這可確保兩個實作在產生邏輯上相同的收據時，輸出完全相同的位元組。若沒有標準化，不同的 JSON 序列化器可能會為相同內容產生不同的簽名。

3. <strong>雜湊串連</strong>. 其中的 `previous_receipt_hash` 欄位將每張收據連接至前一張。移除或重新排序收據會破壞所呈現的序列。要偵測截斷或由簽署者控制的重寫，還需要固定信任的目前鏈首、由獨立第三方見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保證：

- <strong>金鑰歸屬</strong>: 此金鑰簽署了此內容。要確定組織或個人身分，則需要可信的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後並未改變。
- <strong>已驗證序列內的順序</strong>: 此收據連接至該前一張收據。

## 使用 Python 產生收據

產生收據不需要特殊函式庫。加密原語廣泛可用，而相關邏輯只需數十行 Python 程式碼。

位於 `code_samples/18-signed-receipts.ipynb` 的實作練習會逐步介紹完整流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 記錄了最近一次乾淨執行的確切 notebook 雜湊值、Python 環境、儲存格數量及檢查結果，而不會更改課程已儲存的輸出。以下是簡要版本：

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

以上就是完整的簽署流程。notebook 中的練習會逐步介紹每個步驟。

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

此函式接收收據及簽發者的公鑰；若簽名有效，便傳回 `True` ，否則傳回 `False` ，包括輸入格式不正確的情況。無需網絡呼叫，也無需驗證服務：只要持有簽發者的金鑰，便可完全在本機離線驗證。但仍須從收據本身以外的來源取得該金鑰。

為了展示篡改偵測的實際運作，notebook 會逐步示範：

1. 產生有效收據並確認驗證成功。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證並觀察其失敗。
4. 再次篡改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

第 4 步值得仔細思考。該收據內部一致：就其內容及所附金鑰而言，簽名是真實的，因此使用收據內的金鑰驗證時會通過。只有使用簽發者真正的金鑰檢查時才會失敗。第 2 和第 3 步能捉到沒有重新簽署的攻擊者；第 4 步則能捉到重新簽署的攻擊者。

這實際展示了收據可顯示篡改痕跡：只要使用不是由攻擊者提供的金鑰驗證，對任何已簽署欄位的修改都會令簽名失效。 `signature` 物件本身不在已簽署的位元組之內，因此驗證所用的金鑰必須來自收據以外的來源。

## 為多步驟代理串連收據

單張已簽署收據保護一項操作；收據鏈則保護一連串操作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每張收據都會記錄前一張收據的雜湊值。要在不留痕跡的情況下移除收據 2，攻擊者必須採取以下其中一種方式：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (會令收據 3 的簽名失效)，或
- 為修改過的收據 3 偽造新簽名 (需要代理的私鑰).

如果私鑰存放於硬件金鑰保管庫，而驗證者使用獨立取得的簽發者公鑰 (已公開的 JWK Set 或固定信任的設定值)檢查每張收據，這兩種攻擊都無法在不被偵測的情況下成功。僅在每張收據內公開金鑰並不足夠：攻擊者可以用自己的金鑰重新簽署並嵌入該金鑰，這就是測試案例 `04_resigned_receipt.json`.

notebook 會逐步示範：

1. 建立由三張收據組成的鏈。
2. 驗證每張收據的 `previous_receipt_hash` 與前一張收據的實際雜湊值相符。
3. 篡改中間的一張收據，並觀察收據鏈恰好在該處中斷。

這就是產生稽核軌跡的方法，讓外部稽核人員可以使用其
自行固定信任的簽發者金鑰及收據鏈檢查點進行驗證，而毋須信任可被修改的日誌儲存庫。

## 收據能證明甚麼 (以及不能證明甚麼)

這是本課最重要的部分。收據功能強大，但其能力有所限制。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定負載。
2. <strong>完整性</strong>: 負載自簽署後並未改變。
3. <strong>所呈現且已驗證序列內的順序</strong>: 此收據連接至該前一張收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理所作的操作是否正確。錯誤答案和正確答案一樣，都可以順利簽署收據。
2. <strong>政策合規性</strong>: 不能證明 `policy_id` 所引用的政策已經實際評估，也不能證明若進行檢查，該政策會允許此操作。收據記錄的是聲稱的內容，而非實際執行的管控。
3. <strong>金鑰以外的身分</strong>: 收據表明「此金鑰簽署了此內容」，並不表示「某人授權了此操作」。將金鑰與個人或組織連結，需要獨立的身分基礎設施 (例如目錄或公鑰註冊表).
4. <strong>輸入的真實性</strong>: 如果代理收到被操縱的提示並據此操作，收據仍會如實記錄該操作。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後的收據記錄的是簽發者聲稱發生的事。要證明操作獲准執行或核對外部效果，需要來自實際執行者或供應商邊界的證據。
6. <strong>完整覆蓋</strong>: 缺少收據可能表示操作被阻擋、記錄被省略或遺失，或未設置記錄機制。只有在經驗證的封閉集合內，缺失才能成為證據。
7. <strong>可信時間</strong>: 已簽署的時間戳只證明簽署者使用了該值，並不證明該值正確。可信時間需要獨立的時間權威機構或經見證的檢查點。

**收據內的金鑰不是用來驗證的金鑰.** 這是第 3 點的延伸，也是這個區別必須改變程式碼而不只是改變理解的地方。上述範例中的 `public_key` 是為了令範例自成一體而存在；驗證者絕不可信任它。任何人都可以取得收據、修改內容、用自己產生的金鑰簽署，再嵌入該金鑰；結果使用其自身金鑰驗證時會完全通過。這就是 `04_resigned_receipt.json` 中的測試案例 `sample_receipts/`，也是為何上面的 `verify_receipt` 將金鑰作為參數接收，而不是從收據中讀取。應獨立取得簽發者的金鑰，例如從下方生產環境檢查清單中的 JWK Set 或其他預先固定信任的錨點取得，並使用該金鑰驗證。用隨同收據一併送達的金鑰檢查簽名，只能證明該資料本身一致。

這條界線之所以重要，有兩個原因：

- 它說明收據的用途：令代理行為可供稽核，並能顯示篡改痕跡，即使跨越組織界線亦然。
- 它說明你仍需要哪些額外層次：輸入驗證 (第 6 課)、政策執行 (下文簡略介紹)及身分基礎設施 (不在本課範圍內).

一個常見錯誤是以為「我們有收據」就代表「我們已有治理」。事實並非如此。收據是基礎；治理則是建構在其上的體系。

## 將審批者的簽名綁定至確切操作

上述第 3 點值得獨立討論：操作收據只表示「此金鑰簽署了此內容」，絕不表示「某人授權了此操作」。對於高風險操作 (退款、刪除、電匯)，可使用獨立的審批者簽名綁定確切操作。將該金鑰與真人連結，以及檢查真人是否在場，仍是另行處理的責任。

後續 notebook `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據類型 `human.approval.v1`，其封套結構與本課的收據相同 (具類型的負載，以 Ed25519 對其標準化 JCS 位元組簽署，而 `signature` 物件位於已簽署的位元組之外)。審批者金鑰簽署 <strong>完整的標準化操作及其摘要</strong>; 代理金鑰則簽署一項聲明，當中包含 <strong>相同的操作摘要</strong> 及一個 `parent_approval_ref`，即審批的 `receipt_hash` ，其慣例與你在上面建立的收據鏈中的 `previous_receipt_hash` 相同。一個 `verify_chain` 會使用 <strong>分開固定信任的金鑰註冊表</strong> (審批者金鑰與代理金鑰)逐一檢查兩項憑證，因此程式碼路徑共用，但權限來源絕不共用。

謹慎表述，此做法提供的性質是： *固定信任的審批者金鑰簽署了這項確切的
操作，而代理金鑰其後簽署了一項帶有相同操作摘要的聲明.*
這是有用的證據，但本身並不能證明操作已執行。要
控制執行，還必須在實際執行者邊界預留該確切審批，並確保其只被使用一次；
供應商的未知結果必須維持為未知，
而不能盲目重試。notebook 的拒絕測試案例會測試收據鏈層：

- 篡改、混淆代理問題、任一方的偽造金鑰，以及格式不正確的輸入；
- <strong>權限已過時</strong>: 簽名雖然仍可通過驗證，卻因政策版本已變更、審批者金鑰已從固定信任的註冊表中移除，或審批在所提供的驗證時間之前已過期而被拒絕；
- <strong>摘要替換</strong>: 一張有效簽署的操作收據指向 <em>真實</em> 的審批，但該審批綁定的是 <em>另一項</em> 標準化操作。

每種失敗都會以不同原因拒絕，讓閱讀拒絕結果的稽核人員能分辨是權限已過時，還是聲稱的操作已改變。驗證是唯讀且可重複的：它不會使用掉審批，也不會呼叫供應商。獨立執行者需要持久且具原子性的重播防護，並明確區分成功、失敗及未確定的結果。人工審批收據是本課定義的教學性組合，並非由以下項目定義的收據類型： `draft-farley-acta-signed-receipts`.

## 生產環境參考資料

本課程中的 Python 程式碼刻意保持精簡，讓你可以閱讀每一行，並確切了解正在發生甚麼事。在生產環境中，你有兩個選擇：

1. **直接以密碼學原語為基礎建構。** 你在上文看到的 50 行程式碼已足以應付許多使用情境。PyNaCl (Ed25519) 和 `jcs` 套件（標準化 JSON）都是維護良好並經過審核的程式庫。

2. **使用適用於生產環境的收據程式庫。** 有多個開源專案以相同模式實作，並提供額外功能（金鑰輪換、批次驗證、JWK Set 發佈、與政策引擎整合）：
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 和簽署範圍慣例（[`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，修訂版 02）。本課程的扁平教學用收據與草案的 `{payload, signature}` 封裝格式不同，並不宣稱符合該草案。該草案為以其線上格式為目標的實作發佈了一套共用一致性測試套件（[agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)）。
   - Microsoft Agent Governance Toolkit 將收據與 Cedar 架構的政策決策組合使用；請參閱該儲存庫中的 Tutorial 33，了解端對端範例。
   - `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署及離線驗證實作，旨在為任何 MCP 伺服器加上具防篡改能力的稽核追蹤，包括暫停等待共同簽署的流程；在此流程中，暫停的動作會發出與動作摘要綁定的核准收據（桌面流程採用 WebAuthn），這與上文人類授權筆記本中的核准收據模式相同。
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI；其中包括已發佈的交叉驗證測試向量，以及透過 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) 貢獻的合規映射。
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確的結果未定處理路徑。其框架介面卡將收據視為必要證據，而非外部效果已發生的證明。

自行建構與使用程式庫之間的取捨，與自行編寫 JWT 程式庫和使用經測試程式庫之間的取捨相似：兩者都合理；程式庫能節省時間並縮小稽核範圍；從頭開始的方法則迫使你了解每一個原語。本課程教授從頭開始的方法，讓你無論作出哪種選擇都具備所需基礎。

## 知識檢測

在進入實作練習之前，先測試你對內容的理解。

**1. 收據是以代理的 Ed25519 私鑰簽署的。稽核員只有公鑰。稽核員能否離線驗證收據？**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公鑰和已簽署的位元組。
稽核員仍必須獨立於收據取得並固定受接納的公鑰。
建立該信任設定後，便不需要網絡呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱該收據受較寬鬆的政策管轄。簽章是針對原始承載資料計算的。驗證時會發生甚麼事？**

<details>
<summary>答案</summary>

驗證會失敗。簽章是針對原始承載資料的標準化位元組計算的；修改任何承載資料欄位都會改變這些位元組，令簽章失效。攻擊者需要私鑰才能產生新的有效簽章，但他們並沒有私鑰。
</details>

**3. 為甚麼收據包含 `tool_args_hash` 和 `result_hash`，而不是原始引數和結果？**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在洩漏原始內容（個人識別資料、業務資料）會造成問題的環境中封存或傳送。雜湊可令收據保持精簡並保護內容私隱；稽核員會驗證雜湊是否與另行儲存的實際內容副本相符。第二，雜湊大小固定；無論輸入和輸出有多大，使用雜湊的收據大小都有上限。
</details>

**4. `previous_receipt_hash` 欄位將每張收據連結至其前一張收據。如果攻擊者暗中刪除鏈中間的一張收據，甚麼內容會變得無效？**

<details>
<summary>答案</summary>

所有在被刪除收據之後的收據都會無效。它們的 `previous_receipt_hash` 欄位不再與實際鏈相符（因為它們引用的收據已不存在，或鏈現在指向另一張前置收據）。要隱瞞刪除行為，攻擊者必須重新簽署所有後續收據，而這需要發行者的私鑰。使用任何其他金鑰重新簽署，在以發行者的金鑰檢查時都會失敗。
</details>

**5. 收據成功通過驗證。這能證明代理的動作正確、合理，或符合政策嗎？**

<details>
<summary>答案</summary>

不能。在公鑰和鏈上下文已固定的前提下，有效收據可證明簽署者歸屬、
內容完整性，以及與所提供前置收據的連結。它並不能證明該
動作正確或已執行、政策已經過評估、時間戳記可信，
或記錄集完整。這是本課程中最重要的界線。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **部分 1**：簽署你的第一張收據並驗證它。
2. **部分 2**：篡改收據並觀察驗證失敗。
3. **部分 3**：建立一條包含三張收據的鏈，並驗證鏈的完整性。
4. **部分 4**：將此模式套用至使用 Microsoft Agent Framework 建置的代理：為工具呼叫加上收據簽署，然後獨立驗證收據。

**延伸挑戰 1：** 在收據結構中加入一個由你選擇的額外欄位（例如用於追蹤的請求 ID），更新標準化簽署邏輯以包含該欄位，並確認收據仍能通過驗證。然後在簽署後修改該欄位，並確認驗證失敗。這會迫使你了解標準化編碼中的每個位元組如何影響簽章。

**延伸挑戰 2：** 將兩張收據的 SHA-256 雜湊合併（按確定的順序串接其標準化位元組），並在第三張收據簽署前將所得摘要嵌入為新欄位。驗證三張收據都仍能通過驗證。你剛剛建立了一個單步包含證明：任何持有第三張收據的人，都能證明前兩張收據在第三張收據簽署時已存在，而無需透露其內容。選擇性披露收據大規模使用的正是此模式（Merkle 承諾、RFC 6962）。

## 結論

密碼學收據為 AI 代理提供的稽核追蹤具備以下特點：

- <strong>在信任已固定的情況下可獨立驗證</strong>：持有受接納公鑰和已簽署位元組的一方，無需依賴服務即可進行驗證。
- <strong>具防篡改能力</strong>：任何修改都會令簽章失效。
- <strong>可移植</strong>：收據是小型 JSON 檔案，可在任何地方封存、傳送和驗證。
- <strong>符合標準</strong>：以 Ed25519 (RFC 8032)、JCS (RFC 8785) 和 SHA-256 為基礎，這些原語均已廣泛部署。

收據不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身份基礎設施。它們是這些層的基礎。
在受監管或多組織工作流程中，收據可讓稽核員在其自身的信任設定下，
獨立核查發行者的具體聲明。

最重要的重點：收據只能證明某個特定金鑰簽署了特定
內容。除非另有時間戳記證明，附帶的時間戳記只是簽署者的聲明。
收據不能證明其內容屬實、動作已執行，
或記錄集完整。務必清楚區分這些事項。

## 生產環境檢查清單

當你準備好從本課程邁向在真實環境中部署由收據簽署的代理時：

- [ ] **將簽署金鑰移離開發人員的手提電腦。** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用於簽署收據的私鑰絕不能存放在原始碼控制系統中，亦不能以明文形式存放於應用程式機器上。
- [ ] **建立驗證器金鑰信任。** 透過 JWK Set 或登錄庫發佈金鑰，然後讓依賴方在個別收據之外固定受接納的發行者身份、金鑰集和輪換政策。僅有內嵌金鑰並不足以建立信任錨點。
- [ ] **將鏈錨定至外部。** 定期將最新鏈頭雜湊寫入透明度日誌（Sigstore Rekor、RFC 3161 時間戳記授權機構或第二個內部系統），讓外部一方可以確認「這條鏈在此時已存在」。
- [ ] **不可竄改地儲存收據。** 僅可附加的 Blob 儲存空間（採用不可變政策的 Azure Storage、AWS S3 Object Lock）可防止內部人員在儲存層竄改歷史記錄。
- [ ] **決定保留期限。** 許多合規制度要求保留多年。請為收據增長做好規劃（每張收據約 500 位元組；每天呼叫 10K 次的代理每年會產生約 1.8 GB）。
- [ ] **記錄收據未涵蓋的事項。** 收據可證明歸屬、完整性和順序。你的操作手冊應明確列出哪些額外控制（輸入驗證、政策強制執行、速率限制、身份基礎設施）與收據共同構成治理措施。

### 想進一步了解如何保護 AI 代理？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)，與其他學習者交流、參加辦公時間，並解答你有關 AI 代理的疑問。

## 本課程以外

本課程涵蓋單一收據簽署和雜湊鏈結序列。隨着你的治理措施日趨成熟，同一套原語還可組合成你可能會遇到的幾種進階模式：

- **選擇性披露。** 當收據的欄位各自獨立承諾（採用 RFC 6962 風格的 Merkle 樹）時，你可以向特定稽核員揭示特定欄位，並證明其餘欄位未被更改，而無須公開它們。當同一張收據必須同時滿足全面稽核（要求完整性）和 GDPR 等資料最少化規例（要求稽核員只查看必要資料）時，這種做法很有用。
- **收據撤銷。** 如果簽署金鑰遭到入侵，你需要一種方法，將該金鑰簽署的所有收據標記為自某個時間點起不再受信任。標準模式包括：使用短效簽署金鑰並發佈撤銷清單，或使用包含撤銷項目的透明度日誌。
- **雙邊／分離簽署收據。** 某些實作會將已簽署的承載資料分成執行前 (`authorization_*`) 和執行後 (`result_*`) 兩部分，並分別簽署；當授權決策和觀察到的結果由不同參與者產生，或在不同時間產生時，這種做法很有用。此模式可在本課程教授的收據格式之上作為額外層組合使用。
- **承載資料組合。** 收據會封存你放入 `result_hash` 的任何位元組。真實世界的承載資料往往比單一工具呼叫結果更豐富：決策前推理（模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、閘門結果）都可以放在承載資料內，由單一收據封存。這樣既能保持收據格式精簡，也能讓承載資料結構按領域逐步演進。
- **跨實作一致性。** 多個獨立實作以共用測試向量交叉驗證相同的收據格式（Python、TypeScript、Rust、Go）。如果你自行建構實作，透過已發佈的測試向量進行驗證，即可確認線上相容性。
- **後量子遷移。** Ed25519 目前已廣泛部署，但並不具備抗量子能力。僅有 `alg` 標籤並不代表已完成遷移：設定檔必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、依賴方政策、防降級能力及轉換語義。在宣稱相容之前，請先規劃並使用共用測試向量測試雙重簽章轉換。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/ai-studio/responsible-use-of-ai-overview" target="_blank">Responsible AI 概覽 (Azure AI)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a>（選擇性披露收據採用的 Merkle 樹建構方式）
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，Tutorial 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作一致性測試向量</a>，適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a>（Python 中的 Ed25519）

## 上一課

[建立本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->