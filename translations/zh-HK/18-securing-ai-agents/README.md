[觀看課堂影片：以加密收據保護 AI 代理](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課堂影片和縮圖將由 Microsoft 內容團隊在合併後補上，並參照第 14 課的做法 / 第 15 課的模式。)_

# 以加密收據保護 AI 代理

## 簡介

本課將涵蓋：

- 為甚麼 AI 代理的稽核追蹤對合規、除錯和信任十分重要。
- 甚麼是加密收據，以及它與未簽署的日誌行有何不同。
- 如何使用純 Python，為代理的工具呼叫產生已簽署的收據。
- 如何離線驗證收據並偵測竄改。
- 如何串連收據，令移除或重新排序其中一張收據會破壞整條鏈。
- 收據能證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將懂得如何：

- 識別促使我們為代理動作採用加密來源證明的失效模式。
- 為標準化 JSON 資料負載產生 Ed25519 簽署的收據。
- 只使用簽署者的公開金鑰，獨立驗證收據。
- 透過重新驗證已修改的收據來偵測竄改。
- 建立雜湊鏈式收據序列，並解釋這條鏈的重要性。
- 了解收據能證明的範圍 (歸屬、完整性、排序) 以及收據不能證明的內容 (動作是否正確、政策是否合理).

## 問題：代理的稽核追蹤

想像你已為 Contoso Travel 部署一個 AI 代理。代理會讀取客戶要求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上季，代理處理了 50,000 宗預訂。

今天有位稽核員到訪。他提出一個簡單問題：「請展示你的代理做過甚麼。」

你交出日誌檔案。稽核員看過後，提出更棘手的問題：「我怎知道這些日誌沒有被修改過？」

這就是稽核追蹤問題。現時大多數代理部署都依賴：

- <strong>應用程式日誌</strong>: 由代理本身寫入，任何有檔案系統存取權的人都可以修改。
- <strong>雲端記錄服務</strong>: 在平台層面具備防竄改能力，但前提是稽核員信任平台營運者。
- <strong>資料庫交易記錄</strong>: 適合記錄資料庫變更，但不適用於任意工具呼叫。

以上方法都無法回答稽核員的問題，除非稽核員必須信任某人 (你、你的雲端服務供應商、你的資料庫供應商)。內部使用時，這種信任通常可以接受。但對受監管的工作負載而言 (金融、醫療保健，以及任何受 EU AI Act 規管的情況)，則不能接受。

加密收據透過讓已簽署的陳述可獨立驗證，縮小了這個問題的範圍。
稽核員仍需要在收據以外的理由，才能信任簽署金鑰及
產生該陳述的元件。內嵌金鑰只能證明前後一致，
不能證明簽發者的身分或執行位置。

## 甚麼是加密收據？

收據是一個記錄代理所執行操作的 JSON 物件，並以數碼簽署簽署。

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

以下三項特性發揮了關鍵作用：

1. <strong>簽署</strong>. 收據由代理閘道使用 Ed25519 私人金鑰簽署。任何持有相應公開金鑰的人都可以離線驗證簽署。信賴方必須固定該金鑰，或從收據以外的受信任登記處取得該金鑰。任何已簽署欄位遭到竄改，都會令簽署失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme（JSON 標準化方案）序列化 (JCS，RFC 8785)。這可確保兩個實作產生相同邏輯收據時，輸出的位元組完全一致。若沒有標準化，不同的 JSON 序列化器會為相同內容產生不同簽署。

3. <strong>雜湊鏈</strong>. 這個 `previous_receipt_hash` 欄位會將每張收據連結到前一張。移除或重新排序收據會破壞所呈現的序列。要偵測截斷或由簽署者控制的改寫，還需要固定目前的鏈頭、由獨立方見證的檢查點，或經驗證的封閉群組承諾。

這些特性共同提供三項保證：

