# 変更履歴

以下では **AI Agents for Beginners** コースの重要な変更を記録しています。

## [Released] — 2026-12-07

### 追加

- **個人アカウントでの Azure サインイン手順** を [コースのセットアップ](./00-course-setup/README.md)。テナントの選択、任意のテナントの固定、Foundry プロジェクトへのアクセス、セットアップの検証、認証のトラブルシューティングを含みます。
- **実行可能な Foundry プロンプトエージェントと Copilot ハーネスの例** Lesson 02 に追加し、プロンプト、ホステッド、その他の Microsoft エージェントの種類を比較するガイダンスも加えました。
- **任意のリモート A2A 依存関係** を [Lesson 11](./11-agentic-protocols/README.md)に追加しました。ワークフローノートブックではプロセス内の連携を示すため、既定のコースインストールから分離しています。
- **Lesson 08 の並行旅行の例を修正** し、プランナーが単独で動作するようにしました。また、ストリーミングされる各回答に実行者 ID を表示し、ガイドをノートブックのファンアウトグラフに合わせるとともに、逐次依存関係を使用する場面について説明しました。

### 変更

- <strong>コース概要と学習ガイダンスを更新</strong> メイン README と [学習ガイド](./STUDY_GUIDE.md)で行い、Foundry、Azure OpenAI 直接接続、ローカルプロバイダーの各方法を明確にし、レッスンの前提条件へのリンクを追加しました。
- **Foundry を利用する Python Agent Framework ノートブックの認証を標準化** し、任意のテナント指定と実用的な事前チェックを備えた Azure CLI 資格情報を使用するようにしました。実際の Azure 設定や資格情報は含まれていません。
- **既定の SDK 依存関係のバージョン固定を更新** し、任意の A2A アダプターと SDK を別途文書化しました。 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 の MCP サーバーを MCP SDK 2.x に移行 `MCPServer` API**, 向けに直接接続クライアントを更新し、 `streamable_http_client`Chainlit デモの MCP 1.x 依存関係セットを分離しました。プロトコルのサンプルでは、非推奨となったサーバー起点のサンプリングやログ通知を使わずに、進捗と情報要求を示します。
- <strong>スモークテストの認可ガイダンスを修正</strong> し、開発者の Foundry User ロールではなく、ワークロード ID に Foundry Agent Consumer を使用するようにしました。

### 検証と制限事項

- 現在のルートおよび分離された Chainlit の依存関係セットは、 `pip install --dry-run`を使用して正常に解決されました。公開パッケージインデックスにより、固定された Agent Framework、Azure、MCP のバージョンが最新であることを確認しました。
- MCP イベントストアのテスト 6 件に合格しました。MCP SDK 2.3.0 でのループバック統合テストでは、ツールの一覧表示、情報要求の受け付け、3 つすべてのサーバーツールの実行、進捗コールバックの受信を確認しました。また、Agent Framework Core 1.26.0 とローカルテストエージェントを使った並行旅行グラフのテストにも合格しました。
- 以前の実環境での検証では、Python Agent Framework の主要なノートブック 10 個と Lesson 02 のプロンプトエージェントおよびハーネスの例を対象とし、認証に関する重点テスト 5 件に合格しました。この検証は現在の依存関係更新より前のものであり、現在のバージョン固定で全ノートブックが動作することを示すものではありません。
- 任意の A2A パッケージ 2 個は、依存関係チェックとローカルでのクライアント構築に合格しました。リモート A2A の相互運用性はテストしていません。
- 個人アカウントでのサインイン、ホステッド Foundry の実行、Azure を利用するノートブックの実行、Lesson 08 の Bing 接続ワークフロー、ホステッドエージェントのデプロイは実環境でテストしていません。Lesson 08 のワークフローはローカルテストエージェントで検証しました。
- 実際のプロジェクト設定や資格情報は追加しておらず、翻訳ファイルも変更していません。

## [Released] — 2026-12-02

### 追加

- **Microsoft エージェントの種類の概要** を [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)に追加しました。Microsoft 365 Copilot の宣言型/カスタムエンジンエージェントと Microsoft Foundry のプロンプト、音声ベースのプロンプト、ホステッドエージェント、および Microsoft Copilot ハーネスの (プレビュー) ランタイムのガイダンス、選択ガイド、理解度確認問題 3 問を含みます。
- <strong>相互リンク</strong> を [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)、および [Lesson 16](./16-deploying-scalable-agents/README.md)から追加し、Lesson 12 と 13 のコンテキストエンジニアリングとメモリへのリンクも加えました。

