# 示例回执样本

四个预先生成的回执文件，无需运行笔记本即可检查。

| 文件 | 说明 |
|---|---|
| `01_valid_receipt.json` | 一个有效的签名回执，用于一次 `lookup_flights` 工具调用。验证结果为 True。 |
| `02_tampered_receipt.json` | 同一回执在签名后修改了一个字段。验证结果为 False。 |
| `03_chain_three_receipts.json` | 一条包含三个有效回执的链 (search、hold、book) ，并由 `previous_receipt_hash` 将每个回执链接到前一个回执。 |
| `04_resigned_receipt.json` | 同一回执遭到篡改，随后又由攻击者重新签名，并嵌入了攻击者自己的公钥。使用其中的密钥验证时会通过；使用签发者的密钥验证时则会失败。 |

这些样本直接使用 Ed25519 对载荷的规范 JCS 字节进行签名。
SHA-256 仍用于内容摘要和回执链链接，但不会作为
签名前的额外预哈希。

## 验证样例

在 `18-signed-receipts.ipynb`中，先运行 Setup 和第 1 至第 3 节。
第 3 节定义了 `verify_chain`；仅运行第 1 和第 2 节还不够。
然后在新单元格中运行以下代码块，并将笔记本的工作目录
设为 `18-securing-ai-agents/code_samples`。下面的样本文件路径均相对于
该目录。

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### 不使用 Jupyter 检查示例

在仓库根目录中安装本课程的依赖项，然后运行：

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

这些测试会运行笔记本中的 Python 示例以及上面的完整 README 代码块。
它们还会检查验证器是否会拒绝遭到篡改的内容和未固定的密钥。测试会跳过笔记本中的
设置单元格，因为依赖项 `%pip` 是单独安装的。它们不会修改笔记本或样本文件。
这些测试不会修改笔记本或样本文件。

## 这些文件的生成方式

这些样本使用与笔记本相同的代码路径，并采用一个固定的签名密钥
和固定时间戳，以确保字节级可复现。重新生成方法：

```bash
python3 generate_fixtures.py
```

(脚本位于 `generate_fixtures.py` 此目录中。)

`../test_signed_receipts.py` 会自动检查以上所有内容：它会运行
笔记本中的代码，使用笔记本的
`verify_receipt` 以及 `verify_chain`，并确认重新生成这些
样本文件会得到完全相同的字节。从 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 学生检查原始 JSON 能学到什么

阅读原始回执格式能帮助学生建立直觉，而笔记本中的单元格并不总能提供这种直觉。学生略读 JSON 时，往往会注意到：
学生略读 JSON 时，往往会注意到：

1. 签名是一个不透明的 base64url 字符串，但其他所有字段都是普通的
   可读 JSON。签名不会加密内容，而是对内容进行认证。
2. 该 `public_key` 嵌入在回执中，这使文件
   可以独立使用，但审计者并不会以它作为验证依据。将
   `02_tampered_receipt.json` 与 `04_resigned_receipt.json`进行比较：两者都在签名后被
   篡改，但第二个样本由攻击者使用攻击者的
   自己的密钥重新签名，因此它可以通过其携带的密钥验证。嵌入的密钥
   能说明文件内部一致。只有从
   其他地方获取的密钥才能说明是谁签发了它。
3. 修改任何字段中除 `signature`之外的任意一个字符，然后
   将此文件与 `02_tampered_receipt.json`重新比较，就能让
   字节级机制变得具体直观。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->