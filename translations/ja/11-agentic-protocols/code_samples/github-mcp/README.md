# Github MCP サーバーの例

## 説明

これは、Microsoft Reactor が開催した AI Agents Hackathon 向けに作成されたデモです。

このツールは、ユーザーの Github リポジトリに基づいてハッカソンのプロジェクトを推薦します。
これは次のように行われます。

1. **Github Agent** - Github MCP サーバーを使用して、リポジトリとその情報を取得します。
2. **Hackathon Agent** - Github Agent からデータを受け取り、ユーザーのプロジェクトや使用言語、AI Agents ハッカソンのプロジェクトトラックに基づいて、独創的なハッカソンプロジェクトのアイデアを考案します。
3. **Events Agent** - ハッカソンエージェントの提案に基づいて、イベントエージェントが AI Agent Hackathon シリーズから関連イベントを推薦します。
## コードの実行 

### 依存関係のインストール

このオプションの Chainlit UI は、Chainlit に組み込まれた MCP 統合を使用します。Chainlit
2.12.0 は現在 `mcp<2` を必要としますが、コースの他の MCP サンプルでは
MCP SDK 2.3.0 を使用します。このデモは独自の仮想環境で実行してください。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境変数

このデモでは、Microsoft Agent Framework、Azure OpenAI Service、Github MCP Server、Azure AI Search を使用します。

これらのツールを使用するために、適切な環境変数が設定されていることを確認してください。

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit サーバーの実行

MCP サーバーに接続するため、このデモではチャットインターフェイスとして Chainlit を使用します。 

サーバーを実行するには、ターミナルで次のコマンドを使用します。

```bash
chainlit run app.py -w
```

これにより、`localhost:8000` で Chainlit サーバーが起動し、Azure AI Search インデックスに `event-descriptions.md` のコンテンツが追加されます。 

## MCP サーバーへの接続

Github MCP サーバーに接続するには、チャットボックスの「ここにメッセージを入力してください..」の下にある「プラグ」アイコンを選択します。

![MCP 接続](../../../../../translated_images/ja/mcp-chainlit-1.7ed66d648e3cfb28.webp)

そこから「Connect an MCP」をクリックして、Github MCP サーバーに接続するコマンドを追加できます。

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" を実際の Personal Access Token に置き換えてください。 

接続後、プラグアイコンの横に (1) が表示され、接続されたことを確認できます。表示されない場合は、`chainlit run app.py -w` を使用して Chainlit サーバーを再起動してみてください。

## デモの使用 

ハッカソンプロジェクトを推薦するエージェントワークフローを開始するには、次のようなメッセージを入力します。 

"Github ユーザー koreyspace 向けにハッカソンプロジェクトを推薦してください"

Router Agent はリクエストを分析し、問い合わせへの対応に最適なエージェント（GitHub、Hackathon、Events）の組み合わせを判断します。エージェントは連携して、GitHub リポジトリの分析、プロジェクトのアイデア創出、関連する技術イベントに基づく包括的な推薦を提供します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->