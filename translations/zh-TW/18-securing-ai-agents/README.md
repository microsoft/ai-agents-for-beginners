[觀看課程影片：以加密收據保護 AI 代理程式](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片和縮圖將由 Microsoft 內容團隊在合併後新增，並比照第 14 課 / 和第 15 課的模式。)_

# 以加密收據保護 AI 代理程式

## 簡介

本課將涵蓋：

- 為什麼 AI 代理程式的稽核追蹤對合規、偵錯和信任至關重要。
- 什麼是加密收據，以及它與未簽署的日誌行有何不同。
- 如何使用純 Python，為代理程式的工具呼叫產生已簽署的收據。
- 如何離線驗證收據並偵測竄改。
- 如何串接收據，讓移除或重新排序其中一筆收據時，鏈結就會失效。
- 收據能證明什麼，以及明確不能證明什麼。

## 學習目標

完成本課後，你將能夠：

- 找出促使我們為代理程式行為建立加密來源證明的失效模式。
- 對標準化 JSON 承載內容產生 Ed25519 簽署的收據。
- 僅使用簽署者的公開金鑰，獨立驗證收據。
- 修改收據後重新執行驗證，以偵測竄改。
- 建立雜湊鏈結的收據序列，並說明鏈結的重要性。
- 辨別收據能證明的範圍 (歸屬、完整性、順序) 以及不能證明的內容 (行為是否正確、政策是否合理).

## 問題：代理程式的稽核追蹤

想像你已為 Contoso Travel 部署 AI 代理程式。代理程式會讀取客戶要求、呼叫航班 API 查詢選項，並代表客戶訂位。上一季，代理程式處理了 50,000 筆訂位。

今天有一位稽核人員來訪。他們提出一個簡單的問題：「向我展示你的代理程式做了什麼。」

你交出日誌檔案。稽核人員看過後，提出更棘手的問題：「我怎麼知道這些日誌沒有被修改？」

這就是稽核追蹤問題。如今大多數代理程式部署都仰賴：

- <strong>應用程式日誌</strong>: 由代理程式本身寫入，任何能存取檔案系統的人都能編輯。
- <strong>雲端記錄服務</strong>: 在平台層級具備竄改可見性，但前提是稽核人員信任平台營運者。
- <strong>資料庫交易記錄</strong>: 適合記錄資料庫變更，但不適用於任意工具呼叫。

這些方法都無法回答稽核人員的問題，除非稽核人員必須信任某個人 (你、你的雲端服務提供者、你的資料庫廠商)。對內部用途而言，這種信任通常可以接受。但對受監管的工作負載而言 (金融、醫療保健，以及任何受《歐盟 AI 法案》規範的情境)，則不然。

加密收據藉由產生可獨立驗證的簽署聲明，縮小了這個問題的範圍。
稽核人員仍需要獨立於該聲明之外的理由，才能信任簽署金鑰以及
產生該聲明的元件。內嵌金鑰只能證明自洽性，
不能證明簽發者身分或執行位置。

## 什麼是加密收據？

收據是一個記錄代理程式行為並以數位簽章簽署的 JSON 物件。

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

最精簡的收據如下：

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

1. <strong>簽章</strong>. 收據由代理程式閘道使用 Ed25519 私密金鑰簽署。任何持有對應公開金鑰的人都能離線驗證簽章。依賴方必須固定該金鑰，或從收據以外的可信登錄處解析金鑰。任何已簽署欄位遭到竄改，都會使簽章失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 序列化 (JCS，RFC 8785)。這能確保兩個產生相同邏輯收據的實作，輸出完全相同的位元組。若未標準化，不同的 JSON 序列化器會為相同內容產生不同簽章。

3. <strong>雜湊鏈結</strong>. 這個 `previous_receipt_hash` 欄位會將每筆收據連結至前一筆。移除或重新排序收據，都會破壞所呈現的序列。若要偵測截斷或由簽署者控制的改寫，還需要固定目前的鏈結頭、由獨立方見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保證：

