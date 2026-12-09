[![優れたAIエージェントの設計方法](../../../translated_images/ja/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# ツール使用の設計パターン

ツールが興味深いのは、AIエージェントの能力の幅を広げられるからです。エージェントが実行できるアクションが限られていても、ツールを追加すれば、幅広いアクションを実行できるようになります。この章では、AIエージェントが特定のツールを使って目標を達成する方法を説明する、ツール使用の設計パターンを見ていきます。

## はじめに

このレッスンでは、次の疑問に答えていきます。

- ツール使用の設計パターンとは何か
- どのようなユースケースに適用できるか
- どのような要素/設計パターンの実装に必要な構成要素があるか
- 信頼できるAIエージェントを構築するために、ツール使用の設計パターンを用いる際に考慮すべき特別な点は何か

## 学習目標

このレッスンを終えると、次のことができるようになります。

- ツール使用の設計パターンとその目的を定義する。
- ツール使用の設計パターンを適用できるユースケースを特定する。
- 設計パターンの実装に必要な主な要素を理解する。
- この設計パターンを使うAIエージェントの信頼性を確保するための考慮事項を認識する。

## ツール使用の設計パターンとは何か

この <strong>ツール使用の設計パターン</strong> は、特定の目標を達成するために、LLMが外部ツールとやり取りできるようにすることに重点を置いています。ツールとは、エージェントがアクションを実行するために実行できるコードです。ツールには、計算機のような単純な関数や、株価検索や天気予報などのサードパーティサービスへのAPI呼び出しがあります。AIエージェントの文脈では、ツールはエージェントが次の要求に応じて実行するよう設計されています。 <strong>モデルが生成した関数呼び出し</strong>.

## どのようなユースケースに適用できるか

AIエージェントはツールを活用して、複雑なタスクの完了、情報の取得、意思決定を行えます。ツール使用の設計パターンは、データベース、Webサービス、コードインタープリターなどの外部システムとの動的なやり取りが必要な場面でよく使われます。この機能は、次のようなさまざまなユースケースで役立ちます。

- **動的な情報取得:** エージェントは外部APIやデータベースに問い合わせて、最新のデータを取得できます (例: データ分析のためにSQLiteデータベースに問い合わせる、株価や天気情報を取得する).
- **コードの実行と解釈:** エージェントはコードやスクリプトを実行して、数学の問題を解いたり、レポートを作成したり、シミュレーションを実行したりできます。
- **ワークフローの自動化:** タスクスケジューラー、メールサービス、データパイプラインなどのツールを統合して、反復的なワークフローや複数ステップからなるワークフローを自動化します。
- **カスタマーサポート:** エージェントはCRMシステム、チケット管理プラットフォーム、ナレッジベースとやり取りして、ユーザーからの問い合わせを解決できます。
- **コンテンツの生成と編集:** エージェントは文法チェッカー、テキスト要約ツール、コンテンツ安全性評価ツールなどを活用して、コンテンツ作成タスクを支援できます。

## ツール使用の設計パターンの実装に必要な要素/構成要素とは何か

これらの構成要素によって、AIエージェントは幅広いタスクを実行できます。ツール使用の設計パターンの実装に必要な主な要素を見ていきましょう。

- **関数/ツールスキーマ**: 関数名、目的、必須パラメーター、期待される出力など、利用可能なツールの詳細な定義です。これらのスキーマにより、LLMはどのツールが利用可能か、そして有効なリクエストをどのように構築するかを理解できます。

- <strong>関数実行ロジック</strong>: ユーザーの意図や会話の文脈に基づいて、ツールをいつどのように呼び出すかを制御します。ツールの使用を動的に決定するプランナーモジュール、ルーティングの仕組み、条件分岐などが含まれる場合があります。

- <strong>メッセージ処理システム</strong>: ユーザー入力、LLMの応答、ツール呼び出し、ツール出力の間の会話の流れを管理するコンポーネントです。

- <strong>ツール統合フレームワーク</strong>: 単純な関数から複雑な外部サービスまで、エージェントをさまざまなツールに接続するインフラストラクチャです。

- <strong>エラー処理と検証</strong>: ツール実行時の失敗への対処、パラメーターの検証、予期しない応答の管理を行う仕組みです。

- <strong>状態管理</strong>: 複数ターンにわたるやり取りの一貫性を保つため、会話の文脈、過去のツールとのやり取り、永続データを追跡します。

次に、関数/ツール呼び出しについて詳しく見ていきましょう。
 
### 関数/ツール呼び出し

関数呼び出しは、大規模言語モデル (LLM) がツールとやり取りできるようにする主な方法です。「関数」と「ツール」は、しばしば同じ意味で使われます。「関数」とは (再利用可能なコードのまとまり) であり、エージェントがタスクを実行するために使う「ツール」です。関数のコードを呼び出すには、LLMがユーザーのリクエストと関数の説明を照合する必要があります。そのために、利用可能なすべての関数の説明を含むスキーマをLLMに送信します。次にLLMは、タスクに最も適した関数を選択し、その名前と引数を返します。選択された関数が呼び出され、その応答がLLMに返されます。LLMはその情報を使って、ユーザーのリクエストに応答します。

エージェントで関数呼び出しを実装するには、次のものが必要です。

1. 関数呼び出しをサポートするLLMモデル
2. 関数の説明を含むスキーマ
3. 説明されている各関数のコード

例として、ある都市の現在時刻を取得する方法を見てみましょう。

1. **関数呼び出しをサポートするLLMを初期化する:**

    すべてのモデルが関数呼び出しをサポートしているわけではないため、使用するLLMが対応しているか確認することが重要です。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> は関数呼び出しをサポートしています。まず、Azure OpenAIに対してOpenAIクライアントを初期化します。 **Responses API** (安定版の `/openai/v1/` エンドポイントです。 `api_version` 不要です). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. <strong>関数スキーマを作成する</strong>:

    次に、関数名、関数の動作の説明、関数パラメーターの名前と説明を含むJSONスキーマを定義します。
    次に、このスキーマを、サンフランシスコの時刻を取得するというユーザーのリクエストとともに、先ほど作成したクライアントに渡します。重要なのは、返されるのは <strong>ツール呼び出し</strong> であって、 <strong>質問への</strong> 最終回答ではないということです。前述のとおり、LLMはタスクに選んだ関数の名前と、その関数に渡す引数を返します。

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **タスクの実行に必要な関数コード:**

    LLMが実行する関数を選んだら、タスクを実行するコードを実装して実行する必要があります。
    Pythonで現在時刻を取得するコードを実装できます。また、 response_message から名前と引数を抽出して最終結果を得るコードも記述する必要があります。

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

関数呼び出しは、ほとんど、あるいはすべてのエージェントのツール使用設計の中核ですが、ゼロから実装するのは難しい場合があります。
レッスン2で学んだように、 [レッスン2](../../../02-explore-agentic-frameworks) エージェントフレームワークには、ツール使用を実装するための構成要素があらかじめ用意されています。
 
## エージェントフレームワークを使ったツール使用の例

さまざまなエージェントフレームワークを使って、ツール使用の設計パターンを実装する例を紹介します。

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> は、AIエージェントを構築するためのオープンソースAIフレームワークです。Python関数をツールとして定義できるため、関数呼び出しのプロセスが簡単になります。 `@tool` デコレーターを使います。このフレームワークは、モデルとコード間のやり取りを処理します。また、File SearchやCode Interpreterなどの組み込みツールも利用できます。 `FoundryChatClient`.

次の図は、Microsoft Agent Frameworkでの関数呼び出しの流れを示しています。

![関数呼び出し](../../../translated_images/ja/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkでは、ツールはデコレーターを付けた関数として定義します。先ほどの `get_current_time` 関数は、 `@tool` デコレーターを使ってツールに変換できます。このフレームワークは関数とそのパラメーターを自動的にシリアル化し、LLMに送信するスキーマを作成します。

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### MCPサーバーのツール

ツールは必ずしも独自コード内の関数である必要はありません。Model Context Protocolを使用するサーバー（ (MCP。 [レッスン11](../11-agentic-protocols/README.md)) で説明）も、スキーマとともにツールを公開します。フレームワークは、デコレーター付き関数をシリアル化するのと同じ方法で、これらのツールを読み込めます。 `MCPStreamableHTTPTool` は、このようなサーバーにHTTPで接続し、ツールスキーマを読み込んで、ローカルツールとともにモデルに提示します。

次の例では、次のサービスがホストするWeb検索サーバーを使用します。 <a href="https://keenable.ai" target="_blank">Keenable</a>。アカウントやAPIキーなしで無料で利用できます (リクエストにはIPごとのレート制限があります)そのため、必要な認証情報はモデル用のものだけです。ほかのリモートツールと同様に、モデルが作成したクエリはそのサーバーに送信されます。

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

このサーバーは2つのツール、 `search_web_pages` と `fetch_page_content`を公開しています。最新情報が必要な質問では、モデルが `search_web_pages`を呼び出し、タイトル、URL、テキストの抜粋を受け取り、それらをもとに回答を作成します。これは上の `get_current_time` 例と同じ流れです。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) はマネージドサービスであり、別のエージェントフレームワークではありません。ツールがどこで実行されるかが重要です。FoundryはCode Interpreterなどのホスト型ツールを実行しますが、カスタム関数呼び出しはアプリケーション側で実行し、その結果を返す必要があります。会話には複数ターンにわたる履歴を保存できます。従来のスレッド/実行APIは不要です。

Contosoの営業アナリストを想像してください。ローカル関数を使って、アクセスが許可された売上データを取得できます。その後、ホスト型ツールを使って、アナリストのワークステーションでモデル生成コードを実行せずに、そのデータを分析できます。

![Agentic Serviceの実例](../../../translated_images/ja/agent-service-in-action.34fb465c9a84659e.webp)

次の例では、合成データを使って分析の手順だけを示します。永続的なエージェントは作成せず、プロジェクトのResponses APIを直接呼び出します。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) の利用には、対応するモデルとリージョンが必要で、別途コンテナー料金が発生する場合があります。これは <strong>必須では</strong> ありません。このレッスンのノートブックでは必要ありません。

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## 信頼できるAIエージェントを構築するために、ツール使用の設計パターンを用いる際に考慮すべき特別な点は何か

LLMが動的に生成するSQLに関する一般的な懸念はセキュリティであり、特にSQLインジェクションや、データベースの削除・改ざんなどの悪意ある操作のリスクが挙げられます。こうした懸念は妥当ですが、データベースのアクセス権限を適切に設定すれば効果的に軽減できます。ほとんどのデータベースでは、データベースを読み取り専用として設定します。PostgreSQLやAzure SQLなどのデータベースサービスでは、アプリに読み取り専用の (SELECT) ロールを割り当てます。

アプリを安全な環境で実行すれば、保護をさらに強化できます。エンタープライズ環境では通常、運用システムからデータを抽出して変換し、使いやすいスキーマを備えた読み取り専用データベースやデータウェアハウスに格納します。この方法なら、データを安全に保ち、パフォーマンスとアクセス性を最適化できるうえ、アプリのアクセスを制限して読み取り専用にできます。

## サンプルコード

まず、 [Foundryノートブックのセットアップ](../00-course-setup/README.md#verify-your-setup)を完了してください。このPythonノートブックはローカルのツール関数を使用するため、リモートツールサーバーやモデルAPIキーは必要ありません。

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ツール使用の設計パターンについて、ほかに質問がありますか？

ぜひ参加してください: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AIエージェントに関する質問への回答を得たりできます。

## その他のリソース

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service ワークショップ</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer マルチエージェント ワークショップ</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework の概要</a>

## このエージェントのスモークテスト (任意)

レッスン16でエージェントのデプロイ方法を学んだ後、 [レッスン16](../16-deploying-scalable-agents/README.md)このレッスンのエージェントが引き続き `TravelToolAgent` (ツールを呼び出して応答するかどうかを、) 使ってスモークテストできます [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。実行方法については、 [`tests/README.md`](../tests/README.md) をご覧ください。

## 前のレッスン

[エージェント設計パターンを理解する](../03-agentic-design-patterns/README.md)

## 次のレッスン

[エージェント型RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->