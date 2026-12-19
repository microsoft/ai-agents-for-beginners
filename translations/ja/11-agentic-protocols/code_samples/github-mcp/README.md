# GitHub MCPサーバーの例

## 説明

これは、Microsoft Reactorが主催したAI Agents Hackathon向けに作成されたデモです。

このツールは、ユーザーのGitHubリポジトリに基づいてハッカソンのプロジェクトを提案します。
これは次のように行います：

1. **GitHubエージェント** - GitHub MCP Serverを使用して、リポジトリとそのリポジトリに関する情報を取得します。
2. <strong>ハッカソンエージェント</strong> - GitHubエージェントのデータを受け取り、ユーザーが取り組んだプロジェクトや使用言語、AI Agents Hackathonのプロジェクトトラックに基づいて、創造的なハッカソンのアイデアを考案します。
3. <strong>イベントエージェント</strong> - ハッカソンエージェントの提案に基づいて、イベントエージェントがAI Agent Hackathonシリーズの関連イベントを推薦します。
## コードの実行 

### 依存関係のインストール

このオプションのChainlit UIでは、Chainlit組み込みのMCP統合を使用します。Chainlit
2.12.0では現在、 `mcp<2`一方、コース内の他のMCPサンプルでは
MCP SDK 2.3.0を使用します。このデモは専用の仮想環境で実行してください：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境変数

このデモでは、Microsoft Agent Framework、Azure OpenAI Service、GitHub MCP Server、Azure AI Searchを使用します。

これらのツールを使用するために、適切な環境変数が設定されていることを確認してください：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlitサーバーの実行

MCPサーバーに接続するため、このデモではチャットインターフェースとしてChainlitを使用します。 

サーバーを実行するには、ターミナルで次のコマンドを実行します：

```bash
chainlit run app.py -w
```

これによりChainlitサーバーが次の場所で起動し、 `localhost:8000` Azure AI Searchインデックスに次の内容が `event-descriptions.md` 登録されます。 

## MCPサーバーへの接続

GitHub MCP Serverに接続するには、チャットボックス「メッセージを入力してください..」の下にある「プラグ」アイコンを選択します：

![MCP接続](../../../../../translated_images/ja/mcp-chainlit-1.7ed66d648e3cfb28.webp)

次に、「Connect an MCP」をクリックして、GitHub MCP Serverに接続するコマンドを追加できます：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

「[YOUR PERSONAL ACCESS TOKEN]」を実際のPersonal Access Tokenに置き換えてください。 

接続後、 (1) がプラグアイコンの横に表示され、接続が確認できます。表示されない場合は、次のコマンドでChainlitサーバーを再起動してみてください `chainlit run app.py -w`.

## デモの使用 

ハッカソンのプロジェクトを推薦するエージェントワークフローを開始するには、次のようなメッセージを入力します： 

「GitHubユーザーkoreyspace向けにハッカソンのプロジェクトを推薦してください」

ルーターエージェントがリクエストを分析し、どのエージェントの組み合わせ（ (GitHub、ハッカソン、イベント) ）が問い合わせへの対応に最適かを判断します。エージェントは連携して、GitHubリポジトリの分析、プロジェクトのアイデア出し、関連する技術イベントに基づく包括的な提案を提供します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->