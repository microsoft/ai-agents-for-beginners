# Огляд Microsoft Agent Framework

![Agent Framework](../../../translated_images/uk/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Вступ

У цьому уроці розглянемо:

- Розуміння Microsoft Agent Framework: ключові функції та переваги  
- Огляд ключових понять Microsoft Agent Framework
- Розширені шаблони MAF: робочі процеси, проміжне програмне забезпечення та пам’ять

## Навчальні цілі

Після завершення цього уроку ви знатимете, як:

- Створювати готових до використання у виробничому середовищі агентів ШІ за допомогою Microsoft Agent Framework
- Застосовувати основні функції Microsoft Agent Framework у своїх сценаріях використання агентів
- Використовувати розширені шаблони, зокрема робочі процеси, проміжне програмне забезпечення та спостережуваність

## Приклади коду 

Приклади коду для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` і `xx-dotnet-agent-framework`.

## Розуміння Microsoft Agent Framework

![Framework Intro](../../../translated_images/uk/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — це уніфікований фреймворк Microsoft для створення агентів ШІ. Він надає гнучкість для роботи з різноманітними сценаріями використання агентів у виробничому середовищі та дослідницьких умовах, зокрема:

- **Послідовна оркестрація агентів** у сценаріях, де потрібні покрокові робочі процеси.
- **Паралельна оркестрація** у сценаріях, де агенти мають виконувати завдання одночасно.
- **Оркестрація групового чату** у сценаріях, де агенти можуть спільно працювати над одним завданням.
- **Оркестрація з передаванням завдань** у сценаріях, де агенти передають завдання один одному після завершення підзавдань.
- **Магнітна оркестрація** у сценаріях, де агент-менеджер створює та змінює список завдань і координує роботу субагентів для їх виконання.

Для впровадження агентів ШІ у виробниче середовище MAF також містить функції для:

- **Спостережуваності** за допомогою OpenTelemetry, яка забезпечує відстеження кожної дії агента ШІ, включно з викликами інструментів, кроками оркестрації та потоками міркувань, а також моніторинг продуктивності за допомогою інформаційних панелей Microsoft Foundry.
- **Безпеки** завдяки нативному розміщенню агентів у Microsoft Foundry, що передбачає засоби контролю безпеки, як-от рольовий доступ, обробка приватних даних і вбудовані засоби забезпечення безпеки вмісту.
- **Стійкості**: потоки агентів і робочі процеси можна призупинити, відновити та відновити після помилок, що дає змогу виконувати тривалі процеси.
- **Контролю**: підтримуються робочі процеси з участю людини, у яких завдання позначаються як такі, що потребують схвалення людиною.

Microsoft Agent Framework також орієнтований на сумісність завдяки:

- **Незалежності від хмарної платформи** — агенти можуть працювати в контейнерах, локально та в різних хмарах.
- **Незалежності від постачальника** — агенти можна створювати за допомогою бажаного SDK, зокрема Azure OpenAI та OpenAI.
- **Інтеграції відкритих стандартів** — агенти можуть використовувати протоколи, як-от Agent-to-Agent(A2A) і Model Context Protocol (MCP), щоб знаходити та використовувати інші агенти й інструменти.
- **Плагінів і з’єднувачів** — можна встановлювати з’єднання зі службами даних і пам’яті, як-от Microsoft Fabric, SharePoint, Pinecone і Qdrant.

Розгляньмо, як ці функції застосовуються до основних понять Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, розгортайте його в Microsoft Foundry як розміщеного агента або підключайте його до агента підказок Foundry. Використання агента підказок означає, що Foundry виконує оркестрацію цього агента; розгортання розміщеного агента означає, що оркестрацією керує ваш код, а Foundry — його розміщенням. Перегляньте [короткий огляд типів агентів Microsoft в уроці 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), щоб відокремити вибір фреймворку від вибору середовища виконання та розміщення.

## Ключові поняття Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/uk/agent-components.410a06daf87b4fef.webp)

**Створення агентів**

Агент створюється шляхом визначення служби виведення (постачальника LLM),
набору інструкцій для агента ШІ та призначення йому `name`.
Установіть залежності курсу та налаштуйте проєкт Microsoft Foundry
за допомогою [посібника з налаштування курсу](../00-course-setup/README.md), перш ніж запускати
ці приклади.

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

Приклад окремої кінцевої точки Azure OpenAI див. у [прикладі Azure OpenAI з уроку 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Якщо ви також використовуєте OpenAI, задайте `OPENAI_API_KEY` у своєму середовищі. `OpenAIChatClient`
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

Для кінцевої точки Chat Completions, сумісної з OpenAI, вкажіть її базову URL-адресу та модель.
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
перебирайте елементи `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Для кожного запуску агента також можна вказати параметри налаштування, як-от `max_tokens`, яку використовує агент, `tools`, які агент може викликати, і навіть сам `model`, який використовується для агента.

Це корисно в ситуаціях, коли для виконання завдання користувача потрібні певні моделі або інструменти.

**Інструменти**

Інструменти можна визначити як під час визначення агента:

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

Використовуйте `agent.create_session()` і передавайте той самий сеанс під час кожного запуску,
щоб зберігати стан розмови між ходами. Запуск без сеансу не передає контекст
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

Агенти взаємодіють з інструментами та LLM, щоб виконувати завдання користувачів. У певних сценаріях потрібно виконувати дії або відстежувати їх між цими взаємодіями. Проміжне програмне забезпечення агента дає змогу це робити за допомогою:

*Проміжне програмне забезпечення функцій*

Це проміжне програмне забезпечення дає змогу виконати дію між агентом і функцією/інструментом, який він викликатиме. Наприклад, його можна використовувати для журналювання виклику функції.

У наведеному нижче коді `next` визначає, чи слід викликати наступне проміжне програмне забезпечення або саму функцію.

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

*Проміжне програмне забезпечення чату*

Це проміжне програмне забезпечення дає змогу виконувати дію або журналювання між агентом і запитами до LLM.

Воно містить важливу інформацію, як-от `messages`, які надсилаються до служби ШІ.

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

Як згадувалося в уроці `Agentic Memory`, пам’ять є важливим елементом, який дає агенту змогу працювати з різними контекстами. MAF пропонує кілька різних типів пам’яті:

*Зберігання в пам’яті*

Це пам’ять, яка зберігається в сеансах під час роботи програми.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постійні повідомлення*

Ця пам’ять використовується для зберігання історії розмов між різними сеансами. Вона визначається за допомогою `chat_message_store_factory`:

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

Ця пам’ять додається до контексту перед запуском агентів. Її можна зберігати в зовнішніх службах, як-от mem0:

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

Спостережуваність важлива для створення надійних систем агентів, які легко підтримувати. MAF інтегрується з OpenTelemetry, щоб забезпечити трасування та вимірювання для кращої спостережуваності.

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

MAF пропонує робочі процеси з попередньо визначеними кроками для виконання завдання, у яких агентів ШІ залучено як компоненти цих кроків.

Робочі процеси складаються з різних компонентів, які забезпечують кращий контроль потоку виконання. Вони також підтримують **оркестрацію кількох агентів** і **контрольні точки** для збереження стану робочого процесу.

Основними компонентами робочого процесу є:

**Виконавці**

Виконавці отримують вхідні повідомлення, виконують призначені завдання, а потім створюють вихідне повідомлення. Це просуває робочий процес до завершення більшого завдання. Виконавцями можуть бути агенти ШІ або користувацька логіка.

**Ребра**

Ребра використовуються для визначення потоку повідомлень у робочому процесі. Вони можуть бути такими:

*Прямі ребра* — прості з’єднання один-до-одного між виконавцями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Умовні ребра* — активуються після виконання певної умови. Наприклад, якщо в готелях немає вільних номерів, виконавець може запропонувати інші варіанти.

*Ребра перемикання* — спрямовують повідомлення до різних виконавців залежно від визначених умов. Наприклад, якщо клієнт туристичної компанії має пріоритетний доступ, його завдання виконуватимуться за допомогою іншого робочого процесу.

*Ребра розгалуження* — надсилають одне повідомлення кільком адресатам.

*Ребра злиття* — збирають кілька повідомлень від різних виконавців і надсилають їх одному адресату.

**Події**

Для кращої спостережуваності за робочими процесами MAF пропонує вбудовані події виконання, зокрема:

- `WorkflowStartedEvent`  — початок виконання робочого процесу
- `WorkflowOutputEvent` — робочий процес створює вихідні дані
- `WorkflowErrorEvent` — у робочому процесі виникає помилка
- `ExecutorInvokeEvent`  — виконавець починає обробку
- `ExecutorCompleteEvent`  — виконавець завершує обробку
- `RequestInfoEvent` — надсилається запит

## Розширені шаблони MAF

У розділах вище розглянуто ключові поняття Microsoft Agent Framework. Під час створення складніших агентів варто врахувати такі розширені шаблони:

- **Композиція проміжного програмного забезпечення**: поєднуйте кілька обробників проміжного програмного забезпечення (журналювання, автентифікація, обмеження частоти запитів) за допомогою проміжного програмного забезпечення функцій і чату для точного керування поведінкою агента.
- **Контрольні точки робочого процесу**: використовуйте події робочого процесу та серіалізацію, щоб зберігати й відновлювати тривалі процеси агентів.
- **Динамічний вибір інструментів**: поєднуйте RAG за описами інструментів із реєстрацією інструментів MAF, щоб пропонувати лише релевантні інструменти для кожного запиту.
- **Передавання завдань між агентами**: використовуйте ребра робочого процесу та умовну маршрутизацію для організації передавання завдань між спеціалізованими агентами.

## Розміщення агентів LangChain / LangGraph у Microsoft Foundry

Microsoft Agent Framework **сумісний з іншими фреймворками** — ви не обмежені агентами, написаними за допомогою MAF. Якщо у вас уже є агент, створений за допомогою **LangChain** або **LangGraph**, ви можете запустити його як **розміщеного агента Microsoft Foundry**. Тоді Foundry керуватиме для вас середовищем виконання, сеансами, масштабуванням, ідентифікацією та кінцевими точками протоколів, а логіка агента залишиться в LangGraph.

Для цього використовується пакет `langchain_azure_ai.agents.hosting`, який надає доступ до скомпільованого графа LangGraph через ті самі протоколи, що й розміщені агенти Foundry.

**1. Установіть додатковий пакет для розміщення:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатковий пакет `hosting` установлює бібліотеки протоколів Foundry: `azure-ai-agentserver-responses` (сумісну з OpenAI кінцеву точку `/responses`) і `azure-ai-agentserver-invocations` (універсальну кінцеву точку `/invocations`).

**2. Виберіть протокол розміщення:**

| Протокол | Клас хоста | Кінцева точка | Коли використовувати |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Вам потрібні сумісний з OpenAI чат, потокова передача, історія відповідей і зв’язування повідомлень у розмови — рекомендований варіант за замовчуванням для розмовних агентів. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Вам потрібна користувацька структура JSON, кінцева точка у стилі вебхука або обробка, не пов’язана з розмовами. |

Оскільки **API Responses є основним API для розробки агентів у Foundry**, для більшості агентів починайте з `ResponsesHostServer`.

**3. Налаштуйте змінні середовища** (`az login` потрібно задати спочатку, щоб `DefaultAzureCredential` міг пройти автентифікацію):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Коли агент згодом працюватиме як розміщений агент у Foundry, платформа автоматично задаватиме `FOUNDRY_PROJECT_ENDPOINT`.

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

- **Розмови**: клієнти продовжують розмову, передаючи `previous_response_id` або ідентифікатор `conversation`. Якщо ваш граф скомпільовано з контрольним механізмом LangGraph, Foundry прив’язує стан розмови до контрольної точки (у виробничому середовищі використовуйте довговічний контрольний механізм; для локального тестування підійде `MemorySaver`).
- **Участь людини в циклі**: якщо ваш граф використовує LangGraph `interrupt()`, `ResponsesHostServer` показує очікуване переривання як елемент Responses `function_call` / `mcp_approval_request`, а клієнти продовжують роботу за допомогою відповідного `function_call_output` / `mcp_approval_response`.
- **Розгортання у Foundry**: цей локальний приклад `ResponsesHostServer` сам по собі не є шаблоном розгортання у Foundry. Щоб виконати справжнє розгортання, дотримуйтеся актуального [короткого посібника з розміщених агентів](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), виберіть шлях LangChain/LangGraph і скористайтеся підтримуваним [прикладом розміщеного агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для розгортання потрібна роль **Foundry Project Manager** і виконання додаткових попередніх вимог проєкту; перегляньте шаблон, перш ніж надавати ресурси.

Працююча локальна версія цього прикладу міститься у файлі [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Щоб ознайомитися з повним посібником із розміщення LangGraph, включно з протоколом Invocations, користувацькими схемами запитів і усуненням несправностей, див. [Розміщення агентів LangGraph як розміщених агентів Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Приклади коду 

Приклади коду для Microsoft Agent Framework можна знайти в цьому репозиторії у файлах `xx-python-agent-framework` і `xx-dotnet-agent-framework`.

## Маєте ще запитання про Microsoft Agent Framework?

Приєднуйтеся до [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , щоб познайомитися з іншими учасниками, відвідати години прийому та отримати відповіді на запитання про AI-агентів.
## Попередній урок

[Пам’ять для AI-агентів](../13-agent-memory/README.md)

## Наступний урок

[Створення агентів для роботи з комп’ютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->