### 変更

- **Lesson 02 のサービスに関するガイダンス** で Microsoft Foundry Agent Service を使用するようにしました (旧 Azure AI Agent Service)。一律にパブリックプレビューとする記述を削除し、コースの V2 スタックと旧式のスレッド/実行 SDK の例を区別して、最新のドキュメントへのリンクを追加しました。
- **Lesson 16 のホスティングに関するガイダンス** で、ホステッドエージェント内でオーケストレーションを担う場合と、プロンプトエージェントで Foundry が管理するオーケストレーションを区別しました。Microsoft Copilot ハーネスのプレビューは、本番ワークロードには推奨されません。
- <strong>最新の情報源に基づく修正</strong> には、サポート対象の Microsoft 365 宣言型エージェントのシナリオで推奨されるプロコード向けの方法として Work IQ Dev Tools を追加し、標準ハーネスのエージェントからハーネスを利用するエージェントを作成する Copilot Studio のオプションも追加しました。

### 注記と既知の制限事項

- Foundry の宣言型ワークフローの (プレビューは) 終了しました（終了日： **2026 年 12 月 1 日**; ）。概要では、Microsoft Agent Framework によるコードベースのオーケストレーションと移行ガイダンスを案内しています。
- 情報源の確認日： **2026 年 12 月 2 日**. コードサンプル、ノートブック、依存関係、CI に変更はありません。翻訳と翻訳画像はマージ後に Co-op Translator に委ねます。

## [Released] — 2026-07-14

このリリースでは、新たに非推奨となった 2 つのモデルからコースを移行し、残りの Lesson ノートブックを安定版の Microsoft Agent Framework API に移行するとともに、実際の Microsoft Foundry デプロイに対して Python ノートブックを検証しました。

### 変更

- **非推奨モデルから移行 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** どちらも `gpt-4.1` および `gpt-4.1-mini` は現在、非推奨です (（公開された廃止日： **2026 年 10 月 14 日**)）。コース内のすべての参照を、非推奨ではない (ドキュメント、 `.env.example`、Python/.NET のノートブックとサンプル) に置き換えました。 `gpt-5-mini`Lesson 16 のモデルルーティングの例では、小型の/と `gpt-5-nano` (小型) 、 `gpt-5-mini` (大型)を使った対比を維持しています。ベンダー提供のサードパーティーファイル ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、過去の GitHub Models の記述、および `azure-openai-to-responses` スキルの機能に関する注記は、意図的に変更していません。
- **Lesson 14 のハンドオフノートブックを安定版 API に移行.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) では、 `agent_framework.orchestrations.HandoffBuilder` を使用するようにし、 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`ベースのストリーミングに対応しました。また、 `FoundryChatClient` (削除された pre-1.0 の `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` シンボルを置き換えました。).
- **Lesson 14 のヒューマン・イン・ザ・ループのノートブックを安定版 API に移行.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) では、 `ctx.request_info(...)` + `@response_handler` (を使って一時停止するようにし、削除された `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)を置き換え、 `WorkflowBuilder(start_executor=..., output_executors=[...])`を使って構造化出力を処理し、 `default_options={"response_format": ...}`を使ってノートブックが無人で実行できるよう、スクリプト化された回答を使用します (ブロッキングを伴わない `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：モデルのデプロイ名を `gpt-5-mini`に切り替え、 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 のルーティング) と、以前不足していた `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 のブラウザー利用).
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt))：バージョンを固定し、 `agent-framework`, `agent-framework-foundry`および `agent-framework-openai` を `~=1.10.0` にして、互換性を保ち検証済みのセットにしました (1.11.0 では、これらのレッスンが使用するインターフェイスに実験的な破壊的変更が導入されています).

### 注記と既知の制限事項

