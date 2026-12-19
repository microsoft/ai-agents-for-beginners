# Microsoft Foundry を使用したスケーラブルなエージェントのデプロイ

![スケーラブルなエージェントのデプロイ](../../../translated_images/ja/lesson-16-thumbnail.d78cace536bc5d50.webp)

ここまでのコースでは、ノートブック内でノート PC 上で動作し、次によって駆動されるエージェントを構築してきました `az login` と、いくつかの環境変数です。学習方法としてはまさに適切です。しかし、午前3時に何千人もの顧客が頼るエージェントを動かす方法としては適切ではありません。

このレッスンでは、「自分のマシンでは動く」状態から「本番環境で確実かつ手頃なコストで動く」状態への隔たりを扱います。この隔たりを埋めるために使用するのが **Microsoft Foundry** と **Microsoft Foundry Agent Service**, です。ツール、検索、メモリ、評価、監視を備えた実際のカスタマーサポートエージェントを構築します。

## はじめに

このレッスンでは、次の内容を取り上げます。

- 次の違い <strong>プロトタイプのエージェント</strong> と <strong>デプロイ済みエージェント</strong>, そして、移行において重要なのは主にモデルの <em>周辺にある</em> すべてである理由。
- <strong>エージェントのデプロイパターン</strong> ：クライアントホスト型、サービスホスト型 (ホステッドエージェント)、ワークフローオーケストレーション型。
- Microsoft Foundry における <strong>エージェントのライフサイクル</strong> — 作成、バージョン管理、デプロイ、評価、監視、廃止。
- <strong>スケーリング戦略</strong>: モデルルーティング、キャッシュ、並行処理、ステートレス設計。
- <strong>可観測性</strong> ：OpenTelemetry と Foundry のトレースを使用します。
- <strong>コストの最適化</strong> モデル選択、ルーティング、評価ゲートによって実現します。
- <strong>エンタープライズに関する考慮事項</strong>: ガバナンス、人による承認、本番環境で MCP サーバーを安全に実行する方法。

## 学習目標

このレッスンを修了すると、次の方法がわかるようになります。

- エージェントのワークロードに適したデプロイパターンを選択する。
- エージェントを Microsoft Foundry Agent Service にデプロイし、バージョン管理、ガバナンス、可観測性を確保する。
- トレース用にエージェントを計測し、リリースのたびに実行する評価パイプラインを接続する。
- モデルルーティングとキャッシュを適用し、大規模運用時のレイテンシとコストを抑える。
- 高リスクの操作に人による承認ゲートを追加し、本番環境で安全に MCP サーバーを統合する。

## 前提条件

このレッスンでは、これまでのレッスンを修了し、次の内容に慣れていることを前提とします。

- 次を使用したエージェントの構築 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (レッスン14).
- [ツールの使用](../04-tool-use/README.md) (レッスン4) および [エージェント型 RAG](../05-agentic-rag/README.md) (レッスン5).
- [エージェントメモリ](../13-agent-memory/README.md) (レッスン13) および [エージェントプロトコル / MCP](../11-agentic-protocols/README.md) (レッスン11).
- [可観測性と評価](../10-ai-agents-production/README.md) (レッスン10) — このレッスンはその内容を直接発展させます。

また、次のものも必要です。

