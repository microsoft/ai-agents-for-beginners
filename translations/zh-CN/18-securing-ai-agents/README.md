[观看课程视频：使用加密回执保护 AI 代理](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(课程视频和缩略图将在合并后由 Microsoft 内容团队添加，遵循第 14 课的 / 第 15 课模式。)_

# 使用加密回执保护 AI 代理

## 简介

本课将介绍：

- 为什么 AI 代理的审计跟踪对合规、调试和信任至关重要。
- 什么是加密回执，以及它与未签名的日志行有何不同。
- 如何用纯 Python 为代理的工具调用生成签名回执。
- 如何离线验证回执并检测篡改。
- 如何将回执串联起来，使删除或重排其中一条回执会破坏整个链。
- 回执能证明什么，以及明确不能证明什么。

## 学习目标

完成本课后，你将了解如何：

- 识别促使我们为代理操作建立加密溯源机制的故障模式。
- 对规范化 JSON 载荷生成 Ed25519 签名回执。
- 仅使用签名者的公钥独立验证回执。
- 通过对修改后的回执重新运行验证来检测篡改。
- 构建哈希链式回执序列，并说明该链为何重要。
- 认识回执证明能力的边界 (归属、完整性、顺序) 以及回执不能证明的内容 (操作是否正确、策略是否合理).

## 问题：代理的审计跟踪

设想你为 Contoso Travel 部署了一个 AI 代理。该代理会读取客户请求、调用航班 API 查询选项，并代表客户预订座位。上一季度，该代理处理了 50,000 笔预订。

今天，一位审计员来了。他们提出一个简单的问题：“给我看看你的代理做了什么。”

你交出了日志文件。审计员看了看，又提出了更棘手的问题：“我怎么知道这些日志没有被编辑过？”

这就是审计跟踪问题。如今，大多数代理部署依赖于：

- <strong>应用程序日志</strong>: 由代理自身写入，任何拥有文件系统访问权限的人都可以编辑。
- <strong>云日志服务</strong>: 在平台层面具有防篡改能力，但前提是审计员信任平台运营方。
- <strong>数据库事务日志</strong>: 适用于数据库更改，但不适用于任意工具调用。

这些方法都无法回答审计员的问题，除非审计员必须信任某个人或组织 (你、你的云服务提供商、你的数据库供应商)。对于内部用途，这种信任通常可以接受。但对于受监管的工作负载 (金融、医疗保健，以及任何受《欧盟人工智能法案》约束的领域)，则不可接受。

加密回执通过生成可独立验证的签名声明，缩小了这个问题的范围。审计员仍然需要其他渠道提供的理由，才能信任签名密钥以及生成该声明的组件。嵌入式密钥只能证明自洽性，
而不能证明签发者身份或强制执行环节。
嵌入式密钥只能证明自洽性，
而不能证明签发者身份或强制执行环节。

## 什么是加密回执？

回执是一个记录代理操作并带有数字签名的 JSON 对象。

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

以下三个属性发挥了作用：

1. <strong>签名</strong>. 回执由代理网关使用 Ed25519 私钥签名。任何持有相应公钥的人都可以离线验证签名。依赖方必须固定该密钥，或从回执之外的可信注册表中解析该密钥。对任何已签名字段的篡改都会使签名失效。

2. <strong>规范编码</strong>. 签名前，回执会使用 JSON Canonicalization Scheme 序列化 (JCS，RFC 8785)。这样可确保生成相同逻辑回执的两个实现会产生逐字节相同的输出。如果不进行规范化，不同的 JSON 序列化器会为相同内容生成不同的签名。

3. <strong>哈希链</strong>. 该 `previous_receipt_hash` 字段将每条回执与前一条回执关联起来。删除或重排回执会破坏所呈现的序列。要检测截断或由签名者控制的重写，还需要固定当前链头、由独立方见证的检查点，或经过身份验证的封闭总体承诺。

这些属性共同提供三项保证：

- <strong>归属于某个密钥</strong>: 此密钥签署了此内容。要确定组织或个人身份，需要可信的密钥绑定。
- <strong>完整性</strong>: 自签名后，内容未曾更改。
- <strong>已验证序列中的顺序</strong>: 此回执与该前序回执相连。

## 用 Python 生成回执

生成回执不需要特殊库。加密原语广泛可用，实现逻辑只需几十行 Python 代码。

动手练习 `code_samples/18-signed-receipts.ipynb` 会演示完整流程。受源代码控制的 `code_samples/18-signed-receipts.execution-receipt.json` 会记录最近一次干净执行的确切笔记本哈希、Python 环境、单元格数量和检查结果，而不会更改课程中保存的输出。概要版本如下：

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

验证是逆向操作：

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

此函数接收一条回执和签发者的公钥，并返回 `True` （签名有效时） `False` 否则返回，包括输入格式错误的情况。无需网络调用，也不需要验证服务：只要你持有签发者的密钥，验证就完全可以在本地离线进行。但验证仍然需要该密钥，而且它必须来自回执本身以外的来源。

要了解篡改检测的实际效果，笔记本会演示：

1. 生成有效回执并确认其通过验证。
2. 修改 `tool_args_hash` 字段中的一个字节。
3. 重新运行验证并观察验证失败。
4. 再次篡改，但这次使用攻击者生成的密钥重新签名，并将该密钥嵌入回执。

值得仔细思考的是第 4 步。该回执在内部是一致的：其签名确实适用于其内容和所携带的密钥，因此用回执内的密钥验证会成功。只有用签发者的真实密钥检查时，它才会失败。第 2、3 步能发现没有重新签名的攻击者；第 4 步则能发现确实重新签名的攻击者。

这实际演示了回执具有防篡改能力：只要使用攻击者无法提供的密钥进行验证，对任何已签名字段的更改都会破坏签名。 `signature` 对象本身不在已签名字节范围内，因此用于验证的密钥必须来自回执以外的来源。

## 为多步骤代理串联回执

单个签名回执保护一项操作。回执链则保护一系列操作。

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

每条回执都会记录前一条回执的哈希值。若要悄悄删除回执 2，攻击者必须：

- 修改回执 3 的 `previous_receipt_hash` 字段 (这会破坏回执 3 的签名)；或者
- 为修改后的回执 3 伪造新签名 (这需要代理的私钥).

如果私钥保存在硬件密钥保管库中，且验证者使用独立获取的签发者公钥检查每条回执 (例如已发布的 JWK Set 或固定的配置值)，这两种攻击都无法在不被发现的情况下实施。将密钥发布在每条回执中并不足够：攻击者可以改用自己的密钥重新签名，并嵌入自己的密钥，这就是 fixture `04_resigned_receipt.json`.

笔记本会演示：

1. 构建由三条回执组成的链。
2. 验证每条回执的 `previous_receipt_hash` 是否与前一条回执的实际哈希值相符。
3. 篡改中间的一条回执，并观察链恰好在该处断裂。

通过这种方式，你可以生成审计跟踪，供外部审计员在信任你可变的日志存储的情况下验证
自己的固定签发者密钥和链检查点。

## 回执能证明什么 (以及不能证明什么)

这是本课最重要的部分。回执功能强大，但其能力有边界。

**回执能证明三件事:**

1. <strong>归属</strong>: 特定密钥签署了特定载荷。
2. <strong>完整性</strong>: 自签名后，载荷未曾更改。
3. <strong>所呈现并经过验证的序列中的顺序</strong>: 此回执与该前序回执相连。

**回执不能证明:**

1. <strong>正确性</strong>: 代理的操作是正确的。错误答案和正确答案都可以同样顺利地生成签名回执。
2. <strong>策略合规性</strong>: 回执中引用的策略 `policy_id` 是否确实经过评估，或者若经过检查，该策略是否会允许此操作。回执记录的是声称的内容，而不是实际执行的内容。
3. <strong>密钥之外的身份</strong>: 回执表示“此密钥签署了此内容”，而不是“此人授权了此操作”。将密钥关联到个人或组织需要单独的身份基础设施 (例如目录、公钥注册表等。).
4. <strong>输入的真实性</strong>: 如果代理收到经过操纵的提示并据此采取行动，回执会如实记录该操作。回执处于输入验证之后，不能替代输入验证。
5. <strong>执行或现实世界中的效果</strong>: 调用后的回执记录的是签发者声称发生的事情。要证明操作已被接收，或核对外部效果，需要来自实际执行者或提供商边界的证据。
6. <strong>完整性</strong>: 缺少回执可能意味着操作被阻止、被省略、丢失或未被记录。只有在经过身份验证的封闭总体中，缺失才能成为证据。
7. <strong>可信时间</strong>: 已签名的时间戳只能证明签名者提供了该值，不能证明该值正确。可信时间需要单独的时间机构或经见证的检查点。

**回执中的密钥不是你用于验证的密钥.** 这与第 3 点相呼应，也是唯一一个必须改变代码而不仅是改变理解的地方。上例中的 `public_key` 是为了让示例自包含。验证者绝不能信任它。任何人都可以获取一条回执、修改它、用自己生成的密钥签名并将该密钥嵌入其中；这样得到的结果用它自身的密钥验证时会完全通过。这就是 fixture `04_resigned_receipt.json` 中的 `sample_receipts/`，也正因为如此， `verify_receipt` 上面的代码会将密钥作为参数传入，而不是从回执中读取密钥。从其他可信来源独立获取签发者的密钥，例如从下面“生产环境检查清单”中的 JWK Set 获取，或使用你事先固定的其他信任锚，然后用该密钥进行验证。使用与回执在同一信封中提供的密钥验证签名，只能证明该信封自洽。

这一边界之所以重要，有两个原因：

- 它能说明回执的用途：即使跨越组织边界，也能使代理行为可审计且具有防篡改能力。
- 它也能说明你仍需要哪些额外层：输入验证 (第 6 课)、策略执行 (下文简要介绍)以及身份基础设施 (不在本课范围内).

一个常见的错误是认为“我们有回执”就意味着“我们受到治理”。事实并非如此。回执是基础。治理是你在此基础上构建的系统。

## 将审批者签名绑定到确切操作

上文第 3 项值得单独成节：操作回执表示“此密钥签署了此内容”，绝不表示“某个人授权了此操作”。对于高风险操作 (退款、删除、电汇)，可以使用单独的审批者签名来绑定确切操作。将该密钥关联到某个人并检查该人员是否在场，仍是独立的职责。

后续笔记本 `code_samples/human-authorization-receipts.ipynb` 增加了第二种回执类型， `human.approval.v1`其信封格式与课程中的回执相同 (这是一个类型化载荷，使用 Ed25519 对其规范化 JCS 字节进行签名，并将 `signature` 对象置于已签名字节之外)。审批者密钥会对 <strong>完整规范化操作及其摘要</strong>; 代理密钥会签署一项声明，其中包含 <strong>相同的操作摘要</strong> 以及一个 `parent_approval_ref`；其中的 `receipt_hash` 采用与你在上文构建的链中 `previous_receipt_hash` 相同的约定。一个 `verify_chain` 会在 <strong>各自独立固定的密钥注册表</strong> (（审批者密钥与代理密钥）)下同时验证这两种制品，因此代码路径共用，但授权方始终彼此独立。

谨慎地说，这带来的属性是： *固定的审批者密钥签署了这项确切的
操作，随后代理密钥签署了一条携带相同操作摘要的声明。.*
这是有用的证据，但它本身并不能证明操作已执行。要
控制执行，还必须在实际执行者边界保留并仅消费一次确切的审批；对于未知的提供商结果，必须继续视为未知，而不能
盲目重试。笔记本中的拒绝用例会测试回执链层：
篡改、混淆代理、双方伪造密钥以及格式错误的输入；

- 篡改、混淆代理、伪造任一方的密钥，以及格式错误的输入；
- <strong>授权过期</strong>: 即使签名仍然有效，也会被拒绝，因为策略版本已变更、审批者密钥已从固定注册表中轮换移除，或审批在提供的验证时间之前已过期；
- <strong>摘要替换</strong>: 一条有效签名的操作回执指向了一个 <em>真实的</em> 审批，但该审批绑定的是一项 <em>不同的</em> 规范化操作。

每种失败都会因不同原因而被拒绝，因此审计员阅读拒绝记录时，可以判断是授权过期，还是所声称的操作发生了变化。验证是只读且可重复的：它不会消费审批，也不会调用提供商。独立的执行器需要持久化、原子化的重放保护，并明确处理成功、失败和结果不确定的情况。人工审批回执是本课程定义的一种教学性组合，并非由以下内容定义的回执类型： `draft-farley-acta-signed-receipts`.

## 生产环境参考资料

本课中的 Python 代码刻意保持精简，这样你可以逐行阅读，并准确理解每一步发生了什么。在生产环境中，你有两个选择：

1. **直接基于密码学原语构建.** 上面看到的 50 行代码足以满足许多使用场景。PyNaCl (Ed25519) 和 `jcs` 软件包 (规范化 JSON) 都是维护良好且经过审计的库。

2. **使用生产级凭证库.** 有几个开源项目实现了相同模式，并提供了额外功能 (密钥轮换、批量验证、JWK Set 分发、与策略引擎集成):
   - 签名流程采用了独立 IETF Internet-Draft 中的 JCS 和签名范围约定 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)，第 02 版)。本课使用的扁平教育性凭证与该草案的 `{payload, signature}` 信封不同，也不宣称是符合规范的实现。该草案为目标线格式的实现发布了共享一致性测试套件 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 。
   - Microsoft Agent Governance Toolkit 将凭证与基于 Cedar 的策略决策组合在一起；端到端示例请参阅该仓库中的教程 33。
   - 这款 `protect-mcp` (npm) 和 `@veritasacta/verify` (npm) 软件包提供基于 Node 的凭证签名和离线验证实现，旨在为任何 MCP 服务器封装防篡改审计跟踪，包括一种等待共同签署的流程：暂停的操作会生成一份与操作摘要绑定的审批凭证 (在桌面流程中由 WebAuthn 支持)，与上面的人类授权笔记本采用相同的审批凭证模式。
   - 这款 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 在 Python 中提供相同的 Ed25519 + JCS 签名模式，并集成 LangChain 和 CrewAI；它还包含已发布的交叉验证测试向量，以及通过以下项目贡献的合规性映射： [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 提供互补的精确操作强制执行层：可离线验证的审批凭证、固定的 WebAuthn 或法定人数授权、在执行器边界进行一次性使用，以及明确的结果未定处理路径。其框架适配器将凭证视为必要证据，而非外部效果已发生的证明。

自行实现还是使用库，这个选择类似于自行编写 JWT 库还是使用经过测试的库：两种做法都合理；库能节省时间并缩小审计范围；从头实现则会迫使你理解每个原语。本课教授从头实现的路径，让你为两种选择都打好基础。

## 知识检查

在开始练习之前，先测试一下你是否理解了这些内容。

**1. 使用代理的 Ed25519 私钥对凭证签名。审计员只有公钥。审计员能否离线验证该凭证?**

<details>
<summary>答案</summary>

可以，密码学验证只需要公钥和签名字节。
审计员仍必须独立于凭证获取并固定受信任的公钥。
建立该信任配置后，无需进行网络调用。
</details>

**2. 攻击者修改凭证中的 `policy_id` 字段，谎称该凭证受更宽松的策略约束。签名针对的是原始载荷。验证时会发生什么?**

<details>
<summary>答案</summary>

验证失败。签名是针对原始载荷的规范化字节计算的；修改任何载荷字段都会改变这些字节，从而使签名无效。攻击者需要私钥才能生成新的有效签名，但他们并没有私钥。
</details>

**3. 为什么凭证中包含一个 `tool_args_hash` 和一个 `result_hash` ，而不是原始参数和结果?**

<details>
<summary>答案</summary>

有两个原因。第一，在可能泄露原始内容会造成问题的环境中，凭证可能需要归档或传输 (个人身份信息、业务数据) 。哈希能让凭证保持精简并保护内容隐私；审计员可验证哈希是否与另行存储的实际内容副本相符。第二，哈希具有固定长度；无论输入和输出有多大，使用哈希的凭证大小都有上限。
</details>

**4. `previous_receipt_hash` 字段将每个凭证与其前一个凭证关联起来。如果攻击者悄悄从链中间删除一个凭证，哪些内容会失效?**

<details>
<summary>答案</summary>

被删除凭证之后的每个凭证。它们的 `previous_receipt_hash` 字段将不再与实际链匹配 (因为它们引用的凭证已不存在，或者链现在指向了另一个前序凭证)。要隐藏删除行为，攻击者必须重新签署所有后续凭证，这需要签发方的私钥。使用其他任何密钥重新签名，在用签发方密钥检查时都会失败。
</details>

**5. 凭证验证通过了。这能证明代理的操作正确、可靠或符合策略吗?**

<details>
<summary>答案</summary>

不能。在固定的密钥和链上下文下，有效凭证可以证明签名归属、
内容完整性，以及与所提供前序凭证的链接。它不能证明
操作正确或已执行、策略已评估、时间戳
可信，或记录集完整。这是本课最重要的边界。
</details>

## 练习

打开 `code_samples/18-signed-receipts.ipynb` 并完成全部四个部分：

1. **第 1 部分**: 为你的第一份凭证签名并进行验证。
2. **第 2 部分**: 篡改凭证并观察验证失败。
3. **第 3 部分**: 构建包含三个凭证的链并验证链的完整性。
4. **第 4 部分**: 将该模式应用于使用 Microsoft Agent Framework 构建的代理：为工具调用封装凭证签名，然后独立验证凭证。

**进阶挑战 1:** 为凭证架构扩展一个由你自行选择的字段 (例如用于跟踪的请求 ID)，更新规范签名逻辑以纳入该字段，并确认凭证仍可通过验证实现往返处理。然后在签名后修改该字段，并确认验证失败。这会促使你理解规范编码中的每个字节如何参与签名。

**进阶挑战 2:** 将两份凭证的 SHA-256 哈希组合起来 (按确定性顺序拼接它们的规范字节) 并在第三份凭证签名前，将生成的摘要嵌入为一个新字段。验证这三份凭证都仍可往返处理。你刚刚构建了一个单步包含证明：任何持有第三份凭证的人都能证明前两份凭证在它签署时已经存在，而无需透露它们的内容。这正是选择性披露凭证大规模使用的模式 (默克尔承诺，RFC 6962).

## 总结

密码学凭证为 AI 代理提供了审计跟踪，具备以下特点：

- <strong>在固定信任下可独立验证</strong>: 持有受信任公钥和签名字节的一方，无需依赖服务即可进行验证。
- <strong>防篡改</strong>: 任何修改都会使签名失效。
- <strong>可移植</strong>: 凭证是一个小型 JSON 文件；可以在任何地方归档、传输和验证。
- <strong>符合标准</strong>: 基于 Ed25519 (RFC 8032)、JCS (RFC 8785)以及 SHA-256，这些都是广泛部署的原语。

它们不能替代输入验证、策略强制执行、执行器准入、
结果证据、完整性控制或身份基础设施。它们是这些层的基础。
在受监管或多组织工作流程中，凭证使特定的
签发方声明能够依据审计员自己的信任配置进行独立核验。

最重要的结论：凭证证明特定密钥签署了特定
内容。除非另有独立的时间认证，否则凭证携带的时间戳只是签署方的声明。
凭证不能证明其中的内容属实、某项操作已经执行，或
记录集完整。务必严格区分这些概念。

## 生产环境检查清单

准备好从本课迈向部署真实环境中使用签名凭证的代理时：

- [ ] **将签名密钥移出开发人员的笔记本电脑.** 使用 Azure Key Vault、AWS KMS 或硬件安全模块。用于签署凭证的私钥绝不能存放在源代码管理中，也不能以明文形式保存在应用程序计算机上。
- [ ] **建立验证方密钥信任.** 通过 JWK Set 或注册表发布密钥，然后让依赖方在各凭证之外固定受信任的签发方身份、密钥集和轮换策略。凭证内嵌的密钥本身不能作为信任锚。
- [ ] **在外部锚定凭证链.** 定期将最新的链头哈希写入透明度日志 (Sigstore Rekor、RFC 3161 时间戳授权机构，或第二个内部系统) 以便外部各方确认“这条链在此时已经存在”。
- [ ] **以不可变方式存储凭证.** 仅追加的 Blob 存储 (启用不可变策略的 Azure Storage、AWS S3 Object Lock) 可防止内部人员在存储层篡改历史记录。
- [ ] **确定保留期限.** 许多合规制度要求保留多年。请为凭证增长做好规划 (每份凭证约为 ~500 字节；每天进行 10K 次调用的代理每年会产生 ~1.8 GB).
- [ ] **记录凭证无法涵盖的内容.** 凭证可证明归属、完整性和顺序。你的运行手册应明确列出还需要哪些额外控制 (输入验证、策略强制执行、速率限制、身份基础设施) 来配合凭证构成你的治理方案。

### 还有更多关于保护 AI 代理的问题吗？

加入 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 与其他学习者交流、参加答疑时段，并获得 AI 代理相关问题的解答。

## 本课之外

本课介绍单份凭证签名和哈希链序列。同样的原语可以组合成一些更高级的模式，随着治理方案逐渐成熟，你可能会遇到这些模式：

- **选择性披露.** 当凭证的字段分别经过承诺 (RFC 6962 风格的默克尔树)时，你可以向特定审计员披露特定字段，并证明其余字段未被更改，而不必公开它们。当同一凭证既要满足全面审计 (（要求信息完整）) 又要满足 GDPR 等数据最小化法规时 (（要求审计员只看到必要的最少信息）).
- **凭证撤销.** 如果签名密钥遭到泄露，你需要一种方法，将该密钥在某个时间点之后签署的所有凭证标记为不可信。标准模式包括：使用短期签名密钥并发布撤销列表，或在透明度日志中记录撤销条目。
- **双边 / 拆分签名凭证.** 某些实现会将已签名载荷拆分为执行前 (`authorization_*`) 和执行后 (`result_*`) 两部分，并分别签名；当授权决策和观察到的结果由不同参与方或在不同时间产生时，这种做法很有用。它可以叠加在本课介绍的凭证格式之上。
- **载荷组合.** 凭证会封存你放入其中的任意字节 `result_hash`。现实世界中的载荷通常比单个工具调用结果更丰富：决策前推理 (模型预测、考虑过的选项、证据及其完整性、风险态势、问责链、关卡结果) 都可以放入载荷中，并由单份凭证封存。这样既能保持凭证格式精简，又允许载荷架构按领域逐步演进。
- **跨实现一致性.** 同一凭证格式的多个独立实现 (Python、TypeScript、Rust、Go) 可以使用共享测试向量进行交叉验证。如果你自行构建实现，依据已发布的测试向量进行验证，可以确认线格式兼容性。
- **后量子迁移.** Ed25519 目前已得到广泛部署，但不具备抗量子能力。仅仅加上 `alg` 标签并不等于完成迁移：配置文件必须定义 ML-DSA 密钥编码、规范签名字节、验证、依赖方策略、降级防护和过渡语义。在声称兼容之前，应针对共享测试向量规划并测试双签名过渡。

## 更多资源

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft：用于机器间访问控制的签名决策凭证</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 负责任 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032：Edwards 曲线数字签名算法 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785：JSON 规范化方案 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962：证书透明度</a> (选择性披露凭证使用的默克尔树构造)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit，教程 33：可离线验证的决策凭证</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">跨实现一致性测试向量</a> 适用于本课所用的凭证格式 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 文档</a> (Python 中的 Ed25519)

## 上一课

[创建本地 AI 智能体](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->