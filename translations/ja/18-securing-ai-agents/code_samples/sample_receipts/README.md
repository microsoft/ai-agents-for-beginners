# レシートのサンプルフィクスチャ

ノートブックを実行せずに確認できる、事前生成済みのレシートファイル4つ。

| ファイル | 内容 |
|---|---|
| `01_valid_receipt.json` | 次の `lookup_flights` ツール呼び出しに対する、有効な署名付きレシート。検証結果はTrue。 |
| `02_tampered_receipt.json` | 署名後に1つのフィールドを変更した、同じレシート。検証結果はFalse。 |
| `03_chain_three_receipts.json` | 有効なレシートが3つ連なったチェーン（ (search、hold、book) ）で、 `previous_receipt_hash` それぞれが直前のレシートにリンクされている。 |
| `04_resigned_receipt.json` | 改ざん後に攻撃者が再署名した同じレシート。攻撃者自身の公開鍵が埋め込まれている。埋め込まれた鍵では検証に成功するが、発行者の鍵では失敗する。 |

フィクスチャでは、ペイロードの正規化されたJCSバイト列にEd25519で直接署名しています。
SHA-256はコンテンツダイジェストとレシートチェーンのリンクには引き続き使用されますが、
署名前の追加の事前ハッシュには使用されません。

## サンプルを検証する

では `18-signed-receipts.ipynb`、まずSetupとSections 1〜3を実行してください。
Section 3では `verify_chain`を定義します。Sections 1と2だけでは不十分です。
次に、ノートブックの作業ディレクトリを
に設定したうえで、新しいセルで次のブロックを実行してください。 `18-securing-ai-agents/code_samples`。以下のフィクスチャのパスは、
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

### Jupyterを使わずに例を確認する

リポジトリのルートから、レッスンの依存関係をインストールして、次を実行します。

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

これらのテストでは、ノートブックのPythonの例と、上記のREADMEのブロックそのものを実行します。
また、改ざんされた鍵やピン留めされていない鍵が検証器によって拒否されることも確認します。
ノートブックの `%pip` セットアップセルは、依存関係を別途インストールするため、テストではスキップします。
ノートブックやフィクスチャは変更しません。

## 生成方法

フィクスチャはノートブックと同じコードパスを使い、バイト単位で再現可能になるよう、署名鍵とタイムスタンプを固定しています。再生成するには、
次を実行します。

```bash
python3 generate_fixtures.py
```

(スクリプトはこのディレクトリの `generate_fixtures.py` にあります。)

`../test_signed_receipts.py` は、次の処理を実行して、これらすべてを自動的に確認します。
ノートブックのコードを実行し、この4つのフィクスチャをノートブックの
`verify_receipt` および `verify_chain`で検証し、
フィクスチャを再生成するとバイト列が完全に一致することを確認します。 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 生のJSONを確認して学生が学ぶこと

生のレシート形式を読むことで、ノートブックのセルだけでは得られない直感が養われます。
JSONをざっと見た学生は、次の点に気づくことがよくあります。

1. 署名は不透明なbase64url文字列ですが、それ以外のフィールドはすべて
   読みやすいJSONです。署名は内容を暗号化するのではなく、内容を証明します。
2. この `public_key` はレシートに埋め込まれているため、ファイルは自己完結していますが、監査担当者が検証に使う鍵ではありません。
   を比べてみましょう。
   `02_tampered_receipt.json` と `04_resigned_receipt.json`はいずれも署名後に変更されていますが、2つ目は攻撃者自身の鍵で再署名されているため、それに含まれる鍵では検証に成功します。埋め込まれた鍵からわかるのは、
   ファイルの内部整合性が保たれていることです。
   誰が発行したかを示すのは、別の場所から入手した鍵だけです。
   の外側にある任意のフィールドの1文字を変更し、
   でこのファイルを再比較すると、
3. バイト単位の仕組みを具体的に理解できます。 `signature`を変更してから、
   、 `02_tampered_receipt.json`が
   バイト単位の仕組みを具体的に理解できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->