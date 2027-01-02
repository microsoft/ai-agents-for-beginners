# Microsoft Agent Framework Workflow を使用したマルチエージェント アプリケーションの構築

このチュートリアルでは、Microsoft Agent Framework を使用してマルチエージェント アプリケーションを理解し、構築する方法を説明します。マルチエージェント システムの中核となる概念を確認し、フレームワークの Workflow コンポーネントのアーキテクチャを詳しく見たうえで、さまざまなワークフロー パターンを実装する Python と .NET の実践例を紹介します。

### 条件付きワークフローに必要な Microsoft Foundry の前提条件

レッスン 8 の条件付きワークフローには、Responses API、構造化出力、サンプルに組み込まれたツールをサポートするデプロイを含む Foundry プロジェクトが必要です。また、有料の **Bing Search によるグラウンディング** リソースをプロジェクトに接続する必要があります。サインインする ID には、プロジェクトでの **Foundry ユーザー** ロールと、Bing 接続を使用する権限が必要です。接続を作成または変更するには、 **Foundry プロジェクト マネージャー** ロールを持つプロジェクト管理者に依頼してください。Azure へのサインインと接続の設定については、 [コースのセットアップ](../../../00-course-setup/README.md) を参照してください。

## 1\. マルチエージェント システムを理解する

AI エージェントとは、標準的な大規模言語モデル (LLM)の能力を超えるシステムです。環境を認識し、判断を下し、特定の目標を達成するために行動できます。マルチエージェント システムでは、複数のエージェントが連携して、単一のエージェントでは対処が困難または不可能な問題を解決します。

### 一般的なアプリケーション シナリオ

  * <strong>複雑な問題解決</strong>: 大きなタスクを分割し (（例: 全社イベントの企画）) 専門のエージェントが小さなサブタスクを担当します (（例: 予算担当、ロジスティクス担当、マーケティング担当のエージェント）).
  * **バーチャル アシスタント**: 主要なアシスタント エージェントが、スケジュール調整、調査、予約などのタスクをほかの専門エージェントに委任します。
  * <strong>コンテンツの自動作成</strong>: あるエージェントがコンテンツの草案を作成し、別のエージェントが正確性とトーンを確認し、3つ目のエージェントが公開するワークフローです。

### マルチエージェントのパターン

マルチエージェント システムはいくつかのパターンで構成でき、パターンによってエージェント間の連携方法が決まります。

  * <strong>逐次型</strong>: エージェントが、組み立てラインのようにあらかじめ決められた順序で動作します。あるエージェントの出力が次のエージェントの入力になります。
  * <strong>並行型</strong>: エージェントがタスクの異なる部分を並行して処理し、最後に結果を集約します。
  * <strong>条件分岐型</strong>: エージェントの出力に応じてワークフローが異なる経路をたどります。if-then-else 文に似た仕組みです。

## 2\. Microsoft Agent Framework Workflow のアーキテクチャ

