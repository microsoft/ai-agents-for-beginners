[觀看課程影片：以密碼學收據保障 AI 代理安全](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片及縮圖將由 Microsoft 內容團隊在合併後加入，沿用第 14 / 15 課的模式。)_

# 以密碼學收據保障 AI 代理安全

## 簡介

本課將涵蓋：

- 為甚麼 AI 代理的稽核軌跡對合規、除錯和信任至關重要。
- 甚麼是密碼學收據，以及它與未簽署的日誌記錄有何不同。
- 如何使用純 Python 為代理的工具呼叫產生已簽署收據。
- 如何離線驗證收據並偵測篡改。
- 如何將收據串成鏈，令移除或重新排序任何一張收據都會破壞鏈。
- 收據能證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將知道如何：

- 識別促使我們為代理行為提供密碼學來源證明的失效情況。
- 對標準化 JSON 載荷產生 Ed25519 簽署的收據。
- 僅使用簽署者的公鑰獨立驗證收據。
- 對經修改的收據重新執行驗證，以偵測篡改。
- 建立以雜湊串鏈的收據序列，並解釋該鏈的重要性。
- 辨識收據能證明的事項 (歸屬、完整性、順序) 與不能證明的事項之間的界線 (行為的正確性、政策的合理性).

## 問題：你的代理稽核軌跡

假設你已為 Contoso Travel 部署了一個 AI 代理。代理讀取客戶請求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上個季度，代理處理了 50,000 宗預訂。

今天，一位稽核員到訪，提出一個簡單問題：「讓我看看你的代理做過甚麼。」

你交出日誌檔案。稽核員看過後，提出一個更難回答的問題：「我怎麼知道這些日誌沒有被修改過？」

這就是稽核軌跡問題。目前大多數代理部署依賴：

- <strong>應用程式日誌</strong>: 由代理本身寫入，任何能存取檔案系統的人都可以修改。
- <strong>雲端日誌服務</strong>: 在平台層面可顯示篡改痕跡，但前提是稽核員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適合記錄資料庫變更，卻不適合記錄任意工具呼叫。

這些方法都無法在不要求稽核員信任某一方 (你、你的雲端供應商或資料庫供應商)的情況下回答稽核員的問題。內部使用時，這種信任通常可以接受。對於受監管的工作負載 (金融、醫療保健，以及任何受歐盟 AI 法案約束的事項)而言，則不能接受。

密碼學收據透過讓已簽署的聲明可供獨立
驗證，縮小了這個問題的範圍。稽核員仍需要透過收據以外的途徑，取得信任簽署金鑰及
產生聲明的元件的理由。內嵌金鑰只能證明自洽性，
不能證明簽發者身分或執行控制的位置。

## 甚麼是密碼學收據？

收據是一個以數碼簽名簽署的 JSON 物件，記錄代理做過的事。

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

以下三個特性發揮關鍵作用：

1. <strong>簽名</strong>. 收據由代理的閘道使用 Ed25519 私鑰簽署。任何持有對應公鑰的人都可以離線驗證簽名。依賴此收據的一方必須預先固定該金鑰，或從收據以外可信的登記庫取得。篡改任何已簽署欄位都會令簽名失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 進行序列化 (JCS，RFC 8785)。這可確保兩個實作產生相同邏輯收據時，輸出的位元組完全一致。若沒有標準化，不同的 JSON 序列化器會為相同內容產生不同的簽名。

3. <strong>雜湊串鏈</strong>. 欄位 `previous_receipt_hash` 將每張收據與前一張連結起來。移除或重新排序收據會破壞所呈現的序列。要偵測截斷或由簽署者控制的重寫，還需要預先固定目前的鏈頭、由獨立方見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保證：

- <strong>歸屬至金鑰</strong>: 此金鑰簽署了此內容。要確定組織或個人身分，則需要可信的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後沒有變更。
- <strong>已驗證序列中的順序</strong>: 此收據連結至指定的前一張收據。

## 使用 Python 產生收據

產生收據不需要特殊程式庫。密碼學基本功能隨處可用，而相關邏輯只需數十行 Python 程式碼。

在 `code_samples/18-signed-receipts.ipynb` 中的實作練習會逐步介紹整個流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 記錄了最近一次乾淨執行的確切 notebook 雜湊值、Python 環境、儲存格數量及檢查結果，而不會更改課程已儲存的輸出。以下是簡要版本：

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

這就是整個簽署流程。notebook 中的練習會逐步介紹每個步驟。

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

