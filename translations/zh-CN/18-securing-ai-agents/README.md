[观看课程视频：使用加密回执保护 AI 智能体](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(课程视频和缩略图将在合并后由 Microsoft 内容团队添加，格式与第 14 / 和第 15 课的模式一致。)_

# 使用加密回执保护 AI 智能体

## 简介

本课将介绍：

- 为什么 AI 智能体的审计跟踪对合规、调试和信任至关重要。
- 什么是加密回执，以及它与未签名日志行有何不同。
- 如何用纯 Python 为智能体的工具调用生成签名回执。
- 如何离线验证回执并检测篡改。
- 如何将回执链接起来，使删除或重新排序其中一条回执会破坏链。
- 回执能证明什么，以及它明确不能证明什么。

## 学习目标

完成本课后，你将了解如何：

- 识别促使我们为智能体操作采用加密来源证明的故障模式。
- 对规范 JSON 负载生成 Ed25519 签名回执。
- 仅使用签名者的公钥独立验证回执。
- 通过对修改后的回执重新运行验证来检测篡改。
- 构建哈希链式回执序列，并说明该链为何重要。
- 认识回执能够证明的范围 (归属、完整性、顺序) 以及回执不能证明的内容 (操作的正确性、策略的合理性).

## 问题：智能体的审计跟踪

想象一下，你为 Contoso Travel 部署了一个 AI 智能体。该智能体读取客户请求、调用航班 API 查询选项，并代表客户预订座位。上一季度，该智能体处理了 50,000 笔预订。

今天，一位审计员来了。他们提出一个简单的问题：“给我看看你的智能体做了什么。”

你交出了日志文件。审计员看了看，接着提出了一个更棘手的问题：“我怎么知道这些日志没有被编辑过？”

这就是审计跟踪问题。如今，大多数智能体部署依赖于：

- <strong>应用程序日志</strong>: 由智能体自身写入，任何具有文件系统访问权限的人都可以编辑。
- <strong>云日志服务</strong>: 在平台层面具有防篡改性，但前提是审计员信任平台运营方。
- <strong>数据库事务日志</strong>: 适用于数据库更改，但不适用于任意工具调用。

如果不要求审计员信任某一方，这些方法都无法回答审计员的问题 (你、你的云服务提供商、你的数据库供应商)。对于内部用途，这种信任通常可以接受。对于受监管的工作负载 (金融、医疗保健，以及任何受欧盟《人工智能法案》约束的领域)，则不可接受。

加密回执通过生成可独立验证的签名声明，缩小了这个问题的范围。
审计员仍然需要在带外获得理由，才能信任签名密钥以及生成该声明的
组件。嵌入的密钥只能证明自洽性，
不能证明签发者身份或强制执行位置。

## 什么是加密回执？

回执是一个记录智能体操作并使用数字签名签名的 JSON 对象。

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

最简回执如下所示：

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

其中发挥作用的是三个属性：

1. <strong>签名</strong>. 回执由智能体网关使用 Ed25519 私钥签名。任何持有对应公钥的人都可以离线验证签名。依赖方必须固定该密钥，或从回执之外的可信注册表中解析该密钥。对任何已签名字段的篡改都会使签名失效。

2. <strong>规范编码</strong>. 签名前，回执会使用 JSON 规范化方案进行序列化 (JCS，RFC 8785)。这可确保生成相同逻辑回执的两个实现产生逐字节完全相同的输出。若不进行规范化，不同的 JSON 序列化器会为相同内容生成不同的签名。

3. <strong>哈希链</strong>. 该 `previous_receipt_hash` 字段会将每张回执链接到前一张回执。删除或重新排序回执会破坏所呈现的序列。要检测截断或由签名者控制的重写，还需要固定当前链头、由独立方见证的检查点，或经过身份验证的封闭总体承诺。

这些属性共同提供三项保证：

- <strong>归属于某个密钥</strong>: 该密钥签署了此内容。要将其关联到组织或个人身份，需要可信的密钥绑定。
- <strong>完整性</strong>: 自签名后内容未发生变化。
- <strong>已验证序列中的顺序</strong>: 此回执链接到该前序回执。

## 用 Python 生成回执

生成回执不需要专用库。加密原语广泛可用，逻辑只需几十行 Python 代码。

动手练习 `code_samples/18-signed-receipts.ipynb` 将带你走完整个流程。受源代码控制的 `code_samples/18-signed-receipts.execution-receipt.json` 会记录精确的笔记本哈希、Python 环境、单元格数量，以及最近一次干净执行的检查结果，同时不更改课程中保存的输出。概要如下：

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

## 验证回执并检测篡改

验证是反向操作：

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

此函数接收一张回执和签发者的公钥，并返回 `True` 如果签名有效，则返回 `False` 否则返回，包括输入格式错误的情况。无需网络调用，也无需验证服务：一旦你持有签发者的密钥，验证就完全可以在本地离线进行。但你仍然需要这个密钥，而且必须从回执本身以外的来源获取。

要实际了解篡改检测，笔记本会逐步演示：

1. 生成有效回执并确认其通过验证。
2. 修改 `tool_args_hash` 字段中的一个字节。
3. 重新运行验证并观察验证失败。
4. 再次篡改，但这次使用攻击者生成的密钥重新签名，并将该密钥嵌入回执。

第 4 步值得仔细思考。这张回执内部自洽：其签名确实是针对其内容和所携带密钥生成的，因此用回执中的密钥验证时会通过。只有使用签发者的真实密钥检查时，它才会失败。第 2 步和第 3 步能发现没有重新签名的攻击者；第 4 步则能发现重新签名的攻击者。

这就是回执具有防篡改可检测性的实际演示：只要使用攻击者未提供的密钥进行验证，对任何已签名字段的更改都会破坏签名。 `signature` 对象本身不属于已签名字节，因此你用于验证的密钥必须来自回执以外的来源。

## 为多步骤智能体串联回执

单张签名回执保护一次操作。回执链则保护一系列操作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每张回执都会记录前一张回执的哈希。若要悄悄删除回执 2，攻击者必须采取以下做法之一：

- 修改回执 3 的 `previous_receipt_hash` 字段 (这会破坏回执 3 的签名)，或者
- 为修改后的回执 3 伪造一个新签名 (这需要智能体的私钥).

如果私钥存储在硬件密钥保管库中，并且验证者使用独立获取的签发者公钥检查每张回执 (例如，已发布的 JWK Set 或固定的配置值)，那么这两种攻击都不可能在不被发现的情况下实施。仅在每张回执中发布密钥是不够的：攻击者可以用自己的密钥重新签名，并嵌入自己的密钥，这就是一个测试夹具 `04_resigned_receipt.json`.

笔记本会逐步演示：

1. 构建包含三张回执的链。
2. 验证每张回执的 `previous_receipt_hash` 是否与前一张回执的实际哈希相符。
3. 篡改中间的一张回执，并观察链恰好在该处断裂。

通过这种方式，你可以生成一条外部审计员能够依据其
自行固定的签发者密钥和链检查点进行验证的审计跟踪，而无需信任你可变更的日志存储。

## 回执能证明什么 (以及不能证明什么)

这是本课最重要的部分。回执功能强大，但其能力有明确边界。

**回执能证明三件事:**

1. <strong>归属</strong>: 某个特定密钥签署了某个特定负载。
2. <strong>完整性</strong>: 负载自签名后未发生变化。
3. <strong>所呈现且已验证序列中的顺序</strong>: 此回执链接到该前序回执。

**回执不能证明:**

1. <strong>正确性</strong>: 智能体的操作是正确的。对错误答案和正确答案，回执都可以同样顺利地签名。
2. <strong>符合策略</strong>: 回执中引用的策略 `policy_id` 确实经过了评估，或者如果进行了检查，该策略会允许此操作。回执记录的是所声称的内容，而不是实际强制执行的内容。
3. <strong>超出密钥范围的身份</strong>: 回执表示“此密钥签署了此内容”，而不是“此人授权了此操作”。将密钥关联到个人或组织需要独立的身份基础设施 (例如目录、公钥注册表等。).
4. <strong>输入的真实性</strong>: 如果智能体收到被操纵的提示并据此采取行动，回执会如实记录该操作。回执位于输入验证流程之后，不能替代输入验证。
5. <strong>执行情况或现实世界中的效果</strong>: 调用后的回执记录的是签发者声称发生的情况。要证明操作已受理或核对外部效果，需要来自实际执行方或服务提供商边界的证据。
6. <strong>完整性</strong>: 缺少回执可能意味着操作被阻止、被省略、丢失或未被检测记录。只有在经过身份验证的封闭总体范围内，缺失才能成为证据。
7. <strong>可信时间</strong>: 签名时间戳只能证明签名者携带了该值，不能证明该值正确。可信时间需要独立的时间权威或经见证的检查点。

**回执中的密钥不是你用于验证的密钥.** 这是第 3 点的推论，也是唯一一个需要改变代码而不仅是理解的地方。示例中的 `public_key` 是为了让示例内容完整。验证者绝不能信任它。任何人都可以取得一张回执，修改它，用自己生成的密钥签名，再嵌入该密钥；这样得到的结果对其自身完全可以通过验证。这就是一个测试夹具 `04_resigned_receipt.json` 中的 `sample_receipts/`，也正因如此 `verify_receipt` 上面的函数会将密钥作为参数传入，而不是从回执中读取密钥。请从独立来源获取签发者的密钥，例如从下方生产检查清单中的 JWK Set 获取，或使用你预先固定的其他信任锚，然后据此进行验证。使用随同一份封套一起提供的密钥验证签名，只能证明该封套内部自洽。

这一边界有两个重要原因：

- 它让你知道回执的用途：即使跨越组织边界，也能让智能体行为可审计且具有防篡改可检测性。
- 它让你知道还需要哪些额外层：输入验证 (第 6 课)、策略强制执行 (下文将简要介绍)以及身份基础设施 (这些内容不在本课范围内).

一个常见错误是认为“我们有回执”就意味着“我们受到治理”。事实并非如此。回执是基础。治理则是你在此基础上构建的系统。

## 将审批者签名绑定到确切操作

上文第 3 点值得单独讨论：操作回执表示“此密钥签署了此内容”，绝不表示“某个人授权了此操作”。对于高风险操作 (例如退款、删除、银行转账)，单独的审批者签名可以绑定确切操作。将该密钥关联到某个人并确认有人员在场，仍然是独立的职责。

后续笔记本 `code_samples/human-authorization-receipts.ipynb` 新增了第二种回执类型， `human.approval.v1`其封套结构与课程中的回执相同 (包含一个带类型的负载，并使用 Ed25519 对其规范化 JCS 字节进行签名， `signature` 对象位于已签名字节之外)。审批者密钥对 <strong>完整的规范操作及其摘要</strong>; 进行签名；智能体密钥则签署一项声明，其中包含 <strong>相同的操作摘要</strong> 以及一个 `parent_approval_ref`，即 `receipt_hash` 批准的 `previous_receipt_hash` ，与 `verify_chain` 你在上文构建的链中所用的约定相同。一个 <strong>会使用</strong> (相互独立且固定的密钥注册表)来验证这两种凭证（审批者密钥与智能体密钥），因此代码路径是共用的，但两者的授权主体始终彼此独立。

谨慎地说，这带来的保障是： *固定的审批者密钥签署了这一确切的
操作，随后智能体密钥签署了一项携带相同操作摘要的声明.*
这是有用的证据，但其本身并不能证明操作已执行。要
控制执行，必须在
实际执行方边界处预留并仅使用一次确切的批准；对于未知的服务提供商结果，必须保持未知状态，而不能
盲目重试。笔记本中的拒绝测试样例会测试回执链层：

- 篡改、混淆代理、任一方的伪造密钥，以及格式错误的输入；
- <strong>权限过期</strong>: 签名仍然通过验证，但仍被拒绝，因为策略版本已变更、审批者密钥已从固定注册表中轮换移除，或批准在所提供的验证时间之前已过期；
- <strong>摘要替换</strong>: 一张签名有效的操作回执指向某个 <em>真实的</em> 批准，但该批准绑定的是一项 <em>不同的</em> 规范化操作。

每种失败都会因不同原因而被拒绝，因此审计员阅读拒绝信息时，可以判断是授权已过期，还是所声称的操作发生了变化。验证是只读且可重复的：它不会消耗批准，也不会调用服务提供商。单独的执行方需要持久且原子的重放保护，并明确区分成功、失败和未确定的结果。人工审批回执是本课定义的一种教学组合，并非由 `draft-farley-acta-signed-receipts`.

## 生产环境参考资料

本课中的 Python 代码刻意保持精简，以便你阅读每一行并准确理解其作用。在生产环境中，你有两种选择：

1. **直接基于密码学原语构建.** 上面展示的 50 行代码足以满足许多用例。PyNaCl (Ed25519) 和 `jcs` 包 (规范化 JSON) 都是维护良好且经过审计的库。

2. **使用生产级凭证库.** 多个开源项目实现了相同的模式，并提供额外功能 (密钥轮换、批量验证、JWK Set 分发、与策略引擎集成):
   - 签名流水线采用一份独立 IETF Internet-Draft 中的 JCS 和签名范围约定 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本课采用扁平化的教学凭证，不同于该草案的 `{payload, signature}` 信封结构，并不声称是符合草案的实现。该草案发布了一套共享一致性测试套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 供以其线格式为目标的实现使用。
   - Microsoft Agent Governance Toolkit 将凭证与基于 Cedar 的策略决策结合使用；端到端示例请参阅该仓库中的教程 33。
   - 其中 `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 包提供基于 Node 的凭证签名和离线验证实现，旨在为任意 MCP 服务器提供具有防篡改能力的审计轨迹。它还包括等待联合签名的流程：暂停的操作会生成一份绑定到该操作摘要的批准凭证 (桌面流程由 WebAuthn 支持)，与上面人工授权笔记本中的批准凭证模式相同。
   - 其中 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 在 Python 中提供相同的 Ed25519 + JCS 签名模式，并集成 LangChain 和 CrewAI，包括已发布的交叉验证测试向量以及通过以下渠道贡献的合规映射： [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互补的精确操作执行约束层：可离线验证的批准凭证、固定信任的 WebAuthn 或法定人数授权、执行器边界处的一次性使用，以及明确的结果不确定处理路径。其框架适配器将凭证视为必要证据，而非外部效果已经发生的证明。

自行构建还是使用库的选择，类似于自己编写 JWT 库还是使用经过测试的库：两者都合理；使用库可以节省时间并缩小审计范围，从头构建则迫使你理解每个原语。本课教授从头构建的方法，让你具备选择任一方案的基础。

## 知识检查

在进入实践练习之前，先检验一下你的理解。

**1. 一份凭证使用智能体的 Ed25519 私钥签名。审计员只有公钥，能否离线验证该凭证?**

<details>
<summary>答案</summary>

可以，密码学验证只需要公钥和已签名的字节。不过，
审计员仍须独立于凭证获取并固定信任所接受的公钥。
建立该信任配置后，无需进行网络调用。
</details>

**2. 攻击者修改了凭证的 `policy_id` 字段，声称该凭证受更宽松的策略约束。签名基于原始载荷生成。验证时会发生什么?**

<details>
<summary>答案</summary>

验证失败。签名基于原始载荷的规范化字节计算；修改任何载荷字段都会改变这些字节，从而使签名失效。攻击者需要私钥才能生成新的有效签名，而他们没有私钥。
</details>

**3. 为什么凭证包含 `tool_args_hash` 和 `result_hash` 而不是原始参数和结果?**

<details>
<summary>答案</summary>

有两个原因。首先，凭证可能需要在泄露原始内容 (个人身份信息、业务数据) 会造成问题的环境中归档或传输。使用哈希既能减小凭证大小，又能保护内容隐私；审计员通过另行存储的实际内容副本验证哈希是否匹配。其次，哈希的大小固定；无论输入和输出有多大，含哈希的凭证大小都有上限。
</details>

**4. `previous_receipt_hash` 字段将每份凭证与其前一份凭证关联。如果攻击者悄悄删除链中间的一份凭证，什么会失效?**

<details>
<summary>答案</summary>

被删除凭证之后的所有凭证。它们的 `previous_receipt_hash` 字段不再与实际链匹配 (因为它们引用的凭证已不存在，或者链现在指向了不同的前序凭证)。为了掩盖删除行为，攻击者必须重新签署之后的每份凭证，而这需要签发方的私钥。使用任何其他密钥重新签名，在用签发方密钥检查时都会失败。
</details>

**5. 一份凭证验证通过。这是否证明智能体的操作正确、合理或符合策略?**

<details>
<summary>答案</summary>

不能。在固定信任的密钥和链上下文下，有效凭证证明签名可归属于相应密钥、
内容完整，以及与所呈现的前序凭证存在关联。它不能证明
操作正确或已执行、策略已被评估、时间戳
可信，或记录集完整。这是本课最重要的界限。
</details>

## 实践练习

打开 `code_samples/18-signed-receipts.ipynb` 并完成全部四个部分：

1. **第 1 部分**: 签署你的第一份凭证并验证它。
2. **第 2 部分**: 篡改凭证并观察验证失败。
3. **第 3 部分**: 构建一条包含三份凭证的链并验证其完整性。
4. **第 4 部分**: 将该模式应用于使用 Microsoft Agent Framework 构建的智能体：为工具调用添加凭证签名，然后独立验证凭证。

**进阶挑战 1:** 在凭证模式中添加一个自行选择的字段 (例如用于追踪的请求 ID)，更新规范化签名逻辑以包含该字段，并确认凭证仍能通过验证。然后在签名后修改该字段，确认验证失败。这将帮助你理解规范化编码中的每个字节如何影响签名。

**进阶挑战 2:** 将你的两份凭证组合后计算 SHA-256 哈希 (按确定顺序拼接它们的规范化字节) ，并在签名前将所得摘要作为新字段嵌入第三份凭证。验证三份凭证仍能通过验证。你刚刚构建了一个单步包含证明：持有第三份凭证的任何人都可以证明前两份凭证在签名时已存在，而无须披露其内容。这就是选择性披露凭证大规模使用的模式 (Merkle 承诺，RFC 6962).

## 总结

加密凭证为 AI 智能体提供的审计轨迹具有以下特性：

- <strong>在固定信任下可独立验证</strong>: 拥有受信任公钥和已签名字节的一方，无需依赖服务即可验证。
- <strong>篡改可检测</strong>: 任何修改都会使签名失效。
- <strong>可移植</strong>: 凭证是一个小型 JSON 文件，可以在任何地方归档、传输和验证。
- <strong>符合标准</strong>: 基于 Ed25519 (RFC 8032)、JCS (RFC 8785)和 SHA-256，这些都是广泛部署的原语。

它们不能替代输入验证、策略执行、执行器准入、
结果证据、完整性控制或身份基础设施。它们是
这些层的基础。在受监管或多组织工作流中，凭证使特定的
签发方声明能够根据审计员自己的信任配置进行独立核查。

最重要的结论：凭证证明特定密钥签署了特定
内容。凭证中携带的时间戳是签署者的断言，除非另有时间证明。
凭证不能证明其内容真实、操作已执行或
记录集完整。务必牢记这些区别。

## 生产环境检查清单

当你准备从本课过渡到在真实环境中部署带凭证签名的智能体时：

- [ ] **将签名密钥移出开发者笔记本电脑.** 使用 Azure Key Vault、AWS KMS 或硬件安全模块。用于签署凭证的私钥绝不能存放在源代码管理中，也不能以明文形式存放在应用程序机器上。
- [ ] **建立验证方的密钥信任.** 通过 JWK Set 或注册表发布密钥，然后让依赖方在各个凭证之外固定信任所接受的签发方身份、密钥集和轮换策略。仅凭内嵌密钥不能作为信任锚。
- [ ] **在外部锚定凭证链.** 定期将最新的链头哈希写入透明日志 (Sigstore Rekor、RFC 3161 时间戳机构或第二个内部系统) 以便外部各方能够确认“该链在此时已存在”。
- [ ] **以不可变方式存储凭证.** 仅追加 Blob 存储 (采用不可变性策略的 Azure Storage、AWS S3 Object Lock) 可防止内部人员在存储层改写历史。
- [ ] **确定保留期限.** 许多合规制度要求保留多年。应为凭证增长做好规划 (每份凭证约为 ~500 字节；每天调用 10K 次的智能体每年产生约 ~1.8 GB).
- [ ] **记录凭证未涵盖的范围.** 凭证证明归属、完整性和顺序。你的运维手册应明确列出哪些额外控制 (输入验证、策略执行、速率限制、身份基础设施) 在治理体系中与凭证共同发挥作用。

### 还有关于保护 AI 智能体的问题吗

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) ，与其他学习者交流、参加答疑时段，并获取 AI 智能体相关问题的解答。

## 本课之外

本课介绍了单份凭证签名和哈希链序列。随着治理体系逐步成熟，你可能会遇到由相同原语组合而成的几种更高级模式：

- **选择性披露.** 当凭证的字段分别进行承诺时 (RFC 6962 风格的 Merkle 树)，你可以向特定审计员披露特定字段，并在不暴露其余字段的情况下证明它们未被更改。当同一份凭证既要满足全面审计 (要求完整性) 又要满足 GDPR 等数据最小化法规 (要求审计员看到的信息尽可能少).
- **凭证撤销.** 如果签名密钥泄露，你需要一种方法，将从某个时间点起使用该密钥签署的所有凭证标记为不可信。标准模式包括：使用短期签名密钥并发布撤销列表，或者使用包含撤销条目的透明日志。
- **双边 / 拆分签名凭证.** 某些实现将签名载荷拆分为执行前 (`authorization_*`) 和执行后 (`result_*`) 两部分，分别独立签名。当授权决策和观察到的结果由不同参与方或在不同时间产生时，这种方式很有用。它可作为本课所授凭证格式之上的附加扩展。
- **载荷组成.** 凭证封存你放入以下位置的任何字节： `result_hash`。实际载荷通常比单个工具调用结果更丰富：决策前推理 (模型预测、考虑过的选项、证据及其完整性、风险状况、问责链、关卡结果) 都可以放入载荷中，由一份凭证封存。这既保持了凭证格式的精简，又允许载荷模式针对不同领域演进。
- **跨实现一致性.** 同一凭证格式的多个独立实现 (Python、TypeScript、Rust、Go) 使用共享测试向量进行交叉验证。如果你自行构建实现，使用已发布的测试向量进行验证可以确认线格式兼容性。
- **后量子迁移.** Ed25519 目前已广泛部署，但不具备抗量子攻击能力。仅有 `alg` 标签并不等于完成迁移：配置规范必须定义 ML-DSA 密钥编码、规范化签名字节、验证、依赖方策略、降级攻击防护和过渡语义。在声称兼容之前，应针对共享测试向量规划并测试双签名过渡。

## 其他资源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：用于机器间访问控制的签名决策凭证</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的负责任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲线数字签名算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 规范化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：证书透明度</a> (选择性披露凭证使用的 Merkle 树构造)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教程 33：可离线验证的决策凭证</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨实现一致性测试向量</a> 适用于本课使用的凭证格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文档</a> (Python 中的 Ed25519)

## 上一课

[创建本地 AI 智能体](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->