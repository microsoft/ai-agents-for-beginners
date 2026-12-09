# Microsoft Foundry でスケーラブルなエージェントをデプロイする

![スケーラブルなエージェントをデプロイする](../../../translated_images/ja/lesson-16-thumbnail.d78cace536bc5d50.webp)

ここまでのレッスンでは、ノートブック内で、ノートパソコン上で動作し、次のものを使って実行するエージェントを構築してきました。 `az login` そして、いくつかの環境変数を使います。学習方法としてはこれがまさに適切です。しかし、午前3時に何千人もの顧客が頼りにするエージェントを運用する方法としては適切ではありません。

このレッスンでは、「自分のマシンでは動く」状態と、「本番環境で安定して、手頃なコストで動く」状態の隔たりについて扱います。この隔たりを埋めるために、 **Microsoft Foundry** と **Microsoft Foundry Agent Service**, を使い、ツール、検索拡張、メモリ、評価、監視を備えた実際のカスタマーサポートエージェントを構築します。

## はじめに

このレッスンでは、以下を学びます。

- 「 <strong>プロトタイプのエージェント</strong> 」と **「デプロイ済みのエージェント**, 」の違いと、移行において主に重要なのが、 <em>モデルの</em> 周辺にあるあらゆる要素である理由。
- <strong>エージェントのデプロイパターン</strong> （クライアントホスト型、サービスホスト型 (ホスト型エージェント)、ワークフローオーケストレーション型）。
- Microsoft Foundry における <strong>エージェントのライフサイクル</strong> — 作成、バージョン管理、デプロイ、評価、監視、廃止。
- <strong>スケーリング戦略</strong>: — モデルのルーティング、キャッシュ、同時実行、ステートレス設計。
- <strong>可観測性</strong> — OpenTelemetry と Foundry のトレースを使用。
- <strong>コストの最適化</strong> — モデルの選択、ルーティング、評価ゲートを活用。
- <strong>エンタープライズでの考慮事項</strong>: — ガバナンス、人による承認、本番環境での安全な MCP サーバーの運用。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- エージェントのワークロードに適したデプロイパターンを選択する。
- Microsoft Foundry Agent Service にエージェントをデプロイし、バージョン管理、ガバナンス、可観測性を確保する。
- エージェントにトレース用の計装を追加し、リリースのたびに実行される評価パイプラインを接続する。
- モデルのルーティングとキャッシュを適用し、大規模環境でレイテンシーとコストを抑える。
- リスクの高いアクションに人による承認ゲートを追加し、本番環境で安全な方法で MCP サーバーを統合する。

## 前提条件

このレッスンでは、これまでのレッスンを修了し、次の内容に慣れていることを前提とします。

- 次を使ったエージェントの構築 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (レッスン 14).
- [ツールの使用](../04-tool-use/README.md) (レッスン 4) および [エージェント型 RAG](../05-agentic-rag/README.md) (レッスン 5).
- [エージェントのメモリ](../13-agent-memory/README.md) (レッスン 13) および [エージェントプロトコル / MCP](../11-agentic-protocols/README.md) (レッスン 11).
- [可観測性と評価](../10-ai-agents-production/README.md) (レッスン 10) — このレッスンはその内容を直接発展させたものです。

また、次のものが必要です。

