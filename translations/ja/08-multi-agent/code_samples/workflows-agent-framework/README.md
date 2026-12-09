# Microsoft Agent Framework Workflow を使用したマルチエージェントアプリケーションの構築

このチュートリアルでは、Microsoft Agent Framework を使用したマルチエージェントアプリケーションの理解と構築について説明します。マルチエージェントシステムの主要な概念を確認し、フレームワークの Workflow コンポーネントのアーキテクチャを掘り下げ、さまざまなワークフローパターンについて、Python と .NET の両方で実践的な例を見ていきます。

### 条件付きワークフローの Microsoft Foundry 前提条件

Lesson 8 の条件付きワークフローには、Responses API、構造化出力、サンプルに組み込まれたツールをサポートするデプロイを含む Foundry プロジェクトが必要です。また、プロジェクトに接続された有料の **Grounding with Bing Search** リソースも必要です。サインイン済みの ID には、プロジェクトの **Foundry User** ロールと、Bing 接続を使用する権限が必要です。接続を作成または変更するには、**Foundry Project Manager** ロールを持つプロジェクト管理者に依頼してください。Azure へのサインインと接続の設定については、[コースのセットアップ](../../../00-course-setup/README.md)に従ってください。

## 1\. マルチエージェントシステムを理解する

AI エージェントは、標準的な大規模言語モデル (LLM) の機能を超えるシステムです。環境を認識し、意思決定を行い、特定の目標を達成するためのアクションを実行できます。マルチエージェントシステムでは、複数のエージェントが連携して、単独では対処が困難または不可能な問題を解決します。

### 一般的なアプリケーションシナリオ

  * <strong>複雑な問題解決</strong>: 大規模なタスク (例: 全社イベントの計画) を、専門のエージェント (例: 予算エージェント、ロジスティクスエージェント、マーケティングエージェント) が処理する小さなサブタスクに分割します。
  * <strong>バーチャルアシスタント</strong>: 主となるアシスタントエージェントが、スケジュール調整、調査、予約などのタスクを他の専門エージェントに委任します。
  * <strong>コンテンツ作成の自動化</strong>: あるエージェントがコンテンツの下書きを作成し、別のエージェントが正確性やトーンを確認し、3つ目のエージェントが公開するワークフローです。

### マルチエージェントのパターン

マルチエージェントシステムは、エージェント間のやり取りの方法を決定する、いくつかのパターンで構成できます。

  * <strong>順次</strong>: エージェントは、組み立てラインのように、事前に定められた順序で動作します。あるエージェントの出力が、次のエージェントの入力になります。
  * <strong>並行</strong>: エージェントはタスクの異なる部分を並行して処理し、最後に結果を集約します。
  * <strong>条件付き</strong>: if-then-else 文と同様に、エージェントの出力に基づいてワークフローが異なる経路をたどります。

## 2\. Microsoft Agent Framework Workflow のアーキテクチャ

