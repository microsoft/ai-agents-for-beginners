# 変更履歴

以下に、 **AI Agents for Beginners** コースの重要な変更をすべて記録しています。

## [Released] — 2026-12-07

### 追加

- **個人用アカウントでの Azure サインイン手順** を [コースのセットアップ](./00-course-setup/README.md)に追加しました。テナントの選択、任意のテナント固定、Foundry プロジェクトへのアクセス、セットアップの確認、認証のトラブルシューティングについて説明しています。
- **実行可能な Foundry プロンプトエージェントと Copilot ハーネスのサンプル** を Lesson 02 に追加し、プロンプト、ホステッド、その他の Microsoft エージェントの種類を比較するガイダンスも加えました。
- **任意のリモート A2A 依存関係** を [Lesson 11](./11-agentic-protocols/README.md)に追加しました。ワークフローノートブックではプロセス内の連携を実演するため、既定のコースインストールとは分離しています。
- **Lesson 08 の並行旅行の例を修正し、** プランナーが単独で動作するようにしました。ストリーミングされる各回答には実行者 ID が表示され、ガイドはノートブックのファンアウトグラフと一致し、順次依存関係を使用するタイミングを説明します。

### 変更

- **コース概要と学習ガイダンスを更新し、** メイン README と [学習ガイド](./STUDY_GUIDE.md)で、Foundry、直接 Azure OpenAI、ローカルプロバイダーの各方法を明確にし、レッスンの前提条件へのリンクを追加しました。
- **Foundry を利用する Python Agent Framework ノートブックの認証を標準化し、** Azure CLI の資格情報を使用するようにしました。テナントの指定は任意で、実行前チェックでは対応方法も提示します。稼働中の Azure 設定や資格情報は含まれていません。
- **既定の SDK 依存関係のバージョン固定を更新し、** 任意の A2A アダプターと SDK を別途 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 の MCP サーバーを MCP SDK 2.x の `MCPServer` API**, に移行し、直接クライアントを更新して `streamable_http_client`、Chainlit デモの MCP 1.x 依存関係を分離しました。プロトコルのサンプルでは、非推奨となったサーバー起点のサンプリング通知やロギング通知を使わずに、進捗とエリシテーションを実演します。
- **スモークテストの認可ガイダンスを修正し、** 開発者の Foundry User ロールではなく、ワークロード ID に Foundry Agent Consumer を使用するようにしました。

### 検証と制限事項

- 現在のルートと分離された Chainlit の依存関係セットは、 `pip install --dry-run`で問題なく解決しました。公開パッケージインデックスで、固定した Agent Framework、Azure、MCP の各バージョンが最新であることを確認しました。
- 6 件の MCP イベントストアテストに合格しました。MCP SDK 2.3.0 でのループバック統合テストでは、ツールの一覧表示、エリシテーションの受け付け、3 つのサーバーツールの実行、進捗コールバックの受信を確認しました。また、ローカルテストエージェントを使用して、Agent Framework Core 1.26.0 で並行旅行グラフもテストに合格しました。
- 以前のライブ検証では、主要な Python Agent Framework ノートブック 10 件と Lesson 02 のプロンプトエージェントおよびハーネスのサンプルを対象とし、重点的な認証テスト 5 件に合格しました。この検証は現在の依存関係更新より前のものであり、現在のバージョン固定で全ノートブックが動作することを示すものではありません。
- 任意の A2A パッケージのペアは、依存関係チェックとローカルでのクライアント構築に合格しました。リモート A2A の相互運用性はテストしていません。
- 個人用アカウントでのサインイン、ホステッド Foundry の実行、Azure を利用するノートブックの実行、Lesson 08 の Bing 接続ワークフロー、ホステッドエージェントのデプロイはライブテストしていません。Lesson 08 のワークフローはローカルテストエージェントで実行しました。
- 稼働中のプロジェクト設定や資格情報は追加しておらず、翻訳ファイルも変更していません。

## [Released] — 2026-12-02

### 追加

- **Microsoft エージェントの種類の概要** を [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)に追加しました。Microsoft 365 Copilot の宣言型/カスタム エンジン エージェントと Microsoft Foundry のプロンプト、音声ベースのプロンプト、ホステッドエージェントを比較する表、Microsoft Copilot ハーネスの (プレビュー) ランタイムに関するガイダンス、選択ガイド、理解度確認の質問 3 件を追加しました。
- <strong>相互リンク</strong> を [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)、および [Lesson 16](./16-deploying-scalable-agents/README.md)から追加し、Lesson 12 と 13 のコンテキストエンジニアリングとメモリにもリンクしました。