此函式接收收據和簽發者的公鑰；若簽名有效，便回傳 `True` ，否則回傳 `False` ，包括輸入格式不正確的情況。無須網絡呼叫，也無須驗證服務：一旦持有簽發者的金鑰，驗證便完全在本機離線進行。但它仍然需要從收據本身以外的來源取得該金鑰。

要實際了解篡改偵測，notebook 會逐步示範：

1. 產生有效收據並確認驗證通過。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並觀察驗證失敗。
4. 再次篡改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰內嵌於收據中。

第 4 步值得仔細思考。該收據在內部是自洽的：其簽名對其內容及所帶的金鑰而言都是真實有效的，因此使用內嵌金鑰驗證時會通過。只有使用簽發者的真正金鑰檢查時才會失敗。第 2 和第 3 步能發現沒有重新簽署的攻擊者；第 4 步則能發現重新簽署的攻擊者。

這實際證明了收據可顯示篡改痕跡：只要使用並非由攻擊者提供的金鑰驗證，對已簽署欄位作出的任何變更都會令簽名失效。 `signature` 物件本身不在已簽署的位元組範圍內，因此用於驗證的金鑰必須從收據以外的來源取得。

## 為多步驟代理串鏈收據

單張已簽署收據保護一項行為；收據鏈則保護一個序列。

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

- 修改收據 3 的 `previous_receipt_hash` 欄位 (會破壞收據 3 的簽名)，或
- 在經修改的收據 3 上偽造新簽名 (需要代理的私鑰).

如果私鑰存放在硬件金鑰保管庫中，而且驗證者使用獨立取得的簽發者公鑰檢查每張收據 (已公開的 JWK Set 或預先固定的設定值)，則兩種攻擊都無法在不被發現的情況下成功。僅在每張收據內公開金鑰並不足夠：攻擊者可以用自己的金鑰重新簽署並將其內嵌，這就是測試案例 `04_resigned_receipt.json`.

notebook 會逐步示範：

1. 建立由三張收據組成的鏈。
2. 驗證每張收據的 `previous_receipt_hash` 與前一張收據的實際雜湊值相符。
3. 篡改中間的一張收據，並觀察鏈恰好在該處斷裂。

這就是如何建立稽核軌跡，讓外部稽核員使用
自己預先固定的簽發者金鑰和鏈檢查點進行驗證，而無須信任你可被修改的日誌儲存庫。

## 收據能證明甚麼 (以及不能證明甚麼)

這是本課最重要的部分。收據很強大，但其能力有界限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定載荷。
2. <strong>完整性</strong>: 載荷自簽署後沒有變更。
3. <strong>所呈現並已驗證序列中的順序</strong>: 此收據連結至指定的前一張收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理的行為是否正確。錯誤答案和正確答案都同樣可以順利簽署收據。
2. <strong>政策合規</strong>: 在 `policy_id` 中引用的政策是否真的經過評估，或即使經過檢查是否會允許此行為。收據記錄的是聲稱發生的事，而非實際執行的控制。
3. <strong>金鑰以外的身分</strong>: 收據表明「此金鑰簽署了此內容」，並不表明「此人授權了這件事」。將金鑰與個人或組織連結需要獨立的身分基礎設施 (例如目錄、公鑰登記庫等).
4. <strong>輸入的真實性</strong>: 如果代理收到被操控的提示並據此行動，收據會如實記錄該行為。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後的收據記錄簽發者聲稱發生的事。要證明請求獲准執行或核對外部效果，需要來自實際執行者或供應商邊界的證據。
6. <strong>完整收錄</strong>: 缺少收據可能表示行為被阻止、遺漏、收據遺失，或未設置記錄機制。只有在經驗證的封閉集合內，缺席才可成為證據。
7. <strong>可信時間</strong>: 已簽署的時間戳只證明簽署者使用了該值，並不證明該值正確。可信時間需要獨立的時間權威機構或經見證的檢查點。

**收據中的金鑰不是你應用來驗證的金鑰.** 這是第 3 點的延伸，也是這個區別需要你更改程式碼，而不只是改變理解的關鍵地方。上例中的 `public_key` 是為了令示例自成一體而加入的。驗證者絕不應信任它。任何人都可以取得收據、加以修改、用自己產生的金鑰簽署，再內嵌該金鑰；結果使用其自身金鑰驗證時會完全通過。這就是 `04_resigned_receipt.json` 中的測試案例 `sample_receipts/`，也是為甚麼上文的 `verify_receipt` 以參數接收金鑰，而不是從收據中讀取。請獨立取得簽發者的金鑰，例如從下方生產環境檢查清單中的 JWK Set 或其他預先固定的信任根取得，並使用它進行驗證。用與簽名放在同一封裝中送達的金鑰檢查簽名，只能證明該封裝是自洽的。