- 次の **Azure サブスクリプション** と、 **Microsoft Foundry プロジェクト** （チャットモデルが少なくとも 1 つデプロイ済みであること）。
- 次の **Azure CLI** にサインインし、プロジェクトのディレクトリを対象に設定して、 **Foundry User** ロールをプロジェクトで割り当てます。 [コースのセットアップとサインインの確認手順](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以降と、リポジトリ内のパッケージ [`requirements.txt`](../../../requirements.txt).

ノートブック全体は、1 つのデプロイとインメモリのポリシーデータだけで実行できます。2 段階のルーティングを試す場合は、 `AZURE_AI_SMALL_MODEL` と `AZURE_AI_LARGE_MODEL` に、同じプロジェクト内にある実際のデプロイ名を設定します。Azure AI Search を任意で使用する場合は、 `AZURE_SEARCH_SERVICE_ENDPOINT` と読み取り専用のクエリキーを `AZURE_SEARCH_API_KEY`に指定してください。既存のインデックス (`contoso-policies`または `AZURE_SEARCH_INDEX_NAME`) には検索可能なポリシーテキストが含まれ、取得可能な `content` フィールドで返される必要があります。ノートブックはインデックスを検索しますが、作成やデータの投入は行いません。

## プロトタイプから本番環境へ：実際に変わること

プロトタイプのエージェントと本番環境のエージェントは、推論、ツール呼び出し、応答という同じ基本ループを共有します。変わるのは、そのループを取り巻くあらゆる要素です。本番環境のエージェントに占めるモデルの割合はおそらく 20% で、残りの 80% は運用を支える骨組みです。

| 観点 | プロトタイプ | 本番環境 |
| --- | --- | --- |
| <strong>ホスティング</strong> | ノートブックで実行 | バージョン管理と段階的なロールアウトを行うホスト型サービスとして実行 |
| **ID** | 自分の `az login` トークン | スコープを限定した RBAC を備えたマネージド ID |
| <strong>状態</strong> | インメモリで、再起動すると失われる | 外部に保存 (スレッドストア、メモリサービス) |
| <strong>障害</strong> | トレースバックを確認する | 再試行、フォールバック、デッドレター、アラート |
| <strong>コスト</strong> | 「数セント程度」 | リクエストごとに追跡し、ルーティング、キャッシュ、予算管理を実施 |
| <strong>品質</strong> | 出力を目視で確認 | リリースのたびに自動評価 |
| <strong>信頼</strong> | すべてのアクションを自分で承認 | ポリシーと、リスクの高いアクションに対する人間参加型の承認 |

この表を念頭に置いてください。以下の各セクションは、この表のいずれかの行に対応しています。

## エージェントのデプロイパターン

よく組み合わせて使うパターンが 3 つあります。

本番環境のランタイムを選ぶ前に、 [レッスン 02 の「Microsoft エージェントの種類の概要」](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)を比較してください。モデル、指示、ツールで十分なら Foundry プロンプトエージェントを選び、独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントオーケストレーションが必要ならホスト型エージェントを選びます。Microsoft Copilot ハーネスを使うプロンプトエージェントの (プレビュー) では、ファイル、ツール、スキルを使った複数ステップの処理をマネージドで実行できますが、Microsoft はこのプレビューを本番ワークロードに推奨していません。ハーネスはプロンプトエージェントのランタイム選択肢であり、別のエージェントの種類ではありません。

### 1. クライアントホスト型エージェント

エージェントオブジェクトは、 <em>アプリケーションの</em> プロセス内に存在します。コードからモデルプロバイダーを直接呼び出し、推論ループはサービス内で実行されます。これまでのレッスンではすべてこの方式を使ってきました。

- <strong>適しているケース</strong> ループを全面的に制御したい場合、独自のミドルウェアが必要な場合、または既存のバックエンドにエージェントを組み込む場合。
- <strong>トレードオフ</strong>: スケーリング、状態、回復性を自分で管理する必要があります。

### 2. ホスト型エージェント (Foundry Agent Service)

独自のエージェントコードとフレームワークをコンテナーにパッケージ化します。推論ループとオーケストレーションはコード側が担い、Foundry はコンテナーを実行し、エンドポイント、ID、スケーリング、可観測性を提供します。Foundry がオーケストレーションも担うプロンプトエージェントとは異なります。

- <strong>適しているケース</strong> Foundry によるホスティング管理のもとで、独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントオーケストレーションが必要な場合。
- <strong>トレードオフ</strong>: Foundry がホスティングを管理しても、エージェントのロジックと依存関係は引き続き自分で保守する必要があります。

### 3. エージェントワークフロー

複数のエージェント (やツール) を、明示的な制御フローを持つグラフに組み込みます。順次実行、分岐、人による承認ノード、中断・再開できる永続的なチェックポイントなどを利用できます。これは Microsoft Agent Framework の **Workflows** 機能を大規模なデプロイに適用したものです。

- <strong>適しているケース</strong> 1 つのタスクが複数の専門エージェントにまたがる場合や、途中に承認ステップが必要な場合。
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

エージェントのデプロイは一度きりの `push`ものではありません。これはループであり、ソフトウェアのリリースサイクルとよく似ています。まさにそれと同じものだからです。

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

レッスン 10 で学んだ [内容](../10-ai-agents-production/README.md): **の重要な考え方は、オフライン評価は後付けではなくゲートであるということです。.** 評価のしきい値をクリアしない新しいエージェントバージョンはリリースしません。オンラインの可観測性から得られた実環境での障害は、オフラインのテストセットに反映されます。これが一連のサイクルです。

## スケーリング戦略

エージェントのスケーリングは、ステートレスな Web API のスケーリングとは異なります。1 回のリクエストで、高コストなモデルやツールの呼び出しが複数回発生することがあるためです。負荷の大部分は、次の 4 つの手法で処理できます。

**ステートレスなリクエスト処理.** プロセスのメモリにユーザーごとの状態を保持しないでください。会話スレッドは Foundry のスレッドストアかメモリサービスに永続化し、どのインスタンスでもどのリクエストでも処理できるようにします。これにより、インスタンスを追加するだけで水平スケーリングができ、セッションの固定が不要になります。

**モデルのルーティング.** すべてのリクエストで、最も高性能な (高コストの) モデルが必要なわけではありません。意図分類や短い事実確認のような簡単なリクエストは小型で高速なモデルにルーティングし、本格的な推論が必要な場合に大型モデルを使います。Foundry の **Model Router** を使うか、軽量な分類器を自分で実装できます。ラボでは DIY 版を構築します。

**応答のキャッシュ.** サポートに関する問い合わせの多くは、ほぼ同じ内容です。 (「パスワードをリセットするにはどうすればいいですか？」)よくある質問への回答をキャッシュし、モデルを呼び出さずに返します。キャッシュヒット率がわずかでも、コストとレイテンシーを大きく削減できます。

**同時実行とバックプレッシャー.** モデルプロバイダーにはレート制限があります。同時実行数に上限を設け、指数バックオフを使って再試行し、適切に失敗させましょう。 (キューに入れた「対応中です」という応答のほうが、500 エラーより適切です。).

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

見えないものは運用できません。レッスン 10 で扱ったように、Microsoft Agent Framework は **OpenTelemetry** のトレースをネイティブに出力します。すべてのモデル呼び出し、ツール呼び出し、オーケストレーションのステップがスパンになります。本番環境では、これらのスパンを Microsoft Foundry (または OTel 互換のバックエンド) にエクスポートすることで、次のことができます。

- 顧客からの苦情を、モデルとツールのすべての呼び出しにわたってエンドツーエンドで追跡する。
- p50/および p95 のレイテンシーと、リクエストあたりのコストを継続的に監視する。
- エラー率の急増やコストの異常を、ユーザーや (財務チームが) 気付く前に検出する。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

などの属性や `customer.tier` は、 `routed.model` トレースの羅列を、答えを導き出せる質問に変える要素です。 (「エンタープライズ顧客が、小型モデルにルーティングされすぎていないか？」).

## コストの最適化

本番環境のエージェントでは、コストの大部分をトークンが占めます。影響の大きい順に、3 つの調整方法があります。

1. **適切なサイズのモデルを選ぶ.** 評価ゲートを通過する小型モデルは、ほとんどの場合、同じく通過する大型モデルより低コストです。評価を使って、慎重になりすぎて最大のモデルを選ぶのではなく、小型モデルで十分であることを <em>実証</em> しましょう。
2. **複雑さに応じてルーティングする.** 前述のとおり、大型モデルの推論が必要なリクエストに限って、大型モデルの料金を支払います。
3. **積極的にキャッシュする.** 最も安価なモデル呼び出しとは、実行せずに済んだ呼び出しです。

評価ゲートとコスト管理は、同じ取り組みを 2 つの視点から見たものです。評価によって <em>品質の下限</em>, がわかり、ルーティングとキャッシュによって、その下限の <em>コスト</em> にできるだけ近づけます。

## エンタープライズ環境へのデプロイに関する考慮事項

**ガバナンス.** ホスト型エージェントには、Foundry の RBAC、コンテンツセーフティ、監査ログが適用されます。各エージェントには、必要最小限の権限を持つマネージド ID を付与してください。ナレッジベースへの読み取り専用アクセスと、チケット管理 API へのスコープを限定したアクセスだけにとどめ、それ以外は許可しません。

**人間参加型の処理.** 払い戻しの発行、アカウントの削除、法務チームへのエスカレーションなど、一部のアクションは全面的に自動化するには影響が大きすぎます。Microsoft Agent Framework は、 <strong>承認必須の</strong> ツールをサポートしています。エージェントがアクションを提案すると実行が一時停止し、人が承認または拒否した後にワークフローが再開します。この基本機能は [レッスン 6](../06-building-trustworthy-agents/README.md)で確認しました。ここではそれをデプロイします。

**本番環境での MCP.** [MCP](../11-agentic-protocols/README.md) を使うと、標準インターフェイスを介してエージェントが外部ツールを利用できます。本番環境では、すべての MCP サーバーを信頼できない境界として扱ってください。サーバーバージョンを固定し、スコープを限定した ID で実行し、出力を検証し、シークレットは決して公開しないでください。MCP サーバーは依存関係の一つであり、依存関係にはパッチを適用し、監査し、レート制限を設ける必要があります。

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

開発、デプロイ、実行時を示す 3 つの図は、ライフサイクルの異なる 3 段階にある同じエージェントを表しています。続くラボでは、その構築手順を学びます。

## ハンズオンラボ：本番環境に対応したカスタマーサポートエージェント

ノートブックを [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 開いて、最初から最後まで取り組みましょう。次の機能を備えた **Contoso カスタマーサポートエージェント** を構築し、本番環境で考慮すべきすべての要素を組み込みます。

1. <strong>ツール呼び出し</strong> — 注文状況を確認し、サポートチケットを作成します。
2. **RAG** — ナレッジベースからポリシーに関する質問に回答します。 (Azure AI Search を使用し、ノートブックを Search リソースなしで実行できるようインメモリのフォールバックも用意します。).
3. <strong>メモリ</strong> — 会話の複数ターンにわたり顧客を記憶します。
4. <strong>モデルのルーティング</strong> — 複雑さ分類器が、各リクエストを小型モデルまたは大型モデルに振り分けます。
5. <strong>応答のキャッシュ</strong> — 繰り返しの質問にはキャッシュから回答します。
6. <strong>人による承認</strong> — しきい値を超える払い戻しは、人の承認を得るまで一時停止します。
7. <strong>評価パイプライン</strong> — 小規模なオフラインテストセットでエージェントを採点し、リリースゲートとして機能させます。
8. <strong>可観測性</strong> — すべてのリクエストを OpenTelemetry でトレースします。

### 手順

ノートブックは、本番環境で考慮すべき各要素が独立した実行可能なセクションになるよう構成されています。中心となるのは、ルーティングとキャッシュを組み合わせたリクエストハンドラーです。

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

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

各行を確認してください。フレームワーク呼び出しの背後に何も隠れないよう、ノートブックでは基本要素を意図的にシンプルにしています。

## スモークテストでデプロイ済みエージェントを検証する

上記の評価ゲートは、エージェントオブジェクトに対して <em>オフラインで</em> 実行されます。エージェントをホスト型エージェントとしてデプロイした後は、さらに手軽で低コストな確認が必要です。 **デプロイ済みのエンドポイントが実際に応答しているか？?**

「正常に」デプロイできたことが証明するのは、コントロールプレーンが定義を受け付けたことだけであり、エージェントが応答することではありません。依存関係の欠落、不適切なモデルルーティング、または期限切れの接続があると、デプロイは緑色でも何も返さないことがあります。これを検出するのが <strong>スモークテスト</strong> です。完全な評価のコストをかけずに、デプロイのたびに数秒で実行できます。

このリポジトリには、 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action を基盤とした、すぐに使えるスモークテストパイプラインが含まれています：

- <strong>カタログ</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) には、Contoso サポートエージェント向けのプロンプトとアサーションが含まれています (ポリシーに基づく回答、注文の照会、話題から逸れないこと、複数ターンにわたるスレッドの継続性)他のレッスンのエージェント用カタログも同じ場所にあります。詳しくは [`tests/README.md`](../tests/README.md).
- <strong>ワークフロー</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) では、Azure OIDC でログインし、各プロンプトをエージェントの Responses エンドポイントに POST します。アサーションが一つでも失敗するとジョブは失敗します。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

