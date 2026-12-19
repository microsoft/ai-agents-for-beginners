---
name: microsoft-docs
---
# Microsoft Docs

Microsoft のテクノロジーエコシステム向けのリサーチスキル。learn.microsoft.com と、その外部にあるドキュメントを対象とします (VS Code、GitHub、Aspire、Agent Framework のリポジトリ).

---

## 既定: Microsoft Learn MCP

以下のツールを使用して **learn.microsoft.com 上のすべてを** — Azure、.NET、M365、Power Platform、Agent Framework、Semantic Kernel、Windows など。Microsoft のドキュメントに関する大半の質問では、これが主要なツールです。

| ツール | 用途 |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com を検索 — 概念、ガイド、チュートリアル、構成 |
| `microsoft_code_sample_search` | Learn のドキュメントから動作するコードスニペットを検索します。次を指定してください `language` (`python`, `csharp`など。) 最良の結果を得るには |
| `microsoft_docs_fetch` | 指定した URL のページ全体の内容を取得 (検索結果の抜粋だけでは不十分な場合に使用) |

使用 `microsoft_docs_fetch` 検索後、チュートリアル全体やすべての構成オプションが必要な場合、または検索結果の抜粋が途中で切れている場合に使用します。

---

## 例外: 他のツールを使う場合

次のカテゴリのドキュメントは **外部にあり、** learn.microsoft.com にはありません。代わりに、指定されたツールを使用してください。

### Aspire — Aspire MCP Server を使用 (推奨) または Context7

Aspire のドキュメントは **aspire.dev**, にあり、Learn にはありません。最適なツールは Aspire CLI のバージョンによって異なります:

**CLI 13.2+** (推奨) — Aspire MCP サーバーには、ドキュメント検索ツールが組み込まれています:

| MCP ツール | 説明 |
|----------|-------------|
| `list_docs` | aspire.dev で利用可能なすべてのドキュメントを一覧表示 |
| `search_docs` | aspire.dev のコンテンツを対象にした、重み付け付きの語彙検索 |
| `get_doc` | スラッグで指定したドキュメントを取得 |

これらは Aspire CLI 13.2 に含まれています ([PR #14028](https://github.com/microsoft/aspire/pull/14028))。更新するには: `aspire update --self --channel daily`.

**CLI 13.1** — MCP サーバーは統合検索機能を提供します (`list_integrations`, `get_integration_docs`) が、 <strong>ドキュメント検索は</strong> 提供しません。代わりに Context7 を使用してください:

| ライブラリ ID | 用途 |
|---|---|
| `/microsoft/aspire.dev` | 主な用途 — ガイド、統合、CLI リファレンス、デプロイ |
| `/microsoft/aspire` | ランタイムのソース — API の内部仕様、実装の詳細 |
| `/communitytoolkit/aspire` | コミュニティ統合 — Go、Java、Node.js、Ollama |

### VS Code — Context7 を使用

VS Code のドキュメントは **code.visualstudio.com**, にあり、Learn にはありません。

| ライブラリ ID | 用途 |
|---|---|
| `/websites/code_visualstudio` | ユーザードキュメント — 設定、機能、デバッグ、リモート開発 |
| `/websites/code_visualstudio_api` | 拡張機能 API — Webview、TreeView、コマンド、拡張ポイント |

### GitHub — Context7 を使用

GitHub のドキュメントは **docs.github.com** と **cli.github.com**.

| ライブラリ ID | 用途 |
|---|---|
| `/websites/github_en` | Actions、API、リポジトリ、セキュリティ、管理、Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) のコマンドとフラグ |

### Agent Framework — Learn MCP と Context7 を使用

Agent Framework のチュートリアルは learn.microsoft.com にあります (を使用 `microsoft_docs_search`)が、 **GitHub リポジトリ** には API レベルの詳細があり、多くの場合、公開済みドキュメントよりも先行しています。特に DevUI REST API リファレンス、CLI オプション、.NET 統合が該当します。

| ライブラリ ID | 用途 |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | チュートリアル — DevUI ガイド、トレース、ワークフローのオーケストレーション |
| `/microsoft/agent-framework` | API の詳細 — DevUI REST エンドポイント、CLI フラグ、認証、.NET `AddDevUI`/`MapDevUI` |

**DevUI のヒント:** ハウツーガイドには Learn の Web サイトのソースを、API レベルの詳細にはリポジトリのソースを照会してください (エンドポイントのスキーマ、プロキシ構成、認証トークン).

---

## Context7 のセットアップ

Context7 へのクエリでは、まずライブラリ ID を解決します (セッションごとに一度):

1. を呼び出し `mcp_context7_resolve-library-id` テクノロジー名を指定します
2. を呼び出し `mcp_context7_query-docs` 返されたライブラリ ID と具体的なクエリを指定します

---

## 効果的なクエリの作成

具体的に記述します — バージョン、目的、言語を含めてください:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

コンテキストを含める:
- <strong>バージョン</strong> 該当する場合 (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- <strong>タスクの目的</strong> (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- <strong>言語</strong> 複数の言語を扱うドキュメントの場合」 (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->