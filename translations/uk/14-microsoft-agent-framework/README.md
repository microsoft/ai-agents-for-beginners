# Огляд Microsoft Agent Framework

![Agent Framework](../../../translated_images/uk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Вступ

У цьому уроці розглянемо:

- Розуміння Microsoft Agent Framework: ключові функції та переваги  
- Основні концепції Microsoft Agent Framework
- Розширені шаблони MAF: робочі процеси, проміжне програмне забезпечення та пам’ять

## Цілі навчання

Після завершення цього уроку ви знатимете, як:

- Створювати готових до виробничого використання ШІ-агентів за допомогою Microsoft Agent Framework
- Застосовувати основні функції Microsoft Agent Framework у своїх агентних сценаріях використання
- Використовувати розширені шаблони, зокрема робочі процеси, проміжне програмне забезпечення та спостережуваність

## Приклади коду 

Приклади коду для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` і `xx-dotnet-agent-framework` .

## Розуміння Microsoft Agent Framework

![Вступ до Agent Framework](../../../translated_images/uk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — це уніфікований фреймворк Microsoft для створення ШІ-агентів. Він пропонує гнучкість для роботи з широким спектром агентних сценаріїв використання у виробничому середовищі та дослідженнях, зокрема:

- **Послідовна оркестрація агентів** для сценаріїв, у яких потрібні покрокові робочі процеси.
- **Паралельна оркестрація** для сценаріїв, у яких агентам потрібно виконувати завдання одночасно.
- **Оркестрація групового чату** для сценаріїв, у яких агенти можуть спільно працювати над одним завданням.
- **Оркестрація з передаванням завдань** для сценаріїв, у яких агенти передають завдання один одному після виконання підзавдань.
- **Оркестрація з координатором** для сценаріїв, у яких агент-менеджер створює та змінює список завдань і координує роботу субагентів для їх виконання.

Для виробничого використання ШІ-агентів MAF також передбачає такі можливості:

- **Спостережуваність** завдяки використанню OpenTelemetry, що дає змогу відстежувати кожну дію ШІ-агента, зокрема виклики інструментів, етапи оркестрації, перебіг міркувань і продуктивність за допомогою інформаційних панелей Microsoft Foundry.
- **Безпека** завдяки нативному розміщенню агентів у Microsoft Foundry, який містить засоби безпеки, як-от рольовий контроль доступу, захист приватних даних і вбудовані механізми безпеки вмісту.
- **Стійкість** оскільки потоки агентів і робочі процеси можна призупиняти, відновлювати та повертати до роботи після помилок, що дає змогу виконувати тривалі процеси.
- **Контроль** оскільки підтримуються робочі процеси з участю людини, у яких завдання позначаються як такі, що потребують схвалення людиною.

Microsoft Agent Framework також орієнтований на взаємодію з іншими системами завдяки:

- **Незалежності від хмарного середовища** — агенти можуть працювати в контейнерах, локально та в різних хмарних середовищах.
- **Незалежності від постачальника** — агентів можна створювати за допомогою бажаного SDK, зокрема Azure OpenAI та OpenAI
- **Інтеграції відкритих стандартів** — агенти можуть використовувати протоколи, як-от Agent-to-Agent(A2A) і Model Context Protocol (MCP) для виявлення та використання інших агентів і інструментів.
- **Плагіни та конектори** — можна підключатися до служб даних і пам’яті, як-от Microsoft Fabric, SharePoint, Pinecone та Qdrant.

Розгляньмо, як ці можливості застосовуються до основних концепцій Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, розгортайте його в Microsoft Foundry як розміщеного агента або підключайте до агента запитів Foundry. У разі використання агента запитів Foundry виконує оркестрацію цього агента; під час розгортання розміщеного агента оркестрацією керує ваш код, а Foundry відповідає за розміщення. Перегляньте [Огляд типів агентів Microsoft в уроці 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) щоб відокремити вибір фреймворку від вибору середовища виконання та розміщення.

## Основні концепції Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/uk/agent-components.410a06daf87b4fef.webp)

**Створення агентів**

Агент створюють, визначаючи службу інференсу (постачальника LLM), набір інструкцій, яких має дотримуватися ШІ-агент, і призначений
набір інструкцій для ШІ-агента та призначений `name`.
Установіть залежності курсу та налаштуйте проєкт Microsoft Foundry
за допомогою [посібника з налаштування курсу](../00-course-setup/README.md) перед запуском
цих прикладів.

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

Відомості про окрему кінцеву точку Azure OpenAI див. у [прикладі Azure OpenAI з уроку 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework також містить два клієнти OpenAI. Вони відрізняються тим, який
API вони викликають:

• **`OpenAIChatClient`**: Використовує Responses API — новіший API, який у цьому курсі застосовується для агентів та інструментів.

• **`OpenAIChatCompletionClient`**: Використовує Chat Completions API — старіший API за схемою «надіслати повідомлення й отримати відповідь», який досі використовують багато наявних програм.

У цьому курсі обидва клієнти підключаються до розгортання моделі в Microsoft Foundry. Передайте
їм `azure_endpoint` і `credential`, використовуючи `AZURE_OPENAI_ENDPOINT` та
`AZURE_OPENAI_DEPLOYMENT` значення з [посібника з налаштування курсу](../00-course-setup/README.md):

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

Якщо не знаєте, який вибрати, оберіть `OpenAIChatClient`. Значення `model` — це
назва розгортання в Foundry, тож воно відповідає
[графіку виведення моделей Foundry з експлуатації](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
, а не графіку OpenAI.

Для кінцевої точки Chat Completions, сумісної з OpenAI, укажіть її базову URL-адресу та модель.
У цьому [MiniMax](https://platform.minimaxi.com/) прикладі також потрібне `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Приклади віддалених агентів, що використовують протокол A2A, див. у [прикладі A2A з уроку 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентів**

Використовуйте `agent.run()` для отримання повної відповіді. Щоб отримувати оновлення в міру їх надходження,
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

Для кожного запуску агента можна також задати параметри, як-от `max_tokens` яку використовує агент, `tools` які інструменти агент може викликати, і навіть `model` яку саме модель використовує агент.

Це корисно в ситуаціях, коли для виконання завдання користувача потрібні певні моделі або інструменти.

**Інструменти**

Інструменти можна визначити під час створення агента:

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

**Сеанси агентів**

Використовуйте `agent.create_session()` і передавайте той самий сеанс під час кожного запуску, щоб зберігати
стан розмови між ходами. Запуск без сеансу не передає контекст
наступному запуску.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Потім можна серіалізувати сеанс, щоб зберегти його для подальшого використання:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Проміжне програмне забезпечення агента**

Агенти взаємодіють з інструментами та LLM, щоб виконувати завдання користувачів. У певних сценаріях потрібно виконувати дії або відстежувати взаємодії між ними. Проміжне програмне забезпечення агента дає змогу робити це за допомогою:

*Проміжного програмного забезпечення функцій*

Це проміжне програмне забезпечення дає змогу виконувати дію між агентом і функцією/інструмента, який він викликатиме. Наприклад, його можна використовувати для журналювання виклику функції.

У наведеному нижче коді `next` визначає, чи слід викликати наступний компонент проміжного програмного забезпечення, чи саму функцію.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Проміжного програмного забезпечення чату*

Це проміжне програмне забезпечення дає змогу виконувати дію або журналювати її між агентом і запитами до LLM.

Тут міститься важлива інформація, зокрема `messages` які надсилаються до служби ШІ.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Пам’ять агента**

На уроці [«Пам’ять агента»](../13-agent-memory/README.md)ви дізналися, чому пам’ять важлива:
вона дає агенту змогу пам’ятати сказане вами, щоб вам не доводилося повторюватися.
Microsoft Agent Framework надає три базові компоненти для роботи з пам’яттю, кожен із яких
розвиває попередній. Не обов’язково використовувати всі три одразу. Почніть із сеансів і
додавайте інші компоненти, коли вони знадобляться вашому агенту.

*Короткочасна пам’ять за допомогою сеансів*

Сеанс **сеанс** зберігає історію однієї розмови. Уявіть його як блокнот, який агент
веде під час вашої розмови. Про сеанси йшлося вище в розділі «Сеанси агентів»:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Нічого додатково налаштовувати не потрібно. Agent Framework зберігає повідомлення в сеансі
за допомогою вбудованого **постачальника історії** (— компонента, який завантажує та зберігає повідомлення)
під назвою `InMemoryHistoryProvider`. Цей блокнот існує лише під час роботи програми.

*Збереження розмови для подальшого використання*

Щоб продовжити розмову після перезапуску програми, збережіть сеанс і завантажте його знову.
`to_dict()` перетворює сеанс, зокрема його історію, на звичайні дані, які можна зберегти у форматі JSON:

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

Агент може відповісти «Лісабон», оскільки відновлений сеанс усе ще містить попередні
повідомлення. У реальній програмі зазвичай зберігають окремий сеанс для кожного користувача в базі даних,
а не в локальному файлі.

*Довготривала пам’ять за допомогою постачальників контексту*

Іноді агенту потрібно пам’ятати факт упродовж *різних* розмов, наприклад
улюблене місце мандрівника. За це відповідає **постачальник контексту** . Це невеликий клас із
двома хуками, які Agent Framework викликає під час кожного запуску:

• **`before_run`**: Виконується перед викликом моделі. Використовуйте його, щоб додати відомості, які агент має пам’ятати, наприклад: «Цей мандрівник віддає перевагу місцю біля вікна».

• **`after_run`**: Виконується після відповіді моделі. Використовуйте його, щоб знаходити нові факти, які варто зберегти.

Ось невеликий постачальник, який запам’ятовує один тип уподобань:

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

Щоб використати його, передайте постачальника в `as_agent()` з тим самим `client` який ви створили на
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

Другий запуск починається з нового сеансу, тому він не має доступу до першої розмови. Однак
агент усе одно пропонує місце біля вікна, оскільки `before_run` додало збережене уподобання
до його інструкцій. Сеанси також продовжують працювати як раніше: Agent Framework автоматично додає
вбудований постачальник історії, якщо ви не вказали власний.

У цьому прикладі уподобання зберігаються в пам’яті для всіх користувачів — для навчання цього достатньо.
У реальній програмі їх слід зберігати для кожного користувача окремо в базі даних. Готові служби пам’яті підключаються
так само. Наприклад, необов’язковий пакет `agent-framework-mem0` пакет (попередньої версії
станом на момент написання) надає `Mem0ContextProvider`, де спогади зберігаються в
[Mem0](../13-agent-memory/README.md#mem0).

**Спостережуваність агентів**

Спостережуваність важлива для створення надійних і зручних у супроводі агентних систем. MAF інтегрується з OpenTelemetry, щоб забезпечити трасування та метрики для кращої спостережуваності.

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

MAF пропонує заздалегідь визначені етапи виконання завдань, у які як компоненти включено ШІ-агентів.

Робочі процеси складаються з різних компонентів, що дають змогу краще керувати потоком виконання. Робочі процеси також забезпечують **оркестрацію кількох агентів** і **контрольні точки** для збереження стану робочого процесу.

Основні компоненти робочого процесу:

**Виконавці**

Виконавці отримують вхідні повідомлення, виконують призначені завдання, а потім створюють вихідне повідомлення. Це просуває робочий процес до виконання загального завдання. Виконавцями можуть бути ШІ-агенти або власна логіка.

**Ребра**

Ребра визначають потік повідомлень у робочому процесі. Вони можуть бути такими:

*Прямі ребра* — прості з’єднання один-до-одного між виконавцями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Умовні ребра* — активуються після виконання певної умови. Наприклад, якщо місць у готелях немає, виконавець може запропонувати інші варіанти.

*Ребра switch-case* — спрямовують повідомлення до різних виконавців залежно від заданих умов. Наприклад, якщо клієнт, який планує подорож, має пріоритетний доступ, його завдання оброблятимуться в іншому робочому процесі.

*Ребра розгалуження* — надсилають одне повідомлення кільком адресатам.

*Ребра злиття* — збирають кілька повідомлень від різних виконавців і надсилають їх одному адресату.

**Події**

Щоб покращити спостережуваність робочих процесів, MAF надає вбудовані події виконання, зокрема:

- `WorkflowStartedEvent`  — починається виконання робочого процесу
- `WorkflowOutputEvent` — робочий процес створює вихідні дані
- `WorkflowErrorEvent` — у робочому процесі виникає помилка
- `ExecutorInvokeEvent`  — виконавець починає обробку
- `ExecutorCompleteEvent`  — виконавець завершує обробку
- `RequestInfoEvent` — надсилається запит

## Розширені шаблони MAF

У розділах вище розглянуто основні концепції Microsoft Agent Framework. Створюючи складніших агентів, зверніть увагу на такі розширені шаблони:

- **Композиція проміжного програмного забезпечення**: Об’єднуйте кілька обробників проміжного програмного забезпечення (журналювання, автентифікацію, обмеження частоти запитів) за допомогою проміжного програмного забезпечення функцій і чату для точного керування поведінкою агента.
- **Контрольні точки робочого процесу**: Використовуйте події робочого процесу та серіалізацію, щоб зберігати й відновлювати тривалі процеси агента.
- **Динамічний вибір інструментів**: Поєднуйте RAG для описів інструментів із реєстрацією інструментів MAF, щоб для кожного запиту надавати лише відповідні інструменти.
- **Передавання завдань між агентами**: Використовуйте ребра робочого процесу й умовну маршрутизацію для передавання завдань між спеціалізованими агентами.

## Розміщення LangChain / агентів LangGraph у Microsoft Foundry

Microsoft Agent Framework є **сумісним із різними фреймворками** — ви не обмежені агентами, створеними за допомогою MAF. Якщо у вас уже є агент, створений за допомогою **LangChain** або **LangGraph**, його можна запускати як **розміщений агент Microsoft Foundry** щоб Foundry керувала середовищем виконання, сеансами, масштабуванням, ідентифікацією та кінцевими точками протоколів, а логіка агента залишалася в LangGraph.

Для цього використовується `langchain_azure_ai.agents.hosting` пакет, який надає скомпільований граф LangGraph через ті самі протоколи, що й розміщені агенти Foundry.

**1. Установіть додатковий компонент для розміщення:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатковий компонент `hosting` встановлює бібліотеки протоколів Foundry: `azure-ai-agentserver-responses` (сумісну з OpenAI `/responses` кінцеву точку) і `azure-ai-agentserver-invocations` (універсальну `/invocations` кінцеву точку).

**2. Виберіть протокол розміщення:**

| Протокол | Клас хоста | Кінцева точка | Використовуйте, коли |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Потрібні сумісний з OpenAI чат, потокова передача, історія відповідей і зв’язування розмов — рекомендований варіант за замовчуванням для розмовних агентів. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Потрібна власна структура JSON, кінцева точка у стилі вебхука або обробка, що не є розмовною. |

Оскільки **Responses API є основним API для розробки агентів у Foundry**, почніть із `ResponsesHostServer` для більшості агентів.

**3. Налаштуйте змінні середовища** (`az login` спочатку, щоб `DefaultAzureCredential` могла пройти автентифікацію):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Коли згодом агент працюватиме як розміщений агент у Foundry, платформа автоматично додасть `FOUNDRY_PROJECT_ENDPOINT` автоматично.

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

**Ключові особливості:**

- **Розмови**: Клієнти продовжують розмову, передаючи `previous_response_id` або `conversation` ID. Якщо ваш граф скомпільовано з контрольним механізмом LangGraph, Foundry прив’язує стан розмови до контрольної точки (у production використовуйте надійний контрольний механізм; `MemorySaver` підходить для локального тестування).
- **Участь людини в циклі**: Якщо ваш граф використовує LangGraph `interrupt()`, `ResponsesHostServer` передає очікуване переривання як елемент Responses `function_call` / `mcp_approval_request` , а клієнти продовжують роботу, передаючи відповідний `function_call_output` / `mcp_approval_response`.
- **Розгортання у Foundry**: Цей локальний `ResponsesHostServer` приклад сам по собі не є шаблоном розгортання у Foundry. Щоб виконати справжнє розгортання, скористайтеся актуальним [коротким посібником із розміщених агентів](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), виберіть у ньому шлях LangChain/LangGraph і скористайтеся підтримуваним [прикладом розміщеного агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для розгортання потрібна роль **Менеджер проекту Foundry** та виконання додаткових вимог до проекту; перш ніж створювати ресурси, перегляньте шаблон.

Запуск локальної версії цього прикладу доступний у [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Повний посібник із розміщення LangGraph, зокрема протокол Invocations, власні схеми запитів і усунення несправностей, див. тут: [Розміщення агентів LangGraph як розміщених агентів Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Приклади коду 

Приклади коду для Microsoft Agent Framework можна знайти в цьому репозиторії в каталозі `xx-python-agent-framework` і `xx-dotnet-agent-framework` файлах.

## Маєте ще запитання про Microsoft Agent Framework?

Приєднуйтеся до [Discord-сервера Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) щоб познайомитися з іншими учасниками, відвідати години консультацій і отримати відповіді на запитання про ШІ-агентів.
## Попередній урок

[Пам’ять для ШІ-агентів](../13-agent-memory/README.md)

## Наступний урок

[Створення агентів для керування комп’ютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->