# Знакомство с Microsoft Agent Framework

![Agent Framework](../../../translated_images/ru/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Введение

В этом уроке мы рассмотрим:

- Знакомство с Microsoft Agent Framework: основные возможности и ценность  
- Изучение основных понятий Microsoft Agent Framework
- Продвинутые шаблоны MAF: рабочие процессы, промежуточное ПО и память

## Цели обучения

После завершения этого урока вы будете знать, как:

- Создавать готовых к промышленной эксплуатации ИИ-агентов с помощью Microsoft Agent Framework
- Применять основные возможности Microsoft Agent Framework в своих сценариях использования агентов
- Использовать продвинутые шаблоны, включая рабочие процессы, промежуточное ПО и наблюдаемость

## Примеры кода 

Примеры кода для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) находятся в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Знакомство с Microsoft Agent Framework

![Введение в Framework](../../../translated_images/ru/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — это унифицированная платформа Microsoft для создания ИИ-агентов. Она достаточно гибкая, чтобы решать самые разные задачи в области агентных систем, встречающиеся как в промышленной эксплуатации, так и в исследовательской среде, включая:

- **Оркестрация последовательных агентов** в сценариях, где необходимы пошаговые рабочие процессы.
- **Параллельная оркестрация** в сценариях, где агентам нужно выполнять задачи одновременно.
- **Оркестрация группового чата** в сценариях, где агенты могут совместно работать над одной задачей.
- **Оркестрация с передачей задач** в сценариях, где агенты передают задачи друг другу по мере выполнения подзадач.
- **Магнитная оркестрация** в сценариях, где агент-менеджер создает и изменяет список задач и координирует работу подчиненных агентов для выполнения задачи.

Для создания ИИ-агентов, готовых к промышленной эксплуатации, MAF также предоставляет следующие возможности:

- **Наблюдаемость** с помощью OpenTelemetry, где каждое действие ИИ-агента, включая вызовы инструментов, этапы оркестрации и потоки рассуждений, а также показатели производительности, отслеживается через панели мониторинга Microsoft Foundry.
- **Безопасность** благодаря размещению агентов непосредственно в Microsoft Foundry, которая включает средства контроля безопасности, такие как управление доступом на основе ролей, обработка частных данных и встроенные механизмы безопасности контента.
- **Отказоустойчивость**: потоки и рабочие процессы агентов можно приостанавливать, возобновлять и восстанавливать после ошибок, что позволяет выполнять длительные процессы.
- **Контроль**: поддерживаются рабочие процессы с участием человека, в которых задачи помечаются как требующие одобрения человеком.

Microsoft Agent Framework также ориентирована на совместимость благодаря следующим возможностям:

- **Независимость от облачного провайдера** — агенты могут работать в контейнерах, локально и в разных облаках.
- **Независимость от поставщика** — агентов можно создавать с помощью предпочитаемого вами SDK, включая Azure OpenAI и OpenAI
- **Интеграция открытых стандартов** — агенты могут использовать такие протоколы, как Agent-to-Agent(A2A) и Model Context Protocol (MCP), для обнаружения и использования других агентов и инструментов.
- **Подключаемые модули и коннекторы** — можно подключаться к службам данных и памяти, таким как Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Давайте рассмотрим, как эти возможности применяются к некоторым основным понятиям Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, развертывайте его в Microsoft Foundry в качестве размещенного агента или подключайте его к агенту подсказок Foundry. Использование агента подсказок означает, что Foundry выполняет оркестрацию этого агента; при развертывании размещенного агента оркестрацией управляет ваш код, а Foundry отвечает за размещение. См. [Краткий обзор типов агентов Microsoft в уроке 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), чтобы различать выбор платформы и выбор среды выполнения и размещения.

## Основные понятия Microsoft Agent Framework

### Агенты

![Agent Framework](../../../translated_images/ru/agent-components.410a06daf87b4fef.webp)

**Создание агентов**

Создание агента включает определение службы вывода (поставщика LLM),
набора инструкций для ИИ-агента и назначение ему `name`.
Перед запуском этих примеров установите зависимости курса и настройте проект Microsoft Foundry
согласно [руководству по настройке курса](../00-course-setup/README.md).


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

Сведения об отдельной конечной точке Azure OpenAI см. в [примере Azure OpenAI из урока 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Если вы также используете OpenAI, задайте в среде переменную `OPENAI_API_KEY`. `OpenAIChatClient`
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

Для совместимой с OpenAI конечной точки Chat Completions укажите ее базовый URL и модель.
Для этого примера с [MiniMax](https://platform.minimaxi.com/) также требуется `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Пример удаленных агентов, использующих протокол A2A, см. в [примере A2A из урока 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентов**

Используйте `agent.run()`, чтобы получить полный ответ. Чтобы получать обновления по мере их поступления,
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

Для каждого запуска агента также можно задать параметры, например `max_tokens`, используемый агентом, `tools`, которые агент может вызывать, и даже сам `model`, используемый агентом.

Это полезно в случаях, когда для выполнения задачи пользователя требуются определенные модели или инструменты.

**Инструменты**

Инструменты можно определять при создании агента:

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

а также при запуске агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сеансы агента**

Используйте `agent.create_session()` и передавайте один и тот же сеанс при каждом запуске, чтобы сохранять
состояние беседы между ходами. Запуск без сеанса не передает контекст
последующему запуску.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Затем можно сериализовать сеанс и сохранить его для дальнейшего использования:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Промежуточное ПО агента**

Агенты взаимодействуют с инструментами и LLM, чтобы выполнять задачи пользователей. В некоторых сценариях необходимо выполнять действия или отслеживать взаимодействия между ними. Промежуточное ПО агента позволяет это делать с помощью:

*Промежуточное ПО функций*

Это промежуточное ПО позволяет выполнять действия между агентом и вызываемой им функцией или инструментом. Например, его можно использовать для ведения журнала вызовов функций.

В приведенном ниже коде `next` определяет, следует ли вызывать следующее промежуточное ПО или саму функцию.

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

*Промежуточное ПО чата*

Это промежуточное ПО позволяет выполнять действия или вести журнал между агентом и запросами к LLM.

В нем содержится важная информация, например `messages`, отправляемая службе ИИ.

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

Как было рассмотрено в уроке `Agentic Memory`, память — важный элемент, позволяющий агенту работать с разными контекстами. MAF предлагает несколько типов памяти:

*Хранение в памяти*

Это память, хранящаяся в сеансах во время выполнения приложения.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Сохраняемые сообщения*

Эта память используется для хранения истории бесед между разными сеансами. Она определяется с помощью `chat_message_store_factory` :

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

Эта память добавляется в контекст перед запуском агентов. Ее можно хранить во внешних службах, таких как mem0:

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

Наблюдаемость важна для создания надежных и удобных в обслуживании агентных систем. MAF интегрируется с OpenTelemetry, предоставляя трассировки и метрики для улучшения наблюдаемости.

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

MAF предлагает рабочие процессы с заранее определенными этапами выполнения задачи, в которые ИИ-агенты включаются в качестве компонентов.

Рабочие процессы состоят из различных компонентов, позволяющих лучше управлять потоком выполнения. Они также поддерживают **оркестрацию нескольких агентов** и **создание контрольных точек** для сохранения состояния рабочего процесса.

Основные компоненты рабочего процесса:

**Исполнители**

Исполнители получают входные сообщения, выполняют назначенные им задачи, а затем создают выходное сообщение. Это продвигает рабочий процесс к выполнению более крупной задачи. Исполнителями могут быть как ИИ-агенты, так и пользовательская логика.

**Ребра**

Ребра используются для определения потока сообщений в рабочем процессе. Они бывают следующих типов:

*Прямые ребра* — простые соединения один к одному между исполнителями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условные ребра* — активируются при выполнении определенного условия. Например, если свободных номеров в отелях нет, исполнитель может предложить другие варианты.

*Ребра switch-case* — направляют сообщения разным исполнителям в зависимости от заданных условий. Например, если у клиента, планирующего поездку, есть приоритетный доступ, его задачи будут обрабатываться в другом рабочем процессе.

*Ребра fan-out* — отправляют одно сообщение нескольким получателям.

*Ребра fan-in* — собирают несколько сообщений от разных исполнителей и отправляют их одному получателю.

**События**

Для лучшей наблюдаемости за рабочими процессами MAF предоставляет встроенные события выполнения, включая:

- `WorkflowStartedEvent`  — выполнение рабочего процесса начинается
- `WorkflowOutputEvent` — рабочий процесс создает выходные данные
- `WorkflowErrorEvent` — в рабочем процессе возникает ошибка
- `ExecutorInvokeEvent`  — исполнитель начинает обработку
- `ExecutorCompleteEvent`  — исполнитель завершает обработку
- `RequestInfoEvent` — отправляется запрос

## Продвинутые шаблоны MAF

В разделах выше рассмотрены основные понятия Microsoft Agent Framework. По мере создания более сложных агентов стоит учитывать следующие продвинутые шаблоны:

- **Композиция промежуточного ПО**: объединяйте в цепочку несколько обработчиков промежуточного ПО (ведение журналов, аутентификация, ограничение частоты запросов) с помощью промежуточного ПО функций и чата, чтобы точно управлять поведением агента.
- **Создание контрольных точек рабочего процесса**: используйте события рабочего процесса и сериализацию, чтобы сохранять и возобновлять длительные процессы агента.
- **Динамический выбор инструментов**: объедините RAG по описаниям инструментов с регистрацией инструментов MAF, чтобы для каждого запроса предлагать только релевантные инструменты.
- **Передача задач между агентами**: используйте ребра рабочего процесса и условную маршрутизацию для организации передачи задач между специализированными агентами.

## Размещение агентов LangChain / LangGraph в Microsoft Foundry

Microsoft Agent Framework **совместима с другими платформами** — вы не ограничены агентами, написанными на MAF. Если у вас уже есть агент, созданный с помощью **LangChain** или **LangGraph**, вы можете запустить его как **размещенного агента Microsoft Foundry**, чтобы Foundry управляла средой выполнения, сеансами, масштабированием, удостоверением и конечными точками протоколов, а логика агента оставалась в LangGraph.

Для этого используется пакет `langchain_azure_ai.agents.hosting`, который предоставляет скомпилированный граф LangGraph через те же протоколы, что и размещенные агенты Foundry.

**1. Установите дополнительный компонент для размещения:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Дополнительный компонент `hosting` устанавливает библиотеки протоколов Foundry: `azure-ai-agentserver-responses` (конечную точку `/responses`, совместимую с OpenAI) и `azure-ai-agentserver-invocations` (универсальную конечную точку `/invocations`).

**2. Выберите протокол размещения:**

| Протокол | Класс размещения | Конечная точка | Когда использовать |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Когда нужны совместимый с OpenAI чат, потоковая передача, история ответов и ветвление беседы — рекомендуемый вариант по умолчанию для диалоговых агентов. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Когда требуется пользовательская структура JSON, конечная точка в стиле веб-перехватчика или обработка, не связанная с диалогом. |

Поскольку **Responses API — основной API для разработки агентных систем в Foundry**, для большинства агентов начните с `ResponsesHostServer`.

**3. Настройте переменные среды** (`az login` сначала, чтобы `DefaultAzureCredential` мог пройти аутентификацию):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когда впоследствии агент будет запущен как размещенный агент в Foundry, платформа автоматически добавит `FOUNDRY_PROJECT_ENDPOINT`.

**4. Предоставьте доступ к агенту LangGraph через протокол Responses:**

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

Запустите его локально с помощью `python main.py`, а затем отправьте запрос Responses на `http://localhost:8088/responses`.

**Основные особенности:**

- **Беседы**: клиенты продолжают беседу, передавая `previous_response_id` или идентификатор `conversation`. Если граф скомпилирован с контрольной точкой LangGraph, Foundry связывает состояние беседы с контрольной точкой (в промышленной эксплуатации используйте отказоустойчивый механизм контрольных точек; `MemorySaver` подходит для локального тестирования).
- **Участие человека в цикле**: если граф использует LangGraph `interrupt()`, `ResponsesHostServer` представляет ожидающее прерывание как элемент Responses `function_call` / `mcp_approval_request`, а клиенты возобновляют выполнение с соответствующим `function_call_output` / `mcp_approval_response`.
- **Развертывание в Foundry**: этот локальный пример `ResponsesHostServer` сам по себе не является шаблоном развертывания в Foundry. Для фактического развертывания следуйте актуальному [краткому руководству по размещенным агентам](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), выберите путь LangChain/LangGraph и используйте поддерживаемый [пример размещенного агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для развертывания необходима роль **Foundry Project Manager** и выполнение дополнительных предварительных требований проекта; перед подготовкой ресурсов изучите шаблон.

Работающая локальная версия этого примера находится в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Полное руководство по размещению LangGraph, включая протокол Invocations, пользовательские схемы запросов и устранение неполадок, см. в статье [Размещение агентов LangGraph в Foundry в качестве размещённых агентов](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примеры кода 

Примеры кода для Microsoft Agent Framework можно найти в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Остались вопросы о Microsoft Agent Framework?

Присоединяйтесь к [Discord-серверу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.
## Предыдущий урок

[Память для ИИ-агентов](../13-agent-memory/README.md)

## Следующий урок

[Создание агентов для управления компьютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->