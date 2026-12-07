[觀看課程影片：使用密碼學收據保障 AI 代理安全](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片及縮圖將由 Microsoft 內容團隊在合併後加入，遵循第 14 / 15 課的模式。)_

# 使用密碼學收據保障 AI 代理安全

## 簡介

本課將涵蓋：

- 為何 AI 代理的稽核軌跡對合規、除錯及信任至關重要。
- 甚麼是密碼學收據，以及它與未簽署的日誌記錄有何不同。
- 如何使用原生 Python 為代理的工具呼叫產生已簽署收據。
- 如何離線驗證收據並偵測篡改。
- 如何將收據串連，使移除或重新排序任何一張收據都會破壞鏈條。
- 收據能證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將懂得：

- 識別促使我們為代理行動提供密碼學來源證明的故障情況。
- 對規範化 JSON 資料負載產生 Ed25519 簽署的收據。
- 僅使用簽署者的公開金鑰獨立驗證收據。
- 對經修改的收據重新執行驗證，以偵測篡改。
- 建立以雜湊串連的收據序列，並解釋鏈條的重要性。
- 辨別收據能證明的事 (歸屬、完整性、次序) 與不能證明的事之間的界線 (行動是否正確、政策是否合理).

## 問題：代理的稽核軌跡

假設你已為 Contoso Travel 部署一個 AI 代理。該代理讀取客戶要求，呼叫航班 API 查找選項，並代表客戶預訂機位。上個季度，代理處理了 50,000 宗預訂。

今天，一位稽核員到來，問了一個簡單的問題：「讓我看看你的代理做過甚麼。」

你交出日誌檔案。稽核員看過後，又問了一個更難的問題：「我怎樣知道這些日誌沒有被修改過？」

這就是稽核軌跡的問題。目前大多數代理部署都依賴：

- <strong>應用程式日誌</strong>: 由代理自行寫入，任何可存取檔案系統的人都可以編輯。
- <strong>雲端日誌服務</strong>: 在平台層面可顯示篡改痕跡，但前提是稽核員信任平台營運商。
- <strong>資料庫交易日誌</strong>: 非常適合記錄資料庫變更，卻不適合記錄任意工具呼叫。

以上方法都無法在毋須稽核員信任某一方的情況下回答其問題 (你、你的雲端供應商或資料庫供應商)。對內部用途而言，這種信任通常可以接受；但對受規管的工作負載 (金融、醫療保健或任何受《歐盟人工智能法案》規管的工作負載)，則不能接受。

密碼學收據透過令已簽署聲明可供獨立
驗證，縮小這個問題的範圍。稽核員仍然需要透過帶外途徑取得理由，信任簽署金鑰及
產生聲明的組件。內嵌金鑰只能證明自身一致，
不能證明發行者身分或執行控制的位置。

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

一張最基本的收據如下：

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

以下三個特性發揮了關鍵作用：

1. <strong>簽署</strong>. 收據由代理的閘道使用 Ed25519 私密金鑰簽署。任何持有對應公開金鑰的人都可以離線驗證簽署。依賴收據的一方必須固定信任該金鑰，或從收據以外的可信登記處取得金鑰。篡改任何已簽署欄位都會令簽署失效。

2. <strong>規範化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 進行序列化 (JCS，RFC 8785)。這可確保兩個實作產生邏輯上相同的收據時，其輸出的位元組完全相同。若沒有規範化，不同的 JSON 序列化工具會為相同內容產生不同的簽署。

3. <strong>雜湊串連</strong>. 收據的 `previous_receipt_hash` 欄位將每張收據連結至前一張。移除收據或重新排序會破壞所呈現的序列。要偵測截斷或簽署者控制的重寫，還需要預先固定的目前鏈頭、由獨立方見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保證：

- <strong>歸屬於金鑰</strong>: 此金鑰簽署了此內容。要確定組織或個人身分，則需要可信的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後沒有改變。
- <strong>已驗證序列內的次序</strong>: 此收據連結至該前一張收據。