- <strong>歸屬至金鑰</strong>: 此金鑰簽署了這些內容。組織或個人身分則需要可信的金鑰綁定。
- <strong>完整性</strong>: 簽署後，內容未曾變更。
- <strong>已驗證序列中的順序</strong>: 此收據連結至該前一筆收據。

## 使用 Python 產生收據

產生收據不需要特殊函式庫。加密原語普遍可用，所需邏輯也只要幾十行 Python 程式碼。

實作練習會在 `code_samples/18-signed-receipts.ipynb` 逐步說明完整流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 會記錄最新一次乾淨執行的確切筆記本雜湊、Python 環境、儲存格數量和檢查結果，而且不會變更課程中儲存的輸出。摘要如下：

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

這就是完整的簽署流程。筆記本中的練習會逐步說明每個步驟。

## 驗證收據並偵測竄改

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

此函式接收一份收據和簽發者的公開金鑰，並回傳 `True` 簽章是否有效；若 `False` 無效則回傳 false，包括輸入格式錯誤時。這不需要網路呼叫或驗證服務：取得簽發者的金鑰後，驗證完全可在本機離線進行。但仍然需要該金鑰，而且金鑰必須來自收據以外的來源。

若要實際觀察竄改偵測，筆記本會逐步說明：

1. 產生有效收據，並確認驗證通過。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並確認驗證失敗。
4. 再次竄改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

第四個步驟值得仔細思考。該收據內部自洽：其簽章確實是以所含金鑰，針對其內容所產生，因此使用收據內的金鑰驗證時會通過。只有使用簽發者的真正金鑰檢查時才會失敗。步驟 2 和 3 能抓出沒有重新簽署的攻擊者；步驟 4 則能抓出有重新簽署的攻擊者。

這實際示範了收據具備竄改可見性：只要使用攻擊者無法提供的金鑰進行驗證，任何已簽署欄位的變更都會使簽章失效。 `signature` 物件本身不屬於已簽署的位元組，因此用來驗證的金鑰必須來自收據以外的來源。

## 為多步驟代理程式串接收據

單一簽署收據能保護一項行為。收據鏈能保護一連串行為。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每筆收據都會記錄前一筆收據的雜湊。若要悄悄移除第 2 筆收據，攻擊者必須：

- 修改第 3 筆收據的 `previous_receipt_hash` 欄位 (這會使第 3 筆收據的簽章失效)；或
- 為修改過的第 3 筆收據偽造新簽章 (這需要代理程式的私密金鑰).

如果私密金鑰存放在硬體金鑰保存庫中，而且驗證者會使用獨立取得的簽發者公開金鑰檢查每筆收據 (例如已發布的 JWK Set 或固定的設定值)，那麼若不被發現，這兩種攻擊都無法得逞。只在每筆收據中發布金鑰並不足夠：攻擊者可以改用自己的金鑰重新簽署，並嵌入自己的金鑰；這就是範例 `04_resigned_receipt.json`.

筆記本會逐步說明：

1. 建立包含三筆收據的鏈。
2. 驗證每筆收據的 `previous_receipt_hash` 是否符合前一筆收據的實際雜湊。
3. 竄改中間的一筆收據，並確認鏈在該處斷裂。

這就是產生稽核追蹤的方法，外部稽核人員可使用其
自行固定的簽發者金鑰和鏈結檢查點進行驗證，而不必信任你可變動的日誌儲存庫。

## 收據能證明什麼 (以及不能證明什麼)

