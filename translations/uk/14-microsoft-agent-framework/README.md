# Огляд Microsoft Agent Framework

![Agent Framework](../../../translated_images/uk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Вступ

У цьому уроці розглянемо:

- Розуміння Microsoft Agent Framework: основні функції та переваги  
- Основні поняття Microsoft Agent Framework
- Розширені шаблони MAF: робочі процеси, проміжне програмне забезпечення та пам’ять

## Цілі навчання

Після завершення цього уроку ви знатимете, як:

- Створювати готових до використання у виробничому середовищі AI-агентів за допомогою Microsoft Agent Framework
- Застосовувати основні функції Microsoft Agent Framework у своїх сценаріях використання агентів
- Використовувати розширені шаблони, зокрема робочі процеси, проміжне програмне забезпечення та спостережуваність

## Приклади коду 

Приклади коду для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` і `xx-dotnet-agent-framework`.

## Знайомство з Microsoft Agent Framework

![Вступ до Framework](../../../translated_images/uk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — це уніфікована платформа Microsoft для створення AI-агентів. Вона пропонує гнучкість для широкого спектра сценаріїв використання агентів, що трапляються як у виробничому середовищі, так і в дослідницьких, зокрема:

- **Послідовна оркестрація агентів** у сценаріях, де потрібні покрокові робочі процеси.
- **Паралельна оркестрація** у сценаріях, де агентам потрібно виконувати завдання одночасно.
- **Оркестрація групового чату** у сценаріях, де агенти можуть спільно працювати над одним завданням.
- **Оркестрація з передаванням завдань** у сценаріях, де агенти передають завдання один одному в міру виконання підзавдань.
- **Магнітна оркестрація** у сценаріях, де агент-менеджер створює та змінює список завдань і координує субагентів для їх виконання.

Щоб забезпечити використання AI-агентів у виробничому середовищі, MAF також містить функції для:

- **Спостережуваності** за допомогою OpenTelemetry, що забезпечує відстеження кожної дії AI-агента, зокрема викликів інструментів, етапів оркестрації, потоків міркувань і моніторингу продуктивності через панелі Microsoft Foundry.
- **Безпеки** завдяки нативному розміщенню агентів у Microsoft Foundry, що має засоби контролю безпеки, як-от рольовий доступ, обробка приватних даних і вбудовані механізми безпеки вмісту.
- **Стійкості**: потоки агентів і робочі процеси можуть призупинятися, відновлюватися та відновлювати роботу після помилок, що дає змогу виконувати триваліші процеси.
- **Контролю**: підтримуються робочі процеси з участю людини, у яких завдання позначаються як такі, що потребують її схвалення.

Microsoft Agent Framework також зосереджена на сумісності завдяки:

- **Незалежності від хмари** — агенти можуть працювати в контейнерах, локально та в різних хмарних середовищах.
- **Незалежності від постачальника** — агентів можна створювати за допомогою бажаного SDK, зокрема Azure OpenAI та OpenAI
- **Інтеграції відкритих стандартів** — агенти можуть використовувати протоколи, як-от Agent-to-Agent(A2A) і Model Context Protocol (MCP), щоб знаходити й використовувати інших агентів та інструменти.
- **Плагіни та конектори** — можна підключатися до служб даних і пам’яті, як-от Microsoft Fabric, SharePoint, Pinecone і Qdrant.

Розгляньмо, як ці функції застосовуються до деяких основних понять Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, розгортайте його в Microsoft Foundry як розміщеного агента або підключайте до агента запитів Foundry. Використовуючи агента запитів, ви доручаєте Foundry виконання оркестрації цього агента; розгортаючи розміщеного агента, ви керуєте оркестрацією за допомогою свого коду, а Foundry відповідає за розміщення. Перегляньте [короткий огляд типів агентів Microsoft в уроці 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), щоб відрізнити вибір платформи від вибору середовища виконання та розміщення.

## Основні поняття Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/uk/agent-components.410a06daf87b4fef.webp)

**Створення агентів**

Агент створюється шляхом визначення служби логічного висновку (постачальника LLM),
набору інструкцій для AI-агента та призначення `name`.
Перш ніж запускати ці приклади, встановіть залежності курсу та налаштуйте свій проєкт Microsoft Foundry
за допомогою [посібника з налаштування курсу](../00-course-setup/README.md).


```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Приклад для окремої кінцевої точки Azure OpenAI див. у [прикладі Azure OpenAI з уроку 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework також містить два клієнти OpenAI. Вони відрізняються тим, який
API викликають:

• **`OpenAIChatClient`**: використовує Responses API — новіший API, який у цьому курсі застосовується для агентів та інструментів.

• **`OpenAIChatCompletionClient`**: використовує Chat Completions API — старіший API «надіслати повідомлення й отримати відповідь», який досі використовують багато наявних програм.

У цьому курсі обидва клієнти підключаються до розгортання моделі в Microsoft Foundry. Передайте їм
`azure_endpoint` і `credential`, використовуючи значення `AZURE_OPENAI_ENDPOINT` та
`AZURE_OPENAI_DEPLOYMENT` з [посібника з налаштування курсу](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Якщо не знаєте, що вибрати, оберіть `OpenAIChatClient`. Значення `model` — це
назва вашого розгортання Foundry, тож на нього поширюється
[графік виведення моделей Foundry з експлуатації](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
а не графік OpenAI.

Для кінцевої точки Chat Completions, сумісної з OpenAI, вкажіть базову URL-адресу й модель.
Для цього прикладу з [MiniMax](https://platform.minimaxi.com/) також потрібен `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Приклад віддалених агентів, які використовують протокол A2A, див. у [прикладі A2A з уроку 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентів**

Використовуйте `agent.run()`, щоб отримати повну відповідь. Щоб отримувати оновлення в міру їх надходження,
перебирайте `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Кожен запуск агента також може мати параметри для налаштування таких значень, як `max_tokens`, що використовується агентом, `tools`, які агент може викликати, і навіть самого `model`, який використовується для агента.

Це корисно, коли для виконання завдання користувача потрібні певні моделі або інструменти.

**Інструменти**

Інструменти можна визначати під час створення агента:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

а також під час запуску агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сеанси агента**

Використовуйте `agent.create_session()` і передавайте той самий сеанс під час кожного запуску, щоб зберігати
стан розмови між ходами. Запуск без сеансу не передає контекст
наступному запуску.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Після цього сеанс можна серіалізувати, щоб зберегти його для подальшого використання:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Проміжне програмне забезпечення агента**

Агенти взаємодіють з інструментами та LLM, щоб виконувати завдання користувача. У певних сценаріях потрібно виконувати дії або відстежувати взаємодії між ними. Проміжне програмне забезпечення агента дає змогу робити це за допомогою:

*Проміжне програмне забезпечення функцій*

Це проміжне програмне забезпечення дає змогу виконувати дію між агентом і функцією/інструментом, який він викликатиме. Наприклад, його можна використовувати для журналювання виклику функції.

У наведеному нижче коді `next` визначає, чи слід викликати наступне проміжне програмне забезпечення, чи безпосередньо функцію.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Проміжне програмне забезпечення чату*

Це проміжне програмне забезпечення дає змогу виконати або записати в журнал дію між агентом і запитами до LLM.

Воно містить важливу інформацію, як-от `messages`, які надсилаються до служби AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Пам’ять агента**

На [уроці про пам’ять агента](../13-agent-memory/README.md) ви дізналися, чому пам’ять важлива:
вона дає агенту змогу пам’ятати сказане вами, тож вам не доводиться повторюватися.
Microsoft Agent Framework пропонує три будівельні блоки для пам’яті, кожен із яких
доповнює попередній. Не обов’язково використовувати всі три одразу. Почніть із сеансів і
додайте решту, коли вони знадобляться вашому агенту.

*Короткострокова пам’ять за допомогою сеансів*

**Сеанс** зберігає історію однієї розмови. Уявіть його як нотатник, який агент
веде під час спілкування з вами. Ви вже ознайомилися із сеансами в розділі «Сеанси агента» вище:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Нічого додатково налаштовувати не потрібно. Agent Framework зберігає повідомлення в сеансі
за вас, використовуючи вбудований **постачальник історії** (компонент, що завантажує та зберігає повідомлення)
під назвою `InMemoryHistoryProvider`. Цей нотатник існує лише доки працює ваша програма.

*Збереження розмови для подальшого використання*

Щоб продовжити розмову після перезапуску програми, збережіть сеанс і знову завантажте його.
`to_dict()` перетворює сеанс разом з історією на звичайні дані, які можна зберегти як JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Агент може відповісти «Лісабон», оскільки відновлений сеанс іще містить попередні
повідомлення. У реальній програмі для кожного користувача зазвичай зберігатиметься окремий сеанс у базі даних,
а не в локальному файлі.

*Довгострокова пам’ять за допомогою постачальників контексту*

Іноді агент має пам’ятати факт упродовж *різних* розмов, наприклад
улюблене місце мандрівника. Для цього використовується **постачальник контексту**. Це невеликий клас із
двома перехоплювачами, які Agent Framework викликає під час кожного запуску:

• **`before_run`**: виконується перед викликом моделі. Використовуйте його, щоб додати інформацію, яку агент має пам’ятати, наприклад: «Цей мандрівник віддає перевагу місцю біля вікна».

• **`after_run`**: виконується після відповіді моделі. Використовуйте його, щоб виявляти нові факти, які варто зберегти.

Ось простий постачальник, який запам’ятовує один тип уподобань:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Щоб скористатися ним, передайте постачальника в `as_agent()` разом із тим самим `client`, який ви створили на
початку цього уроку:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Другий запуск починає новий сеанс, тому він не бачить першої розмови. Агент
однаково пропонує місце біля вікна, оскільки `before_run` додав збережене уподобання
до своїх інструкцій. Сеанси також продовжують працювати як раніше: Agent Framework автоматично додає свій
вбудований постачальник історії, якщо ви не вказали власний.

У цьому прикладі вподобання зберігаються в пам’яті для всіх користувачів, що цілком підходить для навчання.
У реальній програмі їх слід зберігати для кожного користувача в базі даних. Готові служби пам’яті підключаються
так само. Наприклад, необов’язковий пакет `agent-framework-mem0` (на момент написання тексту він
доступний як попередня версія) надає `Mem0ContextProvider`, який зберігає спогади в
[Mem0](../13-agent-memory/README.md#mem0).

**Спостережуваність агентів**

Спостережуваність важлива для створення надійних систем на основі агентів, які легко підтримувати. MAF інтегрується з OpenTelemetry, щоб надавати трасування та вимірювання для кращої спостережуваності.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Робочі процеси

MAF пропонує робочі процеси з попередньо визначеними кроками для виконання завдання, у яких AI-агенти виступають компонентами цих кроків.

Робочі процеси складаються з різних компонентів, що забезпечують кращий контроль потоку виконання. Вони також дають змогу використовувати **оркестрацію кількох агентів** і **контрольні точки** для збереження станів робочого процесу.

Основні компоненти робочого процесу:

**Виконавці**

Виконавці отримують вхідні повідомлення, виконують призначені їм завдання, а потім формують вихідне повідомлення. Так робочий процес просувається до виконання загального завдання. Виконавцями можуть бути як AI-агенти, так і власна логіка.

**Ребра**

Ребра визначають потік повідомлень у робочому процесі. Вони можуть бути:

*Прямі ребра* — прості зв’язки один до одного між виконавцями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Умовні ребра* — активуються після виконання певної умови. Наприклад, якщо в готелі немає вільних номерів, виконавець може запропонувати інші варіанти.

*Ребра switch-case* — спрямовують повідомлення до різних виконавців відповідно до заданих умов. Наприклад, якщо мандрівник має пріоритетний доступ, його завдання оброблятимуться в іншому робочому процесі.

*Ребра розгалуження* — надсилають одне повідомлення кільком адресатам.

*Ребра об’єднання* — збирають кілька повідомлень від різних виконавців і надсилають їх одному адресату.

**Події**

Перевіряйте `event.type` для кожного `WorkflowEvent`, щоб дізнатися, що сталося:

- `started` — виконання робочого процесу починається
- `output` — робочий процес створює вихідні дані в `event.data`
- `failed` — робочий процес завершується з помилкою
- `executor_invoked` — виконавець починає обробку
- `executor_completed` — виконавець завершує обробку
- `request_info` — виконавець запитує вхідні дані. Щоб надіслати відповідь, використовуйте `event.request_id`.

## Розширені шаблони MAF

У розділах вище розглянуто основні поняття Microsoft Agent Framework. Під час створення складніших агентів варто врахувати такі розширені шаблони:

- **Композиція проміжного програмного забезпечення**: об’єднуйте в ланцюжок кілька обробників проміжного програмного забезпечення (журналювання, автентифікація, обмеження частоти запитів), використовуючи проміжне програмне забезпечення функцій і чату для точного керування поведінкою агента.
- **Контрольні точки робочих процесів**: використовуйте події та серіалізацію робочих процесів, щоб зберігати й відновлювати тривалі процеси агентів.
- **Динамічний вибір інструментів**: поєднуйте RAG за описами інструментів із реєстрацією інструментів MAF, щоб показувати лише інструменти, доречні для кожного запиту.
- **Передавання завдань між агентами**: використовуйте ребра робочих процесів і умовну маршрутизацію для оркестрації передавання завдань між спеціалізованими агентами.

## Розміщення агентів LangChain / LangGraph у Microsoft Foundry

Microsoft Agent Framework є **сумісним із різними фреймворками** — ви не обмежені агентами, написаними за допомогою MAF. Якщо у вас уже є агент, створений за допомогою **LangChain** або **LangGraph**, ви можете запускати його як **розміщеного агента Microsoft Foundry**, щоб Foundry керував середовищем виконання, сеансами, масштабуванням, ідентифікацією та кінцевими точками протоколу, а логіка вашого агента залишалася в LangGraph.

Це реалізовано за допомогою пакета `langchain_azure_ai.agents.hosting`, який надає скомпільований граф LangGraph через ті самі протоколи, що й розміщені агенти Foundry.

**1. Установіть додатковий компонент для розміщення:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатковий компонент `hosting` встановлює бібліотеки протоколів Foundry: `azure-ai-agentserver-responses` (кінцеву точку `/responses`, сумісну з OpenAI) і `azure-ai-agentserver-invocations` (універсальну кінцеву точку `/invocations`).

**2. Виберіть протокол розміщення:**

| Протокол | Клас хоста | Кінцева точка | Використовуйте, якщо |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Вам потрібні сумісний з OpenAI чат, потокова передача, історія відповідей і прив’язка до розмови — рекомендований варіант за замовчуванням для розмовних агентів. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Вам потрібні власна структура JSON, кінцева точка на зразок вебхука або обробка, не пов’язана з розмовами. |

Оскільки **Responses API є основним API для розробки агентів у Foundry**, для більшості агентів почніть із `ResponsesHostServer`.

**3. Налаштуйте змінні середовища** (`az login` спочатку, щоб `DefaultAzureCredential` міг пройти автентифікацію):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Коли згодом агент запускатиметься як розміщений агент у Foundry, платформа автоматично надаватиме `FOUNDRY_PROJECT_ENDPOINT`.

**4. Надайте доступ до агента LangGraph через протокол Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Запустіть його локально за допомогою `python main.py`, а потім надішліть запит Responses до `http://localhost:8088/responses`.

**Основні особливості:**

- **Розмови**: Клієнти продовжують розмову, передаючи `previous_response_id` або ідентифікатор `conversation`. Якщо ваш граф скомпільовано з контрольним механізмом LangGraph, Foundry прив’язує стан розмови до контрольної точки (у робочому середовищі використовуйте надійний контрольний механізм; `MemorySaver` підійде для локального тестування).
- **Людина в циклі**: Якщо ваш граф використовує LangGraph `interrupt()`, `ResponsesHostServer` показує очікуване переривання як елемент Responses `function_call` / `mcp_approval_request`, а клієнти відновлюють виконання за допомогою відповідного `function_call_output` / `mcp_approval_response`.
- **Розгортання у Foundry**: Цей локальний приклад `ResponsesHostServer` сам по собі не є шаблоном розгортання у Foundry. Для фактичного розгортання дотримуйтеся актуального [короткого посібника з розміщених агентів](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), виберіть у ньому шлях LangChain/LangGraph і скористайтеся підтримуваним [прикладом розміщеного агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для розгортання потрібна роль **Foundry Project Manager** і додаткові передумови проєкту; перегляньте шаблон, перш ніж створювати ресурси.

Запускна локальна версія цього прикладу міститься у файлі [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Повний посібник із розміщення LangGraph, зокрема протокол Invocations, власні схеми запитів і виправлення неполадок, див. у статті [Розміщення агентів LangGraph як розміщених агентів Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Приклади коду 

Приклади коду для Microsoft Agent Framework можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` і `xx-dotnet-agent-framework`.

## Маєте ще запитання про Microsoft Agent Framework?

Приєднуйтеся до [Discord-спільноти Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), щоб познайомитися з іншими учнями, відвідати години консультацій і отримати відповіді на запитання про ШІ-агентів.
## Попередній урок

[Пам’ять для ШІ-агентів](../13-agent-memory/README.md)

## Наступний урок

[Створення агентів для роботи з комп’ютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->