## 使用 Python 產生收據

你不需要特殊程式庫來產生收據。密碼學基本元件廣泛可用，而相關邏輯只需數十行 Python 程式碼。

位於 `code_samples/18-signed-receipts.ipynb` 的實作練習會逐步介紹完整流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 會記錄最近一次全新執行時的確切筆記本雜湊值、Python 環境、儲存格數量及檢查結果，而不會更改課程已儲存的輸出。以下是摘要版本：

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

這就是整個簽署流程。筆記本中的練習會逐步介紹每個步驟。

## 驗證收據及偵測篡改

驗證是相反的操作：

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

此函式接收收據及發行者的公開金鑰；如果簽署有效，便傳回 `True` ，否則傳回 `False` ，包括輸入格式有誤的情況。不需要網絡呼叫，也不需要驗證服務：只要持有發行者的金鑰，驗證便完全在本機離線進行。不過，驗證仍需要從收據本身以外的途徑取得該金鑰。

為了展示如何偵測篡改，筆記本會逐步示範：

1. 產生一張有效收據並確認驗證通過。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並觀察驗證失敗。
4. 再次篡改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

第 4 步值得細想。該收據在內部是一致的：其簽署對其內容及所攜帶的金鑰而言均屬有效，因此使用內嵌金鑰驗證時會通過。只有使用發行者真正的金鑰檢查時才會失敗。第 2 和第 3 步能抓出沒有重新簽署的攻擊者；第 4 步則能抓出有重新簽署的攻擊者。

這實際示範了收據如何顯示篡改痕跡：只要使用非由攻擊者提供的金鑰進行驗證，對已簽署欄位的任何更改都會令簽署失效。 `signature` 物件本身不在已簽署的位元組範圍內，因此用於驗證的金鑰必須從收據以外的途徑取得。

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

每張收據都記錄前一張收據的雜湊值。要悄悄移除收據 2，攻擊者必須：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (會破壞收據 3 的簽署)；或
- 為修改後的收據 3 偽造新簽署 (需要代理的私密金鑰).

如果私密金鑰存放在硬件金鑰保管庫中，而驗證者使用獨立取得的發行者公開金鑰檢查每張收據 (已發佈的 JWK Set 或預先固定的設定值)，這兩種攻擊都無法在不被偵測的情況下得逞。單純在每張收據內發佈金鑰並不足夠：攻擊者可以使用自己的金鑰重新簽署，並改為嵌入該金鑰；這就是測試案例 `04_resigned_receipt.json`.

筆記本會逐步示範：

1. 建立由三張收據組成的鏈條。
2. 驗證每張收據的 `previous_receipt_hash` 是否與前一張收據的實際雜湊值相符。
3. 篡改中間的一張收據，並觀察鏈條恰好在該處斷開。

這就是產生稽核軌跡的方法，讓外部稽核員可以使用
自己預先固定的發行者金鑰和鏈條檢查點進行驗證，而毋須信任你可變更的日誌儲存庫。

## 收據能證明甚麼 (以及不能證明甚麼)

這是本課最重要的部分。收據雖然強大，但其能力有所限制。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 某個特定金鑰簽署了某個特定資料負載。
2. <strong>完整性</strong>: 資料負載自簽署後沒有改變。
3. <strong>所呈現及已驗證序列內的次序</strong>: 此收據連結至該前一張收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理的行動是否正確。錯誤答案和正確答案一樣，都可以順利簽署收據。
2. <strong>政策合規性</strong>: 在 `policy_id` 中引用的政策是否真的經過評估，或經檢查後是否會容許該行動。收據記錄的是所聲稱的內容，而非實際執行的控制。
3. <strong>金鑰以外的身分</strong>: 收據表示「此金鑰簽署了此內容」，並不表示「此人授權了此事」。要將金鑰與個人或組織連結，需要獨立的身分基礎設施 (例如目錄、公開金鑰登記處等).
4. <strong>輸入的真實性</strong>: 如果代理收到被操縱的提示並據此行動，收據仍會如實記錄該行動。收據位於輸入驗證之後，並不能取代輸入驗證。
5. <strong>執行或現實世界的影響</strong>: 呼叫後的收據記錄其發行者聲稱發生的事。要證明行動獲准執行或核對外部影響，需要來自實際執行者或供應商邊界的證據。
6. <strong>完整收錄</strong>: 沒有收據可能代表行動被封鎖、遺漏、記錄遺失或未有設置記錄機制。只有在經驗證的封閉集合內，缺少收據才可構成證據。
7. <strong>可信時間</strong>: 已簽署的時間戳只證明簽署者採用了該值，並不證明該值正確。可信時間需要獨立的時間機構或經見證的檢查點。

