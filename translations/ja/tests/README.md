# エージェントのスモークテスト

このフォルダーには、 <strong>スモークテスト用カタログ</strong> コースで構築するエージェント向けのものが含まれています。
スモークテストとは、 **デプロイ済みの Microsoft Foundry ホスト型
エージェント** にアクセスでき、応答があり、最も基本的なプロンプトの
要件に従っていることを確認する、低コストですばやいチェックです。これは最初の関門であり、レッスン
で学ぶ完全な評価 [レッスン10](../10-ai-agents-production/README.md) と
[レッスン16](../16-deploying-scalable-agents/README.md).

で学ぶパイプラインの代わりにはなりません。カタログは [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action から、 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
ワークフローを介して利用されます。

## 実行方法

1. <strong>レッスンのエージェントを</strong> Microsoft Foundry にホスト型エージェントとしてデプロイします (参照：
   デプロイのワークフローについてはレッスン16)。 <strong>エージェント名</strong> と
   **Foundry プロジェクトのエンドポイント**.
2. をリポジトリシークレットに追加します (［Settings → Secrets and variables → Actions］):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。フェデレーション ID はデプロイ済みエージェントを呼び出すだけです。
   を割り当てます **Foundry Agent Consumer**
   をエージェントのスコープで割り当てます。複数のエージェントをテストする場合は、プロジェクトのスコープで割り当ててください。開発者の
   ロールは **Foundry User** 必要ありません。 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. を参照してください。 **［Actions］** タブから、 **Smoke-test hosted agents** を実行し、レッスンに対応する
   `tests_file` を選択して、一致する `agent_name` と
   `project_endpoint`.

## を指定します。

| カタログ | レッスン | エージェントのデプロイ先 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI エージェント入門](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – ツールの使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – エージェント型 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – スケーラブルなエージェントのデプロイ](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## スモークテストがあるレッスン

スモークテストは、既知の内容と照合して <strong>エージェントをデプロイし</strong> テキストの返信を
検証できるレッスンで実施します。概念を学ぶレッスン、ローカルでのみ実行するレッスン、
または非決定的な創作出力を生成するレッスンは、意図的に対象外としています。

- **レッスン17 (ローカル AI エージェントの作成)** はワークステーション上だけで実行され、
  Foundry Local を使うため、 <strong>公開</strong> された Foundry Responses エンドポイントがありません。そのため、この
  アクションの対象外です。ノートブックをローカルで実行して検証してください。
- 設計パターンと理論のレッスン (02, 03, 06, 07, 09, 12) には、スモークテスト用にデプロイできるエージェントが
  単一で含まれているわけではありません。

## カタログのスキーマ (クイックリファレンス)

各カタログは、トップレベルに `tests` 配列を持つ JSON ドキュメントです。各エントリは
1 つのプロンプトを POST し、返信を検証します。

| フィールド | 意味 |
|-------|---------|
| `id` | ログに出力される一意のステップ識別子。 |
| `description` | 人が読める目的。 |
| `prompt` | エージェントに送信するメッセージ。 |
| `assertions.status` | 期待する HTTP ステータス (既定値は 200). |
| `assertions.contains_any` | 返信に次の部分文字列のいずれかが含まれていれば合格。 |
| `assertions.contains_all` | 返信に次のすべての部分文字列が含まれていれば合格。 |
| `assertions.contains_none` | 返信に次の部分文字列がいずれも含まれていなければ合格。 |
| `save_response_id_as` | 後続のマルチターンステップ用に返信 ID を保存します。 |
| `use_previous_response_id` | 保存済みの返信 ID に連結して、このターンを送信します。 |

アサーションでは大文字と小文字を区別せず、部分文字列をチェックします。
[アクションのドキュメント](https://github.com/marketplace/actions/ai-smoke-test) を参照してください。
Foundry が管理する会話リソースを含む完全なスキーマについて説明しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->