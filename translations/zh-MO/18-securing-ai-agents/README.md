[觀看課程影片：以加密收據保障 AI 代理](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片及縮圖將由 Microsoft 內容團隊在合併後加入，並依照第 14 課的格式 / 第 15 課的模式。)_

# 以加密收據保障 AI 代理

## 簡介

本課將涵蓋：

- 為何 AI 代理的稽核軌跡對合規、除錯及信任至關重要。
- 甚麼是加密收據，以及它與未簽署的日誌記錄有何分別。
- 如何使用純 Python，為代理的工具呼叫產生已簽署的收據。
- 如何離線驗證收據並偵測篡改。
- 如何串連收據，令移除或重新排序其中一份收據時會破壞整個鏈。
- 收據可以證明甚麼，以及明確不能證明甚麼。

## 學習目標

完成本課後，你將懂得如何：

- 識別促使我們需要為代理操作建立加密來源證明的失效模式。
- 對規範化 JSON 內容產生 Ed25519 簽署的收據。
- 只使用簽署者的公開金鑰，獨立驗證收據。
- 透過重新驗證已修改的收據來偵測篡改。
- 建立雜湊鏈式收據序列，並說明鏈式結構的重要性。
- 辨識收據可以證明的範圍 (歸屬、完整性、排序) 以及收據不能證明的內容 (操作是否正確、政策是否合理).

## 問題：代理的稽核軌跡

想像你為 Contoso Travel 部署了一個 AI 代理。代理讀取客戶要求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上一季度，代理處理了 50,000 宗預訂。

今天有一位審計員到訪。他提出一個簡單的問題：「讓我看看你的代理做過甚麼。」

你把日誌檔案交給他。審計員看過後，提出一個更難回答的問題：「我怎樣知道這些日誌沒有被修改過？」

這就是稽核軌跡問題。目前大多數代理部署都依賴：

- <strong>應用程式日誌</strong>: 由代理本身寫入，任何能存取檔案系統的人都可以修改。
- <strong>雲端日誌服務</strong>: 在平台層面具備防篡改能力，但前提是審計員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適用於資料庫變更，但不適用於任意工具呼叫。

這些方法都無法回答審計員的問題，除非審計員必須信任某一方 (你、你的雲端供應商、你的資料庫供應商)。作內部用途時，這種信任往往可以接受。對受規管的工作負載而言 (金融、醫療保健、任何受 EU AI Act 規管的事項)，則不能接受。

加密收據透過讓簽署聲明可被獨立驗證，縮小了這個問題的範圍。
審計員仍需要在帶外有理由信任簽署金鑰，以及產生聲明的
元件。內嵌金鑰只能證明其自身一致性，
不能證明簽發者身分或執行位置。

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

1. <strong>簽署</strong>. 收據由代理閘道使用 Ed25519 私密金鑰簽署。任何持有相應公開金鑰的人都可以離線驗證簽署。依賴方必須固定該金鑰，或從收據以外的可信登錄處取得該金鑰。任何已簽署欄位遭篡改，都會令簽署失效。

2. <strong>規範化編碼</strong>. 簽署前，收據會使用 JSON Canonicalization Scheme 序列化 (JCS，RFC 8785)。這可確保兩個實作在產生相同邏輯收據時，輸出的位元組完全一致。若沒有規範化，不同的 JSON 序列化器會為相同內容產生不同簽署。

3. <strong>雜湊鏈</strong>. 此 `previous_receipt_hash` 欄位會將每份收據連結至前一份收據。移除或重新排序收據會破壞所呈現的序列。要偵測截斷或由簽署者控制的改寫，還需要固定目前的鏈首、由獨立方見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保障：

- <strong>歸屬至某個金鑰</strong>: 此金鑰簽署了此內容。要確認機構或個人身分，需要可信的金鑰綁定。
- <strong>完整性</strong>: 簽署後內容沒有被修改。
- <strong>已驗證序列中的排序</strong>: 此收據連結至該前序收據。