- 次の **Azure サブスクリプション** および **Microsoft Foundry プロジェクト** 少なくとも1つのチャットモデルがデプロイされているもの。
- 次の **Azure CLI** プロジェクトのディレクトリにサインイン済みで、 **Foundry User** ロールがプロジェクトに割り当てられていること。次の手順に従ってください。 [コースのセットアップとサインインの確認](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以降、およびリポジトリに含まれるパッケージ [`requirements.txt`](../../../requirements.txt).

ノートブック全体を動かすには、デプロイが1つあれば十分で、ポリシーデータはメモリ内に置かれます。2段階のルーティングを試すには、次を設定します `AZURE_AI_SMALL_MODEL` および `AZURE_AI_LARGE_MODEL` 同じプロジェクト内の実際のデプロイ名にします。たとえば、 `gpt-6-luna` を小規模モデル層に、 `gpt-5-mini` を大規模モデル層に指定します。次を確認してください。 [Foundry モデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 選択する前に。Azure AI Search を任意で使用する場合は、両方を指定してください。 `AZURE_SEARCH_SERVICE_ENDPOINT` および読み取り専用クエリキーを `AZURE_SEARCH_API_KEY`に設定します。既存のインデックス (`contoso-policies`または `AZURE_SEARCH_INDEX_NAME`) には検索可能なポリシーテキストが含まれており、取得可能な `content` フィールドにそのテキストが返される必要があります。ノートブックはインデックスをクエリしますが、作成やデータ投入は行いません。

## プロトタイプから本番環境へ：実際に何が変わるのか

プロトタイプのエージェントと本番環境のエージェントは、推論、ツール呼び出し、応答という同じ基本ループを共有します。変わるのは、そのループを取り巻くすべてです。本番環境のエージェントにおいてモデルが占めるのはおそらく20%で、残りの80%は運用を支える骨組みです。

| 考慮事項 | プロトタイプ | 本番環境 |
| --- | --- | --- |
| <strong>ホスティング</strong> | ノートブックで実行 | ホステッドサービスとして実行し、バージョン管理と段階的なロールアウトを行う |
| **ID** | 自分の `az login` トークン | スコープを限定した RBAC を備えるマネージド ID |
| <strong>状態</strong> | メモリ内に保存され、再起動時に失われる | 外部化 (スレッドストア、メモリサービス) |
| <strong>障害</strong> | トレースバックを確認する | 再試行、フォールバック、デッドレター、アラート |
| <strong>コスト</strong> | 「数セント程度」 | リクエストごとに追跡し、ルーティング、キャッシュ、予算管理を行う |
| <strong>品質</strong> | 出力を目視で確認する | リリースのたびに自動評価する |
| <strong>信頼</strong> | すべての操作を自分で承認する | ポリシーと、人の関与によるリスクの高い操作への対応 |

この表を念頭に置いてください。以下の各セクションは、この表のいずれかの行に対応しています。

## エージェントのデプロイパターン

よく組み合わせて使うデプロイパターンは3つあります。

本番環境のランタイムを選ぶ前に、次を比較してください。 [レッスン02の Microsoft エージェントの種類の概要](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。モデル、指示、ツールだけで十分な場合は Foundry プロンプトエージェントを、独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントオーケストレーションが必要な場合はホステッドエージェントを選びます。Microsoft Copilot ハーネスを備えたプロンプトエージェントは (プレビュー) では、ファイル、ツール、スキルを使った複数ステップの作業をマネージドで実行できますが、Microsoft はこのプレビューを本番ワークロードに推奨していません。ハーネスはプロンプトエージェントのランタイム選択肢であり、独立したエージェントの種類ではありません。

### 1. クライアントホスト型エージェント

エージェントオブジェクトは <em>お使いの</em> アプリケーションプロセス内に存在します。コードからモデルプロバイダーを直接呼び出し、推論ループはサービス内で実行されます。これまでの各レッスンで扱ってきたのがこの方式です。

- <strong>次の場合に使用</strong> ループを完全に制御する必要がある場合、カスタムミドルウェアが必要な場合、または既存のバックエンドにエージェントを組み込む場合。
- <strong>トレードオフ</strong>: スケーリング、状態、回復性を自分で管理する必要があります。

### 2. ホステッドエージェント (Foundry Agent Service)

独自のエージェントコードとフレームワークをコンテナーにパッケージ化します。推論ループとオーケストレーションはコード側で管理し、Foundry はコンテナーを実行してエンドポイント、ID、スケーリング、可観測性を提供します。Foundry もオーケストレーションを担うプロンプトエージェントとは異なります。

- <strong>次の場合に使用</strong> 独自のフレームワーク、状態、ミドルウェア、またはマネージドホスティングでのマルチエージェントオーケストレーションが必要な場合。
- <strong>トレードオフ</strong>: Foundry がホスティングを管理していても、エージェントのロジックと依存関係は引き続き保守する必要があります。

### 3. エージェントワークフロー

複数のエージェント (とツール) を、順次実行、分岐、人による承認ノード、一時停止と再開が可能な永続的チェックポイントなど、明示的な制御フローを持つグラフとして構成します。これは Microsoft Agent Framework の <strong>ワークフロー</strong> 機能を大規模なデプロイに適用したものです。

- <strong>次の場合に使用</strong> 1つのタスクが複数の専門エージェントにまたがる場合、または途中に承認ステップが必要な場合。
- <strong>トレードオフ</strong>: 構成要素が増え、オーケストレーションレベルの可観測性が必要になります。

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Microsoft Foundry におけるエージェントのライフサイクル

エージェントのデプロイは一度きりの `push`作業ではありません。ソフトウェアのリリースサイクルによく似たループです。まさにソフトウェアのリリースサイクルだからです。

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

次から引き継がれる重要な考え方は、 [レッスン10](../10-ai-agents-production/README.md): **オフライン評価は後付けではなく、ゲートである.** 新しいエージェントのバージョンは、評価のしきい値をクリアしない限りリリースされません。その後、オンラインの可観測性によって実際の障害がオフラインのテストセットに反映されます。これが全体のループです。

## スケーリング戦略

エージェントのスケーリングは、ステートレスな Web API のスケーリングとは異なります。各リクエストで、コストの高いモデル呼び出しやツール呼び出しが複数回発生する可能性があるためです。主に4つの手法で負荷に対応します。

**ステートレスなリクエスト処理.** プロセスメモリにユーザーごとの状態を保持しないでください。会話スレッドを Foundry のスレッドストアまたはメモリサービスに永続化すれば、どのインスタンスでもあらゆるリクエストを処理できます。これにより、インスタンスを追加して水平スケーリングでき、セッション固定も不要になります。

**モデルルーティング.** すべてのリクエストで、最も高性能な (かつ最も高価な) モデルが必要なわけではありません。意図分類や短い事実回答などの単純なリクエストは小型で高速なモデルにルーティングし、本格的な推論には大型モデルを使います。Foundry の **Model Router** を使って実現することも、自分で軽量な分類器を実装することもできます。ラボでは独自実装のバージョンを構築します。

**応答キャッシュ.** 多くのサポート問い合わせは、ほぼ同じ内容です (「パスワードをリセットするにはどうすればよいですか？」)。よくある質問への回答をキャッシュし、モデルを呼び出さずに返します。キャッシュヒット率が控えめでも、コストとレイテンシを大きく削減できます。

**並行処理とバックプレッシャー.** モデルプロバイダーにはレート制限があります。並行処理数を制限し、指数バックオフによる再試行を使い、適切に失敗を処理してください。 (キューに入れて「対応中です」と返すほうが、500エラーを返すより優れています).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## 本番環境での可観測性

見えないものは運用できません。レッスン10で説明したとおり、Microsoft Agent Framework は **OpenTelemetry** のトレースをネイティブに出力します。モデル呼び出し、ツール呼び出し、オーケストレーションの各ステップがスパンになります。本番環境では、それらのスパンを Microsoft Foundry (または任意の OTel 互換バックエンド) にエクスポートして、次のことができます。

- モデルやツールの呼び出しをすべて通して、1件の顧客からの苦情をエンドツーエンドで追跡する。
- p50/p95 レイテンシとリクエストあたりのコストを時間の経過とともに監視する。
- エラー率の急増やコストの異常を、ユーザーや (財務チームが) 気付く前に検知してアラートを出す。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

次のような属性が `customer.tier` および `routed.model` 大量のトレースを、答えを導き出せる情報に変えます (「エンタープライズ顧客が小型モデルにルーティングされすぎていないか？」).

## コストの最適化

本番環境のエージェントでは、コストの大部分をトークンが占めます。効果の大きい順に、3つの手段があります。

1. **モデルを適切な規模にする.** 評価ゲートを通過する小型モデルは、同じく通過する大型モデルより、ほぼ常に低コストです。評価を使って、 <em>実証</em> し、慎重を期して最大のモデルをデフォルトにするのではなく、小型モデルで十分であることを確認します。
2. **複雑さに応じてルーティングする.** 前述のとおり、大型モデルの推論が必要なリクエストに限って、大型モデルの料金を支払います。
3. **積極的にキャッシュする.** 最も安価なモデル呼び出しは、そもそも実行しない呼び出しです。

評価ゲートとコスト管理は、同じ取り組みを2つの観点から見たものです。評価は <em>品質の下限</em>, を示し、ルーティングとキャッシュはコストをその下限にできるだけ近い <em>水準に</em> 保ちます。

## エンタープライズのデプロイに関する考慮事項

**ガバナンス.** ホステッドエージェントは Foundry の RBAC、コンテンツセーフティ、監査ログを継承します。各エージェントには必要最小限の権限を持つマネージド ID を付与してください。ナレッジベースへの読み取り専用アクセスや、チケット管理 API へのスコープ限定アクセスなどにとどめ、それ以上の権限は与えません。

**人の関与.** 返金の実行、アカウントの削除、法務チームへのエスカレーションなど、自動化するには影響が大きすぎる操作があります。Microsoft Agent Framework は <strong>承認必須</strong> のツールをサポートします。エージェントが操作を提案すると、実行が一時停止し、人が承認または却下した後、ワークフローが再開します。この機能の基本は [レッスン6](../06-building-trustworthy-agents/README.md)で学びました。ここでは、それをデプロイします。

**本番環境での MCP.** [MCP](../11-agentic-protocols/README.md) を使うと、標準インターフェイスを通じてエージェントが外部ツールを利用できます。本番環境では、すべての MCP サーバーを信頼できない境界として扱ってください。サーバーのバージョンを固定し、スコープを限定した ID で実行し、出力を検証し、秘密情報を決して公開しないでください。MCP サーバーは依存関係の一つです。依存関係には、パッチ適用、監査、レート制限が必要です。

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

この3つの図、つまり開発、デプロイ、ランタイムは、ライフサイクルの3段階にある同じエージェントを示しています。続くラボでは、その構築手順を説明します。

## ハンズオンラボ：本番環境に対応したカスタマーサポートエージェント

開いてください [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) を最初から最後まで進めます。次のものをすべて組み込んだ **Contoso カスタマーサポートエージェント** を構築します。

1. <strong>ツール呼び出し</strong> — 注文状況の照会とサポートチケットの作成。
2. **RAG** — ナレッジベースからポリシーに関する質問に回答。 (Azure AI Search。Search リソースがなくてもノートブックを実行できるよう、メモリ内のフォールバックを用意します。).
3. <strong>メモリ</strong> — 会話のやり取りをまたいで顧客情報を記憶。
4. <strong>モデルルーティング</strong> — 複雑さ分類器が、各リクエストを小型モデルまたは大型モデルにルーティング。
5. <strong>応答キャッシュ</strong> — 繰り返しの質問にキャッシュから回答。
6. <strong>人による承認</strong> — 返金処理はすべて判断のために一時停止し、しきい値を超える返金は担当者の承認に回す。
7. <strong>評価パイプライン</strong> — 小規模なオフラインテストセットでエージェントを採点し、リリースゲートとして機能。
8. <strong>可観測性</strong> — すべてのリクエストを OpenTelemetry でトレース。

### ウォークスルー

ノートブックは、本番運用の各要素が独立して実行できるセクションになるよう構成されています。中心となるのは、ルーティングとキャッシュを組み合わせたリクエストハンドラーです。

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

リリースを保護する評価ゲートは、次のようになります。

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

すべての行を確認してください。ノートブックでは、フレームワーク呼び出しの背後に何も隠れないよう、基本要素を意図的に小さく保っています。

## デプロイ済みエージェントをスモークテストで検証する

上記の評価ゲートは <em>オフラインで</em> エージェントオブジェクトに対して実行されます。エージェントをHosted Agentとしてデプロイしたら、もう1つ、さらに低コストのチェックが必要です。 **デプロイ済みエンドポイントが実際に応答しているか?**

「デプロイ成功」は、コントロールプレーンが定義を受け付けたことを示すだけで、エージェントが応答することを保証しません。依存関係の不足、モデルルーティングの誤り、接続の期限切れなどにより、デプロイは緑色でも何も返さないことがあります。 <strong>スモークテスト</strong> を実行すれば、フル評価のコストをかけずに、デプロイのたびに数秒でそれを検出できます。

このリポジトリには、次をベースにしたすぐに使えるスモークテストパイプラインが含まれています。 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actionです。

- <strong>カタログ</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) には、Contosoサポートエージェント用のプロンプトとアサーションが含まれています。 (ポリシーに基づく回答、注文の検索、話題から逸れないこと、複数ターンにわたるスレッドの継続性)。ほかのレッスンのエージェント用カタログも隣にあります。詳しくは [`tests/README.md`](../tests/README.md).
- <strong>ワークフロー</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) はAzure OIDCでログインし、各プロンプトをエージェントのResponsesエンドポイントにPOSTします。アサーションが1つでも満たされない場合、ジョブは失敗します。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

エージェントをデプロイしたら、 **Actions** タブから実行し、Foundryプロジェクトのエンドポイントとエージェント名を指定します。フェデレーションIDはエージェントを変更せずにエンドポイントを呼び出します。エージェントに **Foundry Agent Consumer** を付与するか、複数のエージェントをテストする場合はプロジェクトに付与してください。各層をピラミッドとして考えてみましょう。スモークテストは (到達可能で、応答しているか？) をデプロイのたびに実行し、オフライン評価は (出荷できる品質か？) を昇格前に実行し、オンライン評価は (実環境でどのように動作しているか？) を継続的に実行します。

## 理解度チェック

課題に進む前に、理解度を確認しましょう。

**1. 本番環境のエージェントのうち「モデル」が占める割合はおよそどのくらいで、残りは何ですか?**

<details>
<summary>回答</summary>

モデルはシステムの一部にすぎず、よく約20%と言われます。残りは運用を支える骨組みです。ホスティングとバージョン管理、IDとRBAC、外部化された状態、障害処理、コスト追跡、評価、そして人間が介在する制御が含まれます。本番環境への移行は、主に推論ループを <em>取り巻く</em> すべてのものを構築することです。
</details>

**2. クライアントホスト型エージェントではなく、Hosted Agentを選ぶのはどのような場合ですか?**

<details>
<summary>回答</summary>

独自のフレームワークと推論ループを維持しながら、Foundryにコンテナのホスティング、エンドポイント、スケーリング、ID、可観測性の管理を任せたい場合は、Hosted Agentを選びます。コードと依存関係の保守は引き続き必要です。コードを独自のアプリケーションプロセス内に置く必要がある場合はクライアントホスト型を、オーケストレーションもFoundryに任せたい場合はプロンプトエージェントを選びます。
</details>

**3. スケーラブルなエージェントでは、なぜ自身のプロセスメモリに状態を保持してはいけないのですか?**

<details>
<summary>回答</summary>

どのインスタンスでもどのリクエストでも処理できるようにするためです。これにより、スティッキーセッションなしで水平スケーリングできます。ユーザーごとの会話状態は、スレッドストアやメモリサービスに外部化します。状態をプロセスメモリに保持すると、再起動時に失われ、負荷を自由に分散できません。
</details>

**4. モデルルーティングはどのような問題を解決し、評価とはどのように関係しますか?**

<details>
<summary>回答</summary>

ルーティングでは、単純なリクエストを小型で安価かつ高速なモデルに送り、本格的な推論が必要な場合に大型モデルを使うことで、レイテンシとコストの両方を抑えます。評価との関係は、評価によって、ある種類のリクエストに小型モデルで十分であることが <em>証明される</em> 点です。評価なしのルーティングは、あてずっぽうにすぎません。
</details>

**5.「評価ゲート」とは何ですか。また、ライフサイクルのどこに位置しますか?**

<details>
<summary>回答</summary>

評価ゲートは、新しいエージェントバージョンに対してオフラインテストセットを実行し、合格率がしきい値を超えない限りデプロイをブロックします。ライフサイクルの「バージョン」と「デプロイ」の間に位置し、リリース後に確認するのではなく、品質をリリースの前提条件にします。
</details>

**6. 本番環境でMCPサーバーを信頼できない境界として扱うべきなのはなぜですか?**

<details>
<summary>回答</summary>

エージェントが呼び出す外部依存関係だからです。バージョンを固定し、権限を絞ったIDで実行し、出力を検証し、レート制限を設け、秘密情報を決して渡さないようにします。サードパーティの依存関係に適用するのと同じ対策です。出力はエージェントの推論に取り込まれるため、検証せずに信頼することはセキュリティリスクになります。
</details>

**7. 本番環境のエージェントのコストに最も大きな影響を与えることが多い変更は何ですか。また、それはなぜですか?**

<details>
<summary>回答</summary>

モデルの適正化、つまり評価ゲートを通過できる最小のモデルを使うことです。コストの大部分はトークンによって決まるため、品質基準を満たす小型モデルは、大型モデルよりほとんどの場合安価です。キャッシュとルーティングでさらにコストを削減できますが、適切なベースモデルを選ぶことが最初の段階で最も大きな効果をもたらします。
</details>

**span属性（たとえば `customer.tier` や `routed.model` ）は、可観測性においてどのような役割を果たしますか?**

<details>
<summary>回答</summary>

生のトレースを、回答可能なビジネス上の問いに変換します。属性がなければspanが並ぶだけですが、属性があれば「エンタープライズ顧客が小型モデルにルーティングされすぎていないか？」や「最も遅いリクエストをどのモデルが処理しているか？」といった問いを調べられます。属性を使うと、運用上重要なディメンションごとにテレメトリを切り分けられます。
</details>

## 課題

ラボで作成したカスタマーサポートエージェントを取り上げ、次の特定のシナリオに対応できるよう強化してください。 **SaaS企業のサブスクリプション請求サポートエージェント.**

提出物には、次の内容を含めてください。

1. <strong>ツールを置き換える</strong> 請求に関連するものにします。 `get_subscription_status`, `get_invoice`、および `issue_credit` (を超えるクレジットは $人間の承認を必須にする).
2. **RAGドキュメントを3つ追加する** 会社の返金ポリシー、請求サイクル、解約ポリシーを扱うものにします。
3. <strong>評価セットを拡張する</strong> 少なくとも8件のケースを含め、そのうち少なくとも2件は <em>必要に応じて</em> 人間の承認フローを起動するようにし、評価ゲートが正しく合否を判定することを確認します。
4. **コストレポートを1つ追加する**: エージェントでさまざまなクエリを10件実行した後、小型モデルに送られた件数、大型モデルに送られた件数、キャッシュから応答された件数を出力します。

短い段落を書き (Markdownセルに) 採用したモデルルーティングルールと、実際のトラフィックを使ってどのように検証するかを説明してください。唯一の正解はありません。本番運用上の懸念事項が一貫性をもって連携されているかを評価します。

## まとめ

このレッスンでは、Microsoft Foundryを使ってエージェントをプロトタイプから本番環境へ移行しました。

- 本番環境への移行で重要なのは、主にモデルを取り巻く <strong>運用の骨組み</strong> です。ホスティング、ID、状態、障害処理、コスト、品質、信頼性が含まれます。
- 3つの <strong>デプロイパターン</strong> （クライアントホスト型、Hosted Agent、Agent Workflows）と、それぞれが適する状況を学びました。
- エージェントの **ライフサイクルをたどり、オフラインの**, 評価が <strong>リリースゲートとして機能し</strong> オンラインの可観測性によって障害がテストセットにフィードバックされる仕組みを確認しました。
- 次の <strong>スケーリング戦略</strong> （ステートレス設計、モデルルーティング、キャッシュ、同時実行数の制限）を適用し、 <strong>コスト最適化</strong>.
- とのつながりを確認しました。エンタープライズ **制御を組み込み、**: RBAC、人間による承認、そして本番環境に安全なMCP統合を実現しました。
- これらすべての懸念事項を実行可能なコードで結びつけた、 <strong>本番環境に対応したカスタマーサポートエージェント</strong> を構築しました。

次のレッスンでは逆の道のりをたどります。エージェントをクラウドで大規模に運用するのではなく、エージェントを *縮小し、* 1台の開発者マシン上で完全にローカルに実行します。

## 追加リソース

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryのドキュメント</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Serviceの概要</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft FoundryのModel Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 出荷の準備はできましたか？

本番環境のエージェントを支える運用の骨組み、すなわちデプロイパターン、評価ゲート、可観測性、コスト管理、エンタープライズ向けの保護策を学びました。レッスン17と18では、ローカルエージェントとエージェントのセキュリティを扱います。これらの実践を1つのエージェントで一貫して学べる、別のエンドツーエンドの本番環境への道のりについては、次をご覧ください。

**[AIエージェントをゼロから本番環境へ](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** これは1つの例、 <strong>開発者オンボーディングエージェント</strong>. を使って、順番に進められるよう構成されています。このエージェントをライフサイクル全体にわたって扱います。

- <strong>設計</strong>, してから <strong>構築</strong> します。Microsoft Agent Frameworkを使用します。
- <strong>評価</strong> します。このレッスンで学んだものと同じリリースゲートの考え方をMicrosoft Foundryで実践します。
- <strong>デプロイ</strong> してホスト型エージェントとして本番環境に備えます。ガバナンス、メモリ、MCPを介したツールボックス、A2Aを扱います。

このコースでは、本番運用上の懸念事項を1つのエージェントのライフサイクル全体を通じて結びつけます。

## 前のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

## 次のレッスン

[ローカルAIエージェントの作成](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->