エージェントをデプロイしたら、 **Actions** タブから実行し、Foundry プロジェクトのエンドポイントとエージェント名を指定してください。フェデレーション ID はエージェントを変更せずにエンドポイントを呼び出します。これには **Foundry Agent Consumer** をエージェントに付与するか、複数のエージェントをテストする場合はプロジェクトに付与します。各層はピラミッドとして考えられます。スモークテストは (到達可能で応答しているか) デプロイのたびに実行され、オフライン評価は (リリースに十分な品質か) をプロモーション前に確認し、オンライン評価は (実環境でどのように動作しているか) を継続的に確認します。

## 理解度チェック

課題に取り組む前に、理解度を確認しましょう。

**1. 本番環境のエージェントのうち「モデル」が占める割合はおよそどれくらいで、残りは何ですか?**

<details>
<summary>回答</summary>

モデルはシステムの一部にすぎず、よく約20%と言われています。残りは運用を支える骨格です。ホスティングとバージョン管理、ID と RBAC、外部化された状態、障害処理、コスト追跡、評価、そして人間が介在する制御が含まれます。本番環境への移行で主に構築するのは、推論ループを <em>取り巻く</em> こうした仕組みです。
</details>

**2. クライアントホスト型エージェントではなく、Hosted Agent を選ぶのはどのような場合ですか?**