這是本課最重要的一節。收據功能強大，但其效力有明確界限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定承載內容。
2. <strong>完整性</strong>: 簽署後，承載內容未曾變更。
3. <strong>所呈現且已驗證序列中的順序</strong>: 此收據連結至該前一筆收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理程式的行為是正確的。錯誤答案和正確答案一樣，都能被收據妥善簽署。
2. <strong>符合政策</strong>: 中所參照的政策 `policy_id` 確實經過評估，或若經過檢查，該政策是否會允許此行為。收據記錄的是聲稱發生的事，而非實際執行的事。
3. <strong>超越金鑰本身的身分</strong>: 收據表示「此金鑰簽署了這些內容」，但不表示「此人授權了這項操作」。將金鑰與個人或組織連結起來，需要另外的身分基礎架構 (例如目錄、公開金鑰登錄等。).
4. <strong>輸入內容是否屬實</strong>: 如果代理程式收到經操弄的提示並據此採取行動，收據會如實記錄該行為。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或實際效果</strong>: 呼叫後產生的收據記錄的是簽發者聲稱發生的事。若要證明已接納請求或核對外部效果，需要來自實際執行者或服務提供者邊界的證據。
6. <strong>完整性</strong>: 缺少收據可能表示操作遭到阻擋、被省略、遺失或未經記錄。只有在經驗證的封閉集合中，缺少收據才能成為證據。
7. <strong>可信時間</strong>: 簽署的時間戳記只能證明簽署者填入了該值，不能證明該值正確。可信時間需要獨立的時間機構或經見證的檢查點。

**收據中的金鑰，不是你用來驗證的金鑰.** 這一點源自第 3 項，也是唯一一處必須改變程式碼，而不只是改變理解的地方。範例中的 `public_key` 是為了讓範例自成一體。驗證者絕不可信任它。任何人都可以取得一份收據、修改內容、使用自行產生的金鑰簽署，並將該金鑰嵌入其中；如此產生的結果會完美地通過以自身金鑰進行的驗證。這正是 `04_resigned_receipt.json` 中的 `sample_receipts/`情況，也正是為什麼 `verify_receipt` 上方會將金鑰作為引數，而不是從收據中讀取金鑰。請獨立取得簽發者的金鑰，例如從下方「正式環境檢查清單」中的 JWK Set，或從你事先固定的其他信任錨點取得，並使用該金鑰進行驗證。使用與簽署內容一同送達的金鑰檢查簽章，只能證明該內容自洽。

這個界線之所以重要，有兩個原因：

- 它說明了收據的用途：即使跨越組織邊界，仍能讓代理程式行為可供稽核且具備竄改可見性。
- 它也說明了你仍需要哪些額外層：輸入驗證 (第 6 課)、政策執行 (下文將簡要介紹)以及身分基礎架構 (不在本課範圍內).

常見的錯誤，是以為「我們有收據」就代表「我們受到治理」。事實並非如此。收據是基礎；治理則是你在其上建構的系統。

## 將核准者的簽章綁定至確切操作

上方第 3 點值得獨立成節：操作收據表示「此金鑰簽署了這些內容」，絕不表示「某個人授權了這項操作」。對於高風險操作 (例如退款、刪除、電匯)，可以另外使用核准者簽章來綁定確切操作。將該金鑰連結至某個人，以及確認該人在場，仍是另外需要處理的責任。

