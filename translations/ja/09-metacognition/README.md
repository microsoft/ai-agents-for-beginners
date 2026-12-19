[![マルチエージェント設計](../../../translated_images/ja/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_
# AIエージェントにおけるメタ認知

## はじめに

この [Pythonノートブック](./code_samples/09-python-agent-framework.ipynb) は、CLIサインインを使用してFoundryプロジェクトで実行します。 [コースのセットアップ](../00-course-setup/README.md#verify-your-setup)に従ってください。下の別の例に示すAPIキーは、ノートブックでは必要ありません。

AIエージェントにおけるメタ認知のレッスンへようこそ! この章は、AIエージェントが自らの思考プロセスについてどのように考えるのかに関心のある初心者向けです。このレッスンを終える頃には、主要な概念を理解し、AIエージェントの設計にメタ認知を取り入れるための実践例を活用できるようになります。

## 学習目標

このレッスンを終えると、次のことができるようになります。

1. エージェントの定義における推論ループの影響を理解する。
2. 計画と評価の手法を用いて、自己修正するエージェントを支援する。
3. タスクを達成するためにコードを操作できる独自のエージェントを作成する。

## メタ認知の概要

メタ認知とは、自分自身の思考について考える、高次の認知プロセスを指します。AIエージェントにとってこれは、自己認識や過去の経験に基づいて、自らの行動を評価し調整できることを意味します。「思考について考える」メタ認知は、エージェント型AIシステムの開発における重要な概念です。AIシステムが自らの内部プロセスを認識し、それに応じて行動を監視、調整、適応できることが含まれます。これは、私たちが場の空気を読んだり、問題を見つめたりするのとよく似ています。この自己認識によって、AIシステムはより良い判断を下し、誤りを見つけ、時間とともに性能を向上させることができます。これは、チューリングテストや、AIが人間に取って代わるのかという議論にも再びつながります。

エージェント型AIシステムにおいて、メタ認知は次のような課題への対処に役立ちます。
- 透明性：AIシステムが推論や判断を説明できるようにする。
- 推論：情報を統合し、適切な判断を下すAIシステムの能力を高める。
- 適応：AIシステムが新しい環境や変化する状況に対応できるようにする。
- 知覚：環境からのデータを認識し、解釈するAIシステムの精度を高める。

### メタ認知とは？

メタ認知、つまり「思考について考える」とは、自らの認知プロセスを自覚し、自己調整する高次の認知プロセスです。AIの分野では、メタ認知によってエージェントが戦略や行動を評価して適応できるようになり、問題解決能力や意思決定能力の向上につながります。メタ認知を理解すれば、より知的で、適応力と効率性に優れたAIエージェントを設計できます。真のメタ認知では、AIが自らの推論について明示的に推論する様子が見られます。

例：「直行便を見落としているかもしれないので、安い便を優先しましたが……もう一度確認してみましょう。」
特定の経路を選んだ方法や理由を記録する。
- 前回のユーザーの好みに頼りすぎて間違えたことに気づき、最終的な推奨内容だけでなく、意思決定の戦略も変更する。
- 「ユーザーが『混みすぎ』と言うたびに、特定の観光地を除くだけでなく、人気順に並べる方法では『人気の観光地』の選び方に問題があると考えるべきだ」といったパターンを診断する。

### AIエージェントにおけるメタ認知の重要性

メタ認知がAIエージェントの設計で重要な役割を果たす理由はいくつかあります。

![メタ認知の重要性](../../../translated_images/ja/importance-of-metacognition.b381afe9aae352f7.webp)

- 自己省察：エージェントは自身の性能を評価し、改善点を特定できます。
- 適応性：エージェントは過去の経験や環境の変化に基づいて戦略を変更できます。
- エラー修正：エージェントは自律的にエラーを検出して修正し、より正確な結果を導けます。
- リソース管理：エージェントは行動を計画・評価することで、時間や計算能力などのリソースを効率的に活用できます。

## AIエージェントの構成要素

メタ認知プロセスを詳しく見る前に、AIエージェントの基本的な構成要素を理解することが重要です。一般にAIエージェントは次の要素で構成されます。

- ペルソナ：ユーザーとのやり取りの仕方を決める、エージェントの個性や特性。
- ツール：エージェントが実行できる機能や操作。
- スキル：エージェントが持つ知識や専門性。

これらの要素が連携して、特定のタスクを実行できる「専門性の単位」を構成します。

<strong>例</strong>:
旅行代理店を考えてみましょう。旅行の計画を立てるだけでなく、リアルタイムのデータや過去の顧客の旅行体験に基づいて計画を調整するエージェントサービスです。

### 例：旅行代理店サービスにおけるメタ認知

AIを活用した旅行代理店サービスを設計するとします。「旅行代理店」というエージェントは、ユーザーの旅行計画を支援します。メタ認知を取り入れるには、旅行代理店が自己認識や過去の経験に基づいて行動を評価し、調整する必要があります。メタ認知がどのように役立つかを見てみましょう。

#### 現在のタスク

現在のタスクは、ユーザーのパリ旅行の計画を支援することです。

#### タスクを完了する手順

1. <strong>ユーザーの好みを収集する</strong>: 旅行日程、予算、興味のあることをユーザーに尋ねる (例：美術館、料理、ショッピング)、および特別な要望。
2. <strong>情報を取得する</strong>: ユーザーの好みに合うフライト、宿泊施設、観光地、レストランを検索する。
3. <strong>おすすめを作成する</strong>: フライトの詳細、ホテルの予約、推奨アクティビティを含む、個人に合わせた旅程を提示する。
4. <strong>フィードバックに基づいて調整する</strong>: おすすめについてユーザーに感想を尋ね、必要な調整を行う。

#### 必要なリソース

- フライトとホテルの予約データベースへのアクセス。
- パリの観光地やレストランに関する情報。
- 過去のやり取りから得られたユーザーのフィードバックデータ。

#### 経験と自己省察

旅行代理店はメタ認知を用いて性能を評価し、過去の経験から学習します。たとえば、次のようなことができます。

1. <strong>ユーザーのフィードバックを分析する</strong>: 旅行代理店はユーザーのフィードバックを確認し、どのおすすめが好評で、どれが不評だったかを判断します。それに応じて今後の提案を調整します。
2. <strong>適応性</strong>: ユーザーが以前に混雑した場所を好まないと述べていた場合、旅行代理店は今後、ピーク時間帯の人気観光地をおすすめしないようにします。
3. <strong>エラー修正</strong>: 過去の予約で、満室のホテルを提案するといった誤りがあった場合、旅行代理店はおすすめを提示する前に、より厳密に空室状況を確認するよう学習します。

#### 開発者向けの実践例

メタ認知を取り入れた旅行代理店のコードを簡略化すると、次のようになります。

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### メタ認知が重要な理由

- <strong>自己省察</strong>: エージェントは自身の性能を分析し、改善点を特定できます。
- <strong>適応性</strong>: エージェントはフィードバックや状況の変化に応じて戦略を変更できます。
- <strong>エラー修正</strong>: エージェントは自律的に誤りを検出して修正できます。
- <strong>リソース管理</strong>: エージェントは時間や計算能力などのリソース使用を最適化できます。

メタ認知を取り入れることで、旅行代理店はより個人に合わせた正確な旅行のおすすめを提示し、ユーザー体験全体を向上させることができます。

---

## 2. エージェントにおける計画

計画はAIエージェントの振る舞いを構成する重要な要素です。目標を達成するために必要な手順を、現在の状態、リソース、起こり得る障害を考慮しながら組み立てます。

### 計画の要素

- <strong>現在のタスク</strong>: タスクを明確に定義する。
- <strong>タスクを完了する手順</strong>: タスクを実行可能な手順に分解する。
- <strong>必要なリソース</strong>: 必要なリソースを特定する。
- <strong>経験</strong>: 過去の経験を計画に活用する。

<strong>例</strong>:
旅行代理店がユーザーの旅行計画を効果的に支援するために必要な手順は次のとおりです。

### 旅行代理店の手順

1. <strong>ユーザーの好みを収集する</strong>
   - 旅行日程、予算、興味のあること、特別な要望についてユーザーに尋ねます。
   - 例：「いつ旅行する予定ですか？」「予算の範囲はいくらですか？」「旅行中にどんなアクティビティを楽しみますか？」

2. <strong>情報を取得する</strong>
   - ユーザーの好みに基づいて、関連する旅行の選択肢を検索します。
   - <strong>フライト</strong>: ユーザーの予算と希望する旅行日程に合う空席のあるフライトを探します。
   - <strong>宿泊施設</strong>: 場所、価格、設備に関するユーザーの好みに合うホテルや貸別荘を探します。
   - <strong>観光地とレストラン</strong>: ユーザーの興味に合う人気の観光地、アクティビティ、飲食店を特定します。

3. <strong>おすすめを作成する</strong>
   - 取得した情報をまとめて、個人に合わせた旅程を作成します。
   - フライトの選択肢、ホテルの予約、推奨アクティビティなどの詳細を提示し、ユーザーの好みに合わせておすすめを調整します。

4. <strong>旅程をユーザーに提示する</strong>
   - 提案する旅程をユーザーに共有し、確認してもらいます。
   - 例：「パリ旅行のおすすめ旅程を作成しました。フライトの詳細、ホテルの予約、推奨するアクティビティとレストランの一覧が含まれています。ご意見をお聞かせください!"

5. <strong>フィードバックを収集する</strong>
   - 提案した旅程についてユーザーに感想を尋ねます。
   - 例：「フライトの選択肢はいかがですか？」「ホテルはご希望に合っていますか？」「追加または削除したいアクティビティはありますか？」

6. <strong>フィードバックに基づいて調整する</strong>
   - ユーザーのフィードバックに基づいて旅程を変更します。
   - フライト、宿泊施設、アクティビティのおすすめを必要に応じて変更し、ユーザーの好みにさらに合うようにします。

7. <strong>最終確認</strong>
   - 更新した旅程をユーザーに提示し、最終確認を求めます。
   - 例：「フィードバックに基づいて調整しました。こちらが更新した旅程です。内容に問題はありませんか？」

8. <strong>予約を確定する</strong>
   - ユーザーが旅程を承認したら、フライト、宿泊施設、事前に計画したアクティビティの予約を進めます。
   - 確認の詳細をユーザーに送信します。

9. <strong>継続的なサポートを提供する</strong>
   - 旅行の前や旅行中に変更や追加の要望があれば、いつでもユーザーを支援できるようにします。
   - 例：「旅行中にさらにサポートが必要になったら、いつでもお気軽にご連絡ください!"

### やり取りの例

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. 修正型RAGシステム

まずは、RAGツールと先行コンテキスト読み込みの違いを理解することから始めましょう

![RAGとコンテキスト読み込みの比較](../../../translated_images/ja/rag-vs-context.9eae588520c00921.webp)

### 検索拡張生成 (RAG)

RAGは検索システムと生成モデルを組み合わせます。クエリが送信されると、検索システムが外部ソースから関連する文書やデータを取得し、その情報を生成モデルへの入力に追加します。これにより、モデルはより正確で文脈に即した回答を生成できます。

RAGシステムでは、エージェントがナレッジベースから関連情報を取得し、それを使って適切な回答や行動を生成します。

### 修正型RAGのアプローチ

修正型RAGのアプローチでは、RAG技術を用いて誤りを修正し、AIエージェントの精度を高めます。具体的には、次のことを行います。

1. <strong>プロンプト技法</strong>: 関連情報を取得するようエージェントを導く、具体的なプロンプトを使用する。
2. <strong>ツール</strong>: 取得した情報の関連性をエージェントが評価し、正確な回答を生成できるようにするアルゴリズムや仕組みを実装する。
3. <strong>評価</strong>: エージェントの性能を継続的に評価し、精度と効率を高めるために調整する。

#### 例：検索エージェントにおける修正型RAG

ユーザーの質問に答えるため、Webから情報を取得する検索エージェントを考えてみましょう。修正型RAGのアプローチでは、次のようなことを行います。

1. <strong>プロンプト技法</strong>: ユーザーの入力に基づいて検索クエリを作成する。
2. <strong>ツール</strong>: 自然言語処理や機械学習のアルゴリズムを使って検索結果を順位付けし、絞り込む。
3. <strong>評価</strong>: ユーザーのフィードバックを分析し、取得した情報の不正確な点を特定して修正する。

### 旅行代理店における修正型RAG

修正型RAG (検索拡張生成) は、AIが情報を取得して生成する能力を高めると同時に、不正確な点を修正します。旅行代理店が修正型RAGのアプローチを使い、より正確で関連性の高い旅行をおすすめする方法を見てみましょう。

具体的には、次のことを行います。

- **プロンプト技法:** 関連情報を取得するようエージェントを導く、具体的なプロンプトを使用する。
- **ツール:** 取得した情報の関連性をエージェントが評価し、正確な回答を生成できるようにするアルゴリズムや仕組みを実装する。
- **評価:** エージェントの性能を継続的に評価し、精度と効率を高めるために調整する。

#### 旅行代理店に修正型RAGを導入する手順

1. <strong>最初のユーザーとのやり取り</strong>
   - 旅行代理店は、目的地、旅行日程、予算、興味のあることなど、ユーザーの最初の希望を収集します。
   - 例：

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. <strong>情報の取得</strong>
   - 旅行代理店は、ユーザーの好みに基づいてフライト、宿泊施設、観光地、レストランの情報を取得します。
   - 例：

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>最初のおすすめを作成する</strong>
   - 旅行代理店は取得した情報を使って、個人に合わせた旅程を作成します。
   - 例：

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>ユーザーのフィードバックを収集する</strong>
   - 旅行代理店は、最初のおすすめについてユーザーに感想を尋ねます。
   - 例：

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **修正型RAGのプロセス**
   - <strong>プロンプト技法</strong>: 旅行代理店は、ユーザーのフィードバックに基づいて新しい検索クエリを作成します。
     - 例：

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>ツール</strong>: 旅行代理店はアルゴリズムを使って新しい検索結果を順位付けし、絞り込みます。ユーザーのフィードバックに基づく関連性を重視します。
     - 例：

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>評価</strong>: 旅行代理店は、ユーザーのフィードバックを分析して必要な調整を行いながら、おすすめの関連性と正確性を継続的に評価します。
     - 例：

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### 実践例

修正型RAGのアプローチを取り入れた、旅行代理店の簡略化されたPythonコード例を次に示します。

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### 事前コンテキストの読み込み

事前コンテキストの読み込みとは、クエリを処理する前に、関連するコンテキストや背景情報をモデルに読み込むことです。これにより、モデルは最初からその情報を利用できるため、処理中に追加データを取得しなくても、より情報に基づいた応答を生成できます。

Pythonで旅行代理店アプリケーションの事前コンテキスト読み込みを簡単に示すと、次のようになります。

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### 解説

1. **初期化 (`__init__` メソッド)**: この `TravelAgent` クラスは、パリ、東京、ニューヨーク、シドニーなどの人気の旅行先に関する情報を含む辞書を事前に読み込みます。この辞書には、各旅行先の国、通貨、言語、主な観光名所などの詳細が含まれています。

2. **情報の取得 (`get_destination_info` メソッド)**: ユーザーが特定の旅行先について問い合わせると、 `get_destination_info` メソッドは事前に読み込まれたコンテキスト辞書から関連情報を取得します。

コンテキストを事前に読み込んでおくことで、旅行代理店アプリケーションは外部ソースからリアルタイムに情報を取得することなく、ユーザーの問い合わせにすばやく応答できます。その結果、アプリケーションの効率と応答性が向上します。

### 目標を設定して計画を初期化してから反復する

目標を設定して計画を初期化するには、明確な目的や目標とする結果を定めてから始めます。あらかじめ目標を定義することで、モデルは反復プロセス全体を通じて、その目標を指針として利用できます。これにより各反復が望ましい結果の達成に近づき、プロセスの効率と焦点が高まります。

Pythonの旅行代理店で、反復の前に目標を設定して旅行計画を初期化する例を示します。

### シナリオ

旅行代理店が顧客向けにカスタマイズされた休暇を計画しようとしています。目標は、顧客の好みと予算に基づいて、顧客の満足度を最大化する旅行日程を作成することです。

### 手順

1. 顧客の好みと予算を定義する。
2. これらの好みに基づいて初期計画を作成する。
3. 顧客の満足度が高まるように計画を反復して改善する。

#### Pythonコード

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### コードの解説

1. **初期化 (`__init__` メソッド)**: この `TravelAgent` クラスは、名前、費用、アクティビティの種類などの属性を持つ候補の旅行先リストを使って初期化されます。

2. **計画の初期化 (`bootstrap_plan` メソッド)**: このメソッドは、顧客の好みと予算に基づいて初期の旅行計画を作成します。旅行先のリストを反復処理し、顧客の好みに合い、予算内に収まるものを計画に追加します。

3. **好みとの照合 (`match_preferences` メソッド)**: このメソッドは、旅行先が顧客の好みに合っているかを確認します。

4. **計画の反復 (`iterate_plan` メソッド)**: このメソッドは、顧客の好みと予算の制約を考慮し、計画内の各旅行先をより適した候補に置き換えることを試みて、初期計画を改善します。

5. **費用の計算 (`calculate_cost` メソッド)**: このメソッドは、新しい旅行先を追加する可能性も考慮し、現在の計画の合計費用を計算します。

#### 使用例

- <strong>初期計画</strong>: 旅行代理店は、観光を希望する顧客の好みと、予算 $2000.
- <strong>改善後の計画</strong>: 旅行代理店は、顧客の好みと予算に合わせて計画を反復し、最適化します。

明確な目標を設定して計画を初期化し (たとえば、顧客満足度の最大化) ながら計画を反復して改善することで、旅行代理店は顧客向けにカスタマイズされた最適な旅行日程を作成できます。この方法では、最初から旅行計画を顧客の好みと予算に合わせ、反復のたびに改善できます。

### LLMを活用した再ランキングとスコアリング

大規模言語モデル (LLM) は、取得した文書や生成された応答の関連性と品質を評価することで、再ランキングやスコアリングに利用できます。仕組みは次のとおりです。

**検索:** 最初の検索ステップでは、クエリに基づいて候補となる文書や応答を取得します。

**再ランキング:** LLMは候補を評価し、関連性と品質に基づいて再ランキングします。このステップにより、最も関連性が高く、品質の高い情報が先に提示されます。

**スコアリング:** LLMは各候補に、関連性と品質を反映したスコアを割り当てます。これにより、ユーザーに最適な応答や文書を選択できます。

再ランキングとスコアリングにLLMを活用することで、システムはより正確で文脈に即した情報を提供でき、ユーザー体験全体が向上します。

Pythonで旅行代理店が大規模言語モデルをどのように利用するか、 (LLM) を使ってユーザーの好みに基づき旅行先を再ランキングし、スコアリングする例を示します。

#### シナリオ — 好みに基づく旅行

旅行代理店は、顧客の好みに基づいて最適な旅行先を推薦しようとしています。LLMを使って旅行先を再ランキングし、スコアリングすることで、最も関連性の高い候補を提示します。

#### 手順：

1. ユーザーの好みを収集する。
2. 候補となる旅行先の一覧を取得する。
3. LLMを使って、ユーザーの好みに基づき旅行先を再ランキングし、スコアリングする。

前述の例をAzure OpenAI Servicesを使うように更新する方法は次のとおりです。

#### 要件

1. Azureサブスクリプションが必要です。
2. Azure OpenAIリソースを作成し、APIキーを取得してください。

#### Pythonコードの例

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### コードの解説 — Preference Booker

1. <strong>初期化</strong>: この `TravelAgent` クラスは、名前や説明などの属性を持つ候補の旅行先リストを使って初期化されます。

2. **おすすめの取得 (`get_recommendations` メソッド)**: このメソッドは、ユーザーの好みに基づいてAzure OpenAIサービス向けのプロンプトを生成し、Azure OpenAI APIにHTTP POSTリクエストを送信して、再ランキングおよびスコアリングされた旅行先を取得します。

3. **プロンプトの生成 (`generate_prompt` メソッド)**: このメソッドは、ユーザーの好みと旅行先の一覧を含む、Azure OpenAI向けのプロンプトを作成します。このプロンプトにより、モデルは指定された好みに基づいて旅行先を再ランキングし、スコアリングします。

4. **API呼び出し**: この `requests` ライブラリを使ってAzure OpenAI APIエンドポイントにHTTP POSTリクエストを送信します。応答には、再ランキングおよびスコアリングされた旅行先が含まれます。

5. <strong>使用例</strong>: 旅行代理店はユーザーの好みを収集し (たとえば、観光や多様な文化への関心) 、Azure OpenAIサービスを使って、再ランキングおよびスコアリングされた旅行先のおすすめを取得します。

必ず `your_azure_openai_api_key` をご自身のAzure OpenAI APIキーに、 `https://your-endpoint.com/...` をご自身のAzure OpenAIデプロイの実際のエンドポイントURLに置き換えてください。

LLMを再ランキングとスコアリングに活用することで、旅行代理店は顧客によりパーソナライズされ、関連性の高い旅行先を推薦でき、全体的な体験を向上させることができます。

### RAG：プロンプト技法とツールの比較

検索拡張生成 (RAG) は、AIエージェントの開発において、プロンプト技法としてもツールとしても利用できます。この2つの違いを理解すると、プロジェクトでRAGをより効果的に活用できます。

#### プロンプト技法としてのRAG

**概要?**

- プロンプト技法としてのRAGでは、大規模なコーパスやデータベースから関連情報を取得するために、具体的なクエリやプロンプトを作成します。その情報を使って応答やアクションを生成します。

**仕組み:**

1. <strong>プロンプトの作成</strong>: 対象のタスクやユーザーの入力に基づいて、適切に構成されたプロンプトやクエリを作成します。
2. <strong>情報の取得</strong>: プロンプトを使って、既存のナレッジベースやデータセットから関連データを検索します。
3. <strong>応答の生成</strong>: 取得した情報を生成AIモデルと組み合わせて、包括的で一貫性のある応答を作成します。

<strong>旅行代理店の例</strong>:

- ユーザー入力：「パリの美術館に行きたいです。」
- プロンプト：「パリの有名な美術館を探してください。」
- 取得情報：ルーヴル美術館、オルセー美術館などの詳細。
- 生成された応答：「パリの有名な美術館には、ルーヴル美術館、オルセー美術館、ポンピドゥー・センターなどがあります。」

#### ツールとしてのRAG

**概要?**

- ツールとしてのRAGは、情報の取得と生成のプロセスを自動化する統合システムです。クエリごとにプロンプトを手作業で作成しなくても、開発者は複雑なAI機能を簡単に実装できます。

**仕組み:**

1. <strong>統合</strong>: AIエージェントのアーキテクチャにRAGを組み込み、情報の取得と生成のタスクを自動的に処理できるようにします。
2. <strong>自動化</strong>: このツールは、ユーザー入力の受け取りから最終応答の生成までの全プロセスを管理し、各ステップで明示的なプロンプトを必要としません。
3. <strong>効率</strong>: 情報の取得と生成を効率化してエージェントの性能を高め、より迅速で正確な応答を可能にします。

<strong>旅行代理店の例</strong>:

- ユーザー入力：「パリの美術館に行きたいです。」
- RAGツール：美術館に関する情報を自動的に取得し、応答を生成します。
- 生成された応答：「パリの有名な美術館には、ルーヴル美術館、オルセー美術館、ポンピドゥー・センターなどがあります。」

### 比較

| 項目                 | プロンプト技法                                        | ツール                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手動か自動か</strong>| クエリごとに手動でプロンプトを作成する。               | 情報の取得と生成を自動化する。       |
| <strong>制御</strong>            | 情報取得プロセスをより細かく制御できる。             | 情報の取得と生成を効率化し、自動化する。|
| <strong>柔軟性</strong>        | 特定のニーズに合わせてプロンプトをカスタマイズできる。      | 大規模な実装でより効率的。       |
| <strong>複雑さ</strong>         | プロンプトの作成と調整が必要。                  | AIエージェントのアーキテクチャに容易に統合できる。 |

### 実践例

**プロンプト技法の例:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**ツールの例:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### 関連性の評価

関連性の評価は、AIエージェントの性能における重要な要素です。エージェントが取得・生成する情報が適切で、正確かつユーザーにとって有用であることを確認できます。実践例や手法を含め、AIエージェントにおける関連性の評価方法を見ていきましょう。

#### 関連性評価の主な概念

1. <strong>コンテキストの把握</strong>:
   - エージェントは、関連情報を取得・生成するために、ユーザーのクエリのコンテキストを理解する必要があります。
   - 例：「パリでおすすめのレストランは？」とユーザーが尋ねた場合、エージェントは料理の種類や予算など、ユーザーの好みを考慮する必要があります。

2. <strong>正確性</strong>:
   - エージェントが提供する情報は、事実に基づき、最新である必要があります。
   - 例：古い情報や閉店した店ではなく、現在営業中で評価の高いレストランを推薦する。

3. <strong>ユーザーの意図</strong>:
   - エージェントは、最も関連性の高い情報を提供するために、クエリの背後にあるユーザーの意図を推測する必要があります。
   - 例：「手頃な価格のホテル」とユーザーが尋ねた場合、エージェントは料金の安い選択肢を優先する必要があります。

4. <strong>フィードバックループ</strong>:
   - ユーザーのフィードバックを継続的に収集・分析することで、エージェントは関連性の評価プロセスを改善できます。
   - 例：過去のおすすめに対するユーザーの評価やフィードバックを取り入れ、今後の応答を改善する。

#### 関連性を評価する実践的な手法

1. <strong>関連性スコアリング</strong>:
   - 各取得項目について、ユーザーのクエリや好みにどれだけ合致するかに基づいて関連性スコアを割り当てます。
   - 例：

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. <strong>フィルタリングとランキング</strong>:
   - 関連性のない項目を除外し、残った項目を関連性スコアに基づいて順位付けします。
   - 例：

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **自然言語処理 (NLP)**:
   - NLP技術を使ってユーザーのクエリを理解し、関連情報を取得します。
   - 例：

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>ユーザーフィードバックの活用</strong>:
   - 提供したおすすめに対するユーザーのフィードバックを収集し、今後の関連性評価の調整に活用します。
   - 例：

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### 例：旅行代理店における関連性の評価

旅行代理店が旅行のおすすめの関連性を評価する実践例を紹介します。

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### 意図に基づく検索

意図に基づく検索では、ユーザーのクエリの背後にある目的や目標を理解・解釈し、最も関連性が高く有用な情報を取得・生成します。この方法は、単にキーワードを一致させるだけでなく、ユーザーの実際のニーズやコンテキストを把握することに重点を置きます。

#### 意図に基づく検索の主な概念

1. <strong>ユーザーの意図の理解</strong>:
   - ユーザーの意図は、主に情報探索型、ナビゲーション型、取引型の3種類に分類できます。
     - <strong>情報探索型の意図</strong>: ユーザーはトピックに関する情報を求めている (例：「パリでおすすめの美術館は？」).
     - <strong>ナビゲーション型の意図</strong>: ユーザーは特定のウェブサイトやページに移動したい (例：「ルーヴル美術館の公式サイト」).
     - <strong>取引型の意図</strong>: ユーザーは、航空券の予約や商品の購入など、取引を行おうとしている (例：「パリ行きの航空券を予約する」).

2. <strong>コンテキストの把握</strong>:
   - ユーザーのクエリのコンテキストを分析することで、意図を正確に特定できます。これには、過去のやり取り、ユーザーの好み、現在のクエリの具体的な詳細を考慮することが含まれます。

3. **自然言語処理 (NLP)**:
   - NLP技術を用いて、ユーザーが入力した自然言語のクエリを理解・解釈します。これには、エンティティ認識、感情分析、クエリ解析などのタスクが含まれます。

4. <strong>パーソナライズ</strong>:
   - ユーザーの履歴、好み、フィードバックに基づいて検索結果をパーソナライズすると、取得情報の関連性が高まります。

#### 実践例：旅行代理店における意図に基づく検索

意図に基づく検索をどのように実装できるか、旅行代理店を例に見てみましょう。

1. <strong>ユーザーの好みを収集する</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>ユーザーの意図を理解する</strong>

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. <strong>コンテキストを認識する</strong>

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. <strong>検索して結果をパーソナライズする</strong>

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. <strong>使用例</strong>

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. ツールとしてのコード生成

コード生成エージェントはAIモデルを使用してコードを記述・実行し、複雑な問題を解決してタスクを自動化します。

### コード生成エージェント

コード生成エージェントは生成AIモデルを使用してコードを記述・実行します。これらのエージェントは、さまざまなプログラミング言語でコードを生成して実行することで、複雑な問題を解決し、タスクを自動化し、有益な知見を提供できます。

#### 実用的な用途

1. <strong>コードの自動生成</strong>: データ分析、ウェブスクレイピング、機械学習など、特定のタスク用のコードスニペットを生成します。
2. **RAGとしてのSQL**: SQLクエリを使用して、データベースからデータを取得・操作します。
3. <strong>問題解決</strong>: アルゴリズムの最適化やデータの分析など、特定の問題を解決するコードを作成して実行します。

#### 例：データ分析用コード生成エージェント

コード生成エージェントを設計するとします。次のように動作します。

1. <strong>タスク</strong>: データセットを分析して、傾向やパターンを特定する。
2. <strong>手順</strong>:
   - データセットをデータ分析ツールに読み込む。
   - データをフィルタリングおよび集計するSQLクエリを生成する。
   - クエリを実行し、結果を取得する。
   - 結果を使って可視化と知見を生成する。
3. <strong>必要なリソース</strong>: データセット、データ分析ツール、SQL機能へのアクセス。
4. <strong>経験</strong>: 過去の分析結果を利用して、今後の分析の精度と関連性を高める。

### 例：旅行代理店向けコード生成エージェント

この例では、Travel Agentというコード生成エージェントを設計し、コードを生成・実行してユーザーの旅行計画を支援します。このエージェントは、生成AIを使用して旅行の選択肢を取得し、結果をフィルタリングし、旅程をまとめるなどのタスクを処理できます。

#### コード生成エージェントの概要

1. <strong>ユーザーの好みを収集する</strong>: 目的地、旅行日程、予算、興味などのユーザー入力を収集します。
2. <strong>データ取得用のコードを生成する</strong>: フライト、ホテル、観光スポットに関するデータを取得するコードスニペットを生成します。
3. <strong>生成されたコードを実行する</strong>: 生成されたコードを実行して、リアルタイムの情報を取得します。
4. <strong>旅程を作成する</strong>: 取得したデータを、パーソナライズされた旅行計画にまとめます。
5. <strong>フィードバックに基づいて調整する</strong>: ユーザーからのフィードバックを受け取り、必要に応じて結果を改善するためにコードを再生成します。

#### 実装の手順

1. <strong>ユーザーの好みを収集する</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>データ取得用のコードを生成する</strong>

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. <strong>生成されたコードを実行する</strong>

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. <strong>旅程を作成する</strong>

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. <strong>フィードバックに基づいて調整する</strong>

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### 環境認識と推論を活用する

テーブルのスキーマに基づいて、環境認識と推論を活用することで、クエリ生成プロセスを大幅に向上させることができます。

その方法の例を示します。

1. <strong>スキーマを理解する</strong>: システムはテーブルのスキーマを理解し、この情報をクエリ生成の根拠として使用します。
2. <strong>フィードバックに基づいて調整する</strong>: システムはフィードバックに基づいてユーザーの好みを調整し、スキーマ内のどのフィールドを更新する必要があるかを推論します。
3. <strong>クエリを生成して実行する</strong>: 新しい設定に基づいて、システムは更新されたフライトとホテルのデータを取得するクエリを生成し、実行します。

これらの概念を取り入れた更新版のPythonコードの例を以下に示します。

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### 解説 - フィードバックに基づく予約

1. <strong>スキーマの認識</strong>: この `schema` 辞書は、フィードバックに基づいて設定をどのように調整するかを定義します。 `favorites` また `avoid`に対応する調整などのフィールドが含まれています。
2. **設定の調整 (`adjust_based_on_feedback` メソッド)**: このメソッドは、ユーザーからのフィードバックとスキーマに基づいて設定を調整します。
3. **環境に基づく調整 (`adjust_based_on_environment` メソッド)**: このメソッドは、スキーマとフィードバックに基づいて調整内容をカスタマイズします。
4. <strong>クエリの生成と実行</strong>: システムは、調整後の設定に基づいて更新されたフライトとホテルのデータを取得するコードを生成し、これらのクエリの実行をシミュレートします。
5. <strong>旅程の作成</strong>: システムは、新しいフライト、ホテル、観光スポットのデータに基づいて、更新された旅程を作成します。

システムに環境を認識させ、スキーマに基づいて推論させることで、より正確で関連性の高いクエリを生成できます。その結果、旅行のおすすめが改善され、ユーザー体験がよりパーソナライズされます。

### 検索拡張生成としてSQLを利用する (RAG) 手法

SQL (構造化クエリ言語) は、データベースを操作するための強力なツールです。検索拡張生成の一部として使用すると (RAG) アプローチでは、SQLを使ってデータベースから関連データを取得し、AIエージェントの応答やアクションの生成に役立てることができます。旅行エージェントの例を通じて、RAG手法としてSQLをどのように使用できるかを見ていきましょう。

#### 主な概念

1. <strong>データベースとのやり取り</strong>:
   - SQLはデータベースへのクエリ、関連情報の取得、データの操作に使用されます。
   - 例：旅行データベースからフライトの詳細、ホテル情報、観光スポットを取得する。

2. **RAGとの統合**:
   - ユーザーの入力と好みに基づいてSQLクエリを生成します。
   - 取得したデータは、パーソナライズされたおすすめやアクションの生成に使用されます。

3. <strong>動的なクエリ生成</strong>:
   - AIエージェントは、コンテキストとユーザーのニーズに基づいて動的なSQLクエリを生成します。
   - 例：予算、日程、興味に基づいて結果を絞り込むSQLクエリをカスタマイズする。

#### 用途

- <strong>コードの自動生成</strong>: 特定のタスク用のコードスニペットを生成します。
- **RAGとしてのSQL**: SQLクエリを使ってデータを操作します。
- <strong>問題解決</strong>: 問題を解決するコードを作成して実行します。

<strong>例</strong>:
データ分析エージェントの場合：

1. <strong>タスク</strong>: データセットを分析して傾向を見つける。
2. <strong>手順</strong>:
   - データセットを読み込む。
   - データをフィルタリングするSQLクエリを生成する。
   - クエリを実行して結果を取得する。
   - 可視化と知見を生成する。
3. <strong>リソース</strong>: データセットへのアクセス、SQL機能。
4. <strong>経験</strong>: 過去の結果を利用して、今後の分析を改善する。

#### 実践例：旅行エージェントでのSQLの使用

1. <strong>ユーザーの好みを収集する</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQLクエリを生成する**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQLクエリを実行する**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. <strong>おすすめを生成する</strong>

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### SQLクエリの例

1. <strong>フライト検索クエリ</strong>

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. <strong>ホテル検索クエリ</strong>

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. <strong>観光スポット検索クエリ</strong>

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

検索拡張生成の一部としてSQLを活用することで (RAG) 手法を利用するTravel AgentのようなAIエージェントは、関連データを動的に取得して活用し、正確でパーソナライズされたおすすめを提供できます。

### メタ認知の例

メタ認知の実装例を示すために、問題を解決する際に <em>意思決定プロセスを振り返る</em> シンプルなエージェントを作成しましょう。この例では、価格と品質を組み合わせてホテルを選ぶエージェントを構築します。エージェントは自らの推論を評価し、誤りや最適でない選択をした場合には戦略を調整します。

価格と品質の組み合わせに基づいてエージェントがホテルを選ぶ簡単な例を使ってシミュレーションします。エージェントは自らの判断を「振り返り」、それに応じて調整します。

#### メタ認知をどのように示しているか：

1. <strong>最初の判断</strong>: エージェントは品質への影響を考慮せず、最も安いホテルを選びます。
2. <strong>振り返りと評価</strong>: 最初の選択後、エージェントはユーザーのフィードバックを使って、そのホテルが「良くない」選択かどうかを確認します。ホテルの品質が低すぎたと分かった場合、自らの推論を振り返ります。
3. <strong>戦略の調整</strong>: エージェントは振り返りに基づいて戦略を調整し、「最安値」から「highest_quality」へ切り替えることで、今後の反復における意思決定プロセスを改善します。

例を以下に示します。

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### エージェントのメタ認知能力

ここで重要なのは、エージェントが次のことを行える点です。
- 過去の選択と意思決定プロセスを評価する。
- その振り返りに基づいて戦略を調整する。つまり、メタ認知を実践する。

これは、内部フィードバックに基づいて推論プロセスを調整できるシステムを示す、メタ認知の単純な形です。

### まとめ

メタ認知は、AIエージェントの能力を大幅に高められる強力なツールです。メタ認知プロセスを取り入れることで、より知的で、適応性が高く、効率的なエージェントを設計できます。追加のリソースを活用して、AIエージェントにおけるメタ認知の興味深い世界をさらに探求してください。

### メタ認知の設計パターンについて、ほかに質問はありますか？

ぜひ参加してください： [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ほかの学習者と交流し、オフィスアワーに参加して、AIエージェントに関する質問への回答を得ましょう。

## 前のレッスン

[マルチエージェント設計パターン](../08-multi-agent/README.md)

## 次のレッスン

[本番環境でのAIエージェント](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->