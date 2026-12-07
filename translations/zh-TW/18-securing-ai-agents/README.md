[觀看課程影片：使用密碼學收據保護 AI 代理程式](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片和縮圖將由 Microsoft 內容團隊在合併後加入，比照第 14 / 15 課的格式。)_

# 使用密碼學收據保護 AI 代理程式

## 簡介

本課將涵蓋：

- 為什麼 AI 代理程式的稽核軌跡對合規、偵錯和信任至關重要。
- 什麼是密碼學收據，以及它與未簽署的日誌項目有何不同。
- 如何使用純 Python 為代理程式的工具呼叫產生已簽署的收據。
- 如何離線驗證收據並偵測竄改。
- 如何串接收據，使移除或重新排序任何一筆收據都會破壞收據鏈。
- 收據能證明什麼，以及明確無法證明什麼。

## 學習目標

完成本課後，您將知道如何：

- 辨識促使代理程式動作需要密碼學來源證明的失效模式。
- 對標準化的 JSON 酬載產生 Ed25519 簽署的收據。
- 僅使用簽署者的公開金鑰獨立驗證收據。
- 對修改過的收據重新執行驗證，以偵測竄改。
- 建立以雜湊串接的收據序列，並說明收據鏈的重要性。
- 辨識收據能證明的事項 (歸屬、完整性、順序) 與無法證明的事項之間的界線 (動作是否正確、原則是否健全).

## 問題：代理程式的稽核軌跡

假設您已為 Contoso Travel 部署了一個 AI 代理程式。該代理程式會讀取客戶要求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上個季度，代理程式處理了 50,000 筆預訂。

今天，一位稽核員前來，提出一個簡單的問題：「讓我看看你的代理程式做了什麼。」

您交出日誌檔案。稽核員看過後，提出了更棘手的問題：「我怎麼知道這些日誌沒有被修改過？」

這就是稽核軌跡問題。目前大多數代理程式部署都仰賴：

- <strong>應用程式日誌</strong>: 由代理程式本身寫入，任何能存取檔案系統的人都可以修改。
- <strong>雲端日誌服務</strong>: 在平台層級可顯示竄改痕跡，但前提是稽核員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適合記錄資料庫變更，但不適合記錄任意工具呼叫。

這些方式都無法在不要求稽核員信任某一方的情況下回答其問題 (您、您的雲端供應商或資料庫廠商)。對內部使用而言，這種信任通常可以接受；但對受監管的工作負載 (金融、醫療或任何受歐盟 AI 法案規範的工作負載)而言，就不可以。

密碼學收據透過讓已簽署的陳述可供獨立
驗證，縮小了這個問題的範圍。稽核員仍需要透過帶外途徑取得信任簽署金鑰及
產生該陳述的元件的理由。嵌入的金鑰只能證明內容自洽，
不能證明簽發者身分或強制執行機制的部署位置。

## 什麼是密碼學收據？

收據是一個 JSON 物件，記錄代理程式的動作，並以數位簽章簽署。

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

其中有三個關鍵特性：

1. <strong>簽章</strong>. 收據由代理程式的閘道使用 Ed25519 私密金鑰簽署。任何持有對應公開金鑰的人都可以離線驗證簽章。信賴該收據的一方必須釘選該金鑰，或從收據以外的受信任登錄表取得金鑰。竄改任何已簽署的欄位都會使簽章失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON 標準化方案 (JCS，RFC 8785)進行序列化。這可確保兩個實作產生邏輯上相同的收據時，輸出在位元組層級完全一致。若沒有標準化，不同的 JSON 序列化程式可能會對相同內容產生不同的簽章。

3. <strong>雜湊串接</strong>. 其中的 `previous_receipt_hash` 欄位將每筆收據連結至前一筆收據。移除或重新排序收據會破壞所呈現的序列。若要偵測截斷或由簽署者控制的改寫，還需要釘選目前的收據鏈鏈首、經獨立見證的檢查點，或經驗證的封閉集合承諾。

這些特性共同提供三項保證：