Agent Framework のワークフロー システムは、複数のエージェント間の複雑なやり取りを管理するために設計された、高度なオーケストレーション エンジンです。 [Pregel スタイルの実行モデル](https://kowshik.github.io/JPregel/pregel_paper.pdf)を使用するグラフベースのアーキテクチャを採用しており、「スーパーステップ」と呼ばれる同期されたステップで処理が行われます。

### 中核となるコンポーネント

このアーキテクチャは、次の3つの主要な部分で構成されています。

1.  **Executor**: これらは基本的な処理単位です。例では、 `Agent` は Executor の一種です。各 Executor は複数のメッセージ ハンドラーを持つことができ、受信したメッセージの種類に応じて自動的に呼び出されます。
2.  <strong>エッジ</strong>: Executor 間でメッセージがたどる経路を定義します。エッジに条件を設定すると、ワークフロー グラフ内で情報を動的にルーティングできます。
3.  <strong>ワークフロー</strong>: このコンポーネントは、Executor、エッジ、実行全体の流れを管理し、プロセス全体をオーケストレーションします。メッセージが正しい順序で処理されるようにし、可観測性のためのイベントをストリーミングします。

*ワークフロー システムの中核コンポーネントを示す図.*

この構造を使うと、逐次チェーン、ファンアウト/と並列処理のためのファンイン、条件付きフローのための switch-case ロジックといった基本パターンを用いて、堅牢でスケーラブルなアプリケーションを構築できます。

## 3\. 実践例とコードの分析

それでは、フレームワークを使ってさまざまなワークフロー パターンを実装する方法を見ていきましょう。各例について、Python と .NET のコードを確認します。

### ケース 1: 基本的な逐次ワークフロー

これは最も単純なパターンで、あるエージェントの出力を別のエージェントに直接渡します。ここでは、ホテルの `FrontDesk` が旅行先を推薦し、その推薦を `Concierge` エージェントが確認するシナリオを扱います。

*基本的なフロントデスク -\> コンシェルジュ ワークフローの図.*

#### シナリオの背景

旅行者がパリでおすすめの場所を尋ねます。

1.  この `FrontDesk` エージェントは簡潔な回答をするよう設計されており、ルーブル美術館への訪問を提案します。
2.  この `Concierge` エージェントは、その提案を受け取ります。本物らしい体験を重視しており、推薦内容を確認したうえで、より地元に根ざした、観光客向けではない選択肢を提案します。

#### Python の実装分析

Python の例では、まずそれぞれに固有の指示を設定して、2つのエージェントを定義し作成します。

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

次に、 `WorkflowBuilder` を使ってグラフを構築します。 `front_desk_agent` がワークフローを開始し、その応答を `reviewer_agent`に渡します。レビュアーの応答がワークフローの出力になります。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

最後に、最初のユーザー プロンプトを指定してワークフローを実行します。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) の実装分析

.NET の実装も、非常によく似たロジックに従います。まず、エージェント名と指示の定数を定義します。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET のエージェントは、Microsoft Foundry プロジェクトのモデルを使用する Responses クライアントを共有します。 `WorkflowBuilder` がフロントデスクの推薦をレビュアーに渡します。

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

その後、ユーザーのメッセージを使ってワークフローを実行し、結果をストリーミングで受け取ります。

### ケース 2: 複数ステップの逐次ワークフロー

このパターンでは、基本的な逐次処理にエージェントを追加します。複数段階の調整や変換が必要なプロセスに最適です。

#### シナリオの背景

ユーザーが、リビングルームの説明または画像をもとに家具の見積もりを依頼します。

1.  <strong>営業エージェント</strong>: 家具を特定して一覧を作成します。
2.  <strong>価格エージェント</strong>: 項目の一覧を受け取り、予算重視、中価格帯、高級の各選択肢を含む詳細な価格内訳を提示します。
3.  <strong>見積もりエージェント</strong>: 価格が付いた一覧を受け取り、正式な見積書を Markdown 形式で作成します。

*営業 -\> 価格 -\> 見積もりワークフローの図.*

#### Python の実装分析

