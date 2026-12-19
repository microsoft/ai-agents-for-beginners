---
name: testing-course-samples
---
# コースサンプルのテスト

レッスンのノートブックとコードサンプルが、稼働中の
Microsoft Foundry / Azure OpenAI 環境で実行できることを検証します。リポジトリには、次の場所にランナーが用意されています
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) これは
すべての Python ノートブックをヘッドレスで実行し、PASS/FAIL の一覧を出力します。

## 使用する場面
- 「すべてのノートブックと / サンプルを自分の Azure サブスクリプションで検証したい。」
- 「パッケージのアップグレードやモデルの変更後に、コースのスモークテストをしたい。」
- 「どのレッスンが実環境で成功し、 / 失敗するかを知りたい。」

次の用途には **使用しないでください：** AI Smoke Test GitHub Action (による検証対象は <em>デプロイ済みの</em>
ホストされたエージェントです。詳しくは [`tests/README.md`](../../../tests/README.md))を参照してください。このスキルは
ノートブックをローカルで実行します。

## 前提条件 (最初に確認)
Python を起動したり依存関係をインストールしたりする前に、ランナーと、
実行する予定の各ノートブックの内容を確認してください。選択内容を `-List` Python を起動せずにプレビューするには
を使用してください。レビューしていない PR ブランチや改変されたクローンを、認証情報のある環境で実行しないでください
。

1. **Python 3.12+** コースの依存関係付き： `python -m pip install -r requirements.txt`
   さらに実行プログラム： `python -m pip install nbconvert ipykernel`.
2. **`.env` リポジトリのルートに** (からコピー [`.env.example`](../../../../../.env.example)) 最低限、以下を設定：
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry プロジェクトのエンドポイント
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 非推奨ではないデプロイ (例： `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) および `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI を直接呼び出すレッスン向け (Lesson 06、02-azure-openai、14 handoff/human-loop).
3. **`az login`** 完了 — サンプルは次を使って認証します `AzureCliCredential` (Entra ID、キー不要).
4. モデルのデプロイが存在することを確認：
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## 検証の実行
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
次がない場合、実行は安全側に停止します `-TrustSelectedNotebooks` と選択指定
(`-Filter`, `-Only`または `-All`). `-All` を選択フィルターと併用することはできません。
フィルターは便利な選択手段であり、セキュリティ境界ではありません。広範なワイルドカードは
新たに追加されたノートブックを含む可能性があります。ファイル名だけでなく、選択された内容を確認してください。

信頼確認は <strong>サンドボックスではなく</strong>, 、署名チェックでも、
ノートブックが安全であるという保証でもありません。ノートブックのコードはユーザー権限で実行され、アクセスできます
読み取り可能なファイル (（次を含む `.env`)）、継承された環境変数、ネットワークリソース、および利用可能な Azure 認証情報に。追跡対象のノートブックやクリーンな Git ツリーであっても、
信頼性が確立されるわけではありません。悪意を持って改変されたランナーは、自身のゲートを削除できます。
信頼できるランナーを使用し、認証情報や機密性の高いマウントを含まない、別途強制される隔離環境で
本当に信頼できないコードを調査または実行する必要がある場合は
。

スクリプトは実行済みコピー、ノートブックごとのログ、および `results.json` に書き込み
`$env:TEMP\aiab-nbval` 、失敗数を終了コードとして返します。

一時的な失敗 (共有サブスクリプションでの HTTP 429 レート制限、まれな
`AzureCliCredential` トークンの不調、またはタイムアウト) は自動的に再試行されます
(`-Retries`（既定値は2回）、 `-RetryDelaySeconds` バックオフ（既定値は20秒）)。もし
モデルのデプロイで頻繁に429が発生する場合は、サブスクリプションの GlobalStandard
TPM クォータを確認してください (`az cognitiveservices usage list -l <region>`) — 1つの
デプロイの容量を増やしても、 <em>サブスクリプションの</em> クォータが枯渇している場合は効果がありません。

## 結果の解釈
- `PASS` — ノートブックはセルエラーなしで最初から最後まで実行されました。
- `FAIL` — 最初の `*Error` / `*Exception` 行が表示されます。完全なトレースバックは、出力ディレクトリ内の該当する
  `log_*.txt` を開いてください。
- 1つのノートブックの失敗は、 `-Timeout` (セル単位のタイムアウトによって)制限されるため、ハングした
  human-in-the-loop セルの停止は `StdinNotImplementedError` として表示され、実行がハングし続けることはありません。

## 追加リソースが必要なレッスン (それらがない場合は失敗する想定)
| レッスン | 追加要件 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`、キー) — インメモリのフォールバック経路あり |
| 11 MCP / GitHub | GitHub MCP サーバー + PAT |
| 13 memory (cognee) | `cognee` モデルプロバイダーを設定済み |
| 15 browser-use | Playwright ブラウザーをインストール済み (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local ランタイム + ダウンロード済みの Qwen モデル (オンデバイス、クラウド不要) |
| `*-dotnet-*` ノートブック | .NET Interactive カーネル (既定では除外。使用するには `-IncludeDotnet`) |

## 報告
PASS//FAIL 表としてレッスンごとにまとめてください。修正すべき実際のリグレッション（
(コード上の/設定不具合）を) 環境上の不足（ (Search の欠落/Foundry Local/PAT）と分けてください),
また、実際の各失敗について該当する `log_*.txt` を引用してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->