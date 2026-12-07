[![信頼できるAIエージェント](../../../translated_images/ja/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(このレッスンの動画を見るには、上の画像をクリックしてください)_

# 信頼できるAIエージェントの構築

## はじめに

このレッスンでは、次の内容を扱います。

- 安全で効果的なAIエージェントの構築とデプロイ
- AIエージェントの開発における重要なセキュリティ上の考慮事項。
- AIエージェントの開発におけるデータとユーザーのプライバシーの維持。

## 学習目標

このレッスンを完了すると、次の方法がわかります。

- AIエージェントの作成時にリスクを特定し、軽減する。
- データとアクセスを適切に管理するためのセキュリティ対策を実装する。
- データのプライバシーを維持し、質の高いユーザー体験を提供するAIエージェントを作成する。

## 安全性

まず、安全なエージェント型アプリケーションの構築について見ていきましょう。安全性とは、AIエージェントが設計どおりに動作することを意味します。エージェント型アプリケーションの開発者として、安全性を最大限に高めるための手法やツールがあります。

### システムメッセージフレームワークの構築

大規模言語モデル（LLM）を使用してAIアプリケーションを構築したことがあれば、堅牢なシステムプロンプトまたはシステムメッセージを設計することの重要性をご存じでしょう。これらのプロンプトは、LLMがユーザーやデータとどのようにやり取りするかを定めるメタルール、指示、ガイドラインを設定します。

AIエージェントでは、設計したタスクを完了するために非常に具体的な指示が必要となるため、システムプロンプトはさらに重要です。

拡張可能なシステムプロンプトを作成するには、アプリケーション内の1つ以上のエージェントを構築するためのシステムメッセージフレームワークを使用できます。

![システムメッセージフレームワークの構築](../../../translated_images/ja/system-message-framework.3a97368c92d11d68.webp)

#### ステップ1: メタシステムメッセージを作成する 

メタプロンプトは、作成するエージェントのシステムプロンプトをLLMに生成させるために使用します。必要に応じて複数のエージェントを効率的に作成できるよう、テンプレートとして設計します。

LLMに与えるメタシステムメッセージの例を次に示します。

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ステップ2: 基本プロンプトを作成する

次に、AIエージェントについて説明する基本プロンプトを作成します。エージェントの役割、完了するタスク、その他の責任を含める必要があります。

例を次に示します。

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ステップ3: 基本システムメッセージをLLMに提供する

ここで、メタシステムメッセージをシステムメッセージとして提供し、基本システムメッセージと組み合わせることで、このシステムメッセージを最適化できます。

これにより、AIエージェントを導くために、より適切に設計されたシステムメッセージが生成されます。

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

#### ステップ4: 繰り返し改善する

このシステムメッセージフレームワークの利点は、複数のエージェント向けのシステムメッセージをより簡単に拡張して作成できることに加え、システムメッセージを継続的に改善できることです。あらゆるユースケースで最初から機能するシステムメッセージが得られることは、ほとんどありません。基本システムメッセージに小さな変更や改善を加えてシステムに通すことで、結果を比較・評価できます。

## 脅威を理解する

信頼できるAIエージェントを構築するには、AIエージェントに対するリスクや脅威を理解し、軽減することが重要です。ここでは、AIエージェントに対するさまざまな脅威の一部と、それらに対してより適切に計画・準備する方法を見ていきましょう。

![脅威を理解する](../../../translated_images/ja/understanding-threats.89edeada8a97fc0f.webp)

### タスクと指示

**説明:** 攻撃者は、プロンプトを使ったり入力を操作したりして、AIエージェントの指示や目標を変更しようとします。

<strong>軽減策</strong>: 検証チェックと入力フィルターを実行し、AIエージェントが処理する前に、危険性のあるプロンプトを検出します。これらの攻撃には通常、エージェントとの頻繁なやり取りが必要となるため、会話のターン数を制限することも、この種の攻撃を防ぐ方法です。

### 重要なシステムへのアクセス

<strong>説明</strong>: AIエージェントが機密データを保存するシステムやサービスにアクセスできる場合、攻撃者はエージェントとそれらのサービス間の通信を侵害できます。これは直接的な攻撃の場合もあれば、エージェントを通じてこれらのシステムに関する情報を得ようとする間接的な試みの場合もあります。

<strong>軽減策</strong>: この種の攻撃を防ぐため、AIエージェントには必要な場合に限りシステムへのアクセスを許可します。エージェントとシステム間の通信も保護する必要があります。認証とアクセス制御を実装することも、この情報を守る方法です。

### リソースとサービスの過負荷

**説明:** AIエージェントはタスクを完了するために、さまざまなツールやサービスにアクセスできます。攻撃者はこの機能を悪用し、AIエージェントを通じて大量のリクエストを送信することで、これらのサービスを攻撃できます。その結果、システム障害や高額なコストが発生する可能性があります。

**軽減策:** AIエージェントがサービスに対して行えるリクエスト数を制限するポリシーを実装します。会話のターン数とAIエージェントへのリクエスト数を制限することも、この種の攻撃を防ぐ方法です。

### ナレッジベースの汚染

**説明:** この種の攻撃はAIエージェント自体ではなく、AIエージェントが使用するナレッジベースやその他のサービスを標的にします。AIエージェントがタスクを完了するために使用するデータや情報を改ざんし、ユーザーへの偏った応答や意図しない応答につながる可能性があります。

**軽減策:** AIエージェントがワークフローで使用するデータを定期的に検証します。この種の攻撃を防ぐため、そのデータへのアクセスが安全であり、信頼できる個人のみが変更できることを確認します。

### 連鎖的なエラー

**説明:** AIエージェントはタスクを完了するために、さまざまなツールやサービスにアクセスします。攻撃者によって引き起こされたエラーは、AIエージェントが接続している他のシステムの障害につながり、攻撃の範囲が広がり、トラブルシューティングが難しくなる可能性があります。

<strong>軽減策</strong>: これを避ける方法の1つは、Dockerコンテナー内でタスクを実行するなど、AIエージェントを制限された環境で動作させ、システムへの直接攻撃を防ぐことです。特定のシステムがエラーを返した場合のフォールバックメカニズムと再試行ロジックを作成することも、大規模なシステム障害を防ぐ方法です。

## 人間参加型

信頼できるAIエージェントシステムを構築するもう1つの効果的な方法は、人間参加型を取り入れることです。これにより、実行中にユーザーがエージェントにフィードバックを提供できるフローが作成されます。ユーザーは、実行中のプロセスを承認または終了させることで、マルチエージェントシステムにおけるエージェントとして機能します。

![人間参加型](../../../translated_images/ja/human-in-the-loop.5f0068a678f62f4f.webp)

この概念の実装方法を示す、Microsoft Agent Frameworkを使用したコードスニペットを次に示します。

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

信頼できるAIエージェントを構築するには、慎重な設計、堅牢なセキュリティ対策、継続的な反復が必要です。構造化されたメタプロンプトシステムを実装し、潜在的な脅威を理解して、軽減策を適用することで、開発者は安全かつ効果的なAIエージェントを作成できます。さらに、人間参加型のアプローチを取り入れることで、リスクを最小限に抑えながら、AIエージェントをユーザーのニーズに沿った状態に保つことができます。AIが進化し続ける中、セキュリティ、プライバシー、倫理的な配慮に対して積極的な姿勢を維持することが、AI駆動システムへの信頼性と信用を育む鍵となります。

## コードサンプル

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): メタプロンプトのシステムメッセージフレームワークを段階的に説明します。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): 信頼できるエージェントのための、アクション前の承認ゲート、リスクの段階分け、監査ログ記録。

### 信頼できるAIエージェントの構築について、もっと質問がありますか？

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) に参加して、他の学習者と交流したり、オフィスアワーに参加したり、AIエージェントに関する質問への回答を得たりしましょう。

## 追加リソース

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