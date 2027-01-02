# エージェントのスモークテスト

## ノートブックランナーの回帰チェック

次を実行 `python -m unittest discover -s tests -p test_validate_notebooks.py` を使って
PATH 上の PowerShell (`pwsh`) を使います。これらのオフラインチェックではスタブインタープリターと
一時的なノートブックを使用します。ノートブックのセルは実行せず、Azure の資格情報も使用せず、
コースの依存関係も必要ありません。実行には明示的な
信頼と選択が必要である一方、 `-List` Python は決して起動しないことを確認します。実際のノートブック実行は
別途行います。まずランナーと選択したノートブックを確認してください。詳細は
「 [検証ガイド](../.agents/skills/testing-course-samples/SKILL.md).

## ホステッドエージェントのスモークテスト

このフォルダーには、 <strong>スモークテスト用カタログが</strong> コースで構築するエージェント向けに格納されています。
スモークテストとは、 **デプロイ済みの Microsoft Foundry ホステッド
エージェントが** 到達可能で、応答し、最も基本的なプロンプトの
要件に従っていることを確認する、手軽で素早いチェックです。これは最初の関門であり、学習する
完全な評価パイプラインの [レッスン 10](../10-ai-agents-production/README.md) や
[レッスン 16](../16-deploying-scalable-agents/README.md).

カタログは、次の [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action を通じて [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
ワークフローから使用されます。

## 実行方法

1. <strong>レッスンのエージェントを</strong> Microsoft Foundry にホステッドエージェントとしてデプロイします (。
   デプロイの手順はレッスン 16 を参照してください)。 <strong>エージェント名</strong> と
   **Foundry プロジェクトのエンドポイントを控えてください**.
2. 次のリポジトリシークレットを追加します (設定 → シークレットと変数 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。フェデレーション
   ID はデプロイ済みエージェントの呼び出しのみを行います。 **Foundry Agent Consumer**
   をエージェントスコープで割り当てるか、複数のエージェントをテストする場合はプロジェクトスコープで割り当ててください。開発者の
   ロールは **Foundry User** 必要ありません。詳細は [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 「 **Actions** 」タブから、 <strong>ホステッドエージェントのスモークテスト</strong> を実行し、
   `tests_file` レッスンに対応するものを選択して、一致する `agent_name` と
   `project_endpoint`.

## を入力します。カタログ → レッスン → エージェント名

| カタログ | レッスン | デプロイ先 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI エージェント入門](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – ツールの使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – エージェント型 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – スケーラブルなエージェントのデプロイ](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## スモークテストがあるレッスン

スモークテストの対象となるのは、 **エージェントをデプロイし、** そのテキスト応答を既知のコンテンツと
照合できるレッスンです。概念の学習を目的とするもの、ローカルでのみ実行するもの、
または非決定的な創作物を生成するものは、意図的に対象外としています。

- **レッスン 17 (ローカル AI エージェントの作成)** はワークステーション上で完全に実行され、
  Foundry Local を使用しますが、 **Foundry Responses エンドポイントを** 公開しないため、この
  アクションの対象ではありません。ノートブックをローカルで実行して検証してください。
- 設計パターンと理論を扱うレッスンには、 (02, 03, 06, 07, 09, 12) スモークテスト可能なデプロイ対象エージェントが
  1 つも含まれていません。

## カタログスキーマ (クイックリファレンス)

各カタログは、トップレベルに `tests` 配列を持つ JSON ドキュメントです。各エントリは
1 つのプロンプトを POST し、応答を検証します。

| フィールド | 意味 |
|-------|---------|
| `id` | ログに出力される一意のステップ識別子。 |
| `description` | 人が読める形式の目的。 |
| `prompt` | エージェントに送信するメッセージ。 |
| `assertions.status` | 想定される HTTP ステータス (既定値は 200). |
| `assertions.contains_any` | 応答に次の部分文字列のいずれかが含まれていれば合格。 |
| `assertions.contains_all` | 応答に次のすべての部分文字列が含まれていれば合格。 |
| `assertions.contains_none` | 応答に次の部分文字列がどれも含まれていなければ合格。 |
| `save_response_id_as` | 後続の複数ターンのステップで使用するために、応答 ID を保存します。 |
| `use_previous_response_id` | 保存済みの応答 ID に連鎖させて、このターンを送信します。 |

検証では大文字と小文字を区別しない部分文字列チェックを行います。詳細は
[アクションのドキュメント](https://github.com/marketplace/actions/ai-smoke-test) で
Foundry が管理する会話リソースを含む完全なスキーマを確認してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->