- **実際の Microsoft Foundry に対して検証済み.** Python ノートブックは、ヘッドレスで `nbconvert` を使用し、次を使う Microsoft Foundry プロジェクトに対して実行しました： `gpt-5-mini` (および `gpt-5-nano` （Lesson 16 のルーティング用）。)ご自身のプロジェクトに、同等の非推奨ではないモデルをデプロイしてください。ノートブックはデプロイ名を `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **一部のレッスンでは、引き続き追加リソースが必要.** Lesson 05 には Azure AI Search が必要です。Lesson 08 の Bing によるグラウンディングのワークフローには、Bing 接続と Microsoft Foundry Agent Service のホステッドツールが必要です。Lesson 13 の (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) には Bing 接続と Microsoft Foundry Agent Service のホステッドツールが必要で、Lesson 13 の (Cognee) および Lesson 17 の (Foundry Local) には、それぞれ独自のランタイムが必要です。

## [Released] — 2026-07-13

このリリースでは、デプロイに関する学習の流れを完成させる 2 つの新しいレッスンを追加しました。エージェントを Microsoft Foundry によってスケールアップする方法と、単一のワークステーションにスケールダウンする方法です。また、スモークテストのパイプライン、更新されたコースナビゲーション、新しい学習者向けスキル、ブランド表記の更新も含みます。

### 追加

- **Lesson 16 — Microsoft Foundry を使ったスケーラブルなエージェントのデプロイ.** 新しいレッスン [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) と実行可能なノートブック [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) を追加し、本番環境向けのカスタマーサポートエージェントを構築します (ツール、RAG、メモリ、モデルルーティング、応答キャッシュ、人間による承認、評価ゲート、OpenTelemetry トレース)を含み、開発用、/デプロイ用、/ランタイム用の Mermaid 図、理解度確認、課題、チャレンジも備えています。
- **Lesson 17 — Foundry Local と Qwen を使ったローカル AI エージェントの作成.** 新しいレッスン [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) とノートブック [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) を追加し、完全にデバイス上で動作するエンジニアリングアシスタントを構築します (Foundry Local 経由の Qwen の関数呼び出し、サンドボックス化されたファイルツール、Chroma を使ったローカル RAG、任意のローカル MCP)を含み、ローカルのみの / ローカル RAG / とツール呼び出しの図、理解度確認、課題、チャレンジも備えています。
- **スモークテストのパイプライン.** 新しい [AI スモークテスト](https://github.com/marketplace/actions/ai-smoke-test) ワークフロー [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) に加え、 [tests/](./tests/README.md) 以下に Lesson 01、04、05、16 のデプロイ可能なエージェント向けレッスン別カタログを追加しました。各カタログを対応するレッスンとホステッドエージェント名に対応付けるインデックス README も追加しました。Lesson 16 には「スモークテストによるデプロイ済みエージェントの検証」セクションを追加し、Lesson 01/04/と 05 には任意のスモークテストへの案内を追加しました。
- **学習者向けスキル.** 以下に新しい Agent Skills を追加しました： `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (は Lesson 16 と 17 のガイダンスをパッケージ化し、)、 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (は実際の Microsoft Foundry に対してノートブックのサンプルを検証する方法を説明します。 / Azure OpenAI のセットアップ).
- **ノートブック検証ランナー.** 新しい [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) は、すべての Python ノートブックをヘッドレスで実行し、 `nbconvert` PASS と/FAIL の一覧 (に加えて `results.json`)を出力します。リポジトリのルートと Python を自動検出し、コース以外のノートブックを除外します (`.venv`, `site-packages`, `translations`およびスキルテンプレートのアセット) を `.NET` 既定で除外し、 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`にも対応します。 `-Python`.
- **コースナビゲーション.** 前へ／/次のレッスンへのリンクを Lessons 11～15 に追加 (これまで欠けていたリンクを補い、) コース全体がどちらの方向にも 00 → 18 の順につながるようにしました。
- **新しいサムネイル.** Lesson 16 と 17 のサムネイルに加えて、リポジトリのソーシャル画像を更新しました [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (では、2 つの新しいレッスンと `aka.ms/ai-agents-beginners` URL).
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt))： `foundry-local-sdk` および `chromadb` を Lesson 17 用に追加しました。

### 変更

- **メインの [README.md](./README.md)** のレッスン一覧：Lesson 16 と 17 から、それぞれのコンテンツにリンクするようにしました (以前は「近日公開」)。リポジトリ画像を `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 更新し、レッスンごとのガイドと学習パスに Lesson 16 と 17 を追加したほか、「デプロイ済みエージェントをスモークテストで検証する」セクションを追加しました。
- **[AGENTS.md](./AGENTS.md)**: のレッスン数を更新し、/説明 (00–18)にスモークテストによる検証のセクションを追加するとともに、Lesson 16 と/17 のサンプル命名例を追加しました。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "の「前のレッスン」は Lesson 17 を指すようになりました (以前は Lesson 15)となっており、レッスンの連鎖が完結しました。
- **非推奨ではないモデルへの参照を標準化.** すべての `gpt-4o` / `gpt-4o-mini` コース全体の参照を (ドキュメント、 `.env.example`、Python/.NETのノートブックとサンプル) に置き換えました。 `gpt-4.1-mini` — `gpt-4o` (すべてのバージョン) は2026年に廃止予定です。Lesson 16のモデルルーティングの例では、smallと/largeの対比を維持し、 `gpt-4.1-mini` (small) と `gpt-4.1` (large)を使用しています。Pythonノートブックでは、モデル名をハードコーディングする代わりに環境変数からモデルを選択するようになりました。 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 。