後續的筆記本 `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據類型， `human.approval.v1`並採用與本課收據相同的封裝格式 (這是一種具型別的承載內容，以 Ed25519 對其標準化 JCS 位元組簽署，而 `signature` 物件不屬於已簽署的位元組)。核准者金鑰會簽署 <strong>完整的標準化操作及其摘要</strong>; 代理程式金鑰則會簽署一項聲明，其中包含 <strong>相同的操作摘要</strong> 以及一個 `parent_approval_ref`；其中的 `receipt_hash` 核准資料，採用與 `previous_receipt_hash` 上方建立的鏈相同的慣例。其中一個 `verify_chain` 會使用 <strong>各自固定的金鑰登錄</strong> (核准者金鑰與代理程式金鑰)檢查這兩種資料，因此共用相同的程式碼路徑，但權限來源彼此絕不混用。

謹慎地說，這項設計帶來的特性是： *固定的核准者金鑰簽署了這項確切的
操作，而代理程式金鑰之後簽署了一項承載相同操作摘要的聲明.*
這是有用的證據，但單靠它本身無法證明操作已執行。若要
控制執行，還必須在
實際執行者邊界保留並僅消耗一次確切的核准；服務提供者回應不明時，必須維持不明，不能
盲目重試。筆記本中的拒絕案例會測試收據鏈層：

- 竄改、混淆代理人、任一方的偽造金鑰，以及格式錯誤的輸入；
- <strong>權限過期</strong>: 簽章仍有效，但仍遭到拒絕，因為政策版本已變更、核准者金鑰已從固定的登錄中輪替移除，或核准在提供的驗證時間之前已過期；
- <strong>摘要替換</strong>: 有效簽署的操作收據指向一項 <em>有效的</em> 核准，但該核准綁定的是 <em>不同的</em> 標準化操作。

每種失敗都會以不同原因拒絕，因此稽核人員閱讀拒絕紀錄時，可以判斷是權限過期，還是聲稱的操作已變更。驗證是唯讀且可重複執行的：它不會消耗核准，也不會呼叫服務提供者。獨立的執行者需要持久且原子化的重播防護，並明確處理成功、失敗和結果不確定的情況。人類核准收據是本課定義的教學性組合，並非由 `draft-farley-acta-signed-receipts`.

## 正式環境參考資料

本課程中的 Python 程式碼刻意保持精簡，讓你能讀懂每一行，並確切了解程式正在做什麼。在正式環境中，你有兩種選擇：

1. **直接使用密碼學原語.** 你在上方看到的 50 行程式碼足以應付許多使用情境。PyNaCl (Ed25519) 以及 `jcs` 套件 (canonical JSON) 都是維護良好且經過稽核的程式庫。

2. **使用正式環境適用的收據程式庫.** 有幾個開放原始碼專案實作了相同模式，並提供額外功能 (金鑰輪替、批次驗證、JWK Set 發布，以及與原則引擎整合):
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 與簽章範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，修訂版 02)。本課程採用的扁平教育用途收據與該草案的 `{payload, signature}` 封套不同，且不宣稱為符合規範的實作。該草案為採用其線上格式的實作發布了共用符合性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 。
   - Microsoft Agent Governance Toolkit 將收據與以 Cedar 為基礎的原則決策結合；請參閱該存放庫中的教學課程 33，了解端對端範例。
   - 這些 `protect-mcp` (npm) 與 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署與離線驗證實作，旨在為任何 MCP 伺服器加上防竄改稽核軌跡，包括暫停動作會產生與動作摘要綁定的核准收據、等待共同簽署的流程 (在桌面流程中以 WebAuthn 為基礎)，與上方人工授權筆記本採用相同的核准收據模式。
   - 這個 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI，包含已發布的交叉驗證測試向量，以及透過以下項目貢獻的合規性對應 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確的不確定結果處理路徑。其架構配接器將收據視為必要證據，而非外部效果已發生的證明。

自行實作或使用程式庫的抉擇，類似於自行撰寫 JWT 程式庫或使用經過測試的程式庫：兩種做法都合理；程式庫能節省時間並縮小稽核範圍；從頭實作則會迫使你了解每個原語。本課程教授從頭實作的方法，讓你為這兩種選擇打好基礎。

## 知識測驗

在進入實作練習前，先測試你是否理解。

**1. 收據是使用代理程式的 Ed25519 私密金鑰簽署的。稽核人員只有公開金鑰。稽核人員能離線驗證收據嗎?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公開金鑰和已簽署的位元組。
稽核人員仍必須獨立於收據取得並固定接受的公開金鑰。
建立信任設定後，就不需要進行網路呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，宣稱該收據受較寬鬆的原則管轄。簽章是針對原始承載資料產生的。驗證時會發生什麼事?**

<details>
<summary>答案</summary>

驗證會失敗。簽章是針對原始承載資料的標準化位元組計算而得；修改任何承載資料欄位都會改變這些位元組，使簽章失效。攻擊者需要私密金鑰才能產生新的有效簽章，但他們並沒有私密金鑰。
</details>

**3. 為什麼收據會包含 `tool_args_hash` 和 `result_hash` 而不是原始引數和結果?**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在會洩漏原始內容 (個人識別資訊、業務資料) 有問題的環境中封存或傳輸。雜湊可讓收據保持精簡並確保內容隱私；稽核人員會確認雜湊與另外儲存的實際內容副本相符。第二，雜湊大小固定；無論輸入和輸出有多大，使用雜湊的收據大小都有上限。
</details>

**4. `previous_receipt_hash` 欄位會將每張收據連結至其前一張收據。如果攻擊者悄悄刪除鏈中間的一張收據，哪些內容會失效?**

<details>
<summary>答案</summary>

所有位於被刪除收據之後的收據。它們的 `previous_receipt_hash` 欄位將不再符合實際鏈結 (因為它們參照的收據已不存在，或鏈結現在指向不同的前一張收據)。若要隱瞞刪除，攻擊者必須重新簽署所有後續收據，這需要簽發者的私密金鑰。使用其他任何金鑰重新簽署，在以簽發者的金鑰檢查時都會失敗。
</details>

**5. 一張收據通過驗證。這能證明代理程式的動作正確、合理或符合原則嗎?**

<details>
<summary>答案</summary>

不能。在金鑰和鏈結脈絡已固定的前提下，有效收據能證明簽章歸屬、
內容完整性，以及與所呈現前一張收據的連結。它不能證明該
動作正確或已執行、原則已經過評估、時間戳記
可信，或紀錄集完整。這是本課程最重要的界線。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**: 簽署你的第一張收據並進行驗證。
2. **第 2 部分**: 竄改收據，並觀察驗證失敗。
3. **第 3 部分**: 建立三張收據的鏈結並驗證鏈結完整性。
4. **第 4 部分**: 將此模式應用於使用 Microsoft Agent Framework 建置的代理程式：為工具呼叫包裝收據簽署流程，然後獨立驗證收據。

**延伸挑戰 1:** 在收據結構描述中加入一個由你自行選擇的欄位 (例如用於追蹤的要求 ID)，更新標準化簽署邏輯以納入該欄位，並確認收據仍可往返驗證。接著，在簽署後修改該欄位，並確認驗證失敗。這會迫使你了解標準化編碼中的每個位元組如何影響簽章。

**延伸挑戰 2:** 將兩張收據以 SHA-256 計算雜湊 (依照確定性的順序串接它們的標準化位元組) 並在簽署第三張收據前，將產生的摘要嵌入為新欄位。確認三張收據都仍可往返驗證。你剛剛建立了一個單步包含證明：持有第三張收據的任何人，都能證明前兩張收據在簽署時已存在，而不必揭露其內容。這就是選擇性揭露收據大規模採用的模式 (Merkle 承諾，RFC 6962).

## 結論

密碼學收據為 AI 代理程式提供稽核軌跡，具備以下特性：

- <strong>可在固定信任下獨立驗證</strong>: 持有接受之公開金鑰和已簽署位元組的一方，無須依賴服務即可驗證。
- <strong>可偵測竄改</strong>: 任何修改都會使簽章失效。
- <strong>可攜性</strong>: 收據是小型 JSON 檔案，可在任何地方封存、傳輸和驗證。
- <strong>符合標準</strong>: 以 Ed25519 為基礎 (RFC 8032)、JCS (RFC 8785)和 SHA-256，這些都是廣泛部署的原語。

它們不能取代輸入驗證、原則強制執行、執行器准入、
結果證據、完整性控制或身分識別基礎架構。它們是這些層的
基礎。在受監管或多組織工作流程中，收據可讓稽核人員依據自己的信任設定，獨立查核特定
簽發者陳述。

最重要的重點：收據能證明特定金鑰簽署了特定
內容。除非另有時間證明，附帶的時間戳記只是簽署者的聲明。
收據無法證明其內容為真、某個動作已執行，或
紀錄集完整。務必清楚區分這些概念。

## 正式環境檢查清單

準備好從本課程邁向在真實環境中部署以收據簽署的代理程式時：

- [ ] **將簽署金鑰移出開發人員的筆記型電腦.** 使用 Azure Key Vault、AWS KMS 或硬體安全模組。用來簽署收據的私密金鑰絕不可存放在原始碼控制系統中，也不可明文存放於應用程式機器上。
- [ ] **建立驗證者金鑰信任機制.** 透過 JWK Set 或登錄檔發布金鑰，然後讓依賴方在個別收據之外，固定接受的簽發者身分、金鑰集和輪替原則。單獨的內嵌金鑰不能作為信任錨點。
- [ ] **在外部錨定鏈結.** 定期將最新的鏈首雜湊寫入透明度日誌 (Sigstore Rekor、RFC 3161 時間戳記授權機構，或第二個內部系統) 以便外部人員確認「此鏈結在這個時間點已存在」。
- [ ] **以不可變方式儲存收據.** 僅能附加的 Blob 儲存體 (具備不可變原則的 Azure Storage、AWS S3 Object Lock) 可防止內部人員在儲存層改寫歷史紀錄。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請預先規劃收據成長 (每張收據為 ~500 位元組；每天呼叫 10K 次的代理程式會產生 ~每年 1.8 GB).
- [ ] **記錄收據無法涵蓋的事項.** 收據能證明歸屬、完整性和順序。你的操作手冊應明確列出還有哪些額外控制措施 (輸入驗證、原則強制執行、速率限制、身分識別基礎架構) 會與收據一同構成你的治理態勢。

### 還有更多關於保護 AI 代理程式的問題嗎？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 與其他學習者交流、參加線上答疑時段，並取得 AI 代理程式問題的解答。

## 本課程之外

本課程涵蓋單張收據簽署和雜湊鏈結序列。隨著治理態勢逐漸成熟，你可能會遇到以下由相同原語組合而成的進階模式：

- **選擇性揭露.** 當收據的欄位各自獨立承諾 (RFC 6962 式的 Merkle 樹)時，你可以向特定稽核人員揭露特定欄位，並證明其餘欄位未經變更而不必公開。當同一張收據必須同時滿足完整稽核 (（要求完整性）) 與 GDPR 等資料最小化法規 (（要求稽核人員只查看必要的最少資料）).
- **收據撤銷.** 如果簽署金鑰遭到洩漏，你需要一種方法，從某個時間點起將該金鑰簽署的所有收據標示為不可信。標準模式包括：使用短效簽署金鑰並發布撤銷清單，或使用含有撤銷項目的透明度日誌。
- **雙方 / 分離簽署的收據.** 某些實作會將已簽署的承載資料分成執行前 (`authorization_*`) 和執行後 (`result_*`) 兩部分，並分別簽署；當授權決策和觀察到的結果由不同參與者產生，或在不同時間產生時，這種做法很有用。此模式可疊加於本課程教授的收據格式之上。
- **承載資料組合.** 收據會封存你放入其中的任何位元組 `result_hash`。真實世界的承載資料通常比單一工具呼叫結果更豐富：決策前推理 (模型預測、考慮過的選項、證據及其完整性、風險態勢、問責鏈、關卡結果) 都可以放在承載資料中，並由單張收據封存。這樣可讓收據格式保持精簡，同時讓承載資料結構描述能依不同領域演進。
- **跨實作符合性.** 針對相同收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 可使用共用測試向量進行交叉驗證。如果你自行建置實作，依據已發布的向量進行驗證，即可確認線上格式相容性。
- **後量子遷移.** Ed25519 目前已廣泛部署，但不具備抗量子能力。僅有 `alg` 標籤不等於遷移：設定檔必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、依賴方原則、降級攻擊防護，以及轉換語意。請先規劃並使用共用向量測試雙簽章轉換，再宣稱具備相容性。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：適用於機器對機器存取控制的簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數位簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a> (選擇性揭露收據所使用的 Merkle 樹建構方式)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教學課程 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作符合性測試向量</a> 適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課

[建立本機 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->