## 使用 Python 產生收據

產生收據不需要專用程式庫。加密原語廣泛可用，而整套邏輯只需幾十行 Python。

實作練習會在 `code_samples/18-signed-receipts.ipynb` 中逐步講解完整流程。由原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 會記錄最新一次乾淨執行的確切筆記本雜湊、Python 環境、儲存格數目及檢查結果，而且不會更改課程已儲存的輸出。摘要版本如下：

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

這就是整個簽署流程。筆記本中的練習會逐步講解每個步驟。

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

此函式會接收一份收據及簽發者的公開金鑰，並傳回 `True` 簽署是否有效，並在 `False` 無效時傳回，包括輸入格式錯誤的情況。毋須網絡呼叫或驗證服務：取得簽發者的金鑰後，驗證完全可以在本機離線進行。惟一仍然需要的是該金鑰，而且必須從收據以外的來源取得。

要了解篡改偵測的實際效果，筆記本會逐步示範：

1. 產生有效收據，並確認其通過驗證。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並確認驗證失敗。
4. 再次篡改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

第四步值得仔細思考。該收據在內部是一致的：其簽署確實是使用收據所帶的金鑰，為其內容所作，因此使用收據內的金鑰驗證時會通過。只有使用簽發者的真實金鑰檢查時才會失敗。第二及第三步可以偵測沒有重新簽署的攻擊者；第四步則可以偵測有重新簽署的攻擊者。

這個實際示範說明收據具備防篡改能力：只要使用攻擊者沒有提供的金鑰進行驗證，任何已簽署欄位的變更都會令簽署失效。 `signature` 物件本身不屬於已簽署的位元組，因此你用來驗證的金鑰必須來自收據以外的來源。

## 為多步驟代理串連收據

單一已簽署收據可以保障一項操作；收據鏈則可以保障一連串操作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每份收據都會記錄前一份收據的雜湊。若要悄悄移除收據 2，攻擊者就必須：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (這會破壞收據 3 的簽署)；或
- 為已修改的收據 3 偽造新簽署 (這需要代理的私密金鑰).

若私密金鑰存放於硬件金鑰保險庫，而驗證者使用獨立取得的簽發者公開金鑰檢查每份收據 (已發佈的 JWK Set 或已固定的設定值)，兩種攻擊都無法在不被偵測的情況下得逞。只在每份收據內發佈金鑰並不足夠：攻擊者可以用自己的金鑰重新簽署並改為嵌入該金鑰，這就是測試樣本 `04_resigned_receipt.json`.

筆記本會逐步示範：

1. 建立由三份收據組成的鏈。
2. 驗證每份收據的 `previous_receipt_hash` 是否符合前一份收據的實際雜湊。
3. 篡改中間的一份收據，並觀察收據鏈如何在該位置準確地中斷。

這樣便可產生一條外部審計員能夠驗證的稽核軌跡，並使用其
自行固定的簽發者金鑰及鏈檢查點，而毋須信任你可修改的日誌儲存區。

## 收據可以證明的內容 (以及不能證明的內容)

這是本課最重要的一節。收據功能強大，但其效力有界限。

**收據可以證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定內容。
2. <strong>完整性</strong>: 內容自簽署後沒有被修改。
3. <strong>所呈現並經驗證序列中的排序</strong>: 此收據連結至該前序收據。

**收據不能證明:**

