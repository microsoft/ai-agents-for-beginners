# Вивчення Microsoft Agent Framework

![Agent Framework](../../../translated_images/uk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Вступ

Цей урок охоплює:

- Розуміння Microsoft Agent Framework: ключові особливості та цінність  
- Вивчення ключових концепцій Microsoft Agent Framework
- Розширені шаблони MAF: workflows, middleware та пам’ять

## Цілі навчання

Після проходження цього уроку ви знатимете, як:

- Створювати AI-агентів, готових до продуктивного використання, з Microsoft Agent Framework
- Застосовувати основні функції Microsoft Agent Framework для ваших агентних випадків використання
- Використовувати розширені шаблони, включно з workflows, middleware та спостережуваністю

## Приклади коду 

Приклади коду для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` та `xx-dotnet-agent-framework`.

## Розуміння Microsoft Agent Framework

![Framework Intro](../../../translated_images/uk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — це уніфікований фреймворк Microsoft для створення AI-агентів. Він пропонує гнучкість для вирішення широкого спектру агентних випадків використання, з якими стикаються як у продуктивних, так і в дослідницьких середовищах, зокрема:

- **Послідовне оркестрування агентів** у сценаріях, де потрібні покрокові workflows.
- **Паралельне оркестрування** у сценаріях, де агенти мають одночасно виконувати завдання.
- **Оркестрування групового чату** у сценаріях, де агенти можуть спільно працювати над одним завданням.
- **Оркестрування передачі** у сценаріях, де агенти передають завдання між собою після виконання підзавдань.
- **Магнітне оркестрування** у сценаріях, де менеджер-агент створює та модифікує список завдань та координує спільних агентів для виконання завдання.

Для надання AI-агентів у продуктивному середовищі MAF також включає функції для:

- **Спостережуваності** через використання OpenTelemetry, де кожна дія AI-агента, включно з викликом інструментів, кроками оркестрування, логікою міркувань і моніторингом продуктивності через інформаційні панелі Microsoft Foundry.
- **Безпеки** шляхом розміщення агентів нативно на Microsoft Foundry із контролем доступу на основі ролей, обробкою приватних даних і вбудованою безпекою контенту.
- **Стійкості** — потоки агентів і workflows можуть зупинятися, відновлюватися і відновлюватися після помилок, що дозволяє реалізовувати довготривалі процеси.
- **Керування** — підтримуються workflows з участю людини, де завдання позначаються як такі, що потребують затвердження людиною.

Microsoft Agent Framework також орієнтований на взаємодію, забезпечуючи:

- **Незалежність від хмари** — агенти можуть працювати у контейнерах, локально та в різних хмарах.
- **Незалежність від постачальника** — агенти можуть створюватися за допомогою вашого улюбленого SDK, включно з Azure OpenAI та OpenAI.
- **Інтеграцію відкритих стандартів** — агенти можуть використовувати протоколи, такі як Agent-to-Agent (A2A) і Model Context Protocol (MCP) для виявлення та використання інших агентів і інструментів.
- **Плагіни та конектори** — можливі підключення до служб даних і пам’яті, таких як Microsoft Fabric, SharePoint, Pinecone та Qdrant.

Розглянемо, як ці функції застосовуються до деяких ключових концепцій Microsoft Agent Framework.

Запускайте свій код Microsoft Agent Framework локально, розгортайте його у Microsoft Foundry як розміщеного агента або підключайте до агента prompt у Foundry. Використання агента prompt означає, що Foundry керує оркеструванням агента; розгортання розміщеного агента означає, що ваш код контролює оркестрування, а Foundry — розміщення. Ознайомтеся з [типа́ми агентів Microsoft — урок 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), щоб відокремити вибір фреймворка від вибору середовища виконання та розміщення.

## Ключові концепції Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/uk/agent-components.410a06daf87b4fef.webp)

**Створення агентів**

Створення агента здійснюється шляхом визначення сервісу висновку (постачальника LLM),
набору інструкцій для AI-агента та призначеного `name`.
Встановіть залежності курсу та налаштуйте проект Microsoft Foundry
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

Для автономної точки доступу Azure OpenAI дивіться [Приклад Azure OpenAI уроку 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Якщо ви також користуєтеся OpenAI, встановіть `OPENAI_API_KEY` у вашому середовищі. `OpenAIChatClient`
використовує API Responses, а `OpenAIChatCompletionClient` — API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Для сумісної з OpenAI точки доступу Chat Completions вкажіть її базовий URL і модель.
Цей приклад [MiniMax](https://platform.minimaxi.com/) також потребує `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Для віддалених агентів, що використовують протокол A2A, дивіться [Приклад A2A уроку 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентів**

Використовуйте `agent.run()` для отримання повної відповіді. Щоб отримувати оновлення у міру їх надходження,
ітеруйтеся по `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Для кожного запуску агента також доступні опції налаштування параметрів, таких як `max_tokens`, які використовуються агентом, `tools`, які агент може викликати, та навіть сам `model`, що використовується для агента.

Це корисно у випадках, коли для виконання завдання користувача потрібні конкретні моделі або інструменти.

**Інструменти**

Інструменти можна визначати як під час створення агента:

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

так і під час запуску агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сеанси агента**

Використовуйте `agent.create_session()` і передавайте ту ж сесію для кожного запуску, щоб зберегти
стан розмови між кроками. Запуск без сесії не ділиться контекстом
з пізнішим запуском.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Потім сесію можна серіалізувати для збереження і подальшого використання:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware агента**

Агенти взаємодіють з інструментами та LLM для виконання завдань користувача. У деяких сценаріях ми хочемо виконувати дії або відслідковувати взаємодії між ними. Middleware агента дозволяє це робити через:

*Функціональний Middleware*

Цей middleware дозволяє виконати дію між агентом і функцією/інструментом, який він буде викликати. Приклад використання — логування виклику функції.

У коді нижче `next` визначає, чи викликати наступний middleware або фактичну функцію.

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

*Chat Middleware*

Цей middleware дозволяє виконати або зафіксувати дію між агентом та запитами до LLM.

Він містить важливу інформацію, таку як `messages`, що відправляється до AI-сервісу.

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

Як розглянуто в уроці `Agentic Memory`, пам’ять є важливим елементом для роботи агента в різних контекстах. MAF пропонує кілька типів пам’яті:

*Пам’ять у оперативній пам’яті*

Це пам’ять, що зберігається у сесіях під час виконання застосунку.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постійні повідомлення*

Ця пам’ять використовується для збереження історії розмови між різними сесіями. Визначається через `chat_message_store_factory`:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Динамічна пам’ять*

Ця пам’ять додається до контексту перед запуском агентів. Її можна зберігати у зовнішніх сервісах на кшталт mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Спостережуваність агента**

Спостережуваність важлива для побудови надійних і керованих агентних систем. MAF інтегрується з OpenTelemetry для забезпечення трасування і метрів для кращої спостережуваності.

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

### Workflows

MAF пропонує workflows — попередньо визначені кроки для виконання завдання, що включають AI-агентів як компоненти цих кроків.

Workflows складаються з різних компонентів, що дозволяють кращий контроль потоку. Workflows також підтримують **оркестрування кількох агентів** та **контрольні точки** для збереження станів workflow.

Основні компоненти workflow:

**Виконавці (Executors)**

Виконавці отримують вхідні повідомлення, виконують призначені завдання і генерують вихідне повідомлення. Це штовхає workflow уперед до завершення більшого завдання. Виконавцями можуть бути AI-агенти або власна логіка.

**Ребра (Edges)**

Ребра визначають потік повідомлень у workflow. Вони можуть бути:

*Прямі ребра* — прості зв’язки один-до-одного між виконавцями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Умовні ребра* — активуються після виконання певної умови. Наприклад, коли готельні номери недоступні, виконавець може запропонувати інші варіанти.

*Ребра вибору (Switch-case)* — маршрутизують повідомлення до різних виконавців за визначеними умовами. Наприклад, якщо у подорожуючого є пріоритетний доступ, його завдання обробляються через інший workflow.

*Розгалужувальні ребра (Fan-out)* — надсилають одне повідомлення до кількох цілей.

*Збиральні ребра (Fan-in)* — збирають кілька повідомлень від різних виконавців і надсилають одному отримувачу.

**Події (Events)**

Для покращення спостережуваності workflow, MAF пропонує вбудовані події для виконання, включно з:

- `WorkflowStartedEvent`  - Початок виконання workflow
- `WorkflowOutputEvent` - Workflow генерує вихід
- `WorkflowErrorEvent` - Виникла помилка у workflow
- `ExecutorInvokeEvent`  - Виконавець починає обробку
- `ExecutorCompleteEvent`  - Виконавець завершив обробку
- `RequestInfoEvent` - Здійснюється запит

## Розширені шаблони MAF

Попередні розділи охоплюють ключові концепції Microsoft Agent Framework. Під час створення складніших агентів варто розглянути такі розширені шаблони:

- **Складення Middleware**: поєднуйте кілька обробників middleware (логування, авторизація, обмеження швидкості) за допомогою функціонального та чат middleware для тонкого керування поведінкою агента.
- **Контрольні точки workflow**: використовуйте події workflow і серіалізацію для збереження та відновлення довготривалих процесів агента.
- **Динамічний вибір інструментів**: поєднуйте RAG над описами інструментів із реєстрацією інструментів MAF, щоб показувати лише релевантні інструменти на запит.
- **Передача між кількома агентами**: використовуйте ребра workflow та умовне маршрутизування для оркестрування передачі між спеціалізованими агентами.

## Хостинг агентів LangChain / LangGraph на Microsoft Foundry

Microsoft Agent Framework є **фреймворк-інтероперабельним** — ви не обмежені агентами, написаними з MAF. Якщо у вас вже є агент, створений з використанням **LangChain** або **LangGraph**, ви можете запускати його як **розміщеного агента Microsoft Foundry**, так що Foundry керує середовищем виконання, сесіями, масштабуванням, ідентифікацією та кінцевими точками протоколів, у той час як логіка вашого агента залишається у LangGraph.

Це реалізується за допомогою пакету `langchain_azure_ai.agents.hosting`, який експонує скомпільований граф LangGraph через ті ж протоколи, що використовують розміщені агенти Foundry.

**1. Встановіть додатковий хостинг:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додаток `hosting` встановлює бібліотеки протоколів Foundry: `azure-ai-agentserver-responses` (OpenAI-сумісний `/responses` endpoint) та `azure-ai-agentserver-invocations` (універсальний `/invocations` endpoint).

**2. Виберіть протокол хостингу:**

| Протокол | Клас Хоста | Endpoint | Використання |
|----------|------------|----------|------------|
| **Responses** | `ResponsesHostServer` | `/responses` | Якщо потрібен OpenAI-сумісний чат, потокова передача, історія відповідей і threading розмов — рекомендований вибір за замовчуванням для розмовних агентів. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Для користувацької JSON-форми, webhook-стилю endpoints або неконверсійної обробки. |

Оскільки **API Responses є основним API для розробки агентів у Foundry**, почніть з `ResponsesHostServer` для більшості агентів.

**3. Налаштуйте змінні оточення** (`az login` спочатку, щоб `DefaultAzureCredential` могла аутентифікуватися):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Коли агент пізніше запускається як розміщений агент у Foundry, платформа автоматично впроваджує `FOUNDRY_PROJECT_ENDPOINT`.

**4. Експонуйте агента LangGraph через протокол Responses:**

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

Запустіть локально з `python main.py`, а потім надішліть запит Responses на `http://localhost:8088/responses`.

**Ключові поведінки:**

- **Розмови**: клієнти продовжують розмову, передаючи `previous_response_id` або `conversation` ID. Якщо ваш граф скомпільований з LangGraph checkpointer, Foundry зберігає стан розмови у контрольну точку (для продакшн використовуйте довговічний чекпойнтер; `MemorySaver` підходить для локального тестування).
- **Людина у циклі**: якщо ваш граф використовує LangGraph `interrupt()`, `ResponsesHostServer` відображає очікуваний перерив як Responses `function_call` / `mcp_approval_request` елемент, а клієнти відновлюють з відповідним `function_call_output` / `mcp_approval_response`.
- **Розгортання у Foundry**: використовуйте Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (локально, потребує Docker), потім `azd provision` і `azd deploy`. Розгортання розміщеного агента потребує ролі **Foundry Project Manager**.

Запускна версія цього прикладу знаходиться у [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Для повного керівництва (протокол Invocations, користувацькі схеми запитів і усунення проблем) дивіться [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Приклади коду 

Приклади коду для Microsoft Agent Framework можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` та `xx-dotnet-agent-framework`.

## Маєте ще питання про Microsoft Agent Framework?

Приєднуйтесь до [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), щоб зустрітися з іншими учнями, відвідати години консультацій та отримати відповіді на свої запитання щодо AI агентів.
## Попередній урок

[Пам’ять для AI Агентів](../13-agent-memory/README.md)

## Наступний урок

[Створення агентів для використання комп’ютера (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->