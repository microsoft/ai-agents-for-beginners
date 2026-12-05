# Исследование Microsoft Agent Framework

![Agent Framework](../../../translated_images/ru/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Введение

В этом уроке рассмотрим:

- Понимание Microsoft Agent Framework: ключевые особенности и ценность  
- Изучение ключевых концепций Microsoft Agent Framework
- Расширенные шаблоны MAF: рабочие процессы, промежуточное ПО и память

## Цели обучения

После прохождения этого урока вы узнаете, как:

- Создавать готовых к промышленной эксплуатации ИИ-агентов с помощью Microsoft Agent Framework
- Применять основные функции Microsoft Agent Framework в ваших агентных сценариях
- Использовать расширенные шаблоны, включая рабочие процессы, промежуточное ПО и наблюдаемость

## Примеры кода 

Примеры кода для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можно найти в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Понимание Microsoft Agent Framework

![Framework Intro](../../../translated_images/ru/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — это единая платформа Microsoft для создания ИИ-агентов. Она обеспечивает гибкость для решения широкого спектра агентных сценариев, встречающихся как в производстве, так и в исследовательской среде, включая:

- **Последовательную оркестровку агентов** в сценариях, где необходимы пошаговые рабочие процессы.
- **Параллельную оркестровку** в сценариях, где агенты должны выполнять задачи одновременно.
- **Оркестровку группового чата** в сценариях, где агенты могут совместно работать над одной задачей.
- **Оркестровку передачи обязанностей** в сценариях, где агенты передают задачи друг другу по мере выполнения подзадач.
- **Магнитную оркестровку** в сценариях, где управляющий агент создает и изменяет список задач и координирует подагентов для выполнения задачи.

Для доставки ИИ-агентов в производственной среде MAF также включает функции для:

- **Наблюдаемости** через использование OpenTelemetry, где отслеживаются все действия ИИ-агента, включая вызовы инструментов, шаги оркестровки, потоки рассуждений и мониторинг производительности через панели Microsoft Foundry.
- **Безопасности** за счет размещения агентов непосредственно в Microsoft Foundry, что включает средства безопасности, такие как управление доступом на основе ролей, работа с приватными данными и встроенная защита контента.
- **Устойчивости** — агенты и рабочие процессы могут приостанавливаться, возобновляться и восстанавливаться после ошибок, что позволяет запускать длительные процессы.
- **Контроля** — поддерживаются рабочие процессы с участием человека, где задачи помечаются как требующие одобрения человеком.

Microsoft Agent Framework также ориентирован на интероперабельность благодаря:

- **Независимости от облака** — агенты могут запускаться в контейнерах, локально и в различных облаках.
- **Независимости от провайдера** — агенты могут создаваться через предпочитаемый SDK, включая Azure OpenAI и OpenAI.
- **Интеграции открытых стандартов** — агенты могут использовать протоколы такие как Agent-to-Agent (A2A) и Model Context Protocol (MCP) для поиска и использования других агентов и инструментов.
- **Плагинам и коннекторам** — можно подключаться к сервисам данных и памяти, таким как Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Давайте рассмотрим, как эти функции применяются к некоторым ключевым концепциям Microsoft Agent Framework.

Запускайте свой код Microsoft Agent Framework локально, развертывайте его в Microsoft Foundry как размещенного агента или подключайте к агенту Foundry через подсказку. Использование агента подсказки означает, что Foundry управляет оркестровкой этого агента; размещение размещенного агента означает, что ваш код управляет оркестровкой, а Foundry — хостингом. Ознакомьтесь с [типами агентов Microsoft в обзоре в Уроке 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), чтобы разграничить выбор платформы от выбора среды выполнения и хостинга.

## Ключевые концепции Microsoft Agent Framework

### Агенты

![Agent Framework](../../../translated_images/ru/agent-components.410a06daf87b4fef.webp)

**Создание агентов**

Создание агента осуществляется путем определения сервиса вывода (провайдера LLM),  
набора инструкций для следования ИИ-агентом и назначенного `name`.
Установите зависимости курса и настройте ваш проект Microsoft Foundry  
с помощью [руководства по настройке курса](../00-course-setup/README.md) перед запуском  
этих примеров.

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

Для автономной конечной точки Azure OpenAI смотрите [пример Lesson 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Если вы также используете OpenAI, установите `OPENAI_API_KEY` в вашей среде. `OpenAIChatClient`
использует Responses API, а `OpenAIChatCompletionClient` — Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Для конечной точки Chat Completions совместимой с OpenAI укажите базовый URL и модель.
Этот пример [MiniMax](https://platform.minimaxi.com/) также требует `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Для удаленных агентов, использующих протокол A2A, смотрите [пример Lesson 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентов**

Используйте `agent.run()` для полного ответа. Чтобы получать обновления по мере их поступления,  
итерируйтесь по `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Каждый запуск агента также может иметь опции для настройки параметров, таких как `max_tokens`, используемые агентом, `tools`, которые агент может вызывать, и даже сам `model`, используемый агентом.

Это полезно в случаях, когда для выполнения задачи пользователя требуются определенные модели или инструменты.

**Инструменты**

Инструменты можно определять как при создании агента:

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

так и при запуске агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сессии агента**

Используйте `agent.create_session()` и передавайте одну и ту же сессию каждому запуску, чтобы сохранять  
состояние разговора между ходами. Запуск без сессии не разделяет контекст с последующими запусками.


```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Затем вы можете сериализовать сессию для её сохранения и дальнейшего использования:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Промежуточное ПО агента**

Агенты взаимодействуют с инструментами и LLM для выполнения задач пользователя. В определенных сценариях мы хотим выполнять или отслеживать действия между этими взаимодействиями. Промежуточное ПО агента позволяет делать это через:

*Промежуточное ПО для функций*

Это промежуточное ПО позволяет выполнять действие между агентом и вызываемой им функцией/инструментом. Пример использования — ведение журнала вызовов функций.

В коде ниже `next` определяет, должно ли быть вызвано следующее промежуточное ПО или сама функция.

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

*Промежуточное ПО для чата*

Это промежуточное ПО позволяет выполнять или регистрировать действия между агентом и запросами к LLM.

Содержит важную информацию, такую как `messages`, отправляемую в AI-сервис.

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

**Память агента**

Как было рассмотрено в уроке `Agentic Memory`, память является важным элементом, позволяющим агенту работать в различных контекстах. MAF предлагает несколько типов памяти:

*Память в оперативной памяти*

Это память, сохраняемая в сессиях во время выполнения приложения.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постоянные сообщения*

Эта память используется для хранения истории разговоров между сессиями. Она задается с помощью `chat_message_store_factory`:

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

*Динамическая память*

Эта память добавляется в контекст перед запуском агентов. Эти данные могут храниться во внешних сервисах, например mem0:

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

**Наблюдаемость агента**

Наблюдаемость важна для создания надежных и поддерживаемых агентных систем. MAF интегрируется с OpenTelemetry для обеспечения трассировки и метрик для лучшей наблюдаемости.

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

### Рабочие процессы

MAF предлагает рабочие процессы — предопределённые шаги для выполнения задачи, включая ИИ-агентов в составе этих шагов.

Рабочие процессы состоят из различных компонентов, обеспечивающих лучший контроль потока. Рабочие процессы также поддерживают **мультиагентную оркестрацию** и **контрольные точки** для сохранения состояний.

Основные компоненты рабочего процесса:

**Исполнители**

Исполнители получают входные сообщения, выполняют назначенные задачи и формируют выходное сообщение. Это продвигает рабочий процесс к выполнению общей задачи. Исполнители могут быть как ИИ-агентами, так и собственной логикой.

**Связи**

Связи определяют поток сообщений внутри рабочего процесса. Они бывают:

*Прямые связи* — простые однонаправленные соединения между исполнителями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условные связи* — активируются при выполнении определенного условия. Например, когда гостиничные номера недоступны, исполнитель может предложить другие варианты.

*Switch-case связи* — маршрутизируют сообщения к разным исполнителям в зависимости от условий. Например, если у путешественника есть приоритетный доступ, его задачи будут обработаны через другой рабочий процесс.

*Fan-out связи* — отправляют одно сообщение нескольким целям.

*Fan-in связи* — собирают несколько сообщений от разных исполнителей и отправляют одному получателю.

**События**

Для лучшей наблюдаемости рабочих процессов MAF предоставляет встроенные события исполнения, включая:

- `WorkflowStartedEvent` — запуск рабочего процесса
- `WorkflowOutputEvent` — рабочий процесс выдает результат
- `WorkflowErrorEvent` — рабочий процесс столкнулся с ошибкой
- `ExecutorInvokeEvent` — исполнитель начинает обработку
- `ExecutorCompleteEvent` — исполнитель завершает обработку
- `RequestInfoEvent` — отправлен запрос

## Расширенные шаблоны MAF

Выше были рассмотрены ключевые концепции Microsoft Agent Framework. При создании более сложных агентов обратите внимание на следующие расширенные шаблоны:

- **Составное промежуточное ПО**: цепочка нескольких обработчиков промежуточного ПО (логирование, аутентификация, ограничение скорости) с использованием функции и чат-промежуточного ПО для тонкого управления поведением агента.
- **Сохранение контрольных точек рабочего процесса**: используйте события рабочего процесса и сериализацию для сохранения и возобновления долгосрочных процессов агентства.
- **Динамический выбор инструментов**: объединяйте RAG по описаниям инструментов с регистрацией инструментов MAF, чтобы предоставлять только релевантные инструменты для каждого запроса.
- **Передача между несколькими агентами**: используйте связи рабочего процесса и условное маршрутизирование для организации передачи между специализированными агентами.

## Размещение агентов LangChain / LangGraph на Microsoft Foundry

Microsoft Agent Framework является **совместимым с разными фреймворками** — вы не ограничены агентами, написанными лишь с MAF. Если у вас есть агент, построенный с помощью **LangChain** или **LangGraph**, его можно запустить как **агента, размещенного в Microsoft Foundry**, чтобы Foundry управляла временем выполнения, сессиями, масштабированием, идентификацией и протокольными конечными точками, в то время как логика агента остается в LangGraph.

Это реализуется с помощью пакета `langchain_azure_ai.agents.hosting`, который предоставляет скомпилированный граф LangGraph по тем же протоколам, что используют агенты, размещенные в Foundry.

**1. Установите дополнительный пакет для размещения:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Дополнение `hosting` устанавливает библиотеки протоколов Foundry: `azure-ai-agentserver-responses` (конечная точка `/responses`, совместимая с OpenAI) и `azure-ai-agentserver-invocations` (универсальная конечная точка `/invocations`).

**2. Выберите протокол размещения:**

| Протокол | Класс хоста | Конечная точка | Использовать когда |
|----------|-------------|--------------|-------------------|
| **Responses** | `ResponsesHostServer` | `/responses` | Нужен чат, совместимый с OpenAI, потоковая передача, история ответов и организация разговоров — рекомендуемый вариант для разговорных агентов. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Нужна кастомная структура JSON, конечная точка в стиле webhook или неконверсационная обработка. |

Поскольку **Responses API является основным API для разработки агентов в Foundry**, начните с `ResponsesHostServer` для большинства агентов.

**3. Настройте переменные окружения** (сначала `az login`, чтобы `DefaultAzureCredential` могла аутентифицироваться):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

При последующем запуске агента как размещенного агента в Foundry платформа автоматически внедрит `FOUNDRY_PROJECT_ENDPOINT`.

**4. Откройте агента LangGraph через протокол Responses:**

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

Запустите локально с `python main.py`, а затем отправьте запрос Responses на `http://localhost:8088/responses`.

**Ключевые особенности:**

- **Разговоры**: Клиенты продолжают разговор, передавая `previous_response_id` или идентификатор `conversation`. Если ваш граф скомпилирован с использованием LangGraph checkpointer, Foundry привязывает состояние разговора к контрольной точке (в производстве используйте устойчивый checkpointer; `MemorySaver` подходит для локального тестирования).
- **Человек в цикле**: Если ваш граф использует LangGraph `interrupt()`, `ResponsesHostServer` отображает ожидающий прерывание элемент Responses `function_call` / `mcp_approval_request`, и клиенты возобновляют с соответствующим `function_call_output` / `mcp_approval_response`.
- **Развертывание в Foundry**: Используйте Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (локально, требует Docker), затем `azd provision` и `azd deploy`. Для развертывания размещенного агента требуется роль **Foundry Project Manager**.

Рабочая версия этого примера находится в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Полный разбор (протокол Invocations, кастомные схемы запросов и устранение неполадок) см. в [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примеры кода

Примеры кода для Microsoft Agent Framework можно найти в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Есть вопросы по Microsoft Agent Framework?

Присоединяйтесь к [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), чтобы встретиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об AI-агентах.
## Предыдущий урок

[Память для AI-агентов](../13-agent-memory/README.md)

## Следующий урок

[Создание агентов для использования компьютера (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->