<details>
<summary>回答</summary>

独自のフレームワークと推論ループを維持しながら、コンテナーのホスティング、エンドポイント、スケーリング、ID、可観測性を Foundry に任せたい場合は、Hosted Agent を選びます。コードと依存関係の保守は引き続き必要です。コードを自分のアプリケーションプロセス内に置く必要がある場合はクライアントホスト型を、オーケストレーションも Foundry に任せたい場合はプロンプトエージェントを選びます。
</details>

**3. スケーラブルなエージェントでは、プロセスメモリ内の状態を持たせてはいけないのはなぜですか?**

<details>
<summary>回答</summary>

どのインスタンスでもどのリクエストでも処理できるようにするためです。これにより、スティッキーセッションを使わずに水平スケーリングできます。ユーザーごとの会話状態は、スレッドストアやメモリサービスに外部化します。状態をプロセスメモリに保持すると、再起動時に失われ、負荷を自由に分散できません。
</details>

**4. モデルルーティングはどのような問題を解決し、評価とはどのような関係がありますか?**

<details>
<summary>回答</summary>

ルーティングでは、単純なリクエストを小型で低コストかつ高速なモデルに送り、本格的な推論が必要な場合に大規模モデルを使うことで、レイテンシとコストの両方を抑えます。評価と関係するのは、評価によって <em>確認できる</em> からです。つまり、ある種類のリクエストに対して小型モデルで十分な品質があることを確認できます。評価なしのルーティングは、単なる当て推量です。
</details>

