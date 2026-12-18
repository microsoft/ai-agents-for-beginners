[![多智能體設計](../../../translated_images/zh-MO/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(點擊上方圖片觀看本課程的影片)_
# AI 智能體中的元認知

## 簡介

此 [Python 筆記本](./code_samples/09-python-agent-framework.ipynb) 會在 Foundry 專案中使用 CLI 登入資料執行。請按照 [課程設定](../00-course-setup/README.md#verify-your-setup)進行設定；下方另一個範例中顯示的 API 金鑰並非執行此筆記本所必需。

歡迎來到 AI 智能體元認知課程! 本章專為初學者設計，適合對 AI 智能體如何思考自身思考過程感興趣的讀者。完成本課程後，你將了解重要概念，並掌握可應用於 AI 智能體設計的實例。

## 學習目標

完成本課程後，你將能夠：

1. 了解智能體定義中推理迴圈的影響。
2. 運用規劃和評估技巧，協助智能體自行修正。
3. 建立能夠操作程式碼以完成任務的智能體。

## 元認知簡介

元認知是指涉及思考自身思考過程的高階認知過程。對 AI 智能體而言，這表示它們能夠根據自我意識和過往經驗評估並調整自身行動。元認知，亦即「思考思考本身」，是代理型 AI 系統發展中的重要概念。這涉及 AI 系統意識到自身的內部流程，並能相應地監控、調節和調整自身行為。這就像我們觀察周遭情況或思考問題時一樣。這種自我意識有助 AI 系統作出更好的決策、識別錯誤，並隨時間提升表現——再次連結到圖靈測試，以及 AI 是否會接管一切的辯論。

在代理型 AI 系統中，元認知有助應對多項挑戰，例如：
- 透明度：確保 AI 系統能解釋其推理和決策。
- 推理：提升 AI 系統綜合資訊並作出合理決策的能力。
- 適應：讓 AI 系統能適應新環境和不斷變化的情況。
- 感知：提高 AI 系統識別和解讀環境資料的準確度。

### 甚麼是元認知？

元認知，亦即「思考思考本身」，是一種涉及自我意識和自我調節認知過程的高階認知過程。在 AI 領域，元認知讓智能體能評估並調整策略和行動，從而提升解決問題和作出決策的能力。了解元認知後，你便能設計出不僅更聰明，而且更靈活、更有效率的 AI 智能體。真正具備元認知的 AI，會明確地推理自身的推理過程。

例子：「我優先選擇較便宜的航班，因為……我可能錯過了直航航班，讓我再查一次。」
記錄選擇某條路線的方式或原因。
- 注意到自己因過度依賴上次的使用者偏好而犯錯，因此調整決策策略，而不只是修改最終建議。
- 診斷某些模式，例如：「每當我看到使用者提到『太擠』，我不應只刪除某些景點，還應反思：如果我總是按受歡迎程度排列『熱門景點』，那麼我的挑選方式可能有問題。」

### 元認知對 AI 智能體的重要性

元認知在 AI 智能體設計中扮演關鍵角色，原因有以下幾點：

![元認知的重要性](../../../translated_images/zh-MO/importance-of-metacognition.b381afe9aae352f7.webp)

- 自我反思：智能體可評估自身表現，並找出有待改進之處。
- 適應能力：智能體可根據過往經驗和不斷變化的環境修改策略。
- 錯誤修正：智能體可自主偵測並修正錯誤，從而取得更準確的結果。
- 資源管理：智能體可透過規劃和評估行動，優化時間和運算能力等資源的使用。

## AI 智能體的組成部分

在深入探討元認知過程之前，必須先了解 AI 智能體的基本組成部分。AI 智能體通常包括：

- 角色設定：智能體的個性和特徵，決定它與使用者互動的方式。
- 工具：智能體能執行的能力和功能。
- 技能：智能體具備的知識和專業能力。

這些組成部分共同構成一個能執行特定任務的「專業單元」。

<strong>例子</strong>:
以一個旅遊代理服務為例，它不僅會規劃你的假期，還會根據即時資料和過往客戶旅程經驗調整行程。

### 例子：旅遊代理服務中的元認知

想像你正在設計一項由 AI 驅動的旅遊代理服務。這個名為「旅遊代理」的智能體會協助使用者規劃假期。若要加入元認知，旅遊代理便需要根據自我意識和過往經驗評估並調整行動。以下是元認知可能發揮作用的方式：

#### 目前任務

目前的任務是協助使用者規劃前往巴黎的行程。

#### 完成任務的步驟

1. <strong>收集使用者偏好</strong>: 詢問使用者的旅遊日期、預算和興趣 (例如：博物館、美食、購物)，以及任何特別要求。
2. <strong>檢索資料</strong>: 搜尋符合使用者偏好的航班選項、住宿、景點和餐廳。
3. <strong>產生建議</strong>: 提供個人化行程，包括航班詳情、酒店預訂和建議活動。
4. <strong>根據意見調整</strong>: 詢問使用者對建議的意見，並作出必要調整。

#### 所需資源

- 存取航班和酒店預訂資料庫。
- 巴黎景點和餐廳的資訊。
- 過往互動中的使用者意見資料。

#### 經驗與自我反思

旅遊代理運用元認知評估自身表現，並從過往經驗中學習。例如：

1. <strong>分析使用者意見</strong>: 旅遊代理會檢視使用者意見，判斷哪些建議受到歡迎，哪些則不受歡迎，並相應調整日後的建議。
2. <strong>適應能力</strong>: 如果使用者曾表示不喜歡人多的地方，旅遊代理日後便會避免在繁忙時段推薦熱門景點。
3. <strong>錯誤修正</strong>: 如果旅遊代理在過往預訂中犯錯，例如推薦已客滿的酒店，它便會學習在提出建議前更嚴格地查核房間供應情況。

#### 開發者實例

以下是加入元認知後，旅遊代理程式碼可能呈現的簡化範例：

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

#### 元認知為何重要

- <strong>自我反思</strong>: 智能體可分析自身表現，並找出有待改進之處。
- <strong>適應能力</strong>: 智能體可根據意見和不斷變化的情況修改策略。
- <strong>錯誤修正</strong>: 智能體可自主偵測並修正錯誤。
- <strong>資源管理</strong>: 智能體可優化時間和運算能力等資源的使用。

透過加入元認知，旅遊代理能提供更個人化、更準確的旅遊建議，提升整體使用者體驗。

---

## 2. 智能體中的規劃

規劃是 AI 智能體行為的重要組成部分，涉及考慮目前狀態、資源和可能遇到的障礙，並列出達成目標所需的步驟。

### 規劃要素

- <strong>目前任務</strong>: 清楚界定任務。
- <strong>完成任務的步驟</strong>: 將任務拆分成可管理的步驟。
- <strong>所需資源</strong>: 識別必要資源。
- <strong>經驗</strong>: 運用過往經驗為規劃提供參考。

<strong>例子</strong>:
以下是旅遊代理有效協助使用者規劃行程時需要採取的步驟：

### 旅遊代理的步驟

1. <strong>收集使用者偏好</strong>
   - 詢問使用者的旅遊日期、預算、興趣，以及任何特別要求。
   - 例如：「你計劃何時出發？」、「你的預算範圍是多少？」、「你度假時喜歡哪些活動？」

2. <strong>檢索資料</strong>
   - 根據使用者偏好搜尋相關旅遊選項。
   - <strong>航班</strong>: 尋找符合使用者預算和偏好旅遊日期的航班。
   - <strong>住宿</strong>: 尋找符合使用者在地點、價格和設施方面偏好的酒店或出租房屋。
   - <strong>景點和餐廳</strong>: 找出符合使用者興趣的熱門景點、活動和餐飲選擇。

3. <strong>產生建議</strong>
   - 將檢索到的資料整理成個人化行程。
   - 提供航班選項、酒店預訂和建議活動等詳情，並確保建議符合使用者的偏好。

4. <strong>向使用者展示行程</strong>
   - 將擬定的行程交給使用者審閱。
   - 例如：「以下是為你前往巴黎的旅程建議的行程，包括航班詳情、酒店預訂，以及建議活動和餐廳清單。請告訴我你的想法!"

5. <strong>收集意見</strong>
   - 詢問使用者對擬定行程的意見。
   - 例如：「你喜歡這些航班選項嗎？」、「這間酒店符合你的需要嗎？」、「有沒有想新增或刪除的活動？」

6. <strong>根據意見調整</strong>
   - 根據使用者的意見修改行程。
   - 對航班、住宿和活動建議作出必要調整，使其更符合使用者的偏好。

7. <strong>最終確認</strong>
   - 向使用者展示更新後的行程，以作最終確認。
   - 例如：「我已根據你的意見作出調整。以下是更新後的行程。你覺得一切都合適嗎？」

8. <strong>預訂並確認</strong>
   - 使用者批准行程後，便可預訂航班、住宿和任何預先安排的活動。
   - 向使用者發送確認詳情。

9. <strong>提供持續支援</strong>
   - 在旅程開始前和旅程期間，隨時協助使用者處理任何更改或額外要求。
   - 例如：「如果你在旅程期間需要進一步協助，歡迎隨時聯絡我!"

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

首先，讓我們了解 RAG 工具與預先載入上下文之間的差異

![RAG 與上下文載入](../../../translated_images/zh-MO/rag-vs-context.9eae588520c00921.webp)

### 檢索增強生成 (RAG)

RAG 將檢索系統與生成模型結合。收到查詢時，檢索系統會從外部來源提取相關文件或資料，並以檢索到的資訊補充生成模型的輸入，協助模型產生更準確且更切合上下文的回覆。

在 RAG 系統中，智能體會從知識庫檢索相關資訊，並用以產生適當的回覆或採取相應行動。

### 修正型 RAG 方法

修正型 RAG 方法著重運用 RAG 技術修正錯誤，並提升 AI 智能體的準確度。這包括：

1. <strong>提示技巧</strong>: 使用特定提示引導智能體檢索相關資訊。
2. <strong>工具</strong>: 實作演算法和機制，讓智能體能評估檢索資訊的相關性並產生準確回覆。
3. <strong>評估</strong>: 持續評估智能體的表現，並作出調整以提升準確度和效率。

#### 例子：搜尋智能體中的修正型 RAG

以一個從網絡檢索資訊以回答使用者查詢的搜尋智能體為例。修正型 RAG 方法可能包括：

1. <strong>提示技巧</strong>: 根據使用者輸入撰寫搜尋查詢。
2. <strong>工具</strong>: 使用自然語言處理和機器學習演算法排序及篩選搜尋結果。
3. <strong>評估</strong>: 分析使用者意見，找出並修正檢索資訊中的錯誤。

### 旅遊代理中的修正型 RAG

修正型 RAG (檢索增強生成) 可提升 AI 檢索和生成資訊的能力，同時修正任何不準確之處。讓我們看看旅遊代理如何運用修正型 RAG 方法，提供更準確、更切合需要的旅遊建議。

這包括：

- **提示技巧:** 使用特定提示引導智能體檢索相關資訊。
- **工具:** 實作演算法和機制，讓智能體能評估檢索資訊的相關性並產生準確回覆。
- **評估:** 持續評估智能體的表現，並作出調整以提升準確度和效率。

#### 在旅遊代理中實作修正型 RAG 的步驟

1. <strong>初次與使用者互動</strong>
   - 旅遊代理會向使用者收集初步偏好，例如目的地、旅遊日期、預算和興趣。
   - 例子：

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. <strong>檢索資訊</strong>
   - 旅遊代理會根據使用者偏好檢索航班、住宿、景點和餐廳的資訊。
   - 例子：

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>產生初步建議</strong>
   - 旅遊代理會運用檢索到的資訊產生個人化行程。
   - 例子：

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>收集使用者意見</strong>
   - 旅遊代理會詢問使用者對初步建議的意見。
   - 例子：

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **修正型 RAG 流程**
   - <strong>提示技巧</strong>: 旅遊代理會根據使用者意見撰寫新的搜尋查詢。
     - 例子：

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>工具</strong>: 旅遊代理會使用演算法排序及篩選新的搜尋結果，並根據使用者意見著重選取相關內容。
     - 例子：

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>評估</strong>: 旅遊代理會分析使用者意見，持續評估建議的相關性和準確度，並作出必要調整。
     - 例子：

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### 實際範例

以下是旅遊代理中加入修正型 RAG 方法的簡化 Python 程式碼範例：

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

預先載入上下文是指在處理查詢之前，先將相關上下文或背景資料載入模型。這表示模型從一開始便能存取這些資訊，無須在處理過程中檢索其他資料，便可生成資訊更充足的回應。

以下是以 Python 編寫的旅行代理應用程式中，預先載入上下文的簡化示例：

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

1. **初始化 (`__init__` 方法)**: 此 `TravelAgent` 類別會預先載入一個字典，其中包含巴黎、東京、紐約和悉尼等熱門目的地的資訊。字典內包括各目的地的國家／地區、貨幣、語言和主要景點等詳細資料。

2. **檢索資訊 (`get_destination_info` 方法)**: 當使用者查詢某個特定目的地時， `get_destination_info` 方法會從預先載入的上下文字典中擷取相關資訊。

透過預先載入上下文，旅行代理應用程式無須即時從外部來源檢索資料，便能迅速回應使用者的查詢。這樣可令應用程式更有效率，回應也更迅速。

### 以目標為起點建立計劃

以目標為起點建立計劃，是指一開始便設定明確的目標或預期成果。預先定義目標後，模型便可在整個反覆處理過程中以此作為指引，確保每次迭代都更接近理想成果，令整個過程更有效率、更有方向。

以下是以 Python 編寫的旅行代理應用程式中，在反覆處理之前先設定目標來建立旅行計劃的示例：

### 情境

旅行代理想為客戶規劃一個度身訂造的假期。目標是根據客戶的偏好和預算，制定一份令客戶滿意度最高的行程。

### 步驟

1. 定義客戶的偏好和預算。
2. 根據這些偏好建立初步計劃。
3. 反覆完善計劃，盡量提升客戶滿意度。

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

1. **初始化 (`__init__` 方法)**: 此 `TravelAgent` 類別會以一系列潛在目的地初始化，每個目的地均包含名稱、費用和活動類型等屬性。

2. **建立計劃 (`bootstrap_plan` 方法)**: 此方法會根據客戶的偏好和預算建立初步旅行計劃。它會逐一檢查目的地清單，並將符合客戶偏好且在預算範圍內的目的地加入計劃。

3. **配對偏好 (`match_preferences` 方法)**: 此方法會檢查目的地是否符合客戶的偏好。

4. **反覆完善計劃 (`iterate_plan` 方法)**: 此方法會嘗試將計劃中的每個目的地替換為更合適的選項，並考慮客戶的偏好和預算限制，以完善初步計劃。

5. **計算費用 (`calculate_cost` 方法)**: 此方法會計算目前計劃的總費用，包括可能新增的目的地。

#### 使用示例

- <strong>初步計劃</strong>: 旅行代理根據客戶喜歡觀光的偏好，並以 $2000 的預算制定初步計劃。 $2000.
- <strong>完善後的計劃</strong>: 旅行代理會反覆完善計劃，以符合客戶的偏好和預算。

以明確目標為起點建立計劃 (例如，盡量提升客戶滿意度) 並透過反覆處理來完善計劃，旅行代理便能為客戶制定度身訂造且經過最佳化的行程。此方法可確保行程從一開始便符合客戶的偏好和預算，並在每次迭代後有所改善。

### 善用大型語言模型重新排序及評分

大型語言模型 (LLM) 可透過評估檢索所得文件或生成回應的相關性和質素，進行重新排序及評分。運作方式如下：

**檢索:** 初步檢索步驟會根據查詢擷取一組候選文件或回應。

**重新排序:** LLM 會評估這些候選項目，並根據其相關性和質素重新排序。此步驟可確保最相關且質素最高的資訊優先呈現。

**評分:** LLM 會為每個候選項目評分，以反映其相關性和質素，從而協助選出最適合使用者的回應或文件。

善用 LLM 進行重新排序和評分，可讓系統提供更準確、更符合上下文的資訊，提升整體使用者體驗。

以下是以 Python 編寫的旅行代理如何使用大型語言模型 (LLM) 根據使用者偏好，對旅行目的地重新排序及評分的示例：

#### 情境 - 根據偏好規劃旅行

旅行代理想根據客戶的偏好推薦最合適的旅行目的地。LLM 會協助為目的地重新排序及評分，確保優先呈現最相關的選項。

#### 步驟：

1. 收集使用者偏好。
2. 檢索潛在旅行目的地清單。
3. 使用 LLM 根據使用者偏好為目的地重新排序及評分。

以下說明如何更新先前的示例，以使用 Azure OpenAI Services：

#### 要求

1. 你需要擁有 Azure 訂用帳戶。
2. 建立 Azure OpenAI 資源並取得 API 金鑰。

#### Python 程式碼示例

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

#### 程式碼說明 - Preference Booker

1. <strong>初始化</strong>: 此 `TravelAgent` 類別會以一系列潛在旅行目的地初始化，每個目的地均包含名稱和描述等屬性。

2. **取得建議 (`get_recommendations` 方法)**: 此方法會根據使用者偏好為 Azure OpenAI 服務建立提示，並向 Azure OpenAI API 發出 HTTP POST 請求，以取得重新排序及評分後的目的地。

3. **生成提示 (`generate_prompt` 方法)**: 此方法會為 Azure OpenAI 建立提示，其中包括使用者偏好和目的地清單。提示會引導模型根據所提供的偏好，為目的地重新排序及評分。

4. **API 呼叫**: 此 `requests` 程式庫用於向 Azure OpenAI API 端點發出 HTTP POST 請求。回應會包含重新排序及評分後的目的地。

5. <strong>使用示例</strong>: 旅行代理會收集使用者偏好 (例如，對觀光和多元文化的興趣) 並使用 Azure OpenAI 服務，取得重新排序及評分後的旅行目的地建議。

請記得將 `your_azure_openai_api_key` 替換為你實際的 Azure OpenAI API 金鑰，並將 `https://your-endpoint.com/...` 替換為 Azure OpenAI 部署的實際端點 URL。

善用 LLM 進行重新排序和評分，旅行代理便能為客戶提供更個人化、更切合需求的旅行建議，提升整體體驗。

### RAG：提示技巧與工具

檢索增強生成 (RAG) 在 AI 代理的開發中，既可作為提示技巧，也可作為工具。了解兩者的分別，有助你在專案中更有效地運用 RAG。

#### 作為提示技巧的 RAG

**甚麼是提示技巧?**

- 作為提示技巧，RAG 會透過撰寫特定查詢或提示，引導系統從大型語料庫或資料庫中檢索相關資訊，然後利用這些資訊生成回應或執行動作。

**運作方式:**

1. <strong>撰寫提示</strong>: 根據目前的任務或使用者輸入，建立結構完善的提示或查詢。
2. <strong>檢索資訊</strong>: 使用提示，從現有知識庫或資料集中搜尋相關資料。
3. <strong>生成回應</strong>: 將檢索所得資訊與生成式 AI 模型結合，產生全面且連貫的回應。

<strong>旅行代理示例</strong>:

- 使用者輸入：「我想參觀巴黎的博物館。」
- 提示：「搜尋巴黎的熱門博物館。」
- 檢索所得資訊：羅浮宮博物館、奧賽博物館等的詳細資料。
- 生成的回應：「以下是巴黎一些熱門博物館：羅浮宮博物館、奧賽博物館和龐比度中心。」

#### 作為工具的 RAG

**甚麼是 RAG 工具?**

- 作為工具，RAG 是一個整合式系統，可自動執行檢索和生成流程，讓開發人員更容易實作複雜的 AI 功能，而無須為每個查詢手動撰寫提示。

**運作方式:**

1. <strong>整合</strong>: 將 RAG 嵌入 AI 代理的架構中，讓它自動處理檢索和生成任務。
2. <strong>自動化</strong>: 此工具會管理整個流程，從接收使用者輸入到生成最終回應，無須為每個步驟提供明確提示。
3. <strong>效率</strong>: 簡化檢索和生成流程，提升代理的效能，令回應更快速、更準確。

<strong>旅行代理示例</strong>:

- 使用者輸入：「我想參觀巴黎的博物館。」
- RAG 工具：自動檢索博物館相關資訊並生成回應。
- 生成的回應：「以下是巴黎一些熱門博物館：羅浮宮博物館、奧賽博物館和龐比度中心。」

### 比較

| 方面                 | 提示技巧                                        | 工具                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手動與自動</strong>| 為每個查詢手動撰寫提示。               | 自動執行檢索和生成流程。       |
| <strong>控制</strong>            | 對檢索流程有較多控制。             | 簡化並自動執行檢索和生成流程。|
| <strong>靈活性</strong>        | 可根據特定需求自訂提示。      | 適用於大規模實作，效率更高。       |
| <strong>複雜程度</strong>         | 需要撰寫並調整提示。                  | 更容易整合至 AI 代理的架構中。 |

### 實際示例

**提示技巧示例:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**工具示例:**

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

### 評估相關性

評估相關性是 AI 代理效能的重要一環，可確保代理檢索和生成的資訊適當、準確，並對使用者有用。以下探討如何評估 AI 代理的相關性，包括實際示例和技巧。

#### 評估相關性的主要概念

1. <strong>上下文感知</strong>:
   - 代理必須理解使用者查詢的上下文，才能檢索和生成相關資訊。
   - 示例：如果使用者詢問「巴黎最好的餐廳」，代理應考慮使用者的偏好，例如菜式類型和預算。

2. <strong>準確性</strong>:
   - 代理提供的資訊應準確無誤並且是最新的。
   - 示例：推薦目前營業且評價良好的餐廳，而非過時或已結業的選項。

3. <strong>使用者意圖</strong>:
   - 代理應推斷使用者查詢背後的意圖，以提供最相關的資訊。
   - 示例：如果使用者詢問「價格相宜的酒店」，代理應優先推薦負擔得起的選項。

4. <strong>回饋迴圈</strong>:
   - 持續收集和分析使用者回饋，有助代理改善相關性評估流程。
   - 示例：納入使用者對過往建議的評分和回饋，以改善日後的回應。

#### 評估相關性的實用技巧

1. <strong>相關性評分</strong>:
   - 根據每項檢索結果與使用者查詢及偏好的符合程度，為其評定相關性分數。
   - 示例：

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

2. <strong>篩選和排序</strong>:
   - 剔除不相關的項目，並根據相關性分數為其餘項目排序。
   - 示例：

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **自然語言處理 (NLP)**:
   - 使用 NLP 技巧理解使用者查詢並檢索相關資訊。
   - 示例：

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>整合使用者回饋</strong>:
   - 收集使用者對所提供建議的回饋，並用以調整日後的相關性評估。
   - 示例：

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### 示例：評估旅行代理的相關性

以下是旅行代理評估旅行建議相關性的實際示例：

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

### 按意圖搜尋

按意圖搜尋，是指理解和詮釋使用者查詢背後的目的或目標，以檢索和生成最相關且有用的資訊。此方法不只比對關鍵字，更著重理解使用者的實際需求和上下文。

#### 按意圖搜尋的主要概念

1. <strong>理解使用者意圖</strong>:
   - 使用者意圖可分為三大類：資訊型、導覽型和交易型。
     - <strong>資訊型意圖</strong>: 使用者想了解某個主題的資訊 (例如：「巴黎最好的博物館有哪些？」).
     - <strong>導覽型意圖</strong>: 使用者想前往特定網站或頁面 (例如：「羅浮宮博物館官方網站」).
     - <strong>交易型意圖</strong>: 使用者希望進行交易，例如預訂機票或購買商品 (例如：「預訂前往巴黎的機票」).

2. <strong>上下文感知</strong>:
   - 分析使用者查詢的上下文，有助準確識別其意圖。這包括考慮先前的互動、使用者偏好，以及目前查詢中的具體細節。

3. **自然語言處理 (NLP)**:
   - 運用 NLP 技巧理解和詮釋使用者以自然語言提出的查詢，包括實體識別、情感分析和查詢剖析等工作。

4. <strong>個人化</strong>:
   - 根據使用者的歷史記錄、偏好和回饋來個人化搜尋結果，可提升檢索資訊的相關性。

#### 實際示例：旅行代理按意圖搜尋

以旅行代理為例，看看如何實作按意圖搜尋。

1. <strong>收集用戶偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>了解用戶意圖</strong>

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

## 4. 將程式碼生成功能作為工具

程式碼生成代理會使用 AI 模型編寫及執行程式碼，以解決複雜問題及自動化任務。

### 程式碼生成代理

程式碼生成代理會使用生成式 AI 模型編寫及執行程式碼。這些代理能夠透過生成及執行各種程式語言的程式碼，解決複雜問題、自動化任務，並提供有價值的見解。

#### 實際應用

1. <strong>自動生成程式碼</strong>: 為特定任務生成程式碼片段，例如資料分析、網頁擷取或機器學習。
2. **將 SQL 用作 RAG**: 使用 SQL 查詢從資料庫擷取及處理資料。
3. <strong>解決問題</strong>: 建立及執行程式碼，以解決特定問題，例如最佳化演算法或分析資料。

#### 範例：用於資料分析的程式碼生成代理

假設你正在設計一個程式碼生成代理。它的運作方式可能如下：

1. <strong>任務</strong>: 分析資料集，以識別趨勢及模式。
2. <strong>步驟</strong>:
   - 將資料集載入資料分析工具。
   - 生成 SQL 查詢，以篩選及彙總資料。
   - 執行查詢並擷取結果。
   - 使用結果生成視覺化圖表及見解。
3. <strong>所需資源</strong>: 存取資料集、資料分析工具及 SQL 功能。
4. <strong>經驗</strong>: 運用以往的分析結果，提升未來分析的準確度及相關性。

### 範例：旅行代理程式碼生成代理

在此範例中，我們會設計一個名為 Travel Agent 的程式碼生成代理，透過生成及執行程式碼，協助用戶規劃旅程。此代理可以處理擷取旅行選項、篩選結果及編排行程等任務，並運用生成式 AI 完成這些工作。

#### 程式碼生成代理概覽

1. <strong>收集用戶偏好</strong>: 收集用戶輸入的資料，例如目的地、旅行日期、預算及興趣。
2. <strong>生成程式碼以擷取資料</strong>: 生成程式碼片段，以擷取航班、酒店及景點的資料。
3. <strong>執行生成的程式碼</strong>: 執行生成的程式碼，以擷取即時資訊。
4. <strong>編排行程</strong>: 將擷取的資料整理成個人化旅行計劃。
5. <strong>根據意見調整</strong>: 接收用戶意見，並在有需要時重新生成程式碼，以完善結果。

#### 逐步實作

1. <strong>收集用戶偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>生成程式碼以擷取資料</strong>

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

3. <strong>執行生成的程式碼</strong>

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

4. <strong>編排行程</strong>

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

5. <strong>根據意見調整</strong>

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

### 善用環境感知及推理

善用環境感知及推理，確實可以根據資料表的結構描述改善查詢生成流程。

以下是實作方法的範例：

1. <strong>了解結構描述</strong>: 系統會了解資料表的結構描述，並利用這些資訊為查詢生成提供依據。
2. <strong>根據意見調整</strong>: 系統會根據意見調整用戶偏好，並推理結構描述中哪些欄位需要更新。
3. <strong>生成及執行查詢</strong>: 系統會根據新的偏好生成及執行查詢，以擷取最新的航班及酒店資料。

以下是融入這些概念後更新的 Python 程式碼範例：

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

#### 說明－根據意見預訂

1. <strong>結構描述感知</strong>: 此 `schema` 字典定義了應如何根據意見調整偏好。當中包括例如 `favorites` 及 `avoid`等欄位，並有相應的調整。
2. **調整偏好 (`adjust_based_on_feedback` 方法)**: 此方法會根據用戶意見調整偏好。
3. **根據環境調整 (`adjust_based_on_environment` 方法)**: 此方法會根據結構描述及意見自訂調整方式。
4. <strong>生成及執行查詢</strong>: 系統會生成程式碼，根據調整後的偏好擷取最新的航班及酒店資料，並模擬執行這些查詢。
5. <strong>編排行程</strong>: 系統會根據最新的航班、酒店及景點資料建立更新後的行程。

透過讓系統感知環境，並根據結構描述進行推理，它便能生成更準確、更切合需要的查詢，從而提供更好的旅行建議及更個人化的用戶體驗。

### 將 SQL 用作檢索增強生成 (RAG) 技術

SQL（結構化查詢語言） (結構化查詢語言) 是一種與資料庫互動的強大工具。當 SQL 作為檢索增強生成 (RAG) 方法的一部分時，可以從資料庫擷取相關資料，為 AI 代理生成回應或採取行動提供依據。以下讓我們探討如何在 Travel Agent 中將 SQL 用作 RAG 技術。

#### 核心概念

1. <strong>資料庫互動</strong>:
   - SQL 用於查詢資料庫、擷取相關資訊及處理資料。
   - 範例：從旅行資料庫擷取航班詳情、酒店資訊及景點資料。

2. **與 RAG 整合**:
   - 根據用戶輸入及偏好生成 SQL 查詢。
   - 然後使用擷取的資料生成個人化建議或採取相應行動。

3. <strong>動態查詢生成</strong>:
   - AI 代理會根據情境及用戶需求生成動態 SQL 查詢。
   - 範例：自訂 SQL 查詢，根據預算、日期及興趣篩選結果。

#### 應用

- <strong>自動生成程式碼</strong>: 為特定任務生成程式碼片段。
- **將 SQL 用作 RAG**: 使用 SQL 查詢處理資料。
- <strong>解決問題</strong>: 建立及執行程式碼以解決問題。

<strong>範例</strong>:
資料分析代理：

1. <strong>任務</strong>: 分析資料集以找出趨勢。
2. <strong>步驟</strong>:
   - 載入資料集。
   - 生成 SQL 查詢以篩選資料。
   - 執行查詢並擷取結果。
   - 生成視覺化圖表及見解。
3. <strong>資源</strong>: 資料集存取權、SQL 功能。
4. <strong>經驗</strong>: 運用以往的結果改善未來的分析。

#### 實際範例：在 Travel Agent 中使用 SQL

1. <strong>收集用戶偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **生成 SQL 查詢**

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

4. <strong>生成建議</strong>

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

2. <strong>酒店查詢</strong>

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. <strong>景點查詢</strong>

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

透過將 SQL 融入檢索增強生成 (RAG) 技術，Travel Agent 等 AI 代理便能動態擷取及運用相關資料，提供準確而個人化的建議。

### 後設認知範例

為了展示後設認知的實作方式，讓我們建立一個簡單的代理，使其 <em>反思其決策過程</em> 並在解決問題時進行反思。在此範例中，我們會建立一個系統，讓代理嘗試選出最合適的酒店，同時評估自身的推理方式，並在犯錯或作出欠佳選擇時調整策略。

我們會透過一個簡單範例進行模擬：代理根據價格及品質的組合選擇酒店，並對自己的決定作出「反思」及相應調整。

#### 這如何體現後設認知：

1. <strong>初步決策</strong>: 代理會選擇最便宜的酒店，而未有考慮品質所帶來的影響。
2. <strong>反思與評估</strong>: 作出初步選擇後，代理會根據用戶意見檢查酒店是否「不理想」。如果發現酒店品質太差，就會反思自己的推理方式。
3. <strong>調整策略</strong>: 代理會根據反思調整策略，從「最便宜」改為「highest_quality」，從而改善日後的決策過程。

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

#### 代理的後設認知能力

關鍵在於代理能夠：
- 評估先前的選擇及決策過程。
- 根據反思調整策略，也就是實際運用後設認知。

這是一種簡單的後設認知形式，系統能夠根據內部意見調整其推理過程。

### 總結

後設認知是一種強大的工具，能大幅提升 AI 代理的能力。透過融入後設認知流程，你可以設計出更智能、靈活及高效的代理。請參閱其他資源，進一步探索 AI 代理中引人入勝的後設認知領域。

### 對後設認知設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 上一課

[多代理設計模式](../08-multi-agent/README.md)

## 下一課

[生產環境中的 AI 代理](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->