### 注意事項と既知の制限

- **認証のスモークテスト.** Azure OIDCシークレットを設定し (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ワークロードIDに **Foundry Agent Consumer** ロールを各ターゲットエージェントに割り当ててください。複数のエージェントをテストする場合は、プロジェクトスコープで割り当てることもできます。ワークフローIDに開発者の **Foundry User** ロールは必要ありません。 [テスト/README.md](./tests/README.md).
- **Lesson 17はローカルのみ.** Foundry Responsesエンドポイントがないため、スモークテストのアクションは適用されません。ワークステーションでノートブックを実行して検証してください。

## [Released] — 2026-07-06

このリリースでは、コースを **Azure OpenAI Responses API**, に移行し、製品名を **Microsoft Foundry** および **Microsoft Agent Framework (（MAF）)**, に統一するとともに、GitHub Modelsを廃止し、SDKのバージョンを更新し、ローカルモデルとFoundryでの他フレームワークのホスティングに関する新しいコンテンツを追加しました。

### 追加

- <strong>移行スキル</strong> — 以下の [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (を [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) からインストールしました `.agents/skills/`。参照資料とスキャナースクリプトも含まれます。
- **Foundry Local (デバイス上でモデルを実行)** — 「代替プロバイダー：Foundry Local」セクションを新たに追加しました（ [00-course-setup/README.md](./00-course-setup/README.md) ）。インストール方法、 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`、および `FoundryLocalManager` を介してMicrosoft Agent Frameworkに接続する方法を説明しています `OpenAIChatClient`.
- **LangChainのホスティング / Microsoft Foundry上のLangGraphエージェント** — 新しいセクションを追加しました（ [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ）。また、実行可能なサンプル [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) を追加しました。 `langchain-azure-ai[hosting]` と `ResponsesHostServer` (の `/responses` プロトコルを使用しており)、 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 「実例：Microsoft Project Opal」セクションを新たに追加しました（ [15-browser-use/README.md](./15-browser-use/README.md) ）。Opalをエンタープライズ向けコンピューター操作エージェントとして紹介し、コースの概念に対応付けています (human-in-the-loop、信頼性、/セキュリティ、計画、Skills).
- **2つ目のLesson 02 Pythonサンプル** — 以下を追加しました [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (。「変更点」を参照してください。以前のSemantic Kernelノートブックから移行しました) 。また、レッスンのREADMEにリンクを追加しました。
- <strong>モデルとプロバイダー</strong> セクションを追加しました（ [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 変更

- **Chat CompletionsからResponses APIへ (（Python）).** モデルを直接呼び出していたサンプルを、Chat CompletionsからResponses APIに移行しました (`client.responses.create(input=..., store=False)`, `resp.output_text`)。安定版Azure OpenAIエンドポイントに対して `OpenAI` クライアントを使用しています `/openai/v1/` 。 (なし `api_version`)。対象となるサンプル：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 関数呼び出しの一連の手順 (ツールスキーマをResponses形式に変換し、ツールの結果を `function_call_output`, `max_output_tokens`として返すなどの変更を行いました。).
- **GitHub ModelsからAzure OpenAIへ.** GitHub Modelsは非推奨となり (、2026年7月に <strong>廃止予定</strong>) です。またResponses APIをサポートしていません。GitHub Modelsを使用するすべてのコードパスを、Pythonと.NETのサンプル全体でAzure OpenAIおよび / Microsoft Foundryに変更しました：
  - Python：Lesson 08のワークフローノートブック (`01`–`03`)、Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` および関連する `.md` ドキュメント、ならびにLesson 08のdotNETワークフローノートブック/`.md` (`01`–`03`) では、 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` を使用するようになりました `AzureCliCredential`.
- **。.** Semantic KernelからMicrosoft Agent Frameworkへ `02-semantic-kernel.ipynb` 以前の (は、Azure OpenAIのResponses APIでMicrosoft Agent Frameworkを使用するように書き換えられ) 、名前も変更されました `02-python-agent-framework-azure-openai.ipynb`.
- **標準化 `FoundryChatClient` + `as_agent`.** を参照していたREADMEとノートブックのコードを `AzureAIProjectAgentProvider` 、Lesson 01およびフレームワーク独自のサンプルで使われている標準パターンに統一しました： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` を使用するパターンです `provider.as_agent(...)`。Lesson 02～14のREADMEとノートブック全体で更新しました (（例：Lesson 13のメモリ機能、Lesson 14の全ノートブック） `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **製品名.** 英語コンテンツ全体で以下のように変更しました：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」、および環境変数名は変更していません。)
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt)):
  - バージョンを固定 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - バージョンを固定 `openai>=1.108.1` (Responses APIに必要な最小バージョン).
  - を削除 `azure-ai-inference` (移行したGitHub Modelsのサンプルでのみ使用されていました).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：GitHub Modelsの変数を削除しました (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)を追加し `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`、任意の `AZURE_OPENAI_API_KEY`も追加しました。製品名もMicrosoft Foundryに更新しました。
- <strong>ドキュメント</strong> — 以下を更新しました [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)、および [STUDY_GUIDE.md](./STUDY_GUIDE.md) 上記の変更に合わせて (設定用環境変数、検証用スニペット、プロバイダーの説明、製品名).

### 削除

- 設定ドキュメントからGitHub Modelsの導入手順と環境変数を削除しました (Azure OpenAIに置き換えられたため / Microsoft Foundry).

### セキュリティ / プライバシー (公開共有に関するクリーンアップ)

- 実際の **AzureサブスクリプションID**, リソースグループ名 / リソース名、Bing接続ID、および開発者の <strong>ローカルファイルパスとユーザー名</strong>, をJupyterノートブックの実行出力から削除しました。対象：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 追跡対象の英語コンテンツにAPIキー、トークン、サブスクリプションID、個人のパスが残っていないことを確認しました (。 `GITHUB_TOKEN` 残っている参照は、ワークフロー内のGitHub ActionsトークンとLesson 11の設定にあるGitHub MCPサーバーのPATのみです。どちらも正当なもので、GitHub Modelsとは無関係です).

### 注意事項と既知の制限

- **未実行/・未コンパイル.** これらはAPIの正確さと/命名の正確さを反映するよう更新した教育用サンプルです。稼働中のAzureリソースに対して実行しておらず、この環境では.NETサンプルもコンパイルしていません。ご自身のMicrosoft Foundryの / Azure OpenAIデプロイに対して検証してください。
- **モデルデプロイはResponses APIをサポートしている必要があります.** などのデプロイを使用してください `gpt-4.1-mini`, `gpt-4.1`。または `gpt-5.x` モデルを使用してください。古いモデルもResponsesの主要機能には対応していますが、すべての機能をサポートしているわけではありません。
- **エージェントフレームワークのバージョン.** サンプルは最新のMAFを対象としています (`>=1.10.0`)。標準的なエージェント作成呼び出しは `client.as_agent(...)`です。APIはフレームワークの公開ドキュメントとインストール済みビルドに照らして検証しました。別のバージョンを固定する場合は、メソッドが利用可能かどうかを確認してください (`as_agent` と `create_agent`).
- **Lesson 08のワークフローノートブック04** では意図的に `AzureAIAgentClient` (を使用しています `agent-framework-azure-ai`) 。Microsoft Foundry Agent Serviceのホスト型ツールを使用するためです (（Bingグラウンディング、コードインタープリター）)。すでにResponses APIベースです。
- **..NETのデフォルトデプロイ.** 以前はLesson 08の.NETワークフローサンプル2つで特定のモデルをハードコーディングしていましたが、現在はデフォルトで `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)を使用します。サンプルがマルチモーダルの/ビジョン入力に依存する場合は、 `AZURE_OPENAI_DEPLOYMENT` に適切なモデルを設定してください。
- **Foundry Local** はOpenAI互換の **Chat Completions** エンドポイントを公開しており、ローカル開発向けです。Responses APIの全機能を利用するには、Azure OpenAIまたは / Microsoft Foundryを使用してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->