**5. 「評価ゲート」とは何ですか。また、ライフサイクルのどこに位置しますか?**

<details>
<summary>回答</summary>

評価ゲートは、新しいエージェントのバージョンにオフラインのテストセットを実行し、合格率がしきい値に達しない限りデプロイをブロックします。ライフサイクルの「バージョン」と「デプロイ」の間に位置し、リリース後に確認するのではなく、品質をリリースの前提条件にします。
</details>

**6. 本番環境で MCP サーバーを信頼できない境界として扱うべきなのはなぜですか?**

<details>
<summary>回答</summary>

エージェントが呼び出す外部依存関係だからです。バージョンを固定し、権限を限定した ID で実行し、出力を検証して、レート制限を設け、秘密情報を決して渡さないようにします。これは、あらゆるサードパーティ依存関係に適用するのと同じ規律です。その出力はエージェントの推論に取り込まれるため、検証せずに信頼することはセキュリティリスクになります。
</details>

**7. 本番エージェントのコストに最も大きな影響を与えることが多い変更は何ですか。また、それはなぜですか?**

<details>
<summary>回答</summary>

モデルの適正化、つまり評価ゲートに合格する範囲で最も小さなモデルを使うことです。コストの大部分はトークン数によって決まるため、品質基準を満たす小型モデルは、ほとんどの場合、大型モデルより低コストです。キャッシュとルーティングでさらにコストを下げられますが、最初に適切なベースモデルを選ぶことが最も大きな効果をもたらします。
</details>

**8. 次のようなスパン属性は、 `customer.tier` と `routed.model` 可観測性においてどのような役割を果たしますか?**

<details>
<summary>回答</summary>

生のトレースを、回答可能なビジネス上の問いに変換します。属性がなければスパンが並ぶだけですが、属性があれば「エンタープライズ顧客が小型モデルにルーティングされすぎていないか」「最も遅いリクエストをどのモデルが処理しているか」といった質問ができます。属性を使うことで、運用上重要な切り口でテレメトリを分類できます。
</details>

## 課題

ラボで作成したカスタマーサポートエージェントを、次の特定のシナリオに対応できるよう強化してください： **SaaS 企業向けのサブスクリプション請求サポートエージェント.**

提出物には以下を含めてください：

1. <strong>ツールを置き換える</strong> 請求業務に関連するものにしてください： `get_subscription_status`, `get_invoice`、および `issue_credit` (を超えるクレジットは $人間の承認を必須にする).
2. **RAG ドキュメントを3件追加する** 会社の返金ポリシー、請求サイクル、解約ポリシーを扱うものにしてください。
3. <strong>評価セットを拡張する</strong> 少なくとも8件のケースを含め、そのうち少なくとも2件は <em>人間の承認プロセスを</em> 起動する必要があるケースにしてください。また、評価ゲートが正しく合格または不合格を判定することを確認してください。
4. **コストレポートを1つ追加する**: エージェントにさまざまなクエリを10件実行した後、小型モデルに送られた件数、大型モデルに送られた件数、キャッシュから応答された件数を出力してください。

短い段落を書き (Markdown のセルに) 選んだモデルルーティングのルールと、それを実際のトラフィックでどのように検証するかを説明してください。唯一の正解はありません。本番運用に関する懸念事項が一貫性をもって組み込まれているかが評価されます。

## まとめ

このレッスンでは、Microsoft Foundry を使ってエージェントをプロトタイプから本番環境へ移行しました：

- 本番環境への移行で主に必要なのは、モデルを取り巻く <strong>運用の骨格</strong> 、つまりホスティング、ID、状態管理、障害処理、コスト、品質、信頼性の整備です。
- 3つの <strong>デプロイパターン</strong> 、すなわちクライアントホスト型、Hosted Agents、Agent Workflows と、それぞれの適した場面を学びました。
- エージェントの **ライフサイクルをたどり、オフライン**, 評価が <strong>リリースゲートとして機能し</strong> 、オンラインの可観測性で障害をテストセットに反映する流れを確認しました。
- 次の <strong>スケーリング戦略</strong> を適用しました。ステートレス設計、モデルルーティング、キャッシュ、並行処理の上限設定を行い、 <strong>コスト最適化</strong>.
- につなげました。 <strong>エンタープライズ制御</strong>: として、RBAC、人間が介在する承認、本番環境に安全な MCP 統合を組み込みました。
- そして、これらすべての懸念事項を実行可能なコードにまとめた、 <strong>本番環境対応のカスタマーサポートエージェント</strong> を構築しました。

次のレッスンでは逆の道をたどります。エージェントをクラウドで拡張するのではなく、 <em>縮小して</em> 1台の開発マシンに持ち込み、完全にローカルで実行します。

## 追加リソース

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry ドキュメント</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service の概要</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry の Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 前のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

## 次のレッスン

[ローカル AI エージェントの作成](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->