- <strong>歸屬至金鑰</strong>: 此金鑰簽署了此內容。要確認所屬機構或個人身分，則需要受信任的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後沒有變更。
- <strong>已驗證序列中的排序</strong>: 此收據連結至該前序收據。

## 使用 Python 產生收據

你不需要特別的程式庫來產生收據。加密基元廣泛可用，而相關邏輯只需數十行 Python。

中的實作練習 `code_samples/18-signed-receipts.ipynb` 會逐步講解整個流程。由原始碼控制的 `code_samples/18-signed-receipts.execution-receipt.json` 會記錄最近一次乾淨執行的確切 notebook 雜湊、Python 環境、儲存格數目和檢查結果，而不會更改課堂已儲存的輸出。摘要版本如下：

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

這就是完整的簽署流程。Notebook 中的練習會逐步講解每個步驟。

## 驗證收據及偵測竄改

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

此函式會接收收據和簽發者的公開金鑰，並傳回 `True` 簽署是否有效，若 `False` 則傳回否；輸入格式錯誤時亦會如此。無需網絡呼叫，也無需驗證服務：只要持有簽發者的金鑰，驗證完全可以在本機離線進行。但仍需要該金鑰，而且必須從收據本身以外的來源取得。

要了解竄改偵測的實際運作，notebook 會逐步示範：

1. 產生有效收據，並確認收據通過驗證。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並查看驗證失敗。
4. 再次竄改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

值得仔細思考的是第 4 步。該收據在內部前後一致：其簽署對應內容和所附金鑰而言都是真確的，因此以收據內的金鑰驗證時會通過。只有使用簽發者的真正金鑰檢查時，驗證才會失敗。第 2 和第 3 步可以偵測沒有重新簽署的攻擊者；第 4 步則能偵測有重新簽署的攻擊者。

這個實際示範說明收據具備防竄改能力：只要使用攻擊者沒有提供的金鑰進行驗證，任何已簽署欄位的變更都會破壞簽署。 `signature` 物件本身不在已簽署的位元組範圍內，因此你用來驗證的金鑰必須來自收據以外的來源。

## 為多步驟代理串連收據

單一已簽署收據可保護一次操作；收據鏈則可保護一連串操作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每張收據都會記錄前一張收據的雜湊。若要在不被察覺的情況下移除收據 2，攻擊者必須：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (這會令收據 3 的簽署失效)；或
- 為修改後的收據 3 偽造新簽署 (這需要代理的私人金鑰).

如果私人金鑰存放在硬件金鑰保管庫中，而驗證者會使用獨立取得的簽發者公開金鑰檢查每張收據 (例如已發布的 JWK Set 或已固定的設定值)，兩種攻擊都無法在不被偵測的情況下得逞。只在每張收據內發布金鑰並不足夠：攻擊者可以用自己的金鑰重新簽署，再將該金鑰嵌入其中，而這正是測試案例 `04_resigned_receipt.json`.

Notebook 會逐步示範：

1. 建立由三張收據組成的鏈。
2. 驗證每張收據的 `previous_receipt_hash` 是否符合前一張收據的實際雜湊。
3. 竄改中間的一張收據，並查看收據鏈如何剛好在該處斷裂。

這就是如何產生外部稽核員能夠驗證的稽核追蹤，而驗證時使用的是其
自行固定的簽發者金鑰和鏈檢查點，無須信任你可變動的日誌儲存庫。

## 收據能證明甚麼 (以及不能證明甚麼)

