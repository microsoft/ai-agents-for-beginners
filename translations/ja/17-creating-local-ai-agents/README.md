# Microsoft Foundry LocalとQwenを使ったローカルAIエージェントの作成

![ローカルAIエージェントの作成](../../../translated_images/ja/lesson-17-thumbnail.f86434c595a408fc.webp)

前のレッスンではエージェントを <em>クラウドへ拡張しました</em> 。今回はエージェントを <em>ローカルへ戻し</em> 単一のマシン上で実行します。このレッスンを終えると、推論し、ツールを呼び出し、ファイルを読み込み、ドキュメントを検索する、実用的なエンジニアリングアシスタントが完成します。しかも、 **クラウドでの推論呼び出しは一切ありません.**

なぜそれが必要なのでしょうか。実際のエンジニアリング業務でよく挙がる理由は3つあります。

- **プライバシー.** コードやドキュメントがマシンの外に出ることはありません。プロンプトも、コード片も、顧客データもネットワーク境界を越えません。
- **コスト.** ローカル推論にはトークンごとの料金がかかりません。電気代だけで一日中試行錯誤できます。
- **オフライン.** 飛行機の中でも、セキュリティが確保された施設でも、障害発生中でも、エージェントは動作します。

ただし、最先端のクラウドモデルを **小規模言語モデル (SLM)** に置き換え、CPU、GPU、またはNPU上で動かすことになります。このレッスンでは、その制約を無視するのではなく、制約の範囲内で <em>優れた</em> エージェントを構築する方法を学びます。

## はじめに

このレッスンでは、次の内容を扱います。

- **小規模言語モデル (SLM)** とは何か、どのような場面で力を発揮し、どのような場面が苦手なのか。
- **Microsoft Foundry Local** —モデルをデバイス上にダウンロードして提供するランタイム。 **OpenAI互換API**.
- **Qwenの関数呼び出しモデル** —ツール呼び出しを安定して生成するSLM。これにより、ローカル <em>エージェントが</em> (単なるローカルチャットにとどまらず) 実現可能になります。
- **ローカルツール、ローカルRAG、ローカルMCP** —クラウドを使わずにエージェントへ機能を提供します。
- <strong>ハイブリッドパターン</strong> —ローカルで処理する場合とクラウドを利用する場合を見極めます。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- SLMのトレードオフを説明し、ローカルエージェントに適した用途を選ぶ。
- Foundry LocalでQwenモデルをローカルに提供し、OpenAI互換エンドポイント経由で接続する。
- ワークステーション上で完全に動作するツール呼び出しエージェントを構築する。
- ローカルベクトルデータベースを使って、自分のドキュメントを対象としたローカルRAGを追加する (Chroma).
- エージェントをローカルMCPサーバーに接続し、ローカルと/クラウドのハイブリッド設計について考える。

## 前提条件

このレッスンでは、これまでのレッスンを完了し、次の内容に慣れていることを前提とします。

