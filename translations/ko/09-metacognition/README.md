[![멀티 에이전트 설계](../../../translated_images/ko/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(위 이미지를 클릭하면 이 강의의 동영상을 볼 수 있습니다)_
# AI 에이전트의 메타인지

## 소개

이 [Python 노트북은](./code_samples/09-python-agent-framework.ipynb) CLI 로그인 정보를 사용해 Foundry 프로젝트에서 실행됩니다. 다음 [과정 설정을](../00-course-setup/README.md#verify-your-setup)따르세요. 아래 별도 예시에 표시된 API 키는 노트북에 필요하지 않습니다.

AI 에이전트의 메타인지 강의에 오신 것을 환영합니다! 이 장은 AI 에이전트가 자신의 사고 과정을 어떻게 생각할 수 있는지 궁금한 초보자를 위해 마련되었습니다. 이 강의를 마치면 핵심 개념을 이해하고 AI 에이전트 설계에 메타인지를 적용할 수 있는 실용적인 예제를 익히게 됩니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

1. 에이전트 정의에서 추론 루프가 갖는 의미를 이해합니다.
2. 자기 교정 에이전트를 돕는 계획 및 평가 기법을 사용합니다.
3. 작업을 수행하도록 코드를 조작할 수 있는 에이전트를 직접 만듭니다.

## 메타인지 소개

메타인지는 자신의 사고에 대해 생각하는 고차원적인 인지 과정을 말합니다. AI 에이전트의 경우, 이는 자기 인식과 과거 경험을 바탕으로 자신의 행동을 평가하고 조정할 수 있음을 의미합니다. ‘생각에 대해 생각하기’라고도 하는 메타인지는 에이전트형 AI 시스템 개발에서 중요한 개념입니다. AI 시스템이 자신의 내부 프로세스를 인식하고, 이에 따라 행동을 모니터링하고 조절하며 적응하는 능력을 갖추는 것을 말합니다. 이는 우리가 주변 분위기를 살피거나 문제를 들여다볼 때 하는 일과 비슷합니다. 이러한 자기 인식은 AI 시스템이 더 나은 결정을 내리고, 오류를 파악하며, 시간이 지남에 따라 성능을 향상하는 데 도움을 줄 수 있습니다. 이는 다시 튜링 테스트와 AI가 인간을 지배하게 될 것인지에 관한 논쟁으로 이어집니다.

에이전트형 AI 시스템에서 메타인지는 다음과 같은 여러 문제를 해결하는 데 도움을 줄 수 있습니다.
- 투명성: AI 시스템이 추론과 결정을 설명할 수 있도록 합니다.
- 추론: 정보를 종합하고 타당한 결정을 내리는 AI 시스템의 능력을 향상합니다.
- 적응: AI 시스템이 새로운 환경과 변화하는 조건에 맞춰 조정되도록 합니다.
- 지각: 주변 환경의 데이터를 인식하고 해석하는 AI 시스템의 정확도를 높입니다.

### 메타인지란 무엇인가요?

‘생각에 대해 생각하기’라고도 하는 메타인지는 자신의 인지 과정을 자각하고 조절하는 고차원적인 인지 과정입니다. AI 분야에서 메타인지는 에이전트가 전략과 행동을 평가하고 조정할 수 있게 하여 문제 해결과 의사 결정 능력을 향상합니다. 메타인지를 이해하면 더 지능적일 뿐 아니라 적응력과 효율성도 높은 AI 에이전트를 설계할 수 있습니다. 진정한 메타인지에서는 AI가 자신의 추론 과정에 대해 명시적으로 추론하는 모습을 볼 수 있습니다.

예: “더 저렴한 항공편을 우선으로 선택했지만… 직항편을 놓치고 있을 수도 있으니 다시 확인해 보자.”
특정 경로를 선택한 방법이나 이유를 추적합니다.
- 지난번에 사용자의 선호에 지나치게 의존해 실수했다는 점을 기록하고, 최종 추천만 바꾸는 것이 아니라 의사 결정 전략도 수정합니다.
- “사용자가 ‘너무 붐벼’라고 말하면 특정 명소를 제외하는 데 그치지 말고, 항상 인기도순으로 ‘인기 명소’를 선정하는 내 방식에 문제가 있는지도 살펴야 한다”와 같은 패턴을 진단합니다.

### AI 에이전트에서 메타인지가 중요한 이유

메타인지는 다음과 같은 여러 이유로 AI 에이전트 설계에서 중요한 역할을 합니다.

![메타인지의 중요성](../../../translated_images/ko/importance-of-metacognition.b381afe9aae352f7.webp)

- 자기 성찰: 에이전트는 자신의 성능을 평가하고 개선할 부분을 파악할 수 있습니다.
- 적응력: 에이전트는 과거 경험과 변화하는 환경을 바탕으로 전략을 수정할 수 있습니다.
- 오류 수정: 에이전트는 오류를 자율적으로 감지하고 수정하여 더 정확한 결과를 낼 수 있습니다.
- 리소스 관리: 에이전트는 행동을 계획하고 평가하여 시간이나 연산 능력과 같은 리소스의 사용을 최적화할 수 있습니다.

## AI 에이전트의 구성 요소

메타인지 과정을 살펴보기 전에 AI 에이전트의 기본 구성 요소를 이해하는 것이 중요합니다. 일반적으로 AI 에이전트는 다음으로 구성됩니다.

- 페르소나: 에이전트의 성격과 특성으로, 사용자와 상호작용하는 방식을 정의합니다.
- 도구: 에이전트가 수행할 수 있는 기능과 작업입니다.
- 기술: 에이전트가 보유한 지식과 전문성입니다.

이 구성 요소들이 함께 작동해 특정 작업을 수행할 수 있는 ‘전문성 단위’를 만듭니다.

<strong>예시</strong>:
휴가 계획을 세울 뿐 아니라 실시간 데이터와 과거 고객 여정 경험을 바탕으로 경로도 조정하는 여행 에이전트 서비스를 생각해 보세요.

### 예시: 여행 에이전트 서비스에서의 메타인지

AI 기반 여행 에이전트 서비스를 설계한다고 상상해 보세요. ‘Travel Agent’라는 이 에이전트는 사용자가 휴가를 계획하도록 돕습니다. 메타인지를 적용하려면 Travel Agent는 자기 인식과 과거 경험을 바탕으로 행동을 평가하고 조정해야 합니다. 메타인지가 어떻게 작동하는지 살펴보겠습니다.

#### 현재 작업

현재 작업은 사용자가 파리 여행을 계획하도록 돕는 것입니다.

#### 작업 완료 단계

1. **사용자 선호도 파악**: 사용자에게 여행 날짜, 예산, 관심사에 대해 묻습니다. (예: 박물관, 음식, 쇼핑)및 특별히 필요한 사항을 확인합니다.
2. **정보 검색**: 사용자의 선호도에 맞는 항공편, 숙박 시설, 명소, 레스토랑을 검색합니다.
3. **추천 생성**: 항공편 정보, 호텔 예약, 추천 활동이 포함된 맞춤 일정을 제공합니다.
4. **피드백에 따라 조정**: 추천에 대한 사용자 피드백을 요청하고 필요한 조정을 합니다.

#### 필요한 리소스

- 항공편 및 호텔 예약 데이터베이스에 대한 접근 권한.
- 파리의 명소와 레스토랑에 관한 정보.
- 이전 상호작용에서 수집한 사용자 피드백 데이터.

#### 경험과 자기 성찰

Travel Agent는 메타인지를 활용해 성능을 평가하고 과거 경험에서 배웁니다. 예를 들면 다음과 같습니다.

1. **사용자 피드백 분석**: Travel Agent는 사용자 피드백을 검토해 어떤 추천이 좋은 반응을 얻었고 어떤 추천이 그렇지 않았는지 파악합니다. 이에 따라 향후 제안을 조정합니다.
2. <strong>적응력</strong>: 사용자가 이전에 붐비는 장소를 싫어한다고 언급했다면 Travel Agent는 앞으로 관광 성수기에 인기 관광지를 추천하지 않습니다.
3. **오류 수정**: Travel Agent가 과거 예약에서 이미 만실인 호텔을 추천하는 등의 실수를 했다면, 추천 전에 예약 가능 여부를 더 철저히 확인하도록 학습합니다.

#### 실용적인 개발자 예시

메타인지를 적용할 때 Travel Agent 코드가 어떤 모습일지 간단한 예를 살펴보겠습니다.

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

#### 메타인지가 중요한 이유

- **자기 성찰**: 에이전트는 성능을 분석하고 개선할 부분을 파악할 수 있습니다.
- <strong>적응력</strong>: 에이전트는 피드백과 변화하는 조건에 따라 전략을 수정할 수 있습니다.
- **오류 수정**: 에이전트는 실수를 자율적으로 감지하고 수정할 수 있습니다.
- **리소스 관리**: 에이전트는 시간이나 연산 능력과 같은 리소스 사용을 최적화할 수 있습니다.

메타인지를 적용하면 Travel Agent는 더 개인화되고 정확한 여행 추천을 제공하여 전반적인 사용자 경험을 향상할 수 있습니다.

---

## 2. 에이전트의 계획 수립

계획 수립은 AI 에이전트 행동의 핵심 요소입니다. 현재 상태와 리소스, 발생 가능한 장애물을 고려해 목표 달성에 필요한 단계를 구체화하는 과정입니다.

### 계획 수립의 요소

- **현재 작업**: 작업을 명확하게 정의합니다.
- **작업 완료 단계**: 작업을 관리하기 쉬운 단계로 나눕니다.
- **필요한 리소스**: 필요한 리소스를 파악합니다.
- <strong>경험</strong>: 과거 경험을 계획에 활용합니다.

<strong>예시</strong>:
Travel Agent가 사용자의 여행 계획을 효과적으로 돕기 위해 수행해야 할 단계는 다음과 같습니다.

### Travel Agent의 단계

1. **사용자 선호도 파악**
   - 사용자에게 여행 날짜, 예산, 관심사, 특별히 필요한 사항을 묻습니다.
   - 예: “언제 여행하실 예정인가요?” “예산 범위는 어느 정도인가요?” “휴가 중 어떤 활동을 즐기시나요?”

2. **정보 검색**
   - 사용자 선호도를 바탕으로 적절한 여행 옵션을 검색합니다.
   - <strong>항공편</strong>: 사용자의 예산과 선호하는 여행 날짜에 맞는 항공편을 찾습니다.
   - **숙박 시설**: 위치, 가격, 편의 시설에 대한 사용자의 선호도에 맞는 호텔이나 임대 숙소를 찾습니다.
   - **명소 및 레스토랑**: 사용자의 관심사에 맞는 인기 명소, 활동, 식사 옵션을 파악합니다.

3. **추천 생성**
   - 검색한 정보를 맞춤 일정으로 구성합니다.
   - 항공편 옵션, 호텔 예약, 추천 활동 등의 세부 정보를 제공하고, 사용자의 선호도에 맞게 추천을 조정합니다.

4. **사용자에게 일정 제시**
   - 사용자가 검토할 수 있도록 제안 일정을 공유합니다.
   - 예: “파리 여행을 위해 제안하는 일정입니다. 항공편 정보, 호텔 예약, 추천 활동과 레스토랑 목록이 포함되어 있습니다. 의견을 알려 주세요!"

5. **피드백 수집**
   - 제안한 일정에 대한 사용자 피드백을 요청합니다.
   - 예: “항공편 옵션이 마음에 드시나요?” “호텔이 필요에 맞나요?” “추가하거나 제외하고 싶은 활동이 있나요?”

6. **피드백에 따라 조정**
   - 사용자 피드백에 따라 일정을 수정합니다.
   - 사용자의 선호도에 더 잘 맞도록 항공편, 숙박 시설, 활동 추천을 필요한 만큼 변경합니다.

7. **최종 확인**
   - 수정된 일정을 사용자에게 제시해 최종 확인을 받습니다.
   - 예: “피드백을 반영해 조정했습니다. 수정된 일정입니다. 모두 괜찮아 보이나요?”

8. **예약 및 확정**
   - 사용자가 일정을 승인하면 항공편, 숙박 시설, 미리 계획한 활동을 예약합니다.
   - 예약 확정 정보를 사용자에게 보냅니다.

9. **지속적인 지원 제공**
   - 여행 전과 여행 중에 발생하는 변경이나 추가 요청을 도울 수 있도록 대기합니다.
   - 예: “여행 중 추가로 도움이 필요하면 언제든 편하게 연락해 주세요!"

### 상호작용 예시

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

## 3. 교정형 RAG 시스템

먼저 RAG 도구와 선제적 컨텍스트 로드의 차이를 이해하는 것부터 시작하겠습니다

![RAG와 컨텍스트 로드](../../../translated_images/ko/rag-vs-context.9eae588520c00921.webp)

### 검색 증강 생성 (RAG)

RAG는 검색 시스템과 생성 모델을 결합합니다. 쿼리가 들어오면 검색 시스템이 외부 소스에서 관련 문서나 데이터를 가져오고, 이 검색 정보를 생성 모델의 입력에 더해 활용합니다. 이를 통해 모델은 더 정확하고 맥락에 적합한 응답을 생성할 수 있습니다.

RAG 시스템에서 에이전트는 지식 베이스에서 관련 정보를 검색하고 이를 활용해 적절한 응답이나 행동을 생성합니다.

### 교정형 RAG 접근 방식

교정형 RAG 접근 방식은 RAG 기법을 사용해 오류를 수정하고 AI 에이전트의 정확도를 높이는 데 중점을 둡니다. 여기에는 다음이 포함됩니다.

1. **프롬프트 기법**: 관련 정보를 검색하도록 에이전트를 유도하는 구체적인 프롬프트를 사용합니다.
2. <strong>도구</strong>: 에이전트가 검색 정보의 관련성을 평가하고 정확한 응답을 생성하도록 하는 알고리즘과 메커니즘을 구현합니다.
3. <strong>평가</strong>: 에이전트의 성능을 지속적으로 평가하고 정확성과 효율성을 높이기 위해 조정합니다.

#### 예시: 검색 에이전트의 교정형 RAG

사용자 쿼리에 답하기 위해 웹에서 정보를 검색하는 검색 에이전트를 생각해 보세요. 교정형 RAG 접근 방식에는 다음이 포함될 수 있습니다.

1. **프롬프트 기법**: 사용자 입력을 바탕으로 검색 쿼리를 구성합니다.
2. <strong>도구</strong>: 자연어 처리와 머신러닝 알고리즘을 사용해 검색 결과의 순위를 정하고 필터링합니다.
3. <strong>평가</strong>: 사용자 피드백을 분석해 검색 정보의 부정확한 부분을 파악하고 수정합니다.

### Travel Agent의 교정형 RAG

교정형 RAG (검색 증강 생성은) 부정확한 부분을 수정하면서 정보를 검색하고 생성하는 AI의 능력을 향상합니다. Travel Agent가 더 정확하고 관련성 높은 여행 추천을 제공하기 위해 교정형 RAG 접근 방식을 어떻게 활용할 수 있는지 살펴보겠습니다.

여기에는 다음이 포함됩니다.

- **프롬프트 기법:** 관련 정보를 검색하도록 에이전트를 유도하는 구체적인 프롬프트를 사용합니다.
- **도구:** 에이전트가 검색 정보의 관련성을 평가하고 정확한 응답을 생성하도록 하는 알고리즘과 메커니즘을 구현합니다.
- **평가:** 에이전트의 성능을 지속적으로 평가하고 정확성과 효율성을 높이기 위해 조정합니다.

#### Travel Agent에 교정형 RAG를 구현하는 단계

1. **초기 사용자 상호작용**
   - Travel Agent는 목적지, 여행 날짜, 예산, 관심사 등 사용자의 초기 선호도를 파악합니다.
   - 예:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **정보 검색**
   - Travel Agent는 사용자의 선호도를 바탕으로 항공편, 숙박 시설, 명소, 레스토랑 정보를 검색합니다.
   - 예:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **초기 추천 생성**
   - Travel Agent는 검색한 정보를 사용해 맞춤 일정을 생성합니다.
   - 예:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **사용자 피드백 수집**
   - Travel Agent는 초기 추천에 대한 사용자 피드백을 요청합니다.
   - 예:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **교정형 RAG 프로세스**
   - **프롬프트 기법**: Travel Agent는 사용자 피드백을 바탕으로 새로운 검색 쿼리를 구성합니다.
     - 예:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - <strong>도구</strong>: Travel Agent는 알고리즘을 사용해 새로운 검색 결과의 순위를 정하고 필터링하며, 사용자 피드백을 바탕으로 관련성을 강조합니다.
     - 예:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - <strong>평가</strong>: Travel Agent는 사용자 피드백을 분석하고 필요한 조정을 수행해 추천의 관련성과 정확성을 지속적으로 평가합니다.
     - 예:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### 실용적인 예시

Travel Agent에 교정형 RAG 접근 방식을 적용한 간단한 Python 코드 예제입니다:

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

### 선제적 컨텍스트 로드

선제적 컨텍스트 로드란 쿼리를 처리하기 전에 관련 컨텍스트나 배경 정보를 모델에 불러오는 것을 말합니다. 즉, 모델은 처음부터 이 정보에 액세스할 수 있으므로 처리 중에 추가 데이터를 검색하지 않고도 더 많은 정보를 바탕으로 응답을 생성할 수 있습니다.

다음은 Python으로 구현한 여행사 애플리케이션에서 선제적 컨텍스트 로드가 어떻게 사용되는지 간략히 보여 주는 예입니다.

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

#### 설명

1. **초기화 (`__init__` 메서드)**: 이 `TravelAgent` 클래스는 파리, 도쿄, 뉴욕, 시드니 등 인기 여행지의 정보가 담긴 사전을 미리 로드합니다. 이 사전에는 각 여행지의 국가, 통화, 언어, 주요 관광 명소와 같은 세부 정보가 포함됩니다.

2. **정보 검색 (`get_destination_info` 메서드)**: 사용자가 특정 여행지에 관해 질의하면, `get_destination_info` 메서드는 미리 로드된 컨텍스트 사전에서 관련 정보를 가져옵니다.

컨텍스트를 미리 로드하면 여행사 애플리케이션은 외부 소스에서 실시간으로 정보를 가져오지 않고도 사용자 질의에 빠르게 응답할 수 있습니다. 따라서 애플리케이션의 효율성과 응답성이 향상됩니다.

### 목표를 설정한 후 계획 시작하기

목표를 설정하고 계획을 시작하려면 명확한 목적이나 원하는 결과를 먼저 정해야 합니다. 모델은 이 목표를 사전에 정의함으로써 반복 과정 전반에서 이를 지침으로 삼을 수 있습니다. 이렇게 하면 각 반복이 원하는 결과에 더 가까워져 과정의 효율성과 집중도가 높아집니다.

다음은 Python으로 구현한 여행사에서 반복 작업에 앞서 목표를 설정하고 여행 계획을 시작하는 방법의 예입니다.

### 시나리오

여행사가 고객을 위한 맞춤형 휴가를 계획하려고 합니다. 고객의 선호도와 예산을 바탕으로 만족도를 극대화하는 여행 일정을 만드는 것이 목표입니다.

### 단계

1. 고객의 선호도와 예산을 정의합니다.
2. 이러한 선호도를 바탕으로 초기 계획을 시작합니다.
3. 고객의 만족도를 최적화하도록 계획을 반복적으로 개선합니다.

#### Python 코드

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

#### 코드 설명

1. **초기화 (`__init__` 메서드)**: 이 `TravelAgent` 클래스는 이름, 비용, 활동 유형 등의 속성을 가진 잠재적 여행지 목록으로 초기화됩니다.

2. **계획 시작하기 (`bootstrap_plan` 메서드)**: 이 메서드는 고객의 선호도와 예산에 따라 초기 여행 계획을 만듭니다. 여행지 목록을 반복해서 확인하고, 고객의 선호도에 맞으며 예산 범위 내에 있는 여행지를 계획에 추가합니다.

3. **선호도 일치 여부 확인 (`match_preferences` 메서드)**: 이 메서드는 여행지가 고객의 선호도에 맞는지 확인합니다.

4. **계획 반복 개선 (`iterate_plan` 메서드)**: 이 메서드는 고객의 선호도와 예산 제약을 고려해 계획의 각 여행지를 더 적합한 여행지로 바꾸려고 시도하면서 초기 계획을 개선합니다.

5. **비용 계산 (`calculate_cost` 메서드)**: 이 메서드는 잠재적인 신규 여행지를 포함해 현재 계획의 총비용을 계산합니다.

#### 사용 예

- **초기 계획**: 여행사는 관광 명소 방문에 대한 고객의 선호도와 $2000.
- **개선된 계획**: 여행사는 고객의 선호도와 예산에 맞게 계획을 반복적으로 최적화합니다.

명확한 목표를 설정하고 계획을 시작한 뒤 (예: 고객 만족도 극대화) 계획을 반복적으로 개선하면 여행사는 고객을 위한 맞춤형 최적화 여행 일정을 만들 수 있습니다. 이 접근 방식은 여행 계획이 처음부터 고객의 선호도와 예산에 부합하도록 하고, 반복할 때마다 계획을 개선합니다.

### LLM을 활용한 재순위 지정 및 점수화

대규모 언어 모델 (LLM) 은 검색된 문서나 생성된 응답의 관련성과 품질을 평가해 재순위 지정 및 점수화에 사용할 수 있습니다. 작동 방식은 다음과 같습니다.

**검색:** 초기 검색 단계에서는 쿼리를 바탕으로 후보 문서나 응답을 가져옵니다.

**재순위 지정:** LLM은 후보를 평가하고 관련성과 품질에 따라 순위를 다시 매깁니다. 이 단계에서는 가장 관련성이 높고 품질이 좋은 정보를 먼저 제시합니다.

**점수화:** LLM은 각 후보의 관련성과 품질을 나타내는 점수를 부여합니다. 이를 통해 사용자에게 가장 적합한 응답이나 문서를 선택할 수 있습니다.

재순위 지정 및 점수화에 LLM을 활용하면 시스템이 더 정확하고 맥락에 적합한 정보를 제공하여 전반적인 사용자 경험을 개선할 수 있습니다.

다음은 여행사가 대규모 언어 모델을 사용하는 방법의 예입니다. (LLM) 을 Python에서 사용자 선호도에 따라 여행지의 순위를 다시 매기고 점수화하는 데 활용합니다.

#### 시나리오 - 선호도에 따른 여행

여행사는 고객의 선호도를 바탕으로 가장 적합한 여행지를 추천하려고 합니다. LLM은 여행지의 순위를 다시 매기고 점수화하여 가장 관련성이 높은 선택지를 제시하도록 돕습니다.

#### 단계:

1. 사용자 선호도를 수집합니다.
2. 잠재적 여행지 목록을 가져옵니다.
3. LLM을 사용해 사용자 선호도에 따라 여행지의 순위를 다시 매기고 점수화합니다.

다음은 이전 예제를 Azure OpenAI Services를 사용하도록 업데이트하는 방법입니다.

#### 요구 사항

1. Azure 구독이 있어야 합니다.
2. Azure OpenAI 리소스를 만들고 API 키를 발급받습니다.

#### Python 코드 예제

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

#### 코드 설명 - Preference Booker

1. <strong>초기화</strong>: 이 `TravelAgent` 클래스는 이름과 설명 등의 속성을 가진 잠재적 여행지 목록으로 초기화됩니다.

2. **추천 항목 가져오기 (`get_recommendations` 메서드)**: 이 메서드는 사용자의 선호도를 바탕으로 Azure OpenAI 서비스에 보낼 프롬프트를 생성하고, Azure OpenAI API에 HTTP POST 요청을 보내 순위가 다시 매겨지고 점수화된 여행지를 가져옵니다.

3. **프롬프트 생성 (`generate_prompt` 메서드)**: 이 메서드는 사용자의 선호도와 여행지 목록을 포함하는 Azure OpenAI용 프롬프트를 구성합니다. 이 프롬프트는 제공된 선호도를 기준으로 여행지의 순위를 다시 매기고 점수화하도록 모델을 안내합니다.

4. **API 호출**: 이 `requests` 라이브러리는 Azure OpenAI API 엔드포인트에 HTTP POST 요청을 보내는 데 사용됩니다. 응답에는 순위가 다시 매겨지고 점수화된 여행지가 포함됩니다.

5. **사용 예**: 여행사는 사용자 선호도를 수집하고 (예: 관광 명소 방문과 다양한 문화에 대한 관심) Azure OpenAI 서비스를 사용해 순위가 다시 매겨지고 점수화된 여행지 추천을 가져옵니다.

다음을 실제 Azure OpenAI API 키로 바꾸고 `your_azure_openai_api_key` 다음을 `https://your-endpoint.com/...` Azure OpenAI 배포의 실제 엔드포인트 URL로 바꾸세요.

여행사는 재순위 지정 및 점수화에 LLM을 활용해 고객에게 더 개인화되고 관련성 높은 여행지를 추천하고 전반적인 경험을 향상할 수 있습니다.

### RAG: 프롬프트 기법과 도구의 차이

검색 증강 생성 (RAG) 은 AI 에이전트 개발에서 프롬프트 기법이자 도구로 사용할 수 있습니다. 둘의 차이를 이해하면 프로젝트에서 RAG를 더욱 효과적으로 활용할 수 있습니다.

#### 프롬프트 기법으로서의 RAG

**무엇인가요?**

- 프롬프트 기법으로서의 RAG는 대규모 코퍼스나 데이터베이스에서 관련 정보를 가져오도록 구체적인 질의나 프롬프트를 구성하는 것을 말합니다. 그런 다음 이 정보를 사용해 응답이나 작업을 생성합니다.

**작동 방식:**

1. **프롬프트 구성**: 당면한 작업이나 사용자 입력을 바탕으로 잘 구성된 프롬프트나 질의를 작성합니다.
2. **정보 검색**: 프롬프트를 사용해 기존 지식 베이스나 데이터 세트에서 관련 데이터를 검색합니다.
3. **응답 생성**: 검색된 정보와 생성형 AI 모델을 결합해 포괄적이고 일관된 응답을 만듭니다.

**여행사 예시**:

- 사용자 입력: "파리의 박물관을 방문하고 싶어요."
- 프롬프트: "파리의 주요 박물관을 찾아 주세요."
- 검색된 정보: 루브르 박물관, 오르세 미술관 등에 대한 세부 정보.
- 생성된 응답: "파리의 주요 박물관으로는 루브르 박물관, 오르세 미술관, 퐁피두 센터가 있습니다."

#### 도구로서의 RAG

**무엇인가요?**

- 도구로서의 RAG는 검색 및 생성 과정을 자동화하는 통합 시스템입니다. 따라서 개발자는 각 질의에 맞는 프롬프트를 직접 작성하지 않고도 복잡한 AI 기능을 더 쉽게 구현할 수 있습니다.

**작동 방식:**

1. <strong>통합</strong>: RAG를 AI 에이전트 아키텍처에 포함해 검색 및 생성 작업을 자동으로 처리하도록 합니다.
2. <strong>자동화</strong>: 이 도구는 사용자 입력을 받는 순간부터 최종 응답을 생성하는 단계까지 전체 과정을 관리하므로, 각 단계에 명시적인 프롬프트를 지정할 필요가 없습니다.
3. <strong>효율성</strong>: 검색 및 생성 과정을 간소화해 에이전트의 성능을 높이고, 더 빠르고 정확한 응답을 가능하게 합니다.

**여행사 예시**:

- 사용자 입력: "파리의 박물관을 방문하고 싶어요."
- RAG 도구: 박물관 정보를 자동으로 검색하고 응답을 생성합니다.
- 생성된 응답: "파리의 주요 박물관으로는 루브르 박물관, 오르세 미술관, 퐁피두 센터가 있습니다."

### 비교

| 측면                 | 프롬프트 기법                                        | 도구                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **수동과 자동**| 각 질의에 맞는 프롬프트를 수동으로 작성합니다.               | 검색 및 생성 과정을 자동화합니다.       |
| <strong>제어</strong>            | 검색 과정을 더 세밀하게 제어할 수 있습니다.             | 검색 및 생성 과정을 간소화하고 자동화합니다.|
| <strong>유연성</strong>        | 구체적인 요구 사항에 따라 프롬프트를 맞춤 설정할 수 있습니다.      | 대규모 구현에 더 효율적입니다.       |
| <strong>복잡성</strong>         | 프롬프트를 작성하고 조정해야 합니다.                  | AI 에이전트 아키텍처에 더 쉽게 통합할 수 있습니다. |

### 실제 예제

**프롬프트 기법 예제:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**도구 예제:**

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

### 관련성 평가

관련성 평가는 AI 에이전트 성능의 중요한 요소입니다. 에이전트가 검색하고 생성하는 정보가 사용자에게 적절하고 정확하며 유용한지 확인합니다. 실제 예제와 기법을 포함해 AI 에이전트의 관련성을 평가하는 방법을 살펴보겠습니다.

#### 관련성 평가의 핵심 개념

1. **컨텍스트 인식**:
   - 에이전트는 관련 정보를 검색하고 생성하기 위해 사용자 질의의 맥락을 이해해야 합니다.
   - 예: 사용자가 "파리 최고의 레스토랑"을 물으면 에이전트는 음식 종류나 예산 등 사용자의 선호도를 고려해야 합니다.

2. <strong>정확성</strong>:
   - 에이전트가 제공하는 정보는 사실에 부합하고 최신이어야 합니다.
   - 예: 오래되었거나 폐업한 곳이 아니라 현재 영업 중이며 평가가 좋은 레스토랑을 추천합니다.

3. **사용자 의도**:
   - 가장 관련성 높은 정보를 제공하려면 에이전트가 질의에 담긴 사용자의 의도를 파악해야 합니다.
   - 예: 사용자가 "저렴한 호텔"을 찾으면 에이전트는 합리적인 가격의 선택지를 우선해야 합니다.

4. **피드백 루프**:
   - 사용자 피드백을 지속적으로 수집하고 분석하면 에이전트가 관련성 평가 과정을 개선할 수 있습니다.
   - 예: 이전 추천에 대한 사용자 평가와 피드백을 반영해 이후 응답을 개선합니다.

#### 관련성을 평가하는 실제 기법

1. **관련성 점수화**:
   - 검색된 각 항목이 사용자의 질의와 선호도에 얼마나 잘 부합하는지에 따라 관련성 점수를 부여합니다.
   - 예:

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

2. **필터링 및 순위 지정**:
   - 관련성이 없는 항목을 걸러내고 나머지 항목을 관련성 점수에 따라 순위를 매깁니다.
   - 예:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **자연어 처리 (NLP)**:
   - NLP 기법을 사용해 사용자의 질의를 이해하고 관련 정보를 검색합니다.
   - 예:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **사용자 피드백 통합**:
   - 제공된 추천에 대한 사용자 피드백을 수집하고 이를 활용해 이후 관련성 평가를 조정합니다.
   - 예:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### 예: 여행사에서 관련성 평가하기

다음은 Travel Agent가 여행지 추천의 관련성을 평가하는 실제 예입니다.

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

### 의도에 따른 검색

의도에 따른 검색은 사용자 질의에 담긴 근본적인 목적이나 목표를 이해하고 해석하여 가장 관련성 높고 유용한 정보를 검색하고 생성하는 것입니다. 이 접근 방식은 단순한 키워드 일치를 넘어 사용자의 실제 요구와 맥락을 파악하는 데 중점을 둡니다.

#### 의도에 따른 검색의 핵심 개념

1. **사용자 의도 이해**:
   - 사용자 의도는 정보 탐색형, 탐색형, 거래형의 세 가지 주요 유형으로 분류할 수 있습니다.
     - **정보 탐색형 의도**: 사용자가 주제에 대한 정보를 찾습니다 (예: "파리에서 가장 좋은 박물관은 어디인가요?").
     - **탐색형 의도**: 사용자가 특정 웹사이트나 페이지로 이동하려고 합니다 (예: "루브르 박물관 공식 웹사이트").
     - **거래형 의도**: 사용자가 항공편 예약이나 상품 구매와 같은 거래를 하려고 합니다 (예: "파리행 항공편 예약").

2. **컨텍스트 인식**:
   - 사용자 질의의 맥락을 분석하면 의도를 정확하게 파악하는 데 도움이 됩니다. 여기에는 이전 상호작용, 사용자 선호도, 현재 질의의 구체적인 세부 사항을 고려하는 것이 포함됩니다.

3. **자연어 처리 (NLP)**:
   - NLP 기법을 사용해 사용자가 입력한 자연어 질의를 이해하고 해석합니다. 여기에는 개체 인식, 감성 분석, 질의 구문 분석 등의 작업이 포함됩니다.

4. <strong>개인화</strong>:
   - 사용자의 기록, 선호도, 피드백을 바탕으로 검색 결과를 개인화하면 검색 정보의 관련성을 높일 수 있습니다.

#### 실제 예제: Travel Agent에서 의도에 따른 검색

Travel Agent를 예로 들어 의도에 따른 검색을 어떻게 구현할 수 있는지 살펴보겠습니다.

1. **사용자 선호도 수집**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **사용자 의도 파악**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **맥락 인식**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **검색 및 결과 개인화**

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

5. **사용 예시**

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

## 4. 도구로서의 코드 생성

코드 생성 에이전트는 AI 모델을 사용해 코드를 작성하고 실행하여 복잡한 문제를 해결하고 작업을 자동화합니다.

### 코드 생성 에이전트

코드 생성 에이전트는 생성형 AI 모델을 사용해 코드를 작성하고 실행합니다. 이러한 에이전트는 다양한 프로그래밍 언어로 코드를 생성하고 실행하여 복잡한 문제를 해결하고, 작업을 자동화하며, 유용한 통찰을 제공할 수 있습니다.

#### 실제 적용 사례

1. **자동 코드 생성**: 데이터 분석, 웹 스크래핑 또는 머신 러닝과 같은 특정 작업을 위한 코드 조각을 생성합니다.
2. **RAG로서의 SQL**: SQL 쿼리를 사용하여 데이터베이스에서 데이터를 검색하고 조작합니다.
3. **문제 해결**: 알고리즘 최적화 또는 데이터 분석과 같은 특정 문제를 해결하는 코드를 작성하고 실행합니다.

#### 예시: 데이터 분석을 위한 코드 생성 에이전트

코드 생성 에이전트를 설계한다고 가정해 보겠습니다. 작동 방식은 다음과 같습니다.

1. <strong>작업</strong>: 데이터 세트를 분석하여 추세와 패턴을 파악합니다.
2. <strong>단계</strong>:
   - 데이터 세트를 데이터 분석 도구에 불러옵니다.
   - 데이터를 필터링하고 집계하는 SQL 쿼리를 생성합니다.
   - 쿼리를 실행하고 결과를 가져옵니다.
   - 결과를 사용해 시각화 자료와 통찰을 생성합니다.
3. **필요한 리소스**: 데이터 세트, 데이터 분석 도구 및 SQL 기능에 대한 액세스 권한.
4. <strong>경험</strong>: 과거 분석 결과를 활용해 향후 분석의 정확성과 관련성을 높입니다.

### 예시: 여행사 코드 생성 에이전트

이 예시에서는 생성형 AI를 사용해 코드를 생성하고 실행함으로써 사용자의 여행 계획을 돕는 Travel Agent라는 코드 생성 에이전트를 설계합니다. 이 에이전트는 여행 옵션 검색, 결과 필터링, 일정 취합 등의 작업을 처리할 수 있습니다.

#### 코드 생성 에이전트 개요

1. **사용자 선호도 수집**: 목적지, 여행 날짜, 예산, 관심사 등의 사용자 입력을 수집합니다.
2. **데이터 검색을 위한 코드 생성**: 항공편, 호텔 및 관광 명소에 관한 데이터를 가져오는 코드 조각을 생성합니다.
3. **생성된 코드 실행**: 생성된 코드를 실행해 실시간 정보를 가져옵니다.
4. **여행 일정 생성**: 가져온 데이터를 맞춤형 여행 계획으로 취합합니다.
5. **피드백에 따른 조정**: 사용자 피드백을 받고 필요한 경우 코드를 다시 생성하여 결과를 개선합니다.

#### 단계별 구현

1. **사용자 선호도 수집**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **데이터 검색을 위한 코드 생성**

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

3. **생성된 코드 실행**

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

4. **여행 일정 생성**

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

5. **피드백에 따른 조정**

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

### 환경 인식과 추론 활용

테이블의 스키마를 기반으로 환경 인식과 추론을 활용하면 쿼리 생성 과정을 실제로 향상할 수 있습니다.

다음은 이를 수행하는 방법의 예입니다.

1. **스키마 이해**: 시스템은 테이블의 스키마를 이해하고 이 정보를 바탕으로 쿼리를 생성합니다.
2. **피드백에 따른 조정**: 시스템은 피드백을 바탕으로 사용자 선호도를 조정하고 스키마에서 어떤 필드를 업데이트해야 하는지 추론합니다.
3. **쿼리 생성 및 실행**: 시스템은 새로운 선호도를 바탕으로 항공편 및 호텔 데이터를 가져오는 쿼리를 생성하고 실행합니다.

이러한 개념을 반영한 업데이트된 Python 코드 예시는 다음과 같습니다.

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

#### 설명 - 피드백을 바탕으로 한 예약

1. **스키마 인식**: 이 `schema` 사전은 피드백에 따라 선호도를 조정하는 방법을 정의합니다. 여기에는 다음과 같은 필드가 포함됩니다. `favorites` 및 `avoid`, 각각에 해당하는 조정 방식이 있습니다.
2. **선호도 조정 (`adjust_based_on_feedback` 메서드)**: 이 메서드는 사용자 피드백을 바탕으로 선호도를 조정합니다.
3. **환경 기반 조정 (`adjust_based_on_environment` 메서드)**: 이 메서드는 스키마와 피드백을 바탕으로 조정 방식을 맞춤화합니다.
4. **쿼리 생성 및 실행**: 시스템은 조정된 선호도를 바탕으로 업데이트된 항공편 및 호텔 데이터를 가져오는 코드를 생성하고 해당 쿼리의 실행을 시뮬레이션합니다.
5. **여행 일정 생성**: 시스템은 새로운 항공편, 호텔 및 관광 명소 데이터를 바탕으로 업데이트된 일정을 생성합니다.

시스템이 환경을 인식하고 스키마를 바탕으로 추론하도록 하면 더 정확하고 관련성 높은 쿼리를 생성할 수 있으며, 그 결과 더 나은 여행 추천과 더욱 개인화된 사용자 경험을 제공할 수 있습니다.

### 검색 증강 생성으로서의 SQL 사용 (RAG) 기법

SQL (구조화된 쿼리 언어) 는 데이터베이스와 상호 작용하는 강력한 도구입니다. 검색 증강 생성의 일부로 사용하면 (RAG) 접근 방식에서 SQL은 데이터베이스의 관련 데이터를 검색하여 AI 에이전트의 응답이나 동작에 필요한 정보를 제공하고 이를 생성할 수 있습니다. Travel Agent의 맥락에서 SQL을 RAG 기법으로 사용하는 방법을 살펴보겠습니다.

#### 핵심 개념

1. **데이터베이스 상호 작용**:
   - SQL은 데이터베이스를 쿼리하고, 관련 정보를 검색하며, 데이터를 조작하는 데 사용됩니다.
   - 예: 여행 데이터베이스에서 항공편 세부 정보, 호텔 정보 및 관광 명소를 가져옵니다.

2. **RAG와의 통합**:
   - SQL 쿼리는 사용자 입력과 선호도를 바탕으로 생성됩니다.
   - 검색된 데이터는 개인화된 추천이나 동작을 생성하는 데 사용됩니다.

3. **동적 쿼리 생성**:
   - AI 에이전트는 맥락과 사용자 요구에 따라 동적 SQL 쿼리를 생성합니다.
   - 예: 예산, 날짜 및 관심사에 따라 결과를 필터링하도록 SQL 쿼리를 맞춤화합니다.

#### 적용 사례

- **자동 코드 생성**: 특정 작업을 위한 코드 조각을 생성합니다.
- **RAG로서의 SQL**: SQL 쿼리를 사용해 데이터를 조작합니다.
- **문제 해결**: 문제를 해결하는 코드를 작성하고 실행합니다.

<strong>예시</strong>:
데이터 분석 에이전트:

1. <strong>작업</strong>: 데이터 세트를 분석해 추세를 찾습니다.
2. <strong>단계</strong>:
   - 데이터 세트를 불러옵니다.
   - 데이터를 필터링하는 SQL 쿼리를 생성합니다.
   - 쿼리를 실행하고 결과를 가져옵니다.
   - 시각화 자료와 통찰을 생성합니다.
3. <strong>리소스</strong>: 데이터 세트 액세스 권한, SQL 기능.
4. <strong>경험</strong>: 과거 결과를 사용해 향후 분석을 개선합니다.

#### 실제 예시: Travel Agent에서 SQL 사용

1. **사용자 선호도 수집**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL 쿼리 생성**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL 쿼리 실행**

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

4. **추천 생성**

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

#### SQL 쿼리 예시

1. **항공편 쿼리**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **호텔 쿼리**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **관광 명소 쿼리**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

검색 증강 생성의 일부로 SQL을 활용하면 (RAG) 기법을 통해 Travel Agent와 같은 AI 에이전트가 관련 데이터를 동적으로 검색하고 활용하여 정확하고 개인화된 추천을 제공할 수 있습니다.

### 메타인지 예시

메타인지 구현을 보여 주기 위해, 문제를 해결하는 동안 *의사 결정 과정을 성찰하는* 간단한 에이전트를 만들어 보겠습니다. 이 예시에서는 에이전트가 가격과 품질을 조합해 호텔을 선택한 다음, 자신의 추론을 평가하고 실수하거나 최적이 아닌 선택을 했을 때 전략을 조정하는 시스템을 구축합니다.

가격과 품질을 조합해 에이전트가 호텔을 선택하는 기본 예시를 시뮬레이션하겠습니다. 에이전트는 자신의 결정을 "성찰"하고 그에 따라 조정합니다.

#### 이 예시가 메타인지를 보여 주는 방식:

1. **초기 결정**: 에이전트는 품질이 미치는 영향을 고려하지 않고 가장 저렴한 호텔을 선택합니다.
2. **성찰 및 평가**: 초기 선택 후 에이전트는 사용자 피드백을 바탕으로 해당 호텔이 "좋지 않은" 선택인지 확인합니다. 호텔의 품질이 너무 낮았다고 판단하면 자신의 추론을 되돌아봅니다.
3. **전략 조정**: 에이전트는 성찰을 바탕으로 전략을 조정하여 "최저가"에서 "highest_quality"로 전환하고, 이를 통해 이후 반복 과정에서 의사 결정 능력을 향상합니다.

예시는 다음과 같습니다.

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

#### 에이전트의 메타인지 능력

핵심은 에이전트가 다음을 수행할 수 있다는 점입니다.
- 이전의 선택과 의사 결정 과정을 평가합니다.
- 그러한 성찰을 바탕으로 전략을 조정합니다. 즉, 메타인지가 실제로 작동하는 것입니다.

이는 내부 피드백을 바탕으로 추론 과정을 조정할 수 있는 시스템의 간단한 메타인지 형태입니다.

### 결론

메타인지는 AI 에이전트의 역량을 크게 향상할 수 있는 강력한 도구입니다. 메타인지 프로세스를 통합하면 더 지능적이고 적응력이 뛰어나며 효율적인 에이전트를 설계할 수 있습니다. 추가 자료를 활용해 AI 에이전트의 매혹적인 메타인지 세계를 더 자세히 살펴보세요.

### 메타인지 디자인 패턴에 대해 궁금한 점이 더 있나요?

다음에 참여하세요: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 다른 학습자와 만나고, 오피스 아워에 참석하며, AI 에이전트에 관한 질문에 대한 답변을 받아 보세요.

## 이전 강의

[멀티 에이전트 디자인 패턴](../08-multi-agent/README.md)

## 다음 강의

[프로덕션 환경의 AI 에이전트](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->