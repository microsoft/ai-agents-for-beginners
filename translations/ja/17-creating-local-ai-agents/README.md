# Microsoft Foundry Local と Qwen を使用したローカル AI エージェントの作成

![ローカル AI エージェントの作成](../../../translated_images/ja/lesson-17-thumbnail.f86434c595a408fc.webp)

前のレッスンでは、エージェントをクラウドへ <em>拡張</em> しました。このレッスンでは、エージェントを1台のマシン上へ <em>移します</em>。最後には、推論を行い、ツールを呼び出し、ファイルを読み込み、ドキュメントを検索する、実用的なエンジニアリングアシスタントが完成します — **クラウドでの推論呼び出しは一切ありません。**

なぜそうしたいのでしょうか？実際のエンジニアリング作業で常に挙がる理由が3つあります。

- **プライバシー。** コードやドキュメントがマシンから外部に出ることはありません。プロンプトも、スニペットも、顧客データもネットワーク境界を越えません。
- **コスト。** ローカル推論にはトークンごとの料金がありません。電気代だけで一日中試行錯誤できます。
- **オフライン。** 飛行機の中でも、セキュリティ保護された施設でも、障害発生中でも、エージェントは動作し続けます。

注意点は、フロンティアクラウドモデルを、CPU、GPU、または NPU 上で動作する **小規模言語モデル (SLM)** に置き換えることです。このレッスンでは、その制約が存在しないかのように装うのではなく、制約の範囲内で <em>優れた</em> エージェントを構築する方法を扱います。

## はじめに

このレッスンでは、次の内容を扱います。

- **小規模言語モデル (SLM)** — その概要、得意なこと、不得意なこと。
- **Microsoft Foundry Local** — **OpenAI 互換 API** を通じて、デバイス上でモデルをダウンロードして提供するランタイム。
- **Qwen の関数呼び出しモデル** — ツール呼び出しを確実に生成する SLM。これにより、ローカルの <em>エージェント</em>（ローカルチャットだけではない）が可能になります。
- **ローカルツール、ローカル RAG、ローカル MCP** — クラウドを使わずにエージェントに機能を与える方法。
- <strong>ハイブリッドパターン</strong> — ローカルで処理するものと、クラウドを利用するものの判断方法。

## 学習目標

このレッスンを完了すると、次のことができるようになります。

- SLM のトレードオフを説明し、適切なローカルエージェントのユースケースを選択する。
- Foundry Local で Qwen モデルをローカルに提供し、OpenAI 互換エンドポイントを介して接続する。
- ワークステーション上で完全に動作するツール呼び出しエージェントを構築する。
- ローカルベクトルデータベース (Chroma) を使用して、自分のドキュメントを対象としたローカル RAG を追加する。
- エージェントをローカル MCP サーバーに接続し、ローカルとクラウドを組み合わせた設計について考察する。

## 前提条件

このレッスンでは、これまでのレッスンを完了し、以下に慣れていることを前提とします。

- [ツールの使用](../04-tool-use/README.md)（レッスン 4）と[エージェント型 RAG](../05-agentic-rag/README.md)（レッスン 5）。
- [エージェントプロトコル / MCP](../11-agentic-protocols/README.md)（レッスン 11）。
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)（レッスン 14）。

また、以下も必要です。

- 開発用ワークステーション。<strong>8 GB の RAM が現実的な最小要件</strong>です。16 GB 以上あれば快適です。GPU または NPU があると便利ですが、必須ではありません。
- **Microsoft Foundry Local** がインストールされていること（以下のセットアップのセクションを参照）。
- Python 3.12 以降、およびリポジトリの [`requirements.txt`](../../../requirements.txt) にあるパッケージに加えて、このレッスン用の `foundry-local-sdk` (2.x)、`openai`、`chromadb`。

## 小規模言語モデル：ローカル作業に適したツール

フロンティアクラウドモデルには数千億個のパラメーターがあり、その背後にはデータセンターがあります。SLM のパラメーターは数十億個で、ノート PC の RAM に収める必要があります。この違いを踏まえて、期待値を明確に設定できます。

**SLM が得意なこと：**

- 構造化された範囲の限られたタスク — 分類、抽出、既知のドキュメントの要約。
- <strong>ツール呼び出し</strong> — 呼び出す関数と、その引数の決定。
- 自分のデータを使った、迅速で低コストかつプライベートな反復作業。

**SLM が不得意なこと：**

