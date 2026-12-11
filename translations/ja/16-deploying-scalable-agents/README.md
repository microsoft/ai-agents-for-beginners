# Microsoft Foundry を使用したスケーラブルなエージェントのデプロイ

![スケーラブルなエージェントのデプロイ](../../../translated_images/ja/lesson-16-thumbnail.d78cace536bc5d50.webp)

ここまでのコースでは、ノートブック内でノート PC 上で動作し、次のものによって制御されるエージェントを構築してきました： `az login` そして、いくつかの環境変数。学習方法としてはまさに適切です。しかし、午前3時に何千人もの顧客が依存するエージェントを実行する方法としては適切ではありません。

このレッスンでは、「自分のマシンでは動く」状態から、「本番環境で確実かつ手頃なコストで動く」状態への隔たりについて学びます。この隔たりを、 **Microsoft Foundry** と **Microsoft Foundry Agent Service**, を使って、ツール、検索、メモリ、評価、監視機能を備えた実際のカスタマーサポートエージェントを構築しながら埋めていきます。

## はじめに

このレッスンでは、次の内容を扱います。

- 次の違い <strong>プロトタイプエージェント</strong> と <strong>デプロイ済みエージェント</strong>, 、そして移行の大部分が、モデルの <em>周辺にあるもの</em> についてである理由。
- <strong>エージェントのデプロイパターン</strong> ：クライアントホスト型、サービスホスト型 (ホスト型エージェント)、ワークフローオーケストレーション型。
- Microsoft Foundry における <strong>エージェントのライフサイクル</strong> — 作成、バージョン管理、デプロイ、評価、監視、廃止。
- <strong>スケーリング戦略</strong>: モデルのルーティング、キャッシュ、同時実行、ステートレス設計。
- <strong>可観測性</strong> と OpenTelemetry、Foundry のトレース機能。
- <strong>コスト最適化</strong> モデルの選択、ルーティング、評価ゲートによる最適化。
- <strong>エンタープライズでの考慮事項</strong>: ガバナンス、人による承認、本番環境での MCP サーバーの安全な実行。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- エージェントのワークロードに適したデプロイパターンを選択する。
- エージェントを Microsoft Foundry Agent Service にデプロイし、バージョン管理、ガバナンス、可観測性を確保する。
- エージェントにトレース機能を組み込み、すべてのリリース前に実行される評価パイプラインを接続する。
- モデルのルーティングとキャッシュを適用し、規模の拡大に応じてレイテンシとコストを管理する。
- 高リスクのアクションに人による承認ゲートを追加し、本番環境で安全に MCP サーバーを統合する。

## 前提条件

このレッスンでは、これまでのレッスンを完了し、次の内容に慣れていることを前提とします。

