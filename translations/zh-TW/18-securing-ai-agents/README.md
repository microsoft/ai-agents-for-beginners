[觀看課程影片：使用密碼學收據保護 AI 代理程式](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(課程影片與縮圖將由 Microsoft 內容團隊在合併後補上，遵循第 14 / 15 課的模式。)_

# 使用密碼學收據保護 AI 代理程式

## 簡介

本課將涵蓋：

- 為什麼 AI 代理程式的稽核軌跡對法規遵循、偵錯與信任至關重要。
- 什麼是密碼學收據，以及它與未簽章的日誌項目有何不同。
- 如何使用純 Python 為代理程式的工具呼叫產生已簽章的收據。
- 如何離線驗證收據並偵測竄改。
- 如何將收據串成鏈，使移除或重新排序收據都會破壞鏈結。
- 收據能證明什麼，以及明確無法證明什麼。

## 學習目標

完成本課後，您將知道如何：

- 辨識促使代理程式動作需要密碼學來源證明的各種失效情境。
- 針對標準化 JSON 承載資料產生 Ed25519 簽章收據。
- 僅使用簽署者的公開金鑰獨立驗證收據。
- 對遭修改的收據重新執行驗證，以偵測竄改。
- 建立以雜湊串鏈的收據序列，並說明鏈結的重要性。
- 辨識收據所能證明的事項 (歸屬、完整性、順序) 與無法證明的事項之間的界線 (動作的正確性、原則的妥當性).

## 問題：代理程式的稽核軌跡

假設您已為 Contoso Travel 部署了一個 AI 代理程式。該代理程式會讀取客戶需求、呼叫航班 API 查詢選項，並代表客戶預訂座位。上一季，代理程式處理了 50,000 筆訂位。

今天一位稽核員來訪，問了一個簡單的問題：「讓我看看您的代理程式做了什麼。」

您交出日誌檔案。稽核員看過之後，又提出一個更棘手的問題：「我怎麼知道這些日誌沒有被修改過？」

這就是稽核軌跡問題。目前多數代理程式部署仰賴：

- <strong>應用程式日誌</strong>: 由代理程式本身寫入，任何能存取檔案系統的人都可以修改。
- <strong>雲端日誌服務</strong>: 可在平台層級顯示竄改痕跡，但前提是稽核員信任平台營運者。
- <strong>資料庫交易日誌</strong>: 適合記錄資料庫變更，但不適合任意工具呼叫。

這些方式都無法在不要求稽核員信任某人的情況下回答其問題 (您、您的雲端服務供應商或資料庫廠商)。對內部用途而言，這種信任通常可以接受；但對受監管的工作負載 (金融、醫療保健，以及任何受歐盟 AI 法案規範的用途)而言，則不能接受。

密碼學收據透過讓簽章聲明能夠
獨立驗證，縮小了這個問題的範圍。稽核員仍需要透過外部管道取得信任
簽章金鑰及產生聲明之元件的理由。內嵌金鑰只能證明內部一致性，
無法證明簽發者身分或強制執行措施的部署位置。

## 什麼是密碼學收據？

收據是記錄代理程式所執行動作的 JSON 物件，並附有數位簽章。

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

發揮作用的是三項特性：

1. <strong>簽章</strong>. 收據由代理程式的閘道使用 Ed25519 私密金鑰簽署。任何持有對應公開金鑰的人都可以離線驗證簽章。信賴方必須固定信任該金鑰，或從收據之外受信任的登錄來源取得。竄改任何已簽署的欄位都會使簽章失效。

2. <strong>標準化編碼</strong>. 簽署前，收據會使用 JSON 標準化方案進行序列化 (JCS，RFC 8785)。這可確保兩個實作針對邏輯上相同的收據產生位元組完全相同的輸出。若未標準化，不同的 JSON 序列化工具可能會針對相同內容產生不同的簽章。

3. <strong>雜湊串鏈</strong>. 每張收據的 `previous_receipt_hash` 欄位會將其連結至前一張收據。移除收據或變更順序都會破壞所呈現的序列。若要偵測截斷或由簽署者控制的重寫，還需要固定信任的目前鏈首、經獨立見證的檢查點，或經驗證的封閉全集承諾。

這些特性共同提供三項保證：

- <strong>歸屬於某個金鑰</strong>: 該金鑰簽署了這份內容。要確認組織或個人身分，還需要可信任的金鑰綁定。
- <strong>完整性</strong>: 內容自簽署後未曾變更。
- <strong>已驗證序列中的順序</strong>: 此收據連結至該前一張收據。

## 使用 Python 產生收據

您不需要特殊的程式庫就能產生收據。密碼學基本元件廣泛可用，而相關邏輯只需要數十行 Python 程式碼。

在 `code_samples/18-signed-receipts.ipynb` 中的實作練習會逐步說明完整流程。受版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 記錄了最近一次乾淨執行的確切筆記本雜湊、Python 環境、儲存格數量及檢查結果，而不會變更課程已儲存的輸出。以下是摘要：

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

## 驗證收據與偵測竄改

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

此函式接收收據與簽發者的公開金鑰；若簽章有效，則回傳 `True` ，否則回傳 `False` ，輸入格式錯誤時也一樣。不需要網路呼叫或驗證服務：一旦取得簽發者的金鑰，驗證就完全在本機離線進行。但仍須從收據本身以外的來源取得該金鑰。

為了實際展示竄改偵測，筆記本會逐步執行：

1. 產生有效的收據並確認驗證通過。
2. 修改 `tool_args_hash` 欄位中的一個位元組。
3. 重新執行驗證，並觀察驗證失敗。
4. 再次竄改，但這次使用攻擊者產生的金鑰重新簽署，並將該金鑰內嵌於收據中。

第 4 步值得仔細思考。該收據在內部是一致的：對其內容和所攜帶的金鑰而言，簽章是真實的，因此以收據內的金鑰驗證時會通過。只有使用簽發者的真實金鑰檢查時才會失敗。第 2、3 步能抓出未重新簽署的攻擊者；第 4 步則能抓出重新簽署的攻擊者。

這實際示範了收據能顯示竄改痕跡：只要使用並非由攻擊者提供的金鑰進行驗證，對已簽署欄位的任何變更都會使簽章失效。 `signature` 物件本身不在已簽署的位元組範圍內，因此用於驗證的金鑰必須來自收據以外的來源。

## 為多步驟代理程式串連收據

單一簽章收據保護一個動作；收據鏈則保護一連串動作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每張收據都會記錄前一張收據的雜湊。若攻擊者想在不被察覺的情況下移除收據 2，必須採取以下其中一種方式：

- 修改收據 3 的 `previous_receipt_hash` 欄位 (會使收據 3 的簽章失效)，或
- 在修改後的收據 3 上偽造新簽章 (需要代理程式的私密金鑰).

如果私密金鑰存放在硬體金鑰保存庫中，而且驗證者使用獨立取得的簽發者公開金鑰檢查每張收據 (例如已發布的 JWK Set 或固定信任的設定值)，這兩種攻擊都無法在不被偵測的情況下得逞。僅在每張收據中發布金鑰並不足夠：攻擊者可以使用自己的金鑰重新簽署，並改為內嵌該金鑰；這就是測試案例 `04_resigned_receipt.json`.

筆記本會逐步執行：

1. 建立由三張收據組成的鏈。
2. 驗證每張收據的 `previous_receipt_hash` 是否符合前一張收據的實際雜湊。
3. 竄改中間的一張收據，觀察鏈在該處斷裂。

如此即可產生稽核軌跡，讓外部稽核員使用其
自行固定信任的簽發者金鑰及鏈檢查點進行驗證，而不必信任您可變動的日誌儲存區。

## 收據能證明什麼 (以及無法證明什麼)

這是本課最重要的章節。收據功能強大，但其能力有界限。

**收據能證明三件事:**

1. <strong>歸屬</strong>: 特定金鑰簽署了特定承載資料。
2. <strong>完整性</strong>: 承載資料自簽署後未曾變更。
3. <strong>所呈現且已驗證序列中的順序</strong>: 此收據連結至該前一張收據。

**收據無法證明:**

1. <strong>正確性</strong>: 代理程式的動作是否正確。錯誤答案和正確答案一樣，都能順利取得簽章收據。
2. <strong>原則遵循</strong>: 無法證明 `policy_id` 中參照的原則確實經過評估，也無法證明若經檢查，該原則會允許此動作。收據記錄的是聲稱的內容，而非實際強制執行的內容。
3. <strong>金鑰以外的身分</strong>: 收據表明「此金鑰簽署了此內容」，並未表明「某個人授權了此事」。將金鑰與個人或組織連結，需要另行建立身分識別基礎設施 (例如目錄或公開金鑰登錄服務).
4. <strong>輸入的真實性</strong>: 如果代理程式收到遭操弄的提示並據此行動，收據仍會忠實記錄該動作。收據位於輸入驗證之後，不能取代輸入驗證。
5. <strong>執行或現實世界中的效果</strong>: 呼叫後產生的收據記錄的是簽發者聲稱發生的事。若要證明動作已獲准執行，或核對外部效果，需要來自實際執行者或供應商邊界的證據。
6. <strong>完整涵蓋性</strong>: 缺少收據可能表示動作遭封鎖、被省略、遺失，或未納入記錄機制。只有在經驗證的封閉全集內，缺少收據才構成證據。
7. <strong>可信時間</strong>: 經簽署的時間戳記只能證明簽署者採用了該值，不能證明該值正確。可信時間需要獨立的時間認證機構或經見證的檢查點。

**收據中的金鑰不是您用來驗證的金鑰.** 這是第 3 點的延伸，也是這個區別不僅影響理解，還必須改變程式碼的地方。上述範例中的 `public_key` 是為了讓範例自成一體而存在。驗證者絕不能信任它。任何人都能取得收據、修改內容、使用自行產生的金鑰簽署，並內嵌該金鑰；結果使用收據自身的金鑰驗證時會完全通過。這是測試案例 `04_resigned_receipt.json` ，位於 `sample_receipts/`中；這也是為什麼上方的 `verify_receipt` 將金鑰作為引數接收，而不是從收據中讀取。請從下方生產環境檢查清單中的 JWK Set 或其他預先固定信任的信任錨點，獨立取得簽發者金鑰，並使用該金鑰驗證。使用與收據裝在同一封套中送達的金鑰檢查簽章，只能證明該封套內部一致。

這條界線之所以重要，有兩個原因：

- 它讓您了解收據的用途：使代理程式行為可供稽核並可顯示竄改痕跡，即使跨越組織邊界也一樣。
- 它讓您了解仍需要哪些額外層次：輸入驗證 (第 6 課)、原則強制執行 (下文簡要介紹)以及身分識別基礎設施 (不在本課範圍內).

常見的錯誤是以為「我們有收據」就代表「我們已經受到治理」。事實並非如此。收據是基礎；治理則是建立在其上的系統。

## 將核准者的簽章綁定至確切動作

上述第 3 點值得獨立成節：動作收據表明的是「此金鑰簽署了此內容」，絕不是「某個人授權了此事」。對於高風險動作 (例如退款、刪除、電匯)，可透過獨立的核准者簽章綁定確切動作。將該金鑰與個人連結，以及確認真人在場，仍是另外的責任。

後續筆記本 `code_samples/human-authorization-receipts.ipynb` 新增了第二種收據類型 `human.approval.v1`，其封套形式與本課收據相同 (具型別的承載資料，其標準化 JCS 位元組由 Ed25519 簽署，而 `signature` 物件位於已簽署的位元組範圍之外)。核准者金鑰簽署 <strong>完整的標準化動作及其摘要</strong>; ；代理程式金鑰則簽署一項聲明，其中包含 <strong>相同的動作摘要</strong> 及 `parent_approval_ref`，也就是核准的 `receipt_hash` ，其慣例與上方建立的鏈中的 `previous_receipt_hash` 相同。單一 `verify_chain` 會在 <strong>各自獨立且固定信任的金鑰登錄來源</strong> (核准者金鑰與代理程式金鑰)下逐一驗證這兩項產物，因此程式碼路徑共用，權限來源卻始終分離。

謹慎地說，這能提供的保證是： *固定信任的核准者金鑰簽署了這個確切的
動作，而代理程式金鑰隨後簽署了一項包含相同動作摘要的聲明.*
這是有用的證據，但本身並不能證明動作已執行。為了
控制執行，還必須在實際執行者邊界對該確切核准進行預留，並確保只消耗一次；
供應商結果不明時，必須維持未知狀態，而不是
盲目重試。筆記本的拒絕測試案例會測試收據鏈層：

- 竄改、混淆代理人、任一方的偽造金鑰及格式錯誤的輸入；
- <strong>權限已失效</strong>: 簽章仍可通過驗證，卻因原則版本已變更、核准者金鑰已輪替而從固定信任的登錄來源移除，或核准在指定的驗證時間之前已過期，仍遭拒絕；
- <strong>摘要替換</strong>: 有效簽署的動作收據指向一項 <em>真實</em> 的核准，但該核准綁定的是 <em>不同的</em> 標準化動作。

每種失敗都會以不同原因拒絕，讓稽核員閱讀拒絕結果時能判斷是權限已失效，還是聲稱的動作已變更。驗證是唯讀且可重複執行的：它不會消耗核准，也不會呼叫供應商。獨立的執行者需要持久且具原子性的重放防護，並明確區分成功、失敗與結果不確定。人工核准收據是本課定義的教學組合，並非由以下規範定義的收據類型： `draft-farley-acta-signed-receipts`.

## 生產環境參考資料

本課程的 Python 程式碼刻意保持精簡，讓你能閱讀每一行並確切理解其運作方式。在正式環境中，你有兩種選擇：

1. **直接以密碼學原語為基礎建置.** 你在上方看到的 50 行程式碼已足以應付許多使用情境。PyNaCl (Ed25519) 以及 `jcs` 套件 (標準化 JSON) 都是維護良好且經過稽核的程式庫。

2. **使用正式環境用的收據程式庫.** 多個開放原始碼專案實作了相同的模式，並提供額外功能 (金鑰輪替、批次驗證、JWK Set 發布、與政策引擎整合):
   - 簽署流程採用獨立 IETF 網際網路草案中的 JCS 與簽章範圍慣例 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本課程用於教學的平面式收據與草案中的 `{payload, signature}` 封套不同，並非宣稱符合該草案的實作。草案發布了一套共用的一致性測試套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 供以其線路格式為目標的實作使用。
   - Microsoft Agent Governance Toolkit 將收據與以 Cedar 為基礎的政策決策結合；端對端範例請參閱該儲存庫中的教學 33。
   - 這兩個 `protect-mcp` (npm) 與 `@veritasacta/verify` (npm) 套件提供以 Node 為基礎的收據簽署與離線驗證實作，旨在為任何 MCP 伺服器加入可偵測竄改的稽核軌跡，其中包括等待共同簽署的流程：暫停的動作會產生一份與該動作摘要綁定的核准收據 (桌面版流程由 WebAuthn 支援)，這與上方人員授權筆記本採用的核准收據模式相同。
   - 這個 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 在 Python 中提供相同的 Ed25519 + JCS 簽署模式，並整合 LangChain 與 CrewAI，包括已發布的交叉驗證測試向量，以及透過以下方式貢獻的合規對照 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互補的精確動作強制執行層：可離線驗證的核准收據、已釘選的 WebAuthn 或法定人數授權、在執行器邊界一次性使用，以及明確處理結果不確定的路徑。其框架介接器將收據視為必要證據，而非外部效果已發生的證明。

自行實作或使用程式庫的抉擇，類似於自行撰寫 JWT 程式庫或使用經過測試的程式庫：兩者都合理；程式庫能節省時間並縮小需要稽核的範圍，而從頭實作則迫使你理解每個原語。本課程教授從頭實作的方法，讓你具備選擇任一方法的基礎。

## 知識檢核

在進入實作練習之前，先測試你的理解。

**1. 收據以代理程式的 Ed25519 私密金鑰簽署。稽核人員只有公開金鑰，能否離線驗證收據?**

<details>
<summary>答案</summary>

可以，密碼學驗證只需要公開金鑰與已簽署的位元組。
稽核人員仍須在收據之外獨立取得並釘選接受的公開金鑰。
建立該信任設定後，就不需要網路呼叫。
</details>

**2. 攻擊者修改收據的 `policy_id` 欄位，聲稱該收據受較寬鬆的政策管轄。簽章是針對原始承載內容產生的。驗證時會發生什麼事?**

<details>
<summary>答案</summary>

驗證會失敗。簽章是根據原始承載內容的標準化位元組計算的；修改任何承載內容欄位都會改變這些位元組，使簽章失效。攻擊者需要私密金鑰才能產生新的有效簽章，但他們沒有該金鑰。
</details>

**3. 為什麼收據包含 `tool_args_hash` 和 `result_hash` 而不是原始引數與結果?**

<details>
<summary>答案</summary>

有兩個原因。首先，收據可能需要在洩漏原始內容會造成問題的環境中封存或傳輸 (個人識別資訊、商業資料) 。雜湊可使收據保持精簡並保護內容隱私；稽核人員可驗證雜湊是否與另外儲存的實際內容副本相符。其次，雜湊具有固定大小；無論輸入與輸出有多大，含雜湊的收據大小都有上限。
</details>

**4. `previous_receipt_hash` 欄位將每份收據連結至其前一份收據。如果攻擊者悄悄刪除鏈中間的一份收據，什麼會失效?**

<details>
<summary>答案</summary>

被刪除收據之後的每一份收據。它們的 `previous_receipt_hash` 欄位將不再與實際的鏈相符 (因為它們參照的收據已不存在，或鏈現在指向不同的前一份收據)。為了隱藏刪除行為，攻擊者必須重新簽署後續每一份收據，而這需要簽發者的私密金鑰。使用任何其他金鑰重新簽署，在以簽發者的金鑰檢查時都會失敗。
</details>

**5. 收據通過驗證。這是否證明代理程式的動作正確、合理或符合政策?**

<details>
<summary>答案</summary>

不會。在已釘選的金鑰與鏈脈絡下，有效收據可證明簽章的歸屬、
內容完整性，以及與所提供前一份收據之間的連結。它不能證明
動作正確或已執行、政策已評估、時間戳記
可信，或紀錄集完整。這是本課程最重要的界線。
</details>

## 實作練習

開啟 `code_samples/18-signed-receipts.ipynb` 並完成全部四個部分：

1. **第 1 部分**: 簽署你的第一份收據並加以驗證。
2. **第 2 部分**: 竄改收據並觀察驗證失敗。
3. **第 3 部分**: 建立由三份收據組成的鏈，並驗證鏈的完整性。
4. **第 4 部分**: 將此模式套用至使用 Microsoft Agent Framework 建立的代理程式：以收據簽署包覆工具呼叫，然後獨立驗證收據。

**進階挑戰 1:** 在收據綱要中加入一個自行選擇的欄位 (例如用於追蹤的請求 ID)，更新標準化簽署邏輯以納入該欄位，並確認收據仍能完成簽署與驗證。接著在簽署後修改該欄位，確認驗證失敗。這會迫使你理解標準化編碼中的每個位元組如何影響簽章。

**進階挑戰 2:** 將你的兩份收據一起進行 SHA-256 雜湊 (以確定性的順序串接其標準化位元組) ，並在簽署第三份收據之前，將產生的摘要嵌入其中作為新欄位。驗證三份收據仍能完成簽署與驗證。你剛剛建立了一個單步納入證明：持有第三份收據的任何人都能證明前兩份收據在簽署時已存在，而無須揭露其內容。這就是選擇性揭露收據大規模使用的模式 (Merkle 承諾、RFC 6962).

## 結論

密碼學收據為 AI 代理程式提供以下特性的稽核軌跡：

- <strong>在釘選的信任設定下可獨立驗證</strong>: 持有接受的公開金鑰與已簽署位元組的一方，無須依賴服務即可驗證。
- <strong>可偵測竄改</strong>: 任何修改都會使簽章失效。
- <strong>可攜</strong>: 收據是一個小型 JSON 檔案，可以在任何地方封存、傳輸與驗證。
- <strong>符合標準</strong>: 以 Ed25519 (RFC 8032)、JCS (RFC 8785)與 SHA-256 為基礎，這些都是廣泛部署的原語。

收據不能取代輸入驗證、政策強制執行、執行器准入、
結果證據、完整性控制或身分基礎架構；它們是
這些層的基礎。在受監管或跨組織的工作流程中，收據使特定的
簽發者陳述能在稽核人員自己的信任設定下獨立檢查。

最重要的重點：收據證明特定金鑰簽署了特定
內容。收據所帶的時間戳記是簽署者的聲明，除非另有時間證明。
收據不能證明其內容屬實、動作已執行，或
紀錄集完整。請務必牢記這些區別。

## 正式環境檢查清單

當你準備從本課程進階至在實際環境中部署使用收據簽署的代理程式時：

- [ ] **將簽署金鑰移出開發人員的筆記型電腦.** 使用 Azure Key Vault、AWS KMS 或硬體安全模組。用來簽署收據的私密金鑰絕不可存放在原始碼版本控制中，也不可在應用程式電腦上以明文儲存。
- [ ] **建立驗證者對金鑰的信任.** 透過 JWK Set 或登錄處發布金鑰，然後讓信賴方在個別收據之外釘選接受的簽發者身分、金鑰集與輪替政策。僅靠內嵌金鑰不能作為信任錨點。
- [ ] **在外部錨定鏈.** 定期將最新的鏈首雜湊寫入透明度日誌 (Sigstore Rekor、RFC 3161 時間戳記機構或第二個內部系統) 讓外部一方能確認「這條鏈在當時已存在」。
- [ ] **以不可變方式儲存收據.** 僅供附加的 Blob 儲存體 (具有不可變性原則的 Azure Storage、AWS S3 Object Lock) 可防止內部人員在儲存層改寫歷史紀錄。
- [ ] **決定保留期限.** 許多合規制度要求保留多年。請規劃收據的增長量 (每份收據約 ~500 位元組；每天呼叫 10K 次的代理程式每年約產生 ~1.8 GB).
- [ ] **記錄收據未涵蓋的事項.** 收據證明歸屬、完整性與順序。你的作業手冊應明確列出其他哪些控制措施 (輸入驗證、政策強制執行、速率限制、身分基礎架構) 與收據共同構成你的治理體系。

### 對保護 AI 代理程式還有其他問題嗎？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 與其他學習者交流、參加諮詢時段，並取得 AI 代理程式相關問題的解答。

## 課程之外

本課程涵蓋單份收據簽署與雜湊鏈式序列。隨著治理體系逐漸成熟，你可能會遇到由相同原語組合而成的幾種更進階模式：

- **選擇性揭露.** 當收據欄位各自獨立承諾時 (RFC 6962 風格的 Merkle 樹)，你可以向特定稽核人員揭露特定欄位，並在不暴露其餘欄位的情況下證明它們未被修改。當同一份收據必須同時滿足全面稽核 (要求完整性) 以及 GDPR 等資料最小化法規時，這很有用 (要求稽核人員只能看到必要的最少資訊).
- **收據撤銷.** 如果簽署金鑰遭到入侵，你需要一種方法，將該金鑰簽署的所有收據從某個時間點起標記為不可信。標準模式包括：使用短效簽署金鑰並發布撤銷清單，或使用含撤銷項目的透明度日誌。
- **雙方 / 拆分簽章收據.** 有些實作會將已簽署的承載內容分為執行前 (`authorization_*`) 與執行後 (`result_*`) 兩半，並分別簽署；當授權決策與觀察到的結果由不同角色或在不同時間產生時，這很有用。此模式可作為本課程所教收據格式的附加功能。
- **承載內容組合.** 收據會封存你放入其中的任何位元組 `result_hash`。實際承載內容通常比單一工具呼叫結果更豐富：決策前的推理 (模型預測、考量過的選項、證據及其完整性、風險狀況、責任鏈、關卡結果) 都可以放在承載內容中，由單一收據封存。這讓收據格式保持精簡，同時允許承載內容綱要依不同領域演進。
- **跨實作一致性.** 相同收據格式的多個獨立實作 (Python、TypeScript、Rust、Go) 使用共用測試向量進行交叉驗證。如果你自行建置實作，使用已發布的測試向量驗證可確認線路相容性。
- **後量子遷移.** Ed25519 目前已廣泛部署，但不具抗量子能力。單靠 `alg` 標籤並不構成遷移：規範必須定義 ML-DSA 金鑰編碼、標準化簽署位元組、驗證、信賴方政策、降級攻擊防護及轉換語意。在宣稱相容性之前，應針對共用測試向量規劃並測試雙簽章轉換。

## 其他資源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF 網際網路草案：用於機器對機器存取控制的已簽署決策收據</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲線數位簽章演算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 標準化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：憑證透明度</a> (選擇性揭露收據使用的 Merkle 樹建構方式)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教學 33：可離線驗證的決策收據</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨實作一致性測試向量</a> 適用於本課程使用的收據格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文件</a> (Python 中的 Ed25519)

## 上一課

[建立本機 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->