[![多智能体设计](../../../translated_images/zh-CN/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(点击上方图片观看本课视频)_
# AI 智能体中的元认知

## 简介

[Python notebook](./code_samples/09-python-agent-framework.ipynb) 在 Foundry 项目中运行，使用你的 CLI 登录信息。请按照[课程设置](../00-course-setup/README.md#verify-your-setup)进行操作；下面单独示例中显示的 API 密钥并非运行 notebook 所必需。

欢迎学习 AI 智能体中的元认知课程！本章面向初学者，旨在帮助大家了解 AI 智能体如何思考自身的思维过程。完成本课后，你将理解关键概念，并掌握可用于在 AI 智能体设计中应用元认知的实用示例。

## 学习目标

完成本课后，你将能够：

1. 理解智能体定义中推理循环的影响。
2. 使用规划和评估技术帮助智能体自我纠正。
3. 创建能够操作代码以完成任务的智能体。

## 元认知简介

元认知是指涉及思考自身思维过程的高阶认知过程。对于 AI 智能体来说，这意味着能够基于自我意识和过往经验评估并调整自身行为。元认知，即“思考思维”，是智能体 AI 系统开发中的一个重要概念。它涉及 AI 系统对自身内部过程有所觉察，并能够相应地监控、调节和调整自身行为。这就像我们观察周围环境或审视问题时所做的那样。这种自我意识可以帮助 AI 系统做出更好的决策、发现错误并随着时间推移提升表现——再次回到图灵测试，以及 AI 是否会接管世界这一争论。

在智能体 AI 系统的背景下，元认知有助于应对以下几项挑战：
- 透明度：确保 AI 系统能够解释其推理和决策。
- 推理：增强 AI 系统综合信息并做出合理决策的能力。
- 适应：使 AI 系统能够适应新环境和不断变化的条件。
- 感知：提高 AI 系统识别和解读来自周围环境的数据的准确性。

### 什么是元认知？

元认知，即“思考思维”，是一种高阶认知过程，涉及对自身认知过程的自我觉察和自我调节。在 AI 领域，元认知赋予智能体评估和调整其策略与行动的能力，从而提升解决问题和决策的能力。理解元认知后，你可以设计出不仅更智能，也更具适应性和效率的 AI 智能体。在真正的元认知中，你会看到 AI 明确地对自身推理进行推理。

示例：“我优先选择了更便宜的航班，因为……我可能错过了直飞航班，让我重新检查一下。”
记录它选择某条路线的方式或原因。
- 注意到自己因为过度依赖用户上次的偏好而犯了错误，因此它会修改决策策略，而不只是修改最终建议。
- 诊断如下模式：“每当我看到用户提到‘太拥挤’，我不仅应该去掉某些景点，还应该反思：如果我总是按人气排名，那么我选择‘热门景点’的方法就有问题。”

### 元认知对 AI 智能体的重要性

元认知在 AI 智能体设计中发挥着至关重要的作用，原因如下：

![元认知的重要性](../../../translated_images/zh-CN/importance-of-metacognition.b381afe9aae352f7.webp)

- 自我反思：智能体可以评估自身表现并找出需要改进的方面。
- 适应能力：智能体可以根据过往经验和不断变化的环境修改策略。
- 错误纠正：智能体可以自主检测并纠正错误，从而获得更准确的结果。
- 资源管理：智能体可以通过规划和评估自身行动，优化时间和计算能力等资源的使用。

## AI 智能体的组成部分

在深入了解元认知过程之前，必须先了解 AI 智能体的基本组成部分。AI 智能体通常由以下部分组成：

- 个性：定义智能体与用户互动方式的个性和特征。
- 工具：智能体能够执行的能力和功能。
- 技能：智能体所拥有的知识和专业技能。

这些组成部分协同工作，形成一个能够执行特定任务的“专业能力单元”。

<strong>示例</strong>：
想象一个旅行代理智能体服务，它不仅能为你规划假期，还能根据实时数据和过往客户旅程经验调整路线。

### 示例：旅行代理服务中的元认知

想象一下，你正在设计一项由 AI 驱动的旅行代理服务。这个名为“Travel Agent”的智能体会协助用户规划假期。要融入元认知，Travel Agent 需要基于自我意识和过往经验评估并调整自身行动。下面介绍元认知可以发挥的作用：

#### 当前任务

当前任务是帮助用户规划巴黎之旅。

#### 完成任务的步骤

1. <strong>收集用户偏好</strong>：询问用户的出行日期、预算、兴趣（例如博物馆、美食、购物）以及任何具体要求。
2. <strong>检索信息</strong>：搜索符合用户偏好的航班选项、住宿、景点和餐厅。
3. <strong>生成建议</strong>：提供个性化行程，包括航班详情、酒店预订和推荐活动。
4. <strong>根据反馈调整</strong>：询问用户对建议的反馈，并做出必要调整。

#### 所需资源

- 访问航班和酒店预订数据库。
- 有关巴黎景点和餐厅的信息。
- 以往互动中收集的用户反馈数据。

#### 经验与自我反思

Travel Agent 运用元认知评估自身表现并从过往经验中学习。例如：

1. <strong>分析用户反馈</strong>：Travel Agent 查看用户反馈，判断哪些建议受到好评，哪些没有，并据此调整未来的建议。
2. <strong>适应能力</strong>：如果用户之前提到不喜欢拥挤的地方，Travel Agent 以后就会避免在高峰时段推荐热门旅游景点。
3. <strong>错误纠正</strong>：如果 Travel Agent 过去曾犯过错误，例如推荐已订满的酒店，它就会学会在提出建议前更严格地检查空房情况。

#### 开发者实用示例

以下是一个简化示例，展示 Travel Agent 的代码在融入元认知后可能是什么样子：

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

#### 元认知为何重要

- <strong>自我反思</strong>：智能体可以分析自身表现并找出需要改进的方面。
- <strong>适应能力</strong>：智能体可以根据反馈和不断变化的条件修改策略。
- <strong>错误纠正</strong>：智能体可以自主检测并纠正错误。
- <strong>资源管理</strong>：智能体可以优化资源使用，例如时间和计算能力。

通过融入元认知，Travel Agent 可以提供更加个性化且准确的旅行建议，提升整体用户体验。

---

## 2. 智能体中的规划

规划是 AI 智能体行为的关键组成部分。它涉及制定实现目标所需的步骤，同时考虑当前状态、资源和可能遇到的障碍。

### 规划要素

- <strong>当前任务</strong>：清晰地定义任务。
- <strong>完成任务的步骤</strong>：将任务分解为可管理的步骤。
- <strong>所需资源</strong>：确定必要的资源。
- <strong>经验</strong>：利用过往经验为规划提供参考。

<strong>示例</strong>：
以下是 Travel Agent 为有效协助用户规划行程需要采取的步骤：

### Travel Agent 的步骤

1. <strong>收集用户偏好</strong>
   - 询问用户的出行日期、预算、兴趣以及任何具体要求。
   - 示例：“你计划什么时候出行？”“你的预算范围是多少？”“你度假时喜欢参加哪些活动？”

2. <strong>检索信息</strong>
   - 根据用户偏好搜索相关的旅行选项。
   - <strong>航班</strong>：查找符合用户预算和首选出行日期的可用航班。
   - <strong>住宿</strong>：查找符合用户对位置、价格和设施偏好的酒店或出租房源。
   - <strong>景点和餐厅</strong>：确定符合用户兴趣的热门景点、活动和餐饮选择。

3. <strong>生成建议</strong>
   - 将检索到的信息整理成个性化行程。
   - 提供航班选项、酒店预订和推荐活动等详情，并确保建议符合用户的偏好。

4. <strong>向用户展示行程</strong>
   - 将拟定的行程分享给用户审阅。
   - 示例：“这是为你巴黎之旅推荐的行程，其中包括航班详情、酒店预订，以及推荐活动和餐厅的列表。告诉我你的想法吧！”

5. <strong>收集反馈</strong>
   - 询问用户对拟定行程的反馈。
   - 示例：“你喜欢这些航班选项吗？”“这家酒店符合你的需求吗？”“有没有你想添加或删除的活动？”

6. <strong>根据反馈调整</strong>
   - 根据用户反馈修改行程。
   - 对航班、住宿和活动建议做出必要调整，以更好地符合用户的偏好。

7. <strong>最终确认</strong>
   - 将更新后的行程展示给用户，供其最终确认。
   - 示例：“我已根据你的反馈进行了调整。这是更新后的行程。你觉得一切都合适吗？”

8. <strong>预订并确认</strong>
   - 用户批准行程后，继续预订航班、住宿以及任何预先安排的活动。
   - 向用户发送确认详情。

9. <strong>提供持续支持</strong>
   - 在用户出行前和出行期间，随时协助处理任何变更或其他请求。
   - 示例：“如果你在旅途中还需要任何帮助，随时联系我！”

### 交互示例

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

## 3. 纠错 RAG 系统

首先，让我们从了解 RAG 工具与预先加载上下文之间的区别开始。

![RAG 与上下文加载](../../../translated_images/zh-CN/rag-vs-context.9eae588520c00921.webp)

### 检索增强生成（RAG）

RAG 将检索系统与生成模型结合起来。收到查询时，检索系统会从外部来源获取相关文档或数据，并利用检索到的信息补充生成模型的输入。这有助于模型生成更准确且与上下文更相关的回答。

在 RAG 系统中，智能体从知识库中检索相关信息，并用它生成恰当的回答或采取相应行动。

### 纠错 RAG 方法

纠错 RAG 方法侧重于使用 RAG 技术纠正错误并提升 AI 智能体的准确性。这包括：

1. <strong>提示技术</strong>：使用特定提示引导智能体检索相关信息。
2. <strong>工具</strong>：实现算法和机制，使智能体能够评估检索信息的相关性并生成准确的回答。
3. <strong>评估</strong>：持续评估智能体的表现，并进行调整以提升其准确性和效率。

#### 示例：搜索智能体中的纠错 RAG

设想一个从网络检索信息以回答用户查询的搜索智能体。纠错 RAG 方法可能包括：

1. <strong>提示技术</strong>：根据用户输入编写搜索查询。
2. <strong>工具</strong>：使用自然语言处理和机器学习算法对搜索结果排序和筛选。
3. <strong>评估</strong>：分析用户反馈，以发现并纠正检索信息中的不准确之处。

### Travel Agent 中的纠错 RAG

纠错 RAG（检索增强生成）增强了 AI 检索和生成信息的能力，同时纠正其中的不准确之处。下面来看看 Travel Agent 如何运用纠错 RAG 方法，提供更准确且相关的旅行建议。

其中包括：

- <strong>提示技术：</strong>使用特定提示引导智能体检索相关信息。
- <strong>工具：</strong>实现算法和机制，使智能体能够评估检索信息的相关性并生成准确的回答。
- <strong>评估：</strong>持续评估智能体的表现，并进行调整以提升其准确性和效率。

#### 在 Travel Agent 中实施纠错 RAG 的步骤

1. <strong>初始用户交互</strong>
   - Travel Agent 收集用户的初始偏好，例如目的地、出行日期、预算和兴趣。
   - 示例：

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. <strong>检索信息</strong>
   - Travel Agent 根据用户偏好检索有关航班、住宿、景点和餐厅的信息。
   - 示例：

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. <strong>生成初步建议</strong>
   - Travel Agent 使用检索到的信息生成个性化行程。
   - 示例：

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. <strong>收集用户反馈</strong>
   - Travel Agent 询问用户对初步建议的反馈。
   - 示例：

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **纠错 RAG 流程**
   - <strong>提示技术</strong>：Travel Agent 根据用户反馈编写新的搜索查询。
     - 示例：

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>工具</strong>：Travel Agent 使用算法对新的搜索结果排序和筛选，并根据用户反馈突出显示相关内容。
     - 示例：

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>评估</strong>：Travel Agent 通过分析用户反馈并进行必要调整，持续评估建议的相关性和准确性。
     - 示例：

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### 实用示例

下面是一个简化的 Python 代码示例，展示了如何在 Travel Agent 中融入纠错 RAG 方法：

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

### 预先加载上下文

预先加载上下文是指在处理查询之前，向模型加载相关上下文或背景信息。这意味着模型从一开始就可以访问这些信息，从而帮助它生成信息更充分的回答，而无需在处理过程中检索其他数据。

以下是一个简化示例，展示了如何在 Python 旅行代理应用程序中预先加载上下文：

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

#### 说明

1. **初始化（`__init__` 方法）**：`TravelAgent` 类会预先加载一个字典，其中包含巴黎、东京、纽约和悉尼等热门目的地的信息。该字典包括每个目的地的国家、货币、语言和主要景点等详细信息。

2. **检索信息（`get_destination_info` 方法）**：当用户查询某个特定目的地时，`get_destination_info` 方法会从预先加载的上下文字典中获取相关信息。

通过预先加载上下文，旅行代理应用程序可以快速响应用户查询，无需实时从外部来源检索这些信息。这使应用程序更加高效、响应更迅速。

### 在迭代之前为计划设定目标

为计划设定目标是指从明确的目标或预期结果出发。通过预先定义这一目标，模型可以在整个迭代过程中将其作为指导原则。这有助于确保每次迭代都更接近预期结果，从而使流程更加高效且有针对性。

以下示例展示了如何在 Python 旅行代理应用程序中，在迭代之前为旅行计划设定目标：

### 场景

一位旅行代理想要为客户规划一次定制假期。目标是根据客户的偏好和预算，制定一份最大程度提升客户满意度的旅行行程。

### 步骤

1. 定义客户的偏好和预算。
2. 根据这些偏好创建初始计划。
3. 通过迭代完善计划，以提升客户满意度为优化目标。

#### Python 代码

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

#### 代码说明

1. **初始化（`__init__` 方法）**：`TravelAgent` 类使用一个潜在目的地列表进行初始化，每个目的地都包含名称、费用和活动类型等属性。

2. **创建计划（`bootstrap_plan` 方法）**：此方法根据客户的偏好和预算创建初始旅行计划。它会遍历目的地列表，并将符合客户偏好且费用在预算范围内的目的地添加到计划中。

3. **匹配偏好（`match_preferences` 方法）**：此方法会检查目的地是否符合客户的偏好。

4. **迭代计划（`iterate_plan` 方法）**：此方法会尝试用更合适的目的地替换计划中的每个目的地，从而完善初始计划，同时考虑客户的偏好和预算限制。

5. **计算费用（`calculate_cost` 方法）**：此方法会计算当前计划的总费用，其中包括一个潜在的新目的地。

#### 示例用法

- <strong>初始计划</strong>：旅行代理根据客户对观光的偏好和 2000 美元的预算制定初始计划。
- <strong>完善后的计划</strong>：旅行代理通过迭代计划，根据客户的偏好和预算进行优化。

通过设定明确目标（例如最大程度提升客户满意度）来创建计划，并通过迭代完善计划，旅行代理可以为客户制定定制且经过优化的旅行行程。这种方法能确保旅行计划从一开始就符合客户的偏好和预算，并在每次迭代中不断改进。

### 利用 LLM 进行重新排序和评分

大型语言模型（LLM）可以通过评估检索到的文档或生成的回答的相关性和质量，用于重新排序和评分。其工作方式如下：

**检索：** 初始检索步骤会根据查询获取一组候选文档或回答。

**重新排序：** LLM 会评估这些候选项，并根据它们的相关性和质量重新排序。此步骤可确保最相关、质量最高的信息优先呈现。

**评分：** LLM 会为每个候选项分配分数，以反映其相关性和质量。这有助于为用户选择最佳回答或文档。

利用 LLM 进行重新排序和评分，系统能够提供更准确且与上下文更相关的信息，从而改善整体用户体验。

以下示例展示了旅行代理如何在 Python 中使用大型语言模型（LLM），根据用户偏好对旅行目的地进行重新排序和评分：

#### 场景 - 根据偏好规划旅行

一位旅行代理想要根据客户的偏好推荐最佳旅行目的地。LLM 将帮助对这些目的地重新排序和评分，以确保呈现最相关的选项。

#### 步骤：

1. 收集用户偏好。
2. 检索潜在旅行目的地列表。
3. 使用 LLM 根据用户偏好对目的地重新排序和评分。

以下是如何更新前面的示例以使用 Azure OpenAI 服务：

#### 要求

1. 你需要拥有 Azure 订阅。
2. 创建 Azure OpenAI 资源并获取 API 密钥。

#### Python 代码示例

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

#### 代码说明 - 偏好预订器

1. <strong>初始化</strong>：`TravelAgent` 类使用潜在旅行目的地列表进行初始化，每个目的地都包含名称和描述等属性。

2. **获取推荐（`get_recommendations` 方法）**：此方法会根据用户偏好为 Azure OpenAI 服务生成提示，并向 Azure OpenAI API 发出 HTTP POST 请求，以获取经过重新排序和评分的目的地。

3. **生成提示（`generate_prompt` 方法）**：此方法会为 Azure OpenAI 构造提示，其中包括用户偏好和目的地列表。该提示会指导模型根据提供的偏好对目的地重新排序和评分。

4. **API 调用**：`requests` 库用于向 Azure OpenAI API 终结点发出 HTTP POST 请求。响应中包含经过重新排序和评分的目的地。

5. <strong>示例用法</strong>：旅行代理会收集用户偏好（例如对观光和多元文化的兴趣），并使用 Azure OpenAI 服务获取经过重新排序和评分的旅行目的地推荐。

请务必将 `your_azure_openai_api_key` 替换为你的实际 Azure OpenAI API 密钥，并将 `https://your-endpoint.com/...` 替换为 Azure OpenAI 部署的实际终结点 URL。

利用 LLM 进行重新排序和评分，旅行代理可以向客户提供更加个性化且相关的旅行推荐，提升他们的整体体验。

### RAG：提示技术与工具

检索增强生成（RAG）既可以是提示技术，也可以是 AI 智能体开发中的工具。了解二者之间的区别，有助于你在项目中更有效地利用 RAG。

#### RAG 作为提示技术

**它是什么？**

- 作为一种提示技术，RAG 需要构造特定的查询或提示，以引导系统从大型语料库或数据库中检索相关信息。随后，这些信息会用于生成回答或执行操作。

**工作原理：**

1. <strong>构造提示</strong>：根据当前任务或用户输入，创建结构良好的提示或查询。
2. <strong>检索信息</strong>：使用提示从现有知识库或数据集中搜索相关数据。
3. <strong>生成回答</strong>：将检索到的信息与生成式 AI 模型结合，生成全面且连贯的回答。

<strong>旅行代理示例</strong>：

- 用户输入：“我想参观巴黎的博物馆。”
- 提示：“查找巴黎的顶级博物馆。”
- 检索到的信息：关于卢浮宫博物馆、奥赛博物馆等的信息。
- 生成的回答：“以下是巴黎的一些顶级博物馆：卢浮宫博物馆、奥赛博物馆和蓬皮杜中心。”

#### RAG 作为工具

**它是什么？**

- 作为一种工具，RAG 是一个集成系统，可自动执行检索和生成流程，使开发者无需为每个查询手动编写提示，就能更轻松地实现复杂的 AI 功能。

**工作原理：**

1. <strong>集成</strong>：将 RAG 嵌入 AI 智能体的架构中，使其能够自动处理检索和生成任务。
2. <strong>自动化</strong>：该工具负责管理整个流程，从接收用户输入到生成最终回答，无需为每个步骤提供明确的提示。
3. <strong>效率</strong>：通过简化检索和生成流程来提升智能体的性能，从而实现更快、更准确的回答。

<strong>旅行代理示例</strong>：

- 用户输入：“我想参观巴黎的博物馆。”
- RAG 工具：自动检索博物馆相关信息并生成回答。
- 生成的回答：“以下是巴黎的一些顶级博物馆：卢浮宫博物馆、奥赛博物馆和蓬皮杜中心。”

### 对比

| 方面                   | 提示技术                                                    | 工具                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| <strong>手动与自动</strong>          | 为每个查询手动构造提示。                                     | 自动执行检索和生成流程。                               |
| <strong>控制</strong>                | 对检索过程提供更多控制。                                     | 简化并自动执行检索和生成。                             |
| <strong>灵活性</strong>              | 可根据特定需求定制提示。                                     | 更适合大规模实现。                                     |
| <strong>复杂性</strong>              | 需要编写和调整提示。                                         | 更容易集成到 AI 智能体的架构中。                       |

### 实际示例

**提示技术示例：**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**工具示例：**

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

### 评估相关性

评估相关性是 AI 智能体性能的一个关键方面。它可以确保智能体检索和生成的信息对用户来说恰当、准确且有用。下面我们来了解如何评估 AI 智能体的相关性，包括实际示例和技巧。

#### 评估相关性的关键概念

1. <strong>上下文感知</strong>：
   - 智能体必须理解用户查询的上下文，才能检索和生成相关信息。
   - 示例：如果用户询问“巴黎最好的餐厅”，智能体应考虑用户的偏好，例如菜系类型和预算。

2. <strong>准确性</strong>：
   - 智能体提供的信息应在事实上准确且及时更新。
   - 示例：推荐目前营业且评价良好的餐厅，而不是信息过时或已经关闭的餐厅。

3. <strong>用户意图</strong>：
   - 智能体应推断用户查询背后的意图，以提供最相关的信息。
   - 示例：如果用户询问“经济实惠的酒店”，智能体应优先推荐价格适中的选项。

4. <strong>反馈循环</strong>：
   - 持续收集和分析用户反馈有助于智能体改进相关性评估流程。
   - 示例：纳入用户对以往推荐的评分和反馈，以改进未来的回答。

#### 评估相关性的实用技巧

1. <strong>相关性评分</strong>：
   - 根据每个检索项与用户查询和偏好的匹配程度，为其分配相关性分数。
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

2. <strong>筛选和排序</strong>：
   - 筛除不相关的项，并根据相关性分数对其余项进行排序。
   - 示例：

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **自然语言处理（NLP）**：
   - 使用 NLP 技术理解用户查询并检索相关信息。
   - 示例：

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. <strong>整合用户反馈</strong>：
   - 收集用户对所提供推荐的反馈，并利用这些反馈调整未来的相关性评估。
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

#### 示例：评估旅行代理中的相关性

以下是一个实际示例，展示了旅行代理如何评估旅行推荐的相关性：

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

### 按意图搜索

按意图搜索是指理解并解释用户查询背后的目的或目标，以检索和生成最相关、最有用的信息。这种方法不只是简单地匹配关键词，而是着重理解用户的实际需求和上下文。

#### 按意图搜索的关键概念

1. <strong>理解用户意图</strong>：
   - 用户意图可分为三种主要类型：信息型、导航型和交易型。
     - <strong>信息型意图</strong>：用户希望获取某个主题的信息（例如，“巴黎最好的博物馆有哪些？”）。
     - <strong>导航型意图</strong>：用户想要访问特定网站或页面（例如，“卢浮宫博物馆官方网站”）。
     - <strong>交易型意图</strong>：用户希望进行交易，例如预订航班或购物（例如，“预订飞往巴黎的航班”）。

2. <strong>上下文感知</strong>：
   - 分析用户查询的上下文有助于准确识别其意图。这包括考虑之前的交互、用户偏好以及当前查询的具体细节。

3. **自然语言处理（NLP）**：
   - NLP 技术用于理解和解释用户以自然语言提出的查询。这包括实体识别、情感分析和查询解析等任务。

4. <strong>个性化</strong>：
   - 根据用户的历史记录、偏好和反馈个性化搜索结果，可以提高所检索信息的相关性。

#### 实际示例：在旅行代理中按意图搜索

我们以旅行代理为例，看看如何实现按意图搜索。

1. <strong>收集用户偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>理解用户意图</strong>

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. <strong>上下文感知</strong>

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. <strong>搜索并个性化结果</strong>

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

5. <strong>使用示例</strong>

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

## 4. 将代码生成作为工具

代码生成代理使用 AI 模型编写和执行代码，以解决复杂问题并自动执行任务。

### 代码生成代理

代码生成代理使用生成式 AI 模型编写和执行代码。这些代理可以解决复杂问题、自动执行任务，并通过生成和运行各种编程语言的代码提供有价值的见解。

#### 实际应用

1. <strong>自动生成代码</strong>：为特定任务生成代码片段，例如数据分析、网页抓取或机器学习。
2. **将 SQL 用作 RAG**：使用 SQL 查询从数据库中检索和操作数据。
3. <strong>解决问题</strong>：创建并执行代码来解决特定问题，例如优化算法或分析数据。

#### 示例：用于数据分析的代码生成代理

假设你正在设计一个代码生成代理。它的工作方式可能如下：

1. <strong>任务</strong>：分析数据集以识别趋势和模式。
2. <strong>步骤</strong>：
   - 将数据集加载到数据分析工具中。
   - 生成 SQL 查询以筛选和汇总数据。
   - 执行查询并检索结果。
   - 使用结果生成可视化内容和见解。
3. <strong>所需资源</strong>：访问数据集、数据分析工具和 SQL 功能。
4. <strong>经验</strong>：使用过去的分析结果来提高未来分析的准确性和相关性。

### 示例：用于旅行代理的代码生成代理

在此示例中，我们将设计一个名为 Travel Agent 的代码生成代理，通过生成和执行代码来帮助用户规划旅行。该代理可以处理获取旅行选项、筛选结果以及使用生成式 AI 编制行程等任务。

#### 代码生成代理概述

1. <strong>收集用户偏好</strong>：收集用户输入的信息，例如目的地、旅行日期、预算和兴趣。
2. <strong>生成用于获取数据的代码</strong>：生成代码片段，以检索航班、酒店和景点相关数据。
3. <strong>执行生成的代码</strong>：运行生成的代码以获取实时信息。
4. <strong>生成行程</strong>：将获取的数据整理成个性化旅行计划。
5. <strong>根据反馈进行调整</strong>：接收用户反馈，并在必要时重新生成代码以完善结果。

#### 分步实现

1. <strong>收集用户偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. <strong>生成用于获取数据的代码</strong>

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

3. <strong>执行生成的代码</strong>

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

5. <strong>根据反馈进行调整</strong>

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

### 利用环境感知和推理

根据表的架构进行处理，确实可以通过利用环境感知和推理来增强查询生成过程。

以下是如何实现这一点的示例：

1. <strong>理解架构</strong>：系统将理解表的架构，并利用这些信息为查询生成提供依据。
2. <strong>根据反馈进行调整</strong>：系统将根据反馈调整用户偏好，并推理出需要更新架构中的哪些字段。
3. <strong>生成并执行查询</strong>：系统将根据新的偏好生成并执行查询，以获取更新后的航班和酒店数据。

以下是一个融入这些概念的更新版 Python 代码示例：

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

#### 说明 - 根据反馈进行预订

1. <strong>架构感知</strong>：`schema` 字典定义了如何根据反馈调整偏好。其中包含 `favorites` 和 `avoid` 等字段，以及相应的调整方式。
2. **调整偏好（`adjust_based_on_feedback` 方法）**：此方法根据用户反馈和架构调整偏好。
3. **基于环境的调整（`adjust_based_on_environment` 方法）**：此方法根据架构和反馈自定义调整方式。
4. <strong>生成并执行查询</strong>：系统会生成代码，根据调整后的偏好获取更新后的航班和酒店数据，并模拟执行这些查询。
5. <strong>生成行程</strong>：系统根据新的航班、酒店和景点数据创建更新后的行程。

通过让系统感知环境并基于架构进行推理，它可以生成更准确、更相关的查询，从而提供更好的旅行建议和更个性化的用户体验。

### 将 SQL 用作检索增强生成（RAG）技术

SQL（结构化查询语言）是用于与数据库交互的强大工具。作为检索增强生成（RAG）方法的一部分时，SQL 可以从数据库中检索相关数据，为 AI 代理生成响应或采取行动提供依据。让我们探讨如何在 Travel Agent 的场景中将 SQL 用作 RAG 技术。

#### 核心概念

1. <strong>数据库交互</strong>：
   - SQL 用于查询数据库、检索相关信息和操作数据。
   - 示例：从旅行数据库中获取航班详情、酒店信息和景点信息。

2. **与 RAG 集成**：
   - 根据用户输入和偏好生成 SQL 查询。
   - 随后使用检索到的数据生成个性化建议或采取行动。

3. <strong>动态查询生成</strong>：
   - AI 代理根据上下文和用户需求生成动态 SQL 查询。
   - 示例：自定义 SQL 查询，根据预算、日期和兴趣筛选结果。

#### 应用场景

- <strong>自动生成代码</strong>：为特定任务生成代码片段。
- **将 SQL 用作 RAG**：使用 SQL 查询操作数据。
- <strong>解决问题</strong>：创建并执行代码来解决问题。

<strong>示例</strong>：
一个数据分析代理：

1. <strong>任务</strong>：分析数据集以查找趋势。
2. <strong>步骤</strong>：
   - 加载数据集。
   - 生成 SQL 查询以筛选数据。
   - 执行查询并检索结果。
   - 生成可视化内容和见解。
3. <strong>资源</strong>：数据集访问权限、SQL 功能。
4. <strong>经验</strong>：使用过去的结果来改进未来的分析。

#### 实际示例：在 Travel Agent 中使用 SQL

1. <strong>收集用户偏好</strong>

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **生成 SQL 查询**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **执行 SQL 查询**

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

4. <strong>生成建议</strong>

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

#### SQL 查询示例

1. <strong>航班查询</strong>

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. <strong>酒店查询</strong>

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. <strong>景点查询</strong>

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

通过将 SQL 作为检索增强生成（RAG）技术的一部分，Travel Agent 这类 AI 代理可以动态检索和利用相关数据，从而提供准确且个性化的建议。

### 元认知示例

为了演示元认知的实现，让我们创建一个简单的代理，使其在解决问题时<em>反思自己的决策过程</em>。在此示例中，我们将构建一个系统，让代理尝试优化酒店选择，然后评估自己的推理，并在出现错误或做出次优选择时调整策略。

我们将通过一个基本示例进行模拟：代理根据价格和质量的组合来选择酒店，但它会“反思”自己的决策并进行相应调整。

#### 这如何体现元认知：

1. <strong>初始决策</strong>：代理会选择最便宜的酒店，而不了解其对质量的影响。
2. <strong>反思和评估</strong>：做出初始选择后，代理会根据用户反馈检查该酒店是否是一个“糟糕”的选择。如果发现酒店质量太低，它就会反思自己的推理过程。
3. <strong>调整策略</strong>：代理根据反思结果调整策略，从“最便宜”切换为“最高质量”，从而在未来的迭代中改进其决策过程。

以下是一个示例：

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

#### 代理的元认知能力

关键在于代理具备以下能力：
- 评估先前的选择和决策过程。
- 根据反思结果调整策略，也就是将元认知付诸实践。

这是一种简单的元认知形式，系统能够根据内部反馈调整其推理过程。

### 结论

元认知是一种强大的工具，可以显著增强 AI 代理的能力。通过融入元认知过程，你可以设计出更智能、更灵活、更高效的代理。利用其他资源，进一步探索 AI 代理中令人着迷的元认知世界。

### 对元认知设计模式还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流、参加答疑时间，并获得有关 AI 代理问题的解答。

## 上一课

[多代理设计模式](../08-multi-agent/README.md)

## 下一课

[生产环境中的 AI 代理](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->