- [ツールの使用](../04-tool-use/README.md) (レッスン4) および [エージェント型RAG](../05-agentic-rag/README.md) (レッスン5).
- [エージェントプロトコル / MCP](../11-agentic-protocols/README.md) (レッスン11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (レッスン14).

また、次のものが必要です。

- 開発用ワークステーション。 **現実的な最低要件は8 GBのRAM**; 16 GB以上あれば快適です。GPUまたはNPUがあると便利ですが、必須ではありません。
- **Microsoft Foundry Local** のインストール (下記のセットアップセクションを参照).
- Python 3.12以降と、リポジトリに含まれるパッケージ [`requirements.txt`](../../../requirements.txt)、および `foundry-local-sdk` (2.x), `openai`、さらに `chromadb` このレッスン用のもの。

## 小規模言語モデル：ローカル作業に適したツール

最先端のクラウドモデルは数千億のパラメーターを持ち、データセンターを背景に動作します。一方、SLMは数十億のパラメーターを持ち、ノートPCのRAMに収まる必要があります。この違いを踏まえて、明確な期待値を設定しましょう。

**SLMが得意なのは:**

- 分類、抽出、既知のドキュメントの要約など、構造化された範囲の限られたタスク。
- <strong>ツール呼び出し</strong> —どの関数をどの引数で呼び出すかを判断すること。
- 自分のデータを使った、高速で低コストかつプライベートな反復作業。

**SLMが苦手なのは:**

- 自由度の高い、長いコンテキストにわたる多段階推論。
- 幅広い世界知識 (学習した情報が少なく、忘れることも多い).

したがって、ローカルエージェントで成果を上げる戦略は次のとおりです。 **SLMにオーケストレーションを任せ、重い処理はツールに任せる.** モデルが <em>把握する</em> 必要があるのはコードベースそのものではなく、いつ `read_file` や `search_docs`を呼び出すべきかです。これはSLMの強みをそのまま活かせます。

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

**Microsoft Foundry Local** は、モデルをすべてマシン上にダウンロードし、管理して提供する軽量ランタイムです。私たちにとって最も重要な機能は、 **OpenAI互換のHTTPエンドポイント** を公開することです。つまり、OpenAI SDKとMicrosoft Agent FrameworkのOpenAIクライアントは、 `base_url`を変更するだけで利用できます。エージェント構築について学んだことはすべてそのまま活用でき、変わるのはエンドポイントがクラウドから移る `localhost`.

また、Foundry Localはハードウェアに最適なモデルビルド（CPUビルド、CUDA/GPUビルド、またはNPUビルド）を自動的に選ぶため、マシンごとに手動で最適化する必要はありません。

### セットアップ

Foundry Localをインストールします (OSに応じた [ドキュメント](https://learn.microsoft.com/azure/foundry-local/get-started) を参照してください)。その後、動作を確認します。

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

サービスが起動すると、ローカルのOpenAI互換エンドポイントが利用できるようになります (通常は `http://localhost:PORT/v1`)。ノートブックは `foundry-local-sdk` を使ってモデルをダウンロードして読み込み、エンドポイント自体も起動します。また、SDKからURLを取得するため、ポート番号をハードコードする必要はありません。

## Qwenの関数呼び出し：重要な理由

ツールを呼び出せて初めて、エージェントと言えます。多くのSLMはチャットができても、信頼性の低い、不正な形式のツール呼び出しを生成します。 **Qwen** モデルは関数呼び出し向けに学習されており、適切な形式のツール呼び出し構造を安定して出力します。これこそが、ローカルチャットモデルをローカル <em>エージェント</em>.

に変えるものです。処理の流れは、すでに学んだ標準的なツール呼び出しループと同じで、デバイス上で動作するだけです。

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

## ローカルRAG

ドキュメント検索は、ローカルエージェントが真価を発揮する場面です。SLMがフレームワークのドキュメントを記憶していることに期待するのではなく、ドキュメントを <strong>ローカルベクトルデータベース</strong> に埋め込み、必要に応じてエージェントに関連するチャンクを取得させます。

ここでは **Chroma**, を使います。これはサーバー管理不要で、プロセス内で動作する埋め込み型ベクトルストアです。パイプラインはすべてローカルで完結します。ローカル埋め込みモデル → ローカルベクトル → ローカル検索 → ローカルSLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

これはレッスン5で扱ったエージェント型RAGパターンと同じで、すべてのコンポーネントがマシン上で動作する点だけが異なります。

## ローカルMCPサーバー

[MCP](../11-agentic-protocols/README.md) はトランスポートであり、クラウドサービスではありません。MCPサーバーはローカルプロセスとして実行でき、 `stdio`標準プロトコル経由でエージェントにツールを公開します。これにより、ファイルシステムへのアクセス、git操作、データベースクエリなど、増え続けるMCPサーバーのエコシステムを完全にオフラインで再利用できます。

セキュリティの考え方はクラウドとは異なりますが、セキュリティ対策が不要になるわけではありません。ローカルMCPサーバーもユーザーの権限で実行されるため、アクセスできる範囲を制限しましょう (ホームフォルダー全体ではなく、プロジェクトディレクトリに限定します) また、その出力は検証対象の入力として扱います。

## クラウドとローカルのハイブリッドパターン

ローカル優先は、ローカル限定という意味ではありません。成熟したシステムでは、機密性や難易度に応じて処理先を切り替えます。

| 状況 | 実行場所 |
| --- | --- |
| 機密性の高いコード / データ、またはオフライン | **ローカルSLM** |
| 単純で範囲の限られたタスク | **ローカルSLM** (低コスト、高速) |
| 機密性のないデータに対する難しい多段階推論 | <strong>クラウドモデル</strong> |
| 障害発生中のすべての処理 | **ローカルSLM** (段階的な機能低下) |

これは、レッスン16で扱った <strong>モデルルーティング</strong> の考え方と同じですが、「モデル」の1つが自分のマシンになります。堅牢な設計では、クラウドが利用できない場合にローカルへ切り替え、エージェントが完全に停止するのではなく、品質を下げながら動作を続けます。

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

## ハンズオン演習：ローカルエンジニアリングアシスタント

を開き、 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 手順に沿って進めてください。ワークステーション上で完全に動作する <strong>ローカルエンジニアリングアシスタント</strong> を構築します。次の機能を備えています。

1. <strong>ツールの呼び出し</strong> —Foundry Local経由でQwenの関数呼び出しを利用します。
2. <strong>ローカルファイル操作</strong> —プロジェクトディレクトリ内のファイルを一覧表示して読み込みます。
3. <strong>コードの分析</strong> —ソースファイルの基本的な指標を報告します。
4. <strong>ドキュメントの検索</strong> —Chromaを使ってドキュメントフォルダーを対象とするローカルRAGを実行します。
5. **MCPの使用** —ローカルMCPサーバーに接続します (設定されていない場合は、安全にスキップします).

いずれの時点でもクラウド推論は使用しません。

### 手順

アシスタントはOpenAI互換エンドポイント経由でFoundry Localに接続するため、エージェントのコードはクラウドを扱ったレッスンとほぼ同じです。変更されるのはクライアントだけです。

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

ツールは、プロジェクトディレクトリ内に範囲を限定した通常のPython関数です。

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

サンドボックスのチェックに注目してください。ローカル環境でも、任意のパスを読み込むツールはリスクになります。ノートブックでは、すべてのツールの範囲を単一のプロジェクトルートに限定しています。

## 理解度チェック

課題に進む前に、理解度を確認しましょう。

**1. エージェントをクラウドではなくローカルで実行する具体的な理由を2つ挙げてください.**

<details>
<summary>解答</summary>

次のうちいずれか2つ： <strong>プライバシー</strong> (コードとデータがマシンの外に出ない), <strong>コスト</strong> (トークンごとの推論料金がかからない)および <strong>オフライン機能</strong> (ネットワークがなくても動作する。飛行機の中、セキュリティが確保された施設、障害発生中などで利用可能)。規制上の/コンプライアンス要件により、デバイス外へのデータ送信が禁止されることも、プライバシーを重視する一般的な理由です。
</details>

**2. ローカルエージェントでは、SLMとツールの役割をどのように分担するのが推奨されますか。また、その理由は何ですか?**

<details>
<summary>解答</summary>

SLMには <strong>オーケストレーションを任せ</strong> (どのツールをどの引数で呼び出すかを判断させ) 、 <strong>重い処理はツールに任せます</strong> (ファイルの読み込み、ドキュメントの取得、結果の計算など)。SLMはツール選択など範囲の限られた判断を得意としますが、幅広い知識や長い多段階推論は苦手です。そのため、ツールを活用することでSLMの強みを生かせます。
</details>

**3. Foundry Localを使ってクラウドエージェントのコードを再利用できるのはなぜですか?**

<details>
<summary>解答</summary>

Foundry Localは **OpenAI互換のHTTPエンドポイント**. を公開します。OpenAI SDKとAgent FrameworkのOpenAIクライアントは、 `base_url` (エンドポイントを変更し、ローカル用のダミーAPIキーを使うだけで)利用できます。エージェントコードのその他の部分はそのままです。
</details>

**4. なぜ任意のSLMではなく、Qwenの関数呼び出しモデルを使うのですか?**

<details>
<summary>解答</summary>

エージェントには、信頼性の高い、適切な形式の <strong>ツール呼び出し</strong>. が必要だからです。多くのSLMはチャットができても、不正な形式や一貫性のないツール呼び出し構造を出力します。Qwenモデルは関数呼び出し向けに学習され、一貫したツール呼び出しを生成するため、ローカルチャットモデルを実用的なローカルエージェントにできます。
</details>

**5. ローカルRAGパイプラインでは、どのコンポーネントがマシン上で動作しますか?**

<details>
<summary>解答</summary>

すべてです。埋め込みモデル、ベクトルデータベース (ディスク上のChroma)、検索処理、SLMが該当します。ドキュメントはローカルで埋め込み、ローカルに保存し、ローカルで取得して、ローカルモデルで推論します。クラウドに触れるコンポーネントはありません。
</details>

**6. ローカルMCPサーバーはマシン上で動作します。それだけで安全だと言えますか。それでも必要な注意事項は何ですか?**

<details>
<summary>解答</summary>

いいえ。ローカルMCPサーバーはユーザーの権限で動作するため、あなたがアクセスできるものには何でもアクセスできます。必要な範囲に限定してください (たとえば、ホームフォルダー全体ではなく、単一のプロジェクトディレクトリに限定します) また、その出力は実行前に検証する入力として扱います。
</details>

**7. ローカルモデルを含む、妥当なハイブリッドルーティングルールを説明してください.**

<details>
<summary>解答</summary>

機密性の高いリクエストやオフラインのリクエストはローカルSLMにルーティングします。単純で範囲の限られたタスクは速度とコストを考慮してローカルSLMにルーティングし、機密性のないデータに対する難しい多段階推論はクラウドモデルにルーティングします。クラウドが利用できない場合はローカルSLMにフォールバックし、エージェントが停止するのではなく、段階的に機能を低下させます。これは (レッスン16) で扱ったモデルルーティングに、ローカルマシンをモデルの1つとして加えたものです。
</details>

**8. このレッスンのローカルエージェントを実行する際の、現実的なRAMの最低容量はいくつですか。また、RAMが多いと何が得られますか?**

<details>
<summary>解答</summary>

およそ **8 GB** が現実的な最低要件で、16 GB以上あれば快適です。RAMが多いと、より大きく高性能なモデルを実行し、より多くのコンテキストをメモリに保持できます。GPUまたはNPUがあると推論は高速になりますが、必須ではありません。アクセラレーターがない場合、Foundry LocalはCPUビルドを選択します。
</details>

## 課題

ローカルエンジニアリングアシスタントを拡張し、 <strong>ローカルドキュメントレビュアー</strong> として、任意の小規模プロジェクトを対象にしてください (希望する場合は、このリポジトリのレッスンフォルダーを使ってもかまいません).

提出物には、次の内容を含めてください。

1. **実際のドキュメント/コードフォルダー** をChromaにインデックス化する (ファイルを5つ以上).
2. **次の `find_todos` ツールを追加する** プロジェクト内の `TODO`/`FIXME` コメントを検索し、ファイル名と行番号とともに返す。サンドボックスのチェックは次と同じものを使用する： `read_file`.
3. **エージェントに3つの質問をする** ツールを組み合わせる必要がある質問にします。純粋なRAGの質問、特定のファイルを読む必要がある質問、TODOを見つける必要がある質問をそれぞれ1つずつ用意します。
4. <strong>測定する</strong>: 3つの回答にかかった時間をそれぞれ計測し、Markdownセルに記録します。意図するワークフローにとって遅延が許容範囲かどうかコメントします。

次に、 **このレビュアーについて、何をクラウドに移し、何をローカルに残すか** 、その理由を短い段落にまとめます。評価対象は、ローカルコンポーネントが正しく連携しているか、ハイブリッド構成についての判断が妥当かであり、モデルの品質ではありません。

## まとめ

このレッスンでは、完全に自分のマシン上で動作するエージェントを構築しました。

- **SLM** は、対応範囲の広さを犠牲にする代わりに、プライバシー、コスト、オフライン動作の面でメリットがあり、すべての知識を自ら持つのではなく、 <strong>ツールをオーケストレーションする</strong> ときに真価を発揮します。
- **Foundry Local** はデバイス上でモデルを提供する **OpenAI互換エンドポイントを備えており**, クラウド用のエージェントコードを1行変更するだけで移行できます。
- **Qwenの関数呼び出しモデル** により、信頼性の高いローカルでのツール呼び出し、ひいてはローカル <em>エージェント</em> が実現します。
- **ローカルRAG** (Chroma) と **ローカルMCP** により、マシンの外に出ることなくエージェントに機能を提供できます。
- <strong>ハイブリッドパターン</strong> では、機密性と難易度に応じて処理先を振り分け、ローカルを円滑なフォールバック先として利用できます。

これでデプロイに関する一連の学習は完了です。レッスン16ではエージェントをMicrosoft Foundryへスケールアップし、このレッスンでは単一のワークステーションへスケールダウンしました。次のレッスンでは、デプロイしたエージェントのセキュリティを維持する方法を学びます。

## 追加リソース

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Localのドキュメント</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryのドキュメント</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwenの関数呼び出しに関するドキュメント</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chromaベクトルデータベース</a>

## 前のレッスン

[スケーラブルなエージェントのデプロイ](../16-deploying-scalable-agents/README.md)

## 次のレッスン

[AIエージェントのセキュリティ確保](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->