這是本課最重要的一節。收據很強大，但其能力有限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 某個特定金鑰簽署了某個特定資料負載。
2. <strong>完整性</strong>: 資料負載自簽署後沒有變更。
3. <strong>已呈現並經驗證序列中的排序</strong>: 此收據連結至該前序收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理的操作是正確的。錯誤答案和正確答案一樣，都可以透過收據清楚地簽署。
2. <strong>符合政策</strong>: 收據所引用的政策 `policy_id` 確實曾經過評估，或該政策在經過檢查後會容許此操作。收據記錄的是所聲稱的內容，而不是實際執行的內容。
3. <strong>超越金鑰本身的身分</strong>: 收據表示「此金鑰簽署了此內容」，但不表示「此人授權了此操作」。要將金鑰連結至個人或機構，需要獨立的身分基建 (例如目錄、公用金鑰登記處等。).
4. <strong>輸入資料的真確性</strong>: 如果代理收到經操控的提示並據此行動，收據會如實記錄該操作。收據處於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後產生的收據記錄的是簽發者聲稱發生的事情。要證明操作已獲接納，或核對外部效果，必須取得來自實際執行者或供應商邊界的證據。
6. <strong>完整性</strong>: 沒有收據可能表示操作遭封鎖、被省略、遺失，或未有加入監測。只有在經驗證的封閉群組內，缺失才可作為證據。
7. <strong>可信時間</strong>: 已簽署的時間戳記只能證明簽署者帶有該值，不能證明該值正確。可信時間需要獨立的時間授權機構或經見證的檢查點。

**收據內的金鑰不是你用來驗證的金鑰.** 這一點承接第 3 點，也是唯一一處需要你改動程式碼，而不只是改變理解的地方。範例中的 `public_key` 是為了令範例完整自足。驗證者絕不能信任它。任何人都可以取得收據、修改收據、使用自行產生的金鑰簽署，並將該金鑰嵌入其中；如此一來，收據就能完美地通過自身驗證。這正是測試案例 `04_resigned_receipt.json` 中的情況 `sample_receipts/`，也正因如此， `verify_receipt` 上面的範例會將金鑰作為引數，而不是從收據中讀取金鑰。請從獨立來源取得簽發者的金鑰，例如下方「正式環境檢查清單」中的 JWK Set，或你預先固定的其他信任錨點，然後使用該金鑰進行驗證。使用與收據同時收到的金鑰檢查簽署，只能證明收據本身前後一致。

這個界線有兩個重要原因：

- 它說明收據有何用途：即使跨越機構界線，也能令代理行為可供稽核並具備防竄改能力。
- 它說明你仍需要哪些額外層次：輸入驗證 (第 6 課)、政策執行 (下文會簡要介紹)以及身分基建 (不在本課範圍之內).

一個常見錯誤，是以為「我們有收據」就代表「我們受到管治」。並非如此。收據是基礎；管治則是你在其上建構的系統。

## 將核准者的簽署綁定至確切操作

上文第 3 點值得獨立成節：操作收據表示「此金鑰簽署了此內容」，絕不表示「有人授權了此操作」。對於高風險操作 (退款、刪除、電匯)，可以使用獨立的核准者簽署來綁定確切操作。將該金鑰連結至某個人，以及確認該人在場，仍是另外兩項職責。

後續的 notebook `code_samples/human-authorization-receipts.ipynb` 加入第二種收據類型， `human.approval.v1`其封裝格式與本課的收據相同 (一個具類型的資料負載，以 Ed25519 對其標準化 JCS 位元組進行簽署，並將 `signature` 物件置於已簽署位元組之外)。核准者金鑰會簽署 <strong>完整的標準化操作及其摘要</strong>; 代理金鑰則會簽署一項聲明，其中帶有 <strong>相同的操作摘要</strong> 以及一個 `parent_approval_ref`，即核准的 `receipt_hash` ，採用與 `previous_receipt_hash` 上方建立的鏈相同的慣例。其中一個 `verify_chain` 會使用 <strong>各自獨立固定的金鑰登記處</strong> (核准者金鑰與代理金鑰)逐一檢查兩項資料，因此共用同一條程式碼路徑，但兩種授權始終分開。