**收據內的金鑰不是用來驗證的金鑰.** 這是第 3 點的延伸，也是這個區別必須改變你的程式碼而不只是理解的關鍵之處。上方範例中的 `public_key` 是為了令範例自成一體而存在，驗證者絕不能信任它。任何人都可以取得收據、修改內容、使用自己產生的金鑰簽署，再嵌入該金鑰；用收據內的金鑰驗證時，結果會完全通過。這就是 `04_resigned_receipt.json` 中的測試案例 `sample_receipts/`，亦因此上方的 `verify_receipt` 以參數形式接收金鑰，而不是從收據中讀取金鑰。應獨立取得發行者的金鑰，例如從下方生產環境檢查清單中的 JWK Set 或其他預先固定的信任錨點取得，並使用它進行驗證。使用與簽署放在同一封套內的金鑰檢查簽署，只能證明封套自身一致。

這條界線重要，有兩個原因：

- 它說明收據的用途：令代理行為可供稽核並可顯示篡改痕跡，即使跨越組織邊界亦然。
- 它說明你仍需要哪些額外層次：輸入驗證 (第 6 課)、政策執行 (下文會簡略介紹)及身分基礎設施 (不在本課範圍內).

一個常見錯誤是以為「我們有收據」就等於「我們已有治理」。事實並非如此。收據只是基礎；治理是你在其上建立的系統。

## 將審批者的簽署綁定至確切行動

上文第 3 點值得另設一節：行動收據只表示「此金鑰簽署了此內容」，絕不表示「某人授權了此事」。對於高風險行動 (退款、刪除、電匯)，獨立的審批者簽署可以綁定確切行動。將該金鑰與某人連結，以及確認該人親自參與，仍是獨立的責任。

後續筆記本 `code_samples/human-authorization-receipts.ipynb` 加入了第二種收據類型 `human.approval.v1`，其封套格式與本課的收據相同 (即以 Ed25519 對其規範化 JCS 位元組簽署的具類型資料負載，而 `signature` 物件位於已簽署位元組範圍之外)。審批者金鑰簽署 <strong>完整的規範化行動及其摘要</strong>; 代理金鑰則簽署一項聲明，當中帶有 <strong>相同的行動摘要</strong> 及一個 `parent_approval_ref`，即審批的 `receipt_hash` ，其慣例與你在上面建立的鏈條中的 `previous_receipt_hash` 相同。一個 `verify_chain` 會根據 <strong>分開且預先固定的金鑰登記處</strong> (審批者金鑰與代理金鑰)逐一檢查兩份產物，因此程式碼路徑共用，但授權來源始終分開。

準確來說，這提供了以下特性： *預先固定的審批者金鑰簽署了這項確切
行動，而代理金鑰其後簽署了一項帶有相同行動摘要的聲明.*
這是有用的證據，但本身並不足以證明行動已執行。要
控制執行，亦必須在實際執行者邊界
預留該確切審批並只消耗一次；供應商結果不明時，必須維持為未知，
而不能盲目重試。筆記本中的拒絕測試案例會測試收據鏈層：

