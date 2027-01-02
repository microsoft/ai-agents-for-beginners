# MCPサーバー統合ガイド

## 前提条件
- Node.jsがインストールされていること (バージョン14以上)
- npmパッケージマネージャー
- 必要な依存関係を備えたPython環境

## セットアップ手順

1. **MCPサーバーパッケージをインストール**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCPサーバーを起動**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   サーバーが起動し、接続URLが表示されます。

3. <strong>接続を確認</strong>
   - プラグアイコンを探します (🔌) Chainlitインターフェース内で
   - 数字 (1) がプラグアイコンの横に表示され、接続が成功したことを示します
   - コンソールに次のように表示されます: "GitHub plugin setup completed successfully" (追加のステータス行とともに)

## トラブルシューティング

### よくある問題

1. <strong>ポートの競合</strong>
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   解決策: 次の方法でポートを変更します:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. <strong>認証の問題</strong>
   - GitHubの認証情報が正しく設定されていることを確認します
   - .envファイルに必要なトークンが含まれていることを確認します
   - GitHub APIへのアクセスを確認します

3. <strong>接続に失敗する</strong>
   - サーバーが想定されるポートで実行されていることを確認します
   - ファイアウォールの設定を確認します
   - Python環境に必要なパッケージがあることを確認します

## 接続の確認

次の状態であれば、MCPサーバーは正しく接続されています:
1. コンソールに "GitHub plugin setup completed successfully" と表示される
2. 接続ログに "✓ MCP Connection Status: Active" と表示される
3. チャットインターフェースでGitHubコマンドが機能する

## 環境変数

.envファイルに次の変数が必要です:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## 接続テスト

チャットで次のテストメッセージを送信します:
```
Show me the repositories for username: [GitHub Username]
```
成功すると、リポジトリ情報が表示されます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->