### 変更

- **Lesson 02 のサービスに関するガイダンス** では Microsoft Foundry Agent Service を使用するようになりました (旧 Azure AI Agent Service)。一般的なパブリックプレビュー表記を削除し、このコースの V2 スタックと従来のスレッド/実行 SDK の例を区別して、最新のドキュメントにリンクしました。
- **Lesson 16 のホスティングに関するガイダンス** では、ホステッドエージェントでオーケストレーションを所有する場合と、プロンプトエージェントで Foundry が管理する場合を区別しています。Microsoft Copilot ハーネスのプレビューは、本番ワークロードには推奨されません。
- <strong>最新ソースに基づく修正</strong> には、サポート対象の Microsoft 365 宣言型エージェントのシナリオで推奨されるプロコードの方法として Work IQ Dev Tools を追加し、標準ハーネスエージェントからハーネス駆動型エージェントを作成する Copilot Studio のオプションも含めました。

### 注記と既知の制限事項

- Foundry の宣言型ワークフローの (プレビューは) に終了したため、 **2026 年 12 月 1 日**; 概要では Microsoft Agent Framework によるコードベースのオーケストレーションと移行ガイダンスを案内しています。
- ソース確認日： **2026 年 12 月 2 日**. コードサンプル、ノートブック、依存関係、CI に変更はありません。翻訳と翻訳済み画像は、マージ後に Co-op Translator に任せます。

## [Released] — 2026-07-14

このリリースでは、新たに非推奨となった 2 つのモデルからコースを移行し、残りの Lesson ノートブックを安定版 Microsoft Agent Framework API に移行するとともに、稼働中の Microsoft Foundry デプロイに対して Python ノートブックを検証しました。

### 変更

- **非推奨モデルから移行 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 両モデルは `gpt-4.1` および `gpt-4.1-mini` 現在、非推奨です (公開されている廃止日： **2026 年 10 月 14 日**)。コース内のすべての参照を、 (ドキュメント、 `.env.example`Python、/.NET のノートブックとサンプルから、非推奨ではないモデルに置き換えました) 。Lesson 16 のモデルルーティングの例では、小型と `gpt-5-mini`大型の違いを示す例を、/小型 `gpt-5-nano` (と) 大型 `gpt-5-mini` (を使って維持しています)。ベンダー提供のサードパーティファイル ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、過去の GitHub Models のテキスト、および `azure-openai-to-responses` スキルの機能に関する注記は、意図的に変更していません。
- **Lesson 14 のハンドオフノートブックを安定版 API に移行.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) では、 `agent_framework.orchestrations.HandoffBuilder` を使用し、 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`ベースのストリーミングを行うようになりました。また、 `FoundryChatClient` (削除されたプレ 1.0 の `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` シンボルを置き換えました。).
- **Lesson 14 の Human-in-the-Loop ノートブックを安定版 API に移行.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) では、 `ctx.request_info(...)` + `@response_handler` (を使って一時停止するようになりました。削除された `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)を置き換え、 `WorkflowBuilder(start_executor=..., output_executors=[...])`を使ってビルドし、 `default_options={"response_format": ...}`を介して構造化出力を処理し、ノートブックを無人で実行できるようスクリプトによる回答を使用します (ブロッキングなしで `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：モデルのデプロイ名を `gpt-5-mini`に切り替え、 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 のルーティング) と、これまで欠けていた `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 のブラウザー操作).
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt))： `agent-framework`, `agent-framework-foundry`と `agent-framework-openai` を `~=1.10.0` 固定し、一貫性のある検証済みのセットにしました (1.11.0 では、このレッスンで使用するインターフェイスに実験的な破壊的変更が導入されています).

### 注記と既知の制限事項