- 篡改、混淆代理人問題、任一方的偽造金鑰，以及格式錯誤的輸入；
- <strong>授權已過時</strong>: 簽署雖然仍可通過驗證，卻因政策版本已變更、審批者金鑰已從預先固定的登記處輪替移除，或審批在所提供的驗證時間之前已過期而被拒絕；
- <strong>摘要替換</strong>: 有效簽署的行動收據指向一個 <em>真正的</em> 審批，但該審批綁定的是 <em>另一項</em> 規範化行動。

每種失敗都會以不同原因拒絕，因此稽核員閱讀拒絕記錄時，可以分辨是授權已過時，還是所聲稱的行動已改變。驗證是唯讀且可重複的：它不會消耗審批，也不會呼叫供應商。獨立的執行者需要持久且具原子性的重放保護，以及明確的成功、失敗和結果未明狀態。人工審批收據是本課定義的教學組合，並非由以下規範定義的收據類型： `draft-farley-acta-signed-receipts`.

## 生產環境參考資料

本課程中的 Python 程式碼刻意保持簡潔，讓你可以逐行閱讀，並確切了解每一步發生了甚麼。在正式環境中，你有兩個選擇：

1. **直接以密碼學原語為基礎建構。** 上面看到的 50 行程式碼已足以應付許多使用情境。PyNaCl (Ed25519) 和 `jcs` 套件（canonical JSON）都是維護良好並經過審核的程式庫。

2. **使用正式環境適用的收據程式庫。** 多個開源專案以相同模式實作，並加入其他功能（金鑰輪換、批次驗證、JWK Set 發佈、與政策引擎整合）：
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 和簽署範圍慣例（[`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，修訂版 02）。本課程的扁平教育用途收據，與草案的 `{payload, signature}` 封套不同，亦不會被視為符合規範的實作。草案為以其線上格式為目標的實作，發佈了一套共用符合性測試套件（[agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)）。
   - Microsoft Agent Governance Toolkit 將收據與以 Cedar 為基礎的政策決策組合；請參閱該存放庫中的 Tutorial 33，了解端對端範例。
   - `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署及離線驗證實作，旨在為任何 MCP 伺服器套上防竄改審計軌跡，包括一種等待共同簽署的流程：暫停的動作會發出與動作摘要綁定的核准收據（桌面流程以 WebAuthn 為後盾），這與上文人類授權筆記本中的核准收據模式相同。
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI，當中包括已發佈的交叉驗證測試向量，以及透過 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) 貢獻的合規對照。
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作執行層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確的結果不確定處理路徑。其框架配接器將收據視為必要證據，而非外部效應已發生的證明。

自行開發還是使用程式庫，這個決定與自行編寫 JWT 程式庫還是使用經過測試的程式庫相似：兩種做法都合理；程式庫可節省時間並減少審核範圍；從零開始則迫使你了解每個原語。本課程教授從零開始的做法，讓你為選擇任何一種方式打好基礎。

## 知識測驗

在進入練習前，先測試一下你對內容的理解。

**1. 一份收據以代理程式的 Ed25519 私密金鑰簽署。審計人員只有公開金鑰。審計人員可以離線驗證收據嗎？**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公開金鑰和已簽署的位元組。
審計人員仍須獨立於收據取得並固定受接納的公開金鑰。
建立該信任設定後，便不需要任何網絡呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱該收據受較寬鬆的政策管限。簽署時使用的是原始承載內容。驗證時會怎樣？**

<details>
<summary>答案</summary>

驗證會失敗。簽章是根據原始承載內容的標準化位元組計算；修改任何承載欄位都會改變這些位元組，令簽章失效。攻擊者需要私密金鑰才能產生新的有效簽章，但他們並沒有該金鑰。
</details>

**3. 為甚麼收據包含 `tool_args_hash` 和 `result_hash`，而不是原始引數和結果？**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在洩露原始內容（個人資料、業務資料）會造成問題的環境中封存或傳送。雜湊可令收據保持精簡並保障內容私隱；審計人員會驗證雜湊是否與另行儲存的實際內容副本相符。第二，雜湊大小固定；無論輸入和輸出有多大，使用雜湊的收據都會有大小上限。
</details>

