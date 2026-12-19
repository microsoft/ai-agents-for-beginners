---
name: jupyter-notebook
---
# Jupyter Notebookスキル

主に次の2つの用途向けに、整然として再現可能なJupyter Notebookを作成します。

- 実験と探索的分析
- チュートリアルと教育向けの手順解説

一貫した構成にし、JSONのミスを減らすため、同梱のテンプレートとヘルパースクリプトを優先して使用してください。

## 使用する場面
- 新しい `.ipynb` ノートブックをゼロから作成する。
- 大まかなメモやスクリプトを、構成の整ったノートブックに変換する。
- 既存のノートブックをリファクタリングし、再現性と読みやすさを高める。
- 他の人が読んだり再実行したりする実験やチュートリアルを作成する。

## 判断フロー
- 依頼が探索的、分析的、または仮説主導型の場合は、 `experiment`.
- 依頼が教育的、段階的、または特定の対象者向けの場合は、 `tutorial`.
- 既存のノートブックを編集する場合は、リファクタリングとして扱い、意図を保ちながら構成を改善します。

## スキルのパス (一度設定)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

ユーザー単位のスキルは次の場所にインストールされます `$CODEX_HOME/skills` (デフォルト: `~/.codex/skills`).

## ワークフロー
1. 目的を明確にする。
ノートブックの種類を特定します: `experiment` または `tutorial`.
目的、対象者、「完了」がどのような状態かを明確にします。

2. テンプレートからひな型を作成する。
生のノートブックJSONを手作業で作成せずに済むよう、ヘルパースクリプトを使用します。

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. 小さく実行可能な手順でノートブックを作成する。
各コードセルでは、1つの手順に集中します。
目的と期待される結果を説明する短いMarkdownセルを追加します。
短い要約で済む場合は、大きく冗長な出力を避けます。

4. 適切なパターンを適用する。
実験では、次の手順に従います: `references/experiment-patterns.md`.
チュートリアルでは、次の手順に従います: `references/tutorial-patterns.md`.

5. 既存のノートブックを扱う際は、安全に編集する。
ノートブックの構成を維持し、全体の流れが改善される場合を除き、セルの並べ替えは避けます。
全面的な書き直しより、対象を絞った編集を優先します。
生のJSONを編集する必要がある場合は、 `references/notebook-structure.md` を先に確認します。

6. 結果を検証する。
環境が許す場合は、ノートブックを先頭から最後まで実行します。
実行できない場合は、その旨を明記し、ローカルでの検証方法を示します。
最終確認には、次のチェックリストを使用します: `references/quality-checklist.md`.

## テンプレートとヘルパースクリプト
- テンプレートは `assets/experiment-template.ipynb` および `assets/tutorial-template.ipynb`.
- ヘルパースクリプトはテンプレートを読み込み、タイトルセルを更新して、ノートブックを書き出します。

スクリプトのパス:
- `$JUPYTER_NOTEBOOK_CLI` (インストール時のデフォルト: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 一時ファイルと出力の規則
- 中間ファイルには `tmp/jupyter-notebook/` を使用し、作業が終わったら削除します。
- 最終成果物は `output/jupyter-notebook/` このリポジトリで作業する場合は、の下に保存します。
- 安定した、内容の分かりやすいファイル名を使用します (例: `ablation-temperature.ipynb`).

## 依存関係 (必要な場合にのみインストール)
依存関係の管理には `uv` を優先して使用します。

ノートブックをローカルで実行する場合に使用できる任意のPythonパッケージ:

```bash
uv pip install jupyterlab ipykernel
```

同梱のひな型作成スクリプトはPython標準ライブラリのみを使用し、追加の依存関係は必要ありません。

## 環境
必須の環境変数はありません。

## 参照先一覧
- `references/experiment-patterns.md`: 実験の構成とヒューリスティック。
- `references/tutorial-patterns.md`: チュートリアルの構成と教育の流れ。
- `references/notebook-structure.md`: ノートブックJSONの形式と安全な編集ルール。
- `references/quality-checklist.md`: 最終検証チェックリスト。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->