- **稼働中の Microsoft Foundry に対して検証済み.** Python ノートブックは、 `nbconvert` を使用して、以下を備えた Microsoft Foundry プロジェクトに対してヘッドレスで実行しました `gpt-5-mini` (および `gpt-5-nano` Lesson 16 のルーティング用)。各自のプロジェクトに非推奨ではない同等のモデルをデプロイしてください。ノートブックはデプロイ名を `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **一部の Lesson では追加リソースが引き続き必要.** Lesson 05 では Azure AI Search が必要です。Lesson 08 の Bing グラウンディングワークフローでは (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing 接続と Microsoft Foundry Agent Service のホステッドツールが必要です。Lesson 13 の (Cognee) と Lesson 17 の (Foundry Local) には、それぞれ独自のランタイムが必要です。

## [Released] — 2026-07-13

このリリースでは、デプロイに関する学習を完成させる 2 つの新しい Lesson を追加します。Microsoft Foundry を使ったエージェントのスケールアップと、1 台のワークステーションへのスケールダウンを扱います。さらに、スモークテストパイプライン、コースナビゲーションの更新、新しい学習者向けスキル、ブランド表示の更新も含まれます。

### 追加

- **Lesson 16 — Microsoft Foundry によるスケーラブルなエージェントのデプロイ.** 新しい Lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) と実行可能なノートブック [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) を追加しました。運用環境向けのカスタマーサポートエージェントを構築します。 (ツール、RAG、メモリ、モデルルーティング、応答キャッシュ、人による承認、評価ゲート、OpenTelemetry トレース)を備え、開発用と/デプロイ用の/ランタイムを示す Mermaid 図、理解度確認、課題、チャレンジも含みます。
- **Lesson 17 — Foundry Local と Qwen によるローカル AI エージェントの作成.** 新しい Lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) とノートブック [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) を追加しました。すべての処理をデバイス上で行うエンジニアリングアシスタントを構築します。 (Foundry Local を介した Qwen の関数呼び出し、サンドボックス化されたファイルツール、Chroma によるローカル RAG、任意のローカル MCP)に加えて、ローカルのみの / ローカル RAG と / ツール呼び出しの図、理解度確認、課題、チャレンジを含みます。
- **スモークテストパイプライン.** 新しい [AI スモークテスト](https://github.com/marketplace/actions/ai-smoke-test) ワークフロー [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) と、 [tests/](./tests/README.md) 以下の Lesson 01、04、05、16 のデプロイ可能なエージェント向けレッスン別カタログを追加しました。インデックス README では、各カタログと対応する Lesson およびホステッドエージェント名を一覧にしています。Lesson 16 には「スモークテストによるデプロイ済みエージェントの検証」セクションを追加し、Lesson 01 から/04/05 には任意のスモークテストへの参照を追加しました。
- **学習者向けスキル.** 以下に新しい Agent Skills を追加しました。 `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (では Lesson 16 と 17 のガイダンスをパッケージ化し、)、 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (では稼働中の Microsoft Foundry に対してノートブックのサンプルを検証する方法を説明します / Azure OpenAI のセットアップ).
- **ノートブック検証ランナー.** 新しい [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) を追加しました。すべての Python ノートブックをヘッドレスで実行し、 `nbconvert` と PASS/FAIL の一覧を (とともに表示します `results.json`)。リポジトリのルートと Python を自動検出し、コース以外のノートブックを除外します (`.venv`, `site-packages`, `translations`スキルのテンプレートアセットを含め) 、 `.NET` ノートブックは既定で対象外とし、 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`にも対応しています `-Python`.
- **。コースナビゲーション.** Lesson 11～15 に前の Lesson と/次の Lesson へのリンクを追加しました (これまではありませんでしたが、) これにより、コース全体をどちらの方向にも 00 → 18 とつなげられます。
- **新しいサムネイル.** Lesson 16 と 17 のサムネイルに加えて、リポジトリのソーシャル画像を更新しました [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (には、新しい 2 つの Lesson と `aka.ms/ai-agents-beginners` URL).
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt))に `foundry-local-sdk` および `chromadb` を追加し、Lesson 17 で使用します。

### 変更

- **メイン [README.md](./README.md)** の Lesson 表で、Lesson 16 と 17 のコンテンツへのリンクを追加しました (以前は「近日公開」でした)。リポジトリの画像を `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 更新し、Lesson ごとのガイドと学習パスに Lesson 16 と 17 を追加するとともに、「デプロイ済みエージェントをスモークテストで検証する」セクションを追加しました。
- **[AGENTS.md](./AGENTS.md)**: では Lesson 数を更新し、/説明 (00–18)にスモークテストの検証セクションを追加するとともに、Lesson 16 と/17 のサンプル命名例を追加しました。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "「前の Lesson」のリンク先を Lesson 17 に変更しました (以前は Lesson 15 でした)。これにより一連のリンクがつながりました。
- **非推奨ではないモデルでモデル参照を標準化.** すべての `gpt-4o` / `gpt-4o-mini` コース全体の参照 (ドキュメント、 `.env.example`、Python/.NET のノートブックとサンプル) を `gpt-4.1-mini` — `gpt-4o` (すべてのバージョン) は2026年に廃止予定です。レッスン16のモデルルーティング例では、小規模な/大規模との対比を `gpt-4.1-mini` (小規模) と `gpt-4.1` (大規模)を維持します。Pythonノートブックでは、モデル名をハードコードする代わりに環境変数からモデルを選択するようになりました (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 。

### 注記と既知の制限

- **スモークテストの認証.** Azure OIDC シークレットを構成し (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ワークロード ID に割り当てます **Foundry Agent Consumer** を各ターゲットエージェントに付与します。複数のエージェントをテストする場合はプロジェクトスコープで付与できます。ワークフロー ID に必要なのは開発者の **Foundry User** ロールではありません。 [テストの/README.md](./tests/README.md).
- **レッスン17はローカル専用.** Foundry Responses エンドポイントがないため、スモークテストのアクションは適用されません。ワークステーションでノートブックを実行して検証してください。

## [Released] — 2026-07-06

このリリースでは、コースを **Azure OpenAI Responses API**, に移行し、製品名を **Microsoft Foundry** および **Microsoft Agent Framework (（MAF）)**, に統一し、GitHub Models を廃止して、SDK バージョンを更新するとともに、ローカルモデルや Foundry での他のフレームワークのホスティングに関する新しいコンテンツを追加しました。

### 追加

- <strong>移行スキル</strong> — 以下の [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (をインストールしました： [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) から、 `.agents/skills/`参照資料とスキャナースクリプトを含みます。
- **Foundry Local (モデルをデバイス上で実行)** — 「代替プロバイダー：Foundry Local」セクションを新たに追加： [00-course-setup/README.md](./00-course-setup/README.md) インストール手順、 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`の説明と、Microsoft Agent Framework への接続方法を掲載し、 `FoundryLocalManager` 経由での `OpenAIChatClient`.
- **LangChain のホスティング / Microsoft Foundry 上での LangGraph エージェント** — セクションを新たに追加： [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) および実行可能なサンプル [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) を使用し、 `langchain-azure-ai[hosting]` と `ResponsesHostServer` (プロトコルを使った `/responses` プロトコル)を基にしています。 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 「実例：Microsoft Project Opal」セクションを新たに追加： [15-browser-use/README.md](./15-browser-use/README.md) Opal をエンタープライズ向けコンピューター操作エージェントとして位置づけ、コースの概念との対応を説明 (ヒューマン・イン・ザ・ループ、信頼性、/セキュリティ、プランニング、Skills).
- **レッスン02の2つ目のPythonサンプル** — 以下を追加： [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (「変更」参照 — 旧 Semantic Kernel ノートブックから移行) し、レッスンのREADMEにリンクを追加しました。
- <strong>モデルとプロバイダー</strong> セクションを追加： [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 変更

- **Chat Completions から Responses API へ (Python).** モデルを直接呼び出していたサンプルを Chat Completions から Responses API に移行しました (`client.responses.create(input=..., store=False)`, `resp.output_text`)。安定版 Azure OpenAI エンドポイントに対して `OpenAI` クライアントを使用し、 `/openai/v1/` エンドポイントを使用します (いいえ `api_version`)。対象サンプル：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 関数呼び出しのウォークスルー全体 (ツールスキーマを Responses 形式にフラット化し、ツールの結果を `function_call_output`, `max_output_tokens`として返すなど。).
- **GitHub Models から Azure OpenAI へ.** GitHub Models は非推奨となり、 (廃止予定は **2026年7月**) で、Responses API をサポートしていません。GitHub Models を使用するコードパスはすべて Azure OpenAI に変換しました。 / Python と .NET のサンプル全体で Microsoft Foundry を使用：
  - Python：レッスン08のワークフローノートブック (`01`–`03`)、レッスン14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` および関連する `.md` ドキュメント、さらにレッスン08のdotNETワークフローノートブック/`.md` (`01`–`03`) では現在 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` を使用します `AzureCliCredential`.
- **Semantic Kernel から Microsoft Agent Framework へ.** 旧 `02-semantic-kernel.ipynb` は、Azure OpenAI の (Responses API) を使用するよう書き換え、名前を変更しました： `02-python-agent-framework-azure-openai.ipynb`.
- **以下を標準化 `FoundryChatClient` + `as_agent`.** を参照していたREADMEとノートブックのコードを `AzureAIProjectAgentProvider` レッスン01およびフレームワーク独自のサンプルで使用されている標準パターンに統一しました： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` を使用する形式です `provider.as_agent(...)`。レッスン02～14のREADMEとノートブック全体を更新しました (（例：レッスン13のメモリ、レッスン14のすべてのノートブック、 `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **製品名.** 英語コンテンツ全体で名称を変更：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (変更なし：「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」、および環境変数名。)
- <strong>依存関係</strong> ([requirements.txt](../../requirements.txt)):
  - バージョンを固定 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - バージョンを固定 `openai>=1.108.1` (Responses API に必要な最小バージョン).
  - 削除 `azure-ai-inference` (は、移行した GitHub Models サンプルでのみ使用されていました).
- <strong>環境構成</strong> ([.env.example](../../.env.example))：GitHub Models の変数を削除 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)を追加し、 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`と任意の `AZURE_OPENAI_API_KEY`を設定。名称を Microsoft Foundry に更新しました。
- <strong>ドキュメント</strong> — 以下を更新： [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)および [STUDY_GUIDE.md](./STUDY_GUIDE.md) 上記に関する (セットアップ用環境変数、検証スニペット、プロバイダーの説明、名称).

### 削除

- セットアップドキュメントから GitHub Models のオンボーディング手順と環境変数を削除 (Azure OpenAI に置き換えられたため / Microsoft Foundry).

### セキュリティ / プライバシー (公開共有に関するクリーンアップ)

- 実際の **Azure サブスクリプション ID**, リソースグループ名、 / リソース名、Bing 接続 ID に加え、開発者の <strong>ローカルファイルパスとユーザー名</strong>, を漏えいしていた Jupyter ノートブックの実行結果を消去：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 追跡対象の英語コンテンツに API キー、トークン、サブスクリプション ID、個人のパスが残っていないことを確認しました (ただし、 `GITHUB_TOKEN` 残っている参照は、ワークフロー内の GitHub Actions トークンと、レッスン11のセットアップにある GitHub MCP サーバーの PAT です。どちらも正当なもので、GitHub Models とは無関係です).

### 注記と既知の制限

- **未実行/未コンパイル.** これらは API と/名称の正確性を更新した教育用サンプルです。実際の Azure リソースに対しては実行しておらず、この環境では .NET サンプルもコンパイルしていません。ご自身の Microsoft Foundry / Azure OpenAI デプロイで検証してください。
- **モデルのデプロイは Responses API をサポートしている必要があります.** 次のようなデプロイを使用してください： `gpt-4.1-mini`, `gpt-4.1`、または `gpt-5.x` モデル。古いモデルは Responses の基本機能をサポートしていますが、すべての機能に対応しているわけではありません。
- **エージェントフレームワークのバージョン.** サンプルは最新の MAF を対象としています (`>=1.10.0`)。標準的なエージェント作成呼び出しは `client.as_agent(...)`です。API はフレームワークの公開ドキュメントとインストール済みビルドで検証しました。別のバージョンを固定する場合は、メソッドが利用可能か確認してください (`as_agent` と `create_agent`).
- **レッスン08のワークフローノートブック04** は意図的に `AzureAIAgentClient` (を維持しています `agent-framework-azure-ai`) 。これは Microsoft Foundry Agent Service のホストツールを使用するためです (（Bing グラウンディング、コードインタープリター）)。すでに Responses API ベースです。
- **..NET の既定のデプロイ.** レッスン08の.NETワークフローサンプル2つでは、以前は特定のモデルをハードコードしていましたが、現在は既定で `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)を使用します。サンプルがマルチモーダルの/ビジョン入力に依存する場合は、 `AZURE_OPENAI_DEPLOYMENT` を適切なモデルに設定してください。
- **Foundry Local** は OpenAI 互換の **Chat Completions** エンドポイントを公開し、ローカル開発を目的としています。Azure OpenAI を使用するか、 / 完全な Responses API 機能セットを利用するには Microsoft Foundry を使用してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->