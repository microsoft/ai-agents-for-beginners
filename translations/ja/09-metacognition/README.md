[![マルチエージェント設計](../../../translated_images/ja/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_
# AIエージェントにおけるメタ認知

## はじめに

[Pythonノートブック](./code_samples/09-python-agent-framework.ipynb)は、CLIでサインインした状態でFoundryプロジェクト内で実行されます。[コースのセットアップ](../00-course-setup/README.md#verify-your-setup)に従ってください。以下の別の例に表示されているAPIキーは、ノートブックでは必要ありません。

AIエージェントにおけるメタ認知のレッスンへようこそ！この章は、AIエージェントが自らの思考プロセスについてどのように考えることができるのかに興味を持つ初心者向けに設計されています。このレッスンを終える頃には、重要な概念を理解し、AIエージェントの設計にメタ認知を取り入れるための実践的な例を身につけているでしょう。

## 学習目標

このレッスンを完了すると、次のことができるようになります。

1. エージェントの定義における推論ループの意味を理解する。
2. 計画と評価の手法を使って、自己修正するエージェントを支援する。
3. タスクを達成するためにコードを操作できる独自のエージェントを作成する。

## メタ認知の概要

メタ認知とは、自分自身の思考について考えることを含む高次の認知プロセスを指します。AIエージェントにとって、これは自己認識や過去の経験に基づいて、自らの行動を評価し調整できることを意味します。メタ認知、つまり「思考について考えること」は、エージェント型AIシステムの開発において重要な概念です。これには、AIシステムが自身の内部プロセスを認識し、それに応じて自らの振る舞いを監視、調整、適応できることが含まれます。これは、私たちが場の雰囲気を読んだり、問題を見つめたりするときとよく似ています。この自己認識は、AIシステムがより良い判断を下し、誤りを特定し、時間とともにパフォーマンスを向上させるのに役立ちます。これは、チューリングテストや、AIが支配するようになるのかという議論にも再びつながります。

エージェント型AIシステムの文脈では、メタ認知は次のようないくつかの課題への対処に役立ちます。
- 透明性: AIシステムが自らの推論や判断を説明できるようにする。
- 推論: 情報を統合し、適切な判断を下すAIシステムの能力を高める。
- 適応: AIシステムが新しい環境や変化する状況に適応できるようにする。
- 認識: 環境からのデータを認識し解釈するAIシステムの精度を高める。

### メタ認知とは？

メタ認知、つまり「思考について考えること」とは、自身の認知プロセスに対する自己認識と自己調整を伴う高次の認知プロセスです。AIの領域では、メタ認知によってエージェントは自らの戦略や行動を評価して適応できるようになり、問題解決能力や意思決定能力が向上します。メタ認知を理解することで、より知的なだけでなく、より適応性と効率性に優れたAIエージェントを設計できます。真のメタ認知では、AIが自身の推論について明示的に推論する様子が見られるでしょう。

例:「安い便を優先したのは……直行便を見落としているかもしれないので、もう一度確認しよう。」
どのように、あるいはなぜその経路を選んだのかを記録する。
- 前回のユーザーの好みに過度に頼ったために間違えたことに気づき、最終的なおすすめだけでなく、意思決定の戦略も変更する。
- 「ユーザーが『混みすぎ』と言うたびに、特定の観光地を除外するだけでなく、『人気度』順に常にランキングしているなら、『人気の観光地』を選ぶ方法自体に問題があると考えるべきだ」といったパターンを診断する。

### AIエージェントにおけるメタ認知の重要性

メタ認知は、いくつかの理由からAIエージェントの設計において重要な役割を果たします。

![メタ認知の重要性](../../../translated_images/ja/importance-of-metacognition.b381afe9aae352f7.webp)

- 自己省察: エージェントは自身のパフォーマンスを評価し、改善すべき領域を特定できます。
- 適応性: エージェントは過去の経験や変化する環境に基づいて戦略を変更できます。
- エラー修正: エージェントは自律的にエラーを検出して修正できるため、より正確な結果につながります。
- リソース管理: エージェントは行動を計画・評価することで、時間や計算能力などのリソースの使用を最適化できます。

## AIエージェントの構成要素

メタ認知プロセスに踏み込む前に、AIエージェントの基本的な構成要素を理解することが重要です。AIエージェントは通常、次の要素で構成されます。

- ペルソナ: エージェントの性格や特徴。ユーザーとのやり取りの仕方を定めます。
- ツール: エージェントが実行できる能力や機能。
- スキル: エージェントが持つ知識や専門性。

これらの要素が連携して、特定のタスクを実行できる「専門知識の単位」を作り上げます。

<strong>例</strong>:
旅行エージェントを考えてみましょう。旅行エージェントサービスは、休暇を計画するだけでなく、リアルタイムデータや過去の顧客の旅行経験に基づいて経路を調整します。

### 例: 旅行エージェントサービスにおけるメタ認知

AIを活用した旅行エージェントサービスを設計するとします。この「旅行エージェント」は、ユーザーの休暇計画を支援します。メタ認知を取り入れるには、旅行エージェントが自己認識や過去の経験に基づいて自らの行動を評価し、調整する必要があります。メタ認知がどのように役立つかを見てみましょう。

#### 現在のタスク

現在のタスクは、ユーザーのパリ旅行の計画を支援することです。

#### タスクを完了する手順

1. <strong>ユーザーの希望を収集する</strong>: 旅行の日程、予算、興味（例: 博物館、料理、ショッピング）、特別な要件についてユーザーに尋ねます。
2. <strong>情報を取得する</strong>: ユーザーの希望に合った航空便、宿泊施設、観光地、レストランを検索します。
3. <strong>おすすめを作成する</strong>: 航空便の詳細、ホテルの予約、アクティビティの提案を含む、パーソナライズされた旅程を提示します。
4. <strong>フィードバックに基づいて調整する</strong>: おすすめについてユーザーにフィードバックを求め、必要な調整を行います。

#### 必要なリソース

- 航空便とホテルの予約データベースへのアクセス。
- パリの観光地やレストランに関する情報。
- 過去のやり取りで得たユーザーのフィードバックデータ。

#### 経験と自己省察

旅行エージェントはメタ認知を使って自身のパフォーマンスを評価し、過去の経験から学びます。たとえば、次のようになります。

1. <strong>ユーザーのフィードバックを分析する</strong>: 旅行エージェントはユーザーのフィードバックを確認し、どのおすすめが好評で、どれがそうでなかったかを判断します。それに応じて、今後の提案を調整します。
2. <strong>適応性</strong>: ユーザーが以前、混雑した場所が苦手だと伝えていた場合、旅行エージェントは今後、混雑する時間帯に人気の観光地をおすすめするのを避けます。
3. <strong>エラー修正</strong>: 過去の予約で、満室のホテルを提案するなどの誤りがあった場合、旅行エージェントはおすすめを提示する前に、空き状況をより厳密に確認するよう学習します。

#### 開発者向けの実践例

メタ認知を取り入れた旅行エージェントのコードは、簡略化すると次のようになります。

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

- <strong>自己省察</strong>: エージェントは自身のパフォーマンスを分析し、改善すべき領域を特定できます。
- <strong>適応性</strong>: エージェントはフィードバックや変化する状況に基づいて戦略を変更できます。
- <strong>エラー修正</strong>: エージェントは自律的に間違いを検出して修正できます。
- <strong>リソース管理</strong>: エージェントは時間や計算能力などのリソース使用を最適化できます。

メタ認知を取り入れることで、旅行エージェントはよりパーソナライズされた正確な旅行のおすすめを提供でき、ユーザー体験全体を向上させられます。

---

## 2. エージェントにおける計画

計画はAIエージェントの動作における重要な要素です。現在の状態、リソース、起こりうる障害を考慮しながら、目標達成に必要な手順を示します。

### 計画の要素

- <strong>現在のタスク</strong>: タスクを明確に定義する。
- <strong>タスクを完了する手順</strong>: タスクを実行可能な手順に分解する。
- <strong>必要なリソース</strong>: 必要なリソースを特定する。
- <strong>経験</strong>: 過去の経験を計画に活用する。

<strong>例</strong>:
ユーザーの旅行計画を効果的に支援するために、旅行エージェントが行う必要のある手順を見てみましょう。

### 旅行エージェントの手順

1. <strong>ユーザーの希望を収集する</strong>
   - 旅行の日程、予算、興味、特別な要件について、ユーザーに詳細を尋ねます。
   - 例:「いつ旅行する予定ですか？」「予算の範囲はどのくらいですか？」「休暇中にどんなアクティビティを楽しみますか？」

2. <strong>情報を取得する</strong>
   - ユーザーの希望に基づいて、関連する旅行の選択肢を検索します。
   - <strong>航空便</strong>: ユーザーの予算と希望する旅行日程に合う、利用可能な航空便を探します。
   - <strong>宿泊施設</strong>: 立地、価格、設備についてユーザーの希望に合うホテルや貸別荘を探します。
   - <strong>観光地とレストラン</strong>: ユーザーの興味に合った人気の観光地、アクティビティ、食事の選択肢を特定します。

3. <strong>おすすめを作成する</strong>
   - 取得した情報を、パーソナライズされた旅程にまとめます。
   - 航空便の選択肢、ホテルの予約、アクティビティの提案などの詳細を提示し、ユーザーの希望に合わせておすすめを調整します。

4. <strong>旅程をユーザーに提示する</strong>
   - 確認してもらうため、提案した旅程をユーザーと共有します。
   - 例:「パリ旅行の旅程案はこちらです。航空便の詳細、ホテルの予約、おすすめのアクティビティとレストランの一覧が含まれています。ご意見をお聞かせください！」

5. <strong>フィードバックを収集する</strong>
   - 提案した旅程について、ユーザーにフィードバックを求めます。
   - 例:「航空便の選択肢はいかがですか？」「ホテルはご希望に合っていますか？」「追加または削除したいアクティビティはありますか？」

6. <strong>フィードバックに基づいて調整する</strong>
   - ユーザーのフィードバックに基づいて旅程を修正します。
   - ユーザーの希望により合うように、航空便、宿泊施設、アクティビティのおすすめに必要な変更を加えます。

7. <strong>最終確認</strong>
   - 更新した旅程をユーザーに提示し、最終確認を求めます。
   - 例:「フィードバックに基づいて調整しました。更新した旅程はこちらです。すべて問題ないでしょうか？」

8. <strong>予約して確認する</strong>
   - ユーザーが旅程を承認したら、航空便、宿泊施設、事前に計画したアクティビティの予約を進めます。
   - 確認の詳細をユーザーに送信します。

9. <strong>継続的なサポートを提供する</strong>
   - 旅行の前や旅行中に変更や追加の依頼があった場合にユーザーを支援できるよう、対応可能な状態を保ちます。
   - 例:「旅行中にさらにサポートが必要な場合は、いつでもお気軽にご連絡ください！」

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

まず、RAGツールと事前コンテキスト読み込みの違いを理解することから始めましょう。

![RAGとコンテキスト読み込みの比較](../../../translated_images/ja/rag-vs-context.9eae588520c00921.webp)

### 検索拡張生成（RAG）

RAGは検索システムと生成モデルを組み合わせたものです。クエリが送られると、検索システムが外部ソースから関連する文書やデータを取得し、その取得した情報を生成モデルへの入力に加えます。これにより、モデルはより正確で文脈に即した応答を生成できます。

RAGシステムでは、エージェントがナレッジベースから関連情報を取得し、それを使って適切な応答や行動を生成します。

### 修正型RAGのアプローチ

修正型RAGのアプローチでは、RAGの手法を使ってエラーを修正し、AIエージェントの精度を高めることに重点を置きます。これには次の内容が含まれます。

1. <strong>プロンプト技法</strong>: 特定のプロンプトを使い、関連情報を取得するようエージェントを導く。
2. <strong>ツール</strong>: 取得した情報の関連性をエージェントが評価し、正確な応答を生成できるようにするアルゴリズムや仕組みを実装する。
3. <strong>評価</strong>: エージェントのパフォーマンスを継続的に評価し、精度と効率を高めるために調整する。

#### 例: 検索エージェントにおける修正型RAG

ユーザーのクエリに答えるためにウェブから情報を取得する検索エージェントを考えてみましょう。修正型RAGのアプローチには、次の内容が含まれる可能性があります。

1. <strong>プロンプト技法</strong>: ユーザーの入力に基づいて検索クエリを作成する。
2. <strong>ツール</strong>: 自然言語処理と機械学習のアルゴリズムを使って検索結果をランク付けし、絞り込む。
3. <strong>評価</strong>: ユーザーのフィードバックを分析し、取得した情報の不正確な点を特定して修正する。

### 旅行エージェントにおける修正型RAG

修正型RAG（検索拡張生成）は、不正確な点を修正しながら情報を取得・生成するAIの能力を高めます。旅行エージェントが修正型RAGのアプローチを使って、より正確で関連性の高い旅行のおすすめを提供する方法を見てみましょう。

次の内容が含まれます。

- **プロンプト技法:** 特定のプロンプトを使い、関連情報を取得するようエージェントを導く。
- **ツール:** 取得した情報の関連性をエージェントが評価し、正確な応答を生成できるようにするアルゴリズムや仕組みを実装する。
- **評価:** エージェントのパフォーマンスを継続的に評価し、精度と効率を高めるために調整する。

#### 旅行エージェントに修正型RAGを実装する手順

1. <strong>最初のユーザーとのやり取り</strong>
   - 旅行エージェントは、目的地、旅行日程、予算、興味など、ユーザーの初期の希望を収集します。
   - 例:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. <strong>情報の取得</strong>
   - 旅行エージェントは、ユーザーの希望に基づいて航空便、宿泊施設、観光地、レストランの情報を取得します。
   - 例:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>最初のおすすめを作成する</strong>
   - 旅行エージェントは、取得した情報を使ってパーソナライズされた旅程を作成します。
   - 例:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>ユーザーのフィードバックを収集する</strong>
   - 旅行エージェントは、最初のおすすめについてユーザーにフィードバックを求めます。
   - 例:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **修正型RAGのプロセス**
   - <strong>プロンプト技法</strong>: 旅行エージェントはユーザーのフィードバックに基づいて新しい検索クエリを作成します。
     - 例:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>ツール</strong>: 旅行エージェントはアルゴリズムを使って新しい検索結果をランク付けし、絞り込みます。ユーザーのフィードバックに基づく関連性を重視します。
     - 例:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>評価</strong>: 旅行エージェントはユーザーのフィードバックを分析し、必要な調整を行って、おすすめの関連性と正確性を継続的に評価します。
     - 例:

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

旅行エージェントに修正型RAGのアプローチを取り入れた、簡略化したPythonコードの例を示します。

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

### 先行コンテキスト読み込み

先行コンテキスト読み込みでは、クエリを処理する前に、関連するコンテキストや背景情報をモデルに読み込みます。これにより、モデルは最初からこの情報を利用できるため、処理中に追加データを取得する必要なく、より多くの情報に基づいた応答を生成できます。

Pythonで旅行代理店アプリケーションに先行コンテキスト読み込みを適用した場合の簡単な例を示します。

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

#### 説明

1. **初期化（`__init__` メソッド）**: `TravelAgent` クラスは、パリ、東京、ニューヨーク、シドニーなどの人気の旅行先に関する情報を含む辞書を事前に読み込みます。この辞書には、各旅行先の国、通貨、言語、主な観光名所などの詳細が含まれています。

2. **情報の取得（`get_destination_info` メソッド）**: ユーザーが特定の旅行先について問い合わせると、`get_destination_info` メソッドは事前に読み込まれたコンテキスト辞書から関連情報を取得します。

コンテキストを事前に読み込むことで、旅行代理店アプリケーションはリアルタイムで外部ソースから情報を取得する必要なく、ユーザーからの問い合わせにすばやく応答できます。これにより、アプリケーションの効率と応答性が向上します。

### 反復の前に目標を設定して計画を立ち上げる

目標を設定して計画を立ち上げるには、明確な目的または目標とする成果を念頭に置いて開始します。あらかじめこの目標を定義しておくことで、モデルは反復プロセス全体を通じて目標を指針として利用できます。これにより、各反復で望ましい成果の達成に近づけるようになり、プロセスの効率と焦点が向上します。

Pythonで旅行代理店向けの旅行計画を反復の前に目標を設定して立ち上げる例を示します。

### シナリオ

旅行代理店は、顧客向けにカスタマイズした休暇を計画したいと考えています。目標は、顧客の好みと予算に基づいて、顧客の満足度を最大化する旅行日程を作成することです。

### 手順

1. 顧客の好みと予算を定義します。
2. これらの好みに基づいて初期計画を立ち上げます。
3. 顧客の満足度を最大化するように計画を改善しながら反復します。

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

#### コードの説明

1. **初期化（`__init__` メソッド）**: `TravelAgent` クラスは、名前、費用、アクティビティの種類などの属性を持つ候補の旅行先リストで初期化されます。

2. **計画の立ち上げ（`bootstrap_plan` メソッド）**: このメソッドは、顧客の好みと予算に基づいて初期の旅行計画を作成します。旅行先のリストを反復処理し、顧客の好みに合い、予算内に収まる場合は計画に追加します。

3. **好みの照合（`match_preferences` メソッド）**: このメソッドは、旅行先が顧客の好みに合うかどうかを確認します。

4. **計画の反復（`iterate_plan` メソッド）**: このメソッドは、顧客の好みと予算の制約を考慮し、計画内の各旅行先をより適した候補に置き換えようとすることで、初期計画を改善します。

5. **費用の計算（`calculate_cost` メソッド）**: このメソッドは、新しい旅行先を追加する可能性も考慮して、現在の計画の合計費用を計算します。

#### 使用例

- <strong>初期計画</strong>: 旅行代理店は、観光を希望する顧客の好みと2,000ドルの予算に基づいて初期計画を作成します。
- <strong>改善された計画</strong>: 旅行代理店は、顧客の好みと予算を最適化するように計画を反復します。

明確な目標（例: 顧客満足度の最大化）を設定して計画を立ち上げ、計画を改善するために反復することで、旅行代理店は顧客向けにカスタマイズされ、最適化された旅行日程を作成できます。このアプローチにより、旅行計画は最初から顧客の好みと予算に沿ったものとなり、反復のたびに改善されます。

### LLMを活用した再ランキングとスコアリング

大規模言語モデル（LLM）は、取得したドキュメントや生成した応答の関連性と品質を評価することで、再ランキングとスコアリングに使用できます。仕組みは次のとおりです。

**検索:** 最初の検索ステップでは、クエリに基づいて候補となるドキュメントまたは応答のセットを取得します。

**再ランキング:** LLMはこれらの候補を評価し、関連性と品質に基づいて再ランキングします。このステップにより、最も関連性が高く品質の高い情報が最初に提示されます。

**スコアリング:** LLMは各候補にスコアを割り当て、その関連性と品質を示します。これにより、ユーザーに最適な応答またはドキュメントを選択しやすくなります。

再ランキングとスコアリングにLLMを活用することで、システムはより正確でコンテキストに即した情報を提供でき、ユーザー体験全体の向上につながります。

Pythonで旅行代理店が大規模言語モデル（LLM）を使用し、ユーザーの好みに基づいて旅行先を再ランキングし、スコアリングする例を示します。

#### シナリオ - 好みに基づく旅行

旅行代理店は、顧客の好みに基づいて最適な旅行先を推薦したいと考えています。LLMは旅行先の再ランキングとスコアリングを支援し、最も関連性の高い選択肢が提示されるようにします。

#### 手順:

1. ユーザーの好みを収集します。
2. 旅行先の候補リストを取得します。
3. LLMを使用して、ユーザーの好みに基づいて旅行先を再ランキングし、スコアリングします。

以前の例をAzure OpenAI Servicesを使用するように更新する方法を示します。

#### 要件

1. Azureサブスクリプションが必要です。
2. Azure OpenAIリソースを作成し、APIキーを取得します。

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

#### コードの説明 - Preference Booker

1. <strong>初期化</strong>: `TravelAgent` クラスは、名前や説明などの属性を持つ旅行先の候補リストで初期化されます。

2. **おすすめの取得（`get_recommendations` メソッド）**: このメソッドはユーザーの好みに基づいてAzure OpenAIサービス用のプロンプトを生成し、Azure OpenAI APIにHTTP POSTリクエストを送信して、再ランキングされスコアリングされた旅行先を取得します。

3. **プロンプトの生成（`generate_prompt` メソッド）**: このメソッドは、ユーザーの好みと旅行先のリストを含むAzure OpenAI向けのプロンプトを作成します。このプロンプトは、提示された好みに基づいて旅行先を再ランキングし、スコアリングするようモデルを導きます。

4. **API呼び出し**: `requests` ライブラリを使用して、Azure OpenAI APIエンドポイントにHTTP POSTリクエストを送信します。応答には、再ランキングされスコアリングされた旅行先が含まれます。

5. <strong>使用例</strong>: 旅行代理店はユーザーの好み（例: 観光や多様な文化への関心）を収集し、Azure OpenAIサービスを使用して、旅行先のおすすめを再ランキングおよびスコアリングします。

`your_azure_openai_api_key` は実際のAzure OpenAI APIキーに、`https://your-endpoint.com/...` はAzure OpenAIデプロイの実際のエンドポイントURLに置き換えてください。

LLMを再ランキングとスコアリングに活用することで、旅行代理店は顧客に、よりパーソナライズされた関連性の高い旅行先を推薦し、体験全体を向上させることができます。

### RAG: プロンプト手法とツール

検索拡張生成（RAG）は、AIエージェントの開発において、プロンプト手法としてもツールとしても利用できます。この2つの違いを理解することで、プロジェクトでRAGをより効果的に活用できます。

#### プロンプト手法としてのRAG

**これは何ですか?**

- プロンプト手法としてのRAGでは、大規模なコーパスやデータベースから関連情報を取得するために、具体的なクエリやプロンプトを作成します。その情報は応答やアクションの生成に使用されます。

**仕組み:**

1. <strong>プロンプトの作成</strong>: 実行するタスクやユーザーの入力に基づいて、適切に構成されたプロンプトやクエリを作成します。
2. <strong>情報の取得</strong>: プロンプトを使用して、既存のナレッジベースやデータセットから関連データを検索します。
3. <strong>応答の生成</strong>: 取得した情報を生成AIモデルと組み合わせて、包括的で一貫性のある応答を作成します。

<strong>旅行代理店での例</strong>:

- ユーザー入力: "パリの美術館を訪れたいです。"
- プロンプト: "パリのおすすめの美術館を探してください。"
- 取得した情報: ルーヴル美術館、オルセー美術館などに関する詳細。
- 生成された応答: "パリのおすすめの美術館はこちらです: ルーヴル美術館、オルセー美術館、ポンピドゥー・センター。"

#### ツールとしてのRAG

**これは何ですか?**

- ツールとしてのRAGは、情報の取得と生成のプロセスを自動化する統合システムです。各クエリに対するプロンプトを手作業で作成せずに、開発者が複雑なAI機能を実装しやすくなります。

**仕組み:**

1. <strong>統合</strong>: RAGをAIエージェントのアーキテクチャに組み込み、取得と生成のタスクを自動的に処理できるようにします。
2. <strong>自動化</strong>: ツールはユーザー入力の受け取りから最終応答の生成まで、各ステップで明示的なプロンプトを必要とせずに、プロセス全体を管理します。
3. <strong>効率性</strong>: 情報の取得と生成のプロセスを効率化してエージェントのパフォーマンスを向上させ、より迅速で正確な応答を可能にします。

<strong>旅行代理店での例</strong>:

- ユーザー入力: "パリの美術館を訪れたいです。"
- RAGツール: 美術館に関する情報を自動的に取得し、応答を生成します。
- 生成された応答: "パリのおすすめの美術館はこちらです: ルーヴル美術館、オルセー美術館、ポンピドゥー・センター。"

### 比較

| 観点                 | プロンプト手法                                        | ツール                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手動と自動</strong>| クエリごとに手動でプロンプトを作成します。               | 情報の取得と生成を自動化します。       |
| <strong>制御</strong>            | 情報取得のプロセスをより細かく制御できます。             | 情報の取得と生成を効率化し、自動化します。|
| <strong>柔軟性</strong>        | 特定のニーズに合わせてプロンプトをカスタマイズできます。      | 大規模な実装において、より効率的です。       |
| <strong>複雑さ</strong>         | プロンプトの作成と調整が必要です。                  | AIエージェントのアーキテクチャに簡単に統合できます。 |

### 実践例

**プロンプト手法の例:**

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

関連性の評価は、AIエージェントのパフォーマンスにおける重要な要素です。エージェントが取得および生成する情報が、ユーザーにとって適切で、正確かつ有用であることを確保します。実践例や手法も交えながら、AIエージェントの関連性を評価する方法を見ていきましょう。

#### 関連性評価の主要な概念

1. <strong>コンテキストの認識</strong>:
   - エージェントは、関連情報を取得して生成するために、ユーザーのクエリのコンテキストを理解する必要があります。
   - 例: ユーザーが「パリでおすすめのレストラン」を尋ねた場合、エージェントは料理の種類や予算など、ユーザーの好みを考慮する必要があります。

2. <strong>正確性</strong>:
   - エージェントが提供する情報は、事実に基づいて正確で、最新である必要があります。
   - 例: 古い情報や閉店した店ではなく、現在営業中で評判の良いレストランをおすすめする。

3. <strong>ユーザーの意図</strong>:
   - 最も関連性の高い情報を提供するために、エージェントはクエリの背後にあるユーザーの意図を推測する必要があります。
   - 例: ユーザーが「手頃な価格のホテル」を尋ねた場合、エージェントは低価格の選択肢を優先する必要があります。

4. <strong>フィードバックループ</strong>:
   - ユーザーからのフィードバックを継続的に収集して分析することで、エージェントは関連性の評価プロセスを改善できます。
   - 例: 過去のおすすめに対するユーザーの評価やフィードバックを反映し、今後の応答を改善する。

#### 関連性を評価する実践的な手法

1. <strong>関連性スコアリング</strong>:
   - ユーザーのクエリや好みにどれだけ合致するかに基づいて、取得した各項目に関連性スコアを割り当てます。
   - 例:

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
   - 関連性のない項目を除外し、残りの項目を関連性スコアに基づいてランキングします。
   - 例:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **自然言語処理（NLP）**:
   - NLP技術を使用してユーザーのクエリを理解し、関連情報を取得します。
   - 例:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>ユーザーフィードバックの統合</strong>:
   - 提供したおすすめに対するユーザーのフィードバックを収集し、今後の関連性評価の調整に利用します。
   - 例:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### 例: 旅行代理店における関連性の評価

旅行代理店が旅行先のおすすめの関連性を評価する実践例を示します。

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

意図に基づく検索では、ユーザーのクエリの背後にある目的や目標を理解して解釈し、最も関連性が高く有用な情報を取得および生成します。このアプローチは単純なキーワード照合にとどまらず、ユーザーの実際のニーズとコンテキストの把握に重点を置きます。

#### 意図に基づく検索の主要な概念

1. <strong>ユーザーの意図の理解</strong>:
   - ユーザーの意図は、情報収集型、ナビゲーション型、取引型の3つに大別できます。
     - <strong>情報収集型の意図</strong>: ユーザーはあるトピックについて情報を求めています（例: 「パリでおすすめの美術館はどこですか?」）。
     - <strong>ナビゲーション型の意図</strong>: ユーザーは特定のウェブサイトやページに移動したいと考えています（例: 「ルーヴル美術館の公式ウェブサイト」）。
     - <strong>取引型の意図</strong>: ユーザーは、航空券の予約や商品の購入などの取引を行おうとしています（例: 「パリ行きの航空券を予約する」）。

2. <strong>コンテキストの認識</strong>:
   - ユーザーのクエリのコンテキストを分析することで、意図を正確に特定しやすくなります。これには、過去のやり取り、ユーザーの好み、現在のクエリの具体的な詳細を考慮することが含まれます。

3. **自然言語処理（NLP）**:
   - NLP技術を使用して、ユーザーが入力した自然言語のクエリを理解し、解釈します。これには、エンティティ認識、感情分析、クエリの解析などが含まれます。

4. <strong>パーソナライズ</strong>:
   - ユーザーの履歴、好み、フィードバックに基づいて検索結果をパーソナライズすることで、取得情報の関連性が高まります。

#### 実践例: 旅行代理店における意図に基づく検索

旅行代理店を例に、意図に基づく検索の実装方法を見てみましょう。

1. <strong>ユーザーの好みの収集</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>ユーザーの意図の理解</strong>

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. <strong>コンテキストの認識</strong>

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. <strong>検索と結果のパーソナライズ</strong>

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

コード生成エージェントは、AIモデルを使ってコードを記述・実行し、複雑な問題を解決したり、タスクを自動化したりします。

### コード生成エージェント

コード生成エージェントは、生成AIモデルを使ってコードを記述・実行します。これらのエージェントは、さまざまなプログラミング言語でコードを生成して実行することで、複雑な問題を解決し、タスクを自動化し、貴重な知見を提供できます。

#### 実用的な用途

1. <strong>自動コード生成</strong>: データ分析、ウェブスクレイピング、機械学習など、特定のタスク用のコードスニペットを生成します。
2. **RAGとしてのSQL**: SQLクエリを使用して、データベースからデータを取得、操作します。
3. <strong>問題解決</strong>: アルゴリズムの最適化やデータ分析など、特定の問題を解決するためのコードを作成して実行します。

#### 例: データ分析用のコード生成エージェント

コード生成エージェントを設計するとします。次のように動作します。

1. <strong>タスク</strong>: データセットを分析して、傾向やパターンを特定します。
2. <strong>手順</strong>:
   - データセットをデータ分析ツールに読み込みます。
   - データをフィルターし、集計するためのSQLクエリを生成します。
   - クエリを実行して、結果を取得します。
   - 結果を使用して、視覚化と知見を生成します。
3. <strong>必要なリソース</strong>: データセット、データ分析ツール、SQL機能へのアクセス。
4. <strong>経験</strong>: 過去の分析結果を使用して、今後の分析の精度と関連性を高めます。

### 例: 旅行代理店向けのコード生成エージェント

この例では、Travel Agentというコード生成エージェントを設計し、コードを生成・実行してユーザーの旅行計画を支援します。このエージェントは、生成AIを使用して旅行の選択肢を取得し、結果をフィルターし、旅程をまとめるなどのタスクを処理できます。

#### コード生成エージェントの概要

1. <strong>ユーザーの好みの収集</strong>: 目的地、旅行日程、予算、興味などのユーザー入力を収集します。
2. <strong>データ取得用コードの生成</strong>: フライト、ホテル、観光地に関するデータを取得するコードスニペットを生成します。
3. <strong>生成されたコードの実行</strong>: 生成されたコードを実行して、リアルタイムの情報を取得します。
4. <strong>旅程の生成</strong>: 取得したデータをまとめて、パーソナライズされた旅行計画を作成します。
5. <strong>フィードバックに基づく調整</strong>: ユーザーのフィードバックを受け取り、必要に応じてコードを再生成して結果を調整します。

#### 実装手順

1. <strong>ユーザーの好みの収集</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>データ取得用コードの生成</strong>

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

3. <strong>生成されたコードの実行</strong>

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

4. <strong>旅程の生成</strong>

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

5. <strong>フィードバックに基づく調整</strong>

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

### 環境認識と推論の活用

テーブルのスキーマに基づくことで、環境認識と推論を活用し、クエリ生成プロセスを実際に強化できます。

その方法の例を以下に示します。

1. <strong>スキーマの理解</strong>: システムはテーブルのスキーマを理解し、この情報を利用してクエリ生成の根拠とします。
2. <strong>フィードバックに基づく調整</strong>: システムはフィードバックに基づいてユーザーの好みを調整し、スキーマ内のどのフィールドを更新すべきかを推論します。
3. <strong>クエリの生成と実行</strong>: システムは新しい好みに基づいて、更新されたフライトとホテルのデータを取得するクエリを生成し、実行します。

これらの概念を取り入れた更新版のPythonコードの例を示します。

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

#### 説明 - フィードバックに基づく予約

1. <strong>スキーマの認識</strong>: `schema` ディクショナリは、フィードバックに基づいて好みをどのように調整するかを定義します。`favorites` や `avoid` などのフィールドと、それに対応する調整内容が含まれています。
2. **好みの調整 (`adjust_based_on_feedback` メソッド)**: このメソッドは、ユーザーのフィードバックとスキーマに基づいて好みを調整します。
3. **環境に基づく調整 (`adjust_based_on_environment` メソッド)**: このメソッドは、スキーマとフィードバックに基づいて調整内容をカスタマイズします。
4. <strong>クエリの生成と実行</strong>: システムは調整後の好みに基づいて、更新されたフライトとホテルのデータを取得するコードを生成し、これらのクエリの実行をシミュレートします。
5. <strong>旅程の生成</strong>: システムは、新しいフライト、ホテル、観光地のデータに基づいて更新された旅程を作成します。

システムに環境を認識させ、スキーマに基づく推論を行わせることで、より正確で関連性の高いクエリを生成できます。その結果、より適切な旅行のおすすめと、さらにパーソナライズされたユーザー体験が得られます。

### 検索拡張生成 (RAG) 手法としてのSQLの使用

SQL (Structured Query Language) は、データベースを操作するための強力なツールです。検索拡張生成 (RAG) アプローチの一部として使用すると、SQLはデータベースから関連データを取得し、AIエージェントの応答やアクションの生成に役立てることができます。Travel AgentのコンテキストでSQLをRAG手法として使用する方法を見てみましょう。

#### 主な概念

1. <strong>データベースとのやり取り</strong>:
   - SQLを使用してデータベースにクエリを実行し、関連情報を取得してデータを操作します。
   - 例: 旅行データベースからフライトの詳細、ホテル情報、観光地を取得します。

2. **RAGとの統合**:
   - ユーザーの入力と好みに基づいてSQLクエリを生成します。
   - 取得したデータを使用して、パーソナライズされたおすすめやアクションを生成します。

3. <strong>動的なクエリ生成</strong>:
   - AIエージェントは、コンテキストとユーザーのニーズに基づいて動的なSQLクエリを生成します。
   - 例: 予算、日程、興味に基づいて結果を絞り込むようにSQLクエリをカスタマイズします。

#### 用途

- <strong>自動コード生成</strong>: 特定のタスク用のコードスニペットを生成します。
- **RAGとしてのSQL**: SQLクエリを使用してデータを操作します。
- <strong>問題解決</strong>: 問題を解決するためのコードを作成して実行します。

<strong>例</strong>:
データ分析エージェント:

1. <strong>タスク</strong>: データセットを分析して傾向を見つけます。
2. <strong>手順</strong>:
   - データセットを読み込みます。
   - データをフィルターするSQLクエリを生成します。
   - クエリを実行して結果を取得します。
   - 視覚化と知見を生成します。
3. <strong>リソース</strong>: データセットへのアクセス、SQL機能。
4. <strong>経験</strong>: 過去の結果を使用して、今後の分析を改善します。

#### 実践例: Travel AgentでのSQLの使用

1. <strong>ユーザーの好みの収集</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQLクエリの生成**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQLクエリの実行**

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

4. <strong>おすすめの生成</strong>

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

1. <strong>フライトのクエリ</strong>

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. <strong>ホテルのクエリ</strong>

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. <strong>観光地のクエリ</strong>

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

SQLを検索拡張生成 (RAG) 手法の一部として活用することで、Travel AgentのようなAIエージェントは関連データを動的に取得・活用し、正確でパーソナライズされたおすすめを提供できます。

### メタ認知の例

メタ認知の実装例を示すために、問題を解決しながら <em>意思決定プロセスを振り返る</em> シンプルなエージェントを作成してみましょう。この例では、エージェントがホテルの選択を最適化しようとする一方で、自身の推論を評価し、誤りや最適でない選択をしたときに戦略を調整するシステムを構築します。

価格と品質を組み合わせてホテルを選択する基本的な例を使ってシミュレートします。エージェントは自身の決定を「振り返り」、それに応じて調整します。

#### これがメタ認知を示す仕組み:

1. <strong>初期判断</strong>: エージェントは、品質への影響を理解せずに最も安いホテルを選びます。
2. <strong>振り返りと評価</strong>: 最初に選択した後、エージェントはユーザーのフィードバックを使って、そのホテルが「悪い」選択だったかどうかを確認します。ホテルの品質が低すぎたと判断した場合、自身の推論を振り返ります。
3. <strong>戦略の調整</strong>: エージェントは振り返りに基づいて戦略を調整し、「最安」から「最高品質」に切り替えることで、その後の反復処理における意思決定プロセスを改善します。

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

ここで重要なのは、エージェントが次のことを行う能力です。
- 過去の選択と意思決定プロセスを評価する。
- その振り返りに基づいて戦略を調整する。つまり、メタ認知を実践する。

これは、内部フィードバックに基づいて推論プロセスを調整できるシステムによる、シンプルな形のメタ認知です。

### まとめ

メタ認知は、AIエージェントの能力を大幅に高められる強力なツールです。メタ認知プロセスを取り入れることで、より知的で、適応性が高く、効率的なエージェントを設計できます。追加のリソースを活用して、AIエージェントにおけるメタ認知の興味深い世界をさらに探求してください。

### メタ認知の設計パターンについて、さらに質問がありますか?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) に参加して、他の学習者と交流し、オフィスアワーに参加して、AIエージェントに関する質問への回答を得ましょう。

## 前のレッスン

[マルチエージェント設計パターン](../08-multi-agent/README.md)

## 次のレッスン

[本番環境のAIエージェント](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->