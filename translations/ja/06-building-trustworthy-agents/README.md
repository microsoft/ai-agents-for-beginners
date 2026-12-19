[![信頼できるAIエージェント](../../../translated_images/ja/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# 信頼できるAIエージェントの構築

## はじめに

このレッスンでは、次の内容を扱います。

- 安全で効果的なAIエージェントを構築し、デプロイする方法
- AIエージェントの開発における重要なセキュリティ上の考慮事項
- AIエージェントの開発時にデータとユーザーのプライバシーを維持する方法

## 学習目標

このレッスンを終えると、次のことができるようになります。

- AIエージェントの作成時にリスクを特定し、軽減する
- データとアクセスを適切に管理するためのセキュリティ対策を実装する
- データのプライバシーを維持し、質の高いユーザーエクスペリエンスを提供するAIエージェントを作成する

## 安全性

まず、安全なエージェント型アプリケーションの構築について見ていきましょう。安全性とは、AIエージェントが設計どおりに動作することを意味します。エージェント型アプリケーションの開発者として、安全性を最大限に高めるための方法やツールがあります。

### システムメッセージのフレームワークを構築する

大規模言語モデルを使ってAIアプリケーションを構築したことがあれば (LLM)、堅牢なシステムプロンプトまたはシステムメッセージを設計することがいかに重要かご存じでしょう。これらのプロンプトによって、LLMがユーザーやデータとどのようにやり取りするかを定めるメタルール、指示、ガイドラインが設定されます。

AIエージェントの場合、タスクを完了するために非常に具体的な指示が必要となるため、システムプロンプトはさらに重要です。

拡張可能なシステムプロンプトを作成するには、アプリケーション内の1つまたは複数のエージェントを構築するために、システムメッセージのフレームワークを使用できます。

![システムメッセージのフレームワークを構築する](../../../translated_images/ja/system-message-framework.3a97368c92d11d68.webp)

#### ステップ1：メタシステムメッセージを作成する 

メタプロンプトは、作成するエージェント向けのシステムプロンプトをLLMに生成させるために使用します。必要に応じて複数のエージェントを効率よく作成できるよう、テンプレートとして設計します。

LLMに渡すメタシステムメッセージの例を示します。

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ステップ2：基本プロンプトを作成する

次に、AIエージェントを説明する基本プロンプトを作成します。エージェントの役割、実行するタスク、その他の責任を含めてください。

例を示します。

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ステップ3：基本システムメッセージをLLMに渡す

これで、メタシステムメッセージをシステムメッセージとして設定し、基本システムメッセージとともに渡すことで、このシステムメッセージを最適化できます。

これにより、AIエージェントを導くのにより適したシステムメッセージが生成されます。

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### ステップ4：反復して改善する

このシステムメッセージのフレームワークを使うと、複数のエージェント用のシステムメッセージをより簡単に作成できるだけでなく、時間をかけて改善することもできます。あらゆるユースケースに対応するシステムメッセージが、最初からうまく機能することはほとんどありません。基本システムメッセージに小さな調整や改善を加えてシステムに通すことで、結果を比較、評価できます。

## 脅威を理解する

信頼できるAIエージェントを構築するには、AIエージェントに対するリスクや脅威を理解し、軽減することが重要です。ここでは、AIエージェントに対するさまざまな脅威の一部と、それらに備えて計画を立てる方法を見ていきましょう。

![脅威を理解する](../../../translated_images/ja/understanding-threats.89edeada8a97fc0f.webp)

### タスクと指示

**説明:** 攻撃者は、プロンプトの入力や入力内容の改ざんを通じて、AIエージェントへの指示や目標を変更しようとします。

<strong>軽減策</strong>: AIエージェントが処理する前に、危険性のあるプロンプトを検出するための検証チェックと入力フィルターを実行します。この種の攻撃には通常、エージェントとの頻繁なやり取りが必要となるため、会話のターン数を制限することも攻撃防止に有効です。

### 重要なシステムへのアクセス

<strong>説明</strong>: AIエージェントが機密データを保存するシステムやサービスにアクセスできる場合、攻撃者はエージェントとそれらのサービス間の通信を侵害する可能性があります。直接的な攻撃のほか、エージェントを介してこれらのシステムに関する情報を入手しようとする間接的な試みもあります。

<strong>軽減策</strong>: この種の攻撃を防ぐため、AIエージェントには必要な場合に限ってシステムへのアクセスを許可してください。また、エージェントとシステム間の通信を保護する必要があります。認証とアクセス制御を実装することも、情報を保護する方法の1つです。

### リソースやサービスへの過負荷

**説明:** AIエージェントはタスクを完了するためにさまざまなツールやサービスにアクセスできます。攻撃者はこの機能を悪用し、AIエージェント経由で大量のリクエストを送信して、システム障害や高額なコストを引き起こす可能性があります。

**軽減策:** AIエージェントがサービスに送信できるリクエスト数を制限するポリシーを実装します。会話のターン数やAIエージェントへのリクエスト数を制限することも、この種の攻撃を防ぐ方法の1つです。

### ナレッジベースの汚染

**説明:** この種の攻撃はAIエージェントを直接狙うのではなく、AIエージェントが使用するナレッジベースやその他のサービスを標的とします。タスクの完了に使用するデータや情報を改ざんし、ユーザーに偏った回答や意図しない回答を返させる可能性があります。

**軽減策:** AIエージェントがワークフローで使用するデータを定期的に検証します。この種の攻撃を避けるため、データへのアクセスが安全であり、信頼できる人だけが変更できることを確認してください。

### 連鎖的なエラー

**説明:** AIエージェントはタスクを完了するためにさまざまなツールやサービスにアクセスします。攻撃者が引き起こしたエラーによって、AIエージェントが接続している他のシステムにも障害が発生し、攻撃がさらに広範囲に及んでトラブルシューティングが難しくなる可能性があります。

<strong>軽減策</strong>: これを防ぐ方法の1つは、Dockerコンテナー内でタスクを実行するなど、AIエージェントの動作環境を制限し、システムへの直接攻撃を防ぐことです。また、特定のシステムがエラーを返した場合に備えて、フォールバックの仕組みや再試行ロジックを用意することも、大規模なシステム障害を防ぐ方法の1つです。

## 人間参加型

信頼できるAIエージェントシステムを構築するもう1つの効果的な方法は、人間参加型の仕組みを取り入れることです。これにより、実行中にユーザーがエージェントへフィードバックを提供できるフローが実現します。ユーザーはマルチエージェントシステムのエージェントのような役割を果たし、実行中のプロセスを承認または終了させます。

![人間参加型](../../../translated_images/ja/human-in-the-loop.5f0068a678f62f4f.webp)

この概念の実装方法を示すため、Microsoft Agent Frameworkを使用したコードスニペットを紹介します。

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## まとめ

信頼できるAIエージェントの構築には、慎重な設計、堅牢なセキュリティ対策、継続的な反復が必要です。体系化されたメタプロンプトの仕組みを実装し、潜在的な脅威を理解して軽減策を適用することで、安全かつ効果的なAIエージェントを作成できます。さらに、人間参加型のアプローチを取り入れることで、リスクを最小限に抑えながら、AIエージェントをユーザーのニーズに沿ったものにできます。AIが進化し続ける中、AIを活用したシステムへの信頼性と信用を育むには、セキュリティ、プライバシー、倫理的な配慮に先を見越して取り組むことが重要です。

## コードサンプル

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：メタプロンプトによるシステムメッセージのフレームワークを段階的に実演します。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：信頼できるエージェントのための、アクション前の承認ゲート、リスクの段階分け、監査ログ記録。

### 信頼できるAIエージェントの構築について、もっと質問がありますか？

ぜひ参加して、 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AIエージェントについて質問したりしましょう。

## その他のリソース

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry の責任あるAI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry における評価と可観測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全性に関するシステムメッセージ</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">リスク評価テンプレート</a>

## 前のレッスン

[エージェント型RAG](../05-agentic-rag/README.md)

## 次のレッスン

[計画設計パターン](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->