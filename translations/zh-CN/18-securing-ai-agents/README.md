[观看课程视频：使用密码学凭证保护 AI 智能体](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(课程视频和缩略图将在合并后由 Microsoft 内容团队添加，遵循第 14 / 15 课的模式。)_

# 使用密码学凭证保护 AI 智能体

## 简介

本课将涵盖：

- AI 智能体的审计跟踪为何对合规、调试和信任至关重要。
- 什么是密码学凭证，以及它与未签名的日志条目有何不同。
- 如何用纯 Python 为智能体的工具调用生成签名凭证。
- 如何离线验证凭证并检测篡改。
- 如何将凭证链接起来，使删除或重新排序任何一个凭证都会破坏链。
- 凭证能证明什么，以及明确不能证明什么。

## 学习目标

完成本课后，你将掌握如何：

- 识别促使人们为智能体操作提供密码学来源证明的故障模式。
- 对规范化 JSON 载荷生成 Ed25519 签名凭证。
- 仅使用签名者的公钥独立验证凭证。
- 对修改后的凭证重新运行验证以检测篡改。
- 构建哈希链接的凭证序列，并解释链的重要性。
- 区分凭证能证明的内容 (归属、完整性、顺序) 与不能证明的内容 (操作的正确性、策略的合理性).

## 问题：智能体的审计跟踪

假设你为 Contoso Travel 部署了一个 AI 智能体。该智能体读取客户请求，调用航班 API 查询选项，并代表客户预订座位。上个季度，该智能体处理了 50,000 笔预订。

今天，一名审计员前来。他们提出了一个简单的问题：“给我看看你的智能体做了什么。”

你交出了日志文件。审计员看过之后，提出了一个更难的问题：“我怎么知道这些日志没有被修改过？”

这就是审计跟踪问题。目前大多数智能体部署依赖：

- <strong>应用程序日志</strong>: 由智能体自身写入，任何有文件系统访问权限的人都可以修改。
- <strong>云日志服务</strong>: 在平台层面可检测篡改，但前提是审计员信任平台运营商。
- <strong>数据库事务日志</strong>: 适合记录数据库变更，但不适合记录任意工具调用。

这些方式都无法在不要求审计员信任某人的情况下回答审计员的问题 (你、你的云服务提供商或数据库供应商)。在内部使用时，这种信任通常可以接受。对于受监管的工作负载 (金融、医疗保健，以及任何受欧盟《人工智能法案》约束的业务)，则不能接受。

密码学凭证通过使签名声明能够被独立
验证，缩小了这一问题的范围。审计员仍需要凭证之外的理由来信任签名密钥和
生成声明的组件。嵌入的密钥只能证明自洽，
不能证明签发者身份或执行控制所处的位置。

## 什么是密码学凭证？

凭证是一个记录智能体所执行操作并附有数字签名的 JSON 对象。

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

一个最简凭证如下所示：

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

三个特性发挥了关键作用：

1. <strong>签名</strong>. 凭证由智能体的网关使用 Ed25519 私钥签名。任何持有对应公钥的人都可以离线验证签名。依赖该凭证的验证方必须固定该密钥，或从凭证之外的可信注册表中获取它。篡改任何已签名字段都会使签名失效。

2. <strong>规范化编码</strong>. 签名前，凭证使用 JSON 规范化方案进行序列化 (JCS，RFC 8785)。这确保两个实现生成相同逻辑凭证时，输出的字节完全一致。如果不进行规范化，不同的 JSON 序列化器可能会为相同内容生成不同的签名。

3. <strong>哈希链接</strong>. 其中的 `previous_receipt_hash` 字段将每个凭证与前一个凭证关联起来。删除凭证或改变其顺序会破坏所呈现的序列。检测截断或签名者控制的重写还需要固定的当前链头、由独立方见证的检查点或经过认证的封闭集合承诺。

这些特性共同提供三项保证：

- <strong>密钥归属</strong>: 该密钥对这些内容进行了签名。确定组织或个人身份需要可信的密钥绑定。
- <strong>完整性</strong>: 内容自签名后未发生变化。
- <strong>已验证序列中的顺序</strong>: 该凭证链接到指定的前一个凭证。

## 用 Python 生成凭证

生成凭证不需要特殊的库。密码学原语随处可用，相关逻辑只需几十行 Python 代码。

在 `code_samples/18-signed-receipts.ipynb` 中的动手练习详细介绍了整个流程。受源代码版本控制的 `code_samples/18-signed-receipts.execution-receipt.json` 记录了最近一次干净执行时的确切笔记本哈希、Python 环境、单元格数量和检查结果，且不改变课程保存的输出。以下是简要版本：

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

这就是完整的签名流程。笔记本中的练习会逐步讲解每个步骤。

## 验证凭证并检测篡改

验证是相反的操作：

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

此函数接收一个凭证和签发者的公钥，如果签名有效则返回 `True` ，否则返回 `False` ，输入格式错误时也一样。无需网络调用，也无需验证服务：一旦持有签发者的密钥，验证就完全在本地离线进行。但验证仍然需要这个密钥，而且必须从凭证本身以外的来源获取。

为了展示篡改检测的实际效果，笔记本演示了以下步骤：

1. 生成有效凭证并确认它通过验证。
2. 修改 `tool_args_hash` 字段中的一个字节。
3. 重新运行验证并观察验证失败。
4. 再次篡改，但这次使用攻击者生成的密钥重新签名，并将该密钥嵌入凭证。

第四步值得仔细思考。该凭证在内部是自洽的：其签名对于其内容及其携带的密钥而言都是真实的，因此使用其中的密钥验证会通过。只有使用签发者的真实密钥检查时才会失败。第二步和第三步能识别没有重新签名的攻击者；第四步则能识别重新签名的攻击者。

这实际演示了凭证如何使篡改可被检测：只要使用并非由攻击者提供的密钥进行验证，对已签名字段的任何更改都会破坏签名。 `signature` 对象本身不在已签名的字节范围内，因此用于验证的密钥必须来自凭证以外的来源。

## 为多步骤智能体链接凭证

单个签名凭证保护一个操作。凭证链则保护一个操作序列。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每个凭证都记录前一个凭证的哈希。要悄无声息地删除凭证 2，攻击者必须：

- 修改凭证 3 的 `previous_receipt_hash` 字段 (会破坏凭证 3 的签名)，或者
- 为修改后的凭证 3 伪造新签名 (需要智能体的私钥).

如果私钥存放在硬件密钥保管库中，且验证者使用独立获取的签发者公钥检查每个凭证 (例如已发布的 JWK Set 或固定的配置值)，那么这两种攻击都无法在不被检测到的情况下得逞。仅在每个凭证中发布密钥是不够的：攻击者可以用自己的密钥重新签名并嵌入该密钥，这就是测试样例 `04_resigned_receipt.json`.

笔记本演示了以下内容：

1. 构建包含三个凭证的链。
2. 验证每个凭证的 `previous_receipt_hash` 与前一个凭证的实际哈希相匹配。
3. 篡改中间的一个凭证，观察链恰好在该处断裂。

这样生成的审计跟踪可供外部审计员使用其
自行固定的签发者密钥和链检查点进行验证，而无需信任你可修改的日志存储。

## 凭证能证明什么 (以及不能证明什么)

这是本课最重要的部分。凭证很强大，但其能力有边界。

**凭证能证明三件事:**

1. <strong>归属</strong>: 某个特定密钥对某个特定载荷进行了签名。
2. <strong>完整性</strong>: 载荷自签名后未发生变化。
3. <strong>所呈现且已验证的序列中的顺序</strong>: 该凭证链接到指定的前一个凭证。

**凭证不能证明:**

1. <strong>正确性</strong>: 智能体的操作是否正确。错误答案的凭证和正确答案的凭证一样可以被正常签名。
2. <strong>策略合规性</strong>: 无法证明 `policy_id` 中引用的策略确实已被评估，也无法证明如果进行了检查，该策略会允许此操作。凭证记录的是声明了什么，而不是实际执行了什么。
3. <strong>密钥之外的身份</strong>: 凭证表明“此密钥对这些内容进行了签名”，而不是“此人授权了此操作”。将密钥与个人或组织关联需要单独的身份基础设施 (例如目录、公钥注册表等).
4. <strong>输入的真实性</strong>: 如果智能体收到被操纵的提示并据此行动，凭证会如实记录该操作。凭证处于输入验证的下游，不能替代输入验证。
5. <strong>执行情况或现实世界中的效果</strong>: 调用后的凭证记录的是签发者声称发生的情况。证明操作已获准进入执行流程或核对外部效果，需要来自实际执行者或提供商边界的证据。
6. <strong>完整性</strong>: 缺少凭证可能意味着操作被阻止、凭证被遗漏或丢失，或者相关环节未配置记录机制。只有在经过认证的封闭集合中，缺失才构成证据。
7. <strong>可信时间</strong>: 签名时间戳只能证明签名者使用了该值，不能证明该值正确。可信时间需要单独的时间权威机构或经见证的检查点。

**凭证中的密钥不是你用来验证的密钥.** 这源自第 3 点，也是唯一一处需要改变代码而不只是改变理解的区别。上例中的 `public_key` 只是为了让示例自包含。验证者绝不能信任它。任何人都可以获取凭证、修改内容、用自己生成的密钥签名并嵌入该密钥；结果用其自身携带的密钥验证时会完全通过。这就是测试样例 `04_resigned_receipt.json` ，位于 `sample_receipts/`中，这也是为什么 `verify_receipt` 在上面的示例中将密钥作为参数，而不是从凭证中读取。应从下方生产环境检查清单中的 JWK Set 或事先固定的其他信任锚独立获取签发者的密钥，并用它进行验证。使用与凭证一起送达的密钥检查签名，只能证明凭证整体自洽。

这一边界之所以重要，有两个原因：

- 它说明了凭证的用途：使智能体行为可审计、篡改可检测，甚至可以跨越组织边界。
- 它说明了仍然需要哪些额外层：输入验证 (第 6 课)、策略执行 (下文将简要介绍)以及身份基础设施 (不在本课范围内).

一个常见错误是认为“我们有凭证”就意味着“我们有治理”。事实并非如此。凭证是基础，治理是建立在这一基础之上的体系。

## 将审批者签名绑定到确切操作

上面的第 3 点值得单独讨论：操作凭证表明“此密钥对这些内容进行了签名”，绝不表明“某人授权了此操作”。对于高风险操作 (退款、删除、银行转账)，单独的审批者签名可以绑定确切操作。将该密钥与某个人关联并核实该人确实在场，仍是另行承担的责任。

后续笔记本 `code_samples/human-authorization-receipts.ipynb` 增加了第二种凭证类型 `human.approval.v1`，其外层结构与本课的凭证相同 (即使用 Ed25519 对规范化 JCS 字节签名的带类型载荷，其中 `signature` 对象不在已签名的字节范围内)。审批者密钥对 <strong>完整的规范化操作及其摘要</strong>; 签名；智能体密钥则对一项声明签名，该声明携带 <strong>相同的操作摘要</strong> 和一个 `parent_approval_ref`，即审批凭证的 `receipt_hash` ，遵循你在上面构建的链中 `previous_receipt_hash` 所用的相同约定。一个 `verify_chain` 在 <strong>分别固定的密钥注册表</strong> (审批者密钥与智能体密钥)下遍历并验证两个制品，因此代码路径是共享的，但权限始终分离。

谨慎表述，这带来的保证是： *固定的审批者密钥对这个确切的
操作进行了签名，随后智能体密钥对携带相同操作摘要的声明进行了签名.*
这是有用的证据，但本身并不能证明操作已执行。要
控制执行，还必须在实际执行者边界对确切的审批进行预留，
并且只能使用一次；提供商结果未知时，必须保留未知状态，
而不能盲目重试。笔记本中的拒绝测试样例测试的是凭证链层：

- 篡改、混淆代理人攻击、任一方的伪造密钥以及格式错误的输入；
- <strong>授权失效</strong>: 签名仍可通过验证，但由于策略版本已更改、审批者密钥已从固定注册表中轮换移除，或审批在给定验证时间之前已过期，仍会被拒绝；
- <strong>摘要替换</strong>: 一个有效签名的操作凭证指向一项 <em>真实的</em> 审批，但该审批绑定的是 <em>不同的</em> 规范化操作。

每种失败都会以不同的原因被拒绝，因此审计员阅读拒绝记录时可以判断是授权已失效，还是所声明的操作发生了变化。验证是只读且可重复的：它不会消耗审批，也不会调用提供商。独立的执行者需要持久、原子的重放保护，以及明确的成功、失败和不确定结果。人工审批凭证是本课定义的教学性组合，并非由以下规范定义的凭证类型： `draft-farley-acta-signed-receipts`.

## 生产环境参考资料

本课程中的 Python 代码刻意保持精简，以便你能阅读每一行，并准确理解发生了什么。在生产环境中，你有两个选择：

1. **直接基于密码学原语构建。** 上面看到的 50 行代码足以满足许多用例。PyNaCl (Ed25519) 和 `jcs` 软件包（规范化 JSON）都是维护良好且经过审计的库。

2. **使用生产级收据库。** 有几个开源项目实现了相同模式，并提供额外功能（密钥轮换、批量验证、JWK 集分发、与策略引擎集成）：
   - 签名流程采用独立 IETF Internet-Draft 中的 JCS 和签名范围约定（[`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，修订版 02）。本课程中的扁平化教学收据不同于草案中的 `{payload, signature}` 信封格式，且并未声称其符合该草案。该草案发布了一个共享一致性测试套件（[agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)），供针对其线上格式的实现使用。
   - Microsoft Agent Governance Toolkit 将收据与基于 Cedar 的策略决策组合使用；有关端到端示例，请参阅该仓库中的教程 33。
   - `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 软件包提供了基于 Node 的收据签名和离线验证实现，旨在为任何 MCP 服务器封装防篡改审计跟踪，包括一种等待共同签署的流程：暂停的操作会生成与操作摘要绑定的审批收据（桌面流程中由 WebAuthn 支持），这与上文人工授权笔记本中的审批收据模式相同。
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK（`pip install nobulex`）在 Python 中提供相同的 Ed25519 + JCS 签名模式，并集成 LangChain 和 CrewAI，其中包括已发布的交叉验证测试向量，以及通过 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) 贡献的合规映射。
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互补的精确操作执行层：可离线验证的审批收据、固定的 WebAuthn 或法定人数授权、在执行器边界进行一次性使用，以及明确的不确定结果路径。其框架适配器将收据视为必要证据，而非外部效果已发生的证明。

自行实现还是使用库，这一选择类似于自行编写 JWT 库还是使用经过测试的库：两种做法都合理；库可以节省时间并缩小审计范围；从零开始实现则会迫使你理解每个原语。本课程讲解从零开始的路径，让你为做出任一选择打好基础。

## 知识测验

在进入实践练习之前，先测试一下你对内容的理解。

**1. 一份收据使用代理的 Ed25519 私钥签名。审计员只有公钥。审计员能离线验证这份收据吗？**

<details>
<summary>答案</summary>

可以，密码学验证只需要公钥和签名数据。
审计员仍必须独立于收据获取并固定所接受的公钥。
建立该信任配置后，无需进行网络调用。
</details>

**2. 攻击者修改收据的 `policy_id` 字段，谎称该收据受一个更宽松的策略管辖。签名针对的是原始负载。验证时会发生什么？**

<details>
<summary>答案</summary>

验证失败。签名是针对原始负载的规范化字节计算得出的；修改任何负载字段都会改变这些字节，从而使签名无效。攻击者需要私钥才能生成新的有效签名，但他们并没有私钥。
</details>

**3. 为什么收据包含 `tool_args_hash` 和 `result_hash`，而不是原始参数和结果？**

<details>
<summary>答案</summary>

有两个原因。第一，收据可能需要在泄露原始内容（个人身份信息、业务数据）会造成问题的环境中存档或传输。哈希处理可以让收据保持精简并保护内容隐私；审计员可验证哈希是否与单独存储的实际内容副本相符。第二，哈希具有固定大小；无论输入和输出有多大，使用哈希的收据大小都有上限。
</details>

**4. `previous_receipt_hash` 字段将每份收据链接到其前一份收据。如果攻击者悄悄删除链中间的一份收据，哪些内容会变得无效？**

<details>
<summary>答案</summary>

被删除收据之后的所有收据。它们的 `previous_receipt_hash` 字段将不再与实际链匹配（因为它们引用的收据已不存在，或者链现在指向了另一个前序收据）。若要掩盖删除行为，攻击者必须重新签署之后的每份收据，这需要签发者的私钥。使用任何其他密钥重新签署的收据，在使用签发者密钥检查时都会验证失败。
</details>

**5. 一份收据通过了验证。这能证明代理的操作正确、合理或符合策略吗？**

<details>
<summary>答案</summary>

不能。在公钥和链上下文均已固定的情况下，有效收据能够证明签名归属、
内容完整性，以及与所提供前序收据的链接。它不能证明该操作正确或已执行、
策略已评估、时间戳可信，或记录集完整。这是本课程中最重要的界限。

</details>

## 实践练习

打开 `code_samples/18-signed-receipts.ipynb` 并完成全部四个部分：

1. **第 1 部分**：签署你的第一份收据并验证它。
2. **第 2 部分**：篡改收据并观察验证失败。
3. **第 3 部分**：构建由三份收据组成的链并验证链的完整性。
4. **第 4 部分**：将此模式应用于使用 Microsoft Agent Framework 构建的代理：用收据签名包装一次工具调用，然后独立验证收据。

**进阶挑战 1：** 为收据架构扩展一个由你自行选择的字段（例如用于跟踪的请求 ID），更新规范化签名逻辑以将其包含在内，并确认收据仍能通过验证完成往返。然后在签名后修改该字段，并确认验证失败。这将促使你理解规范编码中的每个字节如何影响签名。

**进阶挑战 2：** 对两份收据进行 SHA-256 哈希（按确定性顺序连接它们的规范化字节），并在签署第三份收据之前，将所得摘要作为新字段嵌入其中。验证这三份收据仍能通过验证完成往返。你刚刚构建了一个单步包含证明：任何持有第三份收据的人，都可以证明前两份收据在第三份收据签署时已经存在，而无需透露其内容。这就是选择性披露收据大规模使用的模式（Merkle 承诺，RFC 6962）。

## 结论

密码学收据为 AI 代理提供了以下审计跟踪：

- <strong>在固定的信任条件下可独立验证</strong>：持有已接受公钥和签名数据的一方，无需依赖服务即可进行验证。
- <strong>可检测篡改</strong>：任何修改都会使签名失效。
- <strong>可移植</strong>：收据是一个小型 JSON 文件；它可以在任何地方存档、传输和验证。
- <strong>符合标准</strong>：基于 Ed25519 (RFC 8032)、JCS (RFC 8785) 和 SHA-256 构建，这些原语都已得到广泛应用。

它们不能替代输入验证、策略执行、执行器准入、
结果证据、完整性控制或身份基础设施。它们是这些层的基础。
在受监管或跨组织工作流中，收据使审计员能够根据自己的
信任配置，独立核验签发者作出的具体声明。

最重要的要点：收据证明特定密钥签署了特定
内容。除非另有独立的时间证明，否则所携带的时间戳只是签名者的声明。
收据不能证明其内容真实、某项操作已执行，或
记录集完整。务必严格区分这些概念。

## 生产环境检查清单

准备好从本课程迈向在真实环境中部署由收据签名的代理时：

- [ ] **将签名密钥从开发人员的笔记本电脑中移出。** 使用 Azure Key Vault、AWS KMS 或硬件安全模块。用于签署收据的私钥绝不能存放在源代码管理中，也不能以明文形式保存在应用程序计算机上。
- [ ] **建立验证者密钥信任。** 通过 JWK 集或注册表发布密钥，然后让依赖方在各份收据之外固定所接受的签发者身份、密钥集和轮换策略。仅有内嵌密钥并不能构成信任锚。
- [ ] **在外部锚定链。** 定期将最新链头哈希写入透明度日志（Sigstore Rekor、RFC 3161 时间戳机构或第二个内部系统），以便外部各方确认“这条链在此时已经存在”。
- [ ] **不可变地存储收据。** 仅追加的 Blob 存储（采用不可变策略的 Azure Storage、AWS S3 Object Lock）可防止内部人员在存储层篡改历史记录。
- [ ] **确定保留期限。** 许多合规制度要求保留多年。规划好收据增长情况（每份收据约 500 字节；每天进行 10K 次调用的代理每年会产生约 1.8 GB 数据）。
- [ ] **记录收据未涵盖的内容。** 收据证明归属、完整性和顺序。你的运行手册应明确列出治理体系中与收据并行的其他控制措施（输入验证、策略执行、速率限制、身份基础设施）。

### 还有关于保护 AI 代理的疑问？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)，与其他学习者交流、参加答疑时间，并获得 AI 代理相关问题的解答。

## 本课程之后

本课程介绍了单份收据签名和哈希链序列。随着治理体系日趋成熟，你可能会遇到一些更高级的模式，它们都由相同的原语组合而成：

- **选择性披露。** 如果收据的各个字段分别进行了承诺（RFC 6962 风格的 Merkle 树），你就可以向特定审计员披露特定字段，并证明其余字段未被更改，而不必公开这些字段。当同一份收据既要满足要求完整性的全面审计，又要满足 GDPR 等要求数据最小化的法规（要求审计员只查看必要信息）时，这种方法很有用。
- **收据撤销。** 如果签名密钥遭到泄露，你需要一种方法，将该密钥在某个时间点之后签署的所有收据标记为不可信。标准模式包括：使用短期签名密钥并发布撤销列表，或使用带有撤销条目的透明度日志。
- **双边 / 分离签名收据。** 一些实现会将签名负载拆分为执行前（`authorization_*`）和执行后（`result_*`）两部分，并分别签名；当授权决策和观察到的结果由不同参与者产生或在不同时间产生时，这种方式很有用。它可以与本课程所讲的收据格式叠加组合。
- **负载组合。** 收据会封存你放入 `result_hash` 的任意字节。实际应用中的负载通常比单次工具调用结果更丰富：决策前推理（模型预测、考虑过的选项、证据及其完整性、风险态势、问责链、关卡结果）都可以放在负载中，并由单份收据封存。这样既能保持收据格式精简，又允许负载架构按领域演进。
- **跨实现一致性。** 同一收据格式的多个独立实现（Python、TypeScript、Rust、Go）可通过共享测试向量相互验证。如果你构建自己的实现，使用已发布的测试向量进行验证即可确认线上兼容性。
- **后量子迁移。** Ed25519 目前已得到广泛应用，但不具备抗量子能力。仅仅使用 `alg` 标签并不代表完成了迁移：配置文件必须定义 ML-DSA 密钥编码、规范签名字节、验证、依赖方策略、降级抗性和过渡语义。在宣称兼容之前，应针对共享测试向量规划并测试双签名过渡方案。

## 其他资源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：用于机器对机器访问控制的签名决策收据</a>
- <a href="https://learn.microsoft.com/azure/ai-studio/responsible-use-of-ai-overview" target="_blank">负责任 AI 概述（Azure AI）</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲线数字签名算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 规范化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：证书透明度</a>（选择性披露收据使用的 Merkle 树构造）
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教程 33：可离线验证的决策收据</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨实现一致性测试向量</a>，适用于本课程所用的收据格式（Apache-2.0）
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文档</a>（Python 中的 Ed25519）

## 上一课

[创建本地 AI 智能体](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->