- <strong>歸屬至金鑰</strong>: 此金鑰簽署了此內容。若要確認組織或個人身分，則需要可信任的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後未曾變更。
- <strong>已驗證序列中的順序</strong>: 此收據連結至該前一筆收據。

## 使用 Python 產生收據

您不需要特殊程式庫就能產生收據。密碼學基本運算廣泛可用，而相關邏輯只需要幾十行 Python 程式碼。

位於 `code_samples/18-signed-receipts.ipynb` 的實作練習會逐步介紹完整流程。受原始碼版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 記錄了最近一次乾淨執行的確切筆記本雜湊值、Python 環境、儲存格數量和檢查結果，且不會變更課程儲存的輸出。以下是摘要：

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

以上就是完整的簽署流程。筆記本中的練習會逐步介紹每個步驟。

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

此函式接受收據和簽發者的公開金鑰，若簽章有效則傳回 `True` ，否則傳回 `False` ，包括輸入格式錯誤的情況。不需要網路呼叫或驗證服務：只要持有簽發者的金鑰，驗證就能完全在本機離線進行。但仍需要從收據本身以外的來源取得該金鑰。

若要實際了解竄改偵測，筆記本會逐步示範：

1. 產生有效的收據並確認驗證成功。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，觀察驗證失敗。
4. 再次竄改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰嵌入收據。

第 4 步值得仔細思考。該收據在內部是自洽的：其簽章對其內容及所攜帶的金鑰而言是真實有效的，因此使用內含金鑰驗證時會通過。只有使用簽發者的真正金鑰檢查時才會失敗。第 2 和第 3 步可抓出沒有重新簽署的攻擊者；第 4 步則可抓出重新簽署的攻擊者。

這實際示範了收據能顯示竄改痕跡：只要使用非攻擊者提供的金鑰進行驗證，對任何已簽署欄位的變更都會使簽章失效。 `signature` 物件本身不在已簽署的位元組範圍內，因此驗證所用的金鑰必須來自收據以外的來源。

## 為多步驟代理程式串接收據

單筆已簽署收據保護一個動作；收據鏈則保護一連串動作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每筆收據都會記錄前一筆收據的雜湊值。若要在不被察覺的情況下移除收據 2，攻擊者必須：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (這會使收據 3 的簽章失效)，或
- 對修改過的收據 3 偽造新簽章 (這需要代理程式的私密金鑰).

如果私密金鑰存放在硬體金鑰保存庫中，且驗證者使用獨立取得的簽發者公開金鑰檢查每筆收據 (例如已公開的 JWK Set 或釘選的設定值)，那麼這兩種攻擊都無法在不被偵測的情況下成功。僅在每筆收據中公布金鑰並不足夠：攻擊者可以使用自己的金鑰重新簽署，並改為嵌入該金鑰，這就是測試案例 `04_resigned_receipt.json`.

筆記本會逐步示範：

1. 建立包含三筆收據的收據鏈。
2. 驗證每筆收據的 `previous_receipt_hash` 是否與前一筆收據的實際雜湊值相符。
3. 竄改中間的一筆收據，觀察收據鏈在該處中斷。

如此一來，您就能產生稽核軌跡，讓外部稽核員使用其
自行釘選的簽發者金鑰和收據鏈檢查點進行驗證，而不必信任您可變動的日誌儲存區。

## 收據能證明什麼 (以及不能證明什麼)

這是本課最重要的部分。收據功能強大，但其能力仍有界限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定酬載。
2. <strong>完整性</strong>: 酬載自簽署後未曾變更。
3. <strong>所呈現且已驗證的序列中的順序</strong>: 此收據連結至該前一筆收據。

**收據無法證明:**