Agent Framework のワークフローシステムは、複数のエージェント間の複雑なやり取りを管理するために設計された、高度なオーケストレーションエンジンです。これは、[Pregel スタイルの実行モデル](https://kowshik.github.io/JPregel/pregel_paper.pdf)を使用するグラフベースのアーキテクチャ上に構築されており、「スーパーステップ」と呼ばれる同期されたステップで処理が行われます。

### 主要コンポーネント

アーキテクチャは、次の3つの主要部分で構成されています。

1.  <strong>エグゼキューター</strong>: 基本となる処理単位です。ここでの例では、`Agent` はエグゼキューターの一種です。各エグゼキューターは複数のメッセージハンドラーを持つことができ、受信したメッセージの種類に基づいて自動的に呼び出されます。
2.  <strong>エッジ</strong>: エグゼキューター間でメッセージがたどる経路を定義します。エッジには条件を設定でき、ワークフローグラフ内で情報を動的にルーティングできます。
3.  <strong>ワークフロー</strong>: このコンポーネントがプロセス全体をオーケストレーションし、エグゼキューター、エッジ、実行全体の流れを管理します。メッセージが正しい順序で処理されるようにし、可観測性のためにイベントをストリーム配信します。

*ワークフローシステムの主要コンポーネントを示す図。*

この構造により、順次チェーン、並列処理のためのファンアウト/ファンイン、条件付きフローのための switch-case ロジックなどの基本的なパターンを使用して、堅牢でスケーラブルなアプリケーションを構築できます。

## 3\. 実践例とコード分析

それでは、フレームワークを使用してさまざまなワークフローパターンを実装する方法を見ていきましょう。各例について、Python と .NET の両方のコードを確認します。

### ケース 1: 基本的な順次ワークフロー

これは最も単純なパターンで、あるエージェントの出力が別のエージェントに直接渡されます。ここでは、ホテルの `FrontDesk` エージェントが旅行のおすすめを作成し、`Concierge` エージェントがそれを確認するシナリオを扱います。

*基本的な FrontDesk -\> Concierge ワークフローの図。*

#### シナリオの背景

旅行者がパリでおすすめの場所を尋ねます。

1.  簡潔さを重視する `FrontDesk` エージェントは、ルーヴル美術館を訪れることを提案します。
2.  本物の体験を優先する `Concierge` エージェントはこの提案を受け取ります。おすすめを確認し、より地元らしく、観光客向けではない代替案を提案してフィードバックします。

#### Python 実装の分析

Python の例では、まずそれぞれに固有の指示を設定して、2つのエージェントを定義し、作成します。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

次に、`WorkflowBuilder` を使用してグラフを構築します。`front_desk_agent` を開始点に設定し、その出力を `reviewer_agent` に接続するエッジを作成します。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

最後に、最初のユーザープロンプトを使ってワークフローを実行します。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) 実装の分析

.NET の実装も非常によく似たロジックに従います。まず、エージェントの名前と指示を定数として定義します。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET のエージェントは、Microsoft Foundry プロジェクトのモデルベースの Responses クライアントを共有します。`WorkflowBuilder` はフロントデスクのおすすめをレビュー担当者にルーティングします。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

次に、ユーザーのメッセージを使ってワークフローを実行し、結果をストリーム配信します。

### ケース 2: 複数ステップの順次ワークフロー

このパターンは基本的な順次処理を拡張し、より多くのエージェントを含みます。複数段階の改良や変換が必要なプロセスに最適です。

#### シナリオの背景

ユーザーがリビングルームの画像を提示し、家具の見積もりを依頼します。

1.  <strong>営業エージェント</strong>: 画像内の家具を特定し、リストを作成します。
2.  <strong>価格エージェント</strong>: アイテムのリストを受け取り、予算重視、中価格帯、プレミアムの選択肢を含む詳細な価格の内訳を提示します。
3.  <strong>見積もりエージェント</strong>: 価格が付いたリストを受け取り、正式な見積書として Markdown 形式に整えます。

*Sales -\> Price -\> Quote ワークフローの図。*

#### Python 実装の分析

それぞれに専門的な役割を持つ3つのエージェントを定義します。`add_edge` を使用してワークフローを構築し、`sales_agent` -\> `price_agent` -\> `quote_agent` というチェーンを作成します。

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

入力はテキストと画像 URI の両方を含む `ChatMessage` です。フレームワークは、最終的な見積書が生成されるまで、各エージェントの出力を順番に次のエージェントへ渡します。

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) 実装の分析

.NET の例は Python 版と同じ構成です。3つのエージェント (`salesAgent`、`priceAgent`、`quoteAgent`) を作成します。`WorkflowBuilder` がそれらを順次接続します。

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ユーザーのメッセージは、画像データ (バイト列として) とテキストプロンプトの両方を含むように構築します。`InProcessExecution.RunStreamingAsync` メソッドでワークフローを開始し、ストリームから最終出力を取得します。

### ケース 3: 並行ワークフロー

このパターンは、時間を短縮するためにタスクを同時に実行できる場合に使用します。複数のエージェントへの「ファンアウト」と、結果を集約する「ファンイン」で構成されます。

#### シナリオの背景

ユーザーがシアトル旅行の計画を依頼します。

1.  **ディスパッチャー (ファンアウト)**: ユーザーのリクエストを2つのエージェントに同時に送信します。
2.  <strong>リサーチエージェント</strong>: 12月のシアトル旅行に向けて、観光スポット、天候、重要な考慮事項を調査します。
3.  <strong>計画エージェント</strong>: 独自に、日ごとの詳細な旅行日程を作成します。
4.  **アグリゲーター (ファンイン)**: リサーチ担当と計画担当の両方の出力を収集し、最終結果としてまとめて提示します。