1. <strong>正確性</strong>: 代理所執行的操作是正確的。錯誤答案與正確答案一樣，都可以被乾淨俐落地簽署。
2. <strong>符合政策</strong>: 所參照的政策 `policy_id` 是否確實經過評估，或經檢查後是否會允許此操作。收據記錄的是所聲稱的內容，而非實際執行的政策。
3. <strong>超越金鑰本身的身分</strong>: 收據表示「此金鑰簽署了此內容」，但不表示「此人授權了此操作」。要將金鑰連結至個人或機構，需要另外的身分識別基礎設施 (例如目錄、公開金鑰登錄處等。).
4. <strong>輸入內容是否真實</strong>: 若代理收到經操控的提示並據此行動，收據會如實記錄該操作。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後產生的收據記錄其簽發者聲稱發生的事情。要證明操作已獲接納，或核對外部效果，必須取得來自實際執行者或供應商邊界的證據。
6. <strong>完整性</strong>: 缺少收據可能表示操作被阻止、遭省略、遺失或未有加入記錄。只有在經驗證的封閉集合內，缺少收據才可成為證據。
7. <strong>可信時間</strong>: 已簽署的時間戳記只能證明簽署者帶有該數值，不能證明該數值正確。可信時間需要另外的時間權威機構或經見證的檢查點。

**收據內的金鑰，不是你用來驗證的金鑰.** 這是第三點的延伸，也是唯一一處需要改變程式碼，而不只是改變理解的地方。上方範例中的 `public_key` 是為了讓範例可以獨立展示。驗證者絕不可信任它。任何人都可以取得收據、修改收據、使用自行產生的金鑰簽署，並將該金鑰嵌入其中；結果就會完美地通過自身驗證。這就是測試樣本 `04_resigned_receipt.json` 中的 `sample_receipts/`，也正是 `verify_receipt` 上方將金鑰作為引數傳入，而非從收據中讀取金鑰的原因。應從獨立來源取得簽發者的金鑰，例如下方生產環境檢查清單中的 JWK Set，或你預先固定的其他信任錨，然後使用該金鑰進行驗證。若使用從同一信封取得的金鑰來檢查簽署，只能證明信封本身一致。

這個界線有兩個重要原因：

- 它讓你了解收據的用途：即使跨越機構界線，也能令代理行為可供審計並具備防篡改能力。
- 它也讓你了解仍需哪些額外層：輸入驗證 (第 6 課)、政策執行 (以下簡要介紹)以及身分識別基礎設施 (不屬於本課範圍).

常見錯誤是以為「我們有收據」就代表「我們受到管治」。事實並非如此。收據是基礎，治理則是你在其上建立的系統。

## 將核准者的簽署綁定至確切操作

上文第三點值得獨立成節：操作收據表示「此金鑰簽署了此內容」，絕不表示「某人已授權此操作」。對於高風險操作 (退款、刪除、電匯)，可透過另外的核准者簽署綁定確切操作。將該金鑰連結至某個人，以及確認該人當時在場，仍是另外的責任。

後續筆記本 `code_samples/human-authorization-receipts.ipynb` 加入了第二種收據類型， `human.approval.v1`其信封格式與本課的收據相同 (一種具型別的內容，以 Ed25519 對其規範化 JCS 位元組進行簽署，而 `signature` 物件不屬於已簽署的位元組)。核准者金鑰會簽署 <strong>完整的規範化操作及其摘要</strong>; 代理金鑰會簽署一項聲明，其中帶有 <strong>相同的操作摘要</strong> 以及一個 `parent_approval_ref`，即核准的 `receipt_hash` ，與你在上方建立的鏈中所用的慣例相同。某個 `previous_receipt_hash` 會使用 `verify_chain` 逐一檢查兩份項目 <strong>分開固定的金鑰登錄處</strong> (核准者金鑰與代理金鑰)，因此程式碼路徑共用，但授權方始終分開。

謹慎地說，這項特性所帶來的好處是： *已固定的核准者金鑰簽署了這項確切的
操作，而代理金鑰其後簽署了一項載有相同操作摘要的聲明.*
這是有用的證據，但本身並不能證明操作已執行。要
控制執行，還必須在實際執行者邊界保留並只使用一次確切的核准；
供應商結果不明時，必須維持不明狀態，而非
盲目重試。筆記本中的拒絕測試樣本會測試收據鏈層：