1. <strong>正確性</strong>: 代理程式採取的動作是否正確。錯誤答案和正確答案一樣，都可以順利簽發收據。
2. <strong>原則合規性</strong>: 無法證明 `policy_id` 中引用的原則確實經過評估，也無法證明若進行檢查，該原則會允許此動作。收據記錄的是聲稱的內容，而非實際強制執行的內容。
3. <strong>金鑰以外的身分</strong>: 收據表示「此金鑰簽署了此內容」，而不是「此人授權了此動作」。將金鑰與個人或組織連結，需要額外的身分識別基礎設施 (例如目錄、公開金鑰登錄表等).
4. <strong>輸入的真實性</strong>: 如果代理程式收到遭操弄的提示並據此行動，收據會忠實記錄該動作。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或實際影響</strong>: 呼叫後的收據記錄其簽發者聲稱發生的事項。若要證明動作已獲准或核對外部影響，必須取得實際執行者或供應商邊界的證據。
6. <strong>完整涵蓋性</strong>: 缺少收據可能表示動作遭封鎖、被省略、遺失或未受監測。只有在經驗證的封閉集合內，缺失才可作為證據。
7. <strong>可信時間</strong>: 已簽署的時間戳記只能證明簽署者包含了該值，不能證明該值正確。可信時間需要獨立的時間授權機構或經見證的檢查點。

**收據中的金鑰不是用來驗證的金鑰.** 這是第 3 點的延伸，也是這項區別不僅要改變您的理解，還必須改變程式碼的關鍵所在。上方範例中的 `public_key` 是為了讓範例自成一體而提供的。驗證者絕不能信任它。任何人都可以取得收據、修改內容、使用自己產生的金鑰簽署，再嵌入該金鑰；產生的收據使用自身金鑰驗證時會完全通過。這就是 `04_resigned_receipt.json` 中的測試案例 `sample_receipts/`，也是為什麼 `verify_receipt` 在上方範例中將金鑰作為引數，而不是從收據中讀取。請從下方「正式環境檢查清單」中的 JWK Set 或其他事先釘選的信任錨點，獨立取得簽發者的金鑰，並用它進行驗證。使用與收據置於同一封裝中的金鑰檢查簽章，只能證明該封裝自洽。

這條界線之所以重要，有兩個原因：

- 它說明收據的用途：讓代理程式行為可受稽核、可顯示竄改痕跡，即使跨越組織邊界也一樣。
- 它說明您仍需要哪些額外層次：輸入驗證 (第 6 課)、原則強制執行 (下文簡要介紹)，以及身分識別基礎設施 (不在本課範圍內).

常見的錯誤是認為「我們有收據」就代表「我們有治理」。事實並非如此。收據是基礎，治理則是建立在其上的系統。

## 將核准者的簽章綁定至確切動作

上面的第 3 點值得單獨討論：動作收據表示「此金鑰簽署了此內容」，絕不代表「某人授權了此動作」。對於高風險動作 (退款、刪除、電匯)，可使用獨立的核准者簽章綁定確切動作。將該金鑰連結至特定人員及檢查該人員是否在場，仍是另外的責任。

