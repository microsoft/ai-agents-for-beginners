[![多代理設計](../../../translated_images/zh-HK/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(按一下上方圖片觀看本課程影片)_
# AI 代理中的後設認知

## 簡介

此 [Python 筆記本](./code_samples/09-python-agent-framework.ipynb) 會在 Foundry 專案中使用你的 CLI 登入資料執行。請按照 [課程設定指引](../00-course-setup/README.md#verify-your-setup)操作；下方另一個範例中顯示的 API 金鑰並非執行筆記本所需。

歡迎來到 AI 代理後設認知課程! 本章為初學者而設，適合對 AI 代理如何思考自身思考過程感到好奇的讀者。完成本課程後，你將理解重要概念，並掌握實用範例，應用於 AI 代理設計中的後設認知。

## 學習目標

完成本課程後，你將能夠：

1. 理解代理定義中推理循環的含意。
2. 運用規劃和評估技巧，協助具備自我修正能力的代理。
3. 建立能夠操作程式碼以完成任務的代理。

## 後設認知簡介

後設認知是指涉及思考自身思考的高階認知過程。對 AI 代理而言，這代表能夠憑藉自我認知和過往經驗，評估並調整自身行動。後設認知，亦即「思考思考」，是代理式 AI 系統發展中的重要概念。它讓 AI 系統認知自身內部流程，並能相應地監察、調節和調整自身行為，就像我們觀察現場情況或審視問題時一樣。這種自我認知有助 AI 系統作出更好的決定、找出錯誤，並隨時間提升表現——再次連繫到圖靈測試，以及 AI 是否會接管一切的辯論。

在代理式 AI 系統中，後設認知有助應對多項挑戰，例如：
- 透明度：確保 AI 系統能解釋其推理和決定。
- 推理：提升 AI 系統整合資訊和作出合理決定的能力。
- 適應：讓 AI 系統能適應新環境和不斷變化的情況。
- 感知：提升 AI 系統識別和解讀環境資料的準確度。

### 甚麼是後設認知？

後設認知，即「思考思考」，是一種涉及自我認知和自我調節認知過程的高階認知過程。在 AI 領域，後設認知讓代理能夠評估並調整其策略和行動，從而提升解決問題和作出決策的能力。了解後設認知，有助你設計出不但更聰明，而且更靈活、更有效率的 AI 代理。真正具備後設認知時，你會看到 AI 明確地推理自身的推理過程。

例子：「我優先選擇較便宜的航班，因為……我可能漏掉了直航航班，讓我重新查看一次。」
記錄它如何或為何選擇某條路線。
- 留意到自己因過度依賴用戶上次的偏好而犯錯，因此會修改決策策略，而不只是更改最終建議。
- 診斷模式，例如：「每當我看到用戶提到『太擠迫』，我不應只移除某些景點，還應反思：如果我總是按人氣排名，自己挑選『熱門景點』的方法便有缺陷。」

### 後設認知對 AI 代理的重要性

後設認知在 AI 代理設計中扮演重要角色，原因如下：

![後設認知的重要性](../../../translated_images/zh-HK/importance-of-metacognition.b381afe9aae352f7.webp)

- 自我反思：代理可以評估自身表現，並找出有待改進之處。
- 適應能力：代理可以根據過往經驗和不斷變化的環境調整策略。
- 錯誤修正：代理可以自主偵測和修正錯誤，從而得出更準確的結果。
- 資源管理：代理可以透過規劃和評估行動，善用時間和運算能力等資源。

## AI 代理的組成部分

在深入探討後設認知流程之前，必須先了解 AI 代理的基本組成部分。AI 代理通常包括：

- 角色設定：代理的個性和特徵，決定它如何與用戶互動。
- 工具：代理可執行的能力和功能。
- 技能：代理具備的知識和專長。

這些組成部分互相配合，形成一個能執行特定任務的「專業單位」。

<strong>例子</strong>:
試想一個旅行代理服務：它不但會為你規劃假期，還會根據即時資料和過往客戶旅程經驗調整行程。

### 例子：旅行代理服務中的後設認知

想像你正在設計一項由 AI 驅動的旅行代理服務。這個名為「Travel Agent」的代理會協助用戶規劃假期。若要加入後設認知，Travel Agent 便需要憑藉自我認知和過往經驗評估並調整自身行動。以下說明後設認知可以如何發揮作用：

#### 目前任務

目前的任務是協助用戶規劃巴黎之旅。

#### 完成任務的步驟

1. <strong>收集用戶偏好</strong>: 詢問用戶的旅遊日期、預算、興趣 (例如博物館、美食、購物)，以及任何特定要求。
2. <strong>檢索資訊</strong>: 搜尋符合用戶偏好的航班選項、住宿、景點和餐廳。
3. <strong>產生建議</strong>: 提供個人化行程，包括航班詳情、酒店預訂和建議活動。
4. <strong>根據意見調整</strong>: 徵求用戶對建議的意見，並作出所需調整。

#### 所需資源

- 取得航班和酒店預訂資料庫。
- 巴黎景點和餐廳的資訊。
- 過往互動中收集的用戶意見資料。

#### 經驗與自我反思

Travel Agent 運用後設認知評估自身表現，並從過往經驗中學習。例如：

1. <strong>分析用戶意見</strong>: Travel Agent 會檢視用戶意見，判斷哪些建議受歡迎、哪些不受歡迎，並據此調整日後的建議。
2. <strong>適應能力</strong>: 如果用戶曾表示不喜歡人多的地方，Travel Agent 日後便會避免在繁忙時段推薦熱門旅遊景點。
3. <strong>錯誤修正</strong>: 如果 Travel Agent 過往曾犯錯，例如建議一間已客滿的酒店，它便會學懂在提出建議前更仔細地核實空房情況。

#### 開發者實例

以下是加入後設認知時，Travel Agent 程式碼可能採用的簡化範例：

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

#### 後設認知的重要性

- <strong>自我反思</strong>: 代理可以分析自身表現，並找出有待改進之處。
- <strong>適應能力</strong>: 代理可以根據意見和不斷變化的情況調整策略。
- <strong>錯誤修正</strong>: 代理可以自主偵測和修正錯誤。
- <strong>資源管理</strong>: 代理可以善用時間和運算能力等資源。

加入後設認知後，Travel Agent 能提供更個人化、更準確的旅遊建議，提升整體用戶體驗。

---

## 2. 代理中的規劃

規劃是 AI 代理行為的重要一環。它涉及列出達成目標所需的步驟，並考慮目前狀態、資源和可能遇到的障礙。

### 規劃要素

- <strong>目前任務</strong>: 清楚界定任務。
- <strong>完成任務的步驟</strong>: 把任務拆解成易於處理的步驟。
- <strong>所需資源</strong>: 識別所需資源。
- <strong>經驗</strong>: 運用過往經驗為規劃提供參考。

<strong>例子</strong>:
以下是 Travel Agent 協助用戶有效規劃行程時需要採取的步驟：

### Travel Agent 的步驟

1. <strong>收集用戶偏好</strong>
   - 詢問用戶的旅遊日期、預算、興趣，以及任何特定要求。
   - 例子：「你打算甚麼時候去旅行？」「你的預算範圍是多少？」「你度假時喜歡參加甚麼活動？」

2. <strong>檢索資訊</strong>
   - 根據用戶偏好搜尋相關旅遊選項。
   - <strong>航班</strong>: 尋找符合用戶預算和偏好旅遊日期的可選航班。
   - <strong>住宿</strong>: 尋找符合用戶對地點、價格和設施偏好的酒店或出租住宿。
   - <strong>景點和餐廳</strong>: 找出符合用戶興趣的熱門景點、活動和餐飲選項。

3. <strong>產生建議</strong>
   - 把檢索到的資訊整理成個人化行程。
   - 提供航班選項、酒店預訂和建議活動等詳情，並確保建議符合用戶的偏好。

4. <strong>向用戶呈交行程</strong>
   - 與用戶分享建議行程，供其審閱。
   - 例子：「以下是為你巴黎之旅建議的行程，包括航班詳情、酒店預訂，以及建議活動和餐廳清單。請告訴我你的想法!"

5. <strong>收集意見</strong>
   - 徵求用戶對建議行程的意見。
   - 例子：「你喜歡這些航班選項嗎？」「這間酒店適合你的需要嗎？」「有沒有想新增或刪除的活動？」

6. <strong>根據意見調整</strong>
   - 根據用戶意見修改行程。
   - 按需要更改航班、住宿和活動建議，令其更符合用戶偏好。

7. <strong>最後確認</strong>
   - 向用戶呈交更新後的行程作最後確認。
   - 例子：「我已根據你的意見作出調整。以下是更新後的行程。你覺得一切都合適嗎？」

8. <strong>預訂並確認預約</strong>
   - 用戶批准行程後，便安排預訂航班、住宿和任何預先計劃的活動。
   - 向用戶發送確認詳情。

9. <strong>提供持續支援</strong>
   - 在旅程前和旅程期間，隨時協助用戶處理任何變更或額外要求。
   - 例子：「如果你在旅程期間需要任何進一步協助，隨時聯絡我!"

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

首先，讓我們了解 RAG 工具與預先載入上下文之間的分別

![RAG 與上下文載入](../../../translated_images/zh-HK/rag-vs-context.9eae588520c00921.webp)

### 檢索增強生成 (RAG)

RAG 結合檢索系統和生成模型。收到查詢時，檢索系統會從外部來源擷取相關文件或資料，再以檢索到的資訊補充生成模型的輸入。這有助模型產生更準確、切合上下文的回應。

在 RAG 系統中，代理會從知識庫檢索相關資訊，並用它產生合適的回應或採取行動。

### 修正型 RAG 方法

修正型 RAG 方法着重運用 RAG 技術修正錯誤，並提升 AI 代理的準確度。做法包括：

1. <strong>提示技巧</strong>: 使用特定提示，引導代理檢索相關資訊。
2. <strong>工具</strong>: 實作演算法和機制，讓代理能評估檢索資訊的相關性，並產生準確回應。
3. <strong>評估</strong>: 持續評估代理的表現，並作出調整以提升其準確度和效率。

#### 例子：搜尋代理中的修正型 RAG

試想一個從網絡檢索資訊以回答用戶查詢的搜尋代理。修正型 RAG 方法可能包括：

1. <strong>提示技巧</strong>: 根據用戶輸入擬定搜尋查詢。
2. <strong>工具</strong>: 使用自然語言處理和機器學習演算法為搜尋結果排序和篩選。
3. <strong>評估</strong>: 分析用戶意見，找出並修正檢索資訊中的錯誤。

### Travel Agent 中的修正型 RAG

修正型 RAG (檢索增強生成) 可提升 AI 檢索和生成資訊的能力，同時修正任何錯誤。讓我們看看 Travel Agent 如何運用修正型 RAG 方法，提供更準確、更切合需求的旅遊建議。

做法包括：

- **提示技巧:** 使用特定提示，引導代理檢索相關資訊。
- **工具:** 實作演算法和機制，讓代理能評估檢索資訊的相關性，並產生準確回應。
- **評估:** 持續評估代理的表現，並作出調整以提升其準確度和效率。

#### 在 Travel Agent 中實作修正型 RAG 的步驟

1. <strong>初次與用戶互動</strong>
   - Travel Agent 向用戶收集初步偏好，例如目的地、旅遊日期、預算和興趣。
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
   - Travel Agent 根據用戶偏好，檢索航班、住宿、景點和餐廳的資訊。
   - 例子：

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>產生初步建議</strong>
   - Travel Agent 運用檢索到的資訊，產生個人化行程。
   - 例子：

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>收集用戶意見</strong>
   - Travel Agent 徵求用戶對初步建議的意見。
   - 例子：

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **修正型 RAG 流程**
   - <strong>提示技巧</strong>: Travel Agent 根據用戶意見擬定新的搜尋查詢。
     - 例子：

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>工具</strong>: Travel Agent 運用演算法為新的搜尋結果排序和篩選，並根據用戶意見着重考慮相關性。
     - 例子：

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>評估</strong>: Travel Agent 透過分析用戶意見，持續評估建議的相關性和準確度，並作出所需調整。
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

預先載入上下文是指在處理查詢之前，先將相關上下文或背景資料載入模型。這表示模型從一開始便可以存取這些資料，無需在處理過程中檢索額外資料，亦有助模型產生資訊更充足的回應。

以下是以 Python 編寫的旅遊代理應用程式中，預先載入上下文的簡化示例：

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

1. **初始化 (`__init__` 方法)**: 此 `TravelAgent` 類別會預先載入一個字典，其中包含巴黎、東京、紐約和悉尼等熱門目的地的資料。字典包括各目的地的國家、貨幣、語言和主要景點等詳細資訊。

2. **檢索資訊 (`get_destination_info` 方法)**: 當使用者查詢特定目的地時， `get_destination_info` 方法會從預先載入的上下文字典中擷取相關資訊。

透過預先載入上下文，旅遊代理應用程式可以快速回應使用者查詢，無需即時從外部來源擷取這些資訊。這令應用程式更有效率，反應亦更迅速。

### 在反覆迭代前，先以目標建立計劃

以目標建立計劃，指的是先確立明確的目標或預期成果。預先定義目標後，模型便可以在反覆迭代的過程中以此作為指引。這有助確保每次迭代都更接近理想成果，令整個過程更有效率，亦更聚焦。

以下是以 Python 編寫的旅遊代理中，在反覆迭代前先以目標建立旅遊計劃的示例：

### 情境

旅遊代理希望為客戶規劃度身訂造的假期。目標是根據客戶的喜好和預算，制定一份令客戶最滿意的行程。

### 步驟

1. 確定客戶的喜好和預算。
2. 根據這些喜好建立初步計劃。
3. 反覆迭代並完善計劃，以提升客戶的滿意度。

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

1. **初始化 (`__init__` 方法)**: 此 `TravelAgent` 類別會以一系列潛在目的地初始化，每個目的地都具有名稱、費用和活動類型等屬性。

2. **建立計劃 (`bootstrap_plan` 方法)**: 此方法會根據客戶的喜好和預算建立初步旅遊計劃。它會逐一檢查目的地清單，並將符合客戶喜好且符合預算的目的地加入計劃。

3. **比對喜好 (`match_preferences` 方法)**: 此方法會檢查某個目的地是否符合客戶的喜好。

4. **反覆完善計劃 (`iterate_plan` 方法)**: 此方法會嘗試以更合適的目的地取代計劃中的每個目的地，並考慮客戶的喜好和預算限制，藉此完善初步計劃。

5. **計算費用 (`calculate_cost` 方法)**: 此方法會計算目前計劃的總費用，包括可能新增的目的地。

#### 使用示例

- <strong>初步計劃</strong>: 旅遊代理根據客戶對觀光的喜好，以及 $2000.
- <strong>完善後的計劃</strong>: 旅遊代理會反覆完善計劃，以配合客戶的喜好和預算。

透過以明確目標建立計劃 (例如，令客戶最滿意) 並反覆完善計劃，旅遊代理便能為客戶制定度身訂造且經過最佳化的行程。這種方法可確保旅遊計劃從一開始便符合客戶的喜好和預算，並在每次迭代後有所改善。

### 善用 LLM 重新排序和評分

大型語言模型 (LLM) 可透過評估檢索所得文件或生成回應的相關性和質素，來進行重新排序和評分。運作方式如下：

**檢索:** 初步檢索步驟會根據查詢擷取一組候選文件或回應。

**重新排序:** LLM 會評估這些候選項目，並根據其相關性和質素重新排序。這個步驟可確保最相關且質素最高的資訊優先呈現。

**評分:** LLM 會為每個候選項目評分，以反映其相關性和質素，協助選出最適合使用者的回應或文件。

善用 LLM 重新排序和評分，系統便能提供更準確、更切合上下文的資訊，改善整體使用者體驗。

以下是旅遊代理如何使用大型語言模型 (LLM) 根據使用者喜好，以 Python 為旅遊目的地重新排序和評分的示例：

#### 情境：根據喜好規劃旅遊

旅遊代理希望根據客戶的喜好，推薦最合適的旅遊目的地。LLM 會協助重新排序目的地並評分，確保優先呈現最相關的選項。

#### 步驟：

1. 收集使用者的喜好。
2. 擷取潛在旅遊目的地清單。
3. 使用 LLM 根據使用者的喜好，為目的地重新排序和評分。

以下說明如何更新之前的示例，以使用 Azure OpenAI Services：

#### 要求

1. 你需要有 Azure 訂用帳戶。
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

#### 程式碼說明－Preference Booker

1. <strong>初始化</strong>: 此 `TravelAgent` 類別會以一系列潛在旅遊目的地初始化，每個目的地都具有名稱和描述等屬性。

2. **取得建議 (`get_recommendations` 方法)**: 此方法會根據使用者的喜好，為 Azure OpenAI 服務建立提示，並向 Azure OpenAI API 發出 HTTP POST 要求，以取得重新排序和評分後的目的地。

3. **產生提示 (`generate_prompt` 方法)**: 此方法會為 Azure OpenAI 建構提示，其中包括使用者的喜好和目的地清單。提示會指引模型根據提供的喜好，為目的地重新排序和評分。

4. **API 呼叫**: 此 `requests` 程式庫用於向 Azure OpenAI API 端點發出 HTTP POST 要求。回應包含重新排序和評分後的目的地。

5. <strong>使用示例</strong>: 旅遊代理會收集使用者的喜好 (例如，對觀光和多元文化的興趣) 並使用 Azure OpenAI 服務取得重新排序和評分後的旅遊目的地建議。

請確保將 `your_azure_openai_api_key` 替換為你實際的 Azure OpenAI API 金鑰，並將 `https://your-endpoint.com/...` 替換為 Azure OpenAI 部署的實際端點 URL。

善用 LLM 重新排序和評分，旅遊代理便能向客戶提供更個人化、更切合需要的旅遊建議，提升整體體驗。

### RAG：提示技巧還是工具

檢索增強生成 (RAG) 既可以是提示技巧，亦可以是 AI 代理開發中的工具。了解兩者的分別，有助你在專案中更有效地運用 RAG。

#### 作為提示技巧的 RAG

**甚麼是提示技巧?**

- 作為提示技巧時，RAG 會透過擬定特定查詢或提示，引導系統從大型語料庫或資料庫中檢索相關資訊，然後利用這些資訊生成回應或執行動作。

**運作方式:**

1. <strong>擬定提示</strong>: 根據目前任務或使用者輸入，建立結構完善的提示或查詢。
2. <strong>檢索資訊</strong>: 使用提示從現有知識庫或資料集中搜尋相關資料。
3. <strong>生成回應</strong>: 將檢索所得資訊與生成式 AI 模型結合，產生全面連貫的回應。

<strong>旅遊代理示例</strong>:

- 使用者輸入：「我想參觀巴黎的博物館。」
- 提示：「找出巴黎最熱門的博物館。」
- 檢索所得資訊：羅浮宮、奧賽博物館等的詳細資料。
- 生成的回應：「以下是巴黎一些最熱門的博物館：羅浮宮、奧賽博物館和龐比度中心。」

#### 作為工具的 RAG

**甚麼是工具?**

- 作為工具時，RAG 是一個整合式系統，可自動執行檢索和生成流程，讓開發人員更容易實作複雜的 AI 功能，而無需為每個查詢手動編寫提示。

**運作方式:**

1. <strong>整合</strong>: 將 RAG 嵌入 AI 代理的架構，讓它自動處理檢索和生成工作。
2. <strong>自動化</strong>: 此工具會管理整個流程，從接收使用者輸入到生成最終回應，無需為每個步驟明確提供提示。
3. <strong>效率</strong>: 透過簡化檢索和生成流程，提升代理的效能，令回應更快速、更準確。

<strong>旅遊代理示例</strong>:

- 使用者輸入：「我想參觀巴黎的博物館。」
- RAG 工具：自動檢索博物館相關資訊並生成回應。
- 生成的回應：「以下是巴黎一些最熱門的博物館：羅浮宮、奧賽博物館和龐比度中心。」

### 比較

| 比較項目                 | 提示技巧                                        | 工具                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手動與自動</strong>| 為每個查詢手動擬定提示。               | 自動執行檢索和生成流程。       |
| <strong>控制</strong>            | 對檢索流程有較多控制。             | 簡化並自動執行檢索和生成流程。|
| <strong>靈活性</strong>        | 可根據特定需要自訂提示。      | 更適合大規模實作。       |
| <strong>複雜程度</strong>         | 需要編寫和調整提示。                  | 更容易整合到 AI 代理的架構中。 |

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

評估相關性是衡量 AI 代理效能的重要一環。這可確保代理檢索和生成的資訊恰當、準確，並對使用者有用。以下會探討如何評估 AI 代理的相關性，包括實際示例和技巧。

#### 評估相關性的關鍵概念

1. <strong>上下文感知</strong>:
   - 代理必須理解使用者查詢的上下文，才能檢索和生成相關資訊。
   - 示例：如果使用者詢問「巴黎最好的餐廳」，代理應考慮使用者的喜好，例如菜式類型和預算。

2. <strong>準確性</strong>:
   - 代理提供的資訊應符合事實並且最新。
   - 示例：推薦目前仍在營業且評價良好的餐廳，而非過時或已結業的選項。

3. <strong>使用者意圖</strong>:
   - 代理應推斷使用者查詢背後的意圖，從而提供最相關的資訊。
   - 示例：如果使用者詢問「價格相宜的酒店」，代理應優先推薦較便宜的選項。

4. <strong>回饋循環</strong>:
   - 持續收集和分析使用者回饋，有助代理完善相關性評估流程。
   - 示例：納入使用者對以往建議的評分和回饋，以改善日後的回應。

#### 評估相關性的實用技巧

1. <strong>相關性評分</strong>:
   - 根據每個檢索項目與使用者查詢及喜好的符合程度，為其評定相關性分數。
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
   - 使用 NLP 技巧理解使用者的查詢並檢索相關資訊。
   - 示例：

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>整合使用者回饋</strong>:
   - 收集使用者對所提供建議的回饋，並用於調整日後的相關性評估。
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

#### 示例：評估旅遊代理的相關性

以下是旅遊代理評估旅遊建議相關性的實際示例：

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

按意圖搜尋是指理解和詮釋使用者查詢背後的目的或目標，以檢索和生成最相關、最有用的資訊。這種方法不只比對關鍵字，而是着重掌握使用者的實際需要和上下文。

#### 按意圖搜尋的關鍵概念

1. <strong>理解使用者意圖</strong>:
   - 使用者意圖主要可分為三種類型：資訊型、導航型和交易型。
     - <strong>資訊型意圖</strong>: 使用者希望了解某個主題的資訊 (例如：「巴黎有哪些最好的博物館？」).
     - <strong>導航型意圖</strong>: 使用者希望前往特定網站或網頁 (例如：「羅浮宮官方網站」).
     - <strong>交易型意圖</strong>: 使用者希望完成交易，例如預訂航班或購物 (例如：「預訂前往巴黎的航班」).

2. <strong>上下文感知</strong>:
   - 分析使用者查詢的上下文，有助準確識別其意圖。這包括考慮以往互動、使用者喜好，以及目前查詢的具體細節。

3. **自然語言處理 (NLP)**:
   - 系統會運用 NLP 技巧理解和詮釋使用者以自然語言提出的查詢，包括實體識別、情感分析和查詢解析等工作。

4. <strong>個人化</strong>:
   - 根據使用者的歷史紀錄、喜好和回饋個人化搜尋結果，可提升檢索資訊的相關性。

#### 實際示例：旅遊代理按意圖搜尋

以下以旅遊代理為例，看看如何實作按意圖搜尋。

1. <strong>收集使用者偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>了解使用者意圖</strong>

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

## 4. 以程式碼生成作為工具

程式碼生成智能體會使用 AI 模型編寫及執行程式碼，以解決複雜問題並自動化工作。

### 程式碼生成智能體

程式碼生成智能體會使用生成式 AI 模型編寫及執行程式碼。這些智能體可以解決複雜問題、自動化工作，並透過生成及執行各種程式語言的程式碼，提供有價值的見解。

#### 實際應用

1. <strong>自動生成程式碼</strong>: 為特定工作生成程式碼片段，例如資料分析、網頁擷取或機器學習。
2. **以 SQL 作為 RAG**: 使用 SQL 查詢從資料庫擷取及操作資料。
3. <strong>解決問題</strong>: 建立及執行程式碼以解決特定問題，例如最佳化演算法或分析資料。

#### 範例：用於資料分析的程式碼生成智能體

假設你正在設計一個程式碼生成智能體。它可能會這樣運作：

1. <strong>工作</strong>: 分析資料集，以識別趨勢和模式。
2. <strong>步驟</strong>:
   - 將資料集載入資料分析工具。
   - 生成 SQL 查詢，以篩選及彙總資料。
   - 執行查詢並擷取結果。
   - 使用結果生成視覺化內容及見解。
3. <strong>所需資源</strong>: 存取資料集、資料分析工具及 SQL 功能。
4. <strong>經驗</strong>: 使用過往分析結果，提升未來分析的準確度和相關性。

### 範例：用於旅行代理的程式碼生成智能體

在此範例中，我們會設計一個名為 Travel Agent 的程式碼生成智能體，透過生成及執行程式碼，協助使用者規劃旅程。這個智能體可以處理各種工作，例如取得旅遊選項、篩選結果，以及使用生成式 AI 編排行程。

#### 程式碼生成智能體概覽

1. <strong>收集使用者偏好</strong>: 收集使用者輸入的資料，例如目的地、旅遊日期、預算和興趣。
2. <strong>生成程式碼以取得資料</strong>: 生成程式碼片段，以擷取航班、酒店和景點的資料。
3. <strong>執行生成的程式碼</strong>: 執行生成的程式碼，以取得即時資訊。
4. <strong>生成行程</strong>: 將取得的資料整理成個人化旅遊計劃。
5. <strong>根據意見調整</strong>: 接收使用者意見，並在有需要時重新生成程式碼，以改善結果。

#### 逐步實作

1. <strong>收集使用者偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>生成程式碼以取得資料</strong>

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

4. <strong>生成行程</strong>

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

### 運用環境感知和推理

根據資料表的結構描述進行推理，並運用環境感知能力，確實可以提升查詢生成流程。

以下是如何實現的範例：

1. <strong>了解結構描述</strong>: 系統會了解資料表的結構描述，並運用這些資訊為查詢生成提供依據。
2. <strong>根據意見調整</strong>: 系統會根據意見調整使用者偏好，並推理結構描述中哪些欄位需要更新。
3. <strong>生成及執行查詢</strong>: 系統會根據新的偏好生成及執行查詢，以取得更新的航班和酒店資料。

以下是融入這些概念的更新版 Python 程式碼範例：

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

1. <strong>結構描述感知</strong>: 該 `schema` 字典會定義應如何根據意見調整偏好。當中包括 `favorites` 和 `avoid`等欄位，以及相應的調整方式。
2. **調整偏好 (`adjust_based_on_feedback` 方法)**: 此方法會根據使用者意見和結構描述調整偏好。
3. **根據環境進行調整 (`adjust_based_on_environment` 方法)**: 此方法會根據結構描述和意見自訂調整方式。
4. <strong>生成及執行查詢</strong>: 系統會生成程式碼，以根據調整後的偏好取得更新的航班和酒店資料，並模擬執行這些查詢。
5. <strong>生成行程</strong>: 系統會根據新的航班、酒店和景點資料建立更新的行程。

透過讓系統感知環境，並根據結構描述進行推理，系統便能生成更準確且切合需要的查詢，從而提供更佳的旅遊推薦和更個人化的使用者體驗。

### 使用 SQL 作為檢索增強生成 (RAG) 技術

SQL (結構化查詢語言) 是用來與資料庫互動的強大工具。將 SQL 用作檢索增強生成 (RAG) 方法的一部分時，SQL 可以從資料庫擷取相關資料，為 AI 智能體生成回應或採取行動提供資訊。以下探討如何在 Travel Agent 的情境中使用 SQL 作為 RAG 技術。

#### 核心概念

1. <strong>資料庫互動</strong>:
   - SQL 用於查詢資料庫、擷取相關資訊及操作資料。
   - 範例：從旅遊資料庫取得航班詳情、酒店資訊和景點資料。

2. **與 RAG 整合**:
   - 根據使用者輸入和偏好生成 SQL 查詢。
   - 然後使用擷取的資料生成個人化建議或採取行動。

3. <strong>動態生成查詢</strong>:
   - AI 智能體會根據情境和使用者需要生成動態 SQL 查詢。
   - 範例：自訂 SQL 查詢，根據預算、日期和興趣篩選結果。

#### 應用

- <strong>自動生成程式碼</strong>: 為特定工作生成程式碼片段。
- **以 SQL 作為 RAG**: 使用 SQL 查詢操作資料。
- <strong>解決問題</strong>: 建立及執行程式碼以解決問題。

<strong>範例</strong>:
資料分析智能體：

1. <strong>工作</strong>: 分析資料集以找出趨勢。
2. <strong>步驟</strong>:
   - 載入資料集。
   - 生成 SQL 查詢以篩選資料。
   - 執行查詢並擷取結果。
   - 生成視覺化內容及見解。
3. <strong>資源</strong>: 資料集存取權、SQL 功能。
4. <strong>經驗</strong>: 使用過往結果改善未來分析。

#### 實際範例：在 Travel Agent 中使用 SQL

1. <strong>收集使用者偏好</strong>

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

透過將 SQL 用作檢索增強生成 (RAG) 技術的一部分，Travel Agent 等 AI 智能體可以動態擷取及運用相關資料，提供準確且個人化的建議。

### 元認知範例

為了示範元認知的實作方式，我們來建立一個簡單的智能體，讓它 <em>反思自己的決策過程</em> 並在解決問題時進行反思。在此範例中，我們會建立一個系統，讓智能體嘗試選出最佳酒店，然後評估自身的推理方式，並在犯錯或作出欠佳選擇時調整策略。

我們會透過一個基本範例模擬這個過程：智能體根據價格和質素的組合來選擇酒店，並會「反思」自己的決定，適時作出調整。

#### 這如何展示元認知：

1. <strong>初步決策</strong>: 智能體會選擇最便宜的酒店，而不會考慮質素所帶來的影響。
2. <strong>反思與評估</strong>: 作出初步選擇後，智能體會根據使用者意見，檢查酒店是否是「差勁」的選擇。如果發現酒店質素太低，便會反思自己的推理方式。
3. <strong>調整策略</strong>: 智能體會根據反思調整策略，從「最便宜」轉為「highest_quality」，從而改善未來反覆執行時的決策過程。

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

#### 智能體的元認知能力

關鍵在於智能體具備以下能力：
- 評估之前的選擇和決策過程。
- 根據反思調整策略，即展現元認知。

這是一種簡單的元認知形式，系統能夠根據內部意見調整其推理過程。

### 總結

元認知是一種強大的工具，能大幅提升 AI 智能體的能力。透過納入元認知流程，你可以設計出更智能、更靈活和更有效率的智能體。請參閱其他資源，進一步探索 AI 智能體中引人入勝的元認知領域。

### 對元認知設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並獲得 AI 智能體問題的解答。

## 上一課

[多智能體設計模式](../08-multi-agent/README.md)

## 下一課

[正式環境中的 AI 智能體](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->