- 篡改、混淆代理、任一方的偽造金鑰，以及格式錯誤的輸入；
- <strong>授權已失效</strong>: 簽署仍然有效，但因政策版本已變更、核准者金鑰已從固定的登錄處輪替移除，或核准在提供的驗證時間之前已過期，因此仍被拒絕；
- <strong>摘要替換</strong>: 一份有效簽署的操作收據指向一項 <em>真實的</em> 核准，但該核准綁定的是一項 <em>不同的</em> 規範化操作。

每種失敗都會以不同原因拒絕，因此審計員檢視拒絕結果時，能分辨是授權已失效，還是所聲稱的操作已變更。驗證是唯讀且可重複執行的：不會使用核准，也不會呼叫供應商。獨立的執行者仍需要持久且原子的重放防護，以及明確的成功、失敗和結果不明狀態。人類核准收據是本課定義的教學組合，並非由 `draft-farley-acta-signed-receipts`.

## 生產環境參考資料

本課程中的 Python 程式碼刻意保持精簡，讓你可以逐行閱讀，並準確理解每一步的作用。在正式環境中，你有兩個選擇：

1. **直接使用密碼學原語.** 你在上文看到的 50 行程式碼足以應付不少用途。PyNaCl (Ed25519) 以及 `jcs` 套件 (標準化 JSON) 都是維護良好並經過審核的程式庫。