謹慎而言，這項特性能保證的是： *已固定的核准者金鑰簽署了這項確切的
操作，而代理金鑰之後簽署了一項帶有相同操作摘要的聲明.*
這是有用的證據，但本身並不能證明操作已執行。要
控制執行，還必須在實際執行者邊界保留並只使用一次確切的核准；對於不明確的供應商結果，必須保留為不明確狀態，而不能
盲目重試。Notebook 中的拒絕測試案例會測試收據鏈層：
竄改、混淆代理、任一方的偽造金鑰，以及格式錯誤的輸入；

- 權限過期
- **即使簽署仍然有效，也會拒絕操作，因為政策版本已更新、核准者金鑰已從固定的登記處輪替移除，或核准在所提供的驗證時間之前已過期；**: 摘要置換
- <strong>一張有效簽署的操作收據指向一項</strong>: 真實 *的核准，但該核准綁定的是另一項* 不同的 *標準化操作。* 每種失敗都會以不同原因拒絕，因此稽核員閱讀拒絕紀錄時，可以分辨是授權過期，還是所聲稱的操作已變更。驗證是唯讀且可重複執行：它不會使用核准，也不會呼叫供應商。獨立的執行者需要具備持久且原子的重播保護機制，並明確處理成功、失敗和不確定結果。人類核准收據是本課定義的教學組合，並非由

所定義的收據類型。 `draft-farley-acta-signed-receipts`.

## 正式環境參考資料

本課程中的 Python 程式碼刻意保持精簡，讓你可以閱讀每一行，並確切了解當中發生的事。在正式環境中，你有兩個選擇：

1. **直接以密碼學原語為基礎建置.** 你在上文看到的 50 行程式碼已足以應付許多使用情境。PyNaCl (Ed25519) 以及 `jcs` 套件 (規範化 JSON) 都是維護良好且經過審核的程式庫。

