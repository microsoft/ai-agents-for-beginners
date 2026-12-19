# ノートブックの構造

Jupyterノートブックは、次のような大まかな構造を持つJSONドキュメントです：

- `nbformat` と `nbformat_minor`
- `metadata`
- `cells` (Markdownセルとコードセルのリスト)

プログラムで編集する際は `.ipynb` ファイル：

- 維持し `nbformat` と `nbformat_minor` をテンプレートから引き継ぎます。
- 順序付きリストである `cells` として維持し、意図的な場合を除いて並べ替えないでください。
- コードセルでは、 `execution_count` を `null` に設定します。不明な場合は
- コードセルでは、 `outputs` を、ひな形を作成する際は空のリストに設定します。
- Markdownセルでは、次の項目を保持します： `cell_type="markdown"` と `metadata={}`.

同梱テンプレートを使ったひな形作成、または `new_notebook.py` (たとえば `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) を使い、生のノートブックJSONを手作業で作成するのは避けてください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->