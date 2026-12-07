# サンプル領収書フィクスチャ

ノートブックを実行せずに確認できる、あらかじめ生成された4つの領収書ファイル。

| ファイル | 内容 |
|---|---|
| `01_valid_receipt.json` | 有効な署名済みレシート。対象は `lookup_flights` ツール呼び出し。検証結果はTrue。 |
| `02_tampered_receipt.json` | 署名後に1つのフィールドを変更した同じレシート。検証結果はFalse。 |
| `03_chain_three_receipts.json` | 有効なレシート3件の連鎖で、 (search、hold、book) で構成され、 `previous_receipt_hash` それぞれが前のレシートにリンクしています。 |
| `04_resigned_receipt.json` | 改ざんした後、攻撃者が自身の公開鍵を埋め込んで再署名した同じレシート。内部の鍵で検証できますが、発行者の鍵では検証に失敗します。 |

フィクスチャでは、ペイロードの正規化されたJCSバイト列に対してEd25519で直接署名しています。
SHA-256は、コンテンツダイジェストとレシートチェーンのリンクには引き続き使用されますが、署名前の
追加の事前ハッシュとしては使用されません。

## サンプルの検証

では `18-signed-receipts.ipynb`、まずSetupとセクション1〜3を実行してください。
セクション3では `verify_chain`を定義しています。セクション1と2だけでは不十分です。
次に、ノートブックの作業ディレクトリを
に設定した状態で、新しいセルに以下のブロックを実行してください。フィクスチャのパスは `18-securing-ai-agents/code_samples`を基準とした相対パスです。
そのディレクトリからの相対パスです。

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

### Jupyterを使わずにサンプルを確認する

リポジトリのルートから、レッスンの依存関係をインストールして、次を実行します。

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

これらのテストでは、ノートブック内のPythonの例と、上記のREADMEのブロックそのものを実行します。
また、改ざんされた鍵とピン留めされていない鍵が検証器に拒否されることも確認します。テストではノートブックの
をスキップします。依存関係は `%pip` セットアップセルをスキップします。依存関係は別途
インストールされます。ノートブックやフィクスチャは変更しません。

## これらの生成方法

フィクスチャは、ノートブックと同じコードパスを使用し、バイト単位で再現可能にするため、署名鍵とタイムスタンプを固定しています。再生成するには、
以下を実行します。

```bash
python3 generate_fixtures.py
```

(スクリプトは `generate_fixtures.py` このディレクトリにあります。)

`../test_signed_receipts.py` では、これらすべてを自動的に確認します。
ノートブックのコードを実行し、ノートブックの
`verify_receipt` と `verify_chain`を使って4つのフィクスチャを検証し、フィクスチャを再生成したときに
同一のバイト列になることを確認します。 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 生のJSONを調べて学生が学ぶこと

生のレシート形式を読むことで、ノートブックのセルだけでは必ずしも得られない直感が身につきます。
JSONにざっと目を通すと、次の点に気づく学生がよくいます。

1. 署名は不透明なbase64url文字列ですが、それ以外のフィールドはすべて
   読みやすいJSONです。署名は内容を暗号化するのではなく、その内容を証明します。
2. この `public_key` はレシートに埋め込まれているため、ファイルは
   自己完結していますが、監査人が照合に使う鍵ではありません。次のものを比較してください。
   `02_tampered_receipt.json` と `04_resigned_receipt.json`：どちらも署名後に変更されていますが、2つ目は攻撃者自身の鍵で再署名されているため、持ち込んでいる鍵で検証できます。埋め込み鍵が示すのは
   署名後に変更されていましたが、2つ目は攻撃者が
   持ち込んだ鍵で再署名されているため、そのファイルに含まれる鍵で検証できます。埋め込まれた鍵は、
   ファイルの内部整合性を示すだけです。発行者が誰かを示すのは、
   別途入手した鍵だけです。
3. の外にある任意のフィールドの文字を1つ変更し、その後 `signature`、
   このファイルと `02_tampered_receipt.json`を再比較すると、
   バイトレベルの仕組みが具体的にわかります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->