それぞれに専門的な役割を持つ3つのエージェントを定義します。ワークフローは、 `add_edge` を使ってチェーンを作成します。 `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

入力は部屋のテキストによる説明です。各エージェントは応答を次のエージェントに渡します。見積もりエージェントの応答がワークフローの出力になります。

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) の実装分析

.NET の例は Python 版と同じ構成です。3つのエージェントを (`salesAgent`, `priceAgent`, `quoteAgent`) 作成します。 `WorkflowBuilder` がそれらを順番につなぎます。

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

ユーザーのメッセージは、画像データ (をバイト列として) とテキスト プロンプトの両方を含めて構築します。 `InProcessExecution.RunStreamingAsync` メソッドでワークフローを開始し、ストリームから最終出力を取得します。

### ケース 3: 並行ワークフロー

このパターンは、時間を節約するためにタスクを同時に実行できる場合に使用します。複数のエージェントへの「ファンアウト」と、結果をまとめる「ファンイン」で構成されます。

#### シナリオの背景

ユーザーがシアトル旅行の計画を依頼します。

1.  **ディスパッチャー (ファンアウト)**: ユーザーの依頼が2つのエージェントに同時に送信されます。
2.  <strong>調査エージェント</strong>: 12月のシアトル旅行に向けて、観光名所、天気、重要な考慮事項を調査します。
3.  **プラン エージェント**: 日ごとの詳細な旅行日程を独立して作成します。
4.  **アグリゲーター (ファンイン)**: 調査担当と計画担当の両方の出力を収集し、最終結果としてまとめて提示します。

*調査担当とプラン担当を並行して動かすワークフローの図.*

#### Python の実装分析

ノートブックでは、 `InputDispatcher` Executor を使って同じ依頼を両方のエージェントに送信します。 `WorkflowBuilder` がそのメッセージをファンアウトし、両方のエージェントを出力 Executor として指定します。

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

両方のエージェントが元の依頼をそれぞれ独立して受け取ります。プラン担当はその依頼から日程を作成しますが、このグラフでは調査担当の応答を利用できません。ワークフローの出力イベントをストリーミングし、各回答にその `event.executor_id`を示すラベルを付けます。完了順は変わることがあるため、応答の位置に意味があると判断しないでください。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

プラン担当が調査結果を利用する必要がある場合は、ファンアウトではなく逐次エッジを使います。

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

逐次グラフでは、プラン担当の実行前に、調査担当の出力がプラン担当へ渡されます。パターンについては、 [逐次ワークフローの例](#case-2-multi-step-sequential-workflow) を参照してください。

#### .NET (C\#) の実装分析

.NET では、このパターンをより明示的に定義する必要があります。カスタム Executor を (`ConcurrentStartExecutor` と `ConcurrentAggregationExecutor`) 作成して、ファンアウトとファンインのロジックを処理します。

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

その後、 `WorkflowBuilder` を使い、 `AddFanOutEdge` と `AddFanInBarrierEdge` を用いて、これらのカスタム Executor とエージェントでグラフを構築します。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ケース 4: 条件付きワークフロー

条件付きワークフローでは分岐ロジックを導入し、中間結果に応じてシステムが異なる経路をたどれるようにします。

#### シナリオの背景

このワークフローでは、技術チュートリアルの作成と公開を自動化します。

1.  **エバンジェリスト エージェント**: 指定されたアウトラインと URL に基づいて、チュートリアルの草案を作成します。
2.  **コンテンツ レビュー エージェント**: 草案を確認し、単語数が200語を超えているかをチェックします。
3.  <strong>条件分岐</strong>:
      * **承認された場合 (`Yes`)**: ワークフローは `Publisher-Agent`.
      * **却下された場合 (`No`)**: ワークフローは停止し、却下理由を出力します。
4.  <strong>公開エージェント</strong>: 草案が承認された場合、このエージェントはコンテンツを Markdown ファイルに保存します。

#### Python の実装分析

この例では、カスタム関数 `select_targets`を使って条件分岐ロジックを実装します。この関数は `add_multi_selection_edge_group` に渡され、レビュー担当の出力に含まれる `review_result` フィールドに基づいてワークフローを振り分けます。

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

次のようなカスタム Executor、 `to_reviewer_result` を使ってエージェントの JSON 出力を解析し、選択関数で調べられる型付きオブジェクトに変換します。

#### .NET (C\#) の実装分析

.NET では、草案作成エージェントがプロジェクトの Bing Search によるグラウンディング接続を使用します。レビュアーの構造化応答は `ReviewResult`になります。型付きエッジ条件によって、Code Interpreter を使う公開処理か、修正通知かが選択されます。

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

次の場合にのみ、 `Yes` へ進みます。 `publishExecutor`; `No` は却下理由と草案を修正のために送り返します。レビュー Executor はそれ以外の値をすべて却下します。

## まとめ

Microsoft Agent Framework Workflow は、複雑なマルチエージェント システムをオーケストレーションするための、堅牢で柔軟な基盤を提供します。グラフベースのアーキテクチャと中核コンポーネントを活用すれば、開発者は Python と .NET の両方で高度なワークフローを設計し、実装できます。シンプルな逐次処理、並列実行、動的な条件分岐のいずれが必要なアプリケーションでも、このフレームワークを使って、強力でスケーラブルかつ型安全な AI ソリューションを構築できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->