2. **使用正式環境適用的收據程式庫.** 有幾個開源專案以相同模式加入更多功能 (金鑰輪替、批次驗證、JWK Set 發佈，以及與政策引擎整合):
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 和簽署範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本課程的扁平教學用收據與草案中的 `{payload, signature}` 封套不同，亦不會宣稱符合該草案。草案發佈了一套共用的符合性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 供採用其線上格式的實作使用。
   - Microsoft Agent Governance Toolkit 會將收據與以 Cedar 為基礎的政策決策組合；請參閱該程式庫中的 Tutorial 33，了解端到端範例。
   - 「 `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署及離線驗證實作，旨在為任何 MCP 伺服器加上防篡改審計追蹤，包括一種等待共同簽署的流程：暫停的動作會產生一張與動作摘要綁定的核准收據 (桌面流程中由 WebAuthn 支援)，與上文人為授權筆記本中的核准收據模式相同。
   - 「 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI；亦包括已發佈的交叉驗證測試向量，以及透過 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確的結果未定路徑。其框架介面卡將收據視為必要證據，而非外部效果已發生的證明。

自行開發還是使用程式庫，這個抉擇與自行編寫 JWT 程式庫還是使用經測試的程式庫如出一轍：兩種做法都合理；程式庫可以節省時間並減少審計範圍；從零開始則迫使你理解每個原語。本課程教授從零開始的做法，讓你為兩種選擇打好基礎。

## 知識測驗

開始實作練習前，先測試你是否理解內容。

**1. 收據使用代理程式的 Ed25519 私鑰簽署。審計人員只有公鑰。審計人員能否離線驗證收據?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公鑰和已簽署的位元組。
審計人員仍須獨立於收據取得並固定獲接納的公鑰。
建立該信任設定後，便不需要網絡呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱收據受較寬鬆的政策管轄。簽署的是原始負載。驗證時會怎樣?**

<details>
<summary>答案</summary>

驗證會失敗。簽章是根據原始負載的規範化位元組計算得出；修改任何負載欄位都會改變這些位元組，令簽章失效。攻擊者需要私鑰才能產生新的有效簽章，但他們並沒有私鑰。
</details>

**3. 為甚麼收據包含 `tool_args_hash` 和 `result_hash` ，而不是原始引數和結果?**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在會洩露原始內容 (個人識別資料、業務資料) 構成問題的環境中封存或傳送。雜湊可令收據保持精簡並保護內容私隱；審計人員可驗證雜湊是否與另行儲存的實際內容相符。第二，雜湊的大小固定；無論輸入和輸出有多大，使用雜湊的收據大小都有上限。
</details>

**4. 收據中的 `previous_receipt_hash` 欄位會將每張收據連結至前一張。如果攻擊者悄悄刪除鏈中間的一張收據，會有甚麼變得無效?**

<details>
<summary>答案</summary>

所有在被刪除收據之後的收據。它們的 `previous_receipt_hash` 欄位將不再符合實際鏈結 (因為它們所參照的收據已不存在，或鏈結現在指向另一張前序收據)。要掩蓋刪除，攻擊者必須重新簽署所有後續收據，這需要簽發者的私鑰。使用其他任何金鑰重新簽署，都無法通過以簽發者金鑰進行的驗證。
</details>

**5. 收據成功通過驗證。這能否證明代理程式的動作正確、合理或符合政策?**

<details>
<summary>答案</summary>

不能。在固定金鑰和鏈結脈絡下，有效收據只能證明簽署者歸屬、
內容完整性，以及與所提供前序收據的連結。它不能證明
動作正確或已執行、政策已經評估、時間戳記可信，
或記錄集完整。這是本課程最重要的界線。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**: 簽署你的第一張收據並驗證。
2. **第 2 部分**: 篡改收據，並觀察驗證失敗。
3. **第 3 部分**: 建立由三張收據組成的鏈，並驗證鏈的完整性。
4. **第 4 部分**: 將此模式套用到以 Microsoft Agent Framework 建置的代理程式：以收據簽署包裝工具呼叫，然後獨立驗證收據。

**延伸挑戰 1:** 為收據結構描述加入一個由你選擇的新欄位 (例如用於追蹤的請求 ID)，更新規範化簽署邏輯以納入該欄位，並確認收據仍可往返通過驗證。然後在簽署後修改該欄位，並確認驗證失敗。這會促使你理解規範化編碼中的每個位元組如何構成簽章。

**延伸挑戰 2:** 將兩張收據以 SHA-256 雜湊組合 (按確定的次序串接其規範化位元組) 並在簽署前將所得摘要嵌入第三張收據作為新欄位。確認三張收據都仍可往返通過驗證。你剛剛建立了一個單步包含證明：任何持有第三張收據的人，都能證明前兩張收據在第三張收據簽署時已存在，而毋須披露其內容。這就是選擇性披露收據大規模應用時所採用的模式 (Merkle 承諾，RFC 6962).

## 總結

密碼學收據為 AI 代理程式提供以下審計追蹤：

- <strong>可在固定信任設定下獨立驗證</strong>: 持有獲接納公鑰和已簽署位元組的一方，毋須依賴服務即可進行驗證。
- <strong>具防篡改能力</strong>: 任何修改都會令簽章失效。
- <strong>可攜</strong>: 收據是小型 JSON 檔案，可在任何地方封存、傳送和驗證。
- <strong>符合標準</strong>: 以 Ed25519 (RFC 8032)、JCS (RFC 8785)和 SHA-256 為基礎，這些原語均已廣泛部署。

它們不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身分基礎設施。它們是這些層的
基礎。在受規管或涉及多個機構的工作流程中，收據可讓審計人員根據
自身的信任設定，獨立核查簽發者的具體聲明。

最重要的重點：收據只能證明某個特定金鑰簽署了特定
內容。除非另有時間證明，隨附的時間戳記只是簽署者的聲明。
收據不能證明其內容屬實、動作已執行，亦不能證明
記錄集完整。務必清楚區分這些事項。

## 正式環境檢查清單

準備好從本課程邁向在真實環境部署以收據簽署的代理程式時：

- [ ] **將簽署金鑰移離開發人員的手提電腦.** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用來簽署收據的私鑰絕不可存放在原始碼管理系統，亦不可明文存放在應用程式機器上。
- [ ] **建立驗證者金鑰信任.** 透過 JWK Set 或登錄表發佈金鑰，然後讓依賴方在個別收據以外固定獲接納的簽發者身分、金鑰集和輪替政策。只有內嵌金鑰並不足以作為信任錨點。
- [ ] **在外部錨定鏈結.** 定期將最新的鏈頭雜湊寫入透明度日誌 (Sigstore Rekor、RFC 3161 時間戳記授權機構，或第二個內部系統) 讓外部人士可以確認「此鏈結在這個時間已存在」。
- [ ] **以不可變方式儲存收據.** 僅限附加的 Blob 儲存空間 (設有不可變政策的 Azure Storage、AWS S3 Object Lock) 可防止內部人員在儲存層改寫歷史記錄。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請規劃收據數量增長 (每張收據約為 ~500 位元組；每天進行 10K 次呼叫的代理程式會產生 ~每年 1.8 GB).
- [ ] **記錄收據無法涵蓋的事項.** 收據可證明歸屬、完整性和次序。你的操作手冊應明確列出還有哪些額外控制措施 (輸入驗證、政策強制執行、速率限制、身分基礎設施) 會與收據一同構成你的治理措施。

### 對保護 AI 代理程式有更多疑問？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 與其他學員交流、參加辦公時間，並獲解答有關 AI 代理程式的問題。

## 本課程以外

本課程涵蓋單張收據簽署和雜湊鏈序列。同樣的原語還可組合成其他進階模式；隨着治理措施日趨成熟，你可能會接觸到以下模式：

- **選擇性披露.** 當收據欄位各自獨立承諾 (RFC 6962 式 Merkle 樹)時，你可以向特定審計人員披露指定欄位，並證明其餘欄位未有更改，而毋須公開這些欄位。當同一張收據既要符合要求完整性的全面審計 (又要顧及完整性) 又要符合如 GDPR 等資料最小化法規 (要求審計人員只查看必要資料).
- **收據撤銷.** 如果簽署金鑰遭入侵，你需要有方法從某個時間點開始，將該金鑰簽署的所有收據標記為不可信。標準模式包括：使用短效簽署金鑰並發佈撤銷清單，或在透明度日誌中加入撤銷項目。
- **雙方 / 分拆簽署收據.** 有些實作會將已簽署負載分拆為執行前 (`authorization_*`) 和執行後 (`result_*`) 兩部分，並分別簽署；當授權決策與觀察到的結果由不同參與者產生，或在不同時間產生時，這種做法很有用。此模式可在本課程所教的收據格式之上，以附加方式組合。
- **負載組合.** 收據會封存你放入其中的任何位元組 `result_hash`。真實世界的負載往往比單一工具呼叫結果更豐富：決策前推理 (模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、關卡結果) 都可以放入負載中，並由單一收據封存。這樣既能保持收據格式精簡，又能讓負載結構描述按領域演進。
- **跨實作符合性.** 同一收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 會根據共用測試向量進行交叉驗證。如果你自行實作，根據已發佈的測試向量進行驗證，可確認線上格式相容性。
- **後量子遷移.** Ed25519 現時已廣泛部署，但並不具備抗量子能力。僅有 `alg` 標籤並不等於遷移：設定檔必須定義 ML-DSA 金鑰編碼、規範化簽署位元組、驗證、依賴方政策、防降級能力，以及過渡語義。在宣稱相容之前，應根據共用測試向量規劃並測試雙重簽章過渡。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">適用於 Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 規範化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a> (選擇性披露收據所使用的 Merkle 樹建構方式)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，Tutorial 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作符合性測試向量</a> 適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課

[建立本機 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->