**4. `previous_receipt_hash` 欄位會將每份收據連結至其前一份收據。如果攻擊者悄悄刪除鏈中間的一份收據，哪些內容會失效？**

<details>
<summary>答案</summary>

被刪除收據之後的每一份收據都會失效。它們的 `previous_receipt_hash` 欄位不再符合實際鏈（因為它們所參照的收據已不存在，或鏈現在指向另一份前置收據）。若要隱藏刪除痕跡，攻擊者必須重新簽署所有後續收據，這需要簽發者的私密金鑰。使用任何其他金鑰重新簽署，在以簽發者的金鑰檢查時都會失敗。
</details>

**5. 一份收據順利通過驗證。這能證明代理程式的動作正確、合理或符合政策嗎？**

<details>
<summary>答案</summary>

不能。在已固定金鑰及鏈脈絡的前提下，有效收據能證明簽章歸屬、
內容完整性，以及與所提供前置收據的連結。它並不能證明該
動作正確或已執行、政策曾被評估、時間戳記可信，
或記錄集完整。這是本課程中最重要的界線。
</details>

## 練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成所有四個部分：

1. **第 1 部分**：簽署你的第一份收據並驗證它。
2. **第 2 部分**：竄改收據，並觀察驗證失敗。
3. **第 3 部分**：建立一條包含三份收據的鏈，並驗證鏈的完整性。
4. **第 4 部分**：將此模式套用到以 Microsoft Agent Framework 建立的代理程式：以收據簽署包裝工具呼叫，然後獨立驗證收據。

**進階挑戰 1：** 在收據結構中加入一個由你自行選擇的額外欄位（例如用於追蹤的請求 ID），更新標準化簽署邏輯以包含該欄位，並確認收據仍可透過驗證來回處理。然後在簽署後修改該欄位，並確認驗證失敗。這會促使你了解標準化編碼中的每個位元組如何構成簽章。

**進階挑戰 2：** 將兩份收據以 SHA-256 雜湊（按確定性順序串接其標準化位元組），並在簽署第三份收據之前，將所得摘要嵌入為新欄位。確認三份收據都仍可來回處理。你剛剛建立了一個單步包含證明：任何持有第三份收據的人，都可以證明前兩份收據在第三份收據簽署時已存在，而無須披露其內容。可選擇披露的收據會大規模採用這種模式（Merkle 承諾、RFC 6962）。

## 總結

密碼學收據為 AI 代理程式提供以下審計軌跡：

- <strong>可在已固定信任下獨立驗證</strong>：持有受接納公開金鑰和已簽署位元組的一方，無須依賴服務即可驗證。
- <strong>可偵測篡改</strong>：任何修改都會令簽章失效。
- <strong>可攜</strong>：收據是一個小型 JSON 檔案，可在任何地方封存、傳送和驗證。
- <strong>符合標準</strong>：以 Ed25519 (RFC 8032)、JCS (RFC 8785) 和 SHA-256 為基礎，這些原語均已廣泛部署。

收據並不能取代輸入驗證、政策執行、執行器准入、
結果證據、完整性控制或身分基礎架構。它們是這些
層的基礎。在受規管或涉及多個機構的工作流程中，收據可讓審計人員根據
自身的信任設定，獨立核查簽發者的具體聲明。

最重要的要點：收據證明某個特定金鑰簽署了特定
內容。除非時間戳記另經時間戳記認證，否則隨附的時間戳記只是簽署者的聲明。收據
並不能證明其內容屬實、動作已執行，
或記錄集完整。務必清楚區分這些事項。

## 正式環境檢查清單

準備好從本課程進一步實踐，在真實環境中部署由收據簽署的代理程式時：