2. **使用正式環境適用的收據程式庫.** 有多個開源專案以相同模式實作，並提供額外功能 (金鑰輪換、批次驗證、JWK Set 發佈、與政策引擎整合):
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 及簽署範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本課程中的扁平式教學收據有別於草案中的 `{payload, signature}` 信封格式，並非聲稱符合該草案的實作。該草案發佈了一套共用符合性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 供採用其線上格式的實作使用。
   - Microsoft Agent Governance Toolkit 將收據與以 Cedar 為基礎的政策決策結合；請參閱該儲存庫中的教學 33，了解端到端範例。
   - 這些 `protect-mcp` (npm) 及 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署及離線驗證實作，旨在為任何 MCP 伺服器加入具防篡改能力的稽核追蹤記錄，包括一種等待共同簽署的流程：暫停的動作會產生與該動作摘要綁定的核准收據 (在桌面流程中由 WebAuthn 支援)，與上文人類授權筆記本中的核准收據模式相同。
   - 這款 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 及 CrewAI；亦包括已發佈的交叉驗證測試向量，以及透過以下項目貢獻的合規對照表： [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確的結果不確定處理流程。其框架介面卡將收據視為必要證據，而非外部效果已發生的證明。

自行開發還是使用程式庫，這個選擇與自行編寫 JWT 程式庫還是使用經測試的程式庫相似：兩種做法都合理；程式庫可節省時間並縮小稽核範圍；從零開始則會迫使你了解每個原語。本課程教授從零開始的做法，讓你為兩種選擇打好基礎。

## 知識測驗

在進行實作練習前，先測試你對內容的理解。

**1. 收據使用代理程式的 Ed25519 私密金鑰簽署。稽核員只有公鑰。稽核員能否離線驗證收據?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公鑰及已簽署的位元組。
稽核員仍須獨立於收據取得並固定所接受的公鑰。
建立該信任設定後，便不需要呼叫網絡。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱該收據受較寬鬆的政策管治。簽章是針對原始承載資料計算的。驗證時會有甚麼結果?**

<details>
<summary>答案</summary>

驗證會失敗。簽章是根據原始承載資料的標準化位元組計算；修改任何承載資料欄位都會改變這些位元組，令簽章失效。攻擊者需要私密金鑰才能產生新的有效簽章，但他們並沒有該金鑰。
</details>

**3. 為甚麼收據包含一個 `tool_args_hash` 和一個 `result_hash` ，而不是原始引數及結果?**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在會洩漏原始內容 (個人識別資料、商業數據) 構成問題的環境中封存或傳送。雜湊可令收據保持精簡並保護內容私隱；稽核員會驗證雜湊是否與另行儲存的實際內容副本相符。第二，雜湊的大小固定；無論輸入及輸出有多大，包含雜湊的收據大小都會受到限制。
</details>

**4. 收據中的 `previous_receipt_hash` 欄位會將每張收據連結至其前一張收據。如果攻擊者悄悄刪除鏈中間的一張收據，哪些內容會失效?**

<details>
<summary>答案</summary>

所有位於被刪除收據之後的收據。它們的 `previous_receipt_hash` 欄位將不再符合實際鏈結 (因為它們所引用的收據已不存在，或鏈現在指向另一張前置收據)。要隱藏這次刪除，攻擊者必須重新簽署所有後續收據，這需要發行者的私密金鑰。使用任何其他金鑰重新簽署，都無法通過以發行者金鑰進行的檢查。
</details>

**5. 收據順利通過驗證。這是否證明代理程式的動作正確、合理，或符合政策?**

<details>
<summary>答案</summary>

否。在公鑰已固定且鏈結脈絡明確的情況下，有效收據可證明簽章歸屬、
內容完整性，以及與所呈交前置收據的連結。它並不能證明
動作正確或已執行、政策曾經過評估、時間戳記受到
信任，亦不能證明記錄集完整。這是本課程中最重要的界線。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **部分 1**: 簽署你的第一張收據並驗證它。
2. **部分 2**: 篡改收據，並觀察驗證失敗。
3. **部分 3**: 建立由三張收據組成的鏈，並驗證鏈的完整性。
4. **部分 4**: 將此模式應用於使用 Microsoft Agent Framework 建立的代理程式：為工具呼叫加入收據簽署，然後獨立驗證收據。

**進階挑戰 1:** 按照你選擇的方式，為收據結構描述新增欄位 (例如用於追蹤的請求 ID)，更新標準化簽署邏輯以納入該欄位，並確認收據仍可在驗證時往返處理。然後在簽署後修改該欄位，並確認驗證失敗。這會促使你理解標準化編碼中的每個位元組如何構成簽章。

**進階挑戰 2:** 將兩張收據以 SHA-256 計算雜湊 (並按確定的次序串接它們的標準化位元組) 然後在簽署前，將所得摘要嵌入第三張收據作為新欄位。驗證三張收據仍可往返處理。你剛剛建立了一個單步包含證明：任何持有第三張收據的人，都可以證明前兩張收據在其簽署時已存在，而無須披露其內容。這就是選擇性披露收據大規模使用的模式 (Merkle 承諾，RFC 6962).

## 總結

密碼學收據為 AI 代理程式提供以下特點的稽核追蹤記錄：

- <strong>在已固定的信任基礎上獨立驗證</strong>: 持有已接受公鑰及已簽署位元組的一方，無須依賴服務即可進行驗證。
- <strong>具備防篡改能力</strong>: 任何修改都會令簽章失效。
- <strong>可攜</strong>: 收據是小型 JSON 檔案；可在任何地方封存、傳送及驗證。
- <strong>符合標準</strong>: 以 Ed25519 (RFC 8032)、JCS (RFC 8785)及 SHA-256 為基礎，這些原語均已廣泛部署。

它們不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身份基礎設施。它們是這些層面的
基礎。在受規管或涉及多個機構的工作流程中，收據可讓稽核員根據其自身的
信任設定，獨立核查發行者的具體聲明。

最重要的要點：收據只能證明某個特定金鑰簽署了特定
內容。除非另有時間證明，隨附的時間戳記只是簽署者的聲明。
收據不能證明其內容屬實、某項動作已執行，亦不能證明
記錄集完整。務必清楚區分這些事項。

## 正式環境檢查清單

當你準備好從本課程進階至在真實環境中部署由收據簽署的代理程式時：

- [ ] **將簽署金鑰移離開發人員的手提電腦.** 使用 Azure Key Vault、AWS KMS 或硬件安全模組。用於簽署收據的私密金鑰絕不可存放在原始碼管理系統，亦不可在應用程式機器上以純文字形式儲存。
- [ ] **建立驗證方的金鑰信任.** 透過 JWK Set 或登記冊發佈金鑰，然後讓依賴方在各張收據以外固定已接受的發行者身份、金鑰集及輪換政策。僅有內嵌金鑰並不足以建立信任錨點。
- [ ] **在外部錨定鏈結.** 定期將最新的鏈頭雜湊寫入透明日誌 (例如 Sigstore Rekor、RFC 3161 時間戳記授權機構，或第二個內部系統) 讓外部人士可以確認「這條鏈在該時刻已存在」。
- [ ] **以不可變方式儲存收據.** 僅限附加的 Blob 儲存 (例如設有不可變政策的 Azure Storage、AWS S3 Object Lock) 可防止內部人士在儲存層重寫歷史記錄。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請規劃收據數量增長 (每張收據約為 ~500 位元組；每天進行 10K 次呼叫的代理程式會產生 ~每年 1.8 GB).
- [ ] **記錄收據無法涵蓋的事項.** 收據可證明歸屬、完整性及次序。你的操作手冊應明確列出還需要哪些額外控制措施 (例如輸入驗證、政策強制執行、速率限制、身份基礎設施) 與收據一同構成你的管治措施。

### 對保障 AI 代理程式安全有更多疑問？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 與其他學員交流、參加辦公時間，並獲解答有關 AI 代理程式的問題。

## 本課程以外

本課程涵蓋單張收據簽署及雜湊鏈式序列。隨着你的管治措施日漸成熟，你可能會接觸到由相同原語組合而成的幾種進階模式：

- **選擇性披露.** 當收據的欄位各自獨立提交承諾 (採用 RFC 6962 風格的 Merkle 樹)，你便可以向指定稽核員披露特定欄位，並證明其餘欄位未被更改，而不必公開這些欄位。當同一張收據既要滿足要求完整性的全面稽核 (要求完整性) 又要符合 GDPR 等資料最少化規例 (要求稽核員只查看必要資料).
- **收據撤銷.** 如果簽署金鑰遭到入侵，你需要一種方法，將該金鑰在某個時間點之後簽署的所有收據標記為不可信。標準模式包括：使用有效期短的簽署金鑰並發佈撤銷清單，或在透明日誌中加入撤銷項目。
- **雙方 / 分拆簽章收據.** 部分實作會將已簽署承載資料分成執行前 (`authorization_*`) 及執行後 (`result_*`) 兩部分，並各自獨立簽署；當授權決策與觀察到的結果由不同參與者產生，或在不同時間產生時，這種做法十分有用。這可在本課程教授的收據格式之上以累加方式組合。
- **承載資料組合.** 收據會封存你放入其中的任何位元組 `result_hash`。真實世界的承載資料通常比單一工具呼叫結果更豐富：決策前的推理 (模型預測、考慮過的選項、證據及其完整性、風險狀況、問責鏈、閘門結果) 都可以放在承載資料內，並由單張收據封存。這樣既能保持收據格式精簡，也能讓承載資料結構描述按不同領域演進。
- **跨實作符合性.** 相同收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 可使用共用測試向量進行交叉驗證。如果你自行建立實作，透過已發佈的測試向量進行驗證，可確認線上格式相容性。
- **遷移至後量子密碼.** Ed25519 目前已廣泛部署，但不具備抗量子能力。單靠 `alg` 標籤並不代表已完成遷移：設定檔必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、依賴方政策、防降級能力及過渡語義。在聲稱相容之前，請規劃並使用共用測試向量測試雙重簽章過渡方案。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數碼簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a> (選擇性披露收據使用的 Merkle 樹建構方式)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教學 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作符合性測試向量</a> 適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課程

[建立本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->