- 大規模なコンテキスト全体にわたる、自由形式の多段階推論。
- 幅広い世界知識（学習した内容が少なく、忘れることも多い）。

したがって、ローカルエージェントで成功する戦略は、**SLM にオーケストレーションを任せ、重労働はツールに任せることです。** モデルはコードベースについて <em>知っている</em> 必要はありません — `read_file` と `search_docs` をいつ呼び出すべきかを知っていればよいのです。これは SLM の強みを直接生かす方法です。

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** は、マシン上でモデルをダウンロード、管理、提供する軽量ランタイムです。今回、特に重要な機能は、<strong>OpenAI 互換の HTTP エンドポイント</strong>を公開することです — つまり、OpenAI SDK と Microsoft Agent Framework の OpenAI クライアントは、`base_url` を変更するだけで利用できます。エージェント構築について学んだことはすべてそのまま応用できます。変わるのはエンドポイントがクラウドから `localhost` に移ることだけです。

Foundry Local は、CPU ビルド、CUDA/GPU ビルド、NPU ビルドのいずれかを、ハードウェアに応じて自動的に選択するため、マシンごとに手作業で最適化する必要もありません。

### セットアップ

Foundry Local をインストールし（お使いの OS に応じた[ドキュメント](https://learn.microsoft.com/azure/foundry-local/get-started)を参照）、次の手順で動作を確認します。

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

サービスが起動すると、ローカルの OpenAI 互換エンドポイントが利用できます（通常は `http://localhost:PORT/v1`）。ノートブックは `foundry-local-sdk` を使用してモデルをダウンロードして読み込み、エンドポイント自体を起動してから、SDK から URL を読み取るため、ポートをハードコードする必要はありません。

## Qwen の関数呼び出し：重要な理由

エージェントがツールを呼び出せて初めて、それはエージェントと言えます。多くの SLM はチャットできますが、信頼性の低い、不正な形式のツール呼び出しを生成します。**Qwen** モデルは関数呼び出し向けにトレーニングされており、適切な形式のツール呼び出し構造を一貫して出力します — これこそが、ローカルチャットモデルをローカル <em>エージェント</em> に変えるものです。

流れは、すでに知っている標準的なツール呼び出しループと同じで、デバイス上で実行されるだけです。

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## ローカル RAG

ドキュメント検索は、ローカルエージェントが真価を発揮する場面です。SLM がフレームワークのドキュメントを記憶していることを期待するのではなく、それらのドキュメントを<strong>ローカルベクトルデータベース</strong>に埋め込み、必要に応じてエージェントが関連チャンクを検索できるようにします。

**Chroma** を使用します。これはサーバー管理が不要で、プロセス内で実行される組み込み型ベクトルストアです。パイプラインは完全にローカルです：ローカル埋め込みモデル → ローカルベクトル → ローカル検索 → ローカル SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

これはレッスン 5 のエージェント型 RAG パターンと同じです — 唯一の違いは、すべてのコンポーネントがマシン上で実行されることです。

## ローカル MCP サーバー

[MCP](../11-agentic-protocols/README.md) はトランスポートであり、クラウドサービスではありません。MCP サーバーは `stdio` 上でローカルプロセスとして実行され、標準プロトコルを介してエージェントにツールを公開できます。これにより、ファイルシステムへのアクセス、git 操作、データベースクエリなど、拡大し続ける MCP サーバーのエコシステムを、完全にオフラインで再利用できます。

セキュリティ上の考え方はクラウドとは異なりますが、考慮が不要になるわけではありません。ローカル MCP サーバーもユーザーの権限で動作するため、アクセス範囲を限定し（ホームフォルダー全体ではなく、プロジェクトディレクトリにするなど）、その出力は検証が必要な入力として扱います。

## クラウドとローカルを組み合わせたハイブリッドパターン

ローカル優先は、ローカル限定を意味しません。成熟したシステムは、機密性と難易度に応じて処理先を振り分けます。

| 状況 | 実行場所 |
| --- | --- |
| 機密性の高いコード／データ、またはオフライン | **ローカル SLM** |
| 単純で範囲の限られたタスク | **ローカル SLM**（低コスト、高速） |
| 機密性のないデータに対する難しい多段階推論 | <strong>クラウドモデル</strong> |
| 障害発生中のすべての処理 | **ローカル SLM**（段階的な縮退） |

これはレッスン 16 の <strong>モデルルーティング</strong>の考え方に似ています — ただし、今では「モデル」の1つが自分のマシンです。堅牢な設計では、クラウドが利用できないときにローカルにフォールバックするため、エージェントは完全に失敗するのではなく、品質を落として動作を続けます。

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## ハンズオンラボ：ローカルエンジニアリングアシスタント

[`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) を開いて、手順に沿って進めてください。ワークステーション上で完全に動作し、次のことができる<strong>ローカルエンジニアリングアシスタント</strong>を構築します。

1. <strong>ツールを呼び出す</strong> — Foundry Local を介した Qwen の関数呼び出しを使用します。
2. <strong>ローカルのファイル操作を実行する</strong> — プロジェクトディレクトリ内のファイルを一覧表示して読み込みます。
3. <strong>コードを分析する</strong> — ソースファイルの基本的なメトリクスを報告します。
4. <strong>ドキュメントを検索する</strong> — Chroma を使用してドキュメントフォルダーを対象としたローカル RAG を実行します。
5. **MCP を使用する** — ローカル MCP サーバーに接続します（構成されていない場合は安全にスキップします）。

すべての処理を通じて、クラウド推論は一切使用しません。

### 手順

アシスタントは OpenAI 互換エンドポイントを介して Foundry Local に接続するため、エージェントコードはクラウドのレッスンとほぼ同じです — 変更するのはクライアントだけです。

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

ツールは、プロジェクトディレクトリを対象範囲とする通常の Python 関数です。

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

サンドボックスのチェックに注目してください — ローカルであっても、任意のパスを読み込むツールは危険です。ノートブックでは、すべてのツールの対象範囲を単一のプロジェクトルートに限定しています。

## 理解度チェック

課題に進む前に、理解度を確認しましょう。

**1. エージェントをクラウドではなくローカルで実行する具体的な理由を2つ挙げてください。**

<details>
<summary>回答</summary>

次のうち2つ：<strong>プライバシー</strong>（コードやデータがマシンから外部に出ない）、<strong>コスト</strong>（トークンごとの推論料金がない）、<strong>オフライン機能</strong>（ネットワークがなくても、飛行機内、セキュリティ保護された施設、障害発生中などに動作する）。デバイス外へのデータ送信を禁じる規制やコンプライアンス上の制約は、プライバシーを重視する一般的な理由です。
</details>

**2. ローカルエージェントでは、SLM とそのツールの間でどのように役割を分担することが推奨されますか？また、その理由は何ですか？**

<details>
<summary>回答</summary>

SLM に<strong>オーケストレーション</strong>（呼び出すツールとその引数の決定）を任せ、<strong>重労働はツールに任せます</strong>（ファイルの読み込み、ドキュメントの検索、結果の計算）。SLM はツール選択のような範囲の限られた判断を得意としますが、幅広い知識や長い多段階推論は不得意です。そのため、ツールを活用することが SLM の強みを生かす方法です。
</details>

**3. Foundry Local を使用すると、クラウドのエージェントコードを再利用できるのはなぜですか？**

<details>
<summary>回答</summary>

Foundry Local は <strong>OpenAI 互換の HTTP エンドポイント</strong>を公開しています。OpenAI SDK と Agent Framework の OpenAI クライアントは、`base_url` のみを変更し（ローカル用のプレースホルダー API キーを使用して）利用できます。それ以外のエージェントコードはすべてそのままです。
</details>

**4. なぜ任意の SLM ではなく、特に Qwen の関数呼び出しモデルを使用するのですか？**

<details>
<summary>回答</summary>

エージェントには、信頼性の高い適切な形式の<strong>ツール呼び出し</strong>を生成する必要があるためです。多くの SLM はチャットできますが、不正な形式または一貫性のないツール呼び出し構造を出力します。Qwen モデルは関数呼び出し向けにトレーニングされており、一貫したツール呼び出しを生成します。これにより、ローカルチャットモデルが実用的なローカルエージェントになります。
</details>

**5. ローカル RAG パイプラインでは、どのコンポーネントがマシン上で動作しますか？**

<details>
<summary>回答</summary>

すべてです。埋め込みモデル、ベクトルデータベース（ディスク上の Chroma）、検索ステップ、SLM が該当します。ドキュメントはローカルで埋め込まれ、ローカルに保存され、ローカルで検索され、ローカルモデルによって推論されます — クラウドに触れるコンポーネントはありません。
</details>

**6. ローカル MCP サーバーがマシン上で動作しています。それだけで自動的に安全と言えますか？それでも必要な対策は何ですか？**

<details>
<summary>回答</summary>

いいえ。ローカル MCP サーバーはユーザーの権限で動作するため、あなたがアクセスできるものには何でもアクセスできます。必要な範囲に限定し（たとえば、ホームフォルダー全体ではなく単一のプロジェクトディレクトリにする）、その出力は実行前に検証する入力として扱います。
</details>

**7. ローカルモデルを含む、適切なハイブリッドルーティングルールを説明してください。**

<details>
<summary>回答</summary>

機密性の高いリクエストやオフラインでのリクエストはローカル SLM に振り分けます。単純で範囲の限られたタスクは、速度とコストを優先してローカル SLM に振り分けます。機密性のないデータに対する難しい多段階推論はクラウドモデルに振り分けます。クラウドが利用できない場合はローカル SLM にフォールバックし、エージェントが完全に失敗するのではなく、段階的に機能を縮退できるようにします。これは、ローカルマシンをモデルの1つとして扱うモデルルーティング（レッスン 16）です。
</details>

**8. このレッスンのローカルエージェントを実行する場合、現実的な最小 RAM 容量はいくらですか？また、RAM が多いと何ができますか？**

<details>
<summary>回答</summary>

**8 GB** 前後が現実的な最小容量です。16 GB 以上あれば快適です。RAM が多いと、より大きく高性能なモデルを実行し、より多くのコンテキストをメモリに保持できます。GPU または NPU があれば推論が高速になりますが、必須ではありません — アクセラレーターが利用できない場合、Foundry Local は CPU ビルドを選択します。
</details>

## 課題

ローカルエンジニアリングアシスタントを拡張し、好きな小規模プロジェクト（必要なら、このリポジトリのレッスンフォルダーのいずれかを使用してください）向けの<strong>ローカルドキュメントレビュアー</strong>を作成してください。

提出物には次の内容を含めてください。

1. Chroma に<strong>実際のドキュメント／コードフォルダーをインデックス化する</strong>（ファイルを少なくとも5つ）。
2. **`find_todos` ツールを追加する**。プロジェクト内の `TODO`/`FIXME` コメントをスキャンし、ファイル名と行番号とともに返すツールです — `read_file` と同じサンドボックスチェックを維持します。
3. **エージェントに3つの質問をする**。ツールを組み合わせる必要がある質問を用意します。純粋なRAGの質問、特定のファイルを読む必要がある質問、TODOを見つける必要がある質問をそれぞれ1つずつです。
4. <strong>計測する</strong>。3つの回答それぞれにかかった時間を計り、Markdownセルに記録します。想定するワークフローに対してレイテンシが許容できるかどうかをコメントします。

次に、このレビュアーについて、<strong>クラウドに移行するものとローカルに残すもの、そしてその理由</strong>を短い段落にまとめます。評価対象は、ローカルコンポーネントが正しく連携されているか、ハイブリッドに関する推論が妥当かどうかです — モデルの品質ではありません。

## まとめ

このレッスンでは、完全に自分のマシン上で動作するエージェントを構築しました。

- <strong>SLM</strong>は、プライバシー、コスト、オフライン動作と引き換えに幅広さを抑えます — そして、すべての知識を自ら担うのではなく、<strong>ツールをオーケストレーションする</strong>ときに真価を発揮します。
- <strong>Foundry Local</strong>は、デバイス上で<strong>OpenAI互換エンドポイント</strong>を介してモデルを提供するため、クラウドエージェントのコードは1行の変更で移行できます。
- <strong>Qwenの関数呼び出しモデル</strong>により、信頼性の高いローカルのツール呼び出し、ひいてはローカルの<em>エージェント</em>が可能になります。
- **ローカルRAG**（Chroma）と<strong>ローカルMCP</strong>によって、マシンの外に出ることなくエージェントに機能を与えられます。
- <strong>ハイブリッドパターン</strong>を使うと、機密性と難易度に応じて処理を振り分けられ、ローカルをスムーズなフォールバックとして利用できます。

これでデプロイの流れは完了です。レッスン16ではエージェントを Microsoft Foundry にスケールアップし、このレッスンでは単一のワークステーションにスケールダウンしました。次のレッスンでは、デプロイ済みエージェントのセキュリティ維持について学びます。

## 追加リソース

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local のドキュメント</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry のドキュメント</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 関数呼び出しのドキュメント</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma ベクトルデータベース</a>

## 前のレッスン

[スケーラブルなエージェントのデプロイ](../16-deploying-scalable-agents/README.md)

## 次のレッスン

[AIエージェントのセキュリティ保護](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->