- [ ] **將簽署金鑰移離開發人員的手提電腦。** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用於簽署收據的私密金鑰絕不可存放在原始碼控制系統或應用程式機器上的純文字中。
- [ ] **建立驗證器金鑰信任。** 透過 JWK Set 或登錄檔發佈金鑰，然後讓依賴方在個別收據之外固定受接納的簽發者身分、金鑰集和輪換政策。單靠內嵌金鑰並不足以作為信任錨點。
- [ ] **在鏈外部作錨定。** 定期將最新的鏈頭雜湊寫入透明度日誌（Sigstore Rekor、RFC 3161 時間戳記授權機構，或第二個內部系統），讓外部人士能確認「這條鏈當時已存在」。
- [ ] **以不可變方式儲存收據。** 僅限附加的 Blob 儲存體（採用不可變性政策的 Azure Storage、AWS S3 Object Lock）可防止內部人士在儲存層改寫歷史記錄。
- [ ] **決定保留期限。** 許多合規制度要求保留多年。請為收據增長作好規劃（每份收據約 500 位元組；每天進行 10K 次呼叫的代理程式每年會產生約 1.8 GB）。
- [ ] **記錄收據無法涵蓋的事項。** 收據可證明歸屬、完整性和順序。你的操作手冊應明確列出治理方案中與收據並行的其他控制措施（輸入驗證、政策執行、速率限制、身分基礎架構）。

### 關於保護 AI 代理程式，你還有更多問題嗎？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)，與其他學員交流、參加辦公時間，並獲得 AI 代理程式相關問題的解答。

## 課程以外的延伸內容

本課程涵蓋單一收據簽署和雜湊鏈序列。隨着治理方案日漸成熟，你可能會遇到相同原語組合而成的其他進階模式：

- **選擇性披露。** 若收據的欄位分別作出承諾（RFC 6962 風格的 Merkle 樹），你便可向特定審計人員披露指定欄位，並證明其餘欄位未有更改，而無須公開它們。當同一份收據必須同時滿足全面審計（要求完整性）和 GDPR 等資料最小化規例（要求審計人員只查看所需資料）時，這種做法很有用。
- **收據撤銷。** 若簽署金鑰遭到入侵，你需要一種方法，將該金鑰簽署的所有收據標記為自某個時間點起不再可信。標準模式包括：短效期簽署金鑰加上已發佈的撤銷清單，或附有撤銷項目的透明度日誌。
- **雙方／分段簽署收據。** 有些實作會將已簽署的承載內容分為執行前（`authorization_*`）和執行後（`result_*`）兩部分，並分別簽署；當授權決策和觀察到的結果由不同參與者或在不同時間產生時，這種做法很有用。這種模式可在本課程教授的收據格式之上以附加方式組合。
- **承載內容組合。** 收據會封存你放入 `result_hash` 的任何位元組。真實世界的承載內容通常比單一工具呼叫結果更豐富：決策前推理（模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、關卡結果）都可以放在承載內容中，並由單一收據封存。這樣既可保持收據格式精簡，又可讓承載內容結構按不同領域演進。
- **跨實作符合性。** 多個獨立實作相同收據格式的方案（Python、TypeScript、Rust、Go）會根據共用測試向量互相驗證。如果你自行建立實作，根據已發佈的測試向量驗證，便能確認線上相容性。
- **後量子遷移。** Ed25519 目前已廣泛部署，但不具備抗量子能力。單靠 `alg` 標籤並不代表已完成遷移：設定檔必須定義 ML-DSA 金鑰編碼、標準化的已簽署位元組、驗證、依賴方政策、降級攻擊防護和轉換語義。在聲稱相容之前，請根據共用測試向量規劃並測試雙重簽章轉換。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/ai-studio/responsible-use-of-ai-overview" target="_blank">負責任 AI 概覽 (Azure AI)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a>（可選擇披露收據所用的 Merkle 樹建構方式）
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，Tutorial 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作符合性測試向量</a>，適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a>（Python 中的 Ed25519）

## 上一課

[建立本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->