後續的筆記本 `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據， `human.approval.v1`，其封裝格式與本課收據相同 (具型別的酬載，以其標準化 JCS 位元組使用 Ed25519 簽署，且 `signature` 物件位於已簽署的位元組範圍之外)。核准者金鑰簽署 <strong>完整的標準化動作及其摘要</strong>; 代理程式金鑰則簽署一項聲明，其中包含 <strong>相同的動作摘要</strong> 以及 `parent_approval_ref`，也就是核准的 `receipt_hash` ，其慣例與您在上方建立的收據鏈中的 `previous_receipt_hash` 相同。單一的 `verify_chain` 會依循 <strong>分別釘選的金鑰登錄表</strong> (核准者金鑰與代理程式金鑰)逐一檢查兩項構件，因此程式碼路徑共用，授權方卻始終分開。

謹慎陳述，這能提供的特性是： *已釘選的核准者金鑰簽署了這個確切的
動作，而代理程式金鑰之後簽署了一份包含相同動作摘要的陳述.*
這是有用的證據，但本身不足以證明動作已執行。若要
控制執行，還必須在實際執行者邊界預留該確切核准，並確保只消耗一次；
供應商結果未知時，必須維持未知狀態，而不是
盲目重試。筆記本中的拒絕測試案例會測試收據鏈層：

- 竄改、混淆代理人、任一方的偽造金鑰，以及格式錯誤的輸入；
- <strong>授權已過時</strong>: 簽章雖仍可通過驗證，卻因原則版本已變更、核准者金鑰已輪替移出釘選的登錄表，或核准已在指定驗證時間之前過期而遭拒；
- <strong>摘要替換</strong>: 一筆簽章有效的動作收據指向一個 <em>真實的</em> 核准，但該核准綁定的是 <em>不同的</em> 標準化動作。

每種失敗都會以不同原因拒絕，因此稽核員查看拒絕結果時，可以分辨是授權已過時，還是聲稱的動作已變更。驗證是唯讀且可重複的：它不會消耗核准或呼叫供應商。獨立的執行者需要持久且具原子性的重播防護，並明確區分成功、失敗及不確定的結果。人工核准收據是本課定義的教學用組合，並非下列項目所定義的收據類型： `draft-farley-acta-signed-receipts`.

## 正式環境參考資料

本課程中的 Python 程式碼刻意保持精簡，讓你可以逐行閱讀，並確切了解每一步發生的事。在正式環境中，你有兩種選擇：

1. **直接以密碼學原語為基礎建置。** 上面看到的 50 行程式碼已足以應付許多使用情境。PyNaCl (Ed25519) 和 `jcs` 套件（canonical JSON）都是維護良好且經過稽核的程式庫。

2. **使用正式環境適用的收據程式庫。** 有幾個開放原始碼專案以相同模式實作，並提供額外功能（金鑰輪替、批次驗證、JWK Set 發布、與政策引擎整合）：
   - 簽署流程採用獨立 IETF Internet-Draft 中的 JCS 和簽章範圍慣例（[`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，修訂版 02）。本課程的扁平教育用途收據與草案的 `{payload, signature}` 封套不同，且不宣稱符合該規範。該草案發布了共用的符合性測試套件（[agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)），供以其線路格式為目標的實作使用。
   - Microsoft Agent Governance Toolkit 會將收據與以 Cedar 為基礎的政策決策組合；如需端對端範例，請參閱該儲存庫中的教學課程 33。
   - `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署和離線驗證實作，適用於為任何 MCP 伺服器加上防竄改稽核軌跡，包括暫停動作會發出與動作摘要繫結之核准收據的待共同簽署流程（桌面流程以 WebAuthn 為基礎），這與上方人工授權筆記本採用的核准收據模式相同。
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 以 Python 提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 和 CrewAI，包含已發布的交叉驗證測試向量，以及透過 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) 貢獻的合規對應資料。
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作執行強制層：可離線驗證的核准收據、固定的 WebAuthn 或法定人數授權、在執行器邊界的一次性使用，以及明確的不確定結果處理路徑。其框架介接器將收據視為必要證據，而非外部效果已發生的證明。

自行實作或使用程式庫的抉擇，類似於自行撰寫 JWT 程式庫或使用經過測試的程式庫：兩者都合理；程式庫能節省時間並減少稽核範圍；從頭實作則能迫使你了解每個原語。本課程教你從頭實作的方式，讓你為這兩種選擇打好基礎。

## 知識檢核

在進入實作練習之前，先測試你對內容的理解。

**1. 收據是使用代理程式的 Ed25519 私密金鑰簽署的。稽核人員只有公開金鑰。稽核人員可以離線驗證收據嗎？**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公開金鑰和已簽署的位元組。
稽核人員仍須獨立於收據取得並固定受信任的公開金鑰。
建立該信任設定後，不需要進行網路呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，謊稱該收據受較寬鬆的政策管轄。簽章是針對原始承載內容產生的。驗證時會發生什麼事？**

<details>
<summary>答案</summary>

驗證會失敗。簽章是針對原始承載內容的標準化位元組計算而得；修改任何承載欄位都會改變這些位元組，導致簽章無效。攻擊者需要私密金鑰才能產生新的有效簽章，但他們並沒有該金鑰。
</details>

**3. 為什麼收據包含 `tool_args_hash` 和 `result_hash`，而不是原始引數和結果？**

<details>
<summary>答案</summary>

有兩個原因。第一，收據可能需要在洩漏原始內容（個人識別資訊、業務資料）會造成問題的環境中封存或傳輸。雜湊可讓收據保持精簡並保護內容隱私；稽核人員可驗證雜湊是否符合另行儲存的實際內容副本。第二，雜湊具有固定大小；無論輸入和輸出有多大，使用雜湊的收據大小都有限。
</details>

**4. `previous_receipt_hash` 欄位會將每份收據連結至其前一份收據。如果攻擊者悄悄刪除鏈結中間的一份收據，哪些部分會失效？**

<details>
<summary>答案</summary>

被刪除收據之後的每一份收據都會失效。它們的 `previous_receipt_hash` 欄位不再符合實際鏈結（因為它們參照的收據已不存在，或鏈結現在指向不同的前一份收據）。若要隱瞞刪除，攻擊者必須重新簽署所有後續收據，這需要簽發者的私密金鑰。使用任何其他金鑰重新簽署，在以簽發者的金鑰檢查時都會失敗。
</details>

**5. 收據順利通過驗證。這能證明代理程式的動作正確、合理，或符合政策嗎？**

<details>
<summary>答案</summary>

不能。在固定金鑰和鏈結脈絡的前提下，有效收據能證明簽章歸屬、
內容完整性，以及與所提供前一份收據的連結。它不會證明該動作正確或已執行、
政策已經過評估、時間戳記可信，或記錄集完整。這是本課程最重要的界線。

</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**：簽署你的第一份收據並進行驗證。
2. **第 2 部分**：竄改收據並觀察驗證失敗。
3. **第 3 部分**：建立由三份收據組成的鏈結，並驗證鏈結完整性。
4. **第 4 部分**：將此模式套用至以 Microsoft Agent Framework 建置的代理程式：在工具呼叫外包裝收據簽署，然後獨立驗證收據。

<strong>延伸挑戰 1：</strong>使用你自行選擇的額外欄位擴充收據結構描述（例如，用於追蹤的要求 ID），更新標準化簽署邏輯以納入該欄位，並確認收據仍可經由驗證往返處理。接著，在簽署後修改該欄位，並確認驗證失敗。這會迫使你了解標準化編碼中的每個位元組如何構成簽章。

<strong>延伸挑戰 2：</strong>將兩份收據進行 SHA-256 雜湊（以確定性順序串接其標準化位元組），並在簽署第三份收據之前，將產生的摘要嵌入為新欄位。確認三份收據仍都能往返驗證。你剛剛建立了一份單步包含證明：持有第三份收據的任何人都能證明前兩份收據在簽署時已存在，而無須揭露其內容。選擇性揭露收據會大規模運用此模式（Merkle 承諾、RFC 6962）。

## 結論

密碼學收據為 AI 代理程式提供下列稽核軌跡：

- <strong>可在固定信任條件下獨立驗證</strong>：持有受信任公開金鑰和已簽署位元組的一方，不必依賴服務即可完成驗證。
- <strong>可偵測竄改</strong>：任何修改都會使簽章失效。
- <strong>可攜性高</strong>：收據是小型 JSON 檔案，可在任何地方封存、傳輸及驗證。
- <strong>符合標準</strong>：以 Ed25519 (RFC 8032)、JCS (RFC 8785) 和 SHA-256 為基礎，這些原語皆已廣泛部署。

收據並不能取代輸入驗證、政策執行、執行器准入、結果證據、
完整性控制或身分基礎架構。收據是這些層的基礎。在受監管或多組織工作流程中，
收據能讓稽核人員根據自己的信任設定，獨立檢查特定
簽發者聲明。

最重要的重點：收據能證明特定金鑰簽署了特定
內容。除非另有時間戳記證明，否則附帶的時間戳記只是簽署者的聲明。
收據不能證明其內容為真、動作已執行，或
記錄集完整。務必清楚區分這些概念。

## 正式環境檢查清單

準備好從本課程邁向在真實環境中部署以收據簽署的代理程式時：

- [ ] **將簽署金鑰移出開發人員的筆記型電腦。** 使用 Azure Key Vault、AWS KMS 或硬體安全模組。用來簽署收據的私密金鑰絕不能存放在原始程式碼控制中，也不能以純文字形式存放在應用程式機器上。
- [ ] **建立驗證者金鑰信任機制。** 透過 JWK Set 或登錄表發布金鑰，然後讓依賴方在個別收據之外固定受接受的簽發者身分、金鑰集和輪替政策。只有內嵌金鑰並不足以作為信任錨點。
- [ ] **將鏈結錨定於外部。** 定期將最新的鏈結首端雜湊寫入透明日誌（Sigstore Rekor、RFC 3161 時間戳記授權機構，或第二個內部系統），讓外部人員能確認「這條鏈結在這個時間點已存在」。
- [ ] **以不可變方式儲存收據。** 僅限附加的 Blob 儲存體（啟用不可變性原則的 Azure Storage、AWS S3 Object Lock）可防止內部人員在儲存層竄改歷史記錄。
- [ ] **決定保留期限。** 許多合規制度要求保留多年。請為收據成長做好規劃（每份收據約為 500 位元組；每天呼叫 10K 次的代理程式每年會產生約 1.8 GB）。
- [ ] **記錄收據未涵蓋的事項。** 收據能證明歸屬、完整性和順序。你的作業手冊應明確列出在治理措施中與收據搭配的其他控制項（輸入驗證、政策執行、速率限制、身分基礎架構）。

### 還有更多關於保護 AI 代理程式的疑問嗎？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)，與其他學習者交流、參加辦公時間，並獲得 AI 代理程式相關問題的解答。

## 本課程之外

本課程涵蓋單一收據簽署和雜湊鏈結序列。同樣的原語也能組合成幾種更進階的模式，隨著治理措施日益成熟，你可能會遇到這些模式：

- **選擇性揭露。** 當收據欄位各自獨立承諾（採用 RFC 6962 風格的 Merkle 樹）時，你可以向特定稽核人員揭露特定欄位，並證明其餘欄位未經變更，而不必揭露這些欄位。當同一份收據必須同時滿足完整稽核（要求完整性）和 GDPR 等資料最小化法規（要求稽核人員只查看必要資訊）時，此作法很有用。
- **收據撤銷。** 如果簽署金鑰遭到入侵，你需要有方法將該金鑰簽署的所有收據標記為從某個時間點起不再受信任。常見模式包括：使用效期較短的簽署金鑰並發布撤銷清單，或使用含有撤銷項目的透明日誌。
- **雙邊／分離簽章收據。** 某些實作會將已簽署的承載內容分成執行前（`authorization_*`）和執行後（`result_*`）兩部分，並分別簽署；當授權決策和觀察到的結果由不同參與者或在不同時間產生時，這種做法很有用。這可以累加在本課程所教的收據格式之上。
- **承載內容組合。** 收據會封存你放入 `result_hash` 的任何位元組。真實世界的承載內容通常比單一工具呼叫結果更豐富：決策前推理（模型預測、考量的選項、證據及其完整性、風險狀態、問責鏈結、關卡結果）都可以放在承載內容中，並由單一收據封存。這讓收據格式保持精簡，同時允許承載內容結構描述依不同領域演進。
- **跨實作符合性。** 多個獨立實作以相同收據格式（Python、TypeScript、Rust、Go）透過共用測試向量進行交叉驗證。如果你自行建置實作，使用已發布的測試向量進行驗證，即可確認線路相容性。
- **後量子遷移。** Ed25519 目前已廣泛部署，但不具抗量子能力。僅有 `alg` 標籤並不代表完成遷移：設定檔必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、依賴方政策、降級攻擊抵抗能力和轉換語意。在宣稱相容之前，請先針對共用測試向量規劃並測試雙重簽章轉換。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/ai-studio/responsible-use-of-ai-overview" target="_blank">負責任 AI 概覽 (Azure AI)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數位簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a>（選擇性揭露收據所使用的 Merkle 樹建構方式）
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教學課程 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作符合性測試向量</a>，適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 說明文件</a>（Python 中的 Ed25519）

## 上一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->