*リサーチ担当と計画担当による並行ワークフローの図。*

#### Python 実装の分析

このノートブックでは、`InputDispatcher` エグゼキューターを使用して、同じリクエストを両方のエージェントに送信します。次に、`WorkflowBuilder` がそのメッセージをファンアウトし、両方のエージェントを出力エグゼキューターとして指定します。

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

両方のエージェントは、元のリクエストをそれぞれ独立して受け取ります。計画エージェントはそのリクエストから日程を作成しますが、このグラフではリサーチエージェントの応答を利用できません。ワークフローの出力イベントをストリーム配信し、各回答に対応する `event.executor_id` を付けてください。完了順序は変わることがあるため、応答の位置に基づいて意味を判断しないでください。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

計画エージェントがリサーチエージェントの調査結果を利用する必要がある場合は、ファンアウトではなく順次エッジを使用します。

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

順次グラフでは、計画エージェントの実行前に、リサーチエージェントの出力が計画エージェントに渡されます。このパターンについては、[順次ワークフローの例](#case-2-multi-step-sequential-workflow)を参照してください。

#### .NET (C\#) 実装の分析

.NET では、このパターンをより明示的に定義する必要があります。ファンアウトとファンインのロジックを処理するカスタムエグゼキューター (`ConcurrentStartExecutor` と `ConcurrentAggregationExecutor`) を作成します。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

次に、`WorkflowBuilder` は `AddFanOutEdge` と `AddFanInBarrierEdge` を使用して、これらのカスタムエグゼキューターとエージェントでグラフを構築します。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ケース 4: 条件付きワークフロー

条件付きワークフローでは分岐ロジックを導入し、中間結果に基づいてシステムが異なる経路をたどれるようにします。

#### シナリオの背景

このワークフローは、技術チュートリアルの作成と公開を自動化します。

1.  <strong>エバンジェリストエージェント</strong>: 与えられたアウトラインと URL に基づいて、チュートリアルの下書きを作成します。
2.  <strong>コンテンツレビュアーエージェント</strong>: 下書きをレビューし、単語数が200語を超えているかどうかを確認します。
3.  <strong>条件分岐</strong>:
      * **承認された場合 (`Yes`)**: ワークフローは `Publisher-Agent` に進みます。
      * **却下された場合 (`No`)**: ワークフローは停止し、却下理由を出力します。
4.  <strong>公開エージェント</strong>: 下書きが承認された場合、このエージェントはコンテンツを Markdown ファイルに保存します。

#### Python 実装の分析

この例では、条件付きロジックを実装するために、`select_targets` というカスタム関数を使用します。この関数を `add_multi_selection_edge_group` に渡し、レビュー担当者の出力にある `review_result` フィールドに基づいてワークフローを振り分けます。

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

`to_reviewer_result` のようなカスタムエグゼキューターを使用して、エージェントの JSON 出力を解析し、選択関数で調べられる型付きオブジェクトに変換します。

#### .NET (C\#) 実装の分析

.NET では、下書き作成エージェントがプロジェクトの Grounding with Bing Search 接続を使用します。レビュー担当者の構造化応答は `ReviewResult` となり、型付きエッジ条件によって Code Interpreter の公開エージェントまたは修正通知のどちらかが選択されます。

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

`Yes` のみが `publishExecutor` に到達します。`No` は却下理由と下書きを修正のために返します。レビューエグゼキューターは、それ以外の値をすべて拒否します。

## 結論

Microsoft Agent Framework Workflow は、複雑なマルチエージェントシステムをオーケストレーションするための、堅牢で柔軟な基盤を提供します。グラフベースのアーキテクチャと主要コンポーネントを活用することで、開発者は Python と .NET の両方で高度なワークフローを設計、実装できます。アプリケーションで必要となるのが単純な順次処理、並列実行、動的な条件付きロジックのいずれであっても、このフレームワークは、強力でスケーラブルかつ型安全な AI ソリューションを構築するためのツールを提供します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->