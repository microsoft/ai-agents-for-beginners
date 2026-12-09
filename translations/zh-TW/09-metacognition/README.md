[![多代理程式設計](../../../translated_images/zh-TW/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(點擊上方圖片觀看本課程影片)_
# AI 代理程式中的後設認知

## 簡介

[Python 筆記本](./code_samples/09-python-agent-framework.ipynb)會在 Foundry 專案中使用您的 CLI 登入資訊執行。請按照[課程設定](../00-course-setup/README.md#verify-your-setup)操作；下方另一個範例中顯示的 API 金鑰不適用於此筆記本。

歡迎來到 AI 代理程式後設認知課程！本章專為好奇 AI 代理程式如何思考自身思考過程的初學者設計。完成本課程後，您將了解重要概念，並掌握實用範例，將後設認知應用於 AI 代理程式設計。

## 學習目標

完成本課程後，您將能夠：

1. 了解代理程式定義中推理迴圈的意涵。
2. 運用規劃和評估技巧，協助代理程式自我修正。
3. 建立能夠操作程式碼以完成任務的自有代理程式。

## 後設認知簡介

後設認知是指涉及思考自身思考的高階認知過程。對 AI 代理程式而言，這表示能夠根據自我覺察和過往經驗評估並調整行動。後設認知，也就是「思考思考」，是代理型 AI 系統發展中的重要概念。這包括讓 AI 系統覺察自身內部過程，並能監控、調節及相應調整自身行為。就像我們察言觀色或思考問題時一樣。這種自我覺察能幫助 AI 系統做出更好的決策、找出錯誤，並隨時間提升效能——再次連結到圖靈測試，以及 AI 是否會接管一切的辯論。

在代理型 AI 系統中，後設認知有助於因應幾項挑戰，例如：
- 透明度：確保 AI 系統能解釋其推理和決策。
- 推理：提升 AI 系統綜合資訊並做出合理決策的能力。
- 適應：讓 AI 系統能因應新環境和不斷變化的情況進行調整。
- 感知：提升 AI 系統辨識和解讀環境資料的準確度。

### 什麼是後設認知？

後設認知，也就是「思考思考」，是一種涉及自我覺察和自我調節認知過程的高階認知過程。在 AI 領域，後設認知讓代理程式能評估並調整策略和行動，進而提升解決問題和決策的能力。了解後設認知後，您便能設計出不只更聰明，也更能適應且更有效率的 AI 代理程式。真正的後設認知，是指看到 AI 明確地推理自身的推理過程。

範例：「我優先選了較便宜的航班，因為……我可能漏掉了直飛航班，讓我再確認一次。」
記錄自己如何或為何選擇特定路線。
- 注意到自己因過度依賴上次的使用者偏好而犯錯，因此修改決策策略，而不只是調整最終建議。
- 診斷諸如「每當我看到使用者提到『太擁擠』，我不應只移除某些景點，也應反思如果我總是按人氣排序，那麼我挑選『熱門景點』的方法就有缺陷」這類模式。

### 後設認知對 AI 代理程式的重要性

後設認知在 AI 代理程式設計中扮演關鍵角色，原因如下：

![後設認知的重要性](../../../translated_images/zh-TW/importance-of-metacognition.b381afe9aae352f7.webp)

- 自我反思：代理程式可以評估自身表現並找出需要改進的地方。
- 適應能力：代理程式可以根據過往經驗和不斷變化的環境調整策略。
- 錯誤修正：代理程式可以自主偵測並修正錯誤，進而產生更準確的結果。
- 資源管理：代理程式可以透過規劃和評估行動，最佳化資源的使用，例如時間和運算能力。

## AI 代理程式的組成部分

在深入探討後設認知過程之前，務必先了解 AI 代理程式的基本組成部分。AI 代理程式通常包含：

- 角色設定：定義代理程式如何與使用者互動的個性和特徵。
- 工具：代理程式能執行的能力和功能。
- 技能：代理程式具備的知識和專業能力。

這些組成部分共同構成一個能執行特定任務的「專業能力單位」。

<strong>範例</strong>：
想像一個旅行代理服務，它不只會規劃您的假期，也會根據即時資料和過往顧客旅程經驗調整行程。

### 範例：旅行代理服務中的後設認知

想像您正在設計一個由 AI 驅動的旅行代理服務。這個名為「Travel Agent」的代理程式會協助使用者規劃假期。若要融入後設認知，Travel Agent 就需要根據自我覺察和過往經驗評估並調整行動。以下說明後設認知可能發揮的作用：

#### 目前任務

目前的任務是協助使用者規劃巴黎之旅。

#### 完成任務的步驟

1. <strong>蒐集使用者偏好</strong>：詢問使用者的旅遊日期、預算、興趣（例如博物館、美食、購物）及任何特殊需求。
2. <strong>擷取資訊</strong>：搜尋符合使用者偏好的航班選項、住宿、景點和餐廳。
3. <strong>產生建議</strong>：提供個人化行程，包含航班詳細資訊、飯店預訂和建議活動。
4. <strong>根據回饋調整</strong>：詢問使用者對建議的意見，並進行必要的調整。

#### 所需資源

- 航班和飯店預訂資料庫的存取權。
- 巴黎景點和餐廳的資訊。
- 過往互動中的使用者回饋資料。

#### 經驗與自我反思

Travel Agent 會運用後設認知評估自身表現，並從過往經驗中學習。例如：

1. <strong>分析使用者回饋</strong>：Travel Agent 會檢視使用者回饋，判斷哪些建議受到好評、哪些沒有，並據此調整未來的建議。
2. <strong>適應能力</strong>：如果使用者之前曾表示不喜歡人潮擁擠的地方，Travel Agent 之後就會避免在尖峰時段推薦熱門觀光景點。
3. <strong>錯誤修正</strong>：如果 Travel Agent 過去曾犯過錯誤，例如推薦已客滿的飯店，就會學著在提出建議前更嚴謹地確認空房狀況。

#### 實用的開發人員範例

以下是融入後設認知時，Travel Agent 程式碼的簡化範例：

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

#### 後設認知為何重要

- <strong>自我反思</strong>：代理程式可以分析自身表現並找出需要改進的地方。
- <strong>適應能力</strong>：代理程式可以根據回饋和不斷變化的情況調整策略。
- <strong>錯誤修正</strong>：代理程式可以自主偵測並修正錯誤。
- <strong>資源管理</strong>：代理程式可以最佳化資源使用，例如時間和運算能力。

融入後設認知後，Travel Agent 能提供更個人化且準確的旅遊建議，提升整體使用者體驗。

---

## 2. 代理程式的規劃

規劃是 AI 代理程式行為的重要組成部分。這包括列出達成目標所需的步驟，並考量目前狀態、資源及可能遇到的障礙。

### 規劃要素

- <strong>目前任務</strong>：清楚定義任務。
- <strong>完成任務的步驟</strong>：將任務拆解成可管理的步驟。
- <strong>所需資源</strong>：確認必要的資源。
- <strong>經驗</strong>：運用過往經驗來協助規劃。

<strong>範例</strong>：
以下是 Travel Agent 為了有效協助使用者規劃旅程所需採取的步驟：

### Travel Agent 的步驟

1. <strong>蒐集使用者偏好</strong>
   - 詢問使用者的旅遊日期、預算、興趣及任何特殊需求。
   - 範例：「您預計什麼時候出發？」、「您的預算範圍是多少？」、「您度假時喜歡哪些活動？」

2. <strong>擷取資訊</strong>
   - 根據使用者偏好搜尋相關的旅遊選項。
   - <strong>航班</strong>：尋找符合使用者預算和偏好旅遊日期的可用航班。
   - <strong>住宿</strong>：尋找符合使用者對地點、價格和設施偏好的飯店或租賃房源。
   - <strong>景點和餐廳</strong>：找出符合使用者興趣的熱門景點、活動和餐飲選擇。

3. <strong>產生建議</strong>
   - 將擷取的資訊整理成個人化行程。
   - 提供航班選項、飯店預訂和建議活動等詳細資訊，並確保建議符合使用者的偏好。

4. <strong>向使用者呈現行程</strong>
   - 將擬定的行程提供給使用者檢視。
   - 範例：「以下是為您規劃的巴黎之旅行程，其中包含航班詳細資訊、飯店預訂，以及建議活動和餐廳清單。請告訴我您的想法！」

5. <strong>蒐集回饋</strong>
   - 詢問使用者對擬定行程的意見。
   - 範例：「您喜歡這些航班選項嗎？」、「這間飯店符合您的需求嗎？」、「有沒有想新增或移除的活動？」

6. <strong>根據回饋調整</strong>
   - 根據使用者回饋修改行程。
   - 對航班、住宿和活動建議進行必要調整，使其更符合使用者偏好。

7. <strong>最終確認</strong>
   - 將更新後的行程提供給使用者進行最終確認。
   - 範例：「我已根據您的回饋進行調整。以下是更新後的行程，您覺得一切都合適嗎？」

8. <strong>預訂並確認</strong>
   - 使用者核准行程後，就著手預訂航班、住宿及任何事先安排好的活動。
   - 將確認詳細資訊傳送給使用者。

9. <strong>提供持續支援</strong>
   - 在使用者旅程開始前和旅途中，隨時協助處理任何變更或額外需求。
   - 範例：「如果旅途中還需要任何協助，歡迎隨時聯絡我！」

### 互動範例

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

## 3. 修正型 RAG 系統

首先，讓我們了解 RAG 工具和預先載入上下文的差異

![RAG 與上下文載入](../../../translated_images/zh-TW/rag-vs-context.9eae588520c00921.webp)

### 檢索增強生成（RAG）

RAG 結合了檢索系統與生成模型。收到查詢時，檢索系統會從外部來源擷取相關文件或資料，並以擷取到的資訊擴充生成模型的輸入。這有助於模型產生更準確且切合上下文的回應。

在 RAG 系統中，代理程式會從知識庫擷取相關資訊，並用來產生適當的回應或採取行動。

### 修正型 RAG 方法

修正型 RAG 方法著重運用 RAG 技術修正錯誤並提升 AI 代理程式的準確度。這包括：

1. <strong>提示技巧</strong>：使用特定提示引導代理程式擷取相關資訊。
2. <strong>工具</strong>：實作演算法和機制，讓代理程式能評估擷取資訊的相關性並產生準確的回應。
3. <strong>評估</strong>：持續評估代理程式的表現，並進行調整以提升其準確度和效率。

#### 範例：搜尋代理程式中的修正型 RAG

試想一個從網路擷取資訊以回答使用者查詢的搜尋代理程式。修正型 RAG 方法可能包括：

1. <strong>提示技巧</strong>：根據使用者輸入擬定搜尋查詢。
2. <strong>工具</strong>：使用自然語言處理和機器學習演算法為搜尋結果排序和篩選。
3. <strong>評估</strong>：分析使用者回饋，找出並修正擷取資訊中的錯誤。

### Travel Agent 中的修正型 RAG

修正型 RAG（檢索增強生成）能提升 AI 擷取和產生資訊的能力，同時修正任何不準確之處。接下來看看 Travel Agent 如何運用修正型 RAG 方法，提供更準確且相關的旅遊建議。

這包括：

- <strong>提示技巧：</strong>使用特定提示引導代理程式擷取相關資訊。
- <strong>工具：</strong>實作演算法和機制，讓代理程式能評估擷取資訊的相關性並產生準確的回應。
- <strong>評估：</strong>持續評估代理程式的表現，並進行調整以提升其準確度和效率。

#### 在 Travel Agent 中實作修正型 RAG 的步驟

1. <strong>初次與使用者互動</strong>
   - Travel Agent 蒐集使用者的初步偏好，例如目的地、旅遊日期、預算和興趣。
   - 範例：

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. <strong>擷取資訊</strong>
   - Travel Agent 根據使用者偏好擷取航班、住宿、景點和餐廳資訊。
   - 範例：

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>產生初步建議</strong>
   - Travel Agent 使用擷取的資訊產生個人化行程。
   - 範例：

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>蒐集使用者回饋</strong>
   - Travel Agent 詢問使用者對初步建議的意見。
   - 範例：

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **修正型 RAG 流程**
   - <strong>提示技巧</strong>：Travel Agent 根據使用者回饋擬定新的搜尋查詢。
     - 範例：

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>工具</strong>：Travel Agent 使用演算法為新的搜尋結果排序和篩選，並根據使用者回饋著重評估相關性。
     - 範例：

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>評估</strong>：Travel Agent 會分析使用者回饋，持續評估建議的相關性和準確度，並進行必要調整。
     - 範例：

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### 實用範例

以下是將修正型 RAG 方法融入 Travel Agent 的簡化 Python 程式碼範例：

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

### 預先載入上下文

預先載入上下文是指在處理查詢之前，先將相關上下文或背景資訊載入模型。這表示模型從一開始就能存取這些資訊，有助於模型產生資訊更充分的回應，而不必在處理過程中擷取其他資料。

以下是一個簡化範例，說明 Python 旅遊代理程式應用程式的預先載入上下文可能會是什麼樣子：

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

#### 說明

1. **初始化（`__init__` 方法）**：`TravelAgent` 類別會預先載入一個字典，其中包含巴黎、東京、紐約和雪梨等熱門目的地的資訊。此字典包含每個目的地的國家、貨幣、語言和主要景點等詳細資料。

2. **擷取資訊（`get_destination_info` 方法）**：當使用者查詢特定目的地時，`get_destination_info` 方法會從預先載入的上下文字典中擷取相關資訊。

透過預先載入上下文，旅遊代理程式應用程式可以快速回應使用者查詢，而不必即時從外部來源擷取這些資訊。這使應用程式更有效率、反應更靈敏。

### 在反覆迭代前以目標建立初始計畫

以目標建立初始計畫，意指一開始就設定明確的目標或預期成果。預先定義此目標後，模型便能在反覆迭代的過程中將其作為指引原則。這有助於確保每次迭代都更接近預期成果，讓整個過程更有效率且更聚焦。

以下是 Python 旅遊代理程式在反覆迭代前，先以目標建立旅遊計畫的範例：

### 情境

旅遊代理程式想為客戶規劃一趟量身打造的假期。目標是根據客戶的偏好和預算，建立一份能讓客戶滿意度最高的旅遊行程。

### 步驟

1. 定義客戶的偏好和預算。
2. 根據這些偏好建立初始計畫。
3. 反覆迭代以完善計畫，並將客戶滿意度最大化。

#### Python 程式碼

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

#### 程式碼說明

1. **初始化（`__init__` 方法）**：`TravelAgent` 類別初始化時會帶入一份潛在目的地清單，每個目的地都具有名稱、費用和活動類型等屬性。

2. **建立初始計畫（`bootstrap_plan` 方法）**：此方法會根據客戶的偏好和預算建立初始旅遊計畫。它會逐一檢視目的地清單，若目的地符合客戶的偏好且費用在預算內，就會將其加入計畫。

3. **比對偏好（`match_preferences` 方法）**：此方法會檢查目的地是否符合客戶的偏好。

4. **反覆調整計畫（`iterate_plan` 方法）**：此方法會嘗試將計畫中的每個目的地替換為更合適的選項，並考量客戶的偏好和預算限制，以完善初始計畫。

5. **計算費用（`calculate_cost` 方法）**：此方法會計算目前計畫的總費用，包含可能新增的目的地。

#### 範例用法

- <strong>初始計畫</strong>：旅遊代理程式根據客戶喜歡觀光的偏好，以及 2000 美元的預算建立初始計畫。
- <strong>完善後的計畫</strong>：旅遊代理程式反覆調整計畫，讓計畫符合客戶的偏好和預算。

透過以明確目標（例如，讓客戶滿意度最高）建立初始計畫，並反覆迭代以完善計畫，旅遊代理程式便能為客戶建立量身打造且經過最佳化的旅遊行程。此方法可確保旅遊計畫從一開始就符合客戶的偏好和預算，並在每次迭代後有所改善。

### 利用 LLM 重新排序與評分

大型語言模型（LLM）可透過評估擷取文件或生成回應的關聯性與品質，用於重新排序和評分。以下說明其運作方式：

<strong>擷取：</strong>初始擷取步驟會根據查詢取得一組候選文件或回應。

**重新排序：**LLM 會評估這些候選項目，並根據其關聯性與品質重新排序。此步驟可確保最相關且品質最高的資訊優先呈現。

**評分：**LLM 會為每個候選項目評分，以反映其關聯性與品質。這有助於為使用者選出最佳回應或文件。

運用 LLM 進行重新排序和評分，系統便能提供更準確且符合上下文的資訊，進而改善整體使用者體驗。

以下是旅遊代理程式如何在 Python 中使用大型語言模型（LLM），根據使用者偏好重新排序旅遊目的地並評分的範例：

#### 情境 - 依偏好規劃旅遊

旅遊代理程式想根據客戶的偏好，推薦最適合的旅遊目的地。LLM 將協助重新排序目的地並評分，確保呈現最符合需求的選項。

#### 步驟：

1. 收集使用者偏好。
2. 擷取潛在旅遊目的地清單。
3. 使用 LLM 根據使用者偏好重新排序目的地並評分。

以下說明如何更新先前的範例，以使用 Azure OpenAI Services：

#### 需求

1. 您需要擁有 Azure 訂用帳戶。
2. 建立 Azure OpenAI 資源並取得 API 金鑰。

#### Python 程式碼範例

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

#### 程式碼說明 - 偏好規劃器

1. <strong>初始化</strong>：`TravelAgent` 類別初始化時會帶入一份潛在旅遊目的地清單，每個目的地都具有名稱和描述等屬性。

2. **取得推薦（`get_recommendations` 方法）**：此方法會根據使用者偏好為 Azure OpenAI 服務產生提示，並向 Azure OpenAI API 發出 HTTP POST 要求，以取得重新排序並評分過的目的地。

3. **產生提示（`generate_prompt` 方法）**：此方法會建構傳送給 Azure OpenAI 的提示，其中包含使用者偏好和目的地清單。此提示會引導模型根據提供的偏好重新排序目的地並評分。

4. **API 呼叫**：`requests` 程式庫用於向 Azure OpenAI API 端點發出 HTTP POST 要求。回應會包含重新排序並評分過的目的地。

5. <strong>範例用法</strong>：旅遊代理程式會收集使用者偏好（例如，對觀光和多元文化感興趣），並使用 Azure OpenAI 服務取得重新排序並評分過的旅遊目的地推薦。

請務必將 `your_azure_openai_api_key` 替換為您實際的 Azure OpenAI API 金鑰，並將 `https://your-endpoint.com/...` 替換為 Azure OpenAI 部署的實際端點 URL。

運用 LLM 進行重新排序和評分，旅遊代理程式便能為客戶提供更個人化且更符合需求的旅遊推薦，提升整體體驗。

### RAG：提示技術與工具

檢索增強生成（RAG）在 AI 代理程式的開發中，既可以是一種提示技術，也可以是一種工具。了解兩者之間的差異，有助於您在專案中更有效地運用 RAG。

#### RAG 作為提示技術

**這是什麼？**

- 作為提示技術時，RAG 會透過擬定特定查詢或提示，引導系統從大型語料庫或資料庫中擷取相關資訊。接著會使用這些資訊來產生回應或執行動作。

**運作方式：**

1. <strong>擬定提示</strong>：根據目前任務或使用者輸入，建立結構良好的提示或查詢。
2. <strong>擷取資訊</strong>：使用提示，從既有知識庫或資料集中搜尋相關資料。
3. <strong>產生回應</strong>：將擷取的資訊與生成式 AI 模型結合，產生完整且連貫的回應。

<strong>旅遊代理程式範例</strong>：

- 使用者輸入：「我想參觀巴黎的博物館。」
- 提示：「尋找巴黎熱門的博物館。」
- 擷取的資訊：羅浮宮、奧賽博物館等的詳細資料。
- 生成的回應：「以下是巴黎幾間熱門博物館：羅浮宮、奧賽博物館和龐畢度中心。」

#### RAG 作為工具

**這是什麼？**

- 作為工具時，RAG 是一套整合式系統，可自動化資訊擷取與生成流程，讓開發人員更容易實作複雜的 AI 功能，而不必為每次查詢手動撰寫提示。

**運作方式：**

1. <strong>整合</strong>：將 RAG 嵌入 AI 代理程式的架構中，使其能自動處理擷取和生成工作。
2. <strong>自動化</strong>：此工具會管理整個流程，從接收使用者輸入到產生最終回應，每個步驟都不需要明確提示。
3. <strong>效率</strong>：透過簡化擷取和生成流程，提升代理程式的效能，讓回應更快速、更準確。

<strong>旅遊代理程式範例</strong>：

- 使用者輸入：「我想參觀巴黎的博物館。」
- RAG 工具：自動擷取博物館相關資訊並產生回應。
- 生成的回應：「以下是巴黎幾間熱門博物館：羅浮宮、奧賽博物館和龐畢度中心。」

### 比較

| 面向                 | 提示技術                                        | 工具                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手動與自動</strong>| 針對每次查詢手動擬定提示。               | 自動化擷取和生成流程。       |
| <strong>控制</strong>            | 對擷取流程有更多控制權。             | 簡化並自動化擷取和生成流程。|
| <strong>彈性</strong>        | 可根據特定需求自訂提示。      | 更適合大規模實作。       |
| <strong>複雜度</strong>         | 需要撰寫並調整提示。                  | 更容易整合至 AI 代理程式的架構中。 |

### 實際範例

**提示技術範例：**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**工具範例：**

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

### 評估關聯性

評估關聯性是 AI 代理程式效能中至關重要的一環。這可確保代理程式擷取和生成的資訊適切、準確且對使用者有用。以下探討如何評估 AI 代理程式的關聯性，包括實際範例和技術。

#### 評估關聯性的關鍵概念

1. <strong>上下文感知</strong>：
   - 代理程式必須理解使用者查詢的上下文，才能擷取和生成相關資訊。
   - 範例：如果使用者詢問「巴黎最棒的餐廳」，代理程式應考量使用者的偏好，例如料理類型和預算。

2. <strong>準確性</strong>：
   - 代理程式提供的資訊應符合事實且為最新資訊。
   - 範例：推薦目前仍營業且評價良好的餐廳，而非過時或已歇業的選項。

3. <strong>使用者意圖</strong>：
   - 代理程式應推斷使用者查詢背後的意圖，才能提供最相關的資訊。
   - 範例：如果使用者詢問「平價飯店」，代理程式應優先推薦價格實惠的選項。

4. <strong>回饋循環</strong>：
   - 持續收集並分析使用者回饋，有助於代理程式改善關聯性評估流程。
   - 範例：納入使用者對先前推薦的評分和回饋，以改善未來的回應。

#### 評估關聯性的實用技術

1. <strong>關聯性評分</strong>：
   - 根據每個擷取項目符合使用者查詢和偏好的程度，為其指派關聯性分數。
   - 範例：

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

2. <strong>篩選與排序</strong>：
   - 篩除不相關的項目，再根據關聯性分數為其餘項目排序。
   - 範例：

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **自然語言處理（NLP）**：
   - 使用 NLP 技術理解使用者查詢並擷取相關資訊。
   - 範例：

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>整合使用者回饋</strong>：
   - 收集使用者對所提供推薦的回饋，並利用這些回饋調整未來的關聯性評估。
   - 範例：

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### 範例：評估旅遊代理程式的關聯性

以下是旅遊代理程式如何評估旅遊推薦關聯性的實際範例：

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

### 依意圖搜尋

依意圖搜尋是指理解並詮釋使用者查詢背後的目的或目標，以擷取並生成最相關且有用的資訊。此方法不只是比對關鍵字，更著重於掌握使用者的實際需求和上下文。

#### 依意圖搜尋的關鍵概念

1. <strong>了解使用者意圖</strong>：
   - 使用者意圖可分為三大類：資訊型、導覽型和交易型。
     - <strong>資訊型意圖</strong>：使用者想了解某個主題的資訊（例如，「巴黎最棒的博物館有哪些？」）。
     - <strong>導覽型意圖</strong>：使用者想前往特定網站或頁面（例如，「羅浮宮博物館官方網站」）。
     - <strong>交易型意圖</strong>：使用者想進行交易，例如訂機票或購物（例如，「預訂飛往巴黎的航班」）。

2. <strong>上下文感知</strong>：
   - 分析使用者查詢的上下文有助於準確識別其意圖。這包括考量先前的互動、使用者偏好，以及目前查詢的具體細節。

3. **自然語言處理（NLP）**：
   - 透過 NLP 技術理解並詮釋使用者提供的自然語言查詢。這包括實體辨識、情感分析和查詢解析等工作。

4. <strong>個人化</strong>：
   - 根據使用者的歷史紀錄、偏好和回饋個人化搜尋結果，可提高擷取資訊的關聯性。

#### 實際範例：在旅遊代理程式中依意圖搜尋

以旅遊代理程式為例，看看如何實作依意圖搜尋。

1. <strong>蒐集使用者偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>理解使用者意圖</strong>

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. <strong>情境感知</strong>

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. <strong>搜尋並個人化結果</strong>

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

5. <strong>使用範例</strong>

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

## 4. 將程式碼產生作為工具

程式碼產生代理程式會使用 AI 模型撰寫並執行程式碼，以解決複雜問題並自動化工作。

### 程式碼產生代理程式

程式碼產生代理程式會使用生成式 AI 模型撰寫並執行程式碼。這些代理程式可以透過使用各種程式語言產生和執行程式碼，解決複雜問題、自動化工作，並提供寶貴的見解。

#### 實際應用

1. <strong>自動產生程式碼</strong>：為特定工作產生程式碼片段，例如資料分析、網頁爬取或機器學習。
2. **將 SQL 作為 RAG**：使用 SQL 查詢從資料庫擷取及處理資料。
3. <strong>問題解決</strong>：建立並執行程式碼以解決特定問題，例如最佳化演算法或分析資料。

#### 範例：用於資料分析的程式碼產生代理程式

想像一下，你正在設計一個程式碼產生代理程式。以下是它可能的運作方式：

1. <strong>工作</strong>：分析資料集以找出趨勢和模式。
2. <strong>步驟</strong>：
   - 將資料集載入資料分析工具。
   - 產生 SQL 查詢以篩選及彙總資料。
   - 執行查詢並擷取結果。
   - 使用結果產生視覺化內容和見解。
3. <strong>必要資源</strong>：存取資料集、資料分析工具和 SQL 功能。
4. <strong>經驗</strong>：使用過去的分析結果，提升未來分析的準確度和相關性。

### 範例：用於旅行代理的程式碼產生代理程式

在此範例中，我們將設計一個程式碼產生代理程式 Travel Agent，透過產生和執行程式碼，協助使用者規劃旅程。這個代理程式可以使用生成式 AI 處理擷取旅遊選項、篩選結果及彙整行程等工作。

#### 程式碼產生代理程式概觀

1. <strong>蒐集使用者偏好</strong>：收集使用者輸入的目的地、旅遊日期、預算和興趣等資訊。
2. <strong>產生程式碼以擷取資料</strong>：產生程式碼片段，以擷取航班、飯店和景點的相關資料。
3. <strong>執行產生的程式碼</strong>：執行產生的程式碼，以擷取即時資訊。
4. <strong>產生行程</strong>：將擷取的資料彙整為個人化旅遊計畫。
5. <strong>根據意見回饋調整</strong>：接收使用者意見回饋，並在必要時重新產生程式碼以改善結果。

#### 逐步實作

1. <strong>蒐集使用者偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>產生程式碼以擷取資料</strong>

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

3. <strong>執行產生的程式碼</strong>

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

4. <strong>產生行程</strong>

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

5. <strong>根據意見回饋調整</strong>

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

### 運用環境感知與推理能力

根據資料表的結構描述，運用環境感知與推理能力，確實能提升查詢產生流程。

以下是如何做到這一點的範例：

1. <strong>了解結構描述</strong>：系統會了解資料表的結構描述，並運用這項資訊作為查詢產生的依據。
2. <strong>根據意見回饋調整</strong>：系統會根據意見回饋調整使用者偏好，並推理結構描述中哪些欄位需要更新。
3. <strong>產生並執行查詢</strong>：系統會根據新的偏好產生並執行查詢，以擷取更新後的航班和飯店資料。

以下是納入這些概念的更新版 Python 程式碼範例：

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

#### 說明 - 根據意見回饋預訂

1. <strong>結構描述感知</strong>：`schema` 字典定義了應如何根據意見回饋調整偏好。它包含 `favorites` 和 `avoid` 等欄位，以及相應的調整方式。
2. **調整偏好（`adjust_based_on_feedback` 方法）**：此方法會根據使用者意見回饋和結構描述調整偏好。
3. **以環境為基礎的調整（`adjust_based_on_environment` 方法）**：此方法會根據結構描述和意見回饋自訂調整方式。
4. <strong>產生並執行查詢</strong>：系統會產生程式碼，根據調整後的偏好擷取更新後的航班和飯店資料，並模擬執行這些查詢。
5. <strong>產生行程</strong>：系統會根據新的航班、飯店和景點資料建立更新後的行程。

讓系統具備環境感知能力，並根據結構描述進行推理後，就能產生更準確且相關的查詢，進而提供更好的旅遊建議和更個人化的使用者體驗。

### 使用 SQL 作為檢索增強生成（RAG）技術

SQL（結構化查詢語言）是與資料庫互動的強大工具。將 SQL 作為檢索增強生成（RAG）方法的一部分時，它可以從資料庫擷取相關資料，為 AI 代理程式的回應或動作提供資訊並產生內容。讓我們一起探討如何在 Travel Agent 的情境中，將 SQL 作為 RAG 技術使用。

#### 核心概念

1. <strong>資料庫互動</strong>：
   - SQL 用於查詢資料庫、擷取相關資訊及處理資料。
   - 範例：從旅遊資料庫擷取航班詳細資訊、飯店資訊和景點。

2. **與 RAG 整合**：
   - 根據使用者輸入和偏好產生 SQL 查詢。
   - 接著使用擷取的資料產生個人化建議或動作。

3. <strong>動態查詢產生</strong>：
   - AI 代理程式會根據情境和使用者需求產生動態 SQL 查詢。
   - 範例：自訂 SQL 查詢，根據預算、日期和興趣篩選結果。

#### 應用

- <strong>自動產生程式碼</strong>：為特定工作產生程式碼片段。
- **將 SQL 作為 RAG**：使用 SQL 查詢處理資料。
- <strong>問題解決</strong>：建立並執行程式碼以解決問題。

<strong>範例</strong>：
一個資料分析代理程式：

1. <strong>工作</strong>：分析資料集以找出趨勢。
2. <strong>步驟</strong>：
   - 載入資料集。
   - 產生 SQL 查詢以篩選資料。
   - 執行查詢並擷取結果。
   - 產生視覺化內容和見解。
3. <strong>資源</strong>：資料集存取權、SQL 功能。
4. <strong>經驗</strong>：使用過去的結果改善未來的分析。

#### 實際範例：在 Travel Agent 中使用 SQL

1. <strong>蒐集使用者偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **產生 SQL 查詢**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **執行 SQL 查詢**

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

4. <strong>產生建議</strong>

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

#### SQL 查詢範例

1. <strong>航班查詢</strong>

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. <strong>飯店查詢</strong>

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. <strong>景點查詢</strong>

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

將 SQL 作為檢索增強生成（RAG）技術的一部分加以運用後，Travel Agent 等 AI 代理程式便能動態擷取並使用相關資料，提供準確且個人化的建議。

### 後設認知範例

為了示範後設認知的實作方式，讓我們建立一個簡單的代理程式，讓它在解決問題時<em>反思自己的決策過程</em>。在此範例中，我們將建構一個系統，讓代理程式嘗試最佳化飯店選擇，接著評估自身的推理過程，並在犯錯或做出非最佳選擇時調整策略。

我們會透過一個基本範例來模擬這個過程：代理程式根據價格和品質的組合選擇飯店，但它也會「反思」自己的決策並據此調整。

#### 這如何說明後設認知：

1. <strong>初始決策</strong>：代理程式會選擇最便宜的飯店，而不考慮品質所帶來的影響。
2. <strong>反思與評估</strong>：做出初始選擇後，代理程式會根據使用者意見回饋，檢查該飯店是否是「糟糕」的選擇。如果發現飯店品質太低，就會反思自己的推理過程。
3. <strong>調整策略</strong>：代理程式會根據反思調整策略，從「最便宜」切換為「最高品質」，進而改善未來反覆執行時的決策過程。

以下是範例：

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

#### 代理程式的後設認知能力

關鍵在於代理程式具備以下能力：
- 評估先前的選擇和決策過程。
- 根據反思調整策略，也就是實際運用後設認知。

這是一種簡單的後設認知形式，系統能根據內部意見回饋調整其推理過程。

### 結論

後設認知是一項強大的工具，能大幅提升 AI 代理程式的能力。透過納入後設認知流程，你可以設計出更聰明、更能適應變化且更有效率的代理程式。請利用其他資源，進一步探索 AI 代理程式中引人入勝的後設認知領域。

### 對後設認知設計模式還有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加問答時段，並取得 AI 代理程式相關問題的解答。

## 上一課

[多代理程式設計模式](../08-multi-agent/README.md)

## 下一課

[正式環境中的 AI 代理程式](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->