這個界線之所以重要，有兩個原因：

- 它指出收據的用途：令代理行為可被稽核，並能顯示篡改痕跡，即使跨越組織界線也一樣。
- 它指出你仍需要哪些額外層：輸入驗證 (第 6 課)、政策執行 (下文簡略介紹)及身分基礎設施 (不在本課範圍內).

一個常見錯誤是以為「我們有收據」就代表「我們有治理」。事實並非如此。收據是基礎；治理則是建立在其上的系統。

## 將審批者的簽名綁定至確切行為

上文第 3 點值得獨立成節：行為收據只表明「此金鑰簽署了此內容」，絕不表明「某人授權了這件事」。對於高風險行為 (退款、刪除、電匯)，獨立的審批者簽名可以綁定確切行為。將該金鑰與人連結，以及確認本人在場，仍是獨立的責任。

後續的 notebook `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據類型 `human.approval.v1`，其封裝形式與本課收據相同 (即 Ed25519 對具類型載荷的標準化 JCS 位元組簽署，而 `signature` 物件位於已簽署位元組的範圍之外)。審批者金鑰簽署 <strong>完整的標準化行為及其摘要</strong>; ；代理金鑰則簽署一項聲明，當中包含 <strong>相同的行為摘要</strong> 和一個 `parent_approval_ref`，即審批的 `receipt_hash` ，其慣例與你在上文建立的鏈中的 `previous_receipt_hash` 相同。一個 `verify_chain` 會根據 <strong>分開預先固定的金鑰登記庫</strong> (審批者金鑰與代理金鑰)檢查兩個產物，因此程式碼路徑共用，但授權方始終分開。

謹慎表述，這所提供的性質是： *預先固定的審批者金鑰簽署了這個確切的
行為，而代理金鑰其後簽署了一項帶有相同行為摘要的聲明.*
這是有用的證據，但本身並不足以證明行為已執行。要
控制執行，還必須在實際執行者邊界預留該確切審批並將其消耗一次；
供應商的未知結果必須維持為未知，而不能
盲目重試。notebook 的拒絕測試案例會測試收據鏈層：

- 篡改、混淆代理人、任一方的偽造金鑰，以及格式不正確的輸入；
- <strong>授權已失效</strong>: 即使簽名仍可驗證，仍會因政策版本已變更、審批者金鑰已從預先固定的登記庫中輪替移除，或審批在提供的驗證時間之前已過期而拒絕；
- <strong>摘要替換</strong>: 一張有效簽署的行為收據指向 <em>真實</em> 審批，但該審批綁定的是 <em>不同的</em> 標準化行為。

每種失敗都會以不同原因拒絕，讓稽核員閱讀拒絕結果時，能分辨是授權已失效還是聲稱的行為已變更。驗證是唯讀且可重複的：它不會消耗審批或呼叫供應商。獨立的執行者需要持久且具原子性的重放保護，並明確區分成功、失敗及不確定的結果。人工審批收據是本課為教學而定義的組合，並非由以下項目定義的收據類型： `draft-farley-acta-signed-receipts`.

## 生產環境參考資料

本課的 Python 程式碼刻意保持精簡，讓你可以閱讀每一行並確切理解其運作方式。在生產環境中，你有兩個選擇：

1. **直接基於密碼學基元構建.** 上面看到的 50 行程式碼足以應付許多使用情境。PyNaCl (Ed25519) 和 `jcs` 套件 (標準化 JSON) 都是維護良好且經過審核的程式庫。

2. **使用生產環境用的收據程式庫.** 多個開源專案實現了相同的模式，並提供額外功能 (金鑰輪替、批次驗證、JWK Set 分發、與政策引擎整合):
   - 簽署流程採用獨立 IETF 網際網路草案中的 JCS 和簽署範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本課用於教學的扁平結構收據與草案的 `{payload, signature}` 封套不同，並非作為符合草案的實作。草案為以其傳輸格式為目標的實作發布了一套共用的一致性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 。
   - Microsoft Agent Governance Toolkit 將收據與基於 Cedar 的政策決策結合；端到端範例請參閱該儲存庫的教學 33。
   - 以下 `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 套件提供基於 Node 的收據簽署和離線驗證實作，旨在為任何 MCP 伺服器加上可顯示竄改痕跡的稽核軌跡，包括等待共同簽署的流程：暫停的動作會產生一張與該動作摘要綁定的批准收據 (桌面流程由 WebAuthn 支援)，這與上方人工授權 notebook 中的批准收據模式相同。
   - 以下 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 在 Python 中提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI，包括已發布的交叉驗證測試向量，以及透過以下途徑貢獻的合規映射： [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的批准收據、已釘選的 WebAuthn 或法定人數授權機制、在執行器邊界的一次性使用，以及明確的結果不確定處理路徑。其框架介接器將收據視為必要證據，而非外部效果已發生的證明。

自行構建還是使用程式庫的抉擇，與自己編寫 JWT 程式庫還是使用經測試的程式庫類似：兩者都合理；程式庫可節省時間並縮小需要稽核的範圍，而從零開始則迫使你理解每個基元。本課教授從零開始的方法，讓你具備作出任一選擇的基礎。

## 知識檢測

進入練習前，先測試一下你的理解。

**1. 一張收據由代理的 Ed25519 私密金鑰簽署。稽核人員只有公開金鑰。稽核人員能否離線驗證收據?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公開金鑰和已簽署的位元組。
稽核人員仍須獨立於收據取得並釘選獲接受的公開金鑰。
建立該信任設定後，便不需要網絡呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱它受較寬鬆的政策管轄。簽名是針對原始負載產生的。驗證時會發生甚麼事?**

<details>
<summary>答案</summary>

驗證會失敗。簽名是根據原始負載的標準化位元組計算的；修改任何負載欄位都會改變這些位元組，令簽名失效。攻擊者需要私密金鑰才能產生新的有效簽名，但他們並沒有該金鑰。
</details>

**3. 為甚麼收據包含 `tool_args_hash` 和 `result_hash` 而不是原始參數和結果?**

<details>
<summary>答案</summary>

有兩個原因。首先，收據可能需要在洩露原始內容會造成問題的環境中存檔或傳送 (個人識別資訊、商業資料) 。雜湊可保持收據精簡並保護內容私隱；稽核人員會驗證雜湊是否與另行儲存的實際內容副本相符。其次，雜湊的大小固定；無論輸入和輸出有多大，含雜湊的收據大小都有上限。
</details>

**4. `previous_receipt_hash` 欄位將每張收據連結至其前一張收據。如果攻擊者悄悄刪除鏈中間的一張收據，甚麼會變成無效?**

<details>
<summary>答案</summary>

被刪除收據之後的每張收據。它們的 `previous_receipt_hash` 欄位不再符合實際的鏈 (因為它們所參照的收據已不存在，或鏈現在指向不同的前一張收據)。要隱藏刪除行為，攻擊者必須重新簽署其後所有收據，而這需要簽發者的私密金鑰。使用任何其他金鑰重新簽署，在以簽發者金鑰驗證時都會失敗。
</details>

**5. 一張收據順利通過驗證。這是否證明代理的動作正確、合理或符合政策?**

<details>
<summary>答案</summary>

不能。在已釘選的金鑰和鏈上下文中，有效收據只能證明簽名的歸屬、
內容完整性，以及與所呈現的前一張收據之間的連結。它不能證明
動作正確或已執行、政策已評估、時間戳
可信，或記錄集完整。這是本課最重要的界限。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**: 簽署你的第一張收據並驗證它。
2. **第 2 部分**: 竄改收據並觀察驗證失敗。
3. **第 3 部分**: 建立由三張收據組成的鏈，並驗證鏈的完整性。
4. **第 4 部分**: 將此模式應用於使用 Microsoft Agent Framework 建立的代理：為工具呼叫加入收據簽署，然後獨立驗證收據。

**進階挑戰 1:** 以自行選擇的額外欄位擴充收據結構 (例如用於追蹤的請求 ID)，更新標準化簽署邏輯以納入該欄位，並確認收據仍能順利通過驗證。然後在簽署後修改該欄位，確認驗證失敗。這會迫使你理解標準化編碼中的每個位元組如何影響簽名。

**進階挑戰 2:** 將你的兩張收據一起進行 SHA-256 雜湊 (以確定性的順序串接其標準化位元組) ，並在簽署第三張收據前，將所得摘要嵌入其中作為新欄位。驗證三張收據仍能順利通過驗證。你剛建立了一個單步納入證明：任何持有第三張收據的人都可以證明前兩張在它簽署時已存在，而無須揭露其內容。這就是選擇性披露收據大規模使用的模式 (Merkle 承諾，RFC 6962).

## 總結

密碼學收據為 AI 代理提供具備以下特性的稽核軌跡：

- <strong>在釘選信任下可獨立驗證</strong>: 持有獲接受的公開金鑰和已簽署位元組的一方，無須依賴服務即可驗證。
- <strong>可顯示竄改痕跡</strong>: 任何修改都會令簽名失效。
- <strong>可攜</strong>: 收據是一個小型 JSON 檔案，可在任何地方存檔、傳送和驗證。
- <strong>符合標準</strong>: 基於 Ed25519 (RFC 8032)、JCS (RFC 8785)和 SHA-256 構建，這些都是廣泛使用的基元。

它們不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身分識別基礎設施。它們是
這些層的基礎。在受監管或跨組織的工作流程中，收據讓特定
簽發者的聲明可依照稽核人員自身的信任設定獨立核查。

最重要的要點：收據證明某個特定金鑰簽署了特定
內容。除非另有時間認證，收據中的時間戳只是簽署者的聲稱。
收據不能證明其內容屬實、動作已執行，或
記錄集完整。務必牢記這些區別。

## 生產環境檢查清單

當你準備好從本課進階至在真實環境部署使用收據簽署的代理時：

- [ ] **將簽署金鑰移離開發者的手提電腦.** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用於簽署收據的私密金鑰絕不能存放在原始碼控制系統中，或以明文存放在應用程式機器上。
- [ ] **建立驗證者的金鑰信任.** 透過 JWK Set 或註冊表發布金鑰，然後讓依賴方在個別收據之外釘選獲接受的簽發者身分、金鑰集和輪替政策。單靠內嵌金鑰並非信任錨點。
- [ ] **在外部為鏈建立錨點.** 定期將最新的鏈頭雜湊寫入透明度日誌 (Sigstore Rekor、RFC 3161 時間戳授權機構或另一個內部系統) 讓外部人士可以確認「這條鏈在這個時間已存在」。
- [ ] **以不可變方式儲存收據.** 僅供附加的 Blob 儲存空間 (具有不可變性政策的 Azure Storage、AWS S3 Object Lock) 可防止內部人員在儲存層改寫歷史。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請規劃收據的增長量 (每張收據約 ~500 位元組；每天進行 10K 次呼叫的代理每年會產生約 ~1.8 GB).
- [ ] **記錄收據未涵蓋的範圍.** 收據證明歸屬、完整性和順序。你的操作手冊應明確列出在管治方案中與收據並行的額外控制措施 (輸入驗證、政策強制執行、速率限制、身分識別基礎設施) 。

### 對保護 AI 代理還有其他問題？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) ，與其他學習者交流、參加答疑時段，並取得 AI 代理問題的解答。

## 本課以外的內容

本課涵蓋單張收據簽署和雜湊鏈序列。隨着你的管治方案逐漸成熟，相同的基元還可組合成以下幾種你可能遇到的進階模式：

- **選擇性披露.** 當收據的欄位各自被獨立承諾時 (RFC 6962 風格的 Merkle 樹)，你可以向特定稽核人員披露特定欄位，並在不揭露其餘欄位的情況下證明它們未被修改。當同一張收據必須同時滿足全面稽核 (要求完整性) 及 GDPR 等資料最小化法規時，這種方法很有用 (要求稽核人員只看到必要的最少資料).
- **收據撤銷.** 如果簽署金鑰遭到洩露，你需要一種方法，將自某個時間點起由該金鑰簽署的所有收據標記為不可信。標準模式包括使用短期有效的簽署金鑰並發布撤銷清單，或使用含撤銷條目的透明度日誌。
- **雙方 / 分割簽名收據.** 某些實作將已簽署的負載分為執行前 (`authorization_*`) 和執行後 (`result_*`) 兩部分，並分別簽署。當授權決策和觀察到的結果由不同參與者或在不同時間產生時，這很有用。這可作為本課所教收據格式的額外擴充。
- **負載組成.** 收據會封存你放入 `result_hash`的任何位元組。實際負載通常比單一工具呼叫結果更豐富：決策前的推理 (模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、關卡結果) 都可放在負載內，由一張收據封存。這既讓收據格式保持精簡，也讓負載結構可按不同領域演進。
- **跨實作一致性.** 同一收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 使用共用測試向量進行交叉驗證。如果你自行建立實作，使用已發布的向量進行驗證可確認傳輸格式相容性。
- **後量子遷移.** Ed25519 目前廣泛使用，但無法抵抗量子攻擊。單有 `alg` 標籤並不等於完成遷移：規範必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、依賴方政策、降級抵抗能力及過渡語義。在宣稱相容之前，應依照共用向量規劃並測試雙重簽名過渡方案。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF 網際網路草案：用於機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽名演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a> (選擇性披露收據所用的 Merkle 樹構造)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教學 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作一致性測試向量</a> 適用於本課使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課

[建立本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->