- 次を使ったエージェントの構築： [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (レッスン14).
- [ツールの使用](../04-tool-use/README.md) (レッスン4) および [エージェント型 RAG](../05-agentic-rag/README.md) (レッスン5).
- [エージェントメモリ](../13-agent-memory/README.md) (レッスン13) および [エージェント型プロトコル / MCP](../11-agentic-protocols/README.md) (レッスン11).
- [可観測性と評価](../10-ai-agents-production/README.md) (レッスン10) — このレッスンはその内容を直接発展させたものです。

また、次のものが必要です。

- 次の **Azure サブスクリプション** および **Microsoft Foundry プロジェクト** デプロイ済みのチャットモデルが少なくとも1つあるもの。
- 次の **Azure CLI** プロジェクトのディレクトリにサインイン済みで、 **Foundry User** ロールがプロジェクトに付与されていること。 [コースのセットアップとサインインの確認手順](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以降、およびリポジトリ内のパッケージ [`requirements.txt`](../../../requirements.txt).

ノートブック全体を実行するには、デプロイメント1つとインメモリのポリシーデータがあれば十分です。2つのルーティング階層を試すには、 `AZURE_AI_SMALL_MODEL` および `AZURE_AI_LARGE_MODEL` を同じプロジェクト内の実際のデプロイ名に設定します。Azure AI Search を任意で使用する場合は、次の両方を指定します。 `AZURE_SEARCH_SERVICE_ENDPOINT` と、読み取り専用のクエリキーを次に指定します。 `AZURE_SEARCH_API_KEY`既存のインデックス (`contoso-policies`または `AZURE_SEARCH_INDEX_NAME`) には、検索可能なポリシーテキストが含まれ、取得可能な `content` フィールドで返される必要があります。ノートブックはインデックスをクエリしますが、作成やデータの投入は行いません。

## プロトタイプから本番環境へ：実際に変わること

プロトタイプエージェントと本番エージェントは、推論、ツール呼び出し、応答という同じ基本ループを共有します。変わるのは、そのループを取り巻くすべてのものです。本番エージェントにおいてモデルが占める割合はおそらく20%で、残り80%は運用の骨組みです。

| 懸念事項 | プロトタイプ | 本番環境 |
| --- | --- | --- |
| <strong>ホスティング</strong> | ノートブックで実行 | ホスト型サービスとして実行し、バージョン管理して段階的に展開 |
| **ID** | 自分の `az login` トークン | スコープを限定した RBAC を備えたマネージド ID |
| <strong>状態</strong> | インメモリで、再起動すると失われる | 外部に保存 (スレッドストア、メモリサービス) |
| <strong>障害</strong> | トレースバックを確認する | 再試行、フォールバック、デッドレター、アラート |
| <strong>コスト</strong> | 「数セントだから大丈夫」 | リクエストごとに追跡し、ルーティング、キャッシュ、予算管理 |
| <strong>品質</strong> | 出力を目視で確認する | すべてのリリース前に自動評価 |
| <strong>信頼</strong> | すべてのアクションを承認する | リスクのあるアクションにポリシーと人間参加型の仕組みを適用 |

この表を念頭に置いてください。以下の各セクションは、この表のいずれかの行に対応しています。

## エージェントのデプロイパターン

よく組み合わせて使うデプロイパターンは3つあります。

本番環境のランタイムを選ぶ前に、次を比較してください。 [レッスン02の「Microsoft エージェントの種類の概要」](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。モデル、指示、ツールで十分な場合は Foundry プロンプトエージェントを、独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントのオーケストレーションが必要な場合はホスト型エージェントを選びます。Microsoft Copilot ハーネスを使用するプロンプトエージェントの (プレビュー版) では、ファイル、ツール、スキルを使った複数ステップの作業をマネージドで実行できますが、Microsoft はこのプレビューを本番ワークロードに推奨していません。ハーネスはプロンプトエージェントのランタイムの選択肢であり、独立したエージェントの種類ではありません。

### 1. クライアントホスト型エージェント

エージェントオブジェクトは、 <em>アプリケーションの</em> プロセス内に存在します。コードはモデルプロバイダーを直接呼び出し、推論ループはサービス内で実行されます。これまでのすべてのレッスンで扱ってきた方式です。

- <strong>次の場合に使用</strong> ループを完全に制御する必要がある場合、カスタムミドルウェアが必要な場合、または既存のバックエンドにエージェントを組み込む場合。
- <strong>トレードオフ</strong>: スケーリング、状態管理、回復性を自分で担う必要があります。

### 2. ホスト型エージェント (Foundry Agent Service)

独自のエージェントコードとフレームワークをコンテナーにパッケージ化します。推論ループとオーケストレーションはコードが担い、Foundry はコンテナーを実行してエンドポイント、ID、スケーリング、可観測性を提供します。Foundry がオーケストレーションも担うプロンプトエージェントとは異なります。

- <strong>次の場合に使用</strong> Foundry が管理するホスティング環境で、独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントのオーケストレーションが必要な場合。
- <strong>トレードオフ</strong>: Foundry がホスティングを管理していても、エージェントのロジックと依存関係は引き続き自分で保守する必要があります。

### 3. エージェントワークフロー

複数のエージェント (とツール) を、順次実行、分岐、人による承認ノード、一時停止と再開が可能な永続的チェックポイントなど、明示的な制御フローを備えたグラフに組み合わせます。これは、Microsoft Agent Framework の <strong>ワークフロー</strong> 機能をデプロイ規模で適用したものです。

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

エージェントのデプロイは一度きりの `push`作業ではありません。ソフトウェアのリリースサイクルとよく似たループです。まさにそれと同じものだからです。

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

レッスン10から引き継がれる重要な考え方は、 [レッスン10](../10-ai-agents-production/README.md): **オフライン評価は後付けではなく、ゲートである.** ということです。評価のしきい値をクリアしない限り、新しいエージェントバージョンはリリースしません。その後、オンラインの可観測性によって実環境での障害をオフラインのテストセットにフィードバックします。これが一連のサイクルです。

## スケーリング戦略

エージェントの各リクエストは、コストの高いモデル呼び出しやツール呼び出しを複数回引き起こす可能性があるため、ステートレスな Web API とはスケーリングの方法が異なります。負荷の大部分は、次の4つの手法で対処できます。

**ステートレスなリクエスト処理.** プロセスメモリにユーザーごとの状態を保持しないでください。会話スレッドを Foundry のスレッドストアまたはメモリサービスに永続化し、どのインスタンスでもどのリクエストでも処理できるようにします。これにより、インスタンスを追加して水平スケーリングでき、セッション固定が不要になります。

**モデルのルーティング.** すべてのリクエストに、最も高性能で (最も高価な) モデルが必要なわけではありません。意図分類や短い事実確認の回答など単純なリクエストは小型で高速なモデルにルーティングし、本格的な推論には大型モデルを使います。Foundry の **Model Router** を利用するか、独自に軽量な分類器を実装できます。ラボでは DIY 版を作成します。

**応答のキャッシュ.** サポートに関する問い合わせの多くは、ほとんど同じ内容です。 (「パスワードをリセットするにはどうすればよいですか？」)。よくある質問への回答をキャッシュし、モデルを呼び出さずに提供します。キャッシュヒット率がそれほど高くなくても、コストとレイテンシを大きく削減できます。

**同時実行とバックプレッシャー.** モデルプロバイダーにはレート制限があります。同時実行数を制限し、指数バックオフを使って再試行し、適切に失敗処理を行いましょう。 (キューに入れて「対応中です」と返すほうが、500 エラーよりも適切です。).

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

## 本番環境の可観測性

見えないものは運用できません。レッスン10で扱ったように、Microsoft Agent Framework は **OpenTelemetry** トレースをネイティブに出力します。モデル呼び出し、ツールの呼び出し、オーケストレーションの各ステップがスパンになります。本番環境では、これらのスパンを Microsoft Foundry (または任意の OTel 互換バックエンド) にエクスポートすることで、次のことができます。

- すべてのモデルとツールの呼び出しを通じて、顧客からの苦情をエンドツーエンドでトレースする。
- p50 と/p95 のレイテンシ、およびリクエストあたりのコストを経時的に監視する。
- エラー率の急増やコストの異常を、ユーザーが (または財務チームが) 気づく前に検知する。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

次のような属性があれば、 `customer.tier` や `routed.model` 単なるトレースの羅列から、答えを導き出せるようになります。 (「エンタープライズ顧客が小型モデルにルーティングされすぎていないか？」).

## コスト最適化

本番環境のエージェントでは、コストの大部分をトークンが占めます。効果の大きい順に、次の3つの方法があります。

1. **適切なサイズのモデルを選ぶ.** 評価ゲートを通過する小型モデルは、評価ゲートを通過する大型モデルよりも、ほぼ常に低コストです。評価を使って、 <em>証明し</em> ましょう。最も大きなモデルを選ぶのではなく、小型モデルで十分な性能が得られることを確認してください。
2. **複雑さに応じてルーティングする.** 前述のとおり、大型モデルによる推論が必要なリクエストに限って、大型モデルの料金を支払います。
3. **積極的にキャッシュする.** 最も安価なモデル呼び出しは、そもそも実行せずに済んだ呼び出しです。

評価ゲートとコスト管理は、同じ取り組みを異なる角度から見たものです。評価によって <em>品質の下限</em>, を把握し、ルーティングとキャッシュによって、その下限の <em>コスト</em> にできるだけ近づけます。

## エンタープライズ環境へのデプロイに関する考慮事項

**ガバナンス.** ホスト型エージェントは、Foundry の RBAC、コンテンツセーフティ、監査ログを継承します。各エージェントには、必要最小限の権限を持つマネージド ID を付与してください。ナレッジベースへの読み取り専用アクセス、チケット管理 API へのスコープを限定したアクセスなどにとどめ、それ以上は付与しません。

**人間参加型の制御.** 返金、アカウントの削除、法務チームへのエスカレーションなど、自動化には影響が大きすぎるアクションもあります。Microsoft Agent Framework は、 <strong>承認必須の</strong> ツールをサポートします。エージェントがアクションを提案すると実行が一時停止し、人が承認または拒否した後、ワークフローが再開します。この仕組みの基本要素は [レッスン6](../06-building-trustworthy-agents/README.md)で学びました。ここではそれをデプロイします。

**本番環境での MCP.** [MCP](../11-agentic-protocols/README.md) を使うと、標準インターフェイスを介してエージェントが外部ツールを利用できます。本番環境では、すべての MCP サーバーを信頼できない境界として扱ってください。サーバーのバージョンを固定し、スコープを限定した ID で実行し、出力を検証し、シークレットを決して公開しないでください。MCP サーバーは依存関係であり、依存関係は更新、監査、レート制限の対象です。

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

開発、デプロイ、ランタイムという3つの図は、エージェントのライフサイクルにおける3つの段階を示したものです。続くラボでは、そのエージェントの構築手順を説明します。

## ハンズオンラボ：本番環境に対応したカスタマーサポートエージェント

開いて [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 最初から最後まで取り組んでください。次の機能を備えた **Contoso カスタマーサポートエージェント** を組み立てます。あらゆる本番環境向けの要件を組み込んでいます。

1. <strong>ツール呼び出し</strong> — 注文状況の確認とサポートチケットの作成。
2. **RAG** — ナレッジベースからポリシーに関する質問に回答。 (— Azure AI Search。Search リソースがなくてもノートブックを実行できるよう、インメモリのフォールバックを用意。).
3. <strong>メモリ</strong> — 会話のやり取りを通じて顧客を記憶。
4. <strong>モデルのルーティング</strong> — 複雑さ分類器によって、各リクエストを小型または大型のモデルにルーティング。
5. <strong>応答のキャッシュ</strong> — 繰り返しの質問にはキャッシュから回答。
6. <strong>人による承認</strong> — しきい値を超える返金は一時停止し、人の承認を待機。
7. <strong>評価パイプライン</strong> — 小規模なオフラインテストセットでエージェントを評価し、リリースゲートとして機能。
8. <strong>可観測性</strong> — すべてのリクエストを OpenTelemetry でトレース。

### 手順

ノートブックは、本番環境の各要件が独立して実行できるセクションに分かれています。中心となるのは、ルーティングとキャッシュを組み合わせたリクエストハンドラーです。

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

すべての行を確認してください。ノートブックでは、フレームワーク呼び出しの背後に隠れるものがないよう、基本要素を意図的に小さく保っています。

## スモークテストでデプロイ済みエージェントを検証する

上記の評価ゲートは、 <em>オフラインで</em> エージェントオブジェクトに対して実行されます。エージェントをホスト型エージェントとしてデプロイした後は、さらに簡単で低コストなチェックが必要です。 **デプロイ済みのエンドポイントが実際に応答しているか？?**

「正常に」デプロイできたことが証明するのは、コントロールプレーンが定義を受け入れたということだけです。エージェントが応答する証明にはなりません。依存関係の欠落、不適切なモデルルーティング、期限切れの接続があると、デプロイは緑色でも何も返さないことがあります。それを検出するための <strong>スモークテスト</strong> なら、完全な評価を実行するコストをかけずに、すべてのデプロイで数秒以内に検出できます。

このリポジトリには、次を基盤とするすぐに使えるスモークテストパイプラインが含まれています。 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>カタログ</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) には、Contoso サポートエージェント向けのプロンプトとアサーションが含まれています。 (ポリシーに基づく回答、注文の検索、話題から逸れないこと、複数ターンにわたるスレッドの継続性)。ほかのレッスンのエージェント用カタログも同じ場所にあります。詳しくは [`tests/README.md`](../tests/README.md).
- <strong>ワークフロー</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) は Azure OIDC でログインし、各プロンプトをエージェントの Responses エンドポイントに POST します。アサーションが1つでも失敗すると、ジョブも失敗します。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

エージェントをデプロイしたら、 **Actions** タブから実行し、Foundry プロジェクトのエンドポイントとエージェント名を指定します。フェデレーション ID はエージェントを変更せずにエンドポイントを呼び出します。エージェント、または複数のエージェントをテストする場合はプロジェクトに、 **Foundry Agent Consumer** を付与します。各層をピラミッドとして考えてみましょう。スモークテストは (到達可能で応答しているか) をデプロイのたびに実行し、オフライン評価は (リリースに十分な品質か) を昇格前に実行します。オンライン評価は (実環境でどのように動作しているか) を継続的に確認します。

## 理解度チェック

課題に進む前に、理解度を確認しましょう。

**1. 本番環境のエージェントのうち、「モデル」が占める割合はおよそどれくらいで、残りは何ですか?**

<details>
<summary>回答</summary>

モデルはシステムの一部にすぎず、よく引用される割合は約20%です。残りは運用を支える骨組みです。ホスティングとバージョン管理、IDとRBAC、外部化された状態、障害処理、コスト追跡、評価、そして人間参加型の制御が含まれます。本番環境への移行とは、主に推論ループの <em>周囲に</em> これらすべてを構築することです。
</details>

**2. クライアントホスト型エージェントよりも Hosted Agent を選ぶのはどのような場合ですか?**

<details>
<summary>回答</summary>

独自のフレームワークと推論ループを使い続けながら、コンテナーのホスティング、エンドポイント、スケーリング、ID、可観測性を Foundry に管理してもらいたい場合は、Hosted Agent を選びます。コードと依存関係の保守は引き続き必要です。コードを独自のアプリケーションプロセス内に置く必要がある場合はクライアントホスト型を、オーケストレーションも Foundry に任せたい場合はプロンプトエージェントを選びます。
</details>

**3. スケーラブルなエージェントでは、なぜ自身のプロセスメモリに状態を保持してはいけないのですか?**

<details>
<summary>回答</summary>

どのインスタンスでもあらゆるリクエストを処理できるようにするためです。これにより、スティッキーセッションなしで水平スケーリングが可能になります。ユーザーごとの会話状態は、スレッドストアやメモリサービスに外部化します。状態をプロセスメモリに置くと、再起動時に失われ、負荷を自由に分散できなくなります。
</details>

**4. モデルルーティングはどのような問題を解決し、評価とどのように関係しますか?**

<details>
<summary>回答</summary>

ルーティングでは、単純なリクエストを小型で安価かつ高速なモデルに送り、本格的な推論が必要な場合に大規模モデルを使うことで、レイテンシとコストの両方を抑えます。評価との関係は、評価によって <em>証明できる</em> からです。つまり、ある種類のリクエストには小型モデルで十分だと確認できます。評価なしのルーティングは、単なる当て推量です。
</details>

**5. 「評価ゲート」とは何ですか。また、ライフサイクルのどこに位置しますか?**

<details>
<summary>回答</summary>

評価ゲートは、新しいエージェントのバージョンに対してオフラインのテストセットを実行し、合格率がしきい値を超えない限りデプロイを阻止します。ライフサイクルの「バージョン」と「デプロイ」の間に位置し、リリース後に品質を確認するのではなく、品質をリリースの前提条件にします。
</details>

**6. 本番環境で MCP サーバーを信頼できない境界として扱うべきなのはなぜですか?**

<details>
<summary>回答</summary>

エージェントが呼び出す外部依存関係だからです。バージョンを固定し、権限を限定した ID で実行し、出力を検証して、レート制限を設け、シークレットを決して渡さないようにします。これは、あらゆるサードパーティ依存関係に適用するのと同じ対応です。出力はエージェントの推論に取り込まれるため、検証せずに信頼することはセキュリティリスクになります。
</details>

**7. 本番環境のエージェントのコストに最も大きな影響を与えることが多い変更は何ですか。また、それはなぜですか?**

<details>
<summary>回答</summary>

モデルの適正化、つまり評価ゲートに合格できる範囲で最も小さなモデルを使うことです。コストの大部分はトークンによって決まるため、品質基準を満たす小型モデルは、ほとんどの場合、大型モデルより安価です。キャッシュとルーティングによってさらにコストを削減できますが、適切なベースモデルの選択が最も大きな一次的効果をもたらします。
</details>

**8. 観測性において、次のようなスパン属性はどのような役割を果たしますか： `customer.tier` および `routed.model` 。?**

<details>
<summary>回答</summary>

生のトレースを、ビジネス上の問いに答えられるデータに変えます。属性がなければスパンが並ぶだけですが、属性があれば「エンタープライズ顧客が小型モデルにルーティングされすぎていないか」「最も遅いリクエストを処理しているモデルはどれか」といった問いを立てられます。属性を使えば、運用にとって重要な切り口でテレメトリを分析できます。
</details>

## 課題

ラボで作成したカスタマーサポートエージェントを、次の特定のシナリオ向けに強化しましょう。 **SaaS 企業のサブスクリプション請求サポートエージェント.**

提出物には次を含めてください。

1. <strong>ツールを置き換える</strong> 請求に関連するものにします。 `get_subscription_status`, `get_invoice`、および `issue_credit` (超過分のクレジット $が50を超える場合は人間の承認を必須にします。).
2. **RAG ドキュメントを3つ追加する** 会社の返金ポリシー、請求サイクル、解約ポリシーを扱うものにします。
3. <strong>評価セットを拡張する</strong> 少なくとも8つのケースを含め、そのうち少なくとも2つは <em>人間の承認フローを</em> 起動すべきケースとし、評価ゲートが正しく合格または不合格になることを確認します。
4. **コストレポートを1つ追加する**: エージェントに混合クエリを10件実行した後、小型モデルに送られた件数、大型モデルに送られた件数、キャッシュから返された件数を出力します。

短い段落を書く (Markdown セルに) どのモデルルーティングルールを選んだか、実際のトラフィックを使ってどのように検証するかを説明してください。唯一の正解はありません。本番運用に関する懸念が、一貫性を持って結び付けられているかを評価します。

## まとめ

このレッスンでは、Microsoft Foundry を使ってエージェントをプロトタイプから本番環境へ移行しました。

- 本番環境への移行で主に必要となるのは、モデルを支える <strong>運用の骨組み</strong> です。ホスティング、ID、状態、障害処理、コスト、品質、信頼性が含まれます。
- 3つの <strong>デプロイパターン</strong> （クライアントホスト型、Hosted Agent、Agent Workflows）と、それぞれに適した場面を学びました。
- エージェントの **ライフサイクルをたどり、オフラインの**, 評価が <strong>リリースゲートとして機能し</strong> オンラインの可観測性が障害をテストセットに反映させる流れを確認しました。
- 次の **スケーリング戦略を適用しました。** ステートレス設計、モデルルーティング、キャッシュ、同時実行数の制限を取り上げ、これらを **コスト最適化に結び付けました。**.
- 次の **エンタープライズ制御を組み込みました。**: RBAC、人間参加型の承認、本番環境に適した MCP 統合です。
- 次のような **本番環境対応のカスタマーサポートエージェントを構築しました。** これらすべての懸念事項を、実行可能なコードで一つにまとめています。

次のレッスンでは、逆の道をたどります。エージェントをクラウドへスケールアップするのではなく、エージェントを <em>持ち帰って</em> 1台の開発者マシン上で完全にローカルに実行します。

## その他のリソース

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry のドキュメント</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service の概要</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry の Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## リリースの準備はできましたか？

本番環境のエージェントを支える運用の骨組みとして、デプロイパターン、評価ゲート、可観測性、コスト管理、エンタープライズ向けの安全対策を学びました。レッスン17と18では、ローカルエージェントとエージェントセキュリティを引き続き学びます。これらの実践を1つのエージェントで統合し、本番環境への道のりを別途、最初から最後まで学ぶには、次をご覧ください。

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** このコースは、1つの例を使って順に学べるように構成されています。例として扱うのは、 <strong>開発者オンボーディングエージェント</strong>. です。このエージェントをライフサイクル全体にわたって扱います。

- **設計し、**, 次に **構築する段階では、** Microsoft Agent Framework を使用します。
- **Microsoft Foundry で評価します。** このレッスンで扱ったものと同じリリースゲートの考え方です。
- **デプロイし、** ホステッドエージェントとして本番環境に備えます。ガバナンス、メモリ、MCP を利用したツールボックス、A2A を含みます。

このコースでは、本番運用に関するここでの懸念事項を、1つのエージェントのライフサイクル全体を通じて結び付けます。

## 前のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

## 